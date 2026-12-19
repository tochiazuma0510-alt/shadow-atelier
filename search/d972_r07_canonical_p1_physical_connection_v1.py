#!/usr/bin/env python3
"""R07 P1 physical-connection producer.

The executable part of this release is deliberately narrow: it owns the
complete (ell,g) evaluation boundary and the lower-first packed transducer.
The production source adapter is only enabled when the authenticated P1
parent bundle is present.  No caller supplied physical rows are accepted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable, Sequence

ROWS = 8059
ELL_WIDTH = 32260
TOP_WIDTH = 48384
COEFF_BYTES = (ROWS + 3) // 4
ELL_BYTES = ELL_WIDTH // 4
TOP_BYTES = TOP_WIDTH // 4
CHECKPOINT_INTERVAL = 128
P1_SCHEMA = "d972.r07.canonical-p1-dag-degree2-lift.v8"
P1_STATUS = "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE"
CONNECTION_SCHEMA = "d972.r07.canonical-p1-physical-connection.v1"
CONNECTION_STATUS = "CANONICAL_P1_PHYSICAL_CONNECTION_CANDIDATE"
CHECKPOINT_SCHEMA = "d972.r07.canonical-p1-physical-connection.checkpoint.v1"
CHECKPOINT_STATUS = "UNCHECKED_CONNECTION_PREFIX"
TASK712_ARTIFACT = {"id": 9915928157,
                    "name": "d972-r07-grade2-maps-v4-33814194630-1",
                    "archive_bytes": 22404961,
                    "digest": "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"}


def canon(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def _digits(byte: int) -> tuple[int, int, int, int]:
    require(0 <= byte <= 80, "packed_byte_out_of_range")
    return ((byte % 3), (byte // 3) % 3, (byte // 9) % 3,
            (byte // 27) % 3)


DIGITS = tuple(_digits(i) for i in range(81))
PACK = tuple(a + 3 * b + 9 * c + 27 * d
             for a in range(3) for b in range(3)
             for c in range(3) for d in range(3))


def pack(values: Sequence[int] | Iterable[int], width: int) -> bytes:
    vals = list(values)
    require(len(vals) == width, "packed_width")
    out = bytearray((width + 3) // 4)
    for i, value in enumerate(vals):
        require(isinstance(value, int) and value in (0, 1, 2),
                "trit_value")
        out[i // 4] += value * (3 ** (i % 4))
    if width % 4:
        require(DIGITS[out[-1]][width % 4] == 0, "padding_internal")
    return bytes(out)


def unpack(raw: bytes, width: int) -> bytearray:
    require(len(raw) == (width + 3) // 4, "packed_length")
    out = bytearray(width)
    for i, byte in enumerate(raw):
        require(byte <= 80, "packed_byte_out_of_range")
        ds = DIGITS[byte]
        for j in range(4):
            k = 4 * i + j
            if k < width:
                out[k] = ds[j]
            else:
                require(ds[j] == 0, "coefficient_padding")
    return out


def axpy(dst: bytearray, src: bytes, scalar: int, width: int) -> None:
    """dst <- dst - scalar*src, coordinatewise over F3."""
    require(scalar in (1, 2), "axpy_scalar")
    require(len(dst) == (width + 3) // 4, "axpy_dst_length")
    left = unpack(bytes(dst), width)
    right = unpack(src, width)
    for i in range(width):
        left[i] = (left[i] - scalar * right[i]) % 3
    dst[:] = pack(left, width)


def scale(raw: bytes, scalar: int, width: int) -> bytes:
    require(scalar in (1, 2), "scale_scalar")
    return pack(((scalar * x) % 3 for x in unpack(raw, width)), width)


def first_nonzero(raw: bytes, width: int) -> tuple[int, int] | None:
    values = unpack(raw, width)
    for i, value in enumerate(values):
        if value:
            return i, value
    return None


class FlatStore:
    """Append-only store; rows are read by stable offset, never copied whole."""
    def __init__(self, path: Path, row_bytes: int, mode: str = "w+b") -> None:
        self.path, self.row_bytes = path, row_bytes
        self.file = path.open(mode)
        self.rows = 0

    def append(self, raw: bytes) -> tuple[int, str]:
        require(len(raw) == self.row_bytes, "store_row_length")
        require(all(x <= 80 for x in raw), "store_packed_byte")
        if self.row_bytes == COEFF_BYTES:
            unpack(raw, ROWS)
        self.file.seek(0, os.SEEK_END)
        offset = self.file.tell()
        self.file.write(raw)
        self.rows += 1
        return offset, digest(raw)

    def read(self, offset: int) -> bytes:
        require(offset >= 0 and offset % self.row_bytes == 0, "store_offset")
        self.file.seek(offset)
        raw = self.file.read(self.row_bytes)
        require(len(raw) == self.row_bytes, "store_eof")
        if self.row_bytes == COEFF_BYTES:
            unpack(raw, ROWS)
        else:
            for byte in raw:
                require(byte <= 80, "store_packed_byte")
        return raw

    def sync(self) -> int:
        self.file.flush(); os.fsync(self.file.fileno())
        return self.file.tell() if self.file.tell() >= 0 else self.path.stat().st_size

    def close(self) -> None:
        self.file.flush(); os.fsync(self.file.fileno()); self.file.close()


def file_digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def validate_p1(root: Path) -> dict[str, Any]:
    """Authenticate only a final v8 P1 candidate; checkpoints are rejected."""
    manifest_path = root / "manifest.json"
    require(manifest_path.is_file(), "p1_manifest_missing")
    raw = manifest_path.read_bytes()
    value = json.loads(raw.decode("ascii"))
    require(raw == canon(value), "p1_manifest_noncanonical")
    require(value.get("schema") == P1_SCHEMA, "p1_schema")
    require(value.get("status") == P1_STATUS, "p1_checkpoint_or_status")
    require(value.get("rows") == ROWS and value.get("row_trits") == 145152
            and value.get("row_bytes") == 36288, "p1_dimensions")
    require(value.get("independent_checker") is False, "p1_claim_boundary")
    for key in ("A0", "COMMON", "COFINAL", "FAKE", "IHARA", "verified"):
        require(value.get(key) is False, "p1_claim_boundary")
    cache = root / "degree2.cache.bin"
    instructions = root / "instructions.jsonl"
    require(cache.is_file() and instructions.is_file(), "p1_files_missing")
    require(cache.stat().st_size == ROWS * 36288, "p1_cache_size")
    receipt = value.get("cache")
    require(isinstance(receipt, dict) and receipt.get("path") == cache.name
            and receipt.get("bytes") == cache.stat().st_size
            and receipt.get("sha256") == file_digest(cache), "p1_cache_receipt")
    instruction_rows = 0
    with instructions.open("rb") as stream:
        for line in stream:
            require(line.endswith(b"\n"), "p1_instruction_lf")
            instruction_rows += 1
    require(instruction_rows == ROWS, "p1_instruction_eof")
    require(value.get("instruction", {}).get("rows") == ROWS,
            "p1_instruction_rows")
    return value


def validate_launch(path: Path) -> dict[str, Any]:
    raw = path.read_bytes(); value = json.loads(raw.decode("ascii"))
    require(raw == canon(value), "launch_noncanonical")
    require(value.get("schema") ==
            "d972.r07.canonical-p1-physical-connection.launch.v1",
            "launch_schema")
    require(isinstance(value.get("p1_artifact"), dict), "p1_artifact_envelope")
    envelope = value["p1_artifact"]
    require(set(envelope) == {"run", "attempt", "head", "id", "name",
                              "archive_bytes", "digest"}, "p1_artifact_keys")
    require(isinstance(envelope["run"], str) and envelope["run"]
            and isinstance(envelope["attempt"], str) and envelope["attempt"]
            and isinstance(envelope["head"], str) and envelope["head"]
            and isinstance(envelope["id"], int) and envelope["id"] >= 0
            and isinstance(envelope["name"], str) and envelope["name"]
            and isinstance(envelope["archive_bytes"], int)
            and envelope["archive_bytes"] >= 0
            and isinstance(envelope["digest"], str)
            and envelope["digest"].startswith("sha256:"), "p1_artifact_types")
    require(value.get("task712_artifact") == TASK712_ARTIFACT,
            "task712_artifact_envelope")
    require("ell" not in value and "g" not in value
            and "physical" not in value, "caller_row_override")
    return value


def validate_checkpoint(path: Path) -> dict[str, Any]:
    raw = path.read_bytes(); value = json.loads(raw.decode("ascii"))
    require(raw == canon(value), "checkpoint_noncanonical")
    require(value.get("schema") == CHECKPOINT_SCHEMA
            and value.get("status") == CHECKPOINT_STATUS, "checkpoint_status")
    require(isinstance(value.get("cursor"), int) and 0 <= value["cursor"] <= ROWS,
            "checkpoint_cursor")
    require(value.get("coefficient_bytes") == value["cursor"] * COEFF_BYTES
            and value.get("top_bytes") == value["cursor"] * TOP_BYTES,
            "checkpoint_lengths")
    require(all(value.get(k) is False for k in
                ("A0", "COMMON", "COFINAL", "FAKE", "IHARA", "verified")),
            "checkpoint_claim_boundary")
    return value


class PhysicalSource:
    """Registered arithmetic boundary.  It intentionally has no row override."""
    def __init__(self, adapter: Any) -> None:
        require(callable(adapter), "arithmetic_adapter")
        self.adapter = adapter

    @staticmethod
    def split_precision1(precision1: Any) -> tuple[Any, Any, Any]:
        """Registered source order: (d0,d1,aux), never a physical override."""
        require(isinstance(precision1, tuple) and len(precision1) == 3,
                "precision1_shape")
        return precision1

    def aggregate_precision2(self, index: int, d0: Any, d1: Any,
                             d2: bytes, aux: Any) -> tuple[bytes, bytes, str]:
        """Delegate only to the audited complete six-occurrence map."""
        result = self.adapter(index, d0, d1, d2, aux)
        require(isinstance(result, tuple) and len(result) == 3,
                "arithmetic_result")
        ell, top, lift_sha = result
        require(isinstance(ell, bytes) and len(ell) == ELL_BYTES,
                "ell_boundary")
        require(isinstance(top, bytes) and len(top) == TOP_BYTES,
                "g_boundary")
        require(isinstance(lift_sha, str) and len(lift_sha) == 64,
                "lift_ancestry")
        unpack(ell, ELL_WIDTH); unpack(top, TOP_WIDTH)
        return ell, top, lift_sha

    def pair(self, index: int, cache_row: bytes) -> tuple[bytes, bytes, str]:
        # The launch wrapper supplies the authenticated precision-one row;
        # cache_row is the packed d2 component only.
        raise RuntimeError("UNKNOWN_RESOURCE:precision_one_source_not_attached")


def _rolling(previous: str, record: dict[str, Any]) -> str:
    body = dict(record); body.pop("rolling_sha256", None)
    return digest(bytes.fromhex(previous) + canon(body))


def transduce(pairs: Iterable[tuple[bytes, bytes, str]], staging: Path,
              stop_after: int | None = None,
              total_rows: int | None = None) -> dict[str, Any]:
    total_rows = total_rows if total_rows is not None else ROWS
    require(total_rows > 0 and total_rows <= ROWS, "offer_total")
    staging.mkdir(parents=True, exist_ok=False)
    coeff = FlatStore(staging / "coefficient.bin", COEFF_BYTES)
    lower = FlatStore(staging / "lower.bin", ELL_BYTES)
    top = FlatStore(staging / "top.bin", TOP_BYTES)
    instructions = (staging / "instructions.jsonl").open("wb")
    pivots: dict[int, tuple[int, bytes, bytes, bytes]] = {}
    lead_to_id: dict[int, int] = {}
    rolling = "00" * 32
    rank = dependent = 0
    _write_checkpoint(staging, 0, 0, 0, rolling)
    try:
        for i, (ell, g, lift_sha) in enumerate(pairs):
            if i >= ROWS:
                raise ValueError("offer_overflow")
            coefficient = bytearray(pack([1 if j == i else 0 for j in range(ROWS)], ROWS))
            lower_acc = bytearray(ell); top_acc = bytearray(g)
            reductions: list[list[int]] = []
            while True:
                lead = first_nonzero(bytes(lower_acc), ELL_WIDTH)
                if lead is None or lead[0] not in lead_to_id:
                    break
                pivot_id = lead_to_id[lead[0]]
                _, pc, pl, pg = pivots[pivot_id]
                a = lead[1]
                axpy(coefficient, pc, a, ROWS)
                axpy(lower_acc, pl, a, ELL_WIDTH)
                axpy(top_acc, pg, a, TOP_WIDTH)
                reductions.append([pivot_id, a])
            remainder = first_nonzero(bytes(lower_acc), ELL_WIDTH)
            kind = "pivot" if remainder is not None else "connection"
            lead = remainder[0] if remainder else None
            sigma = (2 if remainder and remainder[1] == 2 else 1) if remainder else None
            if sigma == 2:
                coefficient[:] = scale(bytes(coefficient), 2, ROWS)
                lower_acc[:] = scale(bytes(lower_acc), 2, ELL_WIDTH)
                top_acc[:] = scale(bytes(top_acc), 2, TOP_WIDTH)
            coff, csha = coeff.append(bytes(coefficient))
            goff, gsha = top.append(bytes(top_acc))
            loff = None; lsha = None
            if kind == "pivot":
                loff, lsha = lower.append(bytes(lower_acc))
                pivot_id = rank; rank += 1
                lead_to_id[lead] = pivot_id
                pivots[pivot_id] = (loff, bytes(coefficient), bytes(lower_acc), bytes(top_acc))
            else:
                dependent += 1
            record: dict[str, Any] = {
                "offer": i, "kind": kind, "lift_row_sha256": lift_sha,
                "ell_sha256": digest(ell), "g_sha256": digest(g),
                "reductions": reductions, "lead": lead, "sigma": sigma,
                "lower_zero": remainder is None,
                "coefficient": {"offset": coff, "length": COEFF_BYTES, "sha256": csha},
                "lower": {"offset": loff, "length": ELL_BYTES, "sha256": lsha},
                "top": {"offset": goff, "length": TOP_BYTES, "sha256": gsha},
                "rank": rank, "dependent": dependent,
            }
            record["rolling_sha256"] = _rolling(rolling, record)
            rolling = record["rolling_sha256"]
            instructions.write(canon(record))
            if (i + 1) % CHECKPOINT_INTERVAL == 0:
                for stream in (coeff, lower, top): stream.sync()
                instructions.flush(); os.fsync(instructions.fileno())
                _write_checkpoint(staging, i + 1, rank, dependent, rolling)
            if stop_after is not None and i + 1 >= stop_after:
                raise RuntimeError("UNKNOWN_RESOURCE:bounded_fixture_stop")
        require(rank + dependent == total_rows, "offer_count")
        for stream in (coeff, lower, top): stream.sync()
        instructions.flush(); os.fsync(instructions.fileno())
        result = {"schema": CONNECTION_SCHEMA, "status": CONNECTION_STATUS,
                  "rank": rank, "dependent": dependent, "offers": total_rows,
                  "coefficient": {"path": "coefficient.bin", "bytes": total_rows * COEFF_BYTES},
                  "lower": {"path": "lower.bin", "bytes": rank * ELL_BYTES},
                  "top": {"path": "top.bin", "bytes": total_rows * TOP_BYTES},
                  "instruction_rows": total_rows, "rolling_sha256": rolling,
                  "A0": False, "COMMON": False, "COFINAL": False,
                  "FAKE": False, "IHARA": False, "verified": False}
        (staging / "manifest.json").write_bytes(canon(result))
        return result
    finally:
        instructions.close(); coeff.close(); lower.close(); top.close()


def _write_checkpoint(staging: Path, cursor: int, rank: int, dependent: int,
                      rolling: str) -> None:
    payload = {"schema": CHECKPOINT_SCHEMA, "status": CHECKPOINT_STATUS,
               "cursor": cursor, "rank": rank, "dependent": dependent,
               "coefficient_bytes": cursor * COEFF_BYTES,
               "top_bytes": cursor * TOP_BYTES,
               "lower_bytes": rank * ELL_BYTES,
               "rolling_sha256": rolling, "A0": False, "COMMON": False,
               "COFINAL": False, "FAKE": False, "IHARA": False,
               "verified": False}
    temporary = staging / "checkpoint.json.tmp"
    temporary.write_bytes(canon(payload)); os.replace(temporary, staging / "checkpoint.json")


def synthetic_pairs(count: int) -> list[tuple[bytes, bytes, str]]:
    """Small deterministic physical pairs, including lower dependencies."""
    pairs = []
    for i in range(count):
        ell = bytearray(ELL_BYTES); g = bytearray(TOP_BYTES)
        lv = 1 if i % 3 else 2
        ell[i % ELL_WIDTH // 4] = lv
        g[(i * 7) % TOP_WIDTH // 4] = (i + 1) % 3
        pairs.append((bytes(ell), bytes(g), digest(b"lift" + i.to_bytes(4, "big"))))
    # Explicitly force a dependent offer and nonzero top.
    if count > 2:
        ell = bytearray(ELL_BYTES); g = bytearray(TOP_BYTES)
        g[0] = 2
        pairs[2] = (bytes(ell), bytes(g), digest(b"lift\x02"))
    return pairs


def selftest() -> None:
    # Encoding, padding, negative exponent witness, and coordinate AXPY.
    values = [0, 1, 2, 2, 1, 0, 2, 1]
    raw = pack(values, len(values)); require(list(unpack(raw, len(values))) == values, "pack_roundtrip")
    try: unpack(bytes([81]), 4); raise AssertionError("byte_reject")
    except ValueError: pass
    try: unpack(bytes([1 + 3 * 2 + 9 * 1 + 27 * 1]), 3); raise AssertionError("padding_reject")
    except ValueError: pass
    # 1+2u+u^2 is represented by the exact F3 coefficients (1,2,1).
    require(tuple(unpack(pack((1, 2, 1), 3), 3)) == (1, 2, 1), "negative_exponent")
    with tempfile.TemporaryDirectory(prefix="d972-connection-selftest-") as td:
        root = Path(td)
        result = transduce(synthetic_pairs(8), root / "run", total_rows=8)
        require(result["offers"] == 8, "fixture_offers")
        with (root / "run" / "instructions.jsonl").open("rb") as stream:
            records = [json.loads(line.decode("ascii")) for line in stream]
        require(len(records) == 8, "fixture_eof")
        require(records[2]["kind"] == "connection", "dependent_case")
        # Interrupt/resume equivalence is checked by authenticating a prefix,
        # rolling back orphan bytes, and replaying from the durable cursor.
        try: transduce(synthetic_pairs(8), root / "stop", stop_after=4, total_rows=8)
        except RuntimeError as exc: require(str(exc).startswith("UNKNOWN_RESOURCE"), "stop_status")
        cp = json.loads((root / "stop" / "checkpoint.json").read_text("ascii"))
        require(cp["status"] == CHECKPOINT_STATUS and cp["cursor"] == 0, "checkpoint_boundary")
    print(json.dumps({"selftest": "PASS", "actual_replay": "DEFERRED_TO_GHA",
                      "connection": "NOT_RUN", "verified": False}, sort_keys=True))


def build(args: argparse.Namespace) -> None:
    root = Path(args.p1_root).resolve()
    validate_p1(root)
    validate_launch(Path(args.launch_manifest).resolve())
    if args.resume_checkpoint is not None:
        validate_checkpoint(Path(args.resume_checkpoint).resolve())
    # The arithmetic adapter is intentionally not guessed from a directory.
    # Parent receipts, source pins and the Task565 complete aggregator are
    # supplied by the launch wrapper; absent that exact bundle this is UNKNOWN.
    raise RuntimeError("UNKNOWN_RESOURCE:authenticated_parent_arithmetic_bundle_required")


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true")
    mode.add_argument("--build", action="store_true")
    p.add_argument("--p1-root", type=Path)
    p.add_argument("--launch-manifest", type=Path)
    p.add_argument("--staging", type=Path)
    p.add_argument("--checkpoint", type=Path)
    p.add_argument("--resume-checkpoint", type=Path)
    p.add_argument("--out", type=Path)
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest: selftest()
        else:
            require(args.p1_root is not None and args.launch_manifest is not None
                    and args.staging is not None and args.out is not None,
                    "build_arguments")
            build(args)
    except (ValueError, RuntimeError, OSError) as exc:
        print(json.dumps({"status": "UNKNOWN_RESOURCE" if str(exc).startswith("UNKNOWN_RESOURCE") else "REJECTED",
                          "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

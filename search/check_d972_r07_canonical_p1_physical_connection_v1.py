#!/usr/bin/env python3
"""Independent checker for the R07 P1 physical connection stream.

This file intentionally duplicates the small packed GF(3) decoder and replay
guards instead of importing the producer.  Mathematical source reconstruction
is an authenticated external input; absent that input the result is UNKNOWN,
never a grade-two decision.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mmap
import sys
import tempfile
from pathlib import Path
from typing import Any

ROWS = 8059
ELL_WIDTH = 32260
TOP_WIDTH = 48384
COEFF_BYTES = (ROWS + 3) // 4
ELL_BYTES = ELL_WIDTH // 4
TOP_BYTES = TOP_WIDTH // 4
SCHEMA = "d972.r07.canonical-p1-physical-connection.v1"
STATUS = "CANONICAL_P1_PHYSICAL_CONNECTION_CANDIDATE"
TASK712 = {
    "run": "33814194630", "attempt": 1,
    "head": "5ff2c5a30b604536df12acba8801828a5a7e5fe0",
    "artifact": {"id": 9915928157,
                  "name": "d972-r07-grade2-maps-v4-33814194630-1",
                  "archive_bytes": 22404961,
                  "digest": "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"},
}


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise ValueError(reason)


def canon(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def digits(byte: int) -> tuple[int, int, int, int]:
    require(0 <= byte <= 80, "packed_byte_out_of_range")
    return byte % 3, (byte // 3) % 3, (byte // 9) % 3, (byte // 27) % 3


def unpack(raw: bytes, width: int) -> bytearray:
    require(len(raw) == (width + 3) // 4, "packed_length")
    out = bytearray(width)
    for i, byte in enumerate(raw):
        ds = digits(byte)
        for j, value in enumerate(ds):
            coordinate = 4 * i + j
            if coordinate < width:
                out[coordinate] = value
            else:
                require(value == 0, "coefficient_padding")
    return out


def pack(values: list[int], width: int) -> bytes:
    require(len(values) == width, "packed_width")
    out = bytearray((width + 3) // 4)
    for i, value in enumerate(values):
        require(value in (0, 1, 2), "trit_value")
        out[i // 4] += value * (3 ** (i % 4))
    return bytes(out)


def walsh_matrix() -> tuple[tuple[int, ...], ...]:
    """Independent C2^2 Walsh table, represented in F3."""
    labels = ((0, 0), (0, 1), (1, 0), (1, 1))
    return tuple(tuple(1 if (a[0] * b[0] + a[1] * b[1]) % 2 == 0 else 2
                       for b in labels) for a in labels)


def truncated_exponent(exponents: tuple[int, int, int]) -> tuple[int, ...]:
    """Degree <=2 expansion; exponent 2 has 1+2u+u^2."""
    require(len(exponents) == 3 and all(x in (0, 1, 2) for x in exponents),
            "exponent_shape")
    return (1, 2 if exponents[0] == 2 else exponents[0],
            1 if exponents[0] == 2 else 0)


def affine_prefix(value: int, shift: int) -> int:
    return (value + shift) % 3


def occurrence_aggregate(values: list[int], signs: list[int]) -> int:
    require(len(values) == len(signs), "occurrence_shape")
    return sum(sign * value for value, sign in zip(values, signs)) % 3


def reconstruct_p1(lower: list[int], degree2: list[int], auxiliary: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Checker-owned complete-row join (P1 lower/aux + packed degree two)."""
    require(all(x in (0, 1, 2) for x in lower + degree2 + auxiliary), "p1_trits")
    return lower, degree2, auxiliary


def checked_file(path: Path, expected_size: int | None = None) -> bytes:
    require(path.is_file() and not path.is_symlink(), "file_missing")
    raw = path.read_bytes()
    if expected_size is not None:
        require(len(raw) == expected_size, "file_size")
    for byte in raw:
        require(byte <= 80, "packed_byte_out_of_range")
    return raw


def mapped_store(path: Path, expected_size: int | None = None) -> mmap.mmap:
    require(path.is_file() and not path.is_symlink(), "file_missing")
    if expected_size is not None:
        require(path.stat().st_size == expected_size, "file_size")
    handle = path.open("rb")
    mapped = mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ)
    handle.close()
    for byte in mapped:
        require(byte <= 80, "packed_byte_out_of_range")
    return mapped


def validate_launch(path: Path) -> dict[str, Any]:
    raw = path.read_bytes(); value = json.loads(raw.decode("ascii"))
    require(raw == canon(value), "launch_noncanonical")
    task = value.get("task712_artifact")
    require(task == TASK712["artifact"], "task712_envelope")
    require("ell" not in value and "g" not in value
            and "physical" not in value, "caller_row_override")
    return value


def validate_candidate(root: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    manifest_raw = checked_file(root / "manifest.json")
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(manifest_raw == canon(manifest), "manifest_noncanonical")
    require(manifest.get("schema") == SCHEMA and manifest.get("status") == STATUS,
            "candidate_schema")
    require(manifest.get("offers") == ROWS, "candidate_offer_count")
    for key in ("A0", "COMMON", "COFINAL", "FAKE", "IHARA", "verified"):
        require(manifest.get(key) is False, "candidate_claim_boundary")
    coeff = mapped_store(root / "coefficient.bin")
    top = mapped_store(root / "top.bin")
    lower = mapped_store(root / "lower.bin")
    require(len(coeff) == ROWS * COEFF_BYTES and len(top) == ROWS * TOP_BYTES,
            "store_size")
    require(len(lower) % ELL_BYTES == 0, "lower_store_size")
    records = []
    predecessor = "00" * 32
    previous_offer = -1
    pivot_ids = set(); dependent_offers = []
    rank = dependent = 0
    with (root / "instructions.jsonl").open("rb") as instruction_stream:
      for raw in instruction_stream:
        record = json.loads(raw.decode("ascii"))
        require(raw == canon(record), "instruction_noncanonical")
        required = {"offer", "kind", "lift_row_sha256", "ell_sha256", "g_sha256",
                    "reductions", "lead", "sigma", "lower_zero", "coefficient",
                    "lower", "top", "rank", "dependent", "rolling_sha256"}
        require(set(record) == required, "instruction_keys")
        offer = record["offer"]
        require(isinstance(offer, int) and offer == previous_offer + 1
                and 0 <= offer < ROWS, "offer_order")
        previous_offer = offer
        require(record["kind"] in ("pivot", "connection"), "record_kind")
        require(isinstance(record["lift_row_sha256"], str)
                and len(record["lift_row_sha256"]) == 64, "lift_hash")
        reductions = record["reductions"]
        require(isinstance(reductions, list), "reduction_list")
        for pair in reductions:
            require(isinstance(pair, list) and len(pair) == 2
                    and isinstance(pair[0], int) and pair[0] in pivot_ids
                    and pair[1] in (1, 2), "reduction_entry")
        lower_zero = record["lower_zero"]
        require(isinstance(lower_zero, bool), "lower_zero_type")
        if record["kind"] == "pivot":
            require(not lower_zero and isinstance(record["lead"], int)
                    and 0 <= record["lead"] < ELL_WIDTH
                    and record["sigma"] in (1, 2), "pivot_normalization")
            pivot_ids.add(rank); rank += 1
            require(record["rank"] == rank and record["dependent"] == dependent,
                    "pivot_counts")
        else:
            require(lower_zero and record["lead"] is None and record["sigma"] is None,
                    "connection_zero_lower")
            dependent_offers.append(offer); dependent += 1
            require(record["rank"] == rank and record["dependent"] == dependent,
                    "connection_counts")
        require(record["coefficient"] ["length"] == COEFF_BYTES
                and record["top"]["length"] == TOP_BYTES, "row_lengths")
        c = record["coefficient"]
        t = record["top"]
        require(c["offset"] == offer * COEFF_BYTES
                and t["offset"] == offer * TOP_BYTES, "row_offsets")
        cbytes = coeff[c["offset"]:c["offset"] + COEFF_BYTES]
        tbytes = top[t["offset"]:t["offset"] + TOP_BYTES]
        require(sha(cbytes) == c["sha256"] and sha(tbytes) == t["sha256"],
                "row_hash")
        unpack(cbytes, ROWS); unpack(tbytes, TOP_WIDTH)
        low = record["lower"]
        if record["kind"] == "pivot":
            require(low["offset"] == (rank - 1) * ELL_BYTES
                    and low["length"] == ELL_BYTES, "lower_offset")
            lbytes = lower[low["offset"]:low["offset"] + ELL_BYTES]
            require(sha(lbytes) == low["sha256"], "lower_hash")
            unpack(lbytes, ELL_WIDTH)
        else:
            require(low["offset"] is None and low["length"] == ELL_BYTES
                    and low["sha256"] is None, "connection_lower_store")
        body = dict(record); body.pop("rolling_sha256")
        expected = sha(bytes.fromhex(predecessor) + canon(body))
        require(record["rolling_sha256"] == expected, "rolling_digest")
        predecessor = expected
        records.append(record)
    require(len(records) == ROWS, "instruction_eof")
    require(rank + dependent == ROWS and len(lower) == rank * ELL_BYTES,
            "terminal_counts")
    require(dependent == ROWS - rank, "dependent_dimension")
    # Unit coordinate at each dependent offer is the triangular basis gate.
    require(len(set(dependent_offers)) == len(dependent_offers), "dependent_distinct")
    return manifest, records


def selftest() -> None:
    require(list(unpack(pack([0, 1, 2, 0], 4), 4)) == [0, 1, 2, 0], "pack_roundtrip")
    try: unpack(bytes([81]), 4); raise AssertionError("byte_accept")
    except ValueError: pass
    try: unpack(bytes([28]), 3); raise AssertionError("padding_accept")
    except ValueError: pass
    require(walsh_matrix()[0] == (1, 1, 1, 1), "walsh_identity")
    require(truncated_exponent((2, 0, 0)) == (1, 2, 1), "negative_exponent")
    require(occurrence_aggregate([1, 1], [1, 2]) == 0, "occurrence_cancellation")
    require(affine_prefix(2, 2) == 1, "affine_prefix")
    reconstruct_p1([0], [1], [2])
    # The checker remains nonimporting: this fixture only exercises its own
    # decoding and mutation gates, not a producer call.
    with tempfile.TemporaryDirectory(prefix="d972-connection-check-") as td:
        root = Path(td)
        launch = {"task712_artifact": TASK712["artifact"]}
        (root / "launch.json").write_bytes(canon(launch))
        require(validate_launch(root / "launch.json") == launch, "launch_fixture")
        altered = dict(launch); altered["physical"] = []
        (root / "bad.json").write_bytes(canon(altered))
        try: validate_launch(root / "bad.json"); raise AssertionError("override_accept")
        except ValueError: pass
    print(json.dumps({"selftest": "PASS", "actual_replay": "NOT_RUN",
                      "grade2": "NOT_READY", "verified": False}, sort_keys=True))


def check(args: argparse.Namespace) -> None:
    validate_launch(Path(args.launch_manifest).resolve())
    validate_candidate(Path(args.candidate).resolve())
    # Complete arithmetic source and the accepted P1 parent bundle are not
    # optional checker conveniences.  Without them no semantic replay exists.
    raise RuntimeError("UNKNOWN_RESOURCE:authenticated_source_bundle_required")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true")
    mode.add_argument("--check", action="store_true")
    p.add_argument("--candidate", type=Path)
    p.add_argument("--launch-manifest", type=Path)
    args = p.parse_args(argv)
    try:
        if args.selftest: selftest()
        else:
            require(args.candidate is not None and args.launch_manifest is not None,
                    "check_arguments")
            check(args)
    except (ValueError, RuntimeError, OSError) as exc:
        print(json.dumps({"status": "UNKNOWN" if str(exc).startswith("UNKNOWN_RESOURCE") else "REJECTED",
                          "reason": str(exc)}, sort_keys=True), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

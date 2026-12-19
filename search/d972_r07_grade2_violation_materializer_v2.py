#!/usr/bin/env python3
"""Bounded v534/v535 grade-two violation materializer and physical owner.

The executable has two deliberately separate boundaries.  ``materialize_violation``
reconstructs one v531 source defect, applies the named raw-dual word in the
forward direction, and emits the exact v534 RawMaterialization receipt.
``insert_physical`` then reduces that row against the current file-backed
separator span and commits one v534 PhysicalPivot atomically.  The production
P1/Task554 launch is intentionally not guessed when it is absent; the public
fixture is small and exists only to exercise the durable contracts.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LIVE_SCHEMA = "d972.r07.targeted-grade2.scalar-live.v15"
MATERIALIZER_SCHEMA = "d972.r07.grade2.violation-materializer.v2"
BASE_SCHEMA = "d972.r07.targeted-grade2-owner-generated-join.v7"
TASK712_MANIFEST_SHA = "48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47"
TASK712_ARCHIVE_SHA = "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"
TASK712_WORKFLOW_SCHEMA = "d972.r07.grade2.forward-adjoint-maps.v4.workflow-receipt"
TASK712_CHECKER_SCHEMA = "d972.r07.grade2.forward-adjoint-maps.v3.checker"
TASK712_MARKER = "R07_GRADE2_FORWARD_ADJOINT_MAPS_V4_CHECKER_PASS"
TASK712_COMMIT = "5ff2c5a30b604536df12acba8801828a5a7e5fe0"
TASK712_PRODUCER_SHA = "7d6243901ef34b5c00e56e7be517beb8775fe83aedd277b23c4ed4fb29a72b84"
TASK712_CHECKER_SHA = "7ba94ee884db49bbe42d11a84228a6bdf7c88a3918407928af90c71b65fe4a29"
TASK712_WORKFLOW_BYTES = 1034
TASK712_WORKFLOW_SHA = "3fc967d6851b03bcb5c6d9c662c05a5c32d80028b698c925b313fa9ae9cc68c8"
TASK712_CHECKER_BYTES = 1133
TASK712_CHECKER_RECEIPT_SHA = "3d9dc1a40c37a91d00b114f166128a08281badd1a4cb0735008cbd1b3e7b3160"
WORD_FILE = "scratchpad/a0_paper_words_v1.json"
WORD_SHA = "90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893"
WORD_RELATOR_SHA = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
ACTORS = (1, -1, 2, -2)
CHARACTERS = ((0, 0), (0, 1), (1, 0), (1, 1))
SOURCE_WIDTH = 36_288
SOURCE_PACKED_BYTES = SOURCE_WIDTH // 4
P1_ROW_TRITS = SOURCE_WIDTH * 4
P1_ROW_BYTES = P1_ROW_TRITS // 4
P1_ROWS = 8_059
PHYSICAL_WIDTH = 48_384
PHYSICAL_PACKED_BYTES = PHYSICAL_WIDTH // 4
LOWER_WIDTH = 96_776
LOWER_PACKED_BYTES = LOWER_WIDTH // 4
SCALAR_ORIGINS = 32_280
PRODUCTION_SEGMENTS = (0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059)
FIXTURE_SEGMENTS = (0, 2, 4, 6, 8, 10, 12, 14, 16)
SEED_OO = (((1,), (2,)), ((1,), (-1, -2)), ((2,), (-1, -2)),
           ((-2, -1), (1,)), ((1,), (2,)), ((-2, -1), (2,)))
SEED_PURE_WORDS = {
    (0, 0): (),
    (0, 1): (-2, -2, -2, -2, -2, -2, -2, -2, -2),
    (1, 0): (-2, -2, 1, 1, 2, 1, 2, 1, 1),
    (1, 1): (-2, -2, -2, -1, -2, -1, -1, -1, -2, -1),
}
SEED_MONOMIALS = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
                  (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0),
                  (0, 1, 1), (0, 0, 2))
SEED_MONOMIAL_INDEX = {value: index for index, value in enumerate(SEED_MONOMIALS)}
SEED_DEGREE2_PRODUCT = [[-1] * 10 for _ in range(10)]
for _left_index, _left_monomial in enumerate(SEED_MONOMIALS):
    for _right_index, _right_monomial in enumerate(SEED_MONOMIALS):
        _sum = tuple(_left_monomial[index] + _right_monomial[index]
                     for index in range(3))
        if sum(_sum) <= 2 and all(index <= 2 for index in _sum):
            SEED_DEGREE2_PRODUCT[_left_index][_right_index] = SEED_MONOMIAL_INDEX[_sum]


class NotReady(RuntimeError):
    pass


class UnknownResource(RuntimeError):
    pass


CALLS: dict[str, int] = {
    "task712_tables": 0,
    "separator_rows": 0,
    "p1_sequential_rows": 0,
    "p1_positioned_reads": 0,
    "raw_edges": 0,
    "forward_T_edges": 0,
    "forward_B_calls": 0,
    "lower_coordinates": 0,
    "projector_calls": 0,
    "physical_rows": 0,
    "physical_pivots": 0,
    "lower_positioned_reads": 0,
    "projector_resolutions": 0,
    "noncommuting_controls": 0,
}


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise RuntimeError(reason)


def plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def digest_string(value: Any, reason: str) -> None:
    require(isinstance(value, str) and len(value) == 64 and
            all(char in "0123456789abcdef" for char in value), reason)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def sealed(schema: str, body: dict[str, Any]) -> dict[str, Any]:
    value = {"schema": schema, **body}
    value["sha256"] = sha(canonical(value))
    return value


def regular(path: Path) -> os.stat_result:
    info = path.lstat()
    require(not path.is_symlink() and path.is_file(), "unsafe_file:" + str(path))
    return info


def read_json(path: Path, cap: int, reason: str) -> tuple[Any, bytes]:
    info = regular(path)
    if info.st_size > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    raw = path.read_bytes()
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError(reason + ":json") from exc
    require(canonical(value) == raw, reason + ":canonical")
    return value, raw


def receipt_bytes(root: Path, receipt: Any, cap: int, reason: str) -> bytes:
    require(isinstance(receipt, dict) and set(receipt) ==
            {"file", "bytes", "sha256"}, reason + ":receipt")
    name = receipt["file"]
    require(isinstance(name, str) and name and Path(name).name == name,
            reason + ":filename")
    require(plain_int(receipt["bytes"]) and receipt["bytes"] >= 0,
            reason + ":bytes")
    digest_string(receipt["sha256"], reason + ":digest_shape")
    if receipt["bytes"] > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    path = root / name
    require(regular(path).st_size == receipt["bytes"], reason + ":size")
    data = path.read_bytes()
    require(sha(data) == receipt["sha256"], reason + ":digest")
    return data


def write_bytes(root: Path, name: str, data: bytes) -> dict[str, Any]:
    path = root / name
    path.write_bytes(data)
    return {"file": name, "bytes": len(data), "sha256": sha(data)}


def write_json(root: Path, name: str, value: Any) -> dict[str, Any]:
    return write_bytes(root, name, canonical(value))


def pack_trits(row: np.ndarray) -> bytes:
    value = np.asarray(row, dtype=np.uint8).reshape(-1)
    require(value.size % 4 == 0 and not np.any(value > 2), "dense_row")
    weights = np.asarray((1, 3, 9, 27), dtype=np.uint16)
    return np.sum(value.reshape(-1, 4).astype(np.uint16) * weights,
                  axis=1).astype(np.uint8).tobytes()


def unpack_trits(raw: bytes, width: int) -> np.ndarray:
    require(type(raw) is bytes and len(raw) * 4 == width, "packed_width")
    packed = np.frombuffer(raw, dtype=np.uint8)
    require(not np.any(packed > 80), "packed_digit")
    result = np.empty(width, dtype=np.uint8)
    for index, item in enumerate(packed):
        number = int(item)
        result[4 * index:4 * index + 4] = (
            number % 3, (number // 3) % 3, (number // 9) % 3,
            (number // 27) % 3)
    return result


def dot_mod3(left: np.ndarray, right: np.ndarray) -> int:
    a = np.asarray(left, dtype=np.uint8).reshape(-1)
    b = np.asarray(right, dtype=np.uint8).reshape(-1)
    require(a.size == b.size and not np.any(a > 2) and not np.any(b > 2),
            "dot_shape")
    return int(np.sum(a.astype(np.uint16) * b.astype(np.uint16)) % 3)


def add_scaled(destination: np.ndarray, source: np.ndarray, scalar: int) -> None:
    require(scalar in (1, 2), "add_scalar")
    destination[:] = ((destination.astype(np.uint16) +
                       scalar * source.astype(np.uint16)) % 3).astype(np.uint8)


def normalize_terms(entries: Iterable[Iterable[int]], bound: int) -> list[list[int]]:
    values: dict[int, int] = {}
    for item in entries:
        pair = list(item)
        require(len(pair) == 2 and plain_int(pair[0]) and plain_int(pair[1]) and
                0 <= pair[0] < bound and pair[1] in (1, 2), "relation_term")
        values[pair[0]] = (values.get(pair[0], 0) + pair[1]) % 3
    return [[index, values[index]] for index in sorted(values) if values[index]]


def apply_sparse(entries: Iterable[Iterable[int]], source_width: int,
                 destination_width: int, vector: np.ndarray) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1)
    require(value.size == source_width and not np.any(value > 2), "map_width")
    output = np.zeros(destination_width, dtype=np.uint8)
    for source, destination, coefficient in entries:
        require(plain_int(source) and plain_int(destination) and
                0 <= source < source_width and 0 <= destination < destination_width and
                coefficient in (1, 2), "map_entry")
        output[destination] = (int(output[destination]) +
                               coefficient * int(value[source])) % 3
    return output


def apply_adjoint(entries: Iterable[Iterable[int]], source_width: int,
                  destination_width: int, vector: np.ndarray) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1)
    require(value.size == destination_width and not np.any(value > 2),
            "adjoint_width")
    output = np.zeros(source_width, dtype=np.uint8)
    for source, destination, coefficient in entries:
        output[source] = (int(output[source]) + coefficient *
                          int(value[destination])) % 3
    return output


def table_line(value: Iterable[int]) -> bytes:
    row = list(value)
    require(len(row) == 3 and all(plain_int(x) for x in row), "table_entry")
    return (json.dumps(row, separators=(",", ":"), ensure_ascii=True) +
            "\n").encode("ascii")


def read_table(path: Path, receipt: dict[str, Any]) -> list[tuple[int, int, int]]:
    data = path.read_bytes()
    require(len(data) == receipt["bytes"] and sha(data) == receipt["sha256"],
            "task712_table_digest")
    body = bytearray()
    entries: list[tuple[int, int, int]] = []
    previous: tuple[int, int] | None = None
    marker: Any = None
    lines = data.splitlines(keepends=True)
    require(lines and all(line.endswith(b"\n") for line in lines),
            "task712_table_eof")
    for position, line in enumerate(lines):
        try:
            value = json.loads(line.decode("ascii"))
        except (UnicodeError, ValueError) as exc:
            raise RuntimeError("task712_table_json") from exc
        if isinstance(value, dict):
            require(position == len(lines) - 1 and marker is None and
                    set(value) == {"body_bytes", "body_sha256", "count", "eof"} and
                    value["eof"] is True and canonical(value) == line,
                    "task712_table_eof")
            marker = value
            continue
        require(isinstance(value, list) and len(value) == 3 and
                all(plain_int(x) for x in value), "task712_table_record")
        row = tuple(int(x) for x in value)
        require(row[2] in (1, 2) and 0 <= row[0] < receipt["source_width"] and
                0 <= row[1] < receipt["destination_width"], "task712_table_semantics")
        require(previous is None or row[:2] > previous, "task712_table_order")
        require(table_line(row) == line, "task712_table_canonical")
        entries.append(row)
        body.extend(line)
        previous = row[:2]
    require(marker is not None and marker["body_bytes"] == len(body) and
            marker["count"] == len(entries) and
            marker["body_sha256"] == sha(bytes(body)) and
            receipt["entry_count"] == len(entries) and
            receipt["body_bytes"] == len(body) and
            receipt["body_sha256"] == sha(bytes(body)) and receipt["eof"] is True,
            "task712_table_body")
    return entries


def read_task712(parent: Any, character: int) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) ==
            {"root", "run_id", "run_attempt", "artifact_id", "artifact_digest"},
            "task712_envelope_keys")
    require(parent["run_id"] == 33814194630 and parent["run_attempt"] == 1 and
            parent["artifact_id"] == 9915928157 and
            parent["artifact_digest"] == TASK712_ARCHIVE_SHA, "task712_acquisition")
    root = Path(parent["root"]).absolute()
    data_root = root / "r07-grade2-maps-v4"
    require(data_root.is_dir(), "task712_root")
    manifest_path = data_root / "manifest.json"
    manifest_raw = manifest_path.read_bytes()
    require(len(manifest_raw) == 24277 and sha(manifest_raw) == TASK712_MANIFEST_SHA,
            "task712_manifest_pin")
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(canonical(manifest) == manifest_raw and
            manifest.get("schema") == "d972.r07.grade2.forward-adjoint-maps.v3" and
            manifest.get("marker") == "R07_GRADE2_FORWARD_ADJOINT_MAPS_V3_CANDIDATE",
            "task712_manifest")
    workflow, workflow_raw = read_json(root / "r07-grade2-maps-v4-receipt.json",
                                       1 << 20, "task712_workflow")
    checker, checker_raw = read_json(root / "r07-grade2-maps-v4-checker.json",
                                     1 << 20, "task712_checker")
    require(len(workflow_raw) == TASK712_WORKFLOW_BYTES and
            sha(workflow_raw) == TASK712_WORKFLOW_SHA and
            len(checker_raw) == TASK712_CHECKER_BYTES and
            sha(checker_raw) == TASK712_CHECKER_RECEIPT_SHA, "task712_receipt_pin")
    workflow_keys = {"GRADE2_DECISION", "checker", "checker_process",
                     "checker_reported_elapsed_seconds", "checker_result_sha256",
                     "claim_flags", "commit_sha", "entry_count", "manifest_sha256",
                     "map_count", "producer", "producer_process",
                     "producer_reported_elapsed_seconds", "run_attempt", "run_id",
                     "schema", "table_count", "verified"}
    checker_keys = {"ACTUAL_MAP_BUILD", "checker_sha256", "claim_flags",
                    "elapsed_seconds", "entries_checked", "GRADE2_DECISION", "marker",
                    "occurrence_triples", "prefix_sha256", "producer_manifest_sha256",
                    "producer_sha256", "schema", "source_dimensions",
                    "structural_identities", "tables_checked", "terminal", "verified"}
    require(set(workflow) == workflow_keys and set(checker) == checker_keys,
            "task712_receipt_keys")
    flags = {"A0": False, "COMMON": False, "COMPATIBLE_LIFT": False, "FAKE": False,
             "IHARA": False, "independent_checker": False, "precision2": False,
             "verified": False}
    require(workflow["schema"] == TASK712_WORKFLOW_SCHEMA and
            workflow["run_id"] == 33814194630 and workflow["run_attempt"] == 1 and
            workflow["commit_sha"] == TASK712_COMMIT and
            workflow["manifest_sha256"] == TASK712_MANIFEST_SHA and
            workflow["producer"] == {"bytes": 46179, "sha256": TASK712_PRODUCER_SHA} and
            workflow["checker"] == {"bytes": 49643, "sha256": TASK712_CHECKER_SHA} and
            workflow["table_count"] == 40 and workflow["map_count"] == 20 and
            workflow["entry_count"] == 1451520 and workflow["verified"] is False and
            workflow["claim_flags"] == flags and
            workflow["checker_result_sha256"] == sha(checker_raw), "task712_workflow")
    require(checker["schema"] == TASK712_CHECKER_SCHEMA and
            checker["terminal"] == TASK712_MARKER and checker["marker"] == TASK712_MARKER and
            checker["producer_manifest_sha256"] == TASK712_MANIFEST_SHA and
            checker["producer_sha256"] == TASK712_PRODUCER_SHA and
            checker["checker_sha256"] == TASK712_CHECKER_SHA and
            checker["entries_checked"] == 1451520 and checker["tables_checked"] == 40 and
            checker["source_dimensions"] == {"P": PHYSICAL_WIDTH, "V_a": SOURCE_WIDTH} and
            checker["verified"] is False and checker["claim_flags"] == flags,
            "task712_checker")
    require(plain_int(character) and 0 <= character < 4, "task712_character")
    files = manifest.get("output_roster")
    require(isinstance(files, list) and set(files) == {item.name for item in data_root.iterdir()},
            "task712_roster")
    records = {item.get("file"): item for item in manifest.get("tables", [])
               if isinstance(item, dict)}
    require(len(records) == 40, "task712_table_roster")
    wanted = ([f"B_fwd_a{character}.jsonl"] +
              [f"T_fwd_a{character}_t{slot}.jsonl" for slot in range(4)] +
              [f"B_adj_a{character}.jsonl"] +
              [f"T_adj_a{character}_t{slot}.jsonl" for slot in range(4)])
    result: dict[str, Any] = {"manifest_sha256": sha(manifest_raw), "forward": {},
                              "adjoint": {}, "identity": {}, "receipts": {},
                              "manifest": manifest}
    for name in wanted:
        record = records.get(name)
        require(isinstance(record, dict), "task712_used_receipt")
        is_b = name.startswith("B_")
        keys = {"file", "schema", "source_width", "destination_width", "entry_count",
                "body_bytes", "body_sha256", "bytes", "sha256", "eof", "encoding",
                "map_kind", "map_direction", "character"}
        if not is_b:
            keys.add("actor")
        require(set(record) == keys and record["file"] == name and
                record["schema"] == "d972.r07.grade2.forward-adjoint-maps.v3.sparse-jsonl" and
                record["encoding"] == "jsonl-triples-utf8-lf" and
                record["map_kind"] == ("B" if is_b else "T") and
                record["map_direction"] == ("forward" if "_fwd_" in name else "adjoint") and
                record["character"] == character, "task712_record_semantics")
        if is_b:
            require(record["source_width"] == (SOURCE_WIDTH if "_fwd_" in name else PHYSICAL_WIDTH) and
                    record["destination_width"] == (PHYSICAL_WIDTH if "_fwd_" in name else SOURCE_WIDTH),
                    "task712_B_dimensions")
            key: Any = "B"
        else:
            actor = record["actor"]
            require(plain_int(actor) and actor in ACTORS and
                    name.endswith(f"_t{ACTORS.index(actor)}.jsonl") and
                    record["source_width"] == SOURCE_WIDTH and record["destination_width"] == SOURCE_WIDTH,
                    "task712_T_dimensions")
            key = actor
        entries = read_table(data_root / name, record)
        direction = "forward" if "_fwd_" in name else "adjoint"
        result[direction][key] = entries
        result["receipts"][name] = record
        result["identity"][direction + ":" + str(key)] = name + ":" + record["sha256"]
        CALLS["task712_tables"] += 1
    require(set(result["forward"]) == {"B", *ACTORS} and
            set(result["adjoint"]) == {"B", *ACTORS}, "task712_used_roster")
    for key in result["forward"]:
        expected = sorted((destination, source, coefficient)
                          for source, destination, coefficient in result["forward"][key])
        require(result["adjoint"][key] == expected, "task712_transpose")
    return result


def _fixture_universe(value: Any) -> dict[str, Any]:
    expected = {"schema", "fixture", "rows", "p1_row_trits", "p1_row_bytes",
                "segment_order", "old_ranks", "new_ranks", "scalar_origins"}
    require(isinstance(value, dict) and set(value) == expected and
            value["schema"] == MATERIALIZER_SCHEMA + ".reader-boundary.v1" and
            value["fixture"] is True and value["rows"] == 16 and
            value["p1_row_trits"] == P1_ROW_TRITS and value["p1_row_bytes"] == P1_ROW_BYTES and
            value["segment_order"] == list(FIXTURE_SEGMENTS) and
            value["old_ranks"] == [2, 2, 2, 2] and value["new_ranks"] == [2, 2, 2, 2] and
            value["scalar_origins"] == 108, "reader_boundary")
    return {"fixture": True, "rows": 16, "row_trits": P1_ROW_TRITS,
            "row_bytes": P1_ROW_BYTES, "segments": FIXTURE_SEGMENTS,
            "old_ranks": (2, 2, 2, 2), "new_ranks": (2, 2, 2, 2),
            "scalar_origins": 108}


def _lower_parent_keys() -> set[str]:
    return {"schema", "root", "manifest", "files", "sha256"}


def _lower_manifest_keys() -> set[str]:
    return {"schema", "task554_parent_sha256", "origin_count", "characters",
            "width", "row_bytes", "origin_rows", "p1_rows", "eof"}


def validate_lower_parent(parent: Any, base_task_parent: Any,
                          universe: dict[str, Any]) -> dict[str, Any]:
    """Authenticate the precision-one source and truncation streams.

    The lower vectors are payloads, not allocated constants.  Only metadata is
    retained; individual origin and P1 rows are read through a positioned
    reader when a Violation is materialized.
    """
    require(isinstance(parent, dict) and set(parent) == _lower_parent_keys() and
            parent["schema"] == MATERIALIZER_SCHEMA + ".precision-one-parent.v1",
            "lower_parent_keys")
    unsigned = dict(parent); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)), "lower_parent_seal")
    root = Path(parent["root"]).absolute()
    manifest_rec = parent["manifest"]
    manifest, manifest_raw = read_json(root / manifest_rec["file"], 1 << 24,
                                       "lower_manifest")
    require(manifest_rec == {"file": manifest_rec["file"],
                             "bytes": len(manifest_raw),
                             "sha256": sha(manifest_raw)} and
            set(manifest) == _lower_manifest_keys() and
            manifest["schema"] == MATERIALIZER_SCHEMA + ".precision-one-manifest.v1" and
            manifest["task554_parent_sha256"] == sha(canonical(base_task_parent)) and
            manifest["origin_count"] == 44 + 4 * universe["rows"] and
            manifest["characters"] == len(CHARACTERS) and
            manifest["width"] == LOWER_WIDTH and
            manifest["row_bytes"] == LOWER_PACKED_BYTES and manifest["eof"] is True,
            "lower_manifest_shape")
    expected: list[dict[str, Any]] = []
    for key in ("origin_rows", "p1_rows"):
        rec = manifest[key]
        require(isinstance(rec, dict) and set(rec) ==
                {"file", "bytes", "sha256", "rows", "row_width",
                 "row_bytes", "characters", "eof"} and
                Path(rec["file"]).name == rec["file"] and
                rec["row_width"] == LOWER_WIDTH and
                rec["row_bytes"] == LOWER_PACKED_BYTES and
                rec["characters"] == len(CHARACTERS) and rec["eof"] is True,
                "lower_stream_receipt")
        expected_rows = manifest["origin_count"] if key == "origin_rows" else universe["rows"]
        require(rec["rows"] == expected_rows and
                rec["bytes"] == rec["rows"] * len(CHARACTERS) * LOWER_PACKED_BYTES,
                "lower_stream_shape")
        expected.append({"file": rec["file"], "bytes": rec["bytes"],
                         "sha256": rec["sha256"]})
    require(isinstance(parent["files"], list) and
            sorted(parent["files"], key=lambda x: x["file"]) ==
            sorted(expected, key=lambda x: x["file"]), "lower_file_roster")
    for rec in expected:
        info = regular(root / rec["file"])
        require(info.st_size == rec["bytes"] and sha((root / rec["file"]).read_bytes()) ==
                rec["sha256"], "lower_stream_digest")
    require({x.name for x in root.iterdir()} ==
            {manifest_rec["file"], *(x["file"] for x in expected)},
            "lower_directory_roster")
    return {"root": root, "manifest": manifest,
            "manifest_sha256": sha(manifest_raw), "files": expected,
            "origin": manifest["origin_rows"], "p1": manifest["p1_rows"],
            "origin_count": manifest["origin_count"], "rows": universe["rows"]}


class LowerReader:
    """Positioned precision-one reader with one reusable packed buffer."""

    def __init__(self, lower: dict[str, Any]):
        self.lower = lower
        self.row_bytes = LOWER_PACKED_BYTES
        self.stride = len(CHARACTERS) * self.row_bytes
        self.origin_stream = (lower["root"] / lower["origin"]["file"]).open("rb")
        self.p1_stream = (lower["root"] / lower["p1"]["file"]).open("rb")
        self.buffer = bytearray(self.row_bytes)

    def row(self, kind: str, index: int, character: int) -> np.ndarray:
        require(kind in ("origin", "p1") and plain_int(index) and
                0 <= character < len(CHARACTERS), "lower_row_index")
        bound = self.lower["origin_count"] if kind == "origin" else self.lower["rows"]
        require(index < bound, "lower_row_bound")
        stream = self.origin_stream if kind == "origin" else self.p1_stream
        offset = (index * len(CHARACTERS) + character) * self.row_bytes
        stream.seek(offset)
        count = stream.readinto(self.buffer)
        require(count == self.row_bytes, "lower_row_eof")
        CALLS["lower_positioned_reads"] += 1
        return unpack_trits(bytes(self.buffer), LOWER_WIDTH)

    def close(self) -> None:
        self.origin_stream.close(); self.p1_stream.close()


def validate_base(path: Path) -> dict[str, Any]:
    launch, raw = read_json(path, 1 << 24, "base_launch")
    require(isinstance(launch, dict) and set(launch) ==
            {"schema", "reader_boundary", "rho2_parent", "p1_parent", "task554_parent",
             "precision_one_parent", "caps"} and
            launch["schema"] == BASE_SCHEMA, "base_launch_schema")
    caps = launch["caps"]
    require(isinstance(caps, dict) and set(caps) == {"manifest_bytes", "rho2_durable_bytes",
            "p1_durable_bytes", "task554_durable_bytes", "instruction_bytes", "resident_bytes"} and
            all(plain_int(value) and value >= 0 for value in caps.values()), "base_caps")
    universe = _fixture_universe(launch["reader_boundary"])
    rho_parent = launch["rho2_parent"]
    require(isinstance(rho_parent, dict) and set(rho_parent) == {"schema", "root", "manifest", "files"} and
            rho_parent["schema"] == MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "rho_parent")
    rho_root = Path(rho_parent["root"]).absolute()
    rho_manifest, rho_raw = read_json(rho_root / rho_parent["manifest"]["file"], 1 << 20,
                                       "rho_manifest")
    require(set(rho_manifest) == {"schema", "width", "packed_bytes", "rho2", "files"} and
            rho_manifest["schema"] == MATERIALIZER_SCHEMA + ".rho2-manifest.v1" and
            rho_manifest["width"] == PHYSICAL_WIDTH and rho_manifest["packed_bytes"] == PHYSICAL_PACKED_BYTES and
            rho_parent["manifest"] == {"file": rho_parent["manifest"]["file"],
                                        "bytes": len(rho_raw), "sha256": sha(rho_raw)} and
            rho_parent["files"] == rho_manifest["files"] and len(rho_parent["files"]) == 1,
            "rho_manifest")
    rho_packed = receipt_bytes(rho_root, rho_manifest["files"][0], PHYSICAL_PACKED_BYTES,
                               "rho_payload")
    require(rho_manifest["rho2"] == {"sha256": sha(rho_packed), "pairing_target": 1},
            "rho_digest")
    p1_parent = launch["p1_parent"]
    require(isinstance(p1_parent, dict) and set(p1_parent) == {"schema", "root", "manifest", "files"} and
            p1_parent["schema"] == MATERIALIZER_SCHEMA + ".p1.fixture.v1", "p1_parent")
    p1_root = Path(p1_parent["root"]).absolute()
    p1_manifest, p1_raw = read_json(p1_root / p1_parent["manifest"]["file"], caps["manifest_bytes"],
                                    "p1_manifest")
    require(set(p1_manifest) == {"schema", "rows", "row_trits", "row_bytes", "cache", "instruction",
                                 "ancestry_sha256"} and p1_manifest["schema"] == MATERIALIZER_SCHEMA + ".p1-manifest.v1" and
            p1_manifest["rows"] == universe["rows"] and p1_manifest["row_trits"] == P1_ROW_TRITS and
            p1_manifest["row_bytes"] == P1_ROW_BYTES and
            p1_parent["manifest"] == {"file": p1_parent["manifest"]["file"], "bytes": len(p1_raw),
                                       "sha256": sha(p1_raw)}, "p1_manifest")
    for item in (p1_manifest["cache"], p1_manifest["instruction"]):
        require(set(item) == {"path", "rows", "bytes", "sha256", "final_lf", "eof"} or
                set(item) == {"path", "rows", "bytes", "sha256", "final_lf", "eof", "final_head"},
                "p1_receipt_keys")
        require(item["rows"] == universe["rows"] and item["eof"] is True and item["final_lf"] is True,
                "p1_receipt_shape")
    require(p1_manifest["cache"]["path"] == "degree2.cache.bin" and
            p1_manifest["instruction"]["path"] == "instructions.jsonl" and
            len(p1_parent["files"]) == 2 and
            sorted(p1_parent["files"], key=lambda item: item["file"]) ==
            sorted([{"file": p1_manifest["cache"]["path"], "bytes": p1_manifest["cache"]["bytes"],
                     "sha256": p1_manifest["cache"]["sha256"]},
                    {"file": p1_manifest["instruction"]["path"], "bytes": p1_manifest["instruction"]["bytes"],
                     "sha256": p1_manifest["instruction"]["sha256"]}], key=lambda item: item["file"]),
            "p1_file_roster")
    task_parent = launch["task554_parent"]
    require(isinstance(task_parent, dict) and set(task_parent) == {"schema", "source_run", "source_attempt",
            "source_head", "prepare", "blocks"} and task_parent["schema"] == MATERIALIZER_SCHEMA + ".task554-parent.v1" and
            len(task_parent["blocks"]) == 4, "task554_parent")
    task_root = Path(task_parent["prepare"]["root"]).absolute()
    states = [task_parent["prepare"], *task_parent["blocks"]]
    for index, state in enumerate(states):
        require(isinstance(state, dict) and set(state) == {"root", "head", "body", "files"} and
                Path(state["root"]).absolute() == task_root and len(state["files"]) == 2,
                "task554_state")
        body_raw = receipt_bytes(task_root, state["body"], caps["task554_durable_bytes"], "task554_body")
        head_raw = receipt_bytes(task_root, state["head"], 1 << 20, "task554_head")
        body = json.loads(body_raw.decode("ascii")); head = json.loads(head_raw.decode("ascii"))
        require(canonical(body) == body_raw and canonical(head) == head_raw and
                head == {"schema": MATERIALIZER_SCHEMA + ".task554-head.v1", "index": index - 1,
                         "body_sha256": sha(body_raw)} and state["body"] in state["files"] and
                state["head"] in state["files"], "task554_state_binding")
        expected_origins = 208
        if index == 0:
            require(set(body) == {"schema", "phase", "old_blocks", "defect_origins", "packets"} and
                    body["phase"] == "prepare" and len(body["old_blocks"]) == 4 and
                    len(body["defect_origins"]) == expected_origins, "task554_prepare")
        else:
            require(set(body) == {"schema", "phase", "character_index", "character", "rank",
                    "origin_count", "origin_reductions", "actor_transitions"} and body["phase"] == "block" and
                    body["character_index"] == index - 1 and body["rank"] == 2 and
                    body["origin_count"] == expected_origins, "task554_block")
    lower = validate_lower_parent(launch["precision_one_parent"], task_parent, universe)
    return {"launch": launch, "launch_raw": raw, "launch_sha256": sha(raw), "caps": caps,
            "universe": universe, "rho2": {"root": rho_root, "dense": unpack_trits(rho_packed, PHYSICAL_WIDTH),
                                               "packed": rho_packed, "manifest_sha256": sha(rho_raw)},
            "p1": {"root": p1_root, "manifest": p1_manifest, "manifest_sha256": sha(p1_raw)},
            "lower": lower,
            "task554": {"root": task_root, "states": states}}


class P1Reader:
    """Authenticate one complete stream, then retain only indexed root metadata."""

    def __init__(self, base: dict[str, Any]):
        self.root = base["p1"]["root"]
        self.manifest = base["p1"]["manifest"]
        self.rows = self.manifest["rows"]
        self.cache_path = self.root / self.manifest["cache"]["path"]
        self.instruction_path = self.root / self.manifest["instruction"]["path"]
        self.roots: dict[int, str] = {}
        cache_hash = hashlib.sha256()
        instruction_hash = hashlib.sha256()
        predecessor = b"\0" * 32
        with self.cache_path.open("rb") as cache_file, self.instruction_path.open("rb") as instruction_file:
            for node in range(self.rows):
                raw_row = cache_file.read(P1_ROW_BYTES)
                line = instruction_file.readline()
                require(len(raw_row) == P1_ROW_BYTES and line.endswith(b"\n"), "p1_sequential_eof")
                try:
                    record = json.loads(line[:-1].decode("ascii"))
                except (UnicodeError, ValueError) as exc:
                    raise RuntimeError("p1_instruction_json") from exc
                require(canonical(record) == line and set(record) == {"node", "offset", "length",
                        "row_sha256", "predecessor", "origin", "reductions", "scale", "ancestry_sha256"} and
                        record["node"] == node and record["offset"] == node * P1_ROW_BYTES and
                        record["length"] == P1_ROW_BYTES and record["row_sha256"] == sha(raw_row) and
                        record["predecessor"] == predecessor.hex() and record["scale"] in (1, 2),
                        "p1_instruction_record")
                previous = -1
                for pair in record["reductions"]:
                    require(isinstance(pair, list) and len(pair) == 2 and plain_int(pair[0]) and
                            pair[0] > previous and pair[1] in (1, 2), "p1_instruction_reductions")
                    previous = pair[0]
                unsigned = dict(record); ancestry = unsigned.pop("ancestry_sha256")
                require(digest_string(ancestry, "p1_ancestry") is None and
                        ancestry == sha(predecessor + canonical(unsigned)), "p1_ancestry")
                self.roots[node] = ancestry
                predecessor = bytes.fromhex(ancestry)
                cache_hash.update(raw_row); instruction_hash.update(line)
                CALLS["p1_sequential_rows"] += 1
        require(cache_file if False else True, "p1_scope")
        require(self.cache_path.stat().st_size == self.rows * P1_ROW_BYTES and
                self.instruction_path.stat().st_size == self.manifest["instruction"]["bytes"] and
                cache_hash.hexdigest() == self.manifest["cache"]["sha256"] and
                instruction_hash.hexdigest() == self.manifest["instruction"]["sha256"] and
                predecessor.hex() == self.manifest["ancestry_sha256"], "p1_stream_eof")
        self.positioned = self.cache_path.open("rb")

    def row(self, node: int) -> np.ndarray:
        require(plain_int(node) and 0 <= node < self.rows, "p1_node")
        self.positioned.seek(node * P1_ROW_BYTES)
        raw = self.positioned.read(P1_ROW_BYTES)
        require(len(raw) == P1_ROW_BYTES, "p1_positioned_eof")
        CALLS["p1_positioned_reads"] += 1
        return unpack_trits(raw, P1_ROW_TRITS)

    def close(self) -> None:
        self.positioned.close()


def build_relations(base: dict[str, Any]) -> dict[str, Any]:
    states = base["task554"]["states"]
    prepare = json.loads(receipt_bytes(base["task554"]["root"], states[0]["body"], 1 << 30,
                                       "relation_prepare").decode("ascii"))
    blocks = [json.loads(receipt_bytes(base["task554"]["root"], state["body"], 1 << 30,
                                       "relation_block").decode("ascii")) for state in states[1:]]
    old_offsets: list[int] = []
    cursor = 0
    for old in prepare["old_blocks"]:
        old_offsets.append(cursor); cursor += old["rank"]
    new_offsets: list[int] = []
    for block in blocks:
        new_offsets.append(cursor); cursor += block["rank"]
    require(cursor == base["universe"]["rows"], "relation_row_count")
    seeds: list[list[list[int]]] = []
    for seed in range(44):
        terms: list[list[int]] = []
        for character, old in enumerate(prepare["old_blocks"]):
            terms.extend([[old_offsets[character] + p, c] for p, c in
                          normalize_terms(old["record"]["seed_reductions"][seed], old["rank"])])
            origin = old["defect_origin_range"][0] + seed
            for target, block in enumerate(blocks):
                terms.extend([[new_offsets[target] + p, c] for p, c in
                              normalize_terms(block["origin_reductions"][origin], block["rank"])])
        seeds.append(normalize_terms(terms, cursor))
    actors: list[list[list[list[int]]]] = []
    for character, old in enumerate(prepare["old_blocks"]):
        for pivot in range(old["rank"]):
            row: list[list[list[int]]] = []
            for slot in range(4):
                terms = [[old_offsets[character] + p, c] for p, c in
                         normalize_terms(old["record"]["actor_transitions"][pivot][slot], old["rank"])]
                origin = old["defect_origin_range"][0] + 44 + 4 * pivot + slot
                for target, block in enumerate(blocks):
                    terms.extend([[new_offsets[target] + p, c] for p, c in
                                  normalize_terms(block["origin_reductions"][origin], block["rank"])])
                row.append(normalize_terms(terms, cursor))
            actors.append(row)
    for character, block in enumerate(blocks):
        for source in block["actor_transitions"]:
            actors.append([normalize_terms([[new_offsets[character] + p, c] for p, c in
                                             normalize_terms(expr, block["rank"])] , cursor)
                           for expr in source])
    require(len(actors) == cursor == base["universe"]["rows"], "relation_actor_count")
    result = {"row_count": cursor, "actor_order": list(ACTORS), "seeds": seeds,
              "actors": actors, "old_offsets": old_offsets, "new_offsets": new_offsets,
              "new_contributions": 832, "eof": True}
    result["sha256"] = sha(canonical(result))
    return result


def load_words() -> dict[str, Any]:
    raw = (PROJECT_ROOT / WORD_FILE).read_bytes()
    require(len(raw) == 115928 and sha(raw) == WORD_SHA, "word_input_pin")
    value = json.loads(raw.decode("ascii"))
    require(isinstance(value, dict) and isinstance(value.get("relators"), list) and
            len(value["relators"]) == 44 and value.get("relators_sha256") == WORD_RELATOR_SHA,
            "word_input_shape")
    relator_raw = json.dumps(value["relators"], sort_keys=True, separators=(",", ":")).encode("ascii")
    require(sha(relator_raw) == WORD_RELATOR_SHA, "word_relator_pin")
    return value


SeedAffine = tuple[tuple[int, ...], int, int, tuple[int, int, int]]
SEED_ID9 = tuple(range(9))
SEED_AFFINE_IDENTITY: SeedAffine = (SEED_ID9, 0, 0, (0, 0, 0))


def _seed_perm_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(right[left[index]] for index in range(len(left)))


def _seed_perm_inv(value: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def _seed_word_inverse(word: Iterable[int]) -> tuple[int, ...]:
    return tuple(-int(value) for value in reversed(tuple(word)))


def _seed_word_multiply(*words: Iterable[int]) -> tuple[int, ...]:
    result: list[int] = []
    for word in words:
        for value in word:
            value = int(value)
            if result and result[-1] == -value:
                result.pop()
            else:
                result.append(value)
    return tuple(result)


def _seed_substitute(word: Iterable[int], x: Iterable[int], y: Iterable[int]) -> tuple[int, ...]:
    xx, yy = tuple(x), tuple(y)
    return _seed_word_multiply(*(
        xx if value == 1 else yy if value == 2 else
        _seed_word_inverse(xx) if value == -1 else _seed_word_inverse(yy)
        for value in word))


def _seed_qmul(left: tuple[tuple[int, ...], int, int],
               right: tuple[tuple[int, ...], int, int]) -> tuple[tuple[int, ...], int, int]:
    return (_seed_perm_mul(left[0], right[0]), left[1] ^ right[1], left[2] ^ right[2])


def _seed_qinv(value: tuple[tuple[int, ...], int, int]) -> tuple[tuple[int, ...], int, int]:
    return (_seed_perm_inv(value[0]), value[1], value[2])


def _seed_qeval(word: Iterable[int], images: tuple[tuple[tuple[int, ...], int, int],
                                                     tuple[tuple[int, ...], int, int]]) -> tuple[tuple[int, ...], int, int]:
    result = (SEED_ID9, 0, 0)
    for value in word:
        image = images[abs(int(value)) - 1]
        result = _seed_qmul(result, image if value > 0 else _seed_qinv(image))
    return result


def _seed_cv(label: tuple[int, int], parity: tuple[int, int]) -> int:
    return 1 if ((label[0] * parity[0] + label[1] * parity[1]) & 1) == 0 else 2


def _seed_sign_kernel(parity: tuple[int, int], value: tuple[int, int, int]) -> tuple[int, int, int]:
    eta = ((0, 1), (1, 0), (1, 1))
    return tuple((_seed_cv(eta[index], parity) * value[index]) % 3 for index in range(3))


def _seed_affine_mul(left: SeedAffine, right: SeedAffine) -> SeedAffine:
    acted = _seed_sign_kernel((right[1], right[2]), left[3])
    return (_seed_perm_mul(left[0], right[0]), left[1] ^ right[1], left[2] ^ right[2],
            tuple((acted[index] + right[3][index]) % 3 for index in range(3)))


def _seed_affine_inv(value: SeedAffine) -> SeedAffine:
    acted = _seed_sign_kernel((value[1], value[2]), value[3])
    return (_seed_perm_inv(value[0]), value[1], value[2],
            tuple((-entry) % 3 for entry in acted))


def _seed_affine_eval(word: Iterable[int], images: tuple[SeedAffine, SeedAffine]) -> SeedAffine:
    result = SEED_AFFINE_IDENTITY
    inverses = _seed_affine_inv(images[0]), _seed_affine_inv(images[1])
    for value in word:
        index = abs(int(value)) - 1
        result = _seed_affine_mul(result, images[index] if value > 0 else inverses[index])
    return result


def _seed_affine_fox(word: Iterable[int], images: tuple[SeedAffine, SeedAffine]) -> tuple[dict[tuple[int, SeedAffine], int], SeedAffine]:
    result: dict[tuple[int, SeedAffine], int] = {}
    prefix = SEED_AFFINE_IDENTITY
    inverses = _seed_affine_inv(images[0]), _seed_affine_inv(images[1])
    for value in word:
        generator = abs(int(value)) - 1
        if value > 0:
            key = generator, prefix
            result[key] = (result.get(key, 0) + 1) % 3
            prefix = _seed_affine_mul(prefix, images[generator])
        else:
            prefix = _seed_affine_mul(prefix, inverses[generator])
            key = generator, prefix
            result[key] = (result.get(key, 0) - 1) % 3
        if result.get(key) == 0:
            result.pop(key, None)
    return result, prefix


def _seed_group(generators: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[tuple[tuple[int, ...], ...], dict[tuple[int, ...], int]]:
    elements: list[tuple[int, ...]] = [SEED_ID9]
    positions = {SEED_ID9: 0}
    steps = (generators[0], generators[1], _seed_perm_inv(generators[0]), _seed_perm_inv(generators[1]))
    cursor = 0
    while cursor < len(elements):
        parent = elements[cursor]; cursor += 1
        for generator in steps:
            value = _seed_perm_mul(parent, generator)
            if value not in positions:
                positions[value] = len(elements); elements.append(value)
    return tuple(elements), positions


def _seed_matrix2_mul(left: tuple[tuple[int, int], tuple[int, int]],
                      right: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
    return ((left[0][0] * right[0][0] ^ left[0][1] * right[1][0],
             left[0][0] * right[0][1] ^ left[0][1] * right[1][1]),
            (left[1][0] * right[0][0] ^ left[1][1] * right[1][0],
             left[1][0] * right[0][1] ^ left[1][1] * right[1][1]))


class _SeedContext:
    def __init__(self) -> None:
        text = (PROJECT_ROOT / "scratchpad/fuda1_a0_rmax_data.g").read_text(encoding="utf-8")
        match = re.search(r"FUDA1_Q0PERMS\s*:=\s*\[\s*(\[.*?\])\s*,\s*(\[.*?\])\s*\]\s*;;", text, re.S)
        require(match is not None, "seed_marking")
        q36 = tuple(tuple(value - 1 for value in ast.literal_eval(match.group(index))) for index in (1, 2))
        self.a, self.c = q36[0][:9], q36[1][:9]
        self.psels, self.psidx = _seed_group((self.a, self.c))
        require(len(self.psels) == 504, "seed_psl_order")
        self.q1_images = ((self.a, 1, 0), (self.c, 0, 1))
        self.images: tuple[SeedAffine, SeedAffine] = (
            (self.a, 1, 0, (1, 0, 0)), (self.c, 0, 1, (1, 1, 1)))
        self.pb3_b = _seed_affine_inv(_seed_affine_mul(self.images[1], self.images[0]))
        self.transport: list[dict[tuple[int, int], tuple[int, int]]] = []
        for left_word, right_word in SEED_OO:
            left = _seed_qeval(left_word, self.q1_images); right = _seed_qeval(right_word, self.q1_images)
            action = ((left[1], right[1]), (left[2], right[2])); inverse = None
            for aa in range(2):
                for ab in range(2):
                    for ba in range(2):
                        for bb in range(2):
                            candidate = ((aa, ab), (ba, bb)); identity = ((1, 0), (0, 1))
                            if (_seed_matrix2_mul(action, candidate) == identity and
                                    _seed_matrix2_mul(candidate, action) == identity):
                                inverse = candidate
            require(inverse is not None, "seed_transport")
            self.transport.append({label: (label[0] * inverse[0][0] ^ label[1] * inverse[1][0],
                                            label[0] * inverse[0][1] ^ label[1] * inverse[1][1])
                                   for label in CHARACTERS})
        self.pure_tags = {parity: tuple(_seed_affine_eval(_seed_substitute(SEED_PURE_WORDS[parity], *pair), self.images)
                                         for pair in SEED_OO) for parity in CHARACTERS}
        self.maps: dict[tuple[int, ...], np.ndarray] = {}

    def pmap(self, permutation: tuple[int, ...]) -> np.ndarray:
        if permutation not in self.maps:
            self.maps[permutation] = np.asarray([self.psidx[_seed_perm_mul(permutation, value)]
                                                  for value in self.psels], dtype=np.int32)
        return self.maps[permutation]


def _seed_poly_mul(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    output = np.zeros(10, dtype=np.uint8)
    for i in np.flatnonzero(left):
        for j in np.flatnonzero(right):
            target = SEED_DEGREE2_PRODUCT[int(i)][int(j)]
            if target >= 0:
                output[target] = (int(output[target]) + int(left[i]) * int(right[j])) % 3
    return output


def _seed_e_poly(vector: tuple[int, int, int]) -> np.ndarray:
    output = np.zeros(10, dtype=np.uint8); output[0] = 1
    for variable, exponent0 in enumerate(vector):
        exponent = exponent0 % 3; factor = np.zeros(10, dtype=np.uint8); factor[0] = 1
        if exponent:
            mono = [0, 0, 0]; mono[variable] = 1
            factor[SEED_MONOMIAL_INDEX[tuple(mono)]] = exponent
        if exponent == 2:
            mono = [0, 0, 0]; mono[variable] = 2
            factor[SEED_MONOMIAL_INDEX[tuple(mono)]] = 1
        output = _seed_poly_mul(output, factor)
    return output


def _seed_poly_rows_mul(factor: np.ndarray, rows: np.ndarray) -> np.ndarray:
    output = np.zeros_like(rows)
    for left in np.flatnonzero(factor):
        for right in range(10):
            target = SEED_DEGREE2_PRODUCT[int(left)][right]
            if target >= 0:
                output[:, target] = (output[:, target].astype(np.uint16) +
                                     int(factor[left]) * rows[:, right].astype(np.uint16)) % 3
    return output.astype(np.uint8)


def _seed_lower_coord(tag: int, component: int, psl: int) -> int:
    return (tag * 2 + component) * 504 + psl


def _seed_grade1_coord(tag: int, component: int, monomial: int, psl: int) -> int:
    return ((tag * 2 + component) * 3 + monomial) * 504 + psl


def _seed_source_view(d0: np.ndarray, d1: np.ndarray, d2: np.ndarray,
                      character: int, tag: int) -> np.ndarray:
    output = np.zeros((2, 10, 504), dtype=np.uint8)
    for component in (0, 1):
        output[component, 0] = d0[character, _seed_lower_coord(tag, component, 0):
                                   _seed_lower_coord(tag, component, 0) + 504]
        for monomial in range(3):
            begin = _seed_grade1_coord(tag, component, monomial, 0)
            output[component, 1 + monomial] = d1[character, begin:begin + 504]
        for monomial in range(6):
            begin = ((tag * 2 + component) * 6 + monomial) * 504
            output[component, 4 + monomial] = d2[character, begin:begin + 504]
    return output


def _seed_install_view(d0: np.ndarray, d1: np.ndarray, d2: np.ndarray,
                       character: int, tag: int, value: np.ndarray) -> None:
    for component in (0, 1):
        begin = _seed_lower_coord(tag, component, 0); d0[character, begin:begin + 504] = value[component, 0]
        for monomial in range(3):
            begin = _seed_grade1_coord(tag, component, monomial, 0); d1[character, begin:begin + 504] = value[component, 1 + monomial]
        for monomial in range(6):
            begin = ((tag * 2 + component) * 6 + monomial) * 504; d2[character, begin:begin + 504] = value[component, 4 + monomial]


def _seed_act(context: _SeedContext,
              row: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
              tag_actors: tuple[SeedAffine, ...]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    d0, d1, d2, auxiliary = row; output = (np.zeros_like(d0), np.zeros_like(d1), np.zeros_like(d2), auxiliary.copy())
    for tag, actor in enumerate(tag_actors):
        raw = np.zeros((4, 2, 10, 504), dtype=np.uint8)
        for parity_index, parity in enumerate(CHARACTERS):
            for source_index, source_label in enumerate(CHARACTERS):
                raw[parity_index] = (raw[parity_index].astype(np.uint16) +
                    _seed_cv(context.transport[tag][source_label], parity) *
                    _seed_source_view(d0, d1, d2, source_index, tag).astype(np.uint16)) % 3
        acted = np.zeros_like(raw); pmap = context.pmap(actor[0])
        for parity_index, parity in enumerate(CHARACTERS):
            target = (parity[0] ^ actor[1], parity[1] ^ actor[2])
            product = _seed_poly_rows_mul(_seed_e_poly(_seed_sign_kernel(parity, actor[3])), raw[parity_index])
            translated = np.zeros_like(product); translated[:, :, pmap] = product
            acted[CHARACTERS.index(target)] = (acted[CHARACTERS.index(target)].astype(np.uint16) + translated.astype(np.uint16)) % 3
        for source_index, source_label in enumerate(CHARACTERS):
            value = np.zeros((2, 10, 504), dtype=np.uint8); tag_label = context.transport[tag][source_label]
            for parity_index, parity in enumerate(CHARACTERS):
                value = (value.astype(np.uint16) + _seed_cv(tag_label, parity) * acted[parity_index].astype(np.uint16)) % 3
            _seed_install_view(output[0], output[1], output[2], source_index, tag, value.astype(np.uint8))
    return output


def _seed_qnorm(word: tuple[int, ...], context: _SeedContext) -> tuple[list[tuple[int, SeedAffine, int]], int]:
    gradient, endpoint = _seed_affine_fox(word, context.images)
    require(endpoint == SEED_AFFINE_IDENTITY, "seed_endpoint")
    output: dict[tuple[int, SeedAffine], int] = {}; augmentation = 0
    for (generator, prefix), coefficient in gradient.items():
        if generator == 0:
            augmentation = (augmentation + coefficient) % 3
            first = _seed_affine_mul(prefix, context.images[0]); second = _seed_affine_mul(first, context.pb3_b)
            for component, value in ((0, first), (1, second)):
                key = component, value; output[key] = (output.get(key, 0) - coefficient) % 3
        else:
            key = 1, prefix; output[key] = (output.get(key, 0) + coefficient) % 3
    return [(component, value, coefficient) for (component, value), coefficient in output.items() if coefficient], augmentation


def _seed_evaluate_seed(context: _SeedContext, word: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    d0 = np.zeros((4, 6048), dtype=np.uint8); d1 = np.zeros((4, 18144), dtype=np.uint8); d2 = np.zeros((4, SOURCE_WIDTH), dtype=np.uint8); auxiliary = np.zeros(8, dtype=np.uint8)
    for tag, pair in enumerate(SEED_OO):
        normal, augmentation = _seed_qnorm(_seed_substitute(word, *pair), context); auxiliary[tag] = augmentation
        for component, value, coefficient in normal:
            polynomial = _seed_e_poly(value[3]); psl = context.psidx[value[0]]
            for character, label in enumerate(CHARACTERS):
                weight = coefficient * _seed_cv(context.transport[tag][label], (value[1], value[2]))
                begin = _seed_lower_coord(tag, component, psl); d0[character, begin] = (int(d0[character, begin]) + weight * int(polynomial[0])) % 3
                for monomial in range(3):
                    coordinate = _seed_grade1_coord(tag, component, monomial, psl); d1[character, coordinate] = (int(d1[character, coordinate]) + weight * int(polynomial[1 + monomial])) % 3
                for monomial in range(6):
                    coordinate = ((tag * 2 + component) * 6 + monomial) * 504 + psl; d2[character, coordinate] = (int(d2[character, coordinate]) + weight * int(polynomial[4 + monomial])) % 3
    exponent = (sum(1 if value == 1 else -1 if value == -1 else 0 for value in word),
                sum(1 if value == 2 else -1 if value == -2 else 0 for value in word))
    require(exponent[0] % 18 == 0 and exponent[1] % 18 == 0, "seed_integral_exponent")
    auxiliary[6:] = (exponent[0] // 18 % 3, exponent[1] // 18 % 3)
    return d0, d1, d2, auxiliary


def _seed_full_project(context: _SeedContext,
                       row: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
                       label: tuple[int, int]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    output = tuple(np.zeros_like(part) for part in row)
    for parity in CHARACTERS:
        acted = _seed_act(context, row, context.pure_tags[parity])
        for destination, source in zip(output, acted):
            destination[:] = (destination.astype(np.uint16) + _seed_cv(label, parity) * source.astype(np.uint16)) % 3
    return output  # type: ignore[return-value]


def seed_source(seed: int, character: int) -> np.ndarray:
    """Evaluate one registered compact relator through degree two and project it."""
    value = load_words(); require(0 <= seed < 44 and 0 <= character < 4, "seed_origin")
    context = _SeedContext()
    direct = _seed_evaluate_seed(context, tuple(int(x) for x in value["relators"][seed]))
    projected = _seed_full_project(context, direct, CHARACTERS[character])
    output = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
    output[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH] = projected[2][character]
    return output


def fixture_scalar_prefix(target_origin: int, q: np.ndarray, character: int,
                          tables: dict[str, Any], relations: dict[str, Any],
                          p1: P1Reader) -> str:
    """Recreate the bounded v534 rolling prefix for the named fixture origin."""
    require(0 <= target_origin < 44 + 4 * relations["row_count"], "prefix_origin")
    rolling = b"\0" * 32
    for origin_id in range(target_origin + 1):
        if origin_id < 44:
            direct = seed_source(origin_id, character)
            relation_terms = relations["seeds"][origin_id]
            descriptor = {"origin_kind": "seed", "seed": origin_id}
        else:
            relative = origin_id - 44; basis = relative // 4; actor = ACTORS[relative % 4]
            row = p1.row(basis); direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
            direct[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH] = apply_sparse(
                tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                row[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH])
            relation_terms = relations["actors"][basis][ACTORS.index(actor)]
            descriptor = {"origin_kind": "actor", "basis_i": basis, "actor": actor}
        reduced = direct.copy()
        for node, coefficient in relation_terms:
            add_scaled(reduced, p1.row(node), 3 - coefficient)
        scalar = dot_mod3(q, reduced[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH])
        record = {"origin_id": origin_id, **descriptor, "scalar": scalar}
        rolling = hashlib.sha256(rolling + canonical(record)).digest()
    return rolling.hex()


def origin_descriptor(violation: dict[str, Any], rows: int) -> tuple[str, int, int | None, int | None]:
    origin = violation["origin_id"]
    require(plain_int(origin) and 0 <= origin < 44 + 4 * rows, "origin_id")
    if origin < 44:
        require(violation["origin_kind"] == "seed" and violation["seed"] == origin and
                violation["basis_i"] is None and violation["actor"] is None, "seed_origin_join")
        return "seed", origin, None, None
    relative = origin - 44
    basis = relative // 4; slot = relative % 4; actor = ACTORS[slot]
    require(violation["origin_kind"] == "actor" and violation["seed"] is None and
            violation["basis_i"] == basis and violation["actor"] == actor and
            basis < rows, "actor_origin_join")
    return "actor", origin, basis, actor


def validate_violation(value: Any, rows: int) -> dict[str, Any]:
    keys = {"schema", "raw_dual_sha256", "character", "word_node_sha256", "origin_id",
            "origin_kind", "seed", "basis_i", "actor", "scalar", "scalar_prefix_digest",
            "p1_manifest_sha256", "global_relation_stream_sha256", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == LIVE_SCHEMA + ".Violation", "violation_keys")
    body = dict(value); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "violation_seal")
    for key in ("raw_dual_sha256", "word_node_sha256", "scalar_prefix_digest",
                "p1_manifest_sha256", "global_relation_stream_sha256"):
        digest_string(value[key], "violation_digest:" + key)
    require(plain_int(value["character"]) and 0 <= value["character"] < 4 and
            plain_int(value["origin_id"]) and value["origin_kind"] in ("seed", "actor") and
            plain_int(value["scalar"]) and value["scalar"] in (1, 2), "violation_shape")
    origin_descriptor(value, rows)
    return value


def validate_raw_dual(value: Any) -> None:
    keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256",
            "character", "B_adj_table_identity", "word_node", "actor_table_identities_along_w",
            "raw_q_packed_sha256", "raw_q_packed_offset", "raw_q_packed_length",
            "raw_predecessor_sha256", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and value["schema"] == LIVE_SCHEMA + ".RawDual",
            "raw_dual_keys")
    body = dict(value); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "raw_dual_seal")
    for key in ("separator_s_head_sha256", "lambda_sha256", "raw_q_packed_sha256"):
        digest_string(value[key], "raw_dual_digest")
    require(plain_int(value["separator_generation"]) and plain_int(value["character"]) and
            0 <= value["character"] < 4 and value["raw_q_packed_offset"] == 0 and
            value["raw_q_packed_length"] == SOURCE_PACKED_BYTES and isinstance(value["word_node"], dict) and
            isinstance(value["actor_table_identities_along_w"], list), "raw_dual_shape")


def read_q(root: Path, receipt: dict[str, Any]) -> np.ndarray:
    require(isinstance(receipt, dict) and set(receipt) ==
            {"raw_dual_sha256", "file", "offset", "length", "sha256"} and
            receipt["offset"] == 0 and receipt["length"] == SOURCE_PACKED_BYTES,
            "raw_q_receipt")
    raw = receipt_bytes(root, {"file": receipt["file"], "bytes": receipt["length"],
                               "sha256": receipt["sha256"]}, 1 << 28, "raw_q")
    return unpack_trits(raw, SOURCE_WIDTH)


def validate_chain(chain: Any, tables: dict[str, Any], separator: dict[str, Any]
                   ) -> tuple[dict[str, Any], np.ndarray, list[int]]:
    keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256", "character",
            "root", "root_node", "root_q_receipt", "edges", "children", "files",
            "final_raw_dual_sha256", "sha256"}
    require(isinstance(chain, dict) and set(chain) == keys and chain["schema"] == LIVE_SCHEMA + ".RawDualChain",
            "raw_chain_keys")
    body = dict(chain); seal = body.pop("sha256")
    require(seal == sha(canonical(body)) and chain["separator_generation"] == separator["generation"] and
            chain["separator_s_head_sha256"] == separator["rolling_s_head_head"] and
            chain["lambda_sha256"] == separator["lambda_sha256"], "raw_chain_parent")
    root = Path(chain["root"]).absolute()
    require(isinstance(chain["files"], list) and all(isinstance(item, dict) and set(item) ==
            {"file", "bytes", "sha256"} for item in chain["files"]), "raw_chain_files")
    for item in chain["files"]:
        receipt_bytes(root, item, 1 << 28, "raw_chain_file")
    node = chain["root_node"]; validate_raw_dual(node)
    require(node["word_node"] == {"kind": "root", "actors": []} and node["raw_predecessor_sha256"] is None and
            node["character"] == chain["character"] and node["separator_generation"] == chain["separator_generation"] and
            node["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
            node["lambda_sha256"] == chain["lambda_sha256"] and
            node["B_adj_table_identity"] == tables["identity"]["adjoint:B"] and
            chain["root_q_receipt"]["raw_dual_sha256"] == node["sha256"] and
            chain["root_q_receipt"]["sha256"] == node["raw_q_packed_sha256"], "raw_chain_root")
    current_q = read_q(root, chain["root_q_receipt"])
    expected = apply_adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, separator["lambda"])
    require(current_q.tobytes() == expected.tobytes(), "raw_chain_root_recompute")
    previous = node; actors: list[int] = []
    for edge in chain["edges"]:
        require(isinstance(edge, dict) and set(edge) == {"schema", "parent_raw_dual_sha256", "appended_actor",
                "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and
                edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "raw_chain_edge_keys")
        child = edge["raw_dual"]; validate_raw_dual(child); actor = edge["appended_actor"]
        require(actor in ACTORS and edge["parent_raw_dual_sha256"] == previous["sha256"] and
                edge["predecessor"] == previous["sha256"] and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == previous["sha256"] and
                child["word_node"] == {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"],
                                        "appended_actor": actor} and
                child["actor_table_identities_along_w"] == previous["actor_table_identities_along_w"] +
                [edge["T_adj_table_identity"]], "raw_chain_edge_join")
        expected = apply_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, current_q)
        require(edge["q_receipt"]["raw_dual_sha256"] == child["sha256"] and
                edge["q_receipt"]["sha256"] == child["raw_q_packed_sha256"], "raw_chain_q_join")
        current_q = read_q(root, edge["q_receipt"])
        require(current_q.tobytes() == expected.tobytes(), "raw_chain_edge_recompute")
        previous = child; actors.append(actor); CALLS["raw_edges"] += 1
    require(previous["sha256"] == chain["final_raw_dual_sha256"] and
            isinstance(chain["children"], list) and not chain["children"], "raw_chain_final")
    return previous, current_q, actors


def validate_dual_pivot(value: Any, final_raw: dict[str, Any], final_q: np.ndarray,
                        root: Path, files: list[dict[str, Any]]) -> None:
    """Replay the separate v534 DualPivot seal; never use its normalized row as q."""
    keys = {"schema", "raw_dual_sha256", "prior_pivot_coefficients", "remainder_sha256",
            "lead", "scale", "normalized_pivot_sha256", "normalized_pivot",
            "insertion_id", "dual_rank_after", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == LIVE_SCHEMA + ".DualPivot", "dual_pivot_keys")
    unsigned = dict(value); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and value["raw_dual_sha256"] == final_raw["sha256"],
            "dual_pivot_join")
    require(isinstance(value["prior_pivot_coefficients"], list) and
            not value["prior_pivot_coefficients"] and plain_int(value["lead"]) and
            0 <= value["lead"] < SOURCE_WIDTH and plain_int(value["scale"]) and
            value["scale"] in (1, 2) and plain_int(value["insertion_id"]) and
            value["insertion_id"] >= 0 and value["dual_rank_after"] == 1,
            "dual_pivot_shape")
    require(value["remainder_sha256"] == sha(final_q.tobytes()), "dual_pivot_remainder")
    positions = np.flatnonzero(final_q); require(len(positions) and value["lead"] == int(positions[0]),
                                                  "dual_pivot_lead")
    expected_scale = 1 if int(final_q[value["lead"]]) == 1 else 2
    require(value["scale"] == expected_scale, "dual_pivot_scale")
    location = value["normalized_pivot"]
    require(isinstance(location, dict) and set(location) == {"file", "offset", "length", "sha256"} and
            location["offset"] == 0 and location["length"] == SOURCE_PACKED_BYTES and
            any(item == {"file": location["file"], "bytes": location["length"],
                        "sha256": location["sha256"]} for item in files), "dual_pivot_location")
    packed = receipt_bytes(root, {"file": location["file"], "bytes": location["length"],
                                  "sha256": location["sha256"]}, 1 << 28, "dual_pivot_normalized")
    normalized = ((value["scale"] * final_q.astype(np.uint16)) % 3).astype(np.uint8)
    require(sha(packed) == value["normalized_pivot_sha256"] and unpack_trits(packed, SOURCE_WIDTH).tobytes() ==
            normalized.tobytes(), "dual_pivot_normalized")


def validate_separator(parent: Any, base: dict[str, Any]) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) == {"schema", "root", "manifest", "files"} and
            parent["schema"] == MATERIALIZER_SCHEMA + ".separator-parent.v1", "separator_parent")
    root = Path(parent["root"]).absolute()
    manifest, raw = read_json(root / parent["manifest"]["file"], base["caps"]["manifest_bytes"], "separator_manifest")
    expected_keys = {"schema", "base_launch_sha256", "generation", "row_count", "row_width", "row_bytes",
                     "order", "current_s", "lambda", "rolling_s_head", "eof"}
    require(set(manifest) == expected_keys and manifest["schema"] == MATERIALIZER_SCHEMA + ".separator-manifest.v1" and
            manifest["base_launch_sha256"] == base["launch_sha256"] and plain_int(manifest["generation"]) and
            manifest["generation"] >= 0 and plain_int(manifest["row_count"]) and manifest["row_count"] == 2 and
            manifest["row_width"] == PHYSICAL_WIDTH and manifest["row_bytes"] == PHYSICAL_PACKED_BYTES and
            manifest["order"] == "packed-row-major" and manifest["eof"] is True and
            parent["manifest"] == {"file": parent["manifest"]["file"], "bytes": len(raw), "sha256": sha(raw)},
            "separator_manifest")
    current = manifest["current_s"]; lam_rec = manifest["lambda"]
    require(set(current) == {"file", "bytes", "sha256", "rows", "row_width", "row_bytes", "eof"} and
            current["rows"] == 2 and current["row_width"] == PHYSICAL_WIDTH and
            current["row_bytes"] == PHYSICAL_PACKED_BYTES and current["eof"] is True and
            set(lam_rec) == {"file", "bytes", "sha256"} and lam_rec["bytes"] == PHYSICAL_PACKED_BYTES and
            sorted(parent["files"], key=lambda item: item["file"]) ==
            sorted([{k: current[k] for k in ("file", "bytes", "sha256")}, lam_rec],
                   key=lambda item: item["file"]), "separator_stream_receipts")
    lam_raw = receipt_bytes(root, lam_rec, PHYSICAL_PACKED_BYTES, "separator_lambda")
    lam = unpack_trits(lam_raw, PHYSICAL_WIDTH)
    current_path = root / current["file"]
    rows: list[np.ndarray] = []
    rolling = b"\0" * 32
    with current_path.open("rb") as stream:
        for index in range(current["rows"]):
            packed = stream.read(PHYSICAL_PACKED_BYTES)
            require(len(packed) == PHYSICAL_PACKED_BYTES, "separator_current_s_eof")
            row = unpack_trits(packed, PHYSICAL_WIDTH)
            require(dot_mod3(lam, row) == 0, "separator_lambda_current_s")
            rolling = hashlib.sha256(rolling + packed).digest()
            rows.append(row); CALLS["separator_rows"] += 1
        require(stream.read(1) == b"", "separator_current_s_trailing")
    require(sha(current_path.read_bytes()) == current["sha256"] and rolling.hex() == manifest["rolling_s_head"],
            "separator_head")
    require(dot_mod3(lam, base["rho2"]["dense"]) == 1, "separator_lambda_rho2")
    return {"root": root, "manifest": manifest, "manifest_sha256": sha(raw), "generation": manifest["generation"],
            "rolling_s_head": manifest["rolling_s_head"], "rolling_s_head_head": manifest["rolling_s_head"],
            "lambda": lam, "lambda_sha256": sha(lam_raw), "rows": rows}


def reconstruct_source(violation: dict[str, Any], base: dict[str, Any], tables: dict[str, Any],
                       relations: dict[str, Any], p1: P1Reader) -> dict[str, Any]:
    kind, origin, basis, actor = origin_descriptor(violation, relations["row_count"])
    character = violation["character"]
    if kind == "seed":
        direct_full = seed_source(origin, character)
        relation_terms = relations["seeds"][origin]
    else:
        full_basis = p1.row(basis)
        basis_slice = full_basis[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH]
        direct_slice = apply_sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, basis_slice)
        direct_full = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        direct_full[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH] = direct_slice
        relation_terms = relations["actors"][basis][ACTORS.index(actor)]
    reduced = direct_full.copy()
    roots: list[dict[str, Any]] = []
    for node, coefficient in relation_terms:
        row = p1.row(node)
        add_scaled(reduced, row, 3 - coefficient)
        roots.append({"basis_i": node, "coefficient": coefficient, "root_sha256": p1.roots[node],
                      "node": node, "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES})
    # The v1 path is intentionally disabled.  A lower side may only be
    # accepted after replaying the authenticated Task554 precision-one files;
    # it must never be represented by an allocated zero vector.
    raise NotReady("legacy_lower_path_disabled")


def materialize_violation(violation: dict[str, Any], base: dict[str, Any], separator: dict[str, Any],
                          tables: dict[str, Any], chain: dict[str, Any], p1: P1Reader,
                          relations: dict[str, Any], root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    validate_violation(violation, relations["row_count"])
    final, raw_q, actors = validate_chain(chain, tables, separator)
    require(final["sha256"] == violation["raw_dual_sha256"] and
            sha(canonical(final["word_node"])) == violation["word_node_sha256"] and
            violation["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and
            violation["global_relation_stream_sha256"] == relations["sha256"], "violation_parent_join")
    source = reconstruct_source(violation, base, tables, relations, p1)
    acted = source["source"].copy()
    path_receipts: list[dict[str, Any]] = []
    for actor in actors:
        before = sha(acted.tobytes())
        acted = apply_sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
        after = sha(acted.tobytes())
        path_receipts.append({"actor": actor, "table_identity": tables["identity"]["forward:" + str(actor)],
                              "before_sha256": before, "after_sha256": after})
        CALLS["forward_T_edges"] += 1
    physical = apply_sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
    CALLS["forward_B_calls"] += 1
    q_pair = dot_mod3(raw_q, source["source"])
    lambda_pair = dot_mod3(separator["lambda"], physical)
    require(q_pair == lambda_pair == violation["scalar"] and q_pair in (1, 2), "scalar_equality")
    CALLS["projector_calls"] += 1
    projector = {"character": violation["character"], "source_width": P1_ROW_TRITS,
                 "slice_width": SOURCE_WIDTH, "resolution": [0, 1, 2, 3],
                 "full_reduced_sha256": sha(source["reduced_full"].tobytes()),
                 "selected_sha256": sha(source["source"].tobytes())}
    material_body = {
        "violation_sha256": violation["sha256"],
        "source_origin_and_relation": {
            "origin_id": source["origin"], "origin_kind": source["kind"],
            "seed": source["origin"] if source["kind"] == "seed" else None,
            "basis_i": source["basis_i"], "actor": source["actor"],
            "direct_side_sha256": source["direct_sha256"], "reduced_side_sha256": source["reduced_sha256"],
            "relation_terms": source["relation_terms"], "relation_stream_sha256": relations["sha256"],
            "p1_manifest_sha256": base["p1"]["manifest_sha256"]},
        "ordered_p1_lift_roots": source["roots"],
        "lower_zero_receipt": source["lower_zero"],
        "projector_receipt": projector,
        "raw_source_sha256": sha(pack_trits(source["source"])),
        "word_path_and_forward_T_tables": {"raw_dual_sha256": final["sha256"],
            "nonreversed_actors": actors, "T_table_identities": [item["table_identity"] for item in path_receipts],
            "edges": path_receipts},
        "acted_source_sha256": sha(pack_trits(acted)),
        "forward_B_table_identity": tables["identity"]["forward:B"],
        "raw_physical_sha256": sha(pack_trits(physical)),
        "scalar_equality_receipt": {"raw_q_sha256": final["raw_q_packed_sha256"],
            "lambda_sha256": separator["lambda_sha256"], "raw_source_sha256": sha(pack_trits(source["source"])),
            "raw_physical_sha256": sha(pack_trits(physical)), "q_dot_d": q_pair,
            "lambda_dot_G": lambda_pair, "violation_scalar": violation["scalar"]},
    }
    material = sealed(LIVE_SCHEMA + ".RawMaterialization", material_body)
    source_rec = write_bytes(root, "raw-source.bin", pack_trits(source["source"]))
    acted_rec = write_bytes(root, "acted-source.bin", pack_trits(acted))
    physical_rec = write_bytes(root, "raw-physical.bin", pack_trits(physical))
    files = {"source": source_rec, "acted": acted_rec, "physical": physical_rec,
             "source_dense": source["source"], "acted_dense": acted, "physical_dense": physical}
    return material, files


def row_reduce(rows: list[np.ndarray], target: np.ndarray) -> tuple[np.ndarray, list[list[int]], list[int]]:
    remainder = target.copy(); coefficients: list[list[int]] = []
    leads: list[int] = []
    for pivot_id, row in enumerate(rows):
        positions = np.flatnonzero(row)
        require(len(positions), "current_S_zero_pivot")
        lead = int(positions[0]); leads.append(lead)
        factor = int(remainder[lead])
        if factor:
            add_scaled(remainder, row, 3 - factor)
            coefficients.append([pivot_id, factor])
    return remainder, coefficients, leads


def insert_physical(material: dict[str, Any], files: dict[str, Any], violation: dict[str, Any],
                    separator: dict[str, Any], out_root: Path, stop_before_commit: bool = False
                    ) -> dict[str, Any]:
    require(material["schema"] == LIVE_SCHEMA + ".RawMaterialization", "physical_material_schema")
    body = dict(material); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "physical_material_seal")
    raw = files["physical_dense"]
    rows = separator["rows"]
    remainder, prior, leads = row_reduce(rows, raw)
    nonzero = np.flatnonzero(remainder)
    require(len(nonzero), "physical_dependent")
    actual_lead = int(nonzero[0]); raw_leading_scalar = int(remainder[actual_lead])
    scale = 1 if raw_leading_scalar == 1 else 2
    normalized = ((scale * remainder.astype(np.uint16)) % 3).astype(np.uint8)
    require(dot_mod3(separator["lambda"], remainder) == violation["scalar"] and
            dot_mod3(separator["lambda"], raw) == violation["scalar"], "physical_pairing")
    before_generation = separator["generation"]
    before_rank = len(rows)
    before_head = separator["rolling_s_head"]
    packed = pack_trits(normalized)
    if stop_before_commit:
        raise UnknownResource("UNKNOWN_RESOURCE:precommit_resource_stop")
    state_root = out_root / "physical-state"
    state_root.mkdir(parents=True, exist_ok=True)
    state_rows = b"".join(pack_trits(row) for row in rows) + packed
    transcript_body = {"pivot_id": before_rank, "raw_materialization_sha256": material["sha256"],
                       "raw_physical_sha256": material["raw_physical_sha256"],
                       "prior_pivot_coefficients": prior, "remainder_sha256": sha(remainder.tobytes()),
                       "actual_lead": actual_lead, "raw_leading_scalar": raw_leading_scalar,
                       "normalization_scale": scale, "normalized_row_sha256": sha(packed)}
    transcript_raw = canonical(transcript_body)
    next_head = sha(bytes.fromhex(before_head) + packed)
    rows_rec = {"file": "state-rows.bin", "bytes": len(state_rows), "sha256": sha(state_rows)}
    transcript_rec = {"file": "state-transcript.json", "bytes": len(transcript_raw), "sha256": sha(transcript_raw)}
    manifest = {"schema": MATERIALIZER_SCHEMA + ".physical-state.v1", "generation": before_generation + 1,
                "rank": before_rank + 1, "row_count": before_rank + 1, "row_width": PHYSICAL_WIDTH,
                "row_bytes": PHYSICAL_PACKED_BYTES, "order": "packed-row-major", "head": next_head,
                "rows": rows_rec, "transcript": transcript_rec, "eof": True}
    manifest_raw = canonical(manifest)
    # All three replacements happen only after every byte and digest has been
    # prepared.  A stop at the precommit boundary therefore leaves old state
    # files byte-identical.
    token = ".tmp-" + str(os.getpid())
    for name, data in ((rows_rec["file"], state_rows), (transcript_rec["file"], transcript_raw),
                       ("state-manifest.json", manifest_raw)):
        (state_root / (name + token)).write_bytes(data)
    for name in (rows_rec["file"], transcript_rec["file"], "state-manifest.json"):
        os.replace(state_root / (name + token), state_root / name)
    pivot_body = {"raw_materialization_sha256": material["sha256"],
                  "raw_physical_sha256": material["raw_physical_sha256"],
                  "S_generation_before": before_generation, "S_head_sha256_before": before_head,
                  "rank_before": before_rank, "ordered_prior_pivot_coefficients": prior,
                  "remainder_sha256": sha(remainder.tobytes()), "actual_lead": actual_lead,
                  "raw_leading_scalar": raw_leading_scalar, "normalization_scale": scale,
                  "normalized_row_sha256": sha(packed), "pivot_id": before_rank,
                  "S_generation_after": before_generation + 1, "S_head_sha256_after": next_head,
                  "rank_after": before_rank + 1}
    pivot = sealed(LIVE_SCHEMA + ".PhysicalPivot", pivot_body)
    CALLS["physical_pivots"] += 1
    return {"pivot": pivot, "state_manifest": manifest, "state_root": str(state_root),
            "state_files": [rows_rec, transcript_rec,
                            {"file": "state-manifest.json", "bytes": len(manifest_raw), "sha256": sha(manifest_raw)}]}


def build_task554(root: Path) -> dict[str, Any]:
    old_blocks: list[dict[str, Any]] = []; cursor = 0
    for character in range(4):
        old_blocks.append({"character_index": character, "character": list(CHARACTERS[character]), "rank": 2,
            "defect_origin_range": [cursor, cursor + 52],
            "record": {"seed_reductions": [[[0, 1]] for _ in range(44)],
                       "actor_transitions": [[[[0, 1]] for _ in range(4)] for _ in range(2)]}})
        cursor += 52
    prepare_body = {"schema": MATERIALIZER_SCHEMA + ".task554-state.v1", "phase": "prepare",
                    "old_blocks": old_blocks, "defect_origins": [{"origin_id": i} for i in range(208)],
                    "packets": [{"character_index": i, "origin_count": 208} for i in range(4)]}
    def state(index: int, body: dict[str, Any]) -> dict[str, Any]:
        stem = "prepare" if index < 0 else "block-" + str(index)
        body_rec = write_json(root, "task554-" + stem + "-body.json", body)
        head_value = {"schema": MATERIALIZER_SCHEMA + ".task554-head.v1", "index": index,
                      "body_sha256": body_rec["sha256"]}
        head_rec = write_json(root, "task554-" + stem + "-head.json", head_value)
        return {"root": str(root), "head": head_rec, "body": body_rec, "files": [body_rec, head_rec]}
    prepare = state(-1, prepare_body); blocks: list[dict[str, Any]] = []
    for character in range(4):
        blocks.append(state(character, {"schema": MATERIALIZER_SCHEMA + ".task554-state.v1", "phase": "block",
            "character_index": character, "character": list(CHARACTERS[character]), "rank": 2,
            "origin_count": 208, "origin_reductions": [[[0, 1]] for _ in range(208)],
            "actor_transitions": [[[[0, 1]] for _ in range(4)] for _ in range(2)]}))
    return {"schema": MATERIALIZER_SCHEMA + ".task554-parent.v1", "source_run": 0,
            "source_attempt": 1, "source_head": "fixture-task554-head", "prepare": prepare, "blocks": blocks}


def build_p1(root: Path, actor_positive: bool) -> dict[str, Any]:
    cache = bytearray(); instruction = bytearray(); predecessor = b"\0" * 32
    for node in range(16):
        dense = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        if node == 0:
            dense[0] = 1
        raw = pack_trits(dense); cache.extend(raw)
        unsigned = {"node": node, "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES,
                    "row_sha256": sha(raw), "predecessor": predecessor.hex(),
                    "origin": {"kind": "fixture", "node": node}, "reductions": [[0, 1]], "scale": 1}
        ancestry = sha(predecessor + canonical(unsigned)); record = {**unsigned, "ancestry_sha256": ancestry}
        line = canonical(record); instruction.extend(line); predecessor = bytes.fromhex(ancestry)
    cache_rec = write_bytes(root, "degree2.cache.bin", bytes(cache)); inst_rec = write_bytes(root, "instructions.jsonl", bytes(instruction))
    manifest = {"schema": MATERIALIZER_SCHEMA + ".p1-manifest.v1", "rows": 16, "row_trits": P1_ROW_TRITS,
                "row_bytes": P1_ROW_BYTES, "cache": {"path": cache_rec["file"], "rows": 16, "bytes": cache_rec["bytes"],
                "sha256": cache_rec["sha256"], "final_lf": True, "eof": True},
                "instruction": {"path": inst_rec["file"], "rows": 16, "bytes": inst_rec["bytes"],
                "sha256": inst_rec["sha256"], "final_lf": True, "eof": True, "final_head": predecessor.hex()},
                "ancestry_sha256": predecessor.hex()}
    manifest_rec = write_json(root, "p1-manifest.json", manifest)
    return {"schema": MATERIALIZER_SCHEMA + ".p1.fixture.v1", "root": str(root), "manifest": manifest_rec,
            "files": [cache_rec, inst_rec]}


def build_base(root: Path, coordinate: int) -> tuple[Path, dict[str, Any]]:
    rho = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); rho[coordinate] = 1
    rho_rec = write_bytes(root, "rho2.bin", pack_trits(rho))
    rho_manifest = {"schema": MATERIALIZER_SCHEMA + ".rho2-manifest.v1", "width": PHYSICAL_WIDTH,
                    "packed_bytes": PHYSICAL_PACKED_BYTES, "rho2": {"sha256": rho_rec["sha256"], "pairing_target": 1},
                    "files": [rho_rec]}
    rho_manifest_rec = write_json(root, "rho2-manifest.json", rho_manifest)
    rho_parent = {"schema": MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "root": str(root),
                  "manifest": rho_manifest_rec, "files": [rho_rec]}
    p1_parent = build_p1(root, True); task_parent = build_task554(root)
    universe = {"schema": MATERIALIZER_SCHEMA + ".reader-boundary.v1", "fixture": True, "rows": 16,
                "p1_row_trits": P1_ROW_TRITS, "p1_row_bytes": P1_ROW_BYTES, "segment_order": list(FIXTURE_SEGMENTS),
                "old_ranks": [2, 2, 2, 2], "new_ranks": [2, 2, 2, 2], "scalar_origins": 108}
    caps = {"manifest_bytes": 1 << 20, "rho2_durable_bytes": 1 << 20, "p1_durable_bytes": 1 << 30,
            "task554_durable_bytes": 1 << 30, "instruction_bytes": 1 << 30, "resident_bytes": 1 << 30}
    launch = {"schema": BASE_SCHEMA, "reader_boundary": universe, "rho2_parent": rho_parent,
              "p1_parent": p1_parent, "task554_parent": task_parent, "caps": caps}
    path = root / "base-launch.json"; path.write_bytes(canonical(launch))
    return path, launch


def build_separator(root: Path, base_path: Path, coordinate: int) -> dict[str, Any]:
    lam = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); lam[coordinate] = 1
    lam_rec = write_bytes(root, "lambda.bin", pack_trits(lam))
    rows = []
    pivot_positions = [position for position in range(PHYSICAL_WIDTH)
                       if position != coordinate][:2]
    for position in pivot_positions:
        row = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); row[position] = 1; rows.append(pack_trits(row))
    current_rec = write_bytes(root, "current-S.bin", b"".join(rows)); rolling = b"\0" * 32
    for row in rows:
        rolling = hashlib.sha256(rolling + row).digest()
    manifest = {"schema": MATERIALIZER_SCHEMA + ".separator-manifest.v1", "base_launch_sha256": sha(base_path.read_bytes()),
                "generation": 7, "row_count": 2, "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES,
                "order": "packed-row-major", "current_s": {"file": current_rec["file"], "bytes": current_rec["bytes"],
                "sha256": current_rec["sha256"], "rows": 2, "row_width": PHYSICAL_WIDTH,
                "row_bytes": PHYSICAL_PACKED_BYTES, "eof": True}, "lambda": lam_rec,
                "rolling_s_head": rolling.hex(), "eof": True}
    manifest_rec = write_json(root, "separator-manifest.json", manifest)
    return {"schema": MATERIALIZER_SCHEMA + ".separator-parent.v1", "root": str(root), "manifest": manifest_rec,
            "files": [current_rec, lam_rec]}


def build_chain(root: Path, tables: dict[str, Any], separator: dict[str, Any], actors: list[int]) -> tuple[dict[str, Any], dict[str, Any]]:
    files: list[dict[str, Any]] = []
    def put(name: str, data: bytes) -> dict[str, Any]:
        rec = write_bytes(root, name, data); files.append(rec); return rec
    def node(q: np.ndarray, word: dict[str, Any], predecessor: str | None, ids: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
        packed = pack_trits(q); unsigned = {"schema": LIVE_SCHEMA + ".RawDual", "separator_generation": separator["generation"],
            "separator_s_head_sha256": separator["rolling_s_head"], "lambda_sha256": separator["lambda_sha256"], "character": 0,
            "B_adj_table_identity": tables["identity"]["adjoint:B"], "word_node": word,
            "actor_table_identities_along_w": ids, "raw_q_packed_sha256": sha(packed), "raw_q_packed_offset": 0,
            "raw_q_packed_length": SOURCE_PACKED_BYTES, "raw_predecessor_sha256": predecessor}
        value = {**unsigned, "sha256": sha(canonical(unsigned))}; rec = put("raw-q-" + str(len(files)) + ".bin", packed)
        return value, {"raw_dual_sha256": value["sha256"], "file": rec["file"], "offset": 0,
                       "length": len(packed), "sha256": rec["sha256"]}
    current = apply_adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, separator_lambda(separator))
    root_node, root_q = node(current, {"kind": "root", "actors": []}, None, [])
    edges: list[dict[str, Any]] = []; previous = root_node; previous_q = current; ids: list[str] = []
    for actor in actors:
        current = apply_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, previous_q)
        aid = tables["identity"]["adjoint:" + str(actor)]; ids = ids + [aid]
        child, receipt = node(current, {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"], "appended_actor": actor}, previous["sha256"], ids)
        edges.append({"schema": LIVE_SCHEMA + ".RawDualEdge", "parent_raw_dual_sha256": previous["sha256"],
                      "appended_actor": actor, "T_adj_table_identity": aid, "q_receipt": receipt,
                      "predecessor": previous["sha256"], "raw_dual": child})
        previous, previous_q = child, current
    normalized = put("normalized-pivot.bin", pack_trits(normalize_q(previous_q)))
    chain_body = {"schema": LIVE_SCHEMA + ".RawDualChain", "separator_generation": separator["generation"],
                  "separator_s_head_sha256": separator["rolling_s_head"], "lambda_sha256": separator["lambda_sha256"],
                  "character": 0, "root": str(root), "root_node": root_node, "root_q_receipt": root_q,
                  "edges": edges, "children": [], "files": files, "final_raw_dual_sha256": previous["sha256"]}
    chain = {**chain_body, "sha256": sha(canonical(chain_body))}
    lead = int(np.flatnonzero(previous_q)[0]); scale = 1 if int(previous_q[lead]) == 1 else 2
    pivot_body = {"schema": LIVE_SCHEMA + ".DualPivot", "raw_dual_sha256": previous["sha256"],
                  "prior_pivot_coefficients": [], "remainder_sha256": sha(previous_q.tobytes()), "lead": lead,
                  "scale": scale, "normalized_pivot_sha256": normalized["sha256"],
                  "normalized_pivot": {"file": normalized["file"], "offset": 0, "length": normalized["bytes"],
                                        "sha256": normalized["sha256"]}, "insertion_id": 0, "dual_rank_after": 1}
    pivot = {**pivot_body, "sha256": sha(canonical(pivot_body))}
    return chain, pivot


def separator_lambda(separator: dict[str, Any]) -> np.ndarray:
    return separator["_lambda"]


def normalize_q(value: np.ndarray) -> np.ndarray:
    positions = np.flatnonzero(value); require(len(positions), "dual_zero")
    scale = 1 if int(value[int(positions[0])]) == 1 else 2
    return ((scale * value.astype(np.uint16)) % 3).astype(np.uint8)


def build_fixture(kind: str) -> dict[str, Any]:
    root = Path(tempfile.mkdtemp(prefix="d972-r07-materializer-v1-"))
    base_path, _ = build_base(root, 0)
    base = validate_base(base_path)
    task_parent = {"root": str(Path(tempfile.gettempdir()) / "shadow-atelier-task712-9915928157"),
                   "run_id": 33814194630, "run_attempt": 1, "artifact_id": 9915928157,
                   "artifact_digest": TASK712_ARCHIVE_SHA}
    tables = read_task712(task_parent, 0)
    relations = build_relations(base); p1 = P1Reader(base)
    # Build a preliminary source with a two-edge noncommuting word.  The
    # separator coordinate is selected from the actual physical row, so both
    # scalar pairings are nonzero by construction.
    fixture_seed = 2
    fake_violation = {"origin_id": fixture_seed if kind == "seed" else 44, "origin_kind": "seed" if kind == "seed" else "actor",
                      "seed": fixture_seed if kind == "seed" else None, "basis_i": None if kind == "seed" else 0,
                      "actor": None if kind == "seed" else 1, "character": 0, "scalar": 1,
                      "schema": LIVE_SCHEMA + ".Violation", "raw_dual_sha256": "0" * 64,
                      "word_node_sha256": "0" * 64, "scalar_prefix_digest": "0" * 64,
                      "p1_manifest_sha256": base["p1"]["manifest_sha256"], "global_relation_stream_sha256": relations["sha256"],
                      "sha256": "0" * 64}
    if kind == "seed":
        direct = seed_source(fixture_seed, 0)
        for node, coefficient in relations["seeds"][fixture_seed]:
            add_scaled(direct, p1.row(node), 3 - coefficient)
    else:
        row = p1.row(0); direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        direct[:SOURCE_WIDTH] = apply_sparse(tables["forward"][1], SOURCE_WIDTH, SOURCE_WIDTH, row[:SOURCE_WIDTH])
        for node, coefficient in relations["actors"][0][0]:
            add_scaled(direct, p1.row(node), 3 - coefficient)
    acted = direct[:SOURCE_WIDTH].copy()
    for actor in (1, -1):
        acted = apply_sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
    physical = apply_sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
    nonzero = np.flatnonzero(physical)
    require(len(nonzero), "fixture_physical_support")
    coordinate = int(nonzero[0])
    # Recreate the base with the final rho2 coordinate before sealing separator.
    base_path.unlink(); root.joinpath("rho2.bin").unlink(); root.joinpath("rho2-manifest.json").unlink()
    base_path, _ = build_base(root, coordinate); base = validate_base(base_path)
    separator_parent = build_separator(root, base_path, coordinate)
    separator = validate_separator(separator_parent, base)
    separator["_lambda"] = separator["lambda"]
    chain, pivot = build_chain(root, tables, separator, [1, -1])
    final = chain["final_raw_dual_sha256"]
    raw_node = chain["edges"][-1]["raw_dual"]
    q = read_q(Path(chain["root"]).absolute(), chain["edges"][-1]["q_receipt"])
    scalar = dot_mod3(q, direct[:SOURCE_WIDTH]); require(scalar in (1, 2), "fixture_scalar")
    descriptor = {"origin_id": fixture_seed if kind == "seed" else 44, "origin_kind": kind,
                  "seed": fixture_seed if kind == "seed" else None, "basis_i": None if kind == "seed" else 0,
                  "actor": None if kind == "seed" else 1}
    prefix = fixture_scalar_prefix(descriptor["origin_id"], q, 0, tables, relations, p1)
    record = {"schema": LIVE_SCHEMA + ".Violation", "raw_dual_sha256": final, "character": 0,
              "word_node_sha256": sha(canonical(raw_node["word_node"])), **descriptor, "scalar": scalar,
              "scalar_prefix_digest": prefix,
              "p1_manifest_sha256": base["p1"]["manifest_sha256"], "global_relation_stream_sha256": relations["sha256"]}
    violation = {**record, "sha256": sha(canonical(record))}
    launch = {"schema": MATERIALIZER_SCHEMA + ".launch.v1", "mode": kind, "base_launch": str(base_path),
              "task712_parent": task_parent, "separator_parent": separator_parent, "raw_dual_chain": chain,
              "dual_pivot": pivot, "violation": violation, "character": 0,
              "out": str(root / "materializer-result.json"), "state_root": str(root / "physical-state")}
    launch_path = root / "violation-launch.json"; launch_path.write_bytes(canonical(launch))
    return {"root": root, "launch_path": launch_path, "launch": launch, "base": base,
            "tables": tables, "relations": relations, "p1": p1, "separator": separator,
            "chain": chain, "pivot": pivot, "violation": violation}


def run_violation_step(launch_path: Path, stop_before_commit: bool = False) -> dict[str, Any]:
    launch, launch_raw = read_json(launch_path, 1 << 24, "materializer_launch")
    require(isinstance(launch, dict) and set(launch) == {"schema", "mode", "base_launch", "task712_parent",
            "separator_parent", "raw_dual_chain", "dual_pivot", "violation", "character", "out", "state_root"} and
            launch["schema"] == MATERIALIZER_SCHEMA + ".launch.v1" and launch["mode"] in ("seed", "actor") and
            launch["character"] == 0, "materializer_launch")
    CALLS.update({key: 0 for key in CALLS})
    base = validate_base(Path(launch["base_launch"]))
    tables = read_task712(launch["task712_parent"], launch["character"])
    separator = validate_separator(launch["separator_parent"], base)
    chain = launch["raw_dual_chain"]
    relations = build_relations(base)
    validate_violation(launch["violation"], relations["row_count"])
    final_raw, final_q, _ = validate_chain(chain, tables, separator)
    validate_dual_pivot(launch["dual_pivot"], final_raw, final_q,
                        Path(chain["root"]).absolute(), chain["files"])
    p1 = P1Reader(base)
    try:
        material, files = materialize_violation(launch["violation"], base, separator, tables, chain, p1,
                                                relations, Path(launch["base_launch"]).parent)
        insertion = insert_physical(material, files, launch["violation"], separator,
                                    Path(launch["base_launch"]).parent, stop_before_commit)
    finally:
        p1.close()
    result = {"schema": MATERIALIZER_SCHEMA + ".result", "launch_sha256": sha(launch_raw),
              "violation": launch["violation"], "raw_materialization": material,
              "materialization_files": [files[key] for key in ("source", "acted", "physical")],
              "physical_pivot": insertion["pivot"], "physical_state": insertion["state_manifest"],
              "state_root": insertion["state_root"],
              "counters": dict(CALLS), "peak_large_arrays": 3,
              "ACTUAL_VIOLATION_MATERIALIZED": False, "ACTUAL_PHYSICAL_PIVOT_INSERTED": False,
              "GRADE2_MEMBER": "NOT_DECIDED", "GRADE2_NONMEMBER": "NOT_DECIDED",
              "A0": "NOT_DECLARED", "COMMON": "NOT_DECLARED", "COFINAL_LIFT": "NOT_DECLARED",
              "FAKE": "NOT_DECLARED", "IHARA": "NOT_DECLARED", "verified": False}
    Path(launch["out"]).write_bytes(canonical(result))
    return result


def expect_reject(action: Any) -> None:
    try:
        action()
    except (RuntimeError, UnknownResource, NotReady, OSError):
        return
    raise RuntimeError("mutation_accepted")


def selftest() -> dict[str, Any]:
    outputs: list[dict[str, Any]] = []
    fixtures = [build_fixture("seed"), build_fixture("actor")]
    for fixture in fixtures:
        result = run_violation_step(fixture["launch_path"])
        require(result["raw_materialization"]["schema"] == LIVE_SCHEMA + ".RawMaterialization" and
                result["physical_pivot"]["schema"] == LIVE_SCHEMA + ".PhysicalPivot" and
                result["physical_pivot"]["rank_before"] == 2 and result["physical_pivot"]["rank_after"] == 3,
                "fixture_terminal")
        outputs.append(result)
    fixture = fixtures[1]
    baseline = {path.name: sha(path.read_bytes()) for path in (fixture["root"] / "physical-state").glob("*")}
    expect_reject(lambda: run_violation_step(fixture["launch_path"], stop_before_commit=True))
    after = {path.name: sha(path.read_bytes()) for path in (fixture["root"] / "physical-state").glob("*")}
    require(baseline == after, "rollback_changed_state")
    bad = json.loads(json.dumps(fixture["launch"]))
    bad["raw_dual_chain"] = json.loads(json.dumps(bad["raw_dual_chain"]))
    bad["raw_dual_chain"]["edges"] = list(reversed(bad["raw_dual_chain"]["edges"]))
    unsigned = dict(bad["raw_dual_chain"]); unsigned.pop("sha256"); bad["raw_dual_chain"]["sha256"] = sha(canonical(unsigned))
    bad_path = fixture["root"] / "bad-launch.json"; bad_path.write_bytes(canonical(bad))
    expect_reject(lambda: run_violation_step(bad_path))
    return {"schema": MATERIALIZER_SCHEMA + ".selftest", "status": "PASS", "cases": ["seed", "actor"],
            "materialized_rows": 2, "physical_pivots": 2, "two_edge_word": True,
            "nonempty_separator_rows": 2, "rollback": True, "peak_large_arrays": 3,
            "dense_defect_matrix": False, "full_closure": False,
            "ACTUAL_VIOLATION_MATERIALIZED": False, "ACTUAL_PHYSICAL_PIVOT_INSERTED": False,
            "GRADE2_MEMBER/NONMEMBER": "NOT_DECIDED", "verified": False}


# ---------------------------------------------------------------------------
# v2 release path.  The v1 helpers above are retained only as historical
# source context; the public v2 entry points below are the paths exercised by
# this file.  They deliberately use the v15 scalar ABI and file-backed v2
# lower/physical parents.

V2_SEPARATOR_SCHEMA = MATERIALIZER_SCHEMA + ".separator-manifest.v2"
V2_STATE_SCHEMA = MATERIALIZER_SCHEMA + ".physical-state.v2"
V2_HEAD_SCHEMA = MATERIALIZER_SCHEMA + ".HEAD.v1"
V2_PIVOT_SCHEMA = MATERIALIZER_SCHEMA + ".PhysicalPivotRecord"
V2_PIVOT_EOF_SCHEMA = MATERIALIZER_SCHEMA + ".PhysicalPivotRecordEOF"


class PhysicalStateReader:
    """Read one packed physical row at a time from the authenticated parent."""

    def __init__(self, root: Path, current: dict[str, Any], rows: list[dict[str, Any]]):
        self.root = root
        self.current = current
        self.rows = rows
        self.stream = (root / current["file"]).open("rb")
        self.buffer = bytearray(PHYSICAL_PACKED_BYTES)

    def row(self, index: int) -> np.ndarray:
        require(plain_int(index) and 0 <= index < len(self.rows), "physical_row_index")
        self.stream.seek(index * PHYSICAL_PACKED_BYTES)
        count = self.stream.readinto(self.buffer)
        require(count == PHYSICAL_PACKED_BYTES, "physical_row_eof")
        return unpack_trits(bytes(self.buffer), PHYSICAL_WIDTH)

    def packed(self, index: int) -> bytes:
        require(plain_int(index) and 0 <= index < len(self.rows), "physical_packed_index")
        self.stream.seek(index * PHYSICAL_PACKED_BYTES)
        raw = self.stream.read(PHYSICAL_PACKED_BYTES)
        require(len(raw) == PHYSICAL_PACKED_BYTES, "physical_packed_eof")
        return raw

    def close(self) -> None:
        self.stream.close()


def _read_pivot_record(line: bytes, pivot_id: int) -> dict[str, Any]:
    require(line and line.endswith(b"\n"), "physical_transcript_eof")
    try:
        value = json.loads(line[:-1].decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("physical_transcript_json") from exc
    keys = {"schema", "pivot_id", "lead", "normalized_row", "raw_origin",
            "generation_before", "generation_after", "rank_before", "rank_after",
            "prior_pivot_coefficients", "parent_prefix_sha256", "rolling_head"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == V2_PIVOT_SCHEMA and value["pivot_id"] == pivot_id and
            plain_int(value["lead"]) and 0 <= value["lead"] < PHYSICAL_WIDTH,
            "physical_transcript_shape")
    require(canonical(value) == line, "physical_transcript_canonical")
    loc = value["normalized_row"]
    require(isinstance(loc, dict) and set(loc) == {"offset", "length", "sha256"} and
            loc["offset"] == pivot_id * PHYSICAL_PACKED_BYTES and
            loc["length"] == PHYSICAL_PACKED_BYTES, "physical_transcript_location")
    digest_string(loc["sha256"], "physical_transcript_row_digest")
    origin = value["raw_origin"]
    require(isinstance(origin, dict) and set(origin) == {"kind", "id"} and
            isinstance(origin["kind"], str) and origin["kind"] and
            plain_int(origin["id"]) and origin["id"] >= 0,
            "physical_transcript_origin")
    require(all(plain_int(value[key]) and value[key] >= 0 for key in
                ("generation_before", "generation_after", "rank_before", "rank_after")),
            "physical_transcript_generation")
    require(isinstance(value["prior_pivot_coefficients"], list),
            "physical_transcript_coefficients")
    digest_string(value["parent_prefix_sha256"], "physical_transcript_parent_prefix")
    digest_string(value["rolling_head"], "physical_transcript_head")
    return value


def _validate_physical_separator(parent: Any, base: dict[str, Any]) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) ==
            {"schema", "root", "manifest", "files"} and
            parent["schema"] == MATERIALIZER_SCHEMA + ".separator-parent.v2",
            "separator_parent_v2")
    root = Path(parent["root"]).absolute()
    manifest, manifest_raw = read_json(root / parent["manifest"]["file"],
                                       base["caps"]["manifest_bytes"],
                                       "separator_manifest_v2")
    keys = {"schema", "base_launch_sha256", "generation", "row_count", "row_width",
            "row_bytes", "order", "current_s", "pivot_transcript", "lambda",
            "rolling_s_head", "head_file", "eof"}
    require(set(manifest) == keys and manifest["schema"] == V2_SEPARATOR_SCHEMA and
            manifest["base_launch_sha256"] == base["launch_sha256"] and
            plain_int(manifest["generation"]) and manifest["generation"] >= 0 and
            plain_int(manifest["row_count"]) and manifest["row_count"] >= 0 and
            manifest["row_width"] == PHYSICAL_WIDTH and
            manifest["row_bytes"] == PHYSICAL_PACKED_BYTES and
            manifest["order"] == "packed-row-major" and manifest["eof"] is True and
            parent["manifest"] == {"file": parent["manifest"]["file"],
                                    "bytes": len(manifest_raw),
                                    "sha256": sha(manifest_raw)},
            "separator_manifest_v2_shape")
    current = manifest["current_s"]
    require(isinstance(current, dict) and set(current) ==
            {"file", "bytes", "sha256", "rows", "row_width", "row_bytes", "eof"} and
            current["rows"] == manifest["row_count"] and
            current["row_width"] == PHYSICAL_WIDTH and
            current["row_bytes"] == PHYSICAL_PACKED_BYTES and current["eof"] is True and
            current["bytes"] == current["rows"] * PHYSICAL_PACKED_BYTES,
            "separator_current_v2_shape")
    lambda_rec = manifest["lambda"]
    require(isinstance(lambda_rec, dict) and set(lambda_rec) ==
            {"file", "bytes", "sha256"} and lambda_rec["bytes"] == PHYSICAL_PACKED_BYTES,
            "separator_lambda_v2_shape")
    transcript = manifest["pivot_transcript"]
    require(isinstance(transcript, dict) and set(transcript) ==
            {"file", "bytes", "sha256", "rows", "eof"} and
            transcript["rows"] == manifest["row_count"] and transcript["eof"] is True,
            "separator_transcript_receipt")
    head_ref = manifest["head_file"]
    require(isinstance(head_ref, dict) and set(head_ref) == {"file"} and
            Path(head_ref["file"]).name == head_ref["file"],
            "separator_head_receipt")
    head_candidates = [item for item in parent["files"]
                       if isinstance(item, dict) and item.get("file") == head_ref["file"]]
    require(len(head_candidates) == 1, "separator_head_roster")
    head_rec = head_candidates[0]
    expected_files = [{"file": current["file"], "bytes": current["bytes"],
                       "sha256": current["sha256"]},
                      {"file": transcript["file"], "bytes": transcript["bytes"],
                       "sha256": transcript["sha256"]}, lambda_rec, head_rec]
    require(isinstance(parent["files"], list) and
            sorted(parent["files"], key=lambda x: x["file"]) ==
            sorted(expected_files, key=lambda x: x["file"]), "separator_v2_roster")
    lam_raw = receipt_bytes(root, lambda_rec, PHYSICAL_PACKED_BYTES, "separator_lambda_v2")
    lam = unpack_trits(lam_raw, PHYSICAL_WIDTH)
    head_raw = receipt_bytes(root, head_rec, 1 << 20, "separator_head_v2")
    head = json.loads(head_raw.decode("ascii"))
    require(canonical(head) == head_raw and set(head) ==
            {"schema", "manifest_file", "manifest_sha256", "generation", "rank",
             "rolling_s_head", "eof"} and head["schema"] == V2_HEAD_SCHEMA and
            head["manifest_file"] == parent["manifest"]["file"] and
            head["manifest_sha256"] == sha(manifest_raw) and
            head["generation"] == manifest["generation"] and
            head["rank"] == manifest["row_count"] and
            head["rolling_s_head"] == manifest["rolling_s_head"] and
            head["eof"] is True, "separator_head_binding")
    rows_meta: list[dict[str, Any]] = []
    current_path = root / current["file"]
    current_hash = hashlib.sha256(); rolling = b"\0" * 32
    previous_lead = -1
    with current_path.open("rb") as stream:
        for index in range(current["rows"]):
            packed = stream.read(PHYSICAL_PACKED_BYTES)
            require(len(packed) == PHYSICAL_PACKED_BYTES, "separator_current_v2_eof")
            row = unpack_trits(packed, PHYSICAL_WIDTH)
            positions = np.flatnonzero(row)
            require(len(positions), "separator_zero_pivot")
            lead = int(positions[0]); require(lead > previous_lead, "separator_lead_order")
            require(dot_mod3(lam, row) == 0, "separator_lambda_current_v2")
            current_hash.update(packed); rolling = hashlib.sha256(rolling + packed).digest()
            rows_meta.append({"pivot_id": index, "lead": lead,
                              "offset": index * PHYSICAL_PACKED_BYTES,
                              "length": PHYSICAL_PACKED_BYTES,
                              "sha256": sha(packed)})
            previous_lead = lead; CALLS["separator_rows"] += 1
        require(stream.read(1) == b"", "separator_current_v2_trailing")
    require(current_hash.hexdigest() == current["sha256"] and
            rolling.hex() == manifest["rolling_s_head"], "separator_current_v2_digest")
    transcript_path = root / transcript["file"]
    transcript_records: list[dict[str, Any]] = []
    transcript_hash = hashlib.sha256(); body_hash = hashlib.sha256(); body_bytes = 0
    transcript_head = b"\0" * 32
    with transcript_path.open("rb") as stream:
        for index in range(transcript["rows"]):
            line = stream.readline(); record = _read_pivot_record(line, index)
            transcript_hash.update(line); body_hash.update(line); body_bytes += len(line)
            require(record["lead"] == rows_meta[index]["lead"] and
                    record["normalized_row"] == {"offset": rows_meta[index]["offset"],
                                                  "length": PHYSICAL_PACKED_BYTES,
                                                  "sha256": rows_meta[index]["sha256"]} and
                    record["parent_prefix_sha256"] == current["sha256"] and
                    record["generation_before"] == manifest["generation"] and
                    record["generation_after"] == manifest["generation"] and
                    record["rank_before"] == index and record["rank_after"] == index + 1,
                    "separator_transcript_row_join")
            transcript_records.append(record)
            unsigned = dict(record); record_head = unsigned.pop("rolling_head")
            require(record_head == sha(transcript_head + canonical(unsigned)),
                    "separator_transcript_head_replay")
            transcript_head = bytes.fromhex(record_head)
        eof_line = stream.readline(); require(eof_line and eof_line.endswith(b"\n"),
                                              "separator_transcript_marker_eof")
        transcript_hash.update(eof_line)
        marker = json.loads(eof_line[:-1].decode("ascii"))
        require(canonical(marker) == eof_line and set(marker) ==
                {"schema", "rows", "body_bytes", "body_sha256", "rolling_head", "eof"} and
                marker["schema"] == V2_PIVOT_EOF_SCHEMA and marker["rows"] == transcript["rows"] and
                marker["body_bytes"] == body_bytes and marker["body_sha256"] == body_hash.hexdigest() and
                marker["rolling_head"] == transcript_head.hex() and marker["eof"] is True and
                stream.read(1) == b"", "separator_transcript_marker")
    require(transcript_hash.hexdigest() == transcript["sha256"],
            "separator_transcript_digest")
    require(dot_mod3(lam, base["rho2"]["dense"]) == 1, "separator_lambda_rho2_v2")
    return {"root": root, "manifest": manifest,
            "manifest_sha256": sha(manifest_raw), "generation": manifest["generation"],
            "rolling_s_head": manifest["rolling_s_head"],
            "rolling_s_head_head": manifest["rolling_s_head"],
            "lambda": lam, "_lambda": lam,
            "lambda_sha256": sha(lam_raw), "rows": rows_meta,
            "reader": PhysicalStateReader(root, current, rows_meta),
            "head_file": head_ref, "head_receipt": head_rec,
            "transcript_head": transcript_head.hex(),
            "transcript_records": transcript_records,
            "current_record": current, "transcript_record": transcript}


# Keep the old name used by the rest of the module, but route the public path
# through the v2 file-backed validator.
validate_separator = _validate_physical_separator


def validate_scalar_parent(parent: Any, launch: dict[str, Any], final_raw: dict[str, Any],
                           chain: dict[str, Any], pivot: dict[str, Any],
                           violation: dict[str, Any], base: dict[str, Any],
                           tables: dict[str, Any], relations: dict[str, Any],
                           p1: P1Reader) -> dict[str, Any]:
    """Bind the complete stable v15 scalar result without redialects."""
    require(isinstance(parent, dict) and set(parent) ==
            {"root", "file", "bytes", "sha256"}, "scalar_parent_receipt")
    root = Path(parent["root"]).absolute()
    raw = receipt_bytes(root, {"file": parent["file"], "bytes": parent["bytes"],
                               "sha256": parent["sha256"]}, 1 << 28,
                       "scalar_parent_payload")
    value = json.loads(raw.decode("ascii"))
    require(canonical(value) == raw and value.get("schema") == LIVE_SCHEMA + ".result",
            "scalar_parent_schema")
    expected_keys = {"schema", "launch_sha256", "task712_manifest_sha256",
                     "separator_generation", "separator_s_head_sha256",
                     "raw_dual_chain_sha256", "raw_dual", "prior_dual_state_sha256",
                     "dual_pivot", "p1_manifest_sha256", "global_relation_stream_sha256",
                     "value_vector_sha256", "result", "physical_provider",
                     "current_s_provider", "extra_open_count",
                     "throughput_rows_per_second", "counters", "dual_replay",
                     "ACTUAL_GRADE2_SCALAR_RUN", "cross_checked", "GRADE2_MEMBER",
                     "GRADE2_NONMEMBER", "A0", "COMMON", "COFINAL_LIFT", "FAKE",
                     "IHARA", "verified"}
    require(set(value) == expected_keys and value["raw_dual_chain_sha256"] ==
            chain["sha256"] and value["raw_dual"] == final_raw and
            value["dual_pivot"] == pivot and value["result"] == violation and
            value["separator_generation"] == chain["separator_generation"] and
            value["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
            value["task712_manifest_sha256"] == tables["manifest_sha256"] and
            value["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and
            value["global_relation_stream_sha256"] == relations["sha256"] and
            isinstance(value["value_vector_sha256"], list) and
            len(value["value_vector_sha256"]) == 5 and
            value["physical_provider"] == "NOT_READY:authenticated_physical_provider" and
            value["current_s_provider"] == "NOT_READY:authenticated_current_S_provider" and
            value["ACTUAL_GRADE2_SCALAR_RUN"] is False and
            value["cross_checked"] is False and value["verified"] is False,
            "scalar_parent_envelope_join")
    digest_string(value["prior_dual_state_sha256"], "scalar_parent_prior_state")
    for digest in value["value_vector_sha256"]:
        digest_string(digest, "scalar_parent_value_vector")
    # This is the decisive provenance check for F3: recompute every prefix
    # record from authenticated P1/Task554 data, rather than trusting its seal.
    prefix_reader = p1
    recomputed = fixture_scalar_prefix(violation["origin_id"],
                                       read_q(Path(chain["root"]).absolute(),
                                              chain["edges"][-1]["q_receipt"]),
                                       violation["character"], tables, relations,
                                       prefix_reader)
    require(recomputed == violation["scalar_prefix_digest"],
            "scalar_parent_prefix_replay")
    return {"root": root, "raw": raw, "value": value, "sha256": parent["sha256"]}


def _validate_v2_raw_dual_chain(chain: Any, tables: dict[str, Any],
                                separator: dict[str, Any]) -> tuple[dict[str, Any], np.ndarray, list[int]]:
    """Replay the v15 root/path and its four named children independently."""
    keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256",
            "character", "root", "root_node", "root_q_receipt", "edges", "children",
            "files", "final_raw_dual_sha256", "sha256"}
    require(isinstance(chain, dict) and set(chain) == keys and
            chain["schema"] == LIVE_SCHEMA + ".RawDualChain", "raw_chain_v2_keys")
    body = dict(chain); seal = body.pop("sha256")
    require(seal == sha(canonical(body)) and chain["separator_generation"] == separator["generation"] and
            chain["separator_s_head_sha256"] == separator["rolling_s_head"] and
            chain["lambda_sha256"] == separator["lambda_sha256"] and
            plain_int(chain["character"]) and 0 <= chain["character"] < 4,
            "raw_chain_v2_parent")
    root = Path(chain["root"]).absolute()
    require(isinstance(chain["files"], list) and
            len({item["file"] for item in chain["files"]}) == len(chain["files"]),
            "raw_chain_v2_files")
    for item in chain["files"]:
        receipt_bytes(root, item, 1 << 28, "raw_chain_v2_file")
    node_keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256",
                 "character", "B_adj_table_identity", "word_node",
                 "actor_table_identities_along_w", "raw_q_packed_sha256",
                 "raw_q_packed_offset", "raw_q_packed_length", "raw_predecessor_sha256", "sha256"}
    def node(value: Any) -> None:
        require(isinstance(value, dict) and set(value) == node_keys and
                value["schema"] == LIVE_SCHEMA + ".RawDual", "raw_node_v2_keys")
        unsigned = dict(value); node_seal = unsigned.pop("sha256")
        require(node_seal == sha(canonical(unsigned)) and
                value["separator_generation"] == chain["separator_generation"] and
                value["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
                value["lambda_sha256"] == chain["lambda_sha256"] and
                value["character"] == chain["character"] and
                value["B_adj_table_identity"] == tables["identity"]["adjoint:B"] and
                value["raw_q_packed_offset"] == 0 and
                value["raw_q_packed_length"] == SOURCE_PACKED_BYTES,
                "raw_node_v2_join")
        digest_string(value["raw_q_packed_sha256"], "raw_node_v2_digest")
    current = chain["root_node"]; node(current)
    require(current["word_node"] == {"kind": "root", "actors": []} and
            current["raw_predecessor_sha256"] is None and
            chain["root_q_receipt"]["raw_dual_sha256"] == current["sha256"] and
            chain["root_q_receipt"]["sha256"] == current["raw_q_packed_sha256"],
            "raw_chain_v2_root")
    q = read_q(root, chain["root_q_receipt"])
    expected = apply_adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH,
                             separator["lambda"])
    require(q.tobytes() == expected.tobytes(), "raw_chain_v2_root_recompute")
    actors: list[int] = []
    for edge in chain["edges"]:
        require(isinstance(edge, dict) and set(edge) ==
                {"schema", "parent_raw_dual_sha256", "appended_actor",
                 "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and
                edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "raw_edge_v2_keys")
        child = edge["raw_dual"]; node(child); actor = edge["appended_actor"]
        require(actor in ACTORS and edge["parent_raw_dual_sha256"] == current["sha256"] and
                edge["predecessor"] == current["sha256"] and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == current["sha256"] and
                child["word_node"] == {"kind": "edge", "parent_raw_dual_sha256": current["sha256"],
                                        "appended_actor": actor} and
                child["actor_table_identities_along_w"] ==
                current["actor_table_identities_along_w"] + [edge["T_adj_table_identity"]],
                "raw_edge_v2_join")
        expected = apply_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, q)
        require(edge["q_receipt"]["raw_dual_sha256"] == child["sha256"] and
                edge["q_receipt"]["sha256"] == child["raw_q_packed_sha256"],
                "raw_edge_v2_receipt")
        q = read_q(root, edge["q_receipt"])
        require(q.tobytes() == expected.tobytes(), "raw_edge_v2_recompute")
        current = child; actors.append(actor); CALLS["raw_edges"] += 1
    require(current["sha256"] == chain["final_raw_dual_sha256"] and
            isinstance(chain["children"], list) and len(chain["children"]) == len(ACTORS),
            "raw_chain_v2_final")
    for index, edge in enumerate(chain["children"]):
        require(isinstance(edge, dict) and set(edge) ==
                {"schema", "parent_raw_dual_sha256", "appended_actor",
                 "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and
                edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "raw_child_v2_keys")
        child = edge["raw_dual"]; node(child); actor = ACTORS[index]
        require(edge["parent_raw_dual_sha256"] == current["sha256"] and
                edge["predecessor"] == current["sha256"] and edge["appended_actor"] == actor and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == current["sha256"] and
                child["word_node"] == {"kind": "edge", "parent_raw_dual_sha256": current["sha256"],
                                        "appended_actor": actor},
                "raw_child_v2_parent")
        expected = apply_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, q)
        require(edge["q_receipt"]["raw_dual_sha256"] == child["sha256"],
                "raw_child_v2_receipt")
        child_q = read_q(root, edge["q_receipt"])
        require(child_q.tobytes() == expected.tobytes(), "raw_child_v2_recompute")
    return current, q, actors


validate_chain = _validate_v2_raw_dual_chain


def _validate_v2_dual_pivot(value: Any, final_raw: dict[str, Any], final_q: np.ndarray,
                            root: Path, files: list[dict[str, Any]]) -> None:
    """Check the sealed v15 DualPivot envelope; never substitute normalized q."""
    keys = {"schema", "raw_dual_sha256", "prior_state_head_sha256",
            "prior_pivot_coefficients", "remainder_sha256", "raw_lead",
            "raw_lead_scalar", "lead", "scale", "normalized_pivot_sha256",
            "normalized_pivot", "rank_before", "insertion_id", "dual_rank_after",
            "next_state_head_sha256", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == LIVE_SCHEMA + ".DualPivot", "dual_pivot_v2_keys")
    unsigned = dict(value); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and value["raw_dual_sha256"] == final_raw["sha256"],
            "dual_pivot_v2_seal")
    require(isinstance(value["prior_pivot_coefficients"], list) and
            plain_int(value["rank_before"]) and value["rank_before"] >= 0 and
            value["insertion_id"] == value["rank_before"] and
            value["dual_rank_after"] == value["rank_before"] + 1,
            "dual_pivot_v2_rank")
    raw_positions = np.flatnonzero(final_q)
    require(len(raw_positions) and value["raw_lead"] == int(raw_positions[0]) and
            value["raw_lead_scalar"] == int(final_q[value["raw_lead"]]) and
            value["raw_lead_scalar"] in (1, 2),
            "dual_pivot_v2_raw")
    previous = -1
    for item in value["prior_pivot_coefficients"]:
        require(isinstance(item, list) and len(item) == 2 and plain_int(item[0]) and
                previous < item[0] < value["rank_before"] and item[1] in (1, 2),
                "dual_pivot_v2_coefficients")
        previous = item[0]
    if not value["prior_pivot_coefficients"]:
        require(value["lead"] == value["raw_lead"] and
                value["remainder_sha256"] == sha(pack_trits(final_q)),
                "dual_pivot_v2_remainder")
    else:
        require(plain_int(value["lead"]) and 0 <= value["lead"] < SOURCE_WIDTH,
                "dual_pivot_v2_lead_shape")
    scale = 1 if value["raw_lead_scalar"] == 1 else 2
    require(value["scale"] == scale and value["scale"] in (1, 2), "dual_pivot_v2_scale")
    loc = value["normalized_pivot"]
    require(isinstance(loc, dict) and set(loc) == {"file", "offset", "length", "sha256"} and
            loc["offset"] == 0 and loc["length"] == SOURCE_PACKED_BYTES and
            any(item == {"file": loc["file"], "bytes": loc["length"],
                        "sha256": loc["sha256"]} for item in files), "dual_pivot_v2_location")
    packed = receipt_bytes(root, {"file": loc["file"], "bytes": loc["length"],
                                  "sha256": loc["sha256"]}, 1 << 28,
                           "dual_pivot_v2_normalized")
    normalized = unpack_trits(packed, SOURCE_WIDTH)
    require(value["normalized_pivot_sha256"] == sha(packed) and
            len(np.flatnonzero(normalized)) and
            int(np.flatnonzero(normalized)[0]) == value["lead"],
            "dual_pivot_v2_normalized")
    if not value["prior_pivot_coefficients"]:
        expected = (scale * final_q.astype(np.uint16) % 3).astype(np.uint8)
        require(normalized.tobytes() == expected.tobytes() and
                value["next_state_head_sha256"] == _dual_next_head(
                    value["prior_state_head_sha256"], value["insertion_id"],
                    value["lead"], value["normalized_pivot_sha256"],
                    final_raw["sha256"], value["remainder_sha256"],
                    value["dual_rank_after"]), "dual_pivot_v2_replay")
    digest_string(value["prior_state_head_sha256"], "dual_pivot_v2_prior_head")
    digest_string(value["next_state_head_sha256"], "dual_pivot_v2_next_head")


validate_dual_pivot = _validate_v2_dual_pivot


def _lower_reconstruct(violation: dict[str, Any], base: dict[str, Any],
                       tables: dict[str, Any], relations: dict[str, Any],
                       p1: P1Reader, lower: LowerReader) -> dict[str, Any]:
    kind, origin, basis, actor = origin_descriptor(violation, relations["row_count"])
    character = violation["character"]
    relation_terms = relations["seeds"][origin] if kind == "seed" else \
        relations["actors"][basis][ACTORS.index(actor)]
    # Build all four character projector blocks.  The selected block is only
    # chosen after every lower and source block has been replayed.
    direct_full = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
    reduced_full = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
    lower_entries: list[dict[str, Any]] = []
    selected_source: np.ndarray | None = None
    selected_reduced_lower: np.ndarray | None = None
    direct_lower_selected: np.ndarray | None = None
    for current_character in range(len(CHARACTERS)):
        if kind == "seed":
            direct = seed_source(origin, current_character)
        else:
            full_basis = p1.row(basis)
            direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
            begin = current_character * SOURCE_WIDTH
            direct[begin:begin + SOURCE_WIDTH] = apply_sparse(
                tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                full_basis[begin:begin + SOURCE_WIDTH])
        relation = direct.copy()
        begin = current_character * SOURCE_WIDTH
        for node, coefficient in relation_terms:
            # The four projector blocks are replayed separately.  Restricting
            # the truncation to this block is the typed v15 source operation;
            # it prevents a row from another character being mistaken for a
            # projector result.
            p1_row = p1.row(node)
            add_scaled(relation[begin:begin + SOURCE_WIDTH],
                       p1_row[begin:begin + SOURCE_WIDTH], 3 - coefficient)
        require(not np.any(direct[:begin]) and
                not np.any(direct[begin + SOURCE_WIDTH:]) and
                not np.any(relation[:begin]) and
                not np.any(relation[begin + SOURCE_WIDTH:]),
                "projector_block_support_v2")
        direct_lower = lower.row("origin", origin, current_character)
        reduced_lower = direct_lower.copy()
        for node, coefficient in relation_terms:
            add_scaled(reduced_lower, lower.row("p1", node, current_character),
                       3 - coefficient)
        direct_lower_count = int(np.count_nonzero(direct_lower))
        reduced_lower_count = int(np.count_nonzero(reduced_lower))
        CALLS["lower_coordinates"] += LOWER_WIDTH * 2
        require(reduced_lower_count == 0, "lower_zero_v2")
        direct_full[begin:begin + SOURCE_WIDTH] = direct[begin:begin + SOURCE_WIDTH]
        reduced_full[begin:begin + SOURCE_WIDTH] = relation[begin:begin + SOURCE_WIDTH]
        lower_entries.append({"character": current_character,
                              "width": LOWER_WIDTH,
                              "direct_nonzero_count": direct_lower_count,
                              "reduced_zero_count": LOWER_WIDTH,
                              "direct_source_sha256": sha(direct[begin:begin + SOURCE_WIDTH].tobytes()),
                              "reduced_source_sha256": sha(relation[begin:begin + SOURCE_WIDTH].tobytes()),
                              "direct_sha256": sha(direct_lower.tobytes()),
                              "reduced_sha256": sha(reduced_lower.tobytes())})
        if current_character == character:
            selected_source = relation[begin:begin + SOURCE_WIDTH].copy()
            selected_reduced_lower = reduced_lower
            direct_lower_selected = direct_lower
        CALLS["projector_resolutions"] += 1
    require(selected_source is not None and selected_reduced_lower is not None and
            direct_lower_selected is not None, "projector_selection")
    return {"kind": kind, "origin": origin, "basis_i": basis, "actor": actor,
            "relation_terms": relation_terms, "direct_full": direct_full,
            "reduced_full": reduced_full, "source": selected_source,
            "roots": [{"basis_i": node, "coefficient": coefficient,
                        "root_sha256": p1.roots[node], "node": node,
                        "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES}
                       for node, coefficient in relation_terms],
            "direct_sha256": sha(direct_full.tobytes()),
            "reduced_sha256": sha(reduced_full.tobytes()),
            "lower_entries": lower_entries,
            "lower_zero": {"width": LOWER_WIDTH, "characters": len(CHARACTERS),
                            "direct_sha256": sha(direct_lower_selected.tobytes()),
                            "reduced_sha256": sha(selected_reduced_lower.tobytes()),
                            "direct_nonzero_count": int(np.count_nonzero(direct_lower_selected)),
                            "reduced_zero_count": LOWER_WIDTH}}


def _noncommuting_control(tables: dict[str, Any], p1: P1Reader,
                          relations: dict[str, Any]) -> dict[str, Any]:
    """Authenticate the fixed noncommuting `(1,2)` order control."""
    direct = seed_source(2, 0)
    for node, coefficient in relations["seeds"][2]:
        add_scaled(direct, p1.row(node), 3 - coefficient)
    source = direct[:SOURCE_WIDTH].copy()
    correct_source = source.copy(); wrong_source = source.copy()
    for actor in (2, 1):
        correct_source = apply_sparse(tables["forward"][actor], SOURCE_WIDTH,
                                      SOURCE_WIDTH, correct_source)
    for actor in (1, 2):
        wrong_source = apply_sparse(tables["forward"][actor], SOURCE_WIDTH,
                                    SOURCE_WIDTH, wrong_source)
    correct = apply_sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH,
                           correct_source)
    wrong = apply_sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH,
                         wrong_source)
    correct_sha = sha(pack_trits(correct)); wrong_sha = sha(pack_trits(wrong))
    require(correct_sha == "63a8f0c01693088050ba4751f1898da6bd83663e42e4383dfb907a110f4d8bad" and
            wrong_sha == "42275d9aff5f3c678f6a07a02e13a4da81f8883fe22573bc9686eec6937e26e6" and
            np.count_nonzero(correct != wrong) == 1501, "noncommuting_control")
    CALLS["noncommuting_controls"] += 1
    return {"stored_actors": [1, 2], "correct_application": [2, 1],
            "wrong_application": [1, 2], "correct_sha256": correct_sha,
            "wrong_sha256": wrong_sha, "differing_coordinates": 1501,
            "semantic_wrong_order_rejected": True}

def reconstruct_source(violation: dict[str, Any], base: dict[str, Any],
                       tables: dict[str, Any], relations: dict[str, Any],
                       p1: P1Reader, lower: LowerReader | None = None) -> dict[str, Any]:
    require(lower is not None, "lower_reader_required")
    return _lower_reconstruct(violation, base, tables, relations, p1, lower)


def materialize_violation(violation: dict[str, Any], base: dict[str, Any],
                          separator: dict[str, Any], tables: dict[str, Any],
                          chain: dict[str, Any], p1: P1Reader,
                          relations: dict[str, Any], root: Path,
                          scalar_parent: dict[str, Any] | None = None,
                          lower: LowerReader | None = None) -> tuple[dict[str, Any], dict[str, Any]]:
    validate_violation(violation, relations["row_count"])
    final, raw_q, actors = validate_chain(chain, tables, separator)
    require(final["sha256"] == violation["raw_dual_sha256"] and
            sha(canonical(final["word_node"])) == violation["word_node_sha256"] and
            violation["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and
            violation["global_relation_stream_sha256"] == relations["sha256"],
            "violation_parent_join_v2")
    require(scalar_parent is not None and lower is not None,
            "scalar_parent_or_lower_pending")
    # The launch boundary validates the v15 envelope before this function is
    # called; retaining the receipt here makes the materialization output
    # explicitly tied to that accepted scalar parent.
    source = reconstruct_source(violation, base, tables, relations, p1, lower)
    control = _noncommuting_control(tables, p1, relations)
    acted = source["source"].copy(); path_receipts: list[dict[str, Any]] = []
    # Stored raw-dual path is `(t1,...,tk)`.  Forward application is reverse
    # traversal so the primal row is B T_t1 ... T_tk d.
    for actor in reversed(actors):
        before = sha(acted.tobytes())
        acted = apply_sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
        after = sha(acted.tobytes())
        path_receipts.append({"actor": actor,
                              "table_identity": tables["identity"]["forward:" + str(actor)],
                              "before_sha256": before, "after_sha256": after})
        CALLS["forward_T_edges"] += 1
    physical = apply_sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
    CALLS["forward_B_calls"] += 1
    q_pair = dot_mod3(raw_q, source["source"])
    lambda_pair = dot_mod3(separator["lambda"], physical)
    require(q_pair == lambda_pair == violation["scalar"] and q_pair in (1, 2),
            "scalar_equality_v2")
    projector = {"character": violation["character"], "source_width": P1_ROW_TRITS,
                 "slice_width": SOURCE_WIDTH, "resolution": [0, 1, 2, 3],
                 "all_projectors": source["lower_entries"],
                 "full_reduced_sha256": sha(source["reduced_full"].tobytes()),
                 "selected_sha256": sha(source["source"].tobytes())}
    body = {"violation_sha256": violation["sha256"],
            "source_origin_and_relation": {
                "origin_id": source["origin"], "origin_kind": source["kind"],
                "seed": source["origin"] if source["kind"] == "seed" else None,
                "basis_i": source["basis_i"], "actor": source["actor"],
                "direct_side_sha256": source["direct_sha256"],
                "reduced_side_sha256": source["reduced_sha256"],
                "relation_terms": source["relation_terms"],
                "relation_stream_sha256": relations["sha256"],
                "p1_manifest_sha256": base["p1"]["manifest_sha256"]},
            "ordered_p1_lift_roots": source["roots"],
            "lower_zero_receipt": source["lower_zero"],
            "projector_receipt": projector,
            "raw_source_sha256": sha(pack_trits(source["source"])),
            "word_path_and_forward_T_tables": {
                "raw_dual_sha256": final["sha256"],
                "nonreversed_actors": actors,
                "applied_actors": list(reversed(actors)),
                "T_table_identities": [tables["identity"]["forward:" + str(actor)]
                                        for actor in actors],
                "applied_T_table_identities": [item["table_identity"]
                                                for item in path_receipts],
                "edges": path_receipts,
                "noncommuting_control": control},
            "acted_source_sha256": sha(pack_trits(acted)),
            "forward_B_table_identity": tables["identity"]["forward:B"],
            "raw_physical_sha256": sha(pack_trits(physical)),
            "scalar_equality_receipt": {
                "raw_q_sha256": final["raw_q_packed_sha256"],
                "lambda_sha256": separator["lambda_sha256"],
                "raw_source_sha256": sha(pack_trits(source["source"])),
                "raw_physical_sha256": sha(pack_trits(physical)),
                "q_dot_d": q_pair, "lambda_dot_G": lambda_pair,
                "violation_scalar": violation["scalar"]}}
    material = sealed(LIVE_SCHEMA + ".RawMaterialization", body)
    source_rec = write_bytes(root, "raw-source.bin", pack_trits(source["source"]))
    acted_rec = write_bytes(root, "acted-source.bin", pack_trits(acted))
    physical_rec = write_bytes(root, "raw-physical.bin", pack_trits(physical))
    return material, {"source": source_rec, "acted": acted_rec, "physical": physical_rec,
                      "source_dense": source["source"], "acted_dense": acted,
                      "physical_dense": physical}


def _row_reduce_file(separator: dict[str, Any], target: np.ndarray
                     ) -> tuple[np.ndarray, list[list[int]], list[int]]:
    remainder = target.copy(); coefficients: list[list[int]] = []
    leads: list[int] = []
    reader: PhysicalStateReader = separator["reader"]
    for meta in separator["rows"]:
        row = reader.row(meta["pivot_id"])
        positions = np.flatnonzero(row)
        require(len(positions) and int(positions[0]) == meta["lead"],
                "physical_transcript_replay")
        lead = int(positions[0]); leads.append(lead)
        factor = int(remainder[lead])
        if factor:
            add_scaled(remainder, row, 3 - factor)
            coefficients.append([meta["pivot_id"], factor])
    return remainder, coefficients, leads


def _write_atomic(path: Path, data: bytes) -> None:
    temp = path.with_name(path.name + ".tmp-" + str(os.getpid()))
    with temp.open("wb") as stream:
        stream.write(data); stream.flush(); os.fsync(stream.fileno())
    os.replace(temp, path)


def insert_physical(material: dict[str, Any], files: dict[str, Any],
                    violation: dict[str, Any], separator: dict[str, Any],
                    out_root: Path, stop_before_commit: bool = False,
                    stop_after_payloads: bool = False) -> dict[str, Any]:
    """Reduce one physical row and publish through a single HEAD switch."""
    require(material["schema"] == LIVE_SCHEMA + ".RawMaterialization",
            "physical_material_v2_schema")
    unsigned = dict(material); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)), "physical_material_v2_seal")
    raw = files["physical_dense"]
    remainder, prior, leads = _row_reduce_file(separator, raw)
    nonzero = np.flatnonzero(remainder)
    require(len(nonzero), "physical_v2_dependent")
    lead = int(nonzero[0]); raw_scalar = int(remainder[lead])
    require(lead > separator["rows"][-1]["lead"],
            "physical_v2_lead_order")
    scale = 1 if raw_scalar == 1 else 2
    normalized = (scale * remainder.astype(np.uint16) % 3).astype(np.uint8)
    lam = separator["lambda"]
    raw_pair = dot_mod3(lam, raw); remainder_pair = dot_mod3(lam, remainder)
    scaled_pair = dot_mod3(lam, normalized)
    require(raw_pair == remainder_pair == violation["scalar"] and
            scaled_pair == (scale * violation["scalar"]) % 3,
            "physical_v2_pairings")
    before_generation = separator["generation"]
    before_rank = len(separator["rows"])
    before_head = separator["rolling_s_head"]
    after_generation = before_generation + 1
    after_rank = before_rank + 1
    packed_normalized = pack_trits(normalized)
    state_root = out_root / "physical-state"
    state_root.mkdir(parents=True, exist_ok=True)
    # Generation-qualified payload names make every pre-HEAD stop recoverable:
    # the old HEAD and its bytes are never overwritten.
    rows_name = "state-rows-g" + str(after_generation) + ".bin"
    transcript_name = "state-transcript-g" + str(after_generation) + ".jsonl"
    manifest_name = "state-manifest-g" + str(after_generation) + ".json"
    rows_path = state_root / rows_name
    rows_tmp = rows_path.with_name(rows_name + ".tmp-" + str(os.getpid()))
    parent_current = separator["root"] / separator["current_record"]["file"]
    rows_hash = hashlib.sha256(); total = 0
    with parent_current.open("rb") as source_stream, rows_tmp.open("wb") as output_stream:
        while True:
            chunk = source_stream.read(1 << 20)
            if not chunk: break
            output_stream.write(chunk); rows_hash.update(chunk); total += len(chunk)
        output_stream.write(packed_normalized); rows_hash.update(packed_normalized)
        output_stream.flush(); os.fsync(output_stream.fileno())
    require(total == before_rank * PHYSICAL_PACKED_BYTES,
            "physical_v2_parent_prefix_size")
    new_rows_sha = rows_hash.hexdigest()
    os.replace(rows_tmp, rows_path)
    raw_origin = {"kind": "violation", "id": violation["origin_id"]}
    transcript_records = list(separator["transcript_records"])
    prior_transcript_head = bytes.fromhex(separator["transcript_head"])
    record_unsigned = {"schema": V2_PIVOT_SCHEMA, "pivot_id": before_rank,
                       "lead": lead,
                       "normalized_row": {"offset": before_rank * PHYSICAL_PACKED_BYTES,
                                          "length": PHYSICAL_PACKED_BYTES,
                                          "sha256": sha(packed_normalized)},
                       "raw_origin": raw_origin,
                       "generation_before": before_generation,
                       "generation_after": after_generation,
                       "rank_before": before_rank, "rank_after": after_rank,
                       "prior_pivot_coefficients": prior,
                       "parent_prefix_sha256": separator["current_record"]["sha256"]}
    # `parent_prefix_sha256` is intentionally part of the v2 transcript.  It
    # is added to the public record key set by the checker below.
    record_unsigned["parent_prefix_sha256"] = record_unsigned.pop("parent_prefix_sha256")
    record = dict(record_unsigned)
    record["rolling_head"] = sha(prior_transcript_head + canonical(record_unsigned))
    transcript_records.append(record)
    body_lines = b"".join(canonical(item) for item in transcript_records)
    transcript_head = bytes.fromhex(record["rolling_head"])
    marker = {"schema": V2_PIVOT_EOF_SCHEMA, "rows": after_rank,
              "body_bytes": len(body_lines), "body_sha256": sha(body_lines),
              "rolling_head": transcript_head.hex(), "eof": True}
    transcript_raw = body_lines + canonical(marker)
    transcript_path = state_root / transcript_name
    transcript_tmp = transcript_path.with_name(transcript_name + ".tmp-" + str(os.getpid()))
    with transcript_tmp.open("wb") as stream:
        stream.write(transcript_raw); stream.flush(); os.fsync(stream.fileno())
    transcript_sha = sha(transcript_raw)
    os.replace(transcript_tmp, transcript_path)
    manifest = {"schema": V2_STATE_SCHEMA, "base_launch_sha256": separator["manifest"]["base_launch_sha256"],
                "parent_generation": before_generation, "parent_rank": before_rank,
                "parent_head": before_head, "generation": after_generation,
                "rank": after_rank, "row_count": after_rank,
                "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES,
                "order": "packed-row-major", "current_s":
                {"file": rows_name, "bytes": len(packed_normalized) + total,
                 "sha256": new_rows_sha, "rows": after_rank,
                 "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES,
                 "eof": True}, "pivot_transcript":
                {"file": transcript_name, "bytes": len(transcript_raw),
                 "sha256": transcript_sha, "rows": after_rank, "eof": True},
                "lambda": separator["manifest"]["lambda"],
                "rolling_s_head": sha(bytes.fromhex(before_head) + packed_normalized),
                "head_file": {"file": "HEAD"}, "eof": True}
    # HEAD is the sole visibility switch.  It pins the immutable manifest
    # bytes; the manifest carries only the HEAD filename, avoiding a circular
    # two-way digest.
    manifest_path = state_root / manifest_name
    manifest_tmp = manifest_path.with_name(manifest_name + ".tmp-" + str(os.getpid()))
    provisional = canonical(manifest)
    head = {"schema": V2_HEAD_SCHEMA, "manifest_file": manifest_name,
            "manifest_sha256": sha(provisional), "generation": after_generation,
            "rank": after_rank, "rolling_s_head": manifest["rolling_s_head"],
            "eof": True}
    head_raw = canonical(head)
    manifest_raw = canonical(manifest)
    head["manifest_sha256"] = sha(manifest_raw); head_raw = canonical(head)
    manifest_tmp.write_bytes(manifest_raw)
    with manifest_tmp.open("ab") as stream: stream.flush(); os.fsync(stream.fileno())
    os.replace(manifest_tmp, manifest_path)
    if stop_before_commit or stop_after_payloads:
        raise UnknownResource("UNKNOWN_RESOURCE:before_HEAD_switch")
    head_path = state_root / "HEAD"; head_tmp = state_root / ("HEAD.tmp-" + str(os.getpid()))
    with head_tmp.open("wb") as stream:
        stream.write(head_raw); stream.flush(); os.fsync(stream.fileno())
    os.replace(head_tmp, head_path)
    pivot_body = {"raw_materialization_sha256": material["sha256"],
                  "raw_physical_sha256": material["raw_physical_sha256"],
                  "S_generation_before": before_generation,
                  "S_head_sha256_before": before_head, "rank_before": before_rank,
                  "ordered_prior_pivot_coefficients": prior,
                  "remainder_sha256": sha(remainder.tobytes()),
                  "actual_lead": lead, "raw_leading_scalar": raw_scalar,
                  "normalization_scale": scale,
                  "normalized_row_sha256": sha(packed_normalized),
                  "pivot_id": before_rank,
                  "S_generation_after": after_generation,
                  "S_head_sha256_after": manifest["rolling_s_head"],
                  "rank_after": after_rank,
                  "lambda_pairing_raw": raw_pair,
                  "lambda_pairing_remainder": remainder_pair,
                  "lambda_pairing_scaled": scaled_pair,
                  "parent_prefix_sha256": separator["current_record"]["sha256"],
                  "state_manifest": {"file": manifest_name,
                                      "bytes": len(manifest_raw),
                                      "sha256": sha(manifest_raw)}}
    pivot = sealed(LIVE_SCHEMA + ".PhysicalPivot", pivot_body)
    CALLS["physical_pivots"] += 1
    return {"pivot": pivot, "state_manifest": manifest,
            "state_root": str(state_root), "state_files":
            [{"file": rows_name, "bytes": len(packed_normalized) + total,
              "sha256": new_rows_sha},
             {"file": transcript_name, "bytes": len(transcript_raw),
              "sha256": transcript_sha},
             {"file": manifest_name, "bytes": len(manifest_raw),
              "sha256": sha(manifest_raw)},
             {"file": "HEAD", "bytes": len(head_raw), "sha256": sha(head_raw)}]}


def build_lower_parent(root: Path, task_parent: dict[str, Any], rows: int) -> dict[str, Any]:
    """Create a bounded authenticated precision-one source for public tests."""
    root = root / "precision-one"
    root.mkdir(parents=True, exist_ok=True)
    template: list[np.ndarray] = []
    for character in range(len(CHARACTERS)):
        row = np.empty(LOWER_WIDTH, dtype=np.uint8); row[:] = 0
        row[character * 7 + 1] = 1; row[character * 7 + 3] = 2
        template.append(row)
    origin_count = 44 + 4 * rows
    origin_data = bytearray(); p1_data = bytearray()
    for _index in range(origin_count):
        for row in template: origin_data.extend(pack_trits(row))
    for index in range(rows):
        if index == 0:
            row_source = template
        else:
            row_source = []
            for _character in CHARACTERS:
                row = np.empty(LOWER_WIDTH, dtype=np.uint8); row[:] = 0
                row_source.append(row)
        for row in row_source:
            p1_data.extend(pack_trits(row))
    origin_rec = write_bytes(root, "precision-one-origin.bin", bytes(origin_data))
    p1_rec = write_bytes(root, "precision-one-p1.bin", bytes(p1_data))
    manifest = {"schema": MATERIALIZER_SCHEMA + ".precision-one-manifest.v1",
                "task554_parent_sha256": sha(canonical(task_parent)),
                "origin_count": origin_count, "characters": len(CHARACTERS),
                "width": LOWER_WIDTH, "row_bytes": LOWER_PACKED_BYTES,
                "origin_rows": {"file": origin_rec["file"], "bytes": origin_rec["bytes"],
                                "sha256": origin_rec["sha256"], "rows": origin_count,
                                "row_width": LOWER_WIDTH, "row_bytes": LOWER_PACKED_BYTES,
                                "characters": len(CHARACTERS), "eof": True},
                "p1_rows": {"file": p1_rec["file"], "bytes": p1_rec["bytes"],
                            "sha256": p1_rec["sha256"], "rows": rows,
                            "row_width": LOWER_WIDTH, "row_bytes": LOWER_PACKED_BYTES,
                            "characters": len(CHARACTERS), "eof": True}, "eof": True}
    manifest_rec = write_json(root, "precision-one-manifest.json", manifest)
    unsigned = {"schema": MATERIALIZER_SCHEMA + ".precision-one-parent.v1",
                "root": str(root), "manifest": manifest_rec,
                "files": [origin_rec, p1_rec]}
    return {**unsigned, "sha256": sha(canonical(unsigned))}


def build_base(root: Path, coordinate: int) -> tuple[Path, dict[str, Any]]:
    rho = np.empty(PHYSICAL_WIDTH, dtype=np.uint8); rho[:] = 0; rho[coordinate] = 1
    rho_rec = write_bytes(root, "rho2.bin", pack_trits(rho))
    rho_manifest = {"schema": MATERIALIZER_SCHEMA + ".rho2-manifest.v1",
                    "width": PHYSICAL_WIDTH, "packed_bytes": PHYSICAL_PACKED_BYTES,
                    "rho2": {"sha256": rho_rec["sha256"], "pairing_target": 1},
                    "files": [rho_rec]}
    rho_manifest_rec = write_json(root, "rho2-manifest.json", rho_manifest)
    rho_parent = {"schema": MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "root": str(root),
                  "manifest": rho_manifest_rec, "files": [rho_rec]}
    p1_parent = build_p1(root, True)
    task_parent = build_task554(root)
    lower_parent = build_lower_parent(root, task_parent, 16)
    universe = {"schema": MATERIALIZER_SCHEMA + ".reader-boundary.v1", "fixture": True,
                "rows": 16, "p1_row_trits": P1_ROW_TRITS, "p1_row_bytes": P1_ROW_BYTES,
                "segment_order": list(FIXTURE_SEGMENTS), "old_ranks": [2, 2, 2, 2],
                "new_ranks": [2, 2, 2, 2], "scalar_origins": 108}
    caps = {"manifest_bytes": 1 << 20, "rho2_durable_bytes": 1 << 30,
            "p1_durable_bytes": 1 << 30, "task554_durable_bytes": 1 << 30,
            "instruction_bytes": 1 << 30, "resident_bytes": 1 << 30}
    launch = {"schema": BASE_SCHEMA, "reader_boundary": universe,
              "rho2_parent": rho_parent, "p1_parent": p1_parent,
              "task554_parent": task_parent, "precision_one_parent": lower_parent,
              "caps": caps}
    path = root / "base-launch.json"; path.write_bytes(canonical(launch))
    return path, launch


def _make_pivot_record(index: int, lead: int, packed_sha: str,
                       parent_prefix_sha: str, generation: int,
                       raw_origin: dict[str, Any], prior: list[list[int]],
                       rolling: bytes) -> tuple[dict[str, Any], bytes]:
    unsigned = {"schema": V2_PIVOT_SCHEMA, "pivot_id": index, "lead": lead,
                "normalized_row": {"offset": index * PHYSICAL_PACKED_BYTES,
                                   "length": PHYSICAL_PACKED_BYTES,
                                   "sha256": packed_sha},
                "raw_origin": raw_origin, "generation_before": generation,
                "generation_after": generation, "rank_before": index,
                "rank_after": index + 1, "prior_pivot_coefficients": prior,
                "parent_prefix_sha256": parent_prefix_sha}
    record = {**unsigned, "rolling_head": sha(rolling + canonical(unsigned))}
    return record, bytes.fromhex(record["rolling_head"])


def build_separator(root: Path, base_path: Path, coordinate: int) -> dict[str, Any]:
    lam = np.empty(PHYSICAL_WIDTH, dtype=np.uint8); lam[:] = 0; lam[coordinate] = 1
    lam_rec = write_bytes(root, "lambda.bin", pack_trits(lam))
    rows_dense: list[np.ndarray] = []
    for position in [p for p in range(PHYSICAL_WIDTH) if p != coordinate][:2]:
        row = np.empty(PHYSICAL_WIDTH, dtype=np.uint8); row[:] = 0; row[position] = 1
        rows_dense.append(row)
    rows_raw = b"".join(pack_trits(row) for row in rows_dense)
    rows_rec = write_bytes(root, "state-rows-g7.bin", rows_raw)
    current_head = b"\0" * 32
    for index in range(len(rows_dense)):
        current_head = hashlib.sha256(
            current_head + rows_raw[index * PHYSICAL_PACKED_BYTES:
                                     (index + 1) * PHYSICAL_PACKED_BYTES]).digest()
    transcript_records: list[dict[str, Any]] = []; transcript_head = b"\0" * 32
    for index, row in enumerate(rows_dense):
        rec, transcript_head = _make_pivot_record(
            index, int(np.flatnonzero(row)[0]),
            sha(pack_trits(row)), rows_rec["sha256"], 7,
            {"kind": "connection", "id": index}, [], transcript_head)
        transcript_records.append(rec)
    body_lines = b"".join(canonical(item) for item in transcript_records)
    marker = {"schema": V2_PIVOT_EOF_SCHEMA, "rows": len(transcript_records),
              "body_bytes": len(body_lines), "body_sha256": sha(body_lines),
              "rolling_head": transcript_head.hex(), "eof": True}
    transcript_raw = body_lines + canonical(marker)
    transcript_rec = write_bytes(root, "state-transcript-g7.jsonl", transcript_raw)
    manifest = {"schema": V2_SEPARATOR_SCHEMA,
                "base_launch_sha256": sha(base_path.read_bytes()),
                "generation": 7, "row_count": len(rows_dense),
                "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES,
                "order": "packed-row-major",
                "current_s": {"file": rows_rec["file"], "bytes": rows_rec["bytes"],
                              "sha256": rows_rec["sha256"], "rows": len(rows_dense),
                              "row_width": PHYSICAL_WIDTH,
                              "row_bytes": PHYSICAL_PACKED_BYTES, "eof": True},
                "pivot_transcript": {"file": transcript_rec["file"],
                                     "bytes": transcript_rec["bytes"],
                                     "sha256": transcript_rec["sha256"],
                                     "rows": len(rows_dense), "eof": True},
                "lambda": lam_rec, "rolling_s_head": current_head.hex(),
                "head_file": {"file": "HEAD"}, "eof": True}
    manifest_rec = write_json(root, "state-manifest-g7.json", manifest)
    head = {"schema": V2_HEAD_SCHEMA, "manifest_file": manifest_rec["file"],
            "manifest_sha256": manifest_rec["sha256"], "generation": 7,
            "rank": len(rows_dense), "rolling_s_head": current_head.hex(),
            "eof": True}
    head_rec = write_json(root, "HEAD", head)
    parent = {"schema": MATERIALIZER_SCHEMA + ".separator-parent.v2", "root": str(root),
              "manifest": manifest_rec,
              "files": [rows_rec, transcript_rec, lam_rec, head_rec]}
    return parent


def _dual_next_head(prior: str, insertion_id: int, lead: int,
                    normalized_sha: str, raw_sha: str, remainder_sha: str,
                    rank_after: int) -> str:
    payload = {"pivot_id": insertion_id, "lead": lead,
               "normalized_pivot_sha256": normalized_sha,
               "raw_dual_sha256": raw_sha, "remainder_sha256": remainder_sha,
               "rank_after": rank_after}
    return sha(bytes.fromhex(prior) + canonical(payload))


def build_chain(root: Path, tables: dict[str, Any], separator: dict[str, Any],
                actors: list[int]) -> tuple[dict[str, Any], dict[str, Any]]:
    files: list[dict[str, Any]] = []
    def put(name: str, data: bytes) -> dict[str, Any]:
        rec = write_bytes(root, name, data); files.append(rec); return rec
    def make_node(q: np.ndarray, word: dict[str, Any], predecessor: str | None,
                  actor_ids: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
        packed = pack_trits(q)
        unsigned = {"schema": LIVE_SCHEMA + ".RawDual",
                    "separator_generation": separator["generation"],
                    "separator_s_head_sha256": separator["rolling_s_head"],
                    "lambda_sha256": separator["lambda_sha256"], "character": 0,
                    "B_adj_table_identity": tables["identity"]["adjoint:B"],
                    "word_node": word,
                    "actor_table_identities_along_w": actor_ids,
                    "raw_q_packed_sha256": sha(packed), "raw_q_packed_offset": 0,
                    "raw_q_packed_length": SOURCE_PACKED_BYTES,
                    "raw_predecessor_sha256": predecessor}
        value = {**unsigned, "sha256": sha(canonical(unsigned))}
        rec = put("raw-q-" + str(len(files)) + ".bin", packed)
        return value, {"raw_dual_sha256": value["sha256"], "file": rec["file"],
                       "offset": 0, "length": SOURCE_PACKED_BYTES,
                       "sha256": rec["sha256"]}
    q = apply_adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH,
                      separator["_lambda"])
    root_node, root_rec = make_node(q, {"kind": "root", "actors": []}, None, [])
    previous = root_node; previous_q = q; edges: list[dict[str, Any]] = []
    actor_ids: list[str] = []
    for actor in actors:
        q = apply_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                          previous_q)
        actor_id = tables["identity"]["adjoint:" + str(actor)]
        actor_ids = actor_ids + [actor_id]
        child, receipt = make_node(
            q, {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"],
                "appended_actor": actor}, previous["sha256"], actor_ids)
        edges.append({"schema": LIVE_SCHEMA + ".RawDualEdge",
                      "parent_raw_dual_sha256": previous["sha256"],
                      "appended_actor": actor, "T_adj_table_identity": actor_id,
                      "q_receipt": receipt, "predecessor": previous["sha256"],
                      "raw_dual": child})
        previous, previous_q = child, q
    final = previous; children: list[dict[str, Any]] = []
    for actor in ACTORS:
        q = apply_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                          previous_q)
        actor_id = tables["identity"]["adjoint:" + str(actor)]
        child, receipt = make_node(
            q, {"kind": "edge", "parent_raw_dual_sha256": final["sha256"],
                "appended_actor": actor}, final["sha256"], actor_ids + [actor_id])
        children.append({"schema": LIVE_SCHEMA + ".RawDualEdge",
                         "parent_raw_dual_sha256": final["sha256"],
                         "appended_actor": actor, "T_adj_table_identity": actor_id,
                         "q_receipt": receipt, "predecessor": final["sha256"],
                         "raw_dual": child})
    normalized = normalize_q(previous_q)
    norm_rec = put("normalized-pivot.bin", pack_trits(normalized))
    chain_body = {"schema": LIVE_SCHEMA + ".RawDualChain",
                  "separator_generation": separator["generation"],
                  "separator_s_head_sha256": separator["rolling_s_head"],
                  "lambda_sha256": separator["lambda_sha256"], "character": 0,
                  "root": str(root), "root_node": root_node,
                  "root_q_receipt": root_rec, "edges": edges,
                  "children": children, "files": files,
                  "final_raw_dual_sha256": final["sha256"]}
    chain = {**chain_body, "sha256": sha(canonical(chain_body))}
    raw_lead = int(np.flatnonzero(previous_q)[0]); raw_scalar = int(previous_q[raw_lead])
    scale = 1 if raw_scalar == 1 else 2
    prior_state_head = "0" * 64
    remainder_sha = sha(pack_trits(previous_q))
    next_head = _dual_next_head(prior_state_head, 0, raw_lead, norm_rec["sha256"],
                                final["sha256"], remainder_sha, 1)
    pivot_body = {"schema": LIVE_SCHEMA + ".DualPivot", "raw_dual_sha256": final["sha256"],
                  "prior_state_head_sha256": prior_state_head,
                  "prior_pivot_coefficients": [], "remainder_sha256": remainder_sha,
                  "raw_lead": raw_lead, "raw_lead_scalar": raw_scalar, "lead": raw_lead,
                  "scale": scale, "normalized_pivot_sha256": norm_rec["sha256"],
                  "normalized_pivot": {"file": norm_rec["file"], "offset": 0,
                                        "length": norm_rec["bytes"], "sha256": norm_rec["sha256"]},
                  "rank_before": 0, "insertion_id": 0, "dual_rank_after": 1,
                  "next_state_head_sha256": next_head}
    pivot = {**pivot_body, "sha256": sha(canonical(pivot_body))}
    return chain, pivot


def build_fixture(kind: str) -> dict[str, Any]:
    root = Path(tempfile.mkdtemp(prefix="d972-r07-materializer-v2-"))
    base_path, _ = build_base(root, 0); base = validate_base(base_path)
    task_parent = {"root": str(Path(tempfile.gettempdir()) /
                                "shadow-atelier-task712-9915928157"),
                   "run_id": 33814194630, "run_attempt": 1,
                   "artifact_id": 9915928157, "artifact_digest": TASK712_ARCHIVE_SHA}
    tables = read_task712(task_parent, 0); relations = build_relations(base)
    p1 = P1Reader(base)
    fixture_seed = 2
    if kind == "seed":
        direct = seed_source(fixture_seed, 0)
        for node, coefficient in relations["seeds"][fixture_seed]:
            add_scaled(direct, p1.row(node), 3 - coefficient)
        origin_record = {"origin_id": fixture_seed, "origin_kind": "seed",
                         "seed": fixture_seed, "basis_i": None, "actor": None}
    else:
        basis = p1.row(0); direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        direct[:SOURCE_WIDTH] = apply_sparse(tables["forward"][1], SOURCE_WIDTH,
                                             SOURCE_WIDTH, basis[:SOURCE_WIDTH])
        for node, coefficient in relations["actors"][0][0]:
            add_scaled(direct, p1.row(node), 3 - coefficient)
        origin_record = {"origin_id": 44, "origin_kind": "actor",
                         "seed": None, "basis_i": 0, "actor": 1}
    source = direct[:SOURCE_WIDTH].copy(); acted = source.copy()
    for actor in (2, 1):
        acted = apply_sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
    physical = apply_sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
    nonzero_physical = np.flatnonzero(physical)
    coordinate = int(nonzero_physical[min(4, len(nonzero_physical) - 1)])
    require(coordinate > 2, "fixture_physical_support")
    p1.close()
    base_path, _ = build_base(root, coordinate); base = validate_base(base_path)
    separator_parent = build_separator(root, base_path, coordinate)
    separator = validate_separator(separator_parent, base)
    chain, pivot = build_chain(root, tables, separator, [1, 2])
    final = chain["final_raw_dual_sha256"]
    final_node = chain["edges"][-1]["raw_dual"]
    final_q = read_q(Path(chain["root"]).absolute(), chain["edges"][-1]["q_receipt"])
    scalar = dot_mod3(final_q, source); require(scalar in (1, 2), "fixture_scalar_v2")
    prefix_reader = P1Reader(base)
    prefix = fixture_scalar_prefix(origin_record["origin_id"], final_q, 0, tables,
                                   relations, prefix_reader)
    prefix_reader.close()
    violation_body = {"schema": LIVE_SCHEMA + ".Violation",
                      "raw_dual_sha256": final,
                      "character": 0,
                      "word_node_sha256": sha(canonical(final_node["word_node"])),
                      **origin_record, "scalar": scalar,
                      "scalar_prefix_digest": prefix,
                      "p1_manifest_sha256": base["p1"]["manifest_sha256"],
                      "global_relation_stream_sha256": relations["sha256"]}
    violation = {**violation_body, "sha256": sha(canonical(violation_body))}
    scalar_body = {"schema": LIVE_SCHEMA + ".result", "launch_sha256": "0" * 64,
                   "task712_manifest_sha256": tables["manifest_sha256"],
                   "separator_generation": separator["generation"],
                   "separator_s_head_sha256": separator["rolling_s_head"],
                   "raw_dual_chain_sha256": chain["sha256"], "raw_dual": final_node,
                   "prior_dual_state_sha256": "0" * 64, "dual_pivot": pivot,
                   "p1_manifest_sha256": base["p1"]["manifest_sha256"],
                   "global_relation_stream_sha256": relations["sha256"],
                   "value_vector_sha256": [sha(final_q.tobytes()) for _ in range(5)],
                   "result": violation,
                   "physical_provider": "NOT_READY:authenticated_physical_provider",
                   "current_s_provider": "NOT_READY:authenticated_current_S_provider",
                   "extra_open_count": 0, "throughput_rows_per_second": 0.0,
                   "counters": {},
                   "dual_replay": {"rank_before": 0, "reduction_steps": 0,
                                   "new_lead": pivot["lead"], "raw_lead": pivot["raw_lead"],
                                   "raw_lead_scalar": pivot["raw_lead_scalar"]},
                   "ACTUAL_GRADE2_SCALAR_RUN": False, "cross_checked": False,
                   "GRADE2_MEMBER": "NOT_DECIDED", "GRADE2_NONMEMBER": "NOT_DECIDED",
                   "A0": "NOT_DECLARED", "COMMON": "NOT_DECLARED",
                   "COFINAL_LIFT": "NOT_DECLARED", "FAKE": "NOT_DECLARED",
                   "IHARA": "NOT_DECLARED", "verified": False}
    scalar_parent = {"root": str(root), **write_json(root, "scalar-result.json", scalar_body)}
    launch = {"schema": MATERIALIZER_SCHEMA + ".launch.v2", "mode": kind,
              "base_launch": str(base_path), "task712_parent": task_parent,
              "separator_parent": separator_parent, "raw_dual_chain": chain,
              "dual_pivot": pivot, "scalar_parent": scalar_parent,
              "violation": violation, "character": 0,
              "out": str(root / "materializer-result.json"),
              "state_root": str(root / "physical-state")}
    launch_path = root / "violation-launch.json"; launch_path.write_bytes(canonical(launch))
    separator["reader"].close()
    return {"root": root, "launch_path": launch_path, "launch": launch,
            "base": base, "tables": tables, "relations": relations,
            "separator": separator, "chain": chain, "pivot": pivot,
            "violation": violation}


def run_violation_step(launch_path: Path, stop_before_commit: bool = False,
                       stop_after_payloads: bool = False) -> dict[str, Any]:
    launch, launch_raw = read_json(launch_path, 1 << 24, "materializer_launch_v2")
    expected = {"schema", "mode", "base_launch", "task712_parent", "separator_parent",
                "raw_dual_chain", "dual_pivot", "scalar_parent", "violation",
                "character", "out", "state_root"}
    require(isinstance(launch, dict) and set(launch) == expected and
            launch["schema"] == MATERIALIZER_SCHEMA + ".launch.v2" and
            launch["mode"] in ("seed", "actor") and plain_int(launch["character"]) and
            0 <= launch["character"] < 4, "materializer_launch_v2")
    CALLS.update({key: 0 for key in CALLS})
    base = validate_base(Path(launch["base_launch"]))
    tables = read_task712(launch["task712_parent"], launch["character"])
    separator = validate_separator(launch["separator_parent"], base)
    relations = build_relations(base)
    violation = launch["violation"]; validate_violation(violation, relations["row_count"])
    chain = launch["raw_dual_chain"]
    final_raw, final_q, actors = validate_chain(chain, tables, separator)
    pivot = launch["dual_pivot"]
    validate_dual_pivot(pivot, final_raw, final_q, Path(chain["root"]).absolute(),
                        chain["files"])
    require(final_raw["sha256"] == violation["raw_dual_sha256"] and
            sha(canonical(final_raw["word_node"])) == violation["word_node_sha256"],
            "launch_v2_chain_violation_join")
    p1 = P1Reader(base); lower = LowerReader(base["lower"])
    try:
        validate_scalar_parent(launch["scalar_parent"], launch, final_raw, chain,
                               pivot, violation, base, tables, relations, p1)
        material, material_files = materialize_violation(
            violation, base, separator, tables, chain, p1, relations,
            Path(launch["base_launch"]).parent, launch["scalar_parent"], lower)
        insertion = insert_physical(material, material_files, violation, separator,
                                    Path(launch["base_launch"]).parent,
                                    stop_before_commit, stop_after_payloads)
    finally:
        lower.close(); p1.close(); separator["reader"].close()
    result = {"schema": MATERIALIZER_SCHEMA + ".result",
              "launch_sha256": sha(launch_raw), "violation": violation,
              "raw_materialization": material,
              "materialization_files": [material_files[key]
                                         for key in ("source", "acted", "physical")],
              "physical_pivot": insertion["pivot"],
              "physical_state": insertion["state_manifest"],
              "state_root": insertion["state_root"], "counters": dict(CALLS),
              "peak_large_arrays": 3, "ACTUAL_VIOLATION_MATERIALIZED": False,
              "ACTUAL_PHYSICAL_PIVOT_INSERTED": False,
              "GRADE2_MEMBER": "NOT_DECIDED", "GRADE2_NONMEMBER": "NOT_DECIDED",
              "A0": "NOT_DECLARED", "COMMON": "NOT_DECLARED",
              "COFINAL_LIFT": "NOT_DECLARED", "FAKE": "NOT_DECLARED",
              "IHARA": "NOT_DECLARED", "verified": False}
    Path(launch["out"]).write_bytes(canonical(result)); return result


def selftest() -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    fixtures = [build_fixture("seed"), build_fixture("actor")]
    for fixture in fixtures:
        result = run_violation_step(fixture["launch_path"])
        require(result["physical_pivot"]["rank_before"] == 2 and
                result["physical_pivot"]["rank_after"] == 3,
                "v2_fixture_terminal")
        results.append(result)
    fixture = fixtures[1]
    state_root = Path(fixture["launch"]["state_root"])
    head_before = sha((state_root / "HEAD").read_bytes())
    try:
        run_violation_step(fixture["launch_path"], stop_after_payloads=True)
    except UnknownResource as exc:
        require(str(exc) == "UNKNOWN_RESOURCE:before_HEAD_switch", "v2_stop_reason")
    require(sha((state_root / "HEAD").read_bytes()) == head_before,
            "v2_head_rollback")
    # Coherently resealed mutations must reach semantic validators.
    bad = json.loads(json.dumps(fixture["launch"]))
    bad["violation"] = dict(bad["violation"]); bad["violation"]["scalar_prefix_digest"] = "0" * 64
    body = dict(bad["violation"]); body.pop("sha256")
    bad["violation"]["sha256"] = sha(canonical(body))
    bad_path = fixture["root"] / "bad-prefix-launch.json"; bad_path.write_bytes(canonical(bad))
    try:
        run_violation_step(bad_path)
    except (RuntimeError, UnknownResource, NotReady):
        pass
    else:
        raise RuntimeError("v2_prefix_mutation_accepted")
    return {"schema": MATERIALIZER_SCHEMA + ".selftest", "status": "PASS",
            "cases": ["seed", "actor"], "materialized_rows": 2,
            "physical_pivots": 2, "two_edge_word": True,
            "noncommuting_control": True, "all_projectors": True,
            "lower_coordinates": LOWER_WIDTH * 2 * 4,
            "current_s_transcript": True, "atomic_HEAD_rollback": True,
            "dense_defect_matrix": False, "full_closure": False,
            "ACTUAL_VIOLATION_MATERIALIZED": False,
            "ACTUAL_PHYSICAL_PIVOT_INSERTED": False,
            "GRADE2_MEMBER/NONMEMBER": "NOT_DECIDED", "verified": False}


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    group = result.add_mutually_exclusive_group(required=True)
    group.add_argument("--selftest", action="store_true")
    group.add_argument("--violation-step", nargs="?", type=Path, const=None, metavar="LAUNCH")
    return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest:
            print(json.dumps(selftest(), sort_keys=True)); return 0
        launch = args.violation_step
        if launch is None:
            launch = build_fixture("actor")["launch_path"]
        print(json.dumps(run_violation_step(launch), sort_keys=True)); return 0
    except NotReady as exc:
        print(json.dumps({"status": "NOT_READY", "error": str(exc), "verified": False}, sort_keys=True), file=sys.stderr)
        return 2
    except UnknownResource as exc:
        print(json.dumps({"status": "UNKNOWN_RESOURCE", "error": str(exc), "verified": False}, sort_keys=True), file=sys.stderr)
        return 2
    except Exception as exc:
        print(json.dumps({"status": "REJECTED", "error": str(exc), "verified": False}, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

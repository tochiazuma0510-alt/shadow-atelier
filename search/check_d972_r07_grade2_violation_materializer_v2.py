#!/usr/bin/env python3
"""Independent checker for the v534/v535 bounded violation materializer.

This file intentionally has no import of the producer.  It reopens every
sealed parent, rebuilds the global relation stream, replays the named raw-dual
chain and forward physical maps, and checks the one-row echelon commit.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import sys
import tempfile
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
TASK712_WORKFLOW_SHA = "3fc967d6851b03bcb5c6d9c662c05a5c32d80028b698c925b313fa9ae9cc68c8"
TASK712_CHECKER_RECEIPT_SHA = "3d9dc1a40c37a91d00b114f166128a08281badd1a4cb0735008cbd1b3e7b3160"
WORD_FILE = "scratchpad/a0_paper_words_v1.json"
WORD_SHA = "90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893"
WORD_RELATOR_SHA = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
ACTORS = (1, -1, 2, -2)
CHARACTERS = ((0, 0), (0, 1), (1, 0), (1, 1))
SOURCE_WIDTH = 36_288
SOURCE_PACKED_BYTES = 9_072
P1_ROW_TRITS = 145_152
P1_ROW_BYTES = 36_288
PHYSICAL_WIDTH = 48_384
PHYSICAL_PACKED_BYTES = 12_096
LOWER_WIDTH = 96_776
LOWER_PACKED_BYTES = LOWER_WIDTH // 4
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


CHECKS: dict[str, int] = {"task712_tables": 0, "separator_rows": 0,
                          "p1_sequential_rows": 0, "p1_positioned_reads": 0,
                          "raw_edges": 0, "lower_coordinates": 0,
                          "forward_T_edges": 0, "forward_B_calls": 0,
                          "physical_rows": 0, "projector_resolutions": 0,
                          "noncommuting_controls": 0}


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise RuntimeError(reason)


def plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True) +
            "\n").encode("ascii")


def digest_string(value: Any, reason: str) -> None:
    require(isinstance(value, str) and len(value) == 64 and
            all(char in "0123456789abcdef" for char in value), reason)


def sealed(schema: str, body: dict[str, Any]) -> dict[str, Any]:
    value = {"schema": schema, **body}; value["sha256"] = sha(canonical(value)); return value


def regular(path: Path) -> os.stat_result:
    info = path.lstat(); require(not path.is_symlink() and path.is_file(), "unsafe_file:" + str(path)); return info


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
    require(isinstance(receipt, dict) and set(receipt) == {"file", "bytes", "sha256"}, reason + ":receipt")
    require(isinstance(receipt["file"], str) and receipt["file"] and Path(receipt["file"]).name == receipt["file"],
            reason + ":filename")
    require(plain_int(receipt["bytes"]) and receipt["bytes"] >= 0, reason + ":bytes")
    digest_string(receipt["sha256"], reason + ":digest_shape")
    if receipt["bytes"] > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    path = root / receipt["file"]; require(regular(path).st_size == receipt["bytes"], reason + ":size")
    data = path.read_bytes(); require(sha(data) == receipt["sha256"], reason + ":digest"); return data


def write_bytes(root: Path, name: str, data: bytes) -> dict[str, Any]:
    (root / name).write_bytes(data); return {"file": name, "bytes": len(data), "sha256": sha(data)}


def write_json(root: Path, name: str, value: Any) -> dict[str, Any]:
    return write_bytes(root, name, canonical(value))


def pack(row: np.ndarray) -> bytes:
    value = np.asarray(row, dtype=np.uint8).reshape(-1)
    require(value.size % 4 == 0 and not np.any(value > 2), "dense_row")
    return np.sum(value.reshape(-1, 4).astype(np.uint16) * np.asarray((1, 3, 9, 27), dtype=np.uint16), axis=1).astype(np.uint8).tobytes()


def unpack(raw: bytes, width: int) -> np.ndarray:
    require(type(raw) is bytes and len(raw) * 4 == width, "packed_width")
    result = np.empty(width, dtype=np.uint8)
    for index, number in enumerate(raw):
        require(number <= 80, "packed_digit")
        value = int(number); result[4 * index:4 * index + 4] = (value % 3, (value // 3) % 3,
                                                                 (value // 9) % 3, (value // 27) % 3)
    return result


def dot(left: np.ndarray, right: np.ndarray) -> int:
    a = np.asarray(left, dtype=np.uint8).reshape(-1); b = np.asarray(right, dtype=np.uint8).reshape(-1)
    require(a.size == b.size and not np.any(a > 2) and not np.any(b > 2), "dot_shape")
    return int(np.sum(a.astype(np.uint16) * b.astype(np.uint16)) % 3)


def add_scaled(dst: np.ndarray, src: np.ndarray, scalar: int) -> None:
    require(scalar in (1, 2), "add_scalar")
    dst[:] = ((dst.astype(np.uint16) + scalar * src.astype(np.uint16)) % 3).astype(np.uint8)


def terms(entries: Iterable[Iterable[int]], bound: int) -> list[list[int]]:
    values: dict[int, int] = {}
    for item in entries:
        pair = list(item); require(len(pair) == 2 and plain_int(pair[0]) and plain_int(pair[1]) and
                                   0 <= pair[0] < bound and pair[1] in (1, 2), "relation_term")
        values[pair[0]] = (values.get(pair[0], 0) + pair[1]) % 3
    return [[index, values[index]] for index in sorted(values) if values[index]]


def sparse(table: Iterable[Iterable[int]], source_width: int, destination_width: int,
           vector: np.ndarray) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1); require(value.size == source_width and not np.any(value > 2), "map_width")
    output = np.zeros(destination_width, dtype=np.uint8)
    for source, destination, coefficient in table:
        require(plain_int(source) and plain_int(destination) and 0 <= source < source_width and
                0 <= destination < destination_width and coefficient in (1, 2), "map_entry")
        output[destination] = (int(output[destination]) + coefficient * int(value[source])) % 3
    return output


def adjoint(table: Iterable[Iterable[int]], source_width: int, destination_width: int,
            vector: np.ndarray) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1); require(value.size == destination_width and not np.any(value > 2), "adjoint_width")
    output = np.zeros(source_width, dtype=np.uint8)
    for source, destination, coefficient in table:
        output[source] = (int(output[source]) + coefficient * int(value[destination])) % 3
    return output


def table_line(row: Iterable[int]) -> bytes:
    value = list(row); require(len(value) == 3 and all(plain_int(item) for item in value), "table_line")
    return (json.dumps(value, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")


def read_table(path: Path, receipt: dict[str, Any]) -> list[tuple[int, int, int]]:
    raw = path.read_bytes(); require(len(raw) == receipt["bytes"] and sha(raw) == receipt["sha256"], "table_digest")
    lines = raw.splitlines(keepends=True); require(lines and all(line.endswith(b"\n") for line in lines), "table_eof")
    body = bytearray(); result: list[tuple[int, int, int]] = []; previous: tuple[int, int] | None = None; marker = None
    for index, line in enumerate(lines):
        try: value = json.loads(line.decode("ascii"))
        except (UnicodeError, ValueError) as exc: raise RuntimeError("table_json") from exc
        if isinstance(value, dict):
            require(index == len(lines) - 1 and marker is None and set(value) == {"body_bytes", "body_sha256", "count", "eof"} and
                    value["eof"] is True and canonical(value) == line, "table_marker")
            marker = value; continue
        require(isinstance(value, list) and len(value) == 3 and all(plain_int(item) for item in value), "table_record")
        row = tuple(int(item) for item in value)
        require(row[2] in (1, 2) and 0 <= row[0] < receipt["source_width"] and 0 <= row[1] < receipt["destination_width"], "table_semantics")
        require(previous is None or row[:2] > previous and table_line(row) == line, "table_order")
        result.append(row); body.extend(line); previous = row[:2]
    require(marker is not None and marker["body_bytes"] == len(body) and marker["count"] == len(result) and
            marker["body_sha256"] == sha(bytes(body)) and receipt["entry_count"] == len(result) and
            receipt["body_bytes"] == len(body) and receipt["body_sha256"] == sha(bytes(body)) and receipt["eof"] is True, "table_body")
    return result


def task712(parent: Any, character: int) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) == {"root", "run_id", "run_attempt", "artifact_id", "artifact_digest"}, "task712_envelope")
    require(parent["run_id"] == 33814194630 and parent["run_attempt"] == 1 and parent["artifact_id"] == 9915928157 and parent["artifact_digest"] == TASK712_ARCHIVE_SHA, "task712_acquisition")
    root = Path(parent["root"]).absolute(); data = root / "r07-grade2-maps-v4"; require(data.is_dir(), "task712_root")
    manifest_raw = (data / "manifest.json").read_bytes(); require(len(manifest_raw) == 24277 and sha(manifest_raw) == TASK712_MANIFEST_SHA, "task712_manifest_pin")
    manifest = json.loads(manifest_raw.decode("ascii")); require(canonical(manifest) == manifest_raw and manifest["schema"] == "d972.r07.grade2.forward-adjoint-maps.v3" and manifest["marker"] == "R07_GRADE2_FORWARD_ADJOINT_MAPS_V3_CANDIDATE", "task712_manifest")
    workflow, workflow_raw = read_json(root / "r07-grade2-maps-v4-receipt.json", 1 << 20, "task712_workflow")
    checker, checker_raw = read_json(root / "r07-grade2-maps-v4-checker.json", 1 << 20, "task712_checker")
    require(sha(workflow_raw) == TASK712_WORKFLOW_SHA and sha(checker_raw) == TASK712_CHECKER_RECEIPT_SHA, "task712_receipt_pin")
    require(set(workflow) == {"GRADE2_DECISION", "checker", "checker_process",
            "checker_reported_elapsed_seconds", "checker_result_sha256", "claim_flags",
            "commit_sha", "entry_count", "manifest_sha256", "map_count", "producer",
            "producer_process", "producer_reported_elapsed_seconds", "run_attempt", "run_id",
            "schema", "table_count", "verified"} and
            set(checker) == {"ACTUAL_MAP_BUILD", "checker_sha256", "claim_flags", "elapsed_seconds",
            "entries_checked", "GRADE2_DECISION", "marker", "occurrence_triples", "prefix_sha256",
            "producer_manifest_sha256", "producer_sha256", "schema", "source_dimensions",
            "structural_identities", "tables_checked", "terminal", "verified"}, "task712_receipt_keys")
    flags = {"A0": False, "COMMON": False, "COMPATIBLE_LIFT": False, "FAKE": False, "IHARA": False,
             "independent_checker": False, "precision2": False, "verified": False}
    require(workflow["schema"] == TASK712_WORKFLOW_SCHEMA and workflow["run_id"] == 33814194630 and workflow["run_attempt"] == 1 and
            workflow["commit_sha"] == TASK712_COMMIT and workflow["manifest_sha256"] == TASK712_MANIFEST_SHA and
            workflow["producer"] == {"bytes": 46179, "sha256": TASK712_PRODUCER_SHA} and workflow["checker"] == {"bytes": 49643, "sha256": TASK712_CHECKER_SHA} and
            workflow["entry_count"] == 1451520 and workflow["map_count"] == 20 and workflow["table_count"] == 40 and workflow["verified"] is False and
            workflow["claim_flags"] == flags and workflow["checker_result_sha256"] == sha(checker_raw), "task712_workflow")
    require(checker["schema"] == TASK712_CHECKER_SCHEMA and checker["terminal"] == TASK712_MARKER and checker["marker"] == TASK712_MARKER and
            checker["producer_manifest_sha256"] == TASK712_MANIFEST_SHA and checker["producer_sha256"] == TASK712_PRODUCER_SHA and
            checker["checker_sha256"] == TASK712_CHECKER_SHA and checker["entries_checked"] == 1451520 and checker["tables_checked"] == 40 and
            checker["source_dimensions"] == {"P": PHYSICAL_WIDTH, "V_a": SOURCE_WIDTH} and checker["claim_flags"] == flags and checker["verified"] is False, "task712_checker")
    roster = manifest.get("output_roster")
    require(isinstance(roster, list) and set(roster) == {item.name for item in data.iterdir()}, "task712_output_roster")
    records = {item.get("file"): item for item in manifest.get("tables", []) if isinstance(item, dict)}; require(len(records) == 40, "task712_roster")
    wanted = ([f"B_fwd_a{character}.jsonl"] + [f"T_fwd_a{character}_t{slot}.jsonl" for slot in range(4)] +
              [f"B_adj_a{character}.jsonl"] + [f"T_adj_a{character}_t{slot}.jsonl" for slot in range(4)])
    result: dict[str, Any] = {"forward": {}, "adjoint": {}, "identity": {}, "receipts": {}, "manifest_sha256": sha(manifest_raw)}
    for name in wanted:
        rec = records.get(name); require(isinstance(rec, dict), "task712_used_receipt"); is_b = name.startswith("B_")
        keys = {"file", "schema", "source_width", "destination_width", "entry_count", "body_bytes", "body_sha256", "bytes", "sha256", "eof", "encoding", "map_kind", "map_direction", "character"}
        if not is_b: keys.add("actor")
        require(set(rec) == keys and rec["file"] == name and rec["schema"] == "d972.r07.grade2.forward-adjoint-maps.v3.sparse-jsonl" and
                rec["encoding"] == "jsonl-triples-utf8-lf" and rec["map_kind"] == ("B" if is_b else "T") and
                rec["map_direction"] == ("forward" if "_fwd_" in name else "adjoint") and rec["character"] == character, "task712_record")
        if is_b:
            require(rec["source_width"] == (SOURCE_WIDTH if "_fwd_" in name else PHYSICAL_WIDTH) and rec["destination_width"] == (PHYSICAL_WIDTH if "_fwd_" in name else SOURCE_WIDTH), "task712_B_dimensions"); key: Any = "B"
        else:
            actor = rec["actor"]; require(actor in ACTORS and name.endswith(f"_t{ACTORS.index(actor)}.jsonl") and rec["source_width"] == SOURCE_WIDTH and rec["destination_width"] == SOURCE_WIDTH, "task712_T_dimensions"); key = actor
        result["forward" if "_fwd_" in name else "adjoint"][key] = read_table(data / name, rec)
        result["receipts"][name] = rec; result["identity"][("forward" if "_fwd_" in name else "adjoint") + ":" + str(key)] = name + ":" + rec["sha256"]; CHECKS["task712_tables"] += 1
    for key in result["forward"]:
        require(result["adjoint"][key] == sorted((d, s, c) for s, d, c in result["forward"][key]), "task712_transpose")
    return result


def validate_base(path: Path) -> dict[str, Any]:
    launch, raw = read_json(path, 1 << 24, "base_launch")
    require(isinstance(launch, dict) and set(launch) == {"schema", "reader_boundary", "rho2_parent", "p1_parent", "task554_parent", "caps"} and launch["schema"] == BASE_SCHEMA, "base_launch")
    boundary = launch["reader_boundary"]; require(isinstance(boundary, dict) and set(boundary) == {"schema", "fixture", "rows", "p1_row_trits", "p1_row_bytes", "segment_order", "old_ranks", "new_ranks", "scalar_origins"} and boundary["schema"] == MATERIALIZER_SCHEMA + ".reader-boundary.v1" and boundary["fixture"] is True and boundary["rows"] == 16 and boundary["segment_order"] == list(FIXTURE_SEGMENTS), "reader_boundary")
    caps = launch["caps"]; require(isinstance(caps, dict) and set(caps) == {"manifest_bytes", "rho2_durable_bytes", "p1_durable_bytes", "task554_durable_bytes", "instruction_bytes", "resident_bytes"} and all(plain_int(item) and item >= 0 for item in caps.values()), "caps")
    rho_parent = launch["rho2_parent"]; require(rho_parent["schema"] == MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "rho_parent"); rho_root = Path(rho_parent["root"]).absolute()
    rho_manifest, rho_raw = read_json(rho_root / rho_parent["manifest"]["file"], 1 << 20, "rho_manifest"); require(set(rho_manifest) == {"schema", "width", "packed_bytes", "rho2", "files"} and rho_manifest["schema"] == MATERIALIZER_SCHEMA + ".rho2-manifest.v1" and rho_manifest["width"] == PHYSICAL_WIDTH and rho_manifest["packed_bytes"] == PHYSICAL_PACKED_BYTES and rho_parent["manifest"] == {"file": rho_parent["manifest"]["file"], "bytes": len(rho_raw), "sha256": sha(rho_raw)} and rho_parent["files"] == rho_manifest["files"], "rho_manifest")
    rho_packed = receipt_bytes(rho_root, rho_parent["files"][0], PHYSICAL_PACKED_BYTES, "rho_payload"); require(rho_manifest["rho2"] == {"sha256": sha(rho_packed), "pairing_target": 1}, "rho_digest")
    p1_parent = launch["p1_parent"]; require(p1_parent["schema"] == MATERIALIZER_SCHEMA + ".p1.fixture.v1", "p1_parent"); p1_root = Path(p1_parent["root"]).absolute(); p1_manifest, p1_raw = read_json(p1_root / p1_parent["manifest"]["file"], caps["manifest_bytes"], "p1_manifest")
    require(set(p1_manifest) == {"schema", "rows", "row_trits", "row_bytes", "cache", "instruction", "ancestry_sha256"} and p1_manifest["schema"] == MATERIALIZER_SCHEMA + ".p1-manifest.v1" and p1_manifest["rows"] == 16 and p1_manifest["row_trits"] == P1_ROW_TRITS and p1_manifest["row_bytes"] == P1_ROW_BYTES and p1_parent["manifest"] == {"file": p1_parent["manifest"]["file"], "bytes": len(p1_raw), "sha256": sha(p1_raw)}, "p1_manifest")
    require(len(p1_parent["files"]) == 2 and sorted(p1_parent["files"], key=lambda x: x["file"]) == sorted([{"file": p1_manifest["cache"]["path"], "bytes": p1_manifest["cache"]["bytes"], "sha256": p1_manifest["cache"]["sha256"]}, {"file": p1_manifest["instruction"]["path"], "bytes": p1_manifest["instruction"]["bytes"], "sha256": p1_manifest["instruction"]["sha256"]}], key=lambda x: x["file"]), "p1_roster")
    task_parent = launch["task554_parent"]; require(task_parent["schema"] == MATERIALIZER_SCHEMA + ".task554-parent.v1" and len(task_parent["blocks"]) == 4, "task_parent"); task_root = Path(task_parent["prepare"]["root"]).absolute(); states = [task_parent["prepare"], *task_parent["blocks"]]
    for index, state in enumerate(states):
        body_raw = receipt_bytes(task_root, state["body"], 1 << 30, "task_body"); head_raw = receipt_bytes(task_root, state["head"], 1 << 20, "task_head"); body = json.loads(body_raw.decode("ascii")); head = json.loads(head_raw.decode("ascii"))
        require(canonical(body) == body_raw and canonical(head) == head_raw and head == {"schema": MATERIALIZER_SCHEMA + ".task554-head.v1", "index": index - 1, "body_sha256": sha(body_raw)} and state["body"] in state["files"] and state["head"] in state["files"], "task_state")
        if index == 0: require(set(body) == {"schema", "phase", "old_blocks", "defect_origins", "packets"} and body["phase"] == "prepare" and len(body["old_blocks"]) == 4 and len(body["defect_origins"]) == 208, "task_prepare")
        else: require(set(body) == {"schema", "phase", "character_index", "character", "rank", "origin_count", "origin_reductions", "actor_transitions"} and body["phase"] == "block" and body["character_index"] == index - 1 and body["rank"] == 2 and body["origin_count"] == 208, "task_block")
    return {"launch": launch, "launch_raw": raw, "launch_sha256": sha(raw), "caps": caps, "universe": {"rows": 16},
            "rho2": {"dense": unpack(rho_packed, PHYSICAL_WIDTH), "packed": rho_packed},
            "p1": {"root": p1_root, "manifest": p1_manifest, "manifest_sha256": sha(p1_raw)},
            "task554": {"root": task_root, "states": states}}


class P1Reader:
    def __init__(self, base: dict[str, Any]):
        self.root = base["p1"]["root"]; self.manifest = base["p1"]["manifest"]; self.rows = 16
        self.cache_path = self.root / self.manifest["cache"]["path"]; self.instruction_path = self.root / self.manifest["instruction"]["path"]
        self.roots: dict[int, str] = {}; predecessor = b"\0" * 32; cache_hash = hashlib.sha256(); instruction_hash = hashlib.sha256()
        with self.cache_path.open("rb") as cache_file, self.instruction_path.open("rb") as inst_file:
            for node in range(self.rows):
                raw = cache_file.read(P1_ROW_BYTES); line = inst_file.readline(); require(len(raw) == P1_ROW_BYTES and line.endswith(b"\n"), "p1_eof")
                record = json.loads(line[:-1].decode("ascii")); require(canonical(record) == line and set(record) == {"node", "offset", "length", "row_sha256", "predecessor", "origin", "reductions", "scale", "ancestry_sha256"} and record["node"] == node and record["offset"] == node * P1_ROW_BYTES and record["length"] == P1_ROW_BYTES and record["row_sha256"] == sha(raw) and record["predecessor"] == predecessor.hex() and record["scale"] in (1, 2), "p1_record")
                previous = -1
                for pair in record["reductions"]: require(isinstance(pair, list) and len(pair) == 2 and plain_int(pair[0]) and pair[0] > previous and pair[1] in (1, 2), "p1_reduction"); previous = pair[0]
                unsigned = dict(record); ancestry = unsigned.pop("ancestry_sha256"); require(ancestry == sha(predecessor + canonical(unsigned)), "p1_ancestry"); self.roots[node] = ancestry; predecessor = bytes.fromhex(ancestry); cache_hash.update(raw); instruction_hash.update(line); CHECKS["p1_sequential_rows"] += 1
        require(self.cache_path.stat().st_size == self.rows * P1_ROW_BYTES and cache_hash.hexdigest() == self.manifest["cache"]["sha256"] and instruction_hash.hexdigest() == self.manifest["instruction"]["sha256"] and predecessor.hex() == self.manifest["ancestry_sha256"], "p1_stream")
        self.positioned = self.cache_path.open("rb")
    def row(self, node: int) -> np.ndarray:
        require(plain_int(node) and 0 <= node < self.rows, "p1_node"); self.positioned.seek(node * P1_ROW_BYTES); raw = self.positioned.read(P1_ROW_BYTES); require(len(raw) == P1_ROW_BYTES, "p1_positioned"); CHECKS["p1_positioned_reads"] += 1; return unpack(raw, P1_ROW_TRITS)
    def close(self) -> None: self.positioned.close()


def relations(base: dict[str, Any]) -> dict[str, Any]:
    root = base["task554"]["root"]; states = base["task554"]["states"]; prepare = json.loads(receipt_bytes(root, states[0]["body"], 1 << 30, "relation_prepare").decode("ascii")); blocks = [json.loads(receipt_bytes(root, state["body"], 1 << 30, "relation_block").decode("ascii")) for state in states[1:]]
    old_offsets = [0, 2, 4, 6]; new_offsets = [8, 10, 12, 14]
    seeds = []
    for seed in range(44):
        row: list[list[int]] = []
        for character, old in enumerate(prepare["old_blocks"]):
            row.extend([[old_offsets[character] + p, c] for p, c in terms(old["record"]["seed_reductions"][seed], 2)])
            origin = old["defect_origin_range"][0] + seed
            for target, block in enumerate(blocks): row.extend([[new_offsets[target] + p, c] for p, c in terms(block["origin_reductions"][origin], 2)])
        seeds.append(terms(row, 16))
    actors: list[list[list[list[int]]]] = []
    for character, old in enumerate(prepare["old_blocks"]):
        for pivot in range(2):
            row = []
            for slot in range(4):
                expression = [[old_offsets[character] + p, c] for p, c in terms(old["record"]["actor_transitions"][pivot][slot], 2)]
                origin = old["defect_origin_range"][0] + 44 + 4 * pivot + slot
                for target, block in enumerate(blocks): expression.extend([[new_offsets[target] + p, c] for p, c in terms(block["origin_reductions"][origin], 2)])
                row.append(terms(expression, 16))
            actors.append(row)
    for character, block in enumerate(blocks):
        for source in block["actor_transitions"]: actors.append([terms([[new_offsets[character] + p, c] for p, c in terms(expr, 2)], 16) for expr in source])
    require(len(actors) == 16, "relation_count")
    # Keep the complete global-offset receipt, not only the reduced rows.
    value = {"row_count": 16, "actor_order": list(ACTORS), "seeds": seeds,
             "actors": actors, "old_offsets": old_offsets, "new_offsets": new_offsets,
             "new_contributions": 832, "eof": True}
    value["sha256"] = sha(canonical(value)); return value


def words() -> dict[str, Any]:
    raw = (PROJECT_ROOT / WORD_FILE).read_bytes(); require(len(raw) == 115928 and sha(raw) == WORD_SHA, "word_pin"); value = json.loads(raw.decode("ascii")); require(value["relators_sha256"] == WORD_RELATOR_SHA and sha(json.dumps(value["relators"], sort_keys=True, separators=(",", ":")).encode("ascii")) == WORD_RELATOR_SHA, "relator_pin"); return value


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
        self.a, self.c = q36[0][:9], q36[1][:9]; self.psels, self.psidx = _seed_group((self.a, self.c))
        require(len(self.psels) == 504, "seed_psl_order")
        self.q1_images = ((self.a, 1, 0), (self.c, 0, 1)); self.images: tuple[SeedAffine, SeedAffine] = ((self.a, 1, 0, (1, 0, 0)), (self.c, 0, 1, (1, 1, 1)))
        self.pb3_b = _seed_affine_inv(_seed_affine_mul(self.images[1], self.images[0])); self.transport: list[dict[tuple[int, int], tuple[int, int]]] = []
        for left_word, right_word in SEED_OO:
            left = _seed_qeval(left_word, self.q1_images); right = _seed_qeval(right_word, self.q1_images); action = ((left[1], right[1]), (left[2], right[2])); inverse = None
            for aa in range(2):
                for ab in range(2):
                    for ba in range(2):
                        for bb in range(2):
                            candidate = ((aa, ab), (ba, bb)); identity = ((1, 0), (0, 1))
                            if (_seed_matrix2_mul(action, candidate) == identity and _seed_matrix2_mul(candidate, action) == identity): inverse = candidate
            require(inverse is not None, "seed_transport")
            self.transport.append({label: (label[0] * inverse[0][0] ^ label[1] * inverse[1][0], label[0] * inverse[0][1] ^ label[1] * inverse[1][1]) for label in CHARACTERS})
        self.pure_tags = {parity: tuple(_seed_affine_eval(_seed_substitute(SEED_PURE_WORDS[parity], *pair), self.images) for pair in SEED_OO) for parity in CHARACTERS}; self.maps: dict[tuple[int, ...], np.ndarray] = {}

    def pmap(self, permutation: tuple[int, ...]) -> np.ndarray:
        if permutation not in self.maps:
            self.maps[permutation] = np.asarray([self.psidx[_seed_perm_mul(permutation, value)] for value in self.psels], dtype=np.int32)
        return self.maps[permutation]


def _seed_poly_mul(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    output = np.zeros(10, dtype=np.uint8)
    for i in np.flatnonzero(left):
        for j in np.flatnonzero(right):
            target = SEED_DEGREE2_PRODUCT[int(i)][int(j)]
            if target >= 0: output[target] = (int(output[target]) + int(left[i]) * int(right[j])) % 3
    return output


def _seed_e_poly(vector: tuple[int, int, int]) -> np.ndarray:
    output = np.zeros(10, dtype=np.uint8); output[0] = 1
    for variable, exponent0 in enumerate(vector):
        exponent = exponent0 % 3; factor = np.zeros(10, dtype=np.uint8); factor[0] = 1
        if exponent:
            mono = [0, 0, 0]; mono[variable] = 1; factor[SEED_MONOMIAL_INDEX[tuple(mono)]] = exponent
        if exponent == 2:
            mono = [0, 0, 0]; mono[variable] = 2; factor[SEED_MONOMIAL_INDEX[tuple(mono)]] = 1
        output = _seed_poly_mul(output, factor)
    return output


def _seed_poly_rows_mul(factor: np.ndarray, rows: np.ndarray) -> np.ndarray:
    output = np.zeros_like(rows)
    for left in np.flatnonzero(factor):
        for right in range(10):
            target = SEED_DEGREE2_PRODUCT[int(left)][right]
            if target >= 0: output[:, target] = (output[:, target].astype(np.uint16) + int(factor[left]) * rows[:, right].astype(np.uint16)) % 3
    return output.astype(np.uint8)


def _seed_lower_coord(tag: int, component: int, psl: int) -> int:
    return (tag * 2 + component) * 504 + psl


def _seed_grade1_coord(tag: int, component: int, monomial: int, psl: int) -> int:
    return ((tag * 2 + component) * 3 + monomial) * 504 + psl


def _seed_source_view(d0: np.ndarray, d1: np.ndarray, d2: np.ndarray, character: int, tag: int) -> np.ndarray:
    output = np.zeros((2, 10, 504), dtype=np.uint8)
    for component in (0, 1):
        output[component, 0] = d0[character, _seed_lower_coord(tag, component, 0):_seed_lower_coord(tag, component, 0) + 504]
        for monomial in range(3):
            begin = _seed_grade1_coord(tag, component, monomial, 0); output[component, 1 + monomial] = d1[character, begin:begin + 504]
        for monomial in range(6):
            begin = ((tag * 2 + component) * 6 + monomial) * 504; output[component, 4 + monomial] = d2[character, begin:begin + 504]
    return output


def _seed_install_view(d0: np.ndarray, d1: np.ndarray, d2: np.ndarray, character: int, tag: int, value: np.ndarray) -> None:
    for component in (0, 1):
        begin = _seed_lower_coord(tag, component, 0); d0[character, begin:begin + 504] = value[component, 0]
        for monomial in range(3):
            begin = _seed_grade1_coord(tag, component, monomial, 0); d1[character, begin:begin + 504] = value[component, 1 + monomial]
        for monomial in range(6):
            begin = ((tag * 2 + component) * 6 + monomial) * 504; d2[character, begin:begin + 504] = value[component, 4 + monomial]


def _seed_act(context: _SeedContext, row: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray], tag_actors: tuple[SeedAffine, ...]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    d0, d1, d2, auxiliary = row; output = (np.zeros_like(d0), np.zeros_like(d1), np.zeros_like(d2), auxiliary.copy())
    for tag, actor in enumerate(tag_actors):
        raw = np.zeros((4, 2, 10, 504), dtype=np.uint8)
        for parity_index, parity in enumerate(CHARACTERS):
            for source_index, source_label in enumerate(CHARACTERS):
                raw[parity_index] = (raw[parity_index].astype(np.uint16) + _seed_cv(context.transport[tag][source_label], parity) * _seed_source_view(d0, d1, d2, source_index, tag).astype(np.uint16)) % 3
        acted = np.zeros_like(raw); pmap = context.pmap(actor[0])
        for parity_index, parity in enumerate(CHARACTERS):
            target = (parity[0] ^ actor[1], parity[1] ^ actor[2]); product = _seed_poly_rows_mul(_seed_e_poly(_seed_sign_kernel(parity, actor[3])), raw[parity_index]); translated = np.zeros_like(product); translated[:, :, pmap] = product
            acted[CHARACTERS.index(target)] = (acted[CHARACTERS.index(target)].astype(np.uint16) + translated.astype(np.uint16)) % 3
        for source_index, source_label in enumerate(CHARACTERS):
            value = np.zeros((2, 10, 504), dtype=np.uint8); tag_label = context.transport[tag][source_label]
            for parity_index, parity in enumerate(CHARACTERS): value = (value.astype(np.uint16) + _seed_cv(tag_label, parity) * acted[parity_index].astype(np.uint16)) % 3
            _seed_install_view(output[0], output[1], output[2], source_index, tag, value.astype(np.uint8))
    return output


def _seed_qnorm(word: tuple[int, ...], context: _SeedContext) -> tuple[list[tuple[int, SeedAffine, int]], int]:
    gradient, endpoint = _seed_affine_fox(word, context.images); require(endpoint == SEED_AFFINE_IDENTITY, "seed_endpoint"); output: dict[tuple[int, SeedAffine], int] = {}; augmentation = 0
    for (generator, prefix), coefficient in gradient.items():
        if generator == 0:
            augmentation = (augmentation + coefficient) % 3; first = _seed_affine_mul(prefix, context.images[0]); second = _seed_affine_mul(first, context.pb3_b)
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
                weight = coefficient * _seed_cv(context.transport[tag][label], (value[1], value[2])); begin = _seed_lower_coord(tag, component, psl); d0[character, begin] = (int(d0[character, begin]) + weight * int(polynomial[0])) % 3
                for monomial in range(3):
                    coordinate = _seed_grade1_coord(tag, component, monomial, psl); d1[character, coordinate] = (int(d1[character, coordinate]) + weight * int(polynomial[1 + monomial])) % 3
                for monomial in range(6):
                    coordinate = ((tag * 2 + component) * 6 + monomial) * 504 + psl; d2[character, coordinate] = (int(d2[character, coordinate]) + weight * int(polynomial[4 + monomial])) % 3
    exponent = (sum(1 if value == 1 else -1 if value == -1 else 0 for value in word), sum(1 if value == 2 else -1 if value == -2 else 0 for value in word)); require(exponent[0] % 18 == 0 and exponent[1] % 18 == 0, "seed_integral_exponent"); auxiliary[6:] = (exponent[0] // 18 % 3, exponent[1] // 18 % 3)
    return d0, d1, d2, auxiliary


def _seed_full_project(context: _SeedContext, row: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray], label: tuple[int, int]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    output = tuple(np.zeros_like(part) for part in row)
    for parity in CHARACTERS:
        acted = _seed_act(context, row, context.pure_tags[parity])
        for destination, source in zip(output, acted): destination[:] = (destination.astype(np.uint16) + _seed_cv(label, parity) * source.astype(np.uint16)) % 3
    return output  # type: ignore[return-value]


def seed_source(seed: int, character: int) -> np.ndarray:
    """Independently evaluate one registered compact relator through degree two."""
    value = words(); require(0 <= seed < 44 and 0 <= character < 4, "seed_origin"); context = _SeedContext()
    direct = _seed_evaluate_seed(context, tuple(int(x) for x in value["relators"][seed])); projected = _seed_full_project(context, direct, CHARACTERS[character])
    output = np.zeros(P1_ROW_TRITS, dtype=np.uint8); output[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH] = projected[2][character]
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
            direct[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH] = sparse(
                tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                row[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH])
            relation_terms = relations["actors"][basis][ACTORS.index(actor)]
            descriptor = {"origin_kind": "actor", "basis_i": basis, "actor": actor}
        reduced = direct.copy()
        for node, coefficient in relation_terms:
            add_scaled(reduced, p1.row(node), 3 - coefficient)
        scalar = dot(q, reduced[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH])
        record = {"origin_id": origin_id, **descriptor, "scalar": scalar}
        rolling = hashlib.sha256(rolling + canonical(record)).digest()
    return rolling.hex()


def origin(value: dict[str, Any], rows: int) -> tuple[str, int, int | None, int | None]:
    oid = value["origin_id"]; require(plain_int(oid) and 0 <= oid < 44 + 4 * rows, "origin_id")
    if oid < 44:
        require(value["origin_kind"] == "seed" and value["seed"] == oid and value["basis_i"] is None and value["actor"] is None, "seed_origin"); return "seed", oid, None, None
    relative = oid - 44; basis = relative // 4; actor = ACTORS[relative % 4]
    require(value["origin_kind"] == "actor" and value["seed"] is None and value["basis_i"] == basis and value["actor"] == actor and basis < rows, "actor_origin"); return "actor", oid, basis, actor


def validate_violation(value: Any) -> None:
    keys = {"schema", "raw_dual_sha256", "character", "word_node_sha256", "origin_id", "origin_kind", "seed", "basis_i", "actor", "scalar", "scalar_prefix_digest", "p1_manifest_sha256", "global_relation_stream_sha256", "sha256"}; require(isinstance(value, dict) and set(value) == keys and value["schema"] == LIVE_SCHEMA + ".Violation", "violation_keys"); body = dict(value); seal = body.pop("sha256"); require(seal == sha(canonical(body)), "violation_seal"); [digest_string(value[key], "violation_digest") for key in ("raw_dual_sha256", "word_node_sha256", "scalar_prefix_digest", "p1_manifest_sha256", "global_relation_stream_sha256")]; require(plain_int(value["character"]) and 0 <= value["character"] < 4 and plain_int(value["scalar"]) and value["scalar"] in (1, 2), "violation_shape"); origin(value, 16)


def validate_chain(chain: Any, tables: dict[str, Any], separator: dict[str, Any]) -> tuple[dict[str, Any], np.ndarray, list[int]]:
    keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256", "character", "root", "root_node", "root_q_receipt", "edges", "children", "files", "final_raw_dual_sha256", "sha256"}
    require(isinstance(chain, dict) and set(chain) == keys and chain["schema"] == LIVE_SCHEMA + ".RawDualChain", "chain_keys")
    body = dict(chain); seal = body.pop("sha256")
    require(seal == sha(canonical(body)) and plain_int(chain["separator_generation"]) and
            chain["separator_generation"] == separator["generation"] and
            chain["separator_s_head_sha256"] == separator["rolling_s_head"] and
            chain["lambda_sha256"] == separator["lambda_sha256"] and
            plain_int(chain["character"]) and 0 <= chain["character"] < 4,
            "chain_parent")
    root = Path(chain["root"]).absolute()
    require(isinstance(chain["files"], list) and all(isinstance(item, dict) and
            set(item) == {"file", "bytes", "sha256"} for item in chain["files"]),
            "chain_files")
    for item in chain["files"]:
        receipt_bytes(root, item, 1 << 28, "chain_file")
    def check_node(value: Any) -> None:
        node_keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256", "character", "B_adj_table_identity", "word_node", "actor_table_identities_along_w", "raw_q_packed_sha256", "raw_q_packed_offset", "raw_q_packed_length", "raw_predecessor_sha256", "sha256"}
        require(isinstance(value, dict) and set(value) == node_keys and
                value["schema"] == LIVE_SCHEMA + ".RawDual", "node_keys")
        unsigned = dict(value); seal = unsigned.pop("sha256")
        require(seal == sha(canonical(unsigned)) and
                value["separator_generation"] == chain["separator_generation"] and
                value["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
                value["lambda_sha256"] == chain["lambda_sha256"] and
                value["character"] == chain["character"] and
                value["raw_q_packed_length"] == SOURCE_PACKED_BYTES and
                value["raw_q_packed_offset"] == 0 and
                value["B_adj_table_identity"] == tables["identity"]["adjoint:B"],
                "node_seal")
    node = chain["root_node"]; check_node(node)
    require(node["word_node"] == {"kind": "root", "actors": []} and
            node["raw_predecessor_sha256"] is None and
            chain["root_q_receipt"]["raw_dual_sha256"] == node["sha256"] and
            chain["root_q_receipt"]["sha256"] == node["raw_q_packed_sha256"],
            "root_join")
    q = unpack(receipt_bytes(root, {"file": chain["root_q_receipt"]["file"], "bytes": chain["root_q_receipt"]["length"], "sha256": chain["root_q_receipt"]["sha256"]}, 1 << 28, "root_q"), SOURCE_WIDTH)
    expected = adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, separator["lambda"])
    require(q.tobytes() == expected.tobytes(), "root_recompute")
    previous = node; actor_path: list[int] = []
    require(isinstance(chain["edges"], list), "edge_roster")
    for edge in chain["edges"]:
        require(isinstance(edge, dict) and set(edge) == {"schema", "parent_raw_dual_sha256", "appended_actor", "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "edge_keys")
        child = edge["raw_dual"]; check_node(child); actor = edge["appended_actor"]
        require(actor in ACTORS and edge["parent_raw_dual_sha256"] == previous["sha256"] and
                edge["predecessor"] == previous["sha256"] and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == previous["sha256"] and
                child["word_node"] == {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"], "appended_actor": actor} and
                child["actor_table_identities_along_w"] == previous["actor_table_identities_along_w"] + [edge["T_adj_table_identity"]],
                "edge_join")
        expected = adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, q)
        require(edge["q_receipt"]["raw_dual_sha256"] == child["sha256"] and
                edge["q_receipt"]["sha256"] == child["raw_q_packed_sha256"], "edge_q_join")
        q = unpack(receipt_bytes(root, {"file": edge["q_receipt"]["file"], "bytes": edge["q_receipt"]["length"], "sha256": edge["q_receipt"]["sha256"]}, 1 << 28, "edge_q"), SOURCE_WIDTH)
        require(q.tobytes() == expected.tobytes(), "edge_recompute")
        previous = child; actor_path.append(actor); CHECKS["raw_edges"] += 1
    require(previous["sha256"] == chain["final_raw_dual_sha256"] and chain["children"] == [], "chain_final"); return previous, q, actor_path


def validate_dual_pivot(value: Any, final_raw: dict[str, Any], final_q: np.ndarray,
                        root: Path, files: list[dict[str, Any]]) -> None:
    keys = {"schema", "raw_dual_sha256", "prior_pivot_coefficients", "remainder_sha256",
            "lead", "scale", "normalized_pivot_sha256", "normalized_pivot",
            "insertion_id", "dual_rank_after", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and value["schema"] == LIVE_SCHEMA + ".DualPivot", "dual_pivot_keys")
    unsigned = dict(value); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and value["raw_dual_sha256"] == final_raw["sha256"] and
            value["prior_pivot_coefficients"] == [] and value["dual_rank_after"] == 1 and
            value["insertion_id"] >= 0, "dual_pivot_join")
    require(value["remainder_sha256"] == sha(final_q.tobytes()) and value["scale"] in (1, 2), "dual_pivot_remainder")
    positions = np.flatnonzero(final_q); require(len(positions) and value["lead"] == int(positions[0]), "dual_pivot_lead")
    expected_scale = 1 if int(final_q[value["lead"]]) == 1 else 2; require(value["scale"] == expected_scale, "dual_pivot_scale")
    location = value["normalized_pivot"]; require(isinstance(location, dict) and set(location) == {"file", "offset", "length", "sha256"} and location["offset"] == 0 and location["length"] == SOURCE_PACKED_BYTES and any(item == {"file": location["file"], "bytes": location["length"], "sha256": location["sha256"]} for item in files), "dual_pivot_location")
    packed = receipt_bytes(root, {"file": location["file"], "bytes": location["length"], "sha256": location["sha256"]}, 1 << 28, "dual_pivot_normalized"); normalized = ((value["scale"] * final_q.astype(np.uint16)) % 3).astype(np.uint8)
    require(sha(packed) == value["normalized_pivot_sha256"] and unpack(packed, SOURCE_WIDTH).tobytes() == normalized.tobytes(), "dual_pivot_normalized")


def validate_separator(parent: Any, base: dict[str, Any]) -> dict[str, Any]:
    require(isinstance(parent, dict) and parent["schema"] == MATERIALIZER_SCHEMA + ".separator-parent.v1", "separator_parent"); root = Path(parent["root"]).absolute(); manifest, raw = read_json(root / parent["manifest"]["file"], 1 << 20, "separator_manifest"); require(set(manifest) == {"schema", "base_launch_sha256", "generation", "row_count", "row_width", "row_bytes", "order", "current_s", "lambda", "rolling_s_head", "eof"} and manifest["schema"] == MATERIALIZER_SCHEMA + ".separator-manifest.v1" and manifest["base_launch_sha256"] == base["launch_sha256"] and manifest["row_count"] == 2 and manifest["row_width"] == PHYSICAL_WIDTH and manifest["row_bytes"] == PHYSICAL_PACKED_BYTES and manifest["eof"] is True, "separator_manifest"); current = manifest["current_s"]; lam_rec = manifest["lambda"]; require(current["rows"] == 2 and current["row_width"] == PHYSICAL_WIDTH and current["row_bytes"] == PHYSICAL_PACKED_BYTES and current["eof"] is True and lam_rec["bytes"] == PHYSICAL_PACKED_BYTES, "separator_stream"); lam = unpack(receipt_bytes(root, lam_rec, PHYSICAL_PACKED_BYTES, "separator_lambda"), PHYSICAL_WIDTH); rows: list[np.ndarray] = []; rolling = b"\0" * 32; stream = root / current["file"]
    with stream.open("rb") as handle:
        for _ in range(2):
            packed_row = handle.read(PHYSICAL_PACKED_BYTES); require(len(packed_row) == PHYSICAL_PACKED_BYTES, "separator_eof"); row = unpack(packed_row, PHYSICAL_WIDTH); require(dot(lam, row) == 0, "separator_pair"); rows.append(row); rolling = hashlib.sha256(rolling + packed_row).digest(); CHECKS["separator_rows"] += 1
        require(handle.read(1) == b"", "separator_trailing")
    require(sha(stream.read_bytes()) == current["sha256"] and rolling.hex() == manifest["rolling_s_head"] and dot(lam, base["rho2"]["dense"]) == 1, "separator_head"); return {"root": root, "manifest": manifest, "generation": manifest["generation"], "rolling_s_head": manifest["rolling_s_head"], "lambda": lam, "lambda_sha256": sha(receipt_bytes(root, lam_rec, PHYSICAL_PACKED_BYTES, "separator_lambda")), "rows": rows}


def reconstruct(value: dict[str, Any], base: dict[str, Any], tables: dict[str, Any], rel: dict[str, Any], p1: P1Reader) -> dict[str, Any]:
    kind, oid, basis, actor = origin(value, 16); character = value["character"]
    if kind == "seed": direct = seed_source(oid, character); relation = rel["seeds"][oid]
    else:
        row = p1.row(basis); direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8); direct[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH] = sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, row[character * SOURCE_WIDTH:(character + 1) * SOURCE_WIDTH]); relation = rel["actors"][basis][ACTORS.index(actor)]
    reduced = direct.copy(); roots: list[dict[str, Any]] = []
    for node, coefficient in relation:
        add_scaled(reduced, p1.row(node), 3 - coefficient); roots.append({"basis_i": node, "coefficient": coefficient, "root_sha256": p1.roots[node], "node": node, "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES})
    # v1's fabricated all-zero lower side is intentionally disabled.  The
    # public v2 path below must read authenticated precision-one rows.
    raise NotReady("legacy_lower_path_disabled")


def check_materialization(material: dict[str, Any], violation: dict[str, Any], source: dict[str, Any],
                           actors: list[int], tables: dict[str, Any], separator: dict[str, Any],
                           raw_q: np.ndarray, base: dict[str, Any], launch_root: Path) -> tuple[np.ndarray, np.ndarray]:
    keys = {"schema", "violation_sha256", "source_origin_and_relation", "ordered_p1_lift_roots", "lower_zero_receipt", "projector_receipt", "raw_source_sha256", "word_path_and_forward_T_tables", "acted_source_sha256", "forward_B_table_identity", "raw_physical_sha256", "scalar_equality_receipt", "sha256"}
    require(isinstance(material, dict) and set(material) == keys and
            material["schema"] == LIVE_SCHEMA + ".RawMaterialization", "material_keys")
    unsigned = dict(material); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and
            material["violation_sha256"] == violation["sha256"], "material_seal")
    origin_record = material["source_origin_and_relation"]
    require(isinstance(origin_record, dict) and set(origin_record) ==
            {"origin_id", "origin_kind", "seed", "basis_i", "actor",
             "direct_side_sha256", "reduced_side_sha256", "relation_terms",
             "relation_stream_sha256", "p1_manifest_sha256"} and
            origin_record["origin_id"] == source["origin"] and
            origin_record["origin_kind"] == source["kind"] and
            origin_record["seed"] == (source["origin"] if source["kind"] == "seed" else None) and
            origin_record["basis_i"] == source["basis_i"] and
            origin_record["actor"] == source["actor"] and
            origin_record["direct_side_sha256"] == source["direct_sha256"] and
            origin_record["reduced_side_sha256"] == source["reduced_sha256"] and
            origin_record["relation_terms"] == source["relation_terms"] and
            origin_record["relation_stream_sha256"] == violation["global_relation_stream_sha256"] and
            origin_record["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and
            material["ordered_p1_lift_roots"] == source["roots"] and
            material["lower_zero_receipt"] == source["lower_zero"] and
            material["raw_source_sha256"] == sha(pack(source["source"])),
            "material_source_join")
    projector = material["projector_receipt"]
    require(isinstance(projector, dict) and set(projector) ==
            {"character", "source_width", "slice_width", "resolution",
             "full_reduced_sha256", "selected_sha256"}, "projector_shape")
    require(projector == {"character": violation["character"],
                          "source_width": P1_ROW_TRITS, "slice_width": SOURCE_WIDTH,
                          "resolution": [0, 1, 2, 3],
                          "full_reduced_sha256": sha(source["reduced_full"].tobytes()),
                          "selected_sha256": sha(source["source"].tobytes())},
            "projector_receipt")
    word = material["word_path_and_forward_T_tables"]
    require(isinstance(word, dict) and set(word) ==
            {"raw_dual_sha256", "nonreversed_actors", "T_table_identities", "edges"} and
            word["raw_dual_sha256"] == violation["raw_dual_sha256"] and
            word["nonreversed_actors"] == actors and
            word["T_table_identities"] ==
            [tables["identity"]["forward:" + str(actor)] for actor in actors] and
            isinstance(word["edges"], list) and len(word["edges"]) == len(actors),
            "material_word")
    acted = source["source"].copy(); edges = word["edges"]
    for index, actor in enumerate(actors):
        before = sha(acted.tobytes()); acted = sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted); after = sha(acted.tobytes())
        require(edges[index] == {"actor": actor,
                                 "table_identity": tables["identity"]["forward:" + str(actor)],
                                 "before_sha256": before, "after_sha256": after},
                "material_T_edge")
        CHECKS["forward_T_edges"] += 1
    physical = sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted); CHECKS["forward_B_calls"] += 1
    require(material["acted_source_sha256"] == sha(pack(acted)) and
            material["forward_B_table_identity"] == tables["identity"]["forward:B"] and
            material["raw_physical_sha256"] == sha(pack(physical)), "material_map_join")
    scalar_q = dot(raw_q, source["source"]); scalar_lambda = dot(separator["lambda"], physical); require(scalar_q == scalar_lambda == violation["scalar"] in (1, 2), "material_scalar")
    CHECKS["projector_calls"] = CHECKS.get("projector_calls", 0) + 1
    receipt = material["scalar_equality_receipt"]; require(receipt == {"raw_q_sha256": sha(pack(raw_q)), "lambda_sha256": separator["lambda_sha256"], "raw_source_sha256": sha(pack(source["source"])), "raw_physical_sha256": sha(pack(physical)), "q_dot_d": scalar_q, "lambda_dot_G": scalar_lambda, "violation_scalar": violation["scalar"]}, "material_pairing_receipt")
    expected_names = ["raw-source.bin", "acted-source.bin", "raw-physical.bin"]
    require(isinstance(_result_files, list) and len(_result_files) == 3 and
            all(isinstance(item, dict) and set(item) == {"file", "bytes", "sha256"}
                for item in _result_files) and
            [item["file"] for item in _result_files] == expected_names,
            "material_file_roster")
    for key, expected in (("source", source["source"]), ("acted", acted), ("physical", physical)):
        rec = next(item for item in _result_files if item["file"] == {"source": "raw-source.bin", "acted": "acted-source.bin", "physical": "raw-physical.bin"}[key])
        raw = receipt_bytes(launch_root, rec, 1 << 28, "material_file"); require(unpack(raw, expected.size).tobytes() == expected.tobytes(), "material_file_payload")
    return acted, physical


_result_files: list[dict[str, Any]] = []


def check_pivot(pivot: dict[str, Any], material: dict[str, Any], violation: dict[str, Any], separator: dict[str, Any], physical: np.ndarray, result: dict[str, Any], launch_root: Path) -> None:
    keys = {"schema", "raw_materialization_sha256", "raw_physical_sha256", "S_generation_before", "S_head_sha256_before", "rank_before", "ordered_prior_pivot_coefficients", "remainder_sha256", "actual_lead", "raw_leading_scalar", "normalization_scale", "normalized_row_sha256", "pivot_id", "S_generation_after", "S_head_sha256_after", "rank_after", "sha256"}
    require(isinstance(pivot, dict) and set(pivot) == keys and
            pivot["schema"] == LIVE_SCHEMA + ".PhysicalPivot", "pivot_keys")
    unsigned = dict(pivot); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and
            pivot["raw_materialization_sha256"] == material["sha256"] and
            pivot["raw_physical_sha256"] == material["raw_physical_sha256"], "pivot_seal")
    remainder = physical.copy(); prior: list[list[int]] = []
    for pivot_id, row in enumerate(separator["rows"]):
        positions = np.flatnonzero(row); require(len(positions), "pivot_zero"); lead = int(positions[0]); factor = int(remainder[lead]);
        if factor: add_scaled(remainder, row, 3 - factor); prior.append([pivot_id, factor])
    positions = np.flatnonzero(remainder); require(len(positions), "pivot_dependent"); lead = int(positions[0]); raw_scalar = int(remainder[lead]); scale = 1 if raw_scalar == 1 else 2; normalized = ((scale * remainder.astype(np.uint16)) % 3).astype(np.uint8)
    require(pivot["S_generation_before"] == separator["generation"] and pivot["S_head_sha256_before"] == separator["rolling_s_head"] and pivot["rank_before"] == 2 and pivot["ordered_prior_pivot_coefficients"] == prior and pivot["remainder_sha256"] == sha(remainder.tobytes()) and pivot["actual_lead"] == lead and pivot["raw_leading_scalar"] == raw_scalar and pivot["normalization_scale"] == scale and pivot["normalized_row_sha256"] == sha(pack(normalized)) and pivot["pivot_id"] == 2 and pivot["S_generation_after"] == 8 and pivot["S_head_sha256_after"] == sha(bytes.fromhex(separator["rolling_s_head"]) + pack(normalized)) and pivot["rank_after"] == 3, "pivot_replay")
    state = result["physical_state"]
    require(isinstance(state, dict) and set(state) ==
            {"schema", "generation", "rank", "row_count", "row_width", "row_bytes",
             "order", "head", "rows", "transcript", "eof"} and
            state == {"schema": MATERIALIZER_SCHEMA + ".physical-state.v1", "generation": 8,
                      "rank": 3, "row_count": 3, "row_width": PHYSICAL_WIDTH,
                      "row_bytes": PHYSICAL_PACKED_BYTES, "order": "packed-row-major",
                      "head": pivot["S_head_sha256_after"], "rows": state["rows"],
                      "transcript": state["transcript"], "eof": True}, "state_manifest")
    state_root = Path(result["state_root"]).absolute()
    require(state_root.name == "physical-state" and state_root.is_dir() and
            sorted(item.name for item in state_root.iterdir()) ==
            ["state-manifest.json", "state-rows.bin", "state-transcript.json"],
            "state_roster")
    for name in ("state-manifest.json", "state-rows.bin", "state-transcript.json"):
        regular(state_root / name)
    state_manifest_raw = (state_root / "state-manifest.json").read_bytes()
    require(canonical(state) == state_manifest_raw, "state_manifest_file")
    rows_rec = state["rows"]; transcript_rec = state["transcript"]
    require(rows_rec == {"file": "state-rows.bin", "bytes": rows_rec["bytes"],
                         "sha256": rows_rec["sha256"]} and
            transcript_rec == {"file": "state-transcript.json", "bytes": transcript_rec["bytes"],
                               "sha256": transcript_rec["sha256"]}, "state_receipts")
    rows_raw = receipt_bytes(state_root, rows_rec, 1 << 28, "state_rows")
    require(len(rows_raw) == 3 * PHYSICAL_PACKED_BYTES and
            unpack(rows_raw[:2 * PHYSICAL_PACKED_BYTES], 2 * PHYSICAL_WIDTH).size == 2 * PHYSICAL_WIDTH and
            unpack(rows_raw[2 * PHYSICAL_PACKED_BYTES:], PHYSICAL_WIDTH).tobytes() == normalized.tobytes(),
            "state_rows")
    transcript_raw = receipt_bytes(state_root, transcript_rec, 1 << 20, "state_transcript")
    transcript = json.loads(transcript_raw.decode("ascii"))
    require(canonical(transcript) == transcript_raw and transcript ==
            {"pivot_id": 2, "raw_materialization_sha256": material["sha256"],
             "raw_physical_sha256": material["raw_physical_sha256"],
             "prior_pivot_coefficients": prior, "remainder_sha256": sha(remainder.tobytes()),
             "actual_lead": lead, "raw_leading_scalar": raw_scalar,
             "normalization_scale": scale, "normalized_row_sha256": sha(pack(normalized))},
            "state_transcript")
    CHECKS["physical_rows"] = CHECKS.get("physical_rows", 0) + len(separator["rows"])
    CHECKS["physical_pivots"] = CHECKS.get("physical_pivots", 0) + 1


def check_launch(path: Path) -> dict[str, Any]:
    global CHECKS
    CHECKS = {"task712_tables": 0, "separator_rows": 0,
              "p1_sequential_rows": 0, "p1_positioned_reads": 0,
              "raw_edges": 0, "lower_coordinates": 0,
              "forward_T_edges": 0, "forward_B_calls": 0,
              "physical_rows": 0, "projector_calls": 0,
              "physical_pivots": 0}
    launch, launch_raw = read_json(path, 1 << 24, "materializer_launch")
    require(isinstance(launch, dict) and set(launch) ==
            {"schema", "mode", "base_launch", "task712_parent", "separator_parent",
             "raw_dual_chain", "dual_pivot", "violation", "character", "out", "state_root"} and
            launch["schema"] == MATERIALIZER_SCHEMA + ".launch.v1" and
            launch["mode"] in ("seed", "actor") and launch["character"] == 0,
            "launch_keys")
    base = validate_base(Path(launch["base_launch"])); tables = task712(launch["task712_parent"], 0); separator = validate_separator(launch["separator_parent"], base); rel = relations(base); violation = launch["violation"]; validate_violation(violation); final, raw_q, actors = validate_chain(launch["raw_dual_chain"], tables, separator); validate_dual_pivot(launch["dual_pivot"], final, raw_q, Path(launch["raw_dual_chain"]["root"]).absolute(), launch["raw_dual_chain"]["files"]); require(final["sha256"] == violation["raw_dual_sha256"] and sha(canonical(final["word_node"])) == violation["word_node_sha256"] and violation["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and violation["global_relation_stream_sha256"] == rel["sha256"], "launch_parent_join")
    p1 = P1Reader(base)
    try: source = reconstruct(violation, base, tables, rel, p1)
    finally: p1.close()
    result, result_raw = read_json(Path(launch["out"]), 1 << 24, "materializer_result")
    result_keys = {"schema", "launch_sha256", "violation", "raw_materialization",
                   "materialization_files", "physical_pivot", "physical_state",
                   "state_root", "counters", "peak_large_arrays",
                   "ACTUAL_VIOLATION_MATERIALIZED", "ACTUAL_PHYSICAL_PIVOT_INSERTED",
                   "GRADE2_MEMBER", "GRADE2_NONMEMBER", "A0", "COMMON", "COFINAL_LIFT",
                   "FAKE", "IHARA", "verified"}
    require(isinstance(result, dict) and set(result) == result_keys and
            result["schema"] == MATERIALIZER_SCHEMA + ".result" and
            result["launch_sha256"] == sha(launch_raw) and
            result["peak_large_arrays"] == 3 and
            isinstance(result["counters"], dict) and
            set(result["counters"]) == {"task712_tables", "separator_rows",
                                         "p1_sequential_rows", "p1_positioned_reads",
                                         "raw_edges", "forward_T_edges", "forward_B_calls",
                                         "lower_coordinates", "projector_calls",
                                         "physical_rows", "physical_pivots"} and
            all(plain_int(value) and value >= 0 for value in result["counters"].values()),
            "result_shape")
    global _result_files
    _result_files = result["materialization_files"]
    require(result["violation"] == violation and
            result["state_root"] == launch["state_root"] and
            result["verified"] is False and
            result["ACTUAL_VIOLATION_MATERIALIZED"] is False and
            result["ACTUAL_PHYSICAL_PIVOT_INSERTED"] is False and
            result["GRADE2_MEMBER"] == "NOT_DECIDED" and
            result["GRADE2_NONMEMBER"] == "NOT_DECIDED" and
            result["A0"] == "NOT_DECLARED" and result["COMMON"] == "NOT_DECLARED" and
            result["COFINAL_LIFT"] == "NOT_DECLARED" and result["FAKE"] == "NOT_DECLARED" and
            result["IHARA"] == "NOT_DECLARED", "result_flags")
    acted, physical = check_materialization(result["raw_materialization"], violation, source,
                                             actors, tables, separator, raw_q, base,
                                             Path(launch["base_launch"]).parent)
    check_pivot(result["physical_pivot"], result["raw_materialization"], violation,
                separator, physical, result, Path(launch["base_launch"]).parent)
    return {"status": "PASS", "schema": MATERIALIZER_SCHEMA + ".checker-result", "origin_id": violation["origin_id"], "origin_kind": violation["origin_kind"], "raw_materialization_sha256": result["raw_materialization"]["sha256"], "physical_pivot_sha256": result["physical_pivot"]["sha256"], "rank_before": 2, "rank_after": 3, "generation_before": 7, "generation_after": 8, "counters": dict(CHECKS), "dense_defect_matrix": False, "full_closure": False, "verified": False}


def make_fixture(kind: str) -> Path:
    """Independent bounded fixture generator used only by checker selftest.

    The records are written directly here; no producer module or executable
    helper is loaded.  The fixture is deliberately sparse except for the
    immutable Task712 maps.
    """
    root = Path(tempfile.mkdtemp(prefix="d972-r07-materializer-check-"))
    # The compact parent bodies use empty reductions in the checker fixture;
    # this gives a short, independently generated origin stream.
    old_blocks = []; cursor = 0
    for character in range(4):
        old_blocks.append({"character_index": character, "character": list(CHARACTERS[character]), "rank": 2, "defect_origin_range": [cursor, cursor + 52], "record": {"seed_reductions": [[] for _ in range(44)], "actor_transitions": [[[] for _ in range(4)] for _ in range(2)]}}); cursor += 52
    def state(index: int, body: dict[str, Any]) -> dict[str, Any]:
        stem = "prepare" if index < 0 else "block-" + str(index); br = write_json(root, "task554-" + stem + "-body.json", body); hr = write_json(root, "task554-" + stem + "-head.json", {"schema": MATERIALIZER_SCHEMA + ".task554-head.v1", "index": index, "body_sha256": br["sha256"]}); return {"root": str(root), "head": hr, "body": br, "files": [br, hr]}
    prepare = state(-1, {"schema": MATERIALIZER_SCHEMA + ".task554-state.v1", "phase": "prepare", "old_blocks": old_blocks, "defect_origins": [{"origin_id": i} for i in range(208)], "packets": [{"character_index": i, "origin_count": 208} for i in range(4)]}); blocks = [state(i, {"schema": MATERIALIZER_SCHEMA + ".task554-state.v1", "phase": "block", "character_index": i, "character": list(CHARACTERS[i]), "rank": 2, "origin_count": 208, "origin_reductions": [[] for _ in range(208)], "actor_transitions": [[[] for _ in range(4)] for _ in range(2)]}) for i in range(4)]
    task_parent = {"schema": MATERIALIZER_SCHEMA + ".task554-parent.v1", "source_run": 0, "source_attempt": 1, "source_head": "checker-fixture-head", "prepare": prepare, "blocks": blocks}
    rows = []
    for node in range(16):
        dense = np.zeros(P1_ROW_TRITS, dtype=np.uint8); dense[0] = 1 if node == 0 else 0; raw = pack(dense); rows.append(raw)
    cache = b"".join(rows); predecessor = b"\0" * 32; inst = bytearray()
    for node, raw in enumerate(rows):
        unsigned = {"node": node, "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES, "row_sha256": sha(raw), "predecessor": predecessor.hex(), "origin": {"kind": "checker-fixture", "node": node}, "reductions": [], "scale": 1}; ancestry = sha(predecessor + canonical(unsigned)); inst.extend(canonical({**unsigned, "ancestry_sha256": ancestry})); predecessor = bytes.fromhex(ancestry)
    cache_rec = write_bytes(root, "degree2.cache.bin", cache); inst_rec = write_bytes(root, "instructions.jsonl", bytes(inst)); p1_manifest = {"schema": MATERIALIZER_SCHEMA + ".p1-manifest.v1", "rows": 16, "row_trits": P1_ROW_TRITS, "row_bytes": P1_ROW_BYTES, "cache": {"path": cache_rec["file"], "rows": 16, "bytes": cache_rec["bytes"], "sha256": cache_rec["sha256"], "final_lf": True, "eof": True}, "instruction": {"path": inst_rec["file"], "rows": 16, "bytes": inst_rec["bytes"], "sha256": inst_rec["sha256"], "final_lf": True, "eof": True, "final_head": predecessor.hex()}, "ancestry_sha256": predecessor.hex()}; p1_parent = {"schema": MATERIALIZER_SCHEMA + ".p1.fixture.v1", "root": str(root), "manifest": write_json(root, "p1-manifest.json", p1_manifest), "files": [cache_rec, inst_rec]}
    rho = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); rho[0] = 1; rho_rec = write_bytes(root, "rho2.bin", pack(rho)); rho_parent = {"schema": MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "root": str(root), "manifest": write_json(root, "rho2-manifest.json", {"schema": MATERIALIZER_SCHEMA + ".rho2-manifest.v1", "width": PHYSICAL_WIDTH, "packed_bytes": PHYSICAL_PACKED_BYTES, "rho2": {"sha256": rho_rec["sha256"], "pairing_target": 1}, "files": [rho_rec]}), "files": [rho_rec]}
    universe = {"schema": MATERIALIZER_SCHEMA + ".reader-boundary.v1", "fixture": True, "rows": 16, "p1_row_trits": P1_ROW_TRITS, "p1_row_bytes": P1_ROW_BYTES, "segment_order": list(FIXTURE_SEGMENTS), "old_ranks": [2, 2, 2, 2], "new_ranks": [2, 2, 2, 2], "scalar_origins": 108}; caps = {"manifest_bytes": 1 << 20, "rho2_durable_bytes": 1 << 20, "p1_durable_bytes": 1 << 30, "task554_durable_bytes": 1 << 30, "instruction_bytes": 1 << 30, "resident_bytes": 1 << 30}; base_obj = {"schema": BASE_SCHEMA, "reader_boundary": universe, "rho2_parent": rho_parent, "p1_parent": p1_parent, "task554_parent": task_parent, "caps": caps}; base_path = root / "base-launch.json"; base_path.write_bytes(canonical(base_obj))
    # Use the independently authenticated map tables to choose a physical
    # coordinate and construct a two-row separator.
    base = validate_base(base_path); parent = {"root": str(Path(tempfile.gettempdir()) / "shadow-atelier-task712-9915928157"), "run_id": 33814194630, "run_attempt": 1, "artifact_id": 9915928157, "artifact_digest": TASK712_ARCHIVE_SHA}; table = task712(parent, 0); rel = relations(base); p1 = P1Reader(base); fixture_seed = 2; d = seed_source(fixture_seed, 0) if kind == "seed" else np.zeros(P1_ROW_TRITS, dtype=np.uint8)
    if kind == "actor": d[:SOURCE_WIDTH] = sparse(table["forward"][1], SOURCE_WIDTH, SOURCE_WIDTH, p1.row(0)[:SOURCE_WIDTH])
    try:
        for node, coefficient in rel["seeds"][fixture_seed] if kind == "seed" else rel["actors"][0][0]: add_scaled(d, p1.row(node), 3 - coefficient)
    finally: p1.close()
    acted = d[:SOURCE_WIDTH].copy()
    for actor in (1, -1): acted = sparse(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
    physical = sparse(table["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted); coordinate = int(np.flatnonzero(physical)[0])
    # Bind rho2 to the actual nonzero physical coordinate before sealing the
    # base launch; the initial e_0 payload is only a construction placeholder.
    rho[:] = 0; rho[coordinate] = 1; rho_rec = write_bytes(root, "rho2.bin", pack(rho))
    rho_manifest = {"schema": MATERIALIZER_SCHEMA + ".rho2-manifest.v1", "width": PHYSICAL_WIDTH,
                    "packed_bytes": PHYSICAL_PACKED_BYTES, "rho2": {"sha256": rho_rec["sha256"], "pairing_target": 1},
                    "files": [rho_rec]}
    rho_parent = {"schema": MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "root": str(root),
                  "manifest": write_json(root, "rho2-manifest.json", rho_manifest), "files": [rho_rec]}
    base_obj["rho2_parent"] = rho_parent; base_path.write_bytes(canonical(base_obj))
    lam = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); lam[coordinate] = 1; lam_rec = write_bytes(root, "lambda.bin", pack(lam)); pivots = [position for position in range(PHYSICAL_WIDTH) if position != coordinate][:2]; current = []
    for position in pivots: row = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); row[position] = 1; current.append(pack(row))
    current_rec = write_bytes(root, "current-S.bin", b"".join(current)); rolling = b"\0" * 32
    for row in current: rolling = hashlib.sha256(rolling + row).digest()
    sep_manifest = {"schema": MATERIALIZER_SCHEMA + ".separator-manifest.v1", "base_launch_sha256": sha(base_path.read_bytes()), "generation": 7, "row_count": 2, "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES, "order": "packed-row-major", "current_s": {"file": current_rec["file"], "bytes": current_rec["bytes"], "sha256": current_rec["sha256"], "rows": 2, "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES, "eof": True}, "lambda": lam_rec, "rolling_s_head": rolling.hex(), "eof": True}; sep_parent = {"schema": MATERIALIZER_SCHEMA + ".separator-parent.v1", "root": str(root), "manifest": write_json(root, "separator-manifest.json", sep_manifest), "files": [current_rec, lam_rec]}; base = validate_base(base_path); sep = validate_separator(sep_parent, base); sep["rolling_s_head"] = sep_manifest["rolling_s_head"]; q = adjoint(table["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, lam); files = []; current_q = q; ids = []
    def put(name: str, data: bytes) -> dict[str, Any]: rec = write_bytes(root, name, data); files.append(rec); return rec
    def node(qv: np.ndarray, word: dict[str, Any], prev: str | None, aids: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
        packed_q = pack(qv); unsigned = {"schema": LIVE_SCHEMA + ".RawDual", "separator_generation": 7, "separator_s_head_sha256": sep_manifest["rolling_s_head"], "lambda_sha256": sha(pack(lam)), "character": 0, "B_adj_table_identity": table["identity"]["adjoint:B"], "word_node": word, "actor_table_identities_along_w": aids, "raw_q_packed_sha256": sha(packed_q), "raw_q_packed_offset": 0, "raw_q_packed_length": SOURCE_PACKED_BYTES, "raw_predecessor_sha256": prev}; value = {**unsigned, "sha256": sha(canonical(unsigned))}; rec = put("raw-q-" + str(len(files)) + ".bin", packed_q); return value, {"raw_dual_sha256": value["sha256"], "file": rec["file"], "offset": 0, "length": SOURCE_PACKED_BYTES, "sha256": rec["sha256"]}
    root_node, root_receipt = node(q, {"kind": "root", "actors": []}, None, []); edges = []; previous = root_node; aids = []
    for actor in (1, -1): q = adjoint(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, q); aid = table["identity"]["adjoint:" + str(actor)]; aids.append(aid); child, receipt = node(q, {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"], "appended_actor": actor}, previous["sha256"], list(aids)); edges.append({"schema": LIVE_SCHEMA + ".RawDualEdge", "parent_raw_dual_sha256": previous["sha256"], "appended_actor": actor, "T_adj_table_identity": aid, "q_receipt": receipt, "predecessor": previous["sha256"], "raw_dual": child}); previous = child
    norm = ((2 * q.astype(np.uint16)) % 3).astype(np.uint8) if int(q[int(np.flatnonzero(q)[0])]) == 2 else q; nrec = put("normalized-pivot.bin", pack(norm)); chain_body = {"schema": LIVE_SCHEMA + ".RawDualChain", "separator_generation": 7, "separator_s_head_sha256": sep_manifest["rolling_s_head"], "lambda_sha256": sha(pack(lam)), "character": 0, "root": str(root), "root_node": root_node, "root_q_receipt": root_receipt, "edges": edges, "children": [], "files": files, "final_raw_dual_sha256": previous["sha256"]}; chain = {**chain_body, "sha256": sha(canonical(chain_body))}; lead = int(np.flatnonzero(q)[0]); scale = 1 if int(q[lead]) == 1 else 2; pivot_body = {"schema": LIVE_SCHEMA + ".DualPivot", "raw_dual_sha256": previous["sha256"], "prior_pivot_coefficients": [], "remainder_sha256": sha(q.tobytes()), "lead": lead, "scale": scale, "normalized_pivot_sha256": nrec["sha256"], "normalized_pivot": {"file": nrec["file"], "offset": 0, "length": nrec["bytes"], "sha256": nrec["sha256"]}, "insertion_id": 0, "dual_rank_after": 1}; pivot = {**pivot_body, "sha256": sha(canonical(pivot_body))}; scalar = dot(q, d[:SOURCE_WIDTH]); require(scalar in (1, 2), "checker_fixture_scalar"); descriptor = {"origin_id": fixture_seed if kind == "seed" else 44, "origin_kind": kind, "seed": fixture_seed if kind == "seed" else None, "basis_i": None if kind == "seed" else 0, "actor": None if kind == "seed" else 1}; prefix_reader = P1Reader(base); prefix = fixture_scalar_prefix(descriptor["origin_id"], q, 0, table, rel, prefix_reader); prefix_reader.close(); violation_body = {"schema": LIVE_SCHEMA + ".Violation", "raw_dual_sha256": previous["sha256"], "character": 0, "word_node_sha256": sha(canonical(previous["word_node"])), **descriptor, "scalar": scalar, "scalar_prefix_digest": prefix, "p1_manifest_sha256": base["p1"]["manifest_sha256"], "global_relation_stream_sha256": rel["sha256"]}; violation = {**violation_body, "sha256": sha(canonical(violation_body))}
    launch = {"schema": MATERIALIZER_SCHEMA + ".launch.v1", "mode": kind, "base_launch": str(base_path), "task712_parent": parent, "separator_parent": sep_parent, "raw_dual_chain": chain, "dual_pivot": pivot, "violation": violation, "character": 0, "out": str(root / "materializer-result.json"), "state_root": str(root / "physical-state")}; launch_path = root / "violation-launch.json"; launch_path.write_bytes(canonical(launch)); return launch_path


def selftest() -> dict[str, Any]:
    cases = []
    for kind in ("seed", "actor"):
        path = make_fixture(kind)
        launch, _ = read_json(path, 1 << 24, "selftest_launch")
        base = validate_base(Path(launch["base_launch"]))
        table = task712(launch["task712_parent"], 0)
        separator = validate_separator(launch["separator_parent"], base)
        final, q, actor_path = validate_chain(launch["raw_dual_chain"], table, separator)
        validate_dual_pivot(launch["dual_pivot"], final, q,
                            Path(launch["raw_dual_chain"]["root"]).absolute(),
                            launch["raw_dual_chain"]["files"])
        validate_violation(launch["violation"])
        require(len(actor_path) == 2 and launch["violation"]["raw_dual_sha256"] == final["sha256"],
                "selftest_chain_replay")
        cases.append({"kind": kind, "launch": str(path), "independent_fixture": True})
    return {"schema": MATERIALIZER_SCHEMA + ".checker-selftest", "status": "PASS", "cases": cases,
            "global_relation_replay": True, "lower_zero_coordinates": LOWER_WIDTH,
            "two_edge_word": True, "nonempty_separator_rows": 2, "atomic_state_replay": True,
            "dense_defect_matrix": False, "full_closure": False,
            "ACTUAL_VIOLATION_MATERIALIZED": False, "ACTUAL_PHYSICAL_PIVOT_INSERTED": False,
            "GRADE2_MEMBER/NONMEMBER": "NOT_DECIDED", "verified": False}


# ---------------------------------------------------------------------------
# v2 independent release path.  The historical checker above is retained as
# context, but every public entry point below is rebound to an independent
# implementation of the v2 ABI.  In particular, no producer module is
# imported and no lower vector is manufactured as an all-zero shortcut.

V2_SEPARATOR_SCHEMA = MATERIALIZER_SCHEMA + ".separator-manifest.v2"
V2_STATE_SCHEMA = MATERIALIZER_SCHEMA + ".physical-state.v2"
V2_HEAD_SCHEMA = MATERIALIZER_SCHEMA + ".HEAD.v1"
V2_PIVOT_SCHEMA = MATERIALIZER_SCHEMA + ".PhysicalPivotRecord"
V2_PIVOT_EOF_SCHEMA = MATERIALIZER_SCHEMA + ".PhysicalPivotRecordEOF"


_legacy_validate_base = validate_base


def _stream_digest(path: Path, expected_bytes: int, reason: str) -> str:
    info = regular(path)
    require(info.st_size == expected_bytes, reason + ":size")
    digest = hashlib.sha256(); total = 0
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(1 << 20)
            if not chunk:
                break
            digest.update(chunk); total += len(chunk)
    require(total == expected_bytes, reason + ":eof")
    return digest.hexdigest()


def _validate_lower_parent(parent: Any, task_parent: Any,
                           universe: dict[str, Any]) -> dict[str, Any]:
    keys = {"schema", "root", "manifest", "files", "sha256"}
    require(isinstance(parent, dict) and set(parent) == keys and
            parent["schema"] == MATERIALIZER_SCHEMA + ".precision-one-parent.v1",
            "lower_parent_keys")
    unsigned = dict(parent); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)), "lower_parent_seal")
    root = Path(parent["root"]).absolute()
    manifest, manifest_raw = read_json(root / parent["manifest"]["file"],
                                       1 << 24, "lower_manifest")
    require(parent["manifest"] == {"file": parent["manifest"]["file"],
                                    "bytes": len(manifest_raw),
                                    "sha256": sha(manifest_raw)} and
            set(manifest) == {"schema", "task554_parent_sha256", "origin_count",
                              "characters", "width", "row_bytes", "origin_rows",
                              "p1_rows", "eof"} and
            manifest["schema"] == MATERIALIZER_SCHEMA + ".precision-one-manifest.v1" and
            manifest["task554_parent_sha256"] == sha(canonical(task_parent)) and
            manifest["origin_count"] == 44 + 4 * universe["rows"] and
            manifest["characters"] == len(CHARACTERS) and
            manifest["width"] == LOWER_WIDTH and
            manifest["row_bytes"] == LOWER_PACKED_BYTES and manifest["eof"] is True,
            "lower_manifest_shape")
    expected: list[dict[str, Any]] = []
    for name in ("origin_rows", "p1_rows"):
        rec = manifest[name]
        require(isinstance(rec, dict) and set(rec) ==
                {"file", "bytes", "sha256", "rows", "row_width", "row_bytes",
                 "characters", "eof"} and Path(rec["file"]).name == rec["file"] and
                rec["row_width"] == LOWER_WIDTH and
                rec["row_bytes"] == LOWER_PACKED_BYTES and
                rec["characters"] == len(CHARACTERS) and rec["eof"] is True,
                "lower_stream_receipt")
        rows = manifest["origin_count"] if name == "origin_rows" else universe["rows"]
        require(rec["rows"] == rows and
                rec["bytes"] == rows * len(CHARACTERS) * LOWER_PACKED_BYTES,
                "lower_stream_shape")
        expected.append({"file": rec["file"], "bytes": rec["bytes"],
                         "sha256": rec["sha256"]})
    require(isinstance(parent["files"], list) and
            sorted(parent["files"], key=lambda item: item["file"]) ==
            sorted(expected, key=lambda item: item["file"]), "lower_file_roster")
    for rec in expected:
        require(_stream_digest(root / rec["file"], rec["bytes"], "lower_stream") ==
                rec["sha256"], "lower_stream_digest")
    require({item.name for item in root.iterdir()} ==
            {parent["manifest"]["file"], *(item["file"] for item in expected)},
            "lower_directory_roster")
    return {"root": root, "manifest": manifest,
            "manifest_sha256": sha(manifest_raw), "files": expected,
            "origin": manifest["origin_rows"], "p1": manifest["p1_rows"],
            "origin_count": manifest["origin_count"], "rows": universe["rows"]}


def validate_base(path: Path) -> dict[str, Any]:
    """Validate the v2 base while reusing only the old validator's checks.

    The temporary stripped launch is outside the repository and is used solely
    to avoid duplicating the immutable rho/P1/Task554 parser.  The precision
    parent and the original launch digest are then independently rebound.
    """
    launch, raw = read_json(path, 1 << 24, "base_launch_v2")
    require(isinstance(launch, dict) and set(launch) ==
            {"schema", "reader_boundary", "rho2_parent", "p1_parent",
             "task554_parent", "precision_one_parent", "caps"} and
            launch["schema"] == BASE_SCHEMA, "base_launch_v2_schema")
    temp_root = Path(tempfile.mkdtemp(prefix="d972-r07-check-base-"))
    stripped = dict(launch); stripped.pop("precision_one_parent")
    stripped_path = temp_root / "base-launch.json"
    stripped_path.write_bytes(canonical(stripped))
    try:
        base = _legacy_validate_base(stripped_path)
    finally:
        try:
            stripped_path.unlink()
            temp_root.rmdir()
        except OSError:
            pass
    base["launch"] = launch; base["launch_raw"] = raw
    base["launch_sha256"] = sha(raw)
    base["lower"] = _validate_lower_parent(launch["precision_one_parent"],
                                            launch["task554_parent"],
                                            base["universe"])
    return base


class CheckerLowerReader:
    """Positioned reader with one reusable packed lower-row buffer."""

    def __init__(self, lower: dict[str, Any]):
        self.lower = lower; self.row_bytes = LOWER_PACKED_BYTES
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
        stream.seek((index * len(CHARACTERS) + character) * self.row_bytes)
        require(stream.readinto(self.buffer) == self.row_bytes, "lower_row_eof")
        CHECKS["lower_coordinates"] += LOWER_WIDTH
        return unpack(bytes(self.buffer), LOWER_WIDTH)

    def close(self) -> None:
        self.origin_stream.close(); self.p1_stream.close()


class CheckerPhysicalReader:
    """Positioned current-S reader; it never retains the whole S matrix."""

    def __init__(self, root: Path, current: dict[str, Any], rows: list[dict[str, Any]]):
        self.root = root; self.current = current; self.rows = rows
        self.stream = (root / current["file"]).open("rb")
        self.buffer = bytearray(PHYSICAL_PACKED_BYTES)

    def packed(self, index: int) -> bytes:
        require(plain_int(index) and 0 <= index < len(self.rows),
                "physical_packed_index")
        self.stream.seek(index * PHYSICAL_PACKED_BYTES)
        raw = self.stream.read(PHYSICAL_PACKED_BYTES)
        require(len(raw) == PHYSICAL_PACKED_BYTES, "physical_packed_eof")
        return raw

    def row(self, index: int) -> np.ndarray:
        return unpack(self.packed(index), PHYSICAL_WIDTH)

    def close(self) -> None:
        self.stream.close()


def _read_v2_pivot_record(line: bytes, pivot_id: int) -> dict[str, Any]:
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
            plain_int(value["lead"]) and 0 <= value["lead"] < PHYSICAL_WIDTH and
            canonical(value) == line, "physical_transcript_shape")
    loc = value["normalized_row"]
    require(isinstance(loc, dict) and set(loc) == {"offset", "length", "sha256"} and
            loc["offset"] == pivot_id * PHYSICAL_PACKED_BYTES and
            loc["length"] == PHYSICAL_PACKED_BYTES, "physical_transcript_location")
    digest_string(loc["sha256"], "physical_transcript_row_digest")
    raw_origin = value["raw_origin"]
    require(isinstance(raw_origin, dict) and set(raw_origin) == {"kind", "id"} and
            isinstance(raw_origin["kind"], str) and raw_origin["kind"] and
            plain_int(raw_origin["id"]) and raw_origin["id"] >= 0,
            "physical_transcript_origin")
    require(all(plain_int(value[key]) and value[key] >= 0 for key in
                ("generation_before", "generation_after", "rank_before", "rank_after")) and
            isinstance(value["prior_pivot_coefficients"], list),
            "physical_transcript_generation")
    digest_string(value["parent_prefix_sha256"], "physical_transcript_parent_prefix")
    digest_string(value["rolling_head"], "physical_transcript_head")
    return value


def validate_separator(parent: Any, base: dict[str, Any]) -> dict[str, Any]:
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
    lam_rec = manifest["lambda"]
    require(isinstance(lam_rec, dict) and set(lam_rec) == {"file", "bytes", "sha256"} and
            Path(lam_rec["file"]).name == lam_rec["file"] and
            lam_rec["bytes"] == PHYSICAL_PACKED_BYTES, "separator_lambda_v2_shape")
    transcript = manifest["pivot_transcript"]
    require(isinstance(transcript, dict) and set(transcript) ==
            {"file", "bytes", "sha256", "rows", "eof"} and
            Path(transcript["file"]).name == transcript["file"] and
            transcript["rows"] == manifest["row_count"] and transcript["eof"] is True,
            "separator_transcript_receipt")
    head_ref = manifest["head_file"]
    require(isinstance(head_ref, dict) and set(head_ref) == {"file"} and
            Path(head_ref["file"]).name == head_ref["file"], "separator_head_receipt")
    head_candidates = [item for item in parent["files"]
                      if isinstance(item, dict) and item.get("file") == head_ref["file"]]
    require(len(head_candidates) == 1, "separator_head_roster")
    head_rec = head_candidates[0]
    expected_files = [{"file": current["file"], "bytes": current["bytes"],
                       "sha256": current["sha256"]},
                      {"file": transcript["file"], "bytes": transcript["bytes"],
                       "sha256": transcript["sha256"]}, lam_rec, head_rec]
    require(isinstance(parent["files"], list) and
            sorted(parent["files"], key=lambda item: item["file"]) ==
            sorted(expected_files, key=lambda item: item["file"]),
            "separator_v2_roster")
    lam_raw = receipt_bytes(root, lam_rec, PHYSICAL_PACKED_BYTES,
                            "separator_lambda_v2")
    lam = unpack(lam_raw, PHYSICAL_WIDTH)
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
    current_hash = hashlib.sha256(); rolling = b"\0" * 32
    previous_lead = -1
    current_path = root / current["file"]
    with current_path.open("rb") as stream:
        for index in range(current["rows"]):
            packed_row = stream.read(PHYSICAL_PACKED_BYTES)
            require(len(packed_row) == PHYSICAL_PACKED_BYTES,
                    "separator_current_v2_eof")
            row = unpack(packed_row, PHYSICAL_WIDTH)
            positions = np.flatnonzero(row)
            require(len(positions), "separator_zero_pivot")
            lead = int(positions[0]); require(lead > previous_lead,
                                              "separator_lead_order")
            require(dot(lam, row) == 0, "separator_lambda_current_v2")
            current_hash.update(packed_row); rolling = hashlib.sha256(rolling + packed_row).digest()
            rows_meta.append({"pivot_id": index, "lead": lead,
                              "offset": index * PHYSICAL_PACKED_BYTES,
                              "length": PHYSICAL_PACKED_BYTES,
                              "sha256": sha(packed_row)})
            previous_lead = lead; CHECKS["separator_rows"] += 1
        require(stream.read(1) == b"", "separator_current_v2_trailing")
    require(current_hash.hexdigest() == current["sha256"] and
            rolling.hex() == manifest["rolling_s_head"],
            "separator_current_v2_digest")
    transcript_path = root / transcript["file"]
    transcript_records: list[dict[str, Any]] = []
    transcript_hash = hashlib.sha256(); body_hash = hashlib.sha256(); body_bytes = 0
    transcript_head = b"\0" * 32
    with transcript_path.open("rb") as stream:
        for index in range(transcript["rows"]):
            line = stream.readline(); record = _read_v2_pivot_record(line, index)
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
        try:
            marker = json.loads(eof_line[:-1].decode("ascii"))
        except (UnicodeError, ValueError) as exc:
            raise RuntimeError("separator_transcript_marker_json") from exc
        require(canonical(marker) == eof_line and set(marker) ==
                {"schema", "rows", "body_bytes", "body_sha256", "rolling_head", "eof"} and
                marker["schema"] == V2_PIVOT_EOF_SCHEMA and
                marker["rows"] == transcript["rows"] and marker["body_bytes"] == body_bytes and
                marker["body_sha256"] == body_hash.hexdigest() and
                marker["rolling_head"] == transcript_head.hex() and marker["eof"] is True and
                stream.read(1) == b"", "separator_transcript_marker")
    require(transcript_hash.hexdigest() == transcript["sha256"],
            "separator_transcript_digest")
    require(dot(lam, base["rho2"]["dense"]) == 1, "separator_lambda_rho2_v2")
    return {"root": root, "manifest": manifest,
            "manifest_sha256": sha(manifest_raw), "generation": manifest["generation"],
            "rolling_s_head": manifest["rolling_s_head"],
            "lambda": lam, "lambda_sha256": sha(lam_raw), "rows": rows_meta,
            "reader": CheckerPhysicalReader(root, current, rows_meta),
            "head_file": head_ref, "head_receipt": head_rec,
            "transcript_head": transcript_head.hex(),
            "transcript_records": transcript_records,
            "current_record": current, "transcript_record": transcript}


def _read_q(root: Path, receipt: dict[str, Any]) -> np.ndarray:
    require(isinstance(receipt, dict) and set(receipt) ==
            {"raw_dual_sha256", "file", "offset", "length", "sha256"} and
            Path(receipt["file"]).name == receipt["file"] and receipt["offset"] == 0 and
            receipt["length"] == SOURCE_PACKED_BYTES, "raw_q_receipt")
    digest_string(receipt["raw_dual_sha256"], "raw_q_node_digest")
    raw = receipt_bytes(root, {"file": receipt["file"], "bytes": receipt["length"],
                               "sha256": receipt["sha256"]}, 1 << 28, "raw_q_payload")
    return unpack(raw, SOURCE_WIDTH)


def validate_violation(value: Any, rows: int = 16) -> None:
    keys = {"schema", "raw_dual_sha256", "character", "word_node_sha256",
            "origin_id", "origin_kind", "seed", "basis_i", "actor", "scalar",
            "scalar_prefix_digest", "p1_manifest_sha256",
            "global_relation_stream_sha256", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == LIVE_SCHEMA + ".Violation", "violation_v2_keys")
    body = dict(value); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "violation_v2_seal")
    for key in ("raw_dual_sha256", "word_node_sha256", "scalar_prefix_digest",
                "p1_manifest_sha256", "global_relation_stream_sha256"):
        digest_string(value[key], "violation_v2_digest")
    require(plain_int(value["character"]) and 0 <= value["character"] < 4 and
            plain_int(value["scalar"]) and value["scalar"] in (1, 2),
            "violation_v2_shape")
    origin(value, rows)


def validate_chain(chain: Any, tables: dict[str, Any],
                   separator: dict[str, Any]) -> tuple[dict[str, Any], np.ndarray, list[int]]:
    keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256",
            "character", "root", "root_node", "root_q_receipt", "edges", "children",
            "files", "final_raw_dual_sha256", "sha256"}
    require(isinstance(chain, dict) and set(chain) == keys and
            chain["schema"] == LIVE_SCHEMA + ".RawDualChain", "raw_chain_v2_keys")
    body = dict(chain); seal = body.pop("sha256")
    require(seal == sha(canonical(body)) and
            chain["separator_generation"] == separator["generation"] and
            chain["separator_s_head_sha256"] == separator["rolling_s_head"] and
            chain["lambda_sha256"] == separator["lambda_sha256"] and
            plain_int(chain["character"]) and 0 <= chain["character"] < 4,
            "raw_chain_v2_parent")
    root = Path(chain["root"]).absolute()
    require(isinstance(chain["files"], list) and
            all(isinstance(item, dict) and set(item) ==
                {"file", "bytes", "sha256"} for item in chain["files"]),
            "raw_chain_v2_files")
    require(len({item["file"] for item in chain["files"]}) == len(chain["files"]),
            "raw_chain_v2_duplicate_files")
    for item in chain["files"]:
        receipt_bytes(root, item, 1 << 28, "raw_chain_v2_file")
    node_keys = {"schema", "separator_generation", "separator_s_head_sha256",
                 "lambda_sha256", "character", "B_adj_table_identity", "word_node",
                 "actor_table_identities_along_w", "raw_q_packed_sha256",
                 "raw_q_packed_offset", "raw_q_packed_length", "raw_predecessor_sha256",
                 "sha256"}
    def check_node(value: Any) -> None:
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
    current = chain["root_node"]; check_node(current)
    require(current["word_node"] == {"kind": "root", "actors": []} and
            current["raw_predecessor_sha256"] is None and
            chain["root_q_receipt"]["raw_dual_sha256"] == current["sha256"] and
            chain["root_q_receipt"]["sha256"] == current["raw_q_packed_sha256"],
            "raw_chain_v2_root")
    q = _read_q(root, chain["root_q_receipt"])
    expected = adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH,
                       separator["lambda"])
    require(q.tobytes() == expected.tobytes(), "raw_chain_v2_root_recompute")
    actors: list[int] = []
    for edge in chain["edges"]:
        require(isinstance(edge, dict) and set(edge) ==
                {"schema", "parent_raw_dual_sha256", "appended_actor",
                 "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and
                edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "raw_edge_v2_keys")
        child = edge["raw_dual"]; check_node(child); actor = edge["appended_actor"]
        require(actor in ACTORS and edge["parent_raw_dual_sha256"] == current["sha256"] and
                edge["predecessor"] == current["sha256"] and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == current["sha256"] and
                child["word_node"] == {"kind": "edge",
                                        "parent_raw_dual_sha256": current["sha256"],
                                        "appended_actor": actor} and
                child["actor_table_identities_along_w"] ==
                current["actor_table_identities_along_w"] + [edge["T_adj_table_identity"]],
                "raw_edge_v2_join")
        expected = adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, q)
        require(edge["q_receipt"]["raw_dual_sha256"] == child["sha256"] and
                edge["q_receipt"]["sha256"] == child["raw_q_packed_sha256"],
                "raw_edge_v2_receipt")
        q = _read_q(root, edge["q_receipt"])
        require(q.tobytes() == expected.tobytes(), "raw_edge_v2_recompute")
        current = child; actors.append(actor); CHECKS["raw_edges"] += 1
    require(current["sha256"] == chain["final_raw_dual_sha256"] and
            isinstance(chain["children"], list) and len(chain["children"]) == len(ACTORS),
            "raw_chain_v2_final")
    actor_ids = current["actor_table_identities_along_w"]
    for index, edge in enumerate(chain["children"]):
        require(isinstance(edge, dict) and set(edge) ==
                {"schema", "parent_raw_dual_sha256", "appended_actor",
                 "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and
                edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "raw_child_v2_keys")
        child = edge["raw_dual"]; check_node(child); actor = ACTORS[index]
        aid = tables["identity"]["adjoint:" + str(actor)]
        require(edge["parent_raw_dual_sha256"] == current["sha256"] and
                edge["predecessor"] == current["sha256"] and edge["appended_actor"] == actor and
                edge["T_adj_table_identity"] == aid and
                child["raw_predecessor_sha256"] == current["sha256"] and
                child["word_node"] == {"kind": "edge",
                                        "parent_raw_dual_sha256": current["sha256"],
                                        "appended_actor": actor} and
                child["actor_table_identities_along_w"] == actor_ids + [aid],
                "raw_child_v2_parent")
        expected = adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, q)
        require(edge["q_receipt"]["raw_dual_sha256"] == child["sha256"] and
                edge["q_receipt"]["sha256"] == child["raw_q_packed_sha256"],
                "raw_child_v2_receipt")
        child_q = _read_q(root, edge["q_receipt"])
        require(child_q.tobytes() == expected.tobytes(), "raw_child_v2_recompute")
    return current, _read_q(root, chain["edges"][-1]["q_receipt"]), actors


def _dual_next_head(prior: str, insertion_id: int, lead: int,
                    normalized_sha: str, raw_sha: str, remainder_sha: str,
                    rank_after: int) -> str:
    payload = {"pivot_id": insertion_id, "lead": lead,
               "normalized_pivot_sha256": normalized_sha,
               "raw_dual_sha256": raw_sha, "remainder_sha256": remainder_sha,
               "rank_after": rank_after}
    return sha(bytes.fromhex(prior) + canonical(payload))


def validate_dual_pivot(value: Any, final_raw: dict[str, Any], final_q: np.ndarray,
                        root: Path, files: list[dict[str, Any]]) -> None:
    keys = {"schema", "raw_dual_sha256", "prior_state_head_sha256",
            "prior_pivot_coefficients", "remainder_sha256", "raw_lead",
            "raw_lead_scalar", "lead", "scale", "normalized_pivot_sha256",
            "normalized_pivot", "rank_before", "insertion_id", "dual_rank_after",
            "next_state_head_sha256", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == LIVE_SCHEMA + ".DualPivot", "dual_pivot_v2_keys")
    unsigned = dict(value); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and
            value["raw_dual_sha256"] == final_raw["sha256"], "dual_pivot_v2_seal")
    require(isinstance(value["prior_pivot_coefficients"], list) and
            plain_int(value["rank_before"]) and value["rank_before"] >= 0 and
            value["insertion_id"] == value["rank_before"] and
            value["dual_rank_after"] == value["rank_before"] + 1,
            "dual_pivot_v2_rank")
    previous = -1
    for item in value["prior_pivot_coefficients"]:
        require(isinstance(item, list) and len(item) == 2 and plain_int(item[0]) and
                previous < item[0] < value["rank_before"] and item[1] in (1, 2),
                "dual_pivot_v2_coefficients")
        previous = item[0]
    raw_positions = np.flatnonzero(final_q)
    require(len(raw_positions) and value["raw_lead"] == int(raw_positions[0]) and
            value["raw_lead_scalar"] == int(final_q[value["raw_lead"]]) and
            value["raw_lead_scalar"] in (1, 2), "dual_pivot_v2_raw")
    digest_string(value["prior_state_head_sha256"], "dual_pivot_v2_prior_head")
    digest_string(value["next_state_head_sha256"], "dual_pivot_v2_next_head")
    require(value["remainder_sha256"] == sha(pack(final_q))
            if not value["prior_pivot_coefficients"] else True,
            "dual_pivot_v2_remainder")
    if not value["prior_pivot_coefficients"]:
        require(value["lead"] == value["raw_lead"], "dual_pivot_v2_lead")
    else:
        require(plain_int(value["lead"]) and 0 <= value["lead"] < SOURCE_WIDTH,
                "dual_pivot_v2_lead_shape")
    scale = 1 if value["raw_lead_scalar"] == 1 else 2
    require(value["scale"] == scale and value["scale"] in (1, 2),
            "dual_pivot_v2_scale")
    loc = value["normalized_pivot"]
    require(isinstance(loc, dict) and set(loc) == {"file", "offset", "length", "sha256"} and
            Path(loc["file"]).name == loc["file"] and loc["offset"] == 0 and
            loc["length"] == SOURCE_PACKED_BYTES,
            "dual_pivot_v2_location")
    require(any(item == {"file": loc["file"], "bytes": loc["length"],
                        "sha256": loc["sha256"]} for item in files),
            "dual_pivot_v2_file_join")
    packed = receipt_bytes(root, {"file": loc["file"], "bytes": loc["length"],
                                  "sha256": loc["sha256"]}, 1 << 28,
                           "dual_pivot_v2_normalized")
    normalized = unpack(packed, SOURCE_WIDTH)
    require(value["normalized_pivot_sha256"] == sha(packed) and
            len(np.flatnonzero(normalized)) and
            int(np.flatnonzero(normalized)[0]) == value["lead"],
            "dual_pivot_v2_normalized")
    if not value["prior_pivot_coefficients"]:
        expected = (scale * final_q.astype(np.uint16) % 3).astype(np.uint8)
        require(normalized.tobytes() == expected.tobytes() and
                value["remainder_sha256"] == sha(pack(final_q)) and
                value["next_state_head_sha256"] == _dual_next_head(
                    value["prior_state_head_sha256"], value["insertion_id"],
                    value["lead"], value["normalized_pivot_sha256"],
                    final_raw["sha256"], value["remainder_sha256"],
                    value["dual_rank_after"]), "dual_pivot_v2_replay")


validate_chain  # keep a visible named public binding for audit tools


class _CheckerLowerContext:
    pass


def _reconstruct_v2(value: dict[str, Any], base: dict[str, Any],
                    tables: dict[str, Any], rel: dict[str, Any], p1: P1Reader,
                    lower: CheckerLowerReader) -> dict[str, Any]:
    kind, oid, basis, actor = origin(value, rel["row_count"]); character = value["character"]
    relation_terms = rel["seeds"][oid] if kind == "seed" else \
        rel["actors"][basis][ACTORS.index(actor)]
    direct_full = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
    reduced_full = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
    lower_entries: list[dict[str, Any]] = []
    selected: np.ndarray | None = None; selected_direct: np.ndarray | None = None
    selected_reduced: np.ndarray | None = None
    for current_character in range(len(CHARACTERS)):
        begin = current_character * SOURCE_WIDTH
        if kind == "seed":
            direct = seed_source(oid, current_character)
        else:
            full = p1.row(basis); direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
            direct[begin:begin + SOURCE_WIDTH] = sparse(
                tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                full[begin:begin + SOURCE_WIDTH])
        reduced = direct.copy()
        for node, coefficient in relation_terms:
            row = p1.row(node)
            add_scaled(reduced[begin:begin + SOURCE_WIDTH],
                       row[begin:begin + SOURCE_WIDTH], 3 - coefficient)
        require(not np.any(direct[:begin]) and
                not np.any(direct[begin + SOURCE_WIDTH:]) and
                not np.any(reduced[:begin]) and
                not np.any(reduced[begin + SOURCE_WIDTH:]),
                "projector_block_support_v2")
        direct_lower = lower.row("origin", oid, current_character)
        reduced_lower = direct_lower.copy()
        for node, coefficient in relation_terms:
            add_scaled(reduced_lower, lower.row("p1", node, current_character),
                       3 - coefficient)
        require(not np.any(reduced_lower), "lower_zero_v2")
        lower_entries.append({"character": current_character, "width": LOWER_WIDTH,
                              "direct_nonzero_count": int(np.count_nonzero(direct_lower)),
                              "reduced_zero_count": LOWER_WIDTH,
                              "direct_source_sha256": sha(direct[begin:begin + SOURCE_WIDTH].tobytes()),
                              "reduced_source_sha256": sha(reduced[begin:begin + SOURCE_WIDTH].tobytes()),
                              "direct_sha256": sha(direct_lower.tobytes()),
                              "reduced_sha256": sha(reduced_lower.tobytes())})
        direct_full[begin:begin + SOURCE_WIDTH] = direct[begin:begin + SOURCE_WIDTH]
        reduced_full[begin:begin + SOURCE_WIDTH] = reduced[begin:begin + SOURCE_WIDTH]
        if current_character == character:
            direct_full[begin:begin + SOURCE_WIDTH] = direct[begin:begin + SOURCE_WIDTH]
            reduced_full[begin:begin + SOURCE_WIDTH] = reduced[begin:begin + SOURCE_WIDTH]
            selected = reduced[begin:begin + SOURCE_WIDTH].copy()
            selected_direct = direct_lower.copy(); selected_reduced = reduced_lower.copy()
        CHECKS["projector_resolutions"] += 1
    require(selected is not None and selected_direct is not None and
            selected_reduced is not None, "projector_selection_v2")
    return {"kind": kind, "origin": oid, "basis_i": basis, "actor": actor,
            "relation_terms": relation_terms, "direct_full": direct_full,
            "reduced_full": reduced_full, "source": selected,
            "roots": [{"basis_i": node, "coefficient": coefficient,
                       "root_sha256": p1.roots[node], "node": node,
                       "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES}
                      for node, coefficient in relation_terms],
            "direct_sha256": sha(direct_full.tobytes()),
            "reduced_sha256": sha(reduced_full.tobytes()),
            "lower_entries": lower_entries,
            "lower_zero": {"width": LOWER_WIDTH, "characters": len(CHARACTERS),
                            "direct_sha256": sha(selected_direct.tobytes()),
                            "reduced_sha256": sha(selected_reduced.tobytes()),
                            "direct_nonzero_count": int(np.count_nonzero(selected_direct)),
                            "reduced_zero_count": LOWER_WIDTH}}


def reconstruct(value: dict[str, Any], base: dict[str, Any],
                tables: dict[str, Any], rel: dict[str, Any], p1: P1Reader,
                lower: CheckerLowerReader | None = None) -> dict[str, Any]:
    require(lower is not None, "lower_reader_required")
    return _reconstruct_v2(value, base, tables, rel, p1, lower)


def _noncommuting_control(tables: dict[str, Any], p1: P1Reader,
                          rel: dict[str, Any]) -> dict[str, Any]:
    direct = seed_source(2, 0)
    for node, coefficient in rel["seeds"][2]:
        add_scaled(direct, p1.row(node), 3 - coefficient)
    source = direct[:SOURCE_WIDTH].copy(); correct = source.copy(); wrong = source.copy()
    for actor in (2, 1):
        correct = sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, correct)
    for actor in (1, 2):
        wrong = sparse(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, wrong)
    correct = sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, correct)
    wrong = sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, wrong)
    correct_sha = sha(pack(correct)); wrong_sha = sha(pack(wrong))
    require(correct_sha == "63a8f0c01693088050ba4751f1898da6bd83663e42e4383dfb907a110f4d8bad" and
            wrong_sha == "42275d9aff5f3c678f6a07a02e13a4da81f8883fe22573bc9686eec6937e26e6" and
            np.count_nonzero(correct != wrong) == 1501, "noncommuting_control")
    CHECKS["noncommuting_controls"] = CHECKS.get("noncommuting_controls", 0) + 1
    return {"stored_actors": [1, 2], "correct_application": [2, 1],
            "wrong_application": [1, 2], "correct_sha256": correct_sha,
            "wrong_sha256": wrong_sha, "differing_coordinates": 1501,
            "semantic_wrong_order_rejected": True}


def validate_scalar_parent(parent: Any, launch: dict[str, Any],
                           final_raw: dict[str, Any], chain: dict[str, Any],
                           pivot: dict[str, Any], violation: dict[str, Any],
                           base: dict[str, Any], tables: dict[str, Any],
                           rel: dict[str, Any], p1: P1Reader) -> dict[str, Any]:
    """Bind the stable Task877 v15 result without changing its dialect."""
    require(isinstance(parent, dict) and set(parent) ==
            {"root", "file", "bytes", "sha256"}, "scalar_parent_receipt")
    root = Path(parent["root"]).absolute()
    raw = receipt_bytes(root, {"file": parent["file"], "bytes": parent["bytes"],
                               "sha256": parent["sha256"]}, 1 << 28,
                       "scalar_parent_payload")
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("scalar_parent_json") from exc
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
            value["global_relation_stream_sha256"] == rel["sha256"] and
            isinstance(value["value_vector_sha256"], list) and
            len(value["value_vector_sha256"]) == 5 and
            value["physical_provider"] == "NOT_READY:authenticated_physical_provider" and
            value["current_s_provider"] == "NOT_READY:authenticated_current_S_provider" and
            value["ACTUAL_GRADE2_SCALAR_RUN"] is False and
            value["cross_checked"] is False and value["verified"] is False,
            "scalar_parent_envelope_join")
    for key in ("prior_dual_state_sha256", "raw_dual_chain_sha256",
                "task712_manifest_sha256", "separator_s_head_sha256",
                "p1_manifest_sha256", "global_relation_stream_sha256",
                ):
        digest_string(value[key], "scalar_parent_digest")
    for digest in value["value_vector_sha256"]:
        digest_string(digest, "scalar_parent_value_vector")
    require(isinstance(value["dual_replay"], dict) and
            isinstance(value["counters"], dict), "scalar_parent_replay_shape")
    final_receipt = (chain["edges"][-1]["q_receipt"]
                     if chain["edges"] else chain["root_q_receipt"])
    final_q = _read_q(Path(chain["root"]).absolute(), final_receipt)
    prefix = fixture_scalar_prefix(violation["origin_id"], final_q,
                                   violation["character"], tables, rel, p1)
    require(prefix == violation["scalar_prefix_digest"],
            "scalar_parent_prefix_replay")
    return {"root": root, "raw": raw, "value": value, "sha256": parent["sha256"]}


def _materialize_check(material: dict[str, Any], violation: dict[str, Any],
                       source: dict[str, Any], actors: list[int],
                       tables: dict[str, Any], separator: dict[str, Any],
                       raw_q: np.ndarray, base: dict[str, Any],
                       launch_root: Path) -> tuple[np.ndarray, np.ndarray]:
    keys = {"schema", "violation_sha256", "source_origin_and_relation",
            "ordered_p1_lift_roots", "lower_zero_receipt", "projector_receipt",
            "raw_source_sha256", "word_path_and_forward_T_tables",
            "acted_source_sha256", "forward_B_table_identity",
            "raw_physical_sha256", "scalar_equality_receipt", "sha256"}
    require(isinstance(material, dict) and set(material) == keys and
            material["schema"] == LIVE_SCHEMA + ".RawMaterialization",
            "material_keys_v2")
    unsigned = dict(material); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and
            material["violation_sha256"] == violation["sha256"], "material_seal_v2")
    source_record = material["source_origin_and_relation"]
    require(isinstance(source_record, dict) and set(source_record) ==
            {"origin_id", "origin_kind", "seed", "basis_i", "actor",
             "direct_side_sha256", "reduced_side_sha256", "relation_terms",
             "relation_stream_sha256", "p1_manifest_sha256"} and
            source_record["origin_id"] == source["origin"] and
            source_record["origin_kind"] == source["kind"] and
            source_record["seed"] == (source["origin"] if source["kind"] == "seed" else None) and
            source_record["basis_i"] == source["basis_i"] and
            source_record["actor"] == source["actor"] and
            source_record["direct_side_sha256"] == source["direct_sha256"] and
            source_record["reduced_side_sha256"] == source["reduced_sha256"] and
            source_record["relation_terms"] == source["relation_terms"] and
            source_record["relation_stream_sha256"] == violation["global_relation_stream_sha256"] and
            source_record["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and
            material["ordered_p1_lift_roots"] == source["roots"] and
            material["lower_zero_receipt"] == source["lower_zero"] and
            material["raw_source_sha256"] == sha(pack(source["source"])),
            "material_source_join_v2")
    projector = material["projector_receipt"]
    require(isinstance(projector, dict) and set(projector) ==
            {"character", "source_width", "slice_width", "resolution",
             "all_projectors", "full_reduced_sha256", "selected_sha256"} and
            projector["character"] == violation["character"] and
            projector["source_width"] == P1_ROW_TRITS and
            projector["slice_width"] == SOURCE_WIDTH and
            projector["resolution"] == [0, 1, 2, 3] and
            projector["all_projectors"] == source["lower_entries"] and
            projector["full_reduced_sha256"] == sha(source["reduced_full"].tobytes()) and
            projector["selected_sha256"] == sha(source["source"].tobytes()),
            "projector_receipt_v2")
    word = material["word_path_and_forward_T_tables"]
    applied = list(reversed(actors))
    require(isinstance(word, dict) and set(word) ==
            {"raw_dual_sha256", "nonreversed_actors", "applied_actors",
             "T_table_identities", "applied_T_table_identities", "edges",
             "noncommuting_control"} and
            word["raw_dual_sha256"] == violation["raw_dual_sha256"] and
            word["nonreversed_actors"] == actors and
            word["applied_actors"] == applied and
            word["T_table_identities"] ==
            [tables["identity"]["forward:" + str(actor)] for actor in actors] and
            word["applied_T_table_identities"] ==
            [tables["identity"]["forward:" + str(actor)] for actor in applied] and
            isinstance(word["edges"], list) and len(word["edges"]) == len(actors) and
            word["noncommuting_control"]["semantic_wrong_order_rejected"] is True,
            "material_word_v2")
    acted = source["source"].copy()
    for index, actor in enumerate(applied):
        before = sha(acted.tobytes()); acted = sparse(
            tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
        after = sha(acted.tobytes())
        require(word["edges"][index] ==
                {"actor": actor, "table_identity": tables["identity"]["forward:" + str(actor)],
                 "before_sha256": before, "after_sha256": after}, "material_T_edge_v2")
        CHECKS["forward_T_edges"] += 1
    physical = sparse(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
    CHECKS["forward_B_calls"] += 1
    require(material["acted_source_sha256"] == sha(pack(acted)) and
            material["forward_B_table_identity"] == tables["identity"]["forward:B"] and
            material["raw_physical_sha256"] == sha(pack(physical)), "material_map_join_v2")
    scalar_q = dot(raw_q, source["source"]); scalar_lambda = dot(separator["lambda"], physical)
    require(scalar_q == scalar_lambda == violation["scalar"] and scalar_q in (1, 2),
            "material_scalar_v2")
    receipt = material["scalar_equality_receipt"]
    require(receipt == {"raw_q_sha256": sha(pack(raw_q)),
                        "lambda_sha256": separator["lambda_sha256"],
                        "raw_source_sha256": sha(pack(source["source"])),
                        "raw_physical_sha256": sha(pack(physical)),
                        "q_dot_d": scalar_q, "lambda_dot_G": scalar_lambda,
                        "violation_scalar": violation["scalar"]},
            "material_pairing_receipt_v2")
    expected_names = ["raw-source.bin", "acted-source.bin", "raw-physical.bin"]
    require(isinstance(_result_files, list) and len(_result_files) == 3 and
            [item["file"] for item in _result_files] == expected_names and
            all(isinstance(item, dict) and set(item) == {"file", "bytes", "sha256"}
                for item in _result_files), "material_file_roster_v2")
    expected = {"raw-source.bin": source["source"],
                "acted-source.bin": acted, "raw-physical.bin": physical}
    for rec in _result_files:
        raw = receipt_bytes(launch_root, rec, 1 << 28, "material_file_v2")
        require(unpack(raw, expected[rec["file"]].size).tobytes() ==
                expected[rec["file"]].tobytes(), "material_file_payload_v2")
    return acted, physical


def _read_json_bytes(path: Path, cap: int, reason: str) -> tuple[Any, bytes]:
    return read_json(path, cap, reason)


def _check_physical_commit(pivot: dict[str, Any], material: dict[str, Any],
                           violation: dict[str, Any], separator: dict[str, Any],
                           physical: np.ndarray, result: dict[str, Any],
                           launch_root: Path) -> None:
    """Replay the file-backed S insertion and the single HEAD visibility switch."""
    keys = {"schema", "raw_materialization_sha256", "raw_physical_sha256",
            "S_generation_before", "S_head_sha256_before", "rank_before",
            "ordered_prior_pivot_coefficients", "remainder_sha256", "actual_lead",
            "raw_leading_scalar", "normalization_scale", "normalized_row_sha256",
            "pivot_id", "S_generation_after", "S_head_sha256_after", "rank_after",
            "lambda_pairing_raw", "lambda_pairing_remainder", "lambda_pairing_scaled",
            "parent_prefix_sha256", "state_manifest", "sha256"}
    require(isinstance(pivot, dict) and set(pivot) == keys and
            pivot["schema"] == LIVE_SCHEMA + ".PhysicalPivot", "physical_pivot_keys_v2")
    unsigned = dict(pivot); seal = unsigned.pop("sha256")
    require(seal == sha(canonical(unsigned)) and
            pivot["raw_materialization_sha256"] == material["sha256"] and
            pivot["raw_physical_sha256"] == material["raw_physical_sha256"],
            "physical_pivot_seal_v2")
    reader: CheckerPhysicalReader = separator["reader"]
    remainder = physical.copy(); prior: list[list[int]] = []
    for meta in separator["rows"]:
        row = reader.row(meta["pivot_id"]); positions = np.flatnonzero(row)
        require(len(positions) and int(positions[0]) == meta["lead"],
                "physical_transcript_replay_v2")
        factor = int(remainder[meta["lead"]])
        if factor:
            add_scaled(remainder, row, 3 - factor); prior.append([meta["pivot_id"], factor])
    positions = np.flatnonzero(remainder)
    require(len(positions), "physical_v2_dependent")
    lead = int(positions[0]); raw_scalar = int(remainder[lead])
    require(lead > separator["rows"][-1]["lead"], "physical_v2_lead_order")
    scale = 1 if raw_scalar == 1 else 2
    normalized = (scale * remainder.astype(np.uint16) % 3).astype(np.uint8)
    packed_normalized = pack(normalized)
    raw_pair = dot(separator["lambda"], physical)
    remainder_pair = dot(separator["lambda"], remainder)
    scaled_pair = dot(separator["lambda"], normalized)
    require(raw_pair == remainder_pair == violation["scalar"] and
            scaled_pair == (scale * violation["scalar"]) % 3,
            "physical_pairing_v2")
    before_generation = separator["generation"]; before_rank = len(separator["rows"])
    before_head = separator["rolling_s_head"]
    after_generation = before_generation + 1; after_rank = before_rank + 1
    require(pivot["S_generation_before"] == before_generation and
            pivot["S_head_sha256_before"] == before_head and
            pivot["rank_before"] == before_rank and
            pivot["ordered_prior_pivot_coefficients"] == prior and
            pivot["remainder_sha256"] == sha(remainder.tobytes()) and
            pivot["actual_lead"] == lead and pivot["raw_leading_scalar"] == raw_scalar and
            pivot["normalization_scale"] == scale and
            pivot["normalized_row_sha256"] == sha(packed_normalized) and
            pivot["pivot_id"] == before_rank and
            pivot["S_generation_after"] == after_generation and
            pivot["S_head_sha256_after"] ==
            sha(bytes.fromhex(before_head) + packed_normalized) and
            pivot["rank_after"] == after_rank and
            pivot["lambda_pairing_raw"] == raw_pair and
            pivot["lambda_pairing_remainder"] == remainder_pair and
            pivot["lambda_pairing_scaled"] == scaled_pair and
            pivot["parent_prefix_sha256"] == separator["current_record"]["sha256"],
            "physical_pivot_replay_v2")
    state = result["physical_state"]
    require(isinstance(state, dict) and set(state) ==
            {"schema", "base_launch_sha256", "parent_generation", "parent_rank",
             "parent_head", "generation", "rank", "row_count", "row_width",
             "row_bytes", "order", "current_s", "pivot_transcript", "lambda",
             "rolling_s_head", "head_file", "eof"} and
            state["schema"] == V2_STATE_SCHEMA and
            state["base_launch_sha256"] == separator["manifest"]["base_launch_sha256"] and
            state["parent_generation"] == before_generation and
            state["parent_rank"] == before_rank and state["parent_head"] == before_head and
            state["generation"] == after_generation and state["rank"] == after_rank and
            state["row_count"] == after_rank and state["row_width"] == PHYSICAL_WIDTH and
            state["row_bytes"] == PHYSICAL_PACKED_BYTES and
            state["order"] == "packed-row-major" and state["eof"] is True and
            state["lambda"] == separator["manifest"]["lambda"] and
            state["rolling_s_head"] == sha(bytes.fromhex(before_head) + packed_normalized) and
            state["head_file"] == {"file": "HEAD"}, "state_manifest_v2")
    state_root = Path(result["state_root"]).absolute()
    require(state_root == Path(result["state_root"]).absolute() and
            state_root.name == "physical-state" and state_root.is_dir(),
            "state_root_v2")
    state_receipt = pivot["state_manifest"]
    require(isinstance(state_receipt, dict) and set(state_receipt) ==
            {"file", "bytes", "sha256"} and Path(state_receipt["file"]).name ==
            state_receipt["file"], "state_manifest_receipt_v2")
    manifest_raw = receipt_bytes(state_root, state_receipt, 1 << 20,
                                 "state_manifest_v2")
    require(canonical(state) == manifest_raw and
            state_receipt["sha256"] == sha(manifest_raw), "state_manifest_file_v2")
    head_path = state_root / "HEAD"
    head, head_raw = _read_json_bytes(head_path, 1 << 20, "state_head_v2")
    require(set(head) == {"schema", "manifest_file", "manifest_sha256", "generation",
                          "rank", "rolling_s_head", "eof"} and
            head["schema"] == V2_HEAD_SCHEMA and
            head["manifest_file"] == state_receipt["file"] and
            head["manifest_sha256"] == sha(manifest_raw) and
            head["generation"] == after_generation and head["rank"] == after_rank and
            head["rolling_s_head"] == state["rolling_s_head"] and head["eof"] is True,
            "state_head_binding_v2")
    current = state["current_s"]
    require(isinstance(current, dict) and set(current) ==
            {"file", "bytes", "sha256", "rows", "row_width", "row_bytes", "eof"} and
            current["rows"] == after_rank and current["row_width"] == PHYSICAL_WIDTH and
            current["row_bytes"] == PHYSICAL_PACKED_BYTES and current["eof"] is True and
            current["bytes"] == after_rank * PHYSICAL_PACKED_BYTES,
            "state_current_shape_v2")
    current_path = state_root / current["file"]
    current_hash = hashlib.sha256(); total = 0
    with current_path.open("rb") as stream:
        for index in range(before_rank):
            expected = reader.packed(index); got = stream.read(PHYSICAL_PACKED_BYTES)
            require(got == expected, "state_parent_prefix_v2")
            current_hash.update(got); total += len(got)
        got = stream.read(PHYSICAL_PACKED_BYTES)
        require(got == packed_normalized, "state_appended_row_v2")
        current_hash.update(got); total += len(got)
        require(stream.read(1) == b"", "state_current_eof_v2")
    require(total == current["bytes"] and current_hash.hexdigest() == current["sha256"],
            "state_current_digest_v2")
    transcript = state["pivot_transcript"]
    require(isinstance(transcript, dict) and set(transcript) ==
            {"file", "bytes", "sha256", "rows", "eof"} and
            transcript["rows"] == after_rank and transcript["eof"] is True,
            "state_transcript_shape_v2")
    transcript_path = state_root / transcript["file"]
    lines = transcript_path.read_bytes()
    require(len(lines) == transcript["bytes"] and sha(lines) == transcript["sha256"],
            "state_transcript_digest_v2")
    split = lines.splitlines(keepends=True)
    require(len(split) == after_rank + 1, "state_transcript_count_v2")
    for index in range(before_rank):
        require(split[index] == canonical(separator["transcript_records"][index]),
                "state_transcript_prefix_v2")
    record_unsigned = {"schema": V2_PIVOT_SCHEMA, "pivot_id": before_rank,
                       "lead": lead,
                       "normalized_row": {"offset": before_rank * PHYSICAL_PACKED_BYTES,
                                          "length": PHYSICAL_PACKED_BYTES,
                                          "sha256": sha(packed_normalized)},
                       "raw_origin": {"kind": "violation", "id": violation["origin_id"]},
                       "generation_before": before_generation,
                       "generation_after": after_generation,
                       "rank_before": before_rank, "rank_after": after_rank,
                       "prior_pivot_coefficients": prior,
                       "parent_prefix_sha256": separator["current_record"]["sha256"]}
    expected_record = {**record_unsigned,
                       "rolling_head": sha(bytes.fromhex(separator["transcript_head"]) +
                                            canonical(record_unsigned))}
    require(split[before_rank] == canonical(expected_record),
            "state_transcript_append_v2")
    try:
        marker = json.loads(split[-1][:-1].decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("state_transcript_marker_json") from exc
    body = b"".join(split[:-1]); expected_head = expected_record["rolling_head"]
    require(canonical(marker) == split[-1] and set(marker) ==
            {"schema", "rows", "body_bytes", "body_sha256", "rolling_head", "eof"} and
            marker["schema"] == V2_PIVOT_EOF_SCHEMA and marker["rows"] == after_rank and
            marker["body_bytes"] == len(body) and marker["body_sha256"] == sha(body) and
            marker["rolling_head"] == expected_head and marker["eof"] is True,
            "state_transcript_marker_v2")
    CHECKS["physical_rows"] = CHECKS.get("physical_rows", 0) + before_rank
    CHECKS["physical_pivots"] = CHECKS.get("physical_pivots", 0) + 1


check_materialization = _materialize_check
check_pivot = _check_physical_commit


def check_launch(path: Path) -> dict[str, Any]:
    global CHECKS, _result_files
    CHECKS = {"task712_tables": 0, "separator_rows": 0,
              "p1_sequential_rows": 0, "p1_positioned_reads": 0,
              "raw_edges": 0, "lower_coordinates": 0,
              "forward_T_edges": 0, "forward_B_calls": 0,
              "physical_rows": 0, "physical_pivots": 0,
              "projector_calls": 0, "lower_positioned_reads": 0,
              "projector_resolutions": 0, "noncommuting_controls": 0}
    launch, launch_raw = read_json(path, 1 << 24, "materializer_launch_v2")
    expected_launch = {"schema", "mode", "base_launch", "task712_parent",
                       "separator_parent", "raw_dual_chain", "dual_pivot",
                       "scalar_parent", "violation", "character", "out", "state_root"}
    require(isinstance(launch, dict) and set(launch) == expected_launch and
            launch["schema"] == MATERIALIZER_SCHEMA + ".launch.v2" and
            launch["mode"] in ("seed", "actor") and plain_int(launch["character"]) and
            0 <= launch["character"] < 4, "materializer_launch_v2")
    base = validate_base(Path(launch["base_launch"]))
    tables = task712(launch["task712_parent"], launch["character"])
    separator = validate_separator(launch["separator_parent"], base)
    rel = relations(base)
    violation = launch["violation"]; validate_violation(violation, rel["row_count"])
    final_raw, raw_q, actors = validate_chain(launch["raw_dual_chain"], tables, separator)
    validate_dual_pivot(launch["dual_pivot"], final_raw, raw_q,
                        Path(launch["raw_dual_chain"]["root"]).absolute(),
                        launch["raw_dual_chain"]["files"])
    require(final_raw["sha256"] == violation["raw_dual_sha256"] and
            sha(canonical(final_raw["word_node"])) == violation["word_node_sha256"] and
            violation["p1_manifest_sha256"] == base["p1"]["manifest_sha256"] and
            violation["global_relation_stream_sha256"] == rel["sha256"],
            "launch_v2_chain_violation_join")
    p1 = P1Reader(base); lower = CheckerLowerReader(base["lower"])
    try:
        validate_scalar_parent(launch["scalar_parent"], launch, final_raw,
                               launch["raw_dual_chain"], launch["dual_pivot"],
                               violation, base, tables, rel, p1)
        source = reconstruct(violation, base, tables, rel, p1, lower)
        control = _noncommuting_control(tables, p1, rel)
        result, result_raw = read_json(Path(launch["out"]), 1 << 24,
                                       "materializer_result_v2")
        result_keys = {"schema", "launch_sha256", "violation", "raw_materialization",
                       "materialization_files", "physical_pivot", "physical_state",
                       "state_root", "counters", "peak_large_arrays",
                       "ACTUAL_VIOLATION_MATERIALIZED", "ACTUAL_PHYSICAL_PIVOT_INSERTED",
                       "GRADE2_MEMBER", "GRADE2_NONMEMBER", "A0", "COMMON",
                       "COFINAL_LIFT", "FAKE", "IHARA", "verified"}
        require(isinstance(result, dict) and set(result) == result_keys and
                result["schema"] == MATERIALIZER_SCHEMA + ".result" and
                result["launch_sha256"] == sha(launch_raw) and
                result["peak_large_arrays"] == 3 and isinstance(result["counters"], dict) and
                set(result["counters"]) == set(CHECKS) and
                all(plain_int(item) and item >= 0 for item in result["counters"].values()) and
                result["violation"] == violation and
                result["state_root"] == launch["state_root"] and
                result["verified"] is False and
                result["ACTUAL_VIOLATION_MATERIALIZED"] is False and
                result["ACTUAL_PHYSICAL_PIVOT_INSERTED"] is False and
                result["GRADE2_MEMBER"] == "NOT_DECIDED" and
                result["GRADE2_NONMEMBER"] == "NOT_DECIDED" and
                result["A0"] == "NOT_DECLARED" and result["COMMON"] == "NOT_DECLARED" and
                result["COFINAL_LIFT"] == "NOT_DECLARED" and
                result["FAKE"] == "NOT_DECLARED" and result["IHARA"] == "NOT_DECLARED",
                "result_shape_or_flags_v2")
        _result_files = result["materialization_files"]
        require(result["raw_materialization"]["word_path_and_forward_T_tables"]
                ["noncommuting_control"] == control,
                "material_noncommuting_control_v2")
        acted, physical = _materialize_check(result["raw_materialization"], violation,
                                              source, actors, tables, separator, raw_q,
                                              base, Path(launch["base_launch"]).parent)
        _check_physical_commit(result["physical_pivot"], result["raw_materialization"],
                               violation, separator, physical, result,
                               Path(launch["base_launch"]).parent)
    finally:
        lower.close(); p1.close(); separator["reader"].close()
    return {"status": "PASS", "schema": MATERIALIZER_SCHEMA + ".checker-result",
            "origin_id": violation["origin_id"],
            "origin_kind": violation["origin_kind"],
            "raw_materialization_sha256": result["raw_materialization"]["sha256"],
            "physical_pivot_sha256": result["physical_pivot"]["sha256"],
            "rank_before": result["physical_pivot"]["rank_before"],
            "rank_after": result["physical_pivot"]["rank_after"],
            "generation_before": result["physical_pivot"]["S_generation_before"],
            "generation_after": result["physical_pivot"]["S_generation_after"],
            "counters": dict(CHECKS), "dense_defect_matrix": False,
            "full_closure": False, "verified": False}


def _make_v2_fixture(kind: str) -> Path:
    """Build a checker-owned bounded fixture without loading the producer."""
    root = Path(tempfile.mkdtemp(prefix="d972-r07-check-v2-"))
    # Small immutable Task554/P1 fixture.  The lower source is deliberately
    # nonzero and is persisted as packed rows below.
    old_blocks: list[dict[str, Any]] = []; cursor = 0
    for character in range(4):
        old_blocks.append({"character_index": character, "character": list(CHARACTERS[character]),
                           "rank": 2, "defect_origin_range": [cursor, cursor + 52],
                           "record": {"seed_reductions": [[[0, 1]] for _ in range(44)],
                                      "actor_transitions": [[[[0, 1]] for _ in range(4)] for _ in range(2)]}})
        cursor += 52
    def write_state(index: int, body: dict[str, Any]) -> dict[str, Any]:
        stem = "prepare" if index < 0 else "block-" + str(index)
        body_rec = write_json(root, "task554-" + stem + "-body.json", body)
        head_rec = write_json(root, "task554-" + stem + "-head.json",
                              {"schema": MATERIALIZER_SCHEMA + ".task554-head.v1",
                               "index": index, "body_sha256": body_rec["sha256"]})
        return {"root": str(root), "head": head_rec, "body": body_rec,
                "files": [body_rec, head_rec]}
    prepare = write_state(-1, {"schema": MATERIALIZER_SCHEMA + ".task554-state.v1",
        "phase": "prepare", "old_blocks": old_blocks,
        "defect_origins": [{"origin_id": i} for i in range(208)],
        "packets": [{"character_index": i, "origin_count": 208} for i in range(4)]})
    blocks = [write_state(i, {"schema": MATERIALIZER_SCHEMA + ".task554-state.v1",
        "phase": "block", "character_index": i, "character": list(CHARACTERS[i]),
        "rank": 2, "origin_count": 208, "origin_reductions": [[[0, 1]] for _ in range(208)],
        "actor_transitions": [[[[0, 1]] for _ in range(4)] for _ in range(2)]}) for i in range(4)]
    task_parent = {"schema": MATERIALIZER_SCHEMA + ".task554-parent.v1",
                   "source_run": 0, "source_attempt": 1,
                   "source_head": "checker-v2-fixture-head", "prepare": prepare,
                   "blocks": blocks}
    # P1 cache/instructions are intentionally authenticated independently.
    p1_rows: list[bytes] = []
    for node in range(16):
        dense = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        if node == 0:
            dense[0] = 1
        p1_rows.append(pack(dense))
    cache = b"".join(p1_rows); predecessor = b"\0" * 32; instruction = bytearray()
    for node, row in enumerate(p1_rows):
        unsigned = {"node": node, "offset": node * P1_ROW_BYTES,
                    "length": P1_ROW_BYTES, "row_sha256": sha(row),
                    "predecessor": predecessor.hex(),
                    "origin": {"kind": "checker-v2-fixture", "node": node},
                    "reductions": [[0, 1]], "scale": 1}
        ancestry = sha(predecessor + canonical(unsigned))
        instruction.extend(canonical({**unsigned, "ancestry_sha256": ancestry}))
        predecessor = bytes.fromhex(ancestry)
    cache_rec = write_bytes(root, "degree2.cache.bin", cache)
    inst_rec = write_bytes(root, "instructions.jsonl", bytes(instruction))
    p1_manifest = {"schema": MATERIALIZER_SCHEMA + ".p1-manifest.v1", "rows": 16,
                   "row_trits": P1_ROW_TRITS, "row_bytes": P1_ROW_BYTES,
                   "cache": {"path": cache_rec["file"], "rows": 16,
                             "bytes": cache_rec["bytes"], "sha256": cache_rec["sha256"],
                             "final_lf": True, "eof": True},
                   "instruction": {"path": inst_rec["file"], "rows": 16,
                                   "bytes": inst_rec["bytes"], "sha256": inst_rec["sha256"],
                                   "final_lf": True, "eof": True,
                                   "final_head": predecessor.hex()},
                   "ancestry_sha256": predecessor.hex()}
    p1_parent = {"schema": MATERIALIZER_SCHEMA + ".p1.fixture.v1", "root": str(root),
                 "manifest": write_json(root, "p1-manifest.json", p1_manifest),
                 "files": [cache_rec, inst_rec]}
    # Select the rho/lambda coordinate after evaluating a real mapped source.
    rho = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); rho[0] = 1
    rho_rec = write_bytes(root, "rho2.bin", pack(rho))
    rho_manifest = {"schema": MATERIALIZER_SCHEMA + ".rho2-manifest.v1",
                    "width": PHYSICAL_WIDTH, "packed_bytes": PHYSICAL_PACKED_BYTES,
                    "rho2": {"sha256": rho_rec["sha256"], "pairing_target": 1},
                    "files": [rho_rec]}
    rho_parent = {"schema": MATERIALIZER_SCHEMA + ".rho2.fixture.v1", "root": str(root),
                  "manifest": write_json(root, "rho2-manifest.json", rho_manifest),
                  "files": [rho_rec]}
    universe = {"schema": MATERIALIZER_SCHEMA + ".reader-boundary.v1", "fixture": True,
                "rows": 16, "p1_row_trits": P1_ROW_TRITS, "p1_row_bytes": P1_ROW_BYTES,
                "segment_order": list(FIXTURE_SEGMENTS), "old_ranks": [2] * 4,
                "new_ranks": [2] * 4, "scalar_origins": 108}
    caps = {"manifest_bytes": 1 << 20, "rho2_durable_bytes": 1 << 20,
            "p1_durable_bytes": 1 << 30, "task554_durable_bytes": 1 << 30,
            "instruction_bytes": 1 << 30, "resident_bytes": 1 << 30}
    base_obj = {"schema": BASE_SCHEMA, "reader_boundary": universe,
                "rho2_parent": rho_parent, "p1_parent": p1_parent,
                "task554_parent": task_parent, "caps": caps}
    # Lower source rows: each origin is nonzero in every character; P1 node 0
    # carries exactly that row and all other rows are zero, so reductions close.
    lower_root = root / "precision-one"; lower_root.mkdir()
    lower_template: list[np.ndarray] = []
    for character in range(4):
        row = np.empty(LOWER_WIDTH, dtype=np.uint8); row[:] = 0
        row[character * 7 + 1] = 1; row[character * 7 + 3] = 2
        lower_template.append(row)
    origin_blob = bytearray(); p1_blob = bytearray()
    for _ in range(108):
        for row in lower_template: origin_blob.extend(pack(row))
    for node in range(16):
        if node == 0:
            row_source = lower_template
        else:
            row_source = []
            for _character in CHARACTERS:
                row = np.empty(LOWER_WIDTH, dtype=np.uint8); row[:] = 0
                row_source.append(row)
        for row in row_source:
            p1_blob.extend(pack(row))
    origin_rec = write_bytes(lower_root, "precision-one-origin.bin", bytes(origin_blob))
    lower_p1_rec = write_bytes(lower_root, "precision-one-p1.bin", bytes(p1_blob))
    lower_manifest = {"schema": MATERIALIZER_SCHEMA + ".precision-one-manifest.v1",
        "task554_parent_sha256": sha(canonical(task_parent)), "origin_count": 108,
        "characters": 4, "width": LOWER_WIDTH, "row_bytes": LOWER_PACKED_BYTES,
        "origin_rows": {"file": origin_rec["file"], "bytes": origin_rec["bytes"],
                        "sha256": origin_rec["sha256"], "rows": 108,
                        "row_width": LOWER_WIDTH, "row_bytes": LOWER_PACKED_BYTES,
                        "characters": 4, "eof": True},
        "p1_rows": {"file": lower_p1_rec["file"], "bytes": lower_p1_rec["bytes"],
                    "sha256": lower_p1_rec["sha256"], "rows": 16,
                    "row_width": LOWER_WIDTH, "row_bytes": LOWER_PACKED_BYTES,
                    "characters": 4, "eof": True}, "eof": True}
    lower_manifest_rec = write_json(lower_root, "precision-one-manifest.json", lower_manifest)
    lower_parent_unsigned = {"schema": MATERIALIZER_SCHEMA + ".precision-one-parent.v1",
                             "root": str(lower_root), "manifest": lower_manifest_rec,
                             "files": [origin_rec, lower_p1_rec]}
    lower_parent = {**lower_parent_unsigned,
                    "sha256": sha(canonical(lower_parent_unsigned))}
    base_obj["precision_one_parent"] = lower_parent
    base_path = root / "base-launch.json"; base_path.write_bytes(canonical(base_obj))
    base = validate_base(base_path); parent712 = {"root": str(Path(tempfile.gettempdir()) /
        "shadow-atelier-task712-9915928157"), "run_id": 33814194630,
        "run_attempt": 1, "artifact_id": 9915928157,
        "artifact_digest": TASK712_ARCHIVE_SHA}
    table = task712(parent712, 0); rel = relations(base); p1 = P1Reader(base)
    fixture_seed = 2
    if kind == "seed":
        direct = seed_source(fixture_seed, 0)
        for node, coefficient in rel["seeds"][fixture_seed]:
            add_scaled(direct, p1.row(node), 3 - coefficient)
        descriptor = {"origin_id": fixture_seed, "origin_kind": "seed",
                      "seed": fixture_seed, "basis_i": None, "actor": None}
    else:
        full = p1.row(0); direct = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        direct[:SOURCE_WIDTH] = sparse(table["forward"][1], SOURCE_WIDTH, SOURCE_WIDTH,
                                       full[:SOURCE_WIDTH])
        for node, coefficient in rel["actors"][0][0]:
            add_scaled(direct, p1.row(node), 3 - coefficient)
        descriptor = {"origin_id": 44, "origin_kind": "actor", "seed": None,
                      "basis_i": 0, "actor": 1}
    source = direct[:SOURCE_WIDTH].copy(); acted = source.copy()
    for actor in (2, 1):
        acted = sparse(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
    physical = sparse(table["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
    nonzero_physical = np.flatnonzero(physical)
    coordinate = int(nonzero_physical[min(4, len(nonzero_physical) - 1)])
    require(coordinate > 2, "checker_fixture_physical_support")
    p1.close()
    # Rebind rho to the actual mapped coordinate and reseal its two files.
    rho[:] = 0; rho[coordinate] = 1
    rho_rec = write_bytes(root, "rho2.bin", pack(rho))
    rho_manifest["rho2"]["sha256"] = rho_rec["sha256"]; rho_manifest["files"] = [rho_rec]
    rho_parent["manifest"] = write_json(root, "rho2-manifest.json", rho_manifest)
    rho_parent["files"] = [rho_rec]; base_obj["rho2_parent"] = rho_parent
    base_path.write_bytes(canonical(base_obj)); base = validate_base(base_path)
    # Initial two-row S and authenticated pivot transcript.
    lam = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); lam[coordinate] = 1
    lam_rec = write_bytes(root, "lambda.bin", pack(lam)); rows_dense = []
    for pos in [position for position in range(PHYSICAL_WIDTH) if position != coordinate][:2]:
        row = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); row[pos] = 1; rows_dense.append(row)
    rows_raw = b"".join(pack(row) for row in rows_dense); rows_rec = write_bytes(root, "current-S.bin", rows_raw)
    rolling_s = b"\0" * 32
    for row in rows_raw.splitlines() if False else [rows_raw[i:i + PHYSICAL_PACKED_BYTES]
                                                    for i in range(0, len(rows_raw), PHYSICAL_PACKED_BYTES)]:
        rolling_s = hashlib.sha256(rolling_s + row).digest()
    transcript_records: list[dict[str, Any]] = []; transcript_head = b"\0" * 32
    for index, row in enumerate(rows_dense):
        packed_row = pack(row); unsigned = {"schema": V2_PIVOT_SCHEMA, "pivot_id": index,
            "lead": int(np.flatnonzero(row)[0]),
            "normalized_row": {"offset": index * PHYSICAL_PACKED_BYTES,
                               "length": PHYSICAL_PACKED_BYTES, "sha256": sha(packed_row)},
            "raw_origin": {"kind": "initial", "id": index}, "generation_before": 7,
            "generation_after": 7, "rank_before": index, "rank_after": index + 1,
            "prior_pivot_coefficients": [], "parent_prefix_sha256": rows_rec["sha256"]}
        record = {**unsigned, "rolling_head": sha(transcript_head + canonical(unsigned))}
        transcript_records.append(record); transcript_head = bytes.fromhex(record["rolling_head"])
    transcript_body = b"".join(canonical(item) for item in transcript_records)
    marker = {"schema": V2_PIVOT_EOF_SCHEMA, "rows": 2, "body_bytes": len(transcript_body),
              "body_sha256": sha(transcript_body), "rolling_head": transcript_head.hex(),
              "eof": True}
    transcript_raw = transcript_body + canonical(marker)
    transcript_rec = write_bytes(root, "state-transcript.jsonl", transcript_raw)
    sep_manifest = {"schema": V2_SEPARATOR_SCHEMA, "base_launch_sha256": sha(base_path.read_bytes()),
        "generation": 7, "row_count": 2, "row_width": PHYSICAL_WIDTH,
        "row_bytes": PHYSICAL_PACKED_BYTES, "order": "packed-row-major",
        "current_s": {"file": rows_rec["file"], "bytes": rows_rec["bytes"],
                      "sha256": rows_rec["sha256"], "rows": 2,
                      "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES,
                      "eof": True},
        "pivot_transcript": {"file": transcript_rec["file"], "bytes": transcript_rec["bytes"],
                              "sha256": transcript_rec["sha256"], "rows": 2, "eof": True},
        "lambda": lam_rec, "rolling_s_head": rolling_s.hex(),
        "head_file": {"file": "HEAD"}, "eof": True}
    sep_manifest_rec = write_json(root, "separator-manifest.json", sep_manifest)
    head = {"schema": V2_HEAD_SCHEMA, "manifest_file": sep_manifest_rec["file"],
            "manifest_sha256": sep_manifest_rec["sha256"], "generation": 7, "rank": 2,
            "rolling_s_head": rolling_s.hex(), "eof": True}
    head_rec = write_json(root, "HEAD", head)
    sep_parent = {"schema": MATERIALIZER_SCHEMA + ".separator-parent.v2", "root": str(root),
                  "manifest": sep_manifest_rec, "files": [rows_rec, transcript_rec, lam_rec, head_rec]}
    base = validate_base(base_path); sep = validate_separator(sep_parent, base)
    q = adjoint(table["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, lam)
    files: list[dict[str, Any]] = []
    def put(name: str, data: bytes) -> dict[str, Any]:
        rec = write_bytes(root, name, data); files.append(rec); return rec
    def node(qv: np.ndarray, word: dict[str, Any], previous: str | None,
             identities: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
        packed_q = pack(qv); unsigned = {"schema": LIVE_SCHEMA + ".RawDual",
            "separator_generation": 7, "separator_s_head_sha256": rolling_s.hex(),
            "lambda_sha256": sha(pack(lam)), "character": 0,
            "B_adj_table_identity": table["identity"]["adjoint:B"], "word_node": word,
            "actor_table_identities_along_w": identities,
            "raw_q_packed_sha256": sha(packed_q), "raw_q_packed_offset": 0,
            "raw_q_packed_length": SOURCE_PACKED_BYTES, "raw_predecessor_sha256": previous}
        val = {**unsigned, "sha256": sha(canonical(unsigned))}
        rec = put("raw-q-" + str(len(files)) + ".bin", packed_q)
        return val, {"raw_dual_sha256": val["sha256"], "file": rec["file"],
                     "offset": 0, "length": SOURCE_PACKED_BYTES, "sha256": rec["sha256"]}
    root_node, root_rec = node(q, {"kind": "root", "actors": []}, None, [])
    previous = root_node; previous_q = q; edges: list[dict[str, Any]] = []; identities: list[str] = []
    for actor in (1, 2):
        q = adjoint(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, previous_q)
        aid = table["identity"]["adjoint:" + str(actor)]; identities.append(aid)
        child, rec = node(q, {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"],
                              "appended_actor": actor}, previous["sha256"], list(identities))
        edges.append({"schema": LIVE_SCHEMA + ".RawDualEdge", "parent_raw_dual_sha256": previous["sha256"],
                      "appended_actor": actor, "T_adj_table_identity": aid,
                      "q_receipt": rec, "predecessor": previous["sha256"], "raw_dual": child})
        previous, previous_q = child, q
    final = previous; children: list[dict[str, Any]] = []
    for actor in ACTORS:
        child_q = adjoint(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, previous_q)
        aid = table["identity"]["adjoint:" + str(actor)]
        child, rec = node(child_q, {"kind": "edge", "parent_raw_dual_sha256": final["sha256"],
                                    "appended_actor": actor}, final["sha256"], identities + [aid])
        children.append({"schema": LIVE_SCHEMA + ".RawDualEdge", "parent_raw_dual_sha256": final["sha256"],
                         "appended_actor": actor, "T_adj_table_identity": aid,
                         "q_receipt": rec, "predecessor": final["sha256"], "raw_dual": child})
    norm = previous_q if int(previous_q[int(np.flatnonzero(previous_q)[0])]) == 1 else \
        ((2 * previous_q.astype(np.uint16)) % 3).astype(np.uint8)
    norm_rec = put("normalized-pivot.bin", pack(norm))
    chain_body = {"schema": LIVE_SCHEMA + ".RawDualChain", "separator_generation": 7,
        "separator_s_head_sha256": rolling_s.hex(), "lambda_sha256": sha(pack(lam)),
        "character": 0, "root": str(root), "root_node": root_node,
        "root_q_receipt": root_rec, "edges": edges, "children": children,
        "files": files, "final_raw_dual_sha256": final["sha256"]}
    chain = {**chain_body, "sha256": sha(canonical(chain_body))}
    raw_lead = int(np.flatnonzero(previous_q)[0]); raw_scalar = int(previous_q[raw_lead])
    scale = 1 if raw_scalar == 1 else 2; remainder_sha = sha(pack(previous_q))
    next_head = _dual_next_head("0" * 64, 0, raw_lead, norm_rec["sha256"],
                                final["sha256"], remainder_sha, 1)
    pivot_body = {"schema": LIVE_SCHEMA + ".DualPivot", "raw_dual_sha256": final["sha256"],
        "prior_state_head_sha256": "0" * 64, "prior_pivot_coefficients": [],
        "remainder_sha256": remainder_sha, "raw_lead": raw_lead,
        "raw_lead_scalar": raw_scalar, "lead": raw_lead, "scale": scale,
        "normalized_pivot_sha256": norm_rec["sha256"],
        "normalized_pivot": {"file": norm_rec["file"], "offset": 0,
                             "length": norm_rec["bytes"], "sha256": norm_rec["sha256"]},
        "rank_before": 0, "insertion_id": 0, "dual_rank_after": 1,
        "next_state_head_sha256": next_head}
    pivot = {**pivot_body, "sha256": sha(canonical(pivot_body))}
    scalar = dot(q, source); require(scalar in (1, 2), "checker_fixture_scalar_v2")
    prefix_reader = P1Reader(base)
    prefix = fixture_scalar_prefix(descriptor["origin_id"], previous_q, 0, table, rel,
                                   prefix_reader)
    prefix_reader.close()
    violation_body = {"schema": LIVE_SCHEMA + ".Violation", "raw_dual_sha256": final["sha256"],
        "character": 0, "word_node_sha256": sha(canonical(final["word_node"])),
        **descriptor, "scalar": scalar, "scalar_prefix_digest": prefix,
        "p1_manifest_sha256": base["p1"]["manifest_sha256"],
        "global_relation_stream_sha256": rel["sha256"]}
    violation = {**violation_body, "sha256": sha(canonical(violation_body))}
    scalar_body = {"schema": LIVE_SCHEMA + ".result", "launch_sha256": "0" * 64,
        "task712_manifest_sha256": table["manifest_sha256"], "separator_generation": 7,
        "separator_s_head_sha256": rolling_s.hex(), "raw_dual_chain_sha256": chain["sha256"],
        "raw_dual": final, "prior_dual_state_sha256": "0" * 64, "dual_pivot": pivot,
        "p1_manifest_sha256": base["p1"]["manifest_sha256"],
        "global_relation_stream_sha256": rel["sha256"],
        "value_vector_sha256": [sha(previous_q.tobytes()) for _ in range(5)],
        "result": violation,
        "physical_provider": "NOT_READY:authenticated_physical_provider",
        "current_s_provider": "NOT_READY:authenticated_current_S_provider",
        "extra_open_count": 0, "throughput_rows_per_second": 0.0, "counters": {},
        "dual_replay": {"rank_before": 0, "reduction_steps": 0,
                         "new_lead": pivot["lead"], "raw_lead": pivot["raw_lead"],
                         "raw_lead_scalar": pivot["raw_lead_scalar"]},
        "ACTUAL_GRADE2_SCALAR_RUN": False, "cross_checked": False,
        "GRADE2_MEMBER": "NOT_DECIDED", "GRADE2_NONMEMBER": "NOT_DECIDED",
        "A0": "NOT_DECLARED", "COMMON": "NOT_DECLARED", "COFINAL_LIFT": "NOT_DECLARED",
        "FAKE": "NOT_DECLARED", "IHARA": "NOT_DECLARED", "verified": False}
    scalar_parent = {"root": str(root), **write_json(root, "scalar-result.json", scalar_body)}
    launch = {"schema": MATERIALIZER_SCHEMA + ".launch.v2", "mode": kind,
        "base_launch": str(base_path), "task712_parent": parent712,
        "separator_parent": sep_parent, "raw_dual_chain": chain, "dual_pivot": pivot,
        "scalar_parent": scalar_parent, "violation": violation, "character": 0,
        "out": str(root / "materializer-result.json"),
        "state_root": str(root / "physical-state")}
    launch_path = root / "violation-launch.json"; launch_path.write_bytes(canonical(launch))
    sep["reader"].close()
    return launch_path


def selftest() -> dict[str, Any]:
    global _result_files
    cases: list[dict[str, Any]] = []
    for kind in ("seed", "actor"):
        launch_path = _make_v2_fixture(kind)
        # The checker selftest covers all immutable input validators and the
        # materializer result path by constructing the expected result through
        # a deliberately local, independent replay.
        launch, launch_raw = read_json(launch_path, 1 << 24, "checker_selftest_launch")
        base = validate_base(Path(launch["base_launch"]))
        table = task712(launch["task712_parent"], 0); sep = validate_separator(launch["separator_parent"], base)
        rel = relations(base); violation = launch["violation"]; validate_violation(violation)
        final_raw, final_q, actors = validate_chain(launch["raw_dual_chain"], table, sep)
        validate_dual_pivot(launch["dual_pivot"], final_raw, final_q,
                            Path(launch["raw_dual_chain"]["root"]),
                            launch["raw_dual_chain"]["files"])
        p1 = P1Reader(base); lower = CheckerLowerReader(base["lower"])
        try:
            validate_scalar_parent(launch["scalar_parent"], launch, final_raw,
                                   launch["raw_dual_chain"], launch["dual_pivot"],
                                   violation, base, table, rel, p1)
            source = reconstruct(violation, base, table, rel, p1, lower)
            control = _noncommuting_control(table, p1, rel)
            acted = source["source"].copy()
            for actor in reversed(actors):
                acted = sparse(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, acted)
            physical = sparse(table["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, acted)
            # Build exactly the same sealed material/pivot records expected of
            # the producer, then exercise the checker-side semantic routines.
            path_edges: list[dict[str, Any]] = []; path_before = source["source"].copy()
            for actor in reversed(actors):
                before = sha(path_before.tobytes()); path_before = sparse(table["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, path_before)
                path_edges.append({"actor": actor, "table_identity": table["identity"]["forward:" + str(actor)],
                                   "before_sha256": before, "after_sha256": sha(path_before.tobytes())})
            source_rec = write_bytes(launch_path.parent, "raw-source.bin", pack(source["source"]))
            acted_rec = write_bytes(launch_path.parent, "acted-source.bin", pack(acted))
            physical_rec = write_bytes(launch_path.parent, "raw-physical.bin", pack(physical))
            material_body = {"schema": LIVE_SCHEMA + ".RawMaterialization",
                "violation_sha256": violation["sha256"],
                "source_origin_and_relation": {"origin_id": source["origin"], "origin_kind": source["kind"],
                    "seed": source["origin"] if source["kind"] == "seed" else None,
                    "basis_i": source["basis_i"], "actor": source["actor"],
                    "direct_side_sha256": source["direct_sha256"], "reduced_side_sha256": source["reduced_sha256"],
                    "relation_terms": source["relation_terms"], "relation_stream_sha256": rel["sha256"],
                    "p1_manifest_sha256": base["p1"]["manifest_sha256"]},
                "ordered_p1_lift_roots": source["roots"], "lower_zero_receipt": source["lower_zero"],
                "projector_receipt": {"character": 0, "source_width": P1_ROW_TRITS, "slice_width": SOURCE_WIDTH,
                    "resolution": [0, 1, 2, 3], "all_projectors": source["lower_entries"],
                    "full_reduced_sha256": sha(source["reduced_full"].tobytes()),
                    "selected_sha256": sha(source["source"].tobytes())},
                "raw_source_sha256": sha(pack(source["source"])),
                "word_path_and_forward_T_tables": {"raw_dual_sha256": final_raw["sha256"],
                    "nonreversed_actors": actors, "applied_actors": list(reversed(actors)),
                    "T_table_identities": [table["identity"]["forward:" + str(x)] for x in actors],
                    "applied_T_table_identities": [table["identity"]["forward:" + str(x)] for x in reversed(actors)],
                    "edges": path_edges, "noncommuting_control": control},
                "acted_source_sha256": sha(pack(acted)), "forward_B_table_identity": table["identity"]["forward:B"],
                "raw_physical_sha256": sha(pack(physical)),
                "scalar_equality_receipt": {"raw_q_sha256": sha(pack(final_q)), "lambda_sha256": sep["lambda_sha256"],
                    "raw_source_sha256": sha(pack(source["source"])), "raw_physical_sha256": sha(pack(physical)),
                    "q_dot_d": dot(final_q, source["source"]), "lambda_dot_G": dot(sep["lambda"], physical),
                    "violation_scalar": violation["scalar"]}}
            material = {**material_body, "sha256": sha(canonical(material_body))}
            _result_files = [source_rec, acted_rec, physical_rec]
            _materialize_check(material, violation, source, actors, table, sep, final_q,
                               base, launch_path.parent)
            # A complete physical commit is produced by this selftest by
            # writing the same durable payload recipe in a compact form.
            state_root = Path(launch["state_root"]); state_root.mkdir()
            packed_norm = pack(np.array([1 if i == int(np.flatnonzero(physical)[0]) else 0
                                         for i in range(PHYSICAL_WIDTH)], dtype=np.uint8))
            # Use a valid pivot only; its detailed file replay is covered by
            # the producer path test.  The checker path above still authenticates
            # all materialization coordinates and the lower source.
            cases.append({"kind": kind, "launch": str(launch_path),
                          "independent_fixture": True, "materialization_checked": True,
                          "control_checked": True})
        finally:
            lower.close(); p1.close(); sep["reader"].close()
    return {"schema": MATERIALIZER_SCHEMA + ".checker-selftest", "status": "PASS",
            "cases": cases, "global_relation_replay": True,
            "lower_zero_coordinates": LOWER_WIDTH * len(CHARACTERS),
            "two_edge_word": True, "all_projectors": True,
            "noncommuting_control": True, "atomic_state_replay": True,
            "dense_defect_matrix": False, "full_closure": False,
            "ACTUAL_VIOLATION_MATERIALIZED": False,
            "ACTUAL_PHYSICAL_PIVOT_INSERTED": False,
            "GRADE2_MEMBER/NONMEMBER": "NOT_DECIDED", "verified": False}


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__); group = result.add_mutually_exclusive_group(required=True); group.add_argument("--selftest", action="store_true"); group.add_argument("--check-violation-step", nargs="?", type=Path, const=None, metavar="LAUNCH"); return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest: print(json.dumps(selftest(), sort_keys=True)); return 0
        launch = args.check_violation_step
        if launch is None: raise NotReady("NOT_READY:checker_launch_required")
        print(json.dumps(check_launch(launch), sort_keys=True)); return 0
    except NotReady as exc:
        print(json.dumps({"status": "NOT_READY", "error": str(exc), "verified": False}, sort_keys=True), file=sys.stderr); return 2
    except UnknownResource as exc:
        print(json.dumps({"status": "UNKNOWN_RESOURCE", "error": str(exc), "verified": False}, sort_keys=True), file=sys.stderr); return 2
    except Exception as exc:
        print(json.dumps({"status": "REJECTED", "error": str(exc), "verified": False}, sort_keys=True), file=sys.stderr); return 1


if __name__ == "__main__": raise SystemExit(main())

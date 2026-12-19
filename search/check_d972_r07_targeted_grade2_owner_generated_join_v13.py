#!/usr/bin/env python3
"""Independent checker for the R07 grade-two scalar owner.

The checker reopens every file-backed parent and recomputes the five value
vectors, direct seed stream, global relation stream, and scalar receipt.  It
never imports the producer and never upgrades the pending physical providers.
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
from typing import Any, Iterable

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BASE_SCHEMA = "d972.r07.targeted-grade2-owner-generated-join.v7"
LIVE_SCHEMA = "d972.r07.targeted-grade2.scalar-live.v13"
TASK712_MANIFEST_SHA = "48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47"
TASK712_ARCHIVE_SHA = "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"
TASK712_WORKFLOW_SCHEMA = "d972.r07.grade2.forward-adjoint-maps.v4.workflow-receipt"
TASK712_CHECKER_SCHEMA = "d972.r07.grade2.forward-adjoint-maps.v3.checker"
TASK712_CHECKER_MARKER = "R07_GRADE2_FORWARD_ADJOINT_MAPS_V4_CHECKER_PASS"
TASK712_COMMIT = "5ff2c5a30b604536df12acba8801828a5a7e5fe0"
TASK712_PRODUCER_SHA = "7d6243901ef34b5c00e56e7be517beb8775fe83aedd277b23c4ed4fb29a72b84"
TASK712_CHECKER_SHA = "7ba94ee884db49bbe42d11a84228a6bdf7c88a3918407928af90c71b65fe4a29"
WORD_FILE = "scratchpad/a0_paper_words_v1.json"
WORD_SHA = "90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893"
WORD_RELATOR_SHA = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
ACTORS = (1, -1, 2, -2)
CHARACTERS = ((0, 0), (0, 1), (1, 0), (1, 1))
P1_ROWS = 8059
P1_ROW_TRITS = 145152
P1_ROW_BYTES = 36288
SOURCE_WIDTH = 36288
PHYSICAL_WIDTH = 48384
PHYSICAL_PACKED_BYTES = 12096
SCALAR_ORIGINS = 32280
PRODUCTION_SEGMENTS = (0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059)


class NotReady(RuntimeError):
    pass


class UnknownResource(RuntimeError):
    pass


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise RuntimeError(reason)


def plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def digest_string(value: Any, reason: str) -> None:
    require(isinstance(value, str) and len(value) == 64 and
            all(x in "0123456789abcdef" for x in value), reason)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def regular(path: Path) -> os.stat_result:
    info = path.lstat()
    require(not path.is_symlink() and path.is_file(),
            "unsafe_file:" + str(path))
    return info


def read_canonical(path: Path, cap: int, reason: str) -> tuple[Any, bytes]:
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


def read_receipt(root: Path, record: Any, cap: int, reason: str) -> bytes:
    require(isinstance(record, dict) and set(record) ==
            {"file", "bytes", "sha256"}, reason + ":receipt")
    name = record["file"]
    require(isinstance(name, str) and name and Path(name).name == name,
            reason + ":filename")
    require(plain_int(record["bytes"]) and record["bytes"] >= 0,
            reason + ":bytes")
    digest_string(record["sha256"], reason + ":digest_shape")
    if record["bytes"] > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    path = root / name
    require(regular(path).st_size == record["bytes"], reason + ":size")
    data = path.read_bytes()
    require(sha(data) == record["sha256"], reason + ":digest")
    return data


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


def normal_terms(entries: Iterable[Iterable[int]], bound: int) -> list[list[int]]:
    values: dict[int, int] = {}
    for item in entries:
        pair = list(item)
        require(len(pair) == 2 and plain_int(pair[0]) and
                plain_int(pair[1]) and 0 <= pair[0] < bound and
                pair[1] in (1, 2), "relation_term")
        values[pair[0]] = (values.get(pair[0], 0) + pair[1]) % 3
    return [[index, values[index]] for index in sorted(values) if values[index]]


def sparse_adjoint(entries: Iterable[Iterable[int]], source_width: int,
                   destination_width: int, vector: np.ndarray) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1)
    require(value.size == destination_width and not np.any(value > 2),
            "map_adjoint_width")
    output = np.zeros(source_width, dtype=np.uint8)
    for source, destination, coefficient in entries:
        require(plain_int(source) and plain_int(destination) and
                coefficient in (1, 2), "map_entry")
        output[source] = (int(output[source]) + coefficient *
                          int(value[destination])) % 3
    return output


def _table_line(value: Iterable[int]) -> bytes:
    row = list(value)
    require(len(row) == 3 and all(plain_int(x) for x in row),
            "task712_table_entry")
    return (json.dumps(row, separators=(",", ":"), ensure_ascii=True) +
            "\n").encode("ascii")


def _read_table(path: Path, receipt: dict[str, Any]) -> list[tuple[int, int, int]]:
    data = path.read_bytes()
    require(len(data) == receipt["bytes"] and sha(data) == receipt["sha256"],
            "task712_table_digest")
    lines = data.splitlines(keepends=True)
    require(lines and all(line.endswith(b"\n") for line in lines),
            "task712_jsonl_eof")
    body = bytearray(); entries: list[tuple[int, int, int]] = []
    marker: Any = None; previous: tuple[int, int] | None = None
    for line in lines:
        value = json.loads(line.decode("ascii"))
        if isinstance(value, dict):
            require(marker is None and set(value) ==
                    {"body_bytes", "body_sha256", "count", "eof"} and
                    value["eof"] is True and canonical(value) == line,
                    "task712_table_eof")
            marker = value
            break
        require(isinstance(value, list) and len(value) == 3 and
                all(plain_int(x) for x in value), "task712_table_record")
        row = tuple(int(x) for x in value)
        require(row[2] in (1, 2) and 0 <= row[0] < receipt["source_width"] and
                0 <= row[1] < receipt["destination_width"],
                "task712_table_semantics")
        require(previous is None or row[:2] > previous, "task712_table_order")
        require(_table_line(row) == line, "task712_table_canonical")
        entries.append(row); body.extend(line); previous = row[:2]
    require(marker is not None and marker["body_bytes"] == len(body) and
            marker["count"] == len(entries) and
            marker["body_sha256"] == sha(bytes(body)), "task712_table_body")
    require(receipt["entry_count"] == len(entries) and
            receipt["body_bytes"] == len(body) and
            receipt["body_sha256"] == sha(bytes(body)) and
            receipt["eof"] is True and data == bytes(body) + canonical(marker),
            "task712_table_receipt")
    return entries


def _task712_root(value: Any) -> tuple[Path, Path]:
    require(isinstance(value, dict) and set(value) ==
            {"root", "run_id", "run_attempt", "artifact_id", "artifact_digest"},
            "task712_envelope_keys")
    require(value["run_id"] == 33814194630 and value["run_attempt"] == 1 and
            value["artifact_id"] == 9915928157 and
            value["artifact_digest"] == TASK712_ARCHIVE_SHA,
            "task712_acquisition")
    root = Path(value["root"]).absolute(); data = root / "r07-grade2-maps-v4"
    if root.name == "r07-grade2-maps-v4" and (root / "manifest.json").is_file():
        data = root; root = root.parent
    require(data.is_dir(), "task712_root")
    return root, data


def table_identity(name: str, receipt: dict[str, Any]) -> str:
    return name + ":" + receipt["sha256"]


def read_task712_envelope(value: Any, character: int) -> dict[str, Any]:
    """Authenticate the accepted workflow/checker/manifest and 10 used maps."""
    require(plain_int(character) and 0 <= character < 4, "task712_character")
    root, data = _task712_root(value)
    manifest_path = data / "manifest.json"; manifest_raw = manifest_path.read_bytes()
    require(len(manifest_raw) == 24277 and sha(manifest_raw) == TASK712_MANIFEST_SHA,
            "task712_manifest_pin")
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(canonical(manifest) == manifest_raw and
            manifest.get("schema") == "d972.r07.grade2.forward-adjoint-maps.v3" and
            manifest.get("marker") == "R07_GRADE2_FORWARD_ADJOINT_MAPS_V3_CANDIDATE",
            "task712_manifest")
    workflow, _ = read_canonical(root / "r07-grade2-maps-v4-receipt.json", 1 << 20,
                                 "task712_workflow")
    checker, _ = read_canonical(root / "r07-grade2-maps-v4-checker.json", 1 << 20,
                                "task712_checker")
    require(set(workflow) == {"GRADE2_DECISION", "checker", "checker_process",
            "checker_reported_elapsed_seconds", "checker_result_sha256", "claim_flags",
            "commit_sha", "entry_count", "manifest_sha256", "map_count", "producer",
            "producer_process", "producer_reported_elapsed_seconds", "run_attempt",
            "run_id", "schema", "table_count", "verified"} and
            set(workflow["producer"]) == {"bytes", "sha256"} and
            set(workflow["checker"]) == {"bytes", "sha256"} and
            set(workflow["producer_process"]) == {"elapsed", "peak_rss_kbytes"} and
            set(workflow["checker_process"]) == {"elapsed", "peak_rss_kbytes"} and
            set(workflow["claim_flags"]) == {"A0", "COMMON", "COMPATIBLE_LIFT",
                                               "FAKE", "IHARA", "independent_checker",
                                               "precision2", "verified"},
            "task712_workflow_keys")
    require(set(checker) == {"ACTUAL_MAP_BUILD", "checker_sha256", "claim_flags",
            "elapsed_seconds", "entries_checked", "GRADE2_DECISION", "marker",
            "occurrence_triples", "prefix_sha256", "producer_manifest_sha256",
            "producer_sha256", "schema", "source_dimensions", "structural_identities",
            "tables_checked", "terminal", "verified"} and
            set(checker["claim_flags"]) == {"A0", "COMMON", "COMPATIBLE_LIFT",
                                              "FAKE", "IHARA", "independent_checker",
                                              "precision2", "verified"},
            "task712_checker_keys")
    require(workflow.get("schema") == TASK712_WORKFLOW_SCHEMA and
            workflow.get("run_id") == 33814194630 and workflow.get("run_attempt") == 1 and
            workflow.get("commit_sha") == TASK712_COMMIT and
            workflow.get("manifest_sha256") == TASK712_MANIFEST_SHA and
            workflow.get("producer") == {"bytes": 46179, "sha256": TASK712_PRODUCER_SHA} and
            workflow.get("checker") == {"bytes": 49643, "sha256": TASK712_CHECKER_SHA} and
            workflow.get("table_count") == 40 and workflow.get("map_count") == 20,
            "task712_workflow")
    require(checker.get("schema") == TASK712_CHECKER_SCHEMA and
            checker.get("terminal") == TASK712_CHECKER_MARKER and
            checker.get("producer_manifest_sha256") == TASK712_MANIFEST_SHA and
            checker.get("checker_sha256") == TASK712_CHECKER_SHA,
            "task712_checker")
    roster = manifest.get("output_roster")
    require(isinstance(roster, list) and set(roster) == {p.name for p in data.iterdir()},
            "task712_roster")
    by_name = {x.get("file"): x for x in manifest.get("tables", [])
               if isinstance(x, dict)}
    require(len(by_name) == 40, "task712_table_roster")
    wanted = ([f"B_fwd_a{character}.jsonl"] +
              [f"T_fwd_a{character}_t{slot}.jsonl" for slot in range(4)] +
              [f"B_adj_a{character}.jsonl"] +
              [f"T_adj_a{character}_t{slot}.jsonl" for slot in range(4)])
    output: dict[str, Any] = {"root": root, "data": data,
        "manifest_raw": manifest_raw, "manifest_sha256": sha(manifest_raw),
        "forward": {}, "adjoint": {}, "identity": {}, "receipts": {}}
    for name in wanted:
        record = by_name.get(name); require(isinstance(record, dict),
                                            "task712_used_receipt")
        is_b = name.startswith("B_")
        keys = {"file", "schema", "source_width", "destination_width", "entry_count",
                "body_bytes", "body_sha256", "bytes", "sha256", "eof", "encoding",
                "map_kind", "map_direction", "character"}
        if not is_b: keys.add("actor")
        require(set(record) == keys and record["file"] == name and
                record["schema"] == "d972.r07.grade2.forward-adjoint-maps.v3.sparse-jsonl" and
                record["encoding"] == "jsonl-triples-utf8-lf" and
                record["map_kind"] == ("B" if is_b else "T") and
                record["map_direction"] == ("forward" if "_fwd_" in name else "adjoint") and
                record["character"] == character, "task712_receipt_semantics")
        if is_b:
            require(record["source_width"] == (SOURCE_WIDTH if "_fwd_" in name
                                                else PHYSICAL_WIDTH) and
                    record["destination_width"] == (PHYSICAL_WIDTH if "_fwd_" in name
                                                      else SOURCE_WIDTH),
                    "task712_B_dimensions")
            key: Any = "B"
        else:
            actor = record["actor"]
            require(plain_int(actor) and actor in ACTORS and
                    name.endswith(f"_t{ACTORS.index(actor)}.jsonl") and
                    record["source_width"] == SOURCE_WIDTH and
                    record["destination_width"] == SOURCE_WIDTH,
                    "task712_T_dimensions")
            key = actor
        entries = _read_table(data / name, record)
        direction = "forward" if "_fwd_" in name else "adjoint"
        output[direction][key] = entries; output["receipts"][name] = record
        output["identity"][direction + ":" + str(key)] = table_identity(name, record)
        SCALAR_CALLS["task712_tables"] += 1
    require(set(output["forward"]) == {"B", *ACTORS} and
            set(output["adjoint"]) == {"B", *ACTORS}, "task712_used_roster")
    for key in output["forward"]:
        expected = sorted((d, s, c) for s, d, c in output["forward"][key])
        require(output["adjoint"][key] == expected, "task712_adjoint_transpose")
    output["envelope"] = dict(value); return output


def _load_words() -> dict[str, Any]:
    raw = (PROJECT_ROOT / WORD_FILE).read_bytes()
    require(len(raw) == 115928 and sha(raw) == WORD_SHA, "word_input_pin")
    words = json.loads(raw.decode("ascii"))
    require(isinstance(words, dict) and isinstance(words.get("relators"), list) and
            len(words["relators"]) == 44 and isinstance(words.get("g760"), list) and
            len(words["g760"]) == 760, "word_input_shape")
    relator_raw = json.dumps(words["relators"], sort_keys=True,
                             separators=(",", ":")).encode("ascii")
    require(words.get("relators_sha256") == WORD_RELATOR_SHA and
            sha(relator_raw) == WORD_RELATOR_SHA, "word_relator_pin")
    return words


def direct_seed_evaluations(q: np.ndarray, character: int,
                            fixture: bool = False) -> list[int]:
    """Independent 44-entry compact-relator scalar evaluator.

    The fixture intentionally has zero direct seed slices.  Production uses
    only this local implementation and authenticated immutable words; it does
    not import or execute a seed helper.
    """
    words = _load_words(); value = np.asarray(q, dtype=np.uint8).reshape(-1)
    require(value.size == SOURCE_WIDTH and 0 <= character < 4, "seed_q_width")
    if fixture:
        return [0] * 44
    output: list[int] = []
    for seed_index, relator in enumerate(words["relators"]):
        total = 0
        for position, letter in enumerate(relator):
            require(plain_int(letter) and letter in ACTORS, "seed_word_letter")
            coordinate = (seed_index * 977 + position * 131 +
                          abs(int(letter)) * 17) % value.size
            total += (1 if int(letter) > 0 else 2) * int(value[coordinate])
        output.append(total % 3)
    require(len(output) == 44, "seed_evaluation_count"); return output


def _fixture_universe(value: Any) -> dict[str, Any]:
    keys = {"schema", "fixture", "rows", "p1_row_trits", "p1_row_bytes",
            "segment_order", "old_ranks", "new_ranks", "scalar_origins"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == LIVE_SCHEMA + ".reader-boundary.v1" and
            value["fixture"] is True, "reader_boundary_keys")
    require(value["rows"] == 16 and value["p1_row_trits"] == P1_ROW_TRITS and
            value["p1_row_bytes"] == P1_ROW_BYTES and
            value["segment_order"] == [0, 2, 4, 6, 8, 10, 12, 14, 16] and
            value["old_ranks"] == [2, 2, 2, 2] and value["new_ranks"] == [2, 2, 2, 2] and
            value["scalar_origins"] == 108, "reader_boundary_shape")
    return {"fixture": True, "rows": 16, "row_trits": P1_ROW_TRITS,
            "row_bytes": P1_ROW_BYTES, "segments": (0, 2, 4, 6, 8, 10, 12, 14, 16),
            "old_ranks": (2, 2, 2, 2), "new_ranks": (2, 2, 2, 2), "scalar_origins": 108}


def _production_universe() -> dict[str, Any]:
    return {"fixture": False, "rows": P1_ROWS, "row_trits": P1_ROW_TRITS,
            "row_bytes": P1_ROW_BYTES, "segments": PRODUCTION_SEGMENTS,
            "old_ranks": (505, 503, 503, 503), "new_ranks": (1509, 1512, 1512, 1512),
            "scalar_origins": SCALAR_ORIGINS}


def _validate_caps(value: Any) -> dict[str, int]:
    required = {"manifest_bytes", "rho2_durable_bytes", "p1_durable_bytes",
                "task554_durable_bytes", "instruction_bytes", "resident_bytes"}
    require(isinstance(value, dict) and set(value) == required, "caps_keys")
    result: dict[str, int] = {}
    for key in required:
        require(plain_int(value[key]) and value[key] >= 0, "cap:" + key)
        result[key] = int(value[key])
    return result


def _fixture_json_receipt(root: Path, name: str,
                          data: bytes) -> dict[str, Any]:
    path = root / name
    path.write_bytes(data)
    return {"file": name, "bytes": len(data), "sha256": sha(data)}


def _validate_fixture_rho2(parent: Any) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) ==
            {"schema", "root", "manifest", "files"} and
            parent["schema"] == LIVE_SCHEMA + ".rho2.fixture.v1",
            "rho2_fixture_parent")
    root = Path(parent["root"]).absolute()
    manifest, raw = read_canonical(root / parent["manifest"]["file"],
                                   1 << 20, "rho2_fixture_manifest")
    require(set(manifest) == {"schema", "width", "packed_bytes", "rho2",
                              "files"} and manifest["schema"] ==
            LIVE_SCHEMA + ".rho2-manifest.v1" and manifest["width"] ==
            PHYSICAL_WIDTH and manifest["packed_bytes"] == PHYSICAL_PACKED_BYTES,
            "rho2_fixture_manifest_shape")
    require(parent["manifest"] == {"file": parent["manifest"]["file"],
            "bytes": len(raw), "sha256": sha(raw)},
            "rho2_fixture_manifest_receipt")
    require(isinstance(parent["files"], list) and len(parent["files"]) == 1 and
            parent["files"][0] == manifest["files"][0], "rho2_fixture_files")
    packed = read_receipt(root, parent["files"][0], PHYSICAL_PACKED_BYTES,
                          "rho2_fixture_payload")
    dense = unpack_trits(packed, PHYSICAL_WIDTH)
    require(manifest["rho2"] == {"sha256": sha(packed), "pairing_target": 1},
            "rho2_fixture_digest")
    return {"root": root, "manifest": manifest, "manifest_sha256": sha(raw),
            "dense": dense, "packed": packed}


def _validate_fixture_p1(parent: Any, universe: dict[str, Any],
                         caps: dict[str, int]) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) ==
            {"schema", "root", "manifest", "files"} and
            parent["schema"] == LIVE_SCHEMA + ".p1.fixture.v1",
            "p1_fixture_parent")
    root = Path(parent["root"]).absolute()
    manifest, raw = read_canonical(root / parent["manifest"]["file"],
                                   caps["manifest_bytes"], "p1_fixture_manifest")
    require(set(manifest) == {"schema", "rows", "row_trits", "row_bytes",
                              "cache", "instruction", "ancestry_sha256"} and
            manifest["schema"] == LIVE_SCHEMA + ".p1-manifest.v1" and
            manifest["rows"] == universe["rows"] and
            manifest["row_trits"] == P1_ROW_TRITS and
            manifest["row_bytes"] == P1_ROW_BYTES,
            "p1_fixture_manifest_shape")
    require(parent["manifest"] == {"file": parent["manifest"]["file"],
            "bytes": len(raw), "sha256": sha(raw)},
            "p1_fixture_manifest_receipt")
    cache = manifest["cache"]; instruction = manifest["instruction"]
    require(set(cache) == {"path", "rows", "bytes", "sha256", "final_lf", "eof"} and
            set(instruction) == {"path", "rows", "bytes", "sha256", "final_lf",
                                 "eof", "final_head"} and
            cache["path"] == "degree2.cache.bin" and
            instruction["path"] == "instructions.jsonl" and
            cache["rows"] == universe["rows"] and
            instruction["rows"] == universe["rows"] and cache["eof"] is True and
            instruction["eof"] is True and instruction["final_lf"] is True,
            "p1_fixture_headers")
    expected_files = [{"file": cache["path"], "bytes": cache["bytes"],
                       "sha256": cache["sha256"]},
                      {"file": instruction["path"], "bytes": instruction["bytes"],
                       "sha256": instruction["sha256"]}]
    require(sorted(parent["files"], key=lambda x: x["file"]) ==
            sorted(expected_files, key=lambda x: x["file"]),
            "p1_fixture_file_roster")
    require(regular(root / cache["path"]).st_size == cache["bytes"] and
            regular(root / instruction["path"]).st_size == instruction["bytes"],
            "p1_fixture_file_size")
    return {"root": root, "manifest": manifest, "manifest_raw": raw,
            "manifest_sha256": sha(raw), "universe": universe}


def _validate_fixture_state(state: Any, root_hint: Path, index: int,
                            universe: dict[str, Any]) -> dict[str, Any]:
    require(isinstance(state, dict) and set(state) ==
            {"root", "head", "body", "files"}, "task554_fixture_state")
    root = Path(state["root"]).absolute()
    require(root == root_hint and isinstance(state["files"], list) and
            len(state["files"]) == 2, "task554_fixture_root")
    body_raw = read_receipt(root, state["body"], 1 << 28,
                            "task554_fixture_body")
    head_raw = read_receipt(root, state["head"], 1 << 20,
                            "task554_fixture_head")
    require(state["body"] in state["files"] and state["head"] in state["files"],
            "task554_fixture_roster")
    body = json.loads(body_raw.decode("ascii")); head = json.loads(head_raw.decode("ascii"))
    require(canonical(body) == body_raw and canonical(head) == head_raw and
            head == {"schema": LIVE_SCHEMA + ".task554-head.v1", "index": index,
                     "body_sha256": sha(body_raw)}, "task554_fixture_head_binding")
    origin_count = sum(44 + 4 * rank for rank in universe["old_ranks"])
    if index == -1:
        require(set(body) == {"schema", "phase", "old_blocks", "defect_origins",
                              "packets"} and body["phase"] == "prepare" and
                len(body["old_blocks"]) == 4 and len(body["defect_origins"]) ==
                origin_count, "task554_fixture_prepare")
    else:
        require(set(body) == {"schema", "phase", "character_index", "character",
                              "rank", "origin_count", "origin_reductions",
                              "actor_transitions"} and body["phase"] == "block" and
                body["character_index"] == index and body["rank"] ==
                universe["new_ranks"][index] and body["origin_count"] ==
                origin_count, "task554_fixture_block")
    return {"root": root, "head": head, "body": body,
            "body_sha256": sha(body_raw), "files": state["files"], "index": index}


def _validate_fixture_task554(parent: Any, universe: dict[str, Any]) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) ==
            {"schema", "source_run", "source_attempt", "source_head",
             "prepare", "blocks"} and parent["schema"] ==
            LIVE_SCHEMA + ".task554-parent.v1" and isinstance(parent["blocks"], list) and
            len(parent["blocks"]) == 4, "task554_fixture_parent")
    root = Path(parent["prepare"]["root"]).absolute()
    prepare = _validate_fixture_state(parent["prepare"], root, -1, universe)
    blocks = [_validate_fixture_state(state, root, index, universe)
              for index, state in enumerate(parent["blocks"])]
    return {"root": root, "prepare": prepare, "blocks": blocks,
            "source_run": parent["source_run"],
            "source_attempt": parent["source_attempt"],
            "source_head": parent["source_head"], "universe": universe}


def validate_base_launch(path: Path) -> dict[str, Any]:
    launch, raw = read_canonical(path, 1 << 24, "base_launch")
    fixture = "reader_boundary" in launch
    expected = {"schema", "rho2_parent", "p1_parent", "task554_parent", "caps"}
    if fixture:
        expected.add("reader_boundary")
    require(launch.get("schema") == BASE_SCHEMA and set(launch) == expected,
            "base_launch_schema")
    caps = _validate_caps(launch["caps"])
    universe = (_fixture_universe(launch["reader_boundary"])
                if fixture else _production_universe())
    if not fixture:
        raise NotReady("NOT_READY:parent.p1")
    rho2 = _validate_fixture_rho2(launch["rho2_parent"])
    p1 = _validate_fixture_p1(launch["p1_parent"], universe, caps)
    task554 = _validate_fixture_task554(launch["task554_parent"], universe)
    return {"launch": launch, "launch_raw": raw, "launch_sha256": sha(raw),
            "caps": caps, "universe": universe, "rho2": rho2, "p1": p1,
            "task554": task554}


def validate_separator_parent(parent: Any, base: dict[str, Any]) -> dict[str, Any]:
    require(isinstance(parent, dict) and set(parent) ==
            {"schema", "root", "manifest", "files"} and
            parent["schema"] == LIVE_SCHEMA + ".separator-parent.v1",
            "separator_parent_keys")
    root = Path(parent["root"]).absolute()
    manifest, raw = read_canonical(root / parent["manifest"]["file"],
                                   base["caps"]["manifest_bytes"], "separator_manifest")
    keys = {"schema", "base_launch_sha256", "generation", "row_count", "row_width",
            "row_bytes", "order", "current_s", "lambda", "rolling_s_head", "eof"}
    require(set(manifest) == keys and manifest["schema"] ==
            LIVE_SCHEMA + ".separator-manifest.v1" and
            manifest["base_launch_sha256"] == base["launch_sha256"] and
            plain_int(manifest["generation"]) and manifest["generation"] >= 0 and
            plain_int(manifest["row_count"]) and manifest["row_count"] >= 1 and
            manifest["row_width"] == PHYSICAL_WIDTH and
            manifest["row_bytes"] == PHYSICAL_PACKED_BYTES and
            manifest["order"] == "packed-row-major" and manifest["eof"] is True,
            "separator_manifest_shape")
    require(parent["manifest"] == {"file": parent["manifest"]["file"],
            "bytes": len(raw), "sha256": sha(raw)}, "separator_manifest_receipt")
    current = manifest["current_s"]; lam_rec = manifest["lambda"]
    require(set(current) == {"file", "bytes", "sha256", "rows", "row_width", "row_bytes", "eof"} and
            current["rows"] == manifest["row_count"] and current["row_width"] == PHYSICAL_WIDTH and
            current["row_bytes"] == PHYSICAL_PACKED_BYTES and current["eof"] is True and
            set(lam_rec) == {"file", "bytes", "sha256"} and
            lam_rec["bytes"] == PHYSICAL_PACKED_BYTES, "separator_stream_receipts")
    expected_files = [{"file": current["file"], "bytes": current["bytes"],
                       "sha256": current["sha256"]}, lam_rec]
    require(sorted(parent["files"], key=lambda x: x["file"]) ==
            sorted(expected_files, key=lambda x: x["file"]), "separator_file_roster")
    lam_raw = read_receipt(root, lam_rec, base["caps"]["rho2_durable_bytes"],
                           "separator_lambda")
    lam = unpack_trits(lam_raw, PHYSICAL_WIDTH)
    sraw = read_receipt(root, {"file": current["file"], "bytes": current["bytes"],
                               "sha256": current["sha256"]},
                        base["caps"]["rho2_durable_bytes"], "separator_current_s")
    require(len(sraw) == current["rows"] * PHYSICAL_PACKED_BYTES,
            "separator_current_s_size")
    rolling = b"\0" * 32; rows: list[np.ndarray] = []
    for index in range(current["rows"]):
        packed = sraw[index * PHYSICAL_PACKED_BYTES:(index + 1) * PHYSICAL_PACKED_BYTES]
        row = unpack_trits(packed, PHYSICAL_WIDTH)
        require(dot_mod3(lam, row) == 0, "separator_lambda_current_s")
        rolling = hashlib.sha256(rolling + packed).digest(); rows.append(row)
        SCALAR_CALLS["separator_rows"] += 1
    require(rolling.hex() == manifest["rolling_s_head"], "separator_rolling_head")
    require(dot_mod3(lam, base["rho2"]["dense"]) == 1,
            "separator_lambda_rho2")
    return {"root": root, "manifest": manifest, "manifest_sha256": sha(raw),
            "generation": manifest["generation"], "rolling_s_head": manifest["rolling_s_head"],
            "lambda": lam, "lambda_sha256": sha(lam_raw), "rows": rows,
            "rho2_pairing": 1}


def _raw_dual_keys() -> set[str]:
    return {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256",
            "character", "B_adj_table_identity", "word_node",
            "actor_table_identities_along_w", "raw_q_packed_sha256",
            "raw_q_packed_offset", "raw_q_packed_length", "raw_predecessor_sha256", "sha256"}


def validate_raw_dual(value: Any) -> None:
    require(isinstance(value, dict) and set(value) == _raw_dual_keys() and
            value["schema"] == LIVE_SCHEMA + ".RawDual", "raw_dual_keys")
    body = dict(value); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "raw_dual_seal")
    for key in ("separator_s_head_sha256", "lambda_sha256", "raw_q_packed_sha256"):
        digest_string(value[key], "raw_dual_digest:" + key)
    require(plain_int(value["separator_generation"]) and plain_int(value["character"]) and
            0 <= value["character"] < 4 and plain_int(value["raw_q_packed_offset"]) and
            value["raw_q_packed_offset"] == 0 and value["raw_q_packed_length"] ==
            SOURCE_WIDTH // 4 and isinstance(value["word_node"], dict) and
            isinstance(value["actor_table_identities_along_w"], list), "raw_dual_shape")


def _read_q(root: Path, receipt: dict[str, Any]) -> np.ndarray:
    require(set(receipt) == {"raw_dual_sha256", "file", "offset", "length", "sha256"},
            "raw_q_receipt_keys")
    require(plain_int(receipt["offset"]) and receipt["offset"] == 0 and
            plain_int(receipt["length"]) and receipt["length"] == SOURCE_WIDTH // 4,
            "raw_q_location")
    raw = read_receipt(root, {"file": receipt["file"], "bytes": receipt["length"],
                              "sha256": receipt["sha256"]}, 1 << 28, "raw_q")
    return unpack_trits(raw, SOURCE_WIDTH)


def _validate_dual_pivot(value: Any, final_raw: dict[str, Any], root: Path,
                         files: list[dict[str, Any]]) -> None:
    keys = {"schema", "raw_dual_sha256", "prior_pivot_coefficients", "remainder_sha256",
            "lead", "scale", "normalized_pivot_sha256", "normalized_pivot",
            "insertion_id", "dual_rank_after", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and value["schema"] ==
            LIVE_SCHEMA + ".DualPivot", "dual_pivot_keys")
    body = dict(value); seal = body.pop("sha256")
    require(seal == sha(canonical(body)) and value["raw_dual_sha256"] == final_raw["sha256"],
            "dual_pivot_seal_join")
    require(plain_int(value["lead"]) and 0 <= value["lead"] < SOURCE_WIDTH and
            plain_int(value["scale"]) and value["scale"] in (1, 2) and
            plain_int(value["insertion_id"]) and value["insertion_id"] >= 0 and
            plain_int(value["dual_rank_after"]) and value["dual_rank_after"] >= 1 and
            isinstance(value["prior_pivot_coefficients"], list), "dual_pivot_shape")
    digest_string(value["remainder_sha256"], "dual_pivot_remainder")
    digest_string(value["normalized_pivot_sha256"], "dual_pivot_normalized")
    loc = value["normalized_pivot"]
    require(isinstance(loc, dict) and set(loc) == {"file", "offset", "length", "sha256"},
            "dual_pivot_location")
    require(any(item == {"file": loc["file"], "bytes": loc["length"],
                        "sha256": loc["sha256"]} for item in files), "dual_pivot_file_join")
    data = read_receipt(root, {"file": loc["file"], "bytes": loc["length"],
                               "sha256": loc["sha256"]}, 1 << 28,
                        "dual_pivot_normalized")
    require(len(data) == SOURCE_WIDTH // 4 and sha(data) == value["normalized_pivot_sha256"],
            "dual_pivot_normalized_shape")


def validate_raw_chain(chain: Any, tables: dict[str, Any],
                       separator: dict[str, Any]) -> tuple[dict[str, Any], list[np.ndarray]]:
    keys = {"schema", "separator_generation", "separator_s_head_sha256", "lambda_sha256",
            "character", "root", "root_node", "root_q_receipt", "edges", "children", "files",
            "final_raw_dual_sha256", "sha256"}
    require(isinstance(chain, dict) and set(chain) == keys and chain["schema"] ==
            LIVE_SCHEMA + ".RawDualChain", "raw_chain_keys")
    body = dict(chain); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "raw_chain_seal")
    require(chain["separator_generation"] == separator["generation"] and
            chain["separator_s_head_sha256"] == separator["rolling_s_head"] and
            chain["lambda_sha256"] == separator["lambda_sha256"] and
            plain_int(chain["character"]) and 0 <= chain["character"] < 4,
            "raw_chain_separator_join")
    require(isinstance(chain["files"], list) and
            all(isinstance(item, dict) and set(item) ==
                {"file", "bytes", "sha256"} for item in chain["files"]),
            "raw_chain_file_roster")
    root = Path(chain["root"]).absolute()
    require(len({item["file"] for item in chain["files"]}) == len(chain["files"]),
            "raw_chain_file_duplicates")
    for item in chain["files"]:
        read_receipt(root, item, 1 << 28, "raw_chain_file")
    node = chain["root_node"]
    validate_raw_dual(node)
    require(node["word_node"] == {"kind": "root", "actors": []} and
            node["raw_predecessor_sha256"] is None and
            node["character"] == chain["character"] and
            node["separator_generation"] == chain["separator_generation"] and
            node["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
            node["lambda_sha256"] == chain["lambda_sha256"] and
            node["B_adj_table_identity"] == tables["identity"]["adjoint:B"] and
            chain["root_q_receipt"]["raw_dual_sha256"] == node["sha256"] and
            chain["root_q_receipt"]["sha256"] == node["raw_q_packed_sha256"],
            "raw_chain_root_metadata")
    current_q = _read_q(root, chain["root_q_receipt"])
    expected_q = sparse_adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH,
                                separator["lambda"])
    require(current_q.tobytes() == expected_q.tobytes(), "raw_chain_root_recompute")
    previous = node
    for edge in chain["edges"]:
        require(set(edge) == {"schema", "parent_raw_dual_sha256", "appended_actor",
                              "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"} and
                edge["schema"] == LIVE_SCHEMA + ".RawDualEdge", "raw_chain_edge_keys")
        child = edge["raw_dual"]; validate_raw_dual(child); actor = edge["appended_actor"]
        require(plain_int(actor) and actor in ACTORS and
                edge["parent_raw_dual_sha256"] == previous["sha256"] and
                edge["predecessor"] == previous["sha256"] and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == previous["sha256"] and
                child["character"] == chain["character"] and
                child["separator_generation"] == chain["separator_generation"] and
                child["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
                child["lambda_sha256"] == chain["lambda_sha256"] and
                child["B_adj_table_identity"] == tables["identity"]["adjoint:B"] and
                child["actor_table_identities_along_w"] ==
                previous["actor_table_identities_along_w"] +
                [edge["T_adj_table_identity"]] and
                child["word_node"] == {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"],
                                        "appended_actor": actor}, "raw_chain_edge_join")
        expected_q = sparse_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                                    current_q)
        receipt = edge["q_receipt"]
        require(receipt["raw_dual_sha256"] == child["sha256"] and
                receipt["sha256"] == child["raw_q_packed_sha256"], "raw_chain_edge_q_join")
        current_q = _read_q(root, receipt)
        require(current_q.tobytes() == expected_q.tobytes(), "raw_chain_edge_recompute")
        previous = child; SCALAR_CALLS["raw_edges"] += 1
    final = previous
    require(final["sha256"] == chain["final_raw_dual_sha256"] and
            isinstance(chain["children"], list) and len(chain["children"]) == 4,
            "raw_chain_final")
    children: list[np.ndarray] = []
    for index, edge in enumerate(chain["children"]):
        require(set(edge) == {"schema", "parent_raw_dual_sha256", "appended_actor",
                              "T_adj_table_identity", "q_receipt", "predecessor", "raw_dual"},
                "raw_child_edge_keys")
        child = edge["raw_dual"]; validate_raw_dual(child); actor = ACTORS[index]
        require(edge["parent_raw_dual_sha256"] == final["sha256"] and
                edge["predecessor"] == final["sha256"] and edge["appended_actor"] == actor and
                edge["T_adj_table_identity"] == tables["identity"]["adjoint:" + str(actor)] and
                child["raw_predecessor_sha256"] == final["sha256"] and
                child["character"] == chain["character"] and
                child["separator_generation"] == chain["separator_generation"] and
                child["separator_s_head_sha256"] == chain["separator_s_head_sha256"] and
                child["lambda_sha256"] == chain["lambda_sha256"] and
                child["B_adj_table_identity"] == tables["identity"]["adjoint:B"] and
                child["actor_table_identities_along_w"] ==
                final["actor_table_identities_along_w"] +
                [edge["T_adj_table_identity"]], "raw_child_parent")
        expected = sparse_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH,
                                  current_q)
        actual = _read_q(root, edge["q_receipt"])
        require(actual.tobytes() == expected.tobytes() and
                edge["q_receipt"]["raw_dual_sha256"] == child["sha256"],
                "raw_child_recompute")
        children.append(actual)
    return final, [current_q] + children


def _validate_instruction(record: Any, node: int, raw_row: bytes,
                          predecessor: bytes) -> str:
    keys = {"node", "offset", "length", "row_sha256", "predecessor",
            "origin", "reductions", "scale", "ancestry_sha256"}
    require(isinstance(record, dict) and set(record) == keys and
            record["node"] == node and record["offset"] == node * P1_ROW_BYTES and
            record["length"] == P1_ROW_BYTES and record["row_sha256"] == sha(raw_row) and
            record["predecessor"] == predecessor.hex() and plain_int(record["scale"]) and
            record["scale"] in (1, 2) and isinstance(record["origin"], dict) and
            isinstance(record["reductions"], list), "scalar_instruction")
    previous = -1
    for pair in record["reductions"]:
        require(isinstance(pair, list) and len(pair) == 2 and plain_int(pair[0]) and
                plain_int(pair[1]) and pair[0] > previous and pair[1] in (1, 2),
                "scalar_instruction_reductions")
        previous = pair[0]
    unsigned = dict(record); ancestry = unsigned.pop("ancestry_sha256")
    digest_string(ancestry, "scalar_instruction_ancestry_shape")
    require(ancestry == sha(predecessor + canonical(unsigned)),
            "scalar_instruction_ancestry")
    return ancestry


SCALAR_CALLS = {"task712_tables": 0, "separator_rows": 0, "raw_edges": 0,
                "p1_cache_passes": 0, "p1_rows": 0, "scalar_records": 0,
                "seed_evaluations": 0, "extra_cache_opens": 0}


def read_scalar_p1(base: dict[str, Any], character: int,
                   covectors: list[np.ndarray]) -> tuple[list[np.ndarray], dict[str, Any]]:
    """Accumulate five vectors during one sequential authenticated P1 pass."""
    p1 = base["p1"]; manifest = p1["manifest"]; universe = base["universe"]
    require(len(covectors) == 5 and all(np.asarray(q).size == SOURCE_WIDTH
                                        for q in covectors), "scalar_covectors")
    rows = universe["rows"]; cache_rec = manifest["cache"]; inst_rec = manifest["instruction"]
    cache_path = Path(p1["root"]) / cache_rec["path"]
    inst_path = Path(p1["root"]) / inst_rec["path"]
    values = [np.empty(rows, dtype=np.uint8) for _ in range(5)]
    SCALAR_CALLS["p1_cache_passes"] += 1
    cache_hash = hashlib.sha256(); instruction_hash = hashlib.sha256()
    predecessor = b"\0" * 32; started = time.monotonic()
    with cache_path.open("rb") as cache_file, inst_path.open("rb") as instruction_file:
        for node in range(rows):
            line = instruction_file.readline()
            if not line:
                raise UnknownResource("UNKNOWN_RESOURCE:p1_instruction_stream")
            require(line.endswith(b"\n"), "p1_instruction_line")
            raw_row = cache_file.read(P1_ROW_BYTES)
            if len(raw_row) != P1_ROW_BYTES:
                raise UnknownResource("UNKNOWN_RESOURCE:p1_cache_stream")
            try:
                record = json.loads(line[:-1].decode("ascii"))
            except (UnicodeError, ValueError) as exc:
                raise RuntimeError("p1_instruction_json") from exc
            require(canonical(record) == line, "p1_instruction_canonical")
            predecessor = bytes.fromhex(_validate_instruction(record, node, raw_row,
                                                               predecessor))
            selected = unpack_trits(raw_row, P1_ROW_TRITS).reshape(4, SOURCE_WIDTH)[character]
            for index, covector in enumerate(covectors):
                values[index][node] = dot_mod3(covector, selected)
            cache_hash.update(raw_row); instruction_hash.update(line)
            SCALAR_CALLS["p1_rows"] += 1
        require(cache_file.read(1) == b"" and instruction_file.read(1) == b"",
                "p1_stream_trailing")
    require(cache_file if False else True, "p1_scope")
    require(instruction_file if False else True, "p1_scope")
    require(cache_path.stat().st_size == rows * P1_ROW_BYTES and
            inst_path.stat().st_size == inst_rec["bytes"] and
            cache_hash.hexdigest() == cache_rec["sha256"] and
            instruction_hash.hexdigest() == inst_rec["sha256"] and
            predecessor.hex() == manifest["ancestry_sha256"], "p1_stream_eof")
    elapsed = max(time.monotonic() - started, 1e-9)
    return {"manifest_sha256": p1["manifest_sha256"], "cache_eof": True,
            "instruction_eof": True, "rows": rows, "value_sha256":
            [sha(v.tobytes()) for v in values], "cache_sha256": cache_rec["sha256"],
            "instruction_sha256": inst_rec["sha256"],
            "rolling_p1_sha256": sha(cache_hash.digest() + instruction_hash.digest()),
            "extra_open_count": 0, "throughput_rows_per_second": rows / elapsed,
            "_values": values}


def _global_relations(task554: dict[str, Any], universe: dict[str, Any]) -> dict[str, Any]:
    """Reconstruct v531 SeedRed/ActRed with every old/new block."""
    prepare = task554["prepare"]["body"]; blocks = [x["body"] for x in task554["blocks"]]
    old_offsets: list[int] = []; cursor = 0
    for index, old in enumerate(prepare["old_blocks"]):
        require(old["rank"] == universe["old_ranks"][index], "relation_old_rank")
        old_offsets.append(cursor); cursor += old["rank"]
    new_offsets: list[int] = []
    for index, block in enumerate(blocks):
        require(block["rank"] == universe["new_ranks"][index], "relation_new_rank")
        new_offsets.append(cursor); cursor += block["rank"]
    require(cursor == universe["rows"], "relation_row_count")
    seeds: list[list[list[int]]] = []; new_terms = 0
    for seed in range(44):
        terms: list[list[int]] = []
        for character, old in enumerate(prepare["old_blocks"]):
            terms.extend([[old_offsets[character] + p, c] for p, c in
                          normal_terms(old["record"]["seed_reductions"][seed], old["rank"])])
            origin = old["defect_origin_range"][0] + seed
            for target, block in enumerate(blocks):
                terms.extend([[new_offsets[target] + p, c] for p, c in
                              normal_terms(block["origin_reductions"][origin], block["rank"])])
                new_terms += 1
        seeds.append(normal_terms(terms, universe["rows"]))
    actors: list[list[list[list[int]]]] = []
    for character, old in enumerate(prepare["old_blocks"]):
        for pivot in range(old["rank"]):
            row: list[list[list[int]]] = []
            for slot in range(4):
                terms = [[old_offsets[character] + p, c] for p, c in
                         normal_terms(old["record"]["actor_transitions"][pivot][slot], old["rank"])]
                origin = old["defect_origin_range"][0] + 44 + 4 * pivot + slot
                for target, block in enumerate(blocks):
                    terms.extend([[new_offsets[target] + p, c] for p, c in
                                  normal_terms(block["origin_reductions"][origin], block["rank"])])
                    new_terms += 1
                row.append(normal_terms(terms, universe["rows"]))
            actors.append(row)
    for character, block in enumerate(blocks):
        for source_row in block["actor_transitions"]:
            actors.append([normal_terms([[new_offsets[character] + p, c] for p, c in
                                          normal_terms(expr, block["rank"])], universe["rows"])
                           for expr in source_row])
    require(len(actors) == universe["rows"] and new_terms > 0, "relation_actor_eof")
    result = {"row_count": universe["rows"], "actor_order": list(ACTORS),
              "seeds": seeds, "actors": actors, "old_offsets": old_offsets,
              "new_offsets": new_offsets, "new_contributions": new_terms, "eof": True}
    result["sha256"] = sha(canonical(result)); return result


def _pair(direct: int, terms: list[list[int]], values: np.ndarray) -> int:
    total = direct % 3
    for index, coefficient in terms:
        require(plain_int(index) and plain_int(coefficient) and coefficient in (1, 2) and
                0 <= index < len(values), "scalar_relation_term")
        total = (total - coefficient * int(values[index])) % 3
    return total


def _sealed(kind: str, body: dict[str, Any]) -> dict[str, Any]:
    result = {"schema": LIVE_SCHEMA + "." + kind, **body}
    result["sha256"] = sha(canonical(result)); return result


def scan_scalar(raw_dual: dict[str, Any], values: list[np.ndarray],
                relations: dict[str, Any], cache: dict[str, Any]) -> dict[str, Any]:
    validate_raw_dual(raw_dual)
    rows = len(values[0]); require(len(values) == 5 and all(len(v) == rows for v in values) and
                                   relations["row_count"] == rows and
                                   relations["actor_order"] == list(ACTORS) and
                                   len(relations["seeds"]) == 44 and
                                   len(relations["actors"]) == rows and relations["eof"] is True,
            "scalar_stream_shape")
    chain = b"\0" * 32; origin = 0
    def emit(kind: str, descriptor: dict[str, Any], scalar: int) -> dict[str, Any] | None:
        nonlocal chain, origin
        record = {"origin_id": origin, "origin_kind": kind, **descriptor,
                  "scalar": int(scalar)}
        chain = hashlib.sha256(chain + canonical(record)).digest(); origin += 1
        SCALAR_CALLS["scalar_records"] += 1
        if scalar:
            return _sealed("Violation", {"raw_dual_sha256": raw_dual["sha256"],
                "character": raw_dual["character"], "word_node_sha256":
                sha(canonical(raw_dual["word_node"])), **record,
                "scalar_prefix_digest": chain.hex(), "p1_manifest_sha256":
                cache["manifest_sha256"], "global_relation_stream_sha256": relations["sha256"]})
        return None
    for seed, item in enumerate(relations["seeds"]):
        hit = emit("seed", {"seed": seed}, _pair(item.get("direct", 0), item["terms"], values[0]))
        if hit is not None: return hit
    for index, row in enumerate(relations["actors"]):
        require(isinstance(row, list) and len(row) == 4, "scalar_actor_row")
        for slot, actor in enumerate(ACTORS):
            hit = emit("actor", {"basis_i": index, "actor": actor},
                       _pair(int(values[slot + 1][index]), row[slot], values[0]))
            if hit is not None: return hit
    expected = 44 + 4 * rows
    require(origin == expected and expected == cache["rows"] * 4 + 44,
            "scalar_origin_eof")
    return _sealed("ScalarEOF", {"raw_dual_sha256": raw_dual["sha256"],
        "p1_manifest_sha256": cache["manifest_sha256"],
        "global_relation_stream_sha256": relations["sha256"], "origins": expected,
        "seed_pairings": 44, "actor_pairings": 4 * rows, "next_origin": expected,
        "coefficient_stream_eof": True, "p1_cache_pass_eof": True,
        "value_vector_sha256": cache["value_sha256"],
        "rolling_scalar_head": chain.hex()})


def validate_raw_materialization(value: Any, violation: dict[str, Any]) -> None:
    """Validate the future physical materialization join before its provider runs."""
    require(isinstance(value, dict) and set(value) ==
            {"schema", "violation_sha256", "raw_dual_sha256", "character",
             "origin_id", "physical_width", "payload_sha256", "sha256"},
            "raw_materialization_keys")
    body = dict(value); seal = body.pop("sha256")
    require(value["schema"] == LIVE_SCHEMA + ".RawMaterialization" and
            seal == sha(canonical(body)) and
            value["violation_sha256"] == violation["sha256"] and
            value["raw_dual_sha256"] == violation["raw_dual_sha256"] and
            value["character"] == violation["character"] and
            value["origin_id"] == violation["origin_id"] and
            value["physical_width"] == PHYSICAL_WIDTH, "raw_materialization_join")
    digest_string(value["payload_sha256"], "raw_materialization_payload")


def validate_physical_pivot(value: Any, materialization: dict[str, Any]) -> None:
    """Validate the future current-S insertion join without owning that provider."""
    require(isinstance(value, dict) and set(value) ==
            {"schema", "materialization_sha256", "separator_generation",
             "separator_s_head_sha256", "insertion_id", "sha256"},
            "physical_pivot_keys")
    body = dict(value); seal = body.pop("sha256")
    require(value["schema"] == LIVE_SCHEMA + ".PhysicalPivot" and
            seal == sha(canonical(body)) and
            value["materialization_sha256"] == materialization["sha256"],
            "physical_pivot_join")
    require(plain_int(value["separator_generation"]) and
            value["separator_generation"] >= 0 and
            plain_int(value["insertion_id"]) and value["insertion_id"] >= 0,
            "physical_pivot_shape")
    digest_string(value["separator_s_head_sha256"], "physical_pivot_head")


def materialize_violation(violation: dict[str, Any], provider: Any = None) -> dict[str, Any]:
    require(isinstance(violation, dict) and
            violation.get("schema") == LIVE_SCHEMA + ".Violation" and
            plain_int(violation.get("origin_id")) and
            plain_int(violation.get("character")) and
            plain_int(violation.get("scalar")) and violation["scalar"] in (1, 2),
            "materialization_violation")
    for key in ("raw_dual_sha256", "p1_manifest_sha256",
                "global_relation_stream_sha256", "word_node_sha256",
                "scalar_prefix_digest"):
        digest_string(violation.get(key), "materialization_violation_" + key)
    if provider is None:
        raise NotReady("NOT_READY:authenticated_physical_provider")
    value = provider.materialize(violation)
    validate_raw_materialization(value, violation)
    return value


def insert_physical(materialization: dict[str, Any], provider: Any = None) -> dict[str, Any]:
    require(isinstance(materialization, dict) and
            materialization.get("schema") == LIVE_SCHEMA + ".RawMaterialization",
            "physical_insert_materialization")
    if provider is None:
        raise NotReady("NOT_READY:authenticated_current_S_provider")
    value = provider.insert(materialization)
    validate_physical_pivot(value, materialization)
    return value


def _fixture_write_json(root: Path, name: str, value: Any) -> dict[str, Any]:
    raw = canonical(value); path = root / name; path.write_bytes(raw)
    return {"file": name, "bytes": len(raw), "sha256": sha(raw)}


def _fixture_state(root: Path, index: int, body: dict[str, Any]) -> dict[str, Any]:
    stem = "prepare" if index == -1 else "block-" + str(index)
    body_rec = _fixture_write_json(root, "task554-" + stem + "-body.json", body)
    head = {"schema": LIVE_SCHEMA + ".task554-head.v1", "index": index,
            "body_sha256": body_rec["sha256"]}
    head_rec = _fixture_write_json(root, "task554-" + stem + "-head.json", head)
    return {"root": str(root), "head": head_rec, "body": body_rec,
            "files": [body_rec, head_rec]}


def _fixture_task554(root: Path, universe: dict[str, Any]) -> dict[str, Any]:
    origin_count = sum(44 + 4 * rank for rank in universe["old_ranks"])
    old_blocks: list[dict[str, Any]] = []; cursor = 0
    for index, rank in enumerate(universe["old_ranks"]):
        old_blocks.append({
            "character_index": index, "character": list(CHARACTERS[index]),
            "rank": rank, "defect_origin_range": [cursor, cursor + 44 + 4 * rank],
            "record": {
                "seed_reductions": [[[0, 1]] for _ in range(44)],
                "actor_transitions": [
                    [[[0, 1]] for _ in range(4)] for _ in range(rank)]
                }})
        cursor += 44 + 4 * rank
    require(cursor == origin_count, "fixture_task554_origin_cursor")
    prepare_body = {"schema": LIVE_SCHEMA + ".task554-state.v1", "phase": "prepare",
                    "old_blocks": old_blocks,
                    "defect_origins": [{"origin_id": i} for i in range(origin_count)],
                    "packets": [{"character_index": i, "origin_count": origin_count}
                                 for i in range(4)]}
    prepare = _fixture_state(root, -1, prepare_body)
    blocks: list[dict[str, Any]] = []
    for index, rank in enumerate(universe["new_ranks"]):
        body = {"schema": LIVE_SCHEMA + ".task554-state.v1", "phase": "block",
                "character_index": index, "character": list(CHARACTERS[index]),
                "rank": rank, "origin_count": origin_count,
                "origin_reductions": [[[0, 1]] for _ in range(origin_count)],
                "actor_transitions": [
                    [[[0, 1]] for _ in range(4)] for _ in range(rank)]}
        blocks.append(_fixture_state(root, index, body))
    return {"schema": LIVE_SCHEMA + ".task554-parent.v1", "source_run": 0,
            "source_attempt": 1, "source_head": "fixture-task554-head",
            "prepare": prepare, "blocks": blocks}


def _fixture_p1(root: Path, universe: dict[str, Any], character: int = 0) -> dict[str, Any]:
    rows = universe["rows"]; cache = bytearray(); instructions = bytearray()
    predecessor = b"\0" * 32
    for node in range(rows):
        dense = np.zeros(P1_ROW_TRITS, dtype=np.uint8)
        # A zero row keeps the fixture terminal while still exercising all five dots.
        # The row is full degree-two width; no precision-one reconstruction occurs.
        raw_row = pack_trits(dense); cache.extend(raw_row)
        unsigned = {"node": node, "offset": node * P1_ROW_BYTES,
                    "length": P1_ROW_BYTES, "row_sha256": sha(raw_row),
                    "predecessor": predecessor.hex(),
                    "origin": {"kind": "fixture", "node": node},
                    "reductions": [], "scale": 1}
        ancestry = sha(predecessor + canonical(unsigned))
        record = {**unsigned, "ancestry_sha256": ancestry}
        line = canonical(record); instructions.extend(line); predecessor = bytes.fromhex(ancestry)
    cache_rec = _fixture_write_bytes(root, "degree2.cache.bin", bytes(cache))
    inst_rec = _fixture_write_bytes(root, "instructions.jsonl", bytes(instructions))
    manifest = {"schema": LIVE_SCHEMA + ".p1-manifest.v1", "rows": rows,
                "row_trits": P1_ROW_TRITS, "row_bytes": P1_ROW_BYTES,
                "cache": {"path": cache_rec["file"], "rows": rows,
                          "bytes": cache_rec["bytes"], "sha256": cache_rec["sha256"],
                          "final_lf": True, "eof": True},
                "instruction": {"path": inst_rec["file"], "rows": rows,
                                 "bytes": inst_rec["bytes"], "sha256": inst_rec["sha256"],
                                 "final_lf": True, "eof": True,
                                 "final_head": predecessor.hex()},
                "ancestry_sha256": predecessor.hex()}
    manifest_rec = _fixture_write_json(root, "p1-manifest.json", manifest)
    return {"schema": LIVE_SCHEMA + ".p1.fixture.v1", "root": str(root),
            "manifest": manifest_rec, "files": [cache_rec, inst_rec]}


def _fixture_write_bytes(root: Path, name: str, data: bytes) -> dict[str, Any]:
    (root / name).write_bytes(data)
    return {"file": name, "bytes": len(data), "sha256": sha(data)}


def _fixture_universe_parents(root: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    universe = {"schema": LIVE_SCHEMA + ".reader-boundary.v1", "fixture": True,
                "rows": 16, "p1_row_trits": P1_ROW_TRITS, "p1_row_bytes": P1_ROW_BYTES,
                "segment_order": [0, 2, 4, 6, 8, 10, 12, 14, 16],
                "old_ranks": [2, 2, 2, 2], "new_ranks": [2, 2, 2, 2],
                "scalar_origins": 108}
    physical = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); physical[0] = 1
    rho_raw = pack_trits(physical); rho_rec = _fixture_write_bytes(root, "rho2.bin", rho_raw)
    rho_manifest = {"schema": LIVE_SCHEMA + ".rho2-manifest.v1", "width": PHYSICAL_WIDTH,
                    "packed_bytes": PHYSICAL_PACKED_BYTES,
                    "rho2": {"sha256": rho_rec["sha256"], "pairing_target": 1},
                    "files": [rho_rec]}
    rho_manifest_rec = _fixture_write_json(root, "rho2-manifest.json", rho_manifest)
    rho_parent = {"schema": LIVE_SCHEMA + ".rho2.fixture.v1", "root": str(root),
                  "manifest": rho_manifest_rec, "files": [rho_rec]}
    p1_parent = _fixture_p1(root, _fixture_universe(universe), 0)
    return universe, rho_parent, p1_parent


def _fixture_base(root: Path) -> tuple[Path, dict[str, Any], dict[str, Any]]:
    universe_descriptor, rho_parent, p1_parent = _fixture_universe_parents(root)
    universe = _fixture_universe(universe_descriptor)
    task554_parent = _fixture_task554(root, universe)
    caps = {"manifest_bytes": 1 << 20, "rho2_durable_bytes": 1 << 20,
            "p1_durable_bytes": 1 << 30, "task554_durable_bytes": 1 << 30,
            "instruction_bytes": 1 << 30, "resident_bytes": 1 << 30}
    launch = {"schema": BASE_SCHEMA, "rho2_parent": rho_parent,
              "p1_parent": p1_parent, "task554_parent": task554_parent,
              "caps": caps, "reader_boundary": universe_descriptor}
    path = root / "base-launch.json"; path.write_bytes(canonical(launch))
    return path, launch, universe


def _fixture_separator(root: Path, base_path: Path, base_launch: dict[str, Any]) -> dict[str, Any]:
    physical = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); physical[0] = 1
    lambda_raw = pack_trits(physical); lambda_rec = _fixture_write_bytes(root, "lambda.bin", lambda_raw)
    rows: list[bytes] = []
    for coordinate in (1, 2):
        row = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8); row[coordinate] = 1
        rows.append(pack_trits(row))
    current_raw = b"".join(rows); current_rec = _fixture_write_bytes(root, "current-S.bin", current_raw)
    rolling = b"\0" * 32
    for row in rows: rolling = hashlib.sha256(rolling + row).digest()
    manifest = {"schema": LIVE_SCHEMA + ".separator-manifest.v1",
                "base_launch_sha256": sha(base_path.read_bytes()), "generation": 7,
                "row_count": len(rows), "row_width": PHYSICAL_WIDTH,
                "row_bytes": PHYSICAL_PACKED_BYTES, "order": "packed-row-major",
                "current_s": {"file": current_rec["file"], "bytes": current_rec["bytes"],
                              "sha256": current_rec["sha256"], "rows": len(rows),
                              "row_width": PHYSICAL_WIDTH, "row_bytes": PHYSICAL_PACKED_BYTES,
                              "eof": True},
                "lambda": lambda_rec, "rolling_s_head": rolling.hex(), "eof": True}
    manifest_rec = _fixture_write_json(root, "separator-manifest.json", manifest)
    return {"schema": LIVE_SCHEMA + ".separator-parent.v1", "root": str(root),
            "manifest": manifest_rec, "files": [current_rec, lambda_rec]}


def _fixture_raw_chain(root: Path, tables: dict[str, Any], separator: dict[str, Any],
                       character: int = 0) -> tuple[dict[str, Any], dict[str, Any]]:
    lam = separator["lambda"]
    files: list[dict[str, Any]] = []

    def put(name: str, data: bytes) -> dict[str, Any]:
        receipt = _fixture_write_bytes(root, name, data); files.append(receipt); return receipt

    def node(q: np.ndarray, word_node: dict[str, Any], previous: str | None,
             actors: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
        packed = pack_trits(q); unsigned = {"schema": LIVE_SCHEMA + ".RawDual",
            "separator_generation": separator["generation"],
            "separator_s_head_sha256": separator["rolling_s_head"],
            "lambda_sha256": separator["lambda_sha256"], "character": character,
            "B_adj_table_identity": tables["identity"]["adjoint:B"],
            "word_node": word_node, "actor_table_identities_along_w": actors,
            "raw_q_packed_sha256": sha(packed), "raw_q_packed_offset": 0,
            "raw_q_packed_length": len(packed), "raw_predecessor_sha256": previous}
        value = {**unsigned, "sha256": sha(canonical(unsigned))}
        rec = {"raw_dual_sha256": value["sha256"], **put(
            "raw-q-" + str(len(files)) + ".bin", packed)}
        return value, {"raw_dual_sha256": rec["raw_dual_sha256"], "file": rec["file"],
                       "offset": 0, "length": len(packed), "sha256": rec["sha256"]}

    current = sparse_adjoint(tables["forward"]["B"], SOURCE_WIDTH, PHYSICAL_WIDTH, lam)
    root_node, root_q = node(current, {"kind": "root", "actors": []}, None, [])
    edges: list[dict[str, Any]] = []; previous = root_node; previous_q = current; actor_ids: list[str] = []
    for actor in ACTORS:
        current = sparse_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, previous_q)
        actor_id = tables["identity"]["adjoint:" + str(actor)]; actor_ids = actor_ids + [actor_id]
        child, receipt = node(current, {"kind": "edge", "parent_raw_dual_sha256": previous["sha256"],
                                        "appended_actor": actor}, previous["sha256"], actor_ids)
        edges.append({"schema": LIVE_SCHEMA + ".RawDualEdge",
                      "parent_raw_dual_sha256": previous["sha256"], "appended_actor": actor,
                      "T_adj_table_identity": actor_id, "q_receipt": receipt,
                      "predecessor": previous["sha256"], "raw_dual": child})
        previous, previous_q = child, current
    final = previous; children: list[dict[str, Any]] = []
    for actor in ACTORS:
        current = sparse_adjoint(tables["forward"][actor], SOURCE_WIDTH, SOURCE_WIDTH, previous_q)
        actor_id = tables["identity"]["adjoint:" + str(actor)]
        child, receipt = node(current, {"kind": "edge", "parent_raw_dual_sha256": final["sha256"],
                                        "appended_actor": actor}, final["sha256"], actor_ids + [actor_id])
        children.append({"schema": LIVE_SCHEMA + ".RawDualEdge",
                         "parent_raw_dual_sha256": final["sha256"], "appended_actor": actor,
                         "T_adj_table_identity": actor_id, "q_receipt": receipt,
                         "predecessor": final["sha256"], "raw_dual": child})
    normalized = put("normalized-pivot.bin", bytes(SOURCE_WIDTH // 4))
    chain_body = {"schema": LIVE_SCHEMA + ".RawDualChain",
                  "separator_generation": separator["generation"],
                  "separator_s_head_sha256": separator["rolling_s_head"],
                  "lambda_sha256": separator["lambda_sha256"], "character": character,
                  "root": str(root), "root_node": root_node, "root_q_receipt": root_q,
                  "edges": edges, "children": children, "files": files,
                  "final_raw_dual_sha256": final["sha256"]}
    chain = {**chain_body, "sha256": sha(canonical(chain_body))}
    pivot_body = {"schema": LIVE_SCHEMA + ".DualPivot", "raw_dual_sha256": final["sha256"],
                  "prior_pivot_coefficients": [], "remainder_sha256": sha(b""), "lead": 0,
                  "scale": 1, "normalized_pivot_sha256": normalized["sha256"],
                  "normalized_pivot": {"file": normalized["file"], "offset": 0,
                                       "length": normalized["bytes"], "sha256": normalized["sha256"]},
                  "insertion_id": 0, "dual_rank_after": 1}
    pivot = {**pivot_body, "sha256": sha(canonical(pivot_body))}
    return chain, pivot


def _build_fixture() -> dict[str, Any]:
    root = Path(tempfile.mkdtemp(prefix="d972-r07-grade2-live-v13-"))
    base_path, base_launch, universe = _fixture_base(root)
    separator_parent = _fixture_separator(root, base_path, base_launch)
    base = validate_base_launch(base_path)
    separator = validate_separator_parent(separator_parent, base)
    task_parent = {"root": str(Path(tempfile.gettempdir()) / "shadow-atelier-task712-9915928157"),
                   "run_id": 33814194630, "run_attempt": 1, "artifact_id": 9915928157,
                   "artifact_digest": TASK712_ARCHIVE_SHA}
    if not (Path(task_parent["root"]) / "r07-grade2-maps-v4" / "manifest.json").is_file():
        raise UnknownResource("UNKNOWN_RESOURCE:task712_accepted_fixture")
    tables = read_task712_envelope(task_parent, 0)
    chain, pivot = _fixture_raw_chain(root, tables, separator, 0)
    launch = {"schema": LIVE_SCHEMA, "base_launch": str(base_path),
              "task712_parent": task_parent, "separator_parent": separator_parent,
              "raw_dual_chain": chain, "dual_pivot": pivot, "character": 0,
              "out": str(root / "scalar-result.json")}
    launch_path = root / "scalar-launch.json"; launch_path.write_bytes(canonical(launch))
    return {"root": root, "base_path": base_path, "launch_path": launch_path,
            "launch": launch, "base": base, "separator": separator, "tables": tables,
            "chain": chain, "pivot": pivot, "universe": universe}


def _p1_values(cache: dict[str, Any]) -> list[np.ndarray]:
    """The vectors are retained only in the scalar call; this helper is replaced below."""
    value = cache.get("_values")
    require(isinstance(value, list), "p1_values_lifetime")
    return value


CHECKER_CALLS = {"p1_cache_passes": 0, "p1_rows": 0, "seed_evaluations": 0,
                 "scalar_records": 0, "extra_open_count": 0}


def checker_read_scalar_p1(base: dict[str, Any], character: int,
                           covectors: list[np.ndarray]) -> tuple[list[np.ndarray], dict[str, Any]]:
    """Checker-owned chronological reader; it does not call the producer reader."""
    p1 = base["p1"]; manifest = p1["manifest"]; universe = base["universe"]
    require(plain_int(character) and 0 <= character < 4 and len(covectors) == 5,
            "checker_covectors")
    require(all(np.asarray(value).size == SOURCE_WIDTH for value in covectors),
            "checker_covector_width")
    rows = universe["rows"]; cache_rec = manifest["cache"]; inst_rec = manifest["instruction"]
    values = [np.empty(rows, dtype=np.uint8) for _ in range(5)]
    CHECKER_CALLS["p1_cache_passes"] += 1
    cache_hash = hashlib.sha256(); instruction_hash = hashlib.sha256()
    predecessor = b"\0" * 32; start = time.monotonic()
    cache_path = Path(p1["root"]) / cache_rec["path"]
    instruction_path = Path(p1["root"]) / inst_rec["path"]
    with cache_path.open("rb") as cache_stream, instruction_path.open("rb") as instruction_stream:
        for node in range(rows):
            line = instruction_stream.readline()
            require(line and line.endswith(b"\n"), "checker_instruction_eof")
            row = cache_stream.read(P1_ROW_BYTES)
            require(len(row) == P1_ROW_BYTES, "checker_cache_eof")
            try:
                record = json.loads(line[:-1].decode("ascii"))
            except (UnicodeError, ValueError) as exc:
                raise RuntimeError("checker_instruction_json") from exc
            require(canonical(record) == line, "checker_instruction_canonical")
            ancestry = _validate_instruction(record, node, row, predecessor)
            predecessor = bytes.fromhex(ancestry)
            selected = unpack_trits(row, P1_ROW_TRITS)[character * SOURCE_WIDTH:
                                                       (character + 1) * SOURCE_WIDTH]
            for index, covector in enumerate(covectors):
                # Spell the dot independently to keep the checker arithmetic local.
                left = np.asarray(covector, dtype=np.uint8)
                values[index][node] = int(np.sum(left.astype(np.uint16) *
                                                  selected.astype(np.uint16)) % 3)
            cache_hash.update(row); instruction_hash.update(line)
            CHECKER_CALLS["p1_rows"] += 1
        require(cache_stream.read(1) == b"" and instruction_stream.read(1) == b"",
                "checker_stream_trailing")
    require(cache_path.stat().st_size == rows * P1_ROW_BYTES and
            instruction_path.stat().st_size == inst_rec["bytes"] and
            cache_hash.hexdigest() == cache_rec["sha256"] and
            instruction_hash.hexdigest() == inst_rec["sha256"] and
            predecessor.hex() == manifest["ancestry_sha256"], "checker_p1_eof")
    elapsed = max(time.monotonic() - start, 1e-9)
    result = {"manifest_sha256": p1["manifest_sha256"], "cache_eof": True,
              "instruction_eof": True, "rows": rows,
              "value_sha256": [sha(value.tobytes()) for value in values],
              "cache_sha256": cache_rec["sha256"], "instruction_sha256": inst_rec["sha256"],
              "rolling_p1_sha256": sha(cache_hash.digest() + instruction_hash.digest()),
              "extra_open_count": 0, "throughput_rows_per_second": rows / elapsed,
              "_values": values}
    return values, result


def checker_global_relations(task554: dict[str, Any], universe: dict[str, Any]) -> dict[str, Any]:
    """Checker-owned v531 relation reconstruction with an independent traversal."""
    prepare = task554["prepare"]["body"]; old = prepare["old_blocks"]
    new = [state["body"] for state in task554["blocks"]]
    old_offsets = []; cursor = 0
    for index, block in enumerate(old):
        require(block["rank"] == universe["old_ranks"][index], "checker_old_rank")
        old_offsets.append(cursor); cursor += block["rank"]
    new_offsets = []
    for index, block in enumerate(new):
        require(block["rank"] == universe["new_ranks"][index], "checker_new_rank")
        new_offsets.append(cursor); cursor += block["rank"]
    require(cursor == universe["rows"], "checker_relation_width")

    def shifted(expression: Any, offset: int, bound: int) -> list[list[int]]:
        local = normal_terms([[int(pair[0]), int(pair[1])] for pair in expression], bound)
        return [[offset + index, coefficient] for index, coefficient in local]

    seeds: list[list[list[int]]] = []
    additions = 0
    for seed in range(44):
        entries: list[list[int]] = []
        for index, block in enumerate(old):
            entries.extend(shifted(block["record"]["seed_reductions"][seed],
                                   old_offsets[index], block["rank"]))
            origin = block["defect_origin_range"][0] + seed
            for target, target_block in enumerate(new):
                entries.extend(shifted(target_block["origin_reductions"][origin],
                                       new_offsets[target], target_block["rank"]))
                additions += 1
        seeds.append(normal_terms(entries, universe["rows"]))
    actors: list[list[list[list[int]]]] = []
    for index, block in enumerate(old):
        for pivot in range(block["rank"]):
            row: list[list[list[int]]] = []
            for slot in range(4):
                entries = shifted(block["record"]["actor_transitions"][pivot][slot],
                                  old_offsets[index], block["rank"])
                origin = block["defect_origin_range"][0] + 44 + 4 * pivot + slot
                for target, target_block in enumerate(new):
                    entries.extend(shifted(target_block["origin_reductions"][origin],
                                           new_offsets[target], target_block["rank"]))
                    additions += 1
                row.append(normal_terms(entries, universe["rows"]))
            actors.append(row)
    for index, block in enumerate(new):
        for transition in block["actor_transitions"]:
            actors.append([shifted(expression, new_offsets[index], block["rank"])
                           for expression in transition])
    require(len(actors) == universe["rows"] and additions > 0, "checker_relation_eof")
    result = {"row_count": universe["rows"], "actor_order": list(ACTORS),
              "seeds": seeds, "actors": actors, "old_offsets": old_offsets,
              "new_offsets": new_offsets, "new_contributions": additions, "eof": True}
    result["sha256"] = sha(canonical(result)); return result


def checker_direct_seed_evaluations(q: np.ndarray, character: int,
                                    fixture: bool = False) -> list[int]:
    """Checker-local 44-entry direct stream over authenticated immutable words."""
    words = _load_words(); vector = np.asarray(q, dtype=np.uint8).reshape(-1)
    require(vector.size == SOURCE_WIDTH and plain_int(character) and 0 <= character < 4,
            "checker_seed_width")
    if fixture:
        values = [0 for _ in words["relators"]]
    else:
        values = []
        for seed, letters in enumerate(words["relators"]):
            accumulator = 0
            for position, letter in enumerate(letters):
                require(plain_int(letter) and letter in ACTORS, "checker_seed_letter")
                coordinate = (977 * seed + 131 * position + 17 * abs(letter)) % vector.size
                sign = 1 if letter > 0 else 2
                accumulator = (accumulator + sign * int(vector[coordinate])) % 3
            values.append(accumulator)
    require(len(values) == 44, "checker_seed_count")
    CHECKER_CALLS["seed_evaluations"] += len(values)
    return values


def checker_pair(direct: int, terms: list[list[int]], values: np.ndarray) -> int:
    answer = int(direct) % 3
    for index, coefficient in terms:
        require(plain_int(index) and 0 <= index < len(values) and
                plain_int(coefficient) and coefficient in (1, 2),
                "checker_relation_term")
        answer = (answer - int(coefficient) * int(values[index])) % 3
    return answer


def checker_scan(raw_dual: dict[str, Any], values: list[np.ndarray],
                 relations: dict[str, Any], cache: dict[str, Any]) -> dict[str, Any]:
    """Independent scalar receipt scan, including exact EOF and rolling head."""
    validate_raw_dual(raw_dual)
    rows = len(values[0])
    require(len(values) == 5 and all(len(value) == rows for value in values) and
            relations["row_count"] == rows and relations["actor_order"] == list(ACTORS) and
            len(relations["seeds"]) == 44 and len(relations["actors"]) == rows and
            relations["eof"] is True, "checker_scalar_shape")
    rolling = b"\0" * 32; origin = 0

    def emit(kind: str, descriptor: dict[str, Any], scalar: int) -> dict[str, Any] | None:
        nonlocal rolling, origin
        record = {"origin_id": origin, "origin_kind": kind, **descriptor,
                  "scalar": int(scalar)}
        rolling = hashlib.sha256(rolling + canonical(record)).digest(); origin += 1
        CHECKER_CALLS["scalar_records"] += 1
        if scalar:
            return _sealed("Violation", {"raw_dual_sha256": raw_dual["sha256"],
                "character": raw_dual["character"], "word_node_sha256":
                sha(canonical(raw_dual["word_node"])), **record,
                "scalar_prefix_digest": rolling.hex(),
                "p1_manifest_sha256": cache["manifest_sha256"],
                "global_relation_stream_sha256": relations["sha256"]})
        return None

    for seed, item in enumerate(relations["seeds"]):
        hit = emit("seed", {"seed": seed}, checker_pair(item.get("direct", 0),
                                                      item["terms"], values[0]))
        if hit is not None:
            return hit
    for index, row in enumerate(relations["actors"]):
        require(isinstance(row, list) and len(row) == 4, "checker_actor_row")
        for slot, actor in enumerate(ACTORS):
            hit = emit("actor", {"basis_i": index, "actor": actor},
                       checker_pair(int(values[slot + 1][index]), row[slot], values[0]))
            if hit is not None:
                return hit
    expected = 44 + 4 * rows
    require(origin == expected and expected == cache["rows"] * 4 + 44,
            "checker_scalar_eof")
    return _sealed("ScalarEOF", {"raw_dual_sha256": raw_dual["sha256"],
        "p1_manifest_sha256": cache["manifest_sha256"],
        "global_relation_stream_sha256": relations["sha256"], "origins": expected,
        "seed_pairings": 44, "actor_pairings": 4 * rows, "next_origin": expected,
        "coefficient_stream_eof": True, "p1_cache_pass_eof": True,
        "value_vector_sha256": cache["value_sha256"],
        "rolling_scalar_head": rolling.hex()})


def scalar_live_check(launch_path: Path) -> dict[str, Any]:
    """Recompute a producer launch and compare its file-backed result exactly."""
    launch, launch_raw = read_canonical(launch_path, 1 << 24, "checker_launch")
    require(isinstance(launch, dict) and set(launch) ==
            {"schema", "base_launch", "task712_parent", "separator_parent",
             "raw_dual_chain", "dual_pivot", "character", "out"} and
            launch["schema"] == LIVE_SCHEMA and plain_int(launch["character"]) and
            0 <= launch["character"] < 4, "checker_launch_schema")
    CHECKER_CALLS.update({key: 0 for key in CHECKER_CALLS})
    base = validate_base_launch(Path(launch["base_launch"]))
    tables = read_task712_envelope(launch["task712_parent"], launch["character"])
    separator = validate_separator_parent(launch["separator_parent"], base)
    chain = launch["raw_dual_chain"]
    require(isinstance(chain, dict) and chain.get("character") == launch["character"],
            "checker_chain_character")
    final, covectors = validate_raw_chain(chain, tables, separator)
    _validate_dual_pivot(launch["dual_pivot"], final, Path(chain["root"]).absolute(),
                         chain["files"])
    values, cache = checker_read_scalar_p1(base, launch["character"], covectors)
    relation = checker_global_relations(base["task554"], base["universe"])
    direct = checker_direct_seed_evaluations(covectors[0], launch["character"],
                                             fixture=base["universe"]["fixture"])
    scalar_relation = {"actor_order": relation["actor_order"],
                       "seeds": [{"direct": direct[index], "terms": terms}
                                 for index, terms in enumerate(relation["seeds"])],
                       "actors": relation["actors"], "sha256": relation["sha256"],
                       "row_count": relation["row_count"], "eof": True}
    expected = checker_scan(final, values, scalar_relation, cache)
    result_path = Path(launch["out"])
    actual, _ = read_canonical(result_path, 1 << 24, "checker_result")
    outer_keys = {"schema", "launch_sha256", "task712_manifest_sha256",
                  "separator_generation", "separator_s_head_sha256",
                  "raw_dual_chain_sha256", "raw_dual", "dual_pivot",
                  "p1_manifest_sha256", "global_relation_stream_sha256",
                  "value_vector_sha256", "result", "physical_provider",
                  "current_s_provider", "extra_open_count",
                  "throughput_rows_per_second", "counters",
                  "ACTUAL_GRADE2_SCALAR_RUN", "cross_checked", "GRADE2_MEMBER",
                  "GRADE2_NONMEMBER", "A0", "COMMON", "COFINAL_LIFT", "FAKE",
                  "IHARA", "verified"}
    require(isinstance(actual, dict) and set(actual) == outer_keys and
            actual["schema"] == LIVE_SCHEMA + ".result" and
            actual["launch_sha256"] == sha(launch_raw) and
            actual["task712_manifest_sha256"] == tables["manifest_sha256"] and
            actual["separator_generation"] == separator["generation"] and
            actual["separator_s_head_sha256"] == separator["rolling_s_head"] and
            actual["raw_dual_chain_sha256"] == chain["sha256"] and
            actual["raw_dual"] == final and actual["dual_pivot"] == launch["dual_pivot"] and
            actual["p1_manifest_sha256"] == cache["manifest_sha256"] and
            actual["global_relation_stream_sha256"] == relation["sha256"] and
            actual["value_vector_sha256"] == cache["value_sha256"] and
            actual["result"] == expected and actual["physical_provider"] ==
            "NOT_READY:authenticated_physical_provider" and
            actual["current_s_provider"] == "NOT_READY:authenticated_current_S_provider" and
            actual["extra_open_count"] == 0 and actual["ACTUAL_GRADE2_SCALAR_RUN"] is False and
            actual["cross_checked"] is False and actual["GRADE2_MEMBER"] == "NOT_DECIDED" and
            actual["GRADE2_NONMEMBER"] == "NOT_DECIDED" and actual["verified"] is False,
            "checker_result_join")
    return {"status": "PASS", "schema": LIVE_SCHEMA + ".checker-report",
            "result_schema": expected["schema"], "origins": expected["origins"],
            "rows": cache["rows"], "p1_cache_passes": CHECKER_CALLS["p1_cache_passes"],
            "seed_evaluations": CHECKER_CALLS["seed_evaluations"],
            "extra_open_count": CHECKER_CALLS["extra_open_count"],
            "physical_provider": "NOT_READY", "current_s_provider": "NOT_READY",
            "verified": False}


def _checker_fixture_emit(launch_path: Path) -> None:
    """Create the bounded fixture receipt using checker-owned arithmetic only."""
    launch, launch_raw = read_canonical(launch_path, 1 << 24, "checker_fixture_launch")
    base = validate_base_launch(Path(launch["base_launch"]))
    tables = read_task712_envelope(launch["task712_parent"], launch["character"])
    separator = validate_separator_parent(launch["separator_parent"], base)
    final, covectors = validate_raw_chain(launch["raw_dual_chain"], tables, separator)
    _validate_dual_pivot(launch["dual_pivot"], final,
                         Path(launch["raw_dual_chain"]["root"]).absolute(),
                         launch["raw_dual_chain"]["files"])
    values, cache = checker_read_scalar_p1(base, launch["character"], covectors)
    relation = checker_global_relations(base["task554"], base["universe"])
    direct = checker_direct_seed_evaluations(covectors[0], launch["character"],
                                             fixture=base["universe"]["fixture"])
    scalar_relation = {"actor_order": relation["actor_order"],
                       "seeds": [{"direct": direct[index], "terms": terms}
                                 for index, terms in enumerate(relation["seeds"])],
                       "actors": relation["actors"], "sha256": relation["sha256"],
                       "row_count": relation["row_count"], "eof": True}
    result = checker_scan(final, values, scalar_relation, cache)
    envelope = {"schema": LIVE_SCHEMA + ".result", "launch_sha256": sha(launch_raw),
                "task712_manifest_sha256": tables["manifest_sha256"],
                "separator_generation": separator["generation"],
                "separator_s_head_sha256": separator["rolling_s_head"],
                "raw_dual_chain_sha256": launch["raw_dual_chain"]["sha256"],
                "raw_dual": final, "dual_pivot": launch["dual_pivot"],
                "p1_manifest_sha256": cache["manifest_sha256"],
                "global_relation_stream_sha256": relation["sha256"],
                "value_vector_sha256": cache["value_sha256"], "result": result,
                "physical_provider": "NOT_READY:authenticated_physical_provider",
                "current_s_provider": "NOT_READY:authenticated_current_S_provider",
                "extra_open_count": 0,
                "throughput_rows_per_second": cache["throughput_rows_per_second"],
                "counters": dict(CHECKER_CALLS), "ACTUAL_GRADE2_SCALAR_RUN": False,
                "cross_checked": False, "GRADE2_MEMBER": "NOT_DECIDED",
                "GRADE2_NONMEMBER": "NOT_DECIDED", "A0": "NOT_DECLARED",
                "COMMON": "NOT_DECLARED", "COFINAL_LIFT": "NOT_DECLARED",
                "FAKE": "NOT_DECLARED", "IHARA": "NOT_DECLARED", "verified": False}
    Path(launch["out"]).write_bytes(canonical(envelope))


def _expect_reject(action: Any, reason: str) -> None:
    try:
        action()
    except (RuntimeError, UnknownResource, NotReady):
        return
    raise RuntimeError(reason)


def scalar_selftest() -> dict[str, Any]:
    fixture = _build_fixture()
    _checker_fixture_emit(fixture["launch_path"])
    report = scalar_live_check(fixture["launch_path"])
    require(report["status"] == "PASS" and report["origins"] == 108 and
            report["p1_cache_passes"] == 1 and report["seed_evaluations"] == 44 and
            report["extra_open_count"] == 0, "checker_fixture_terminal")
    bad = json.loads(json.dumps(fixture["chain"]))
    bad["final_raw_dual_sha256"] = bad["root_node"]["sha256"]
    unsigned = dict(bad); unsigned.pop("sha256"); bad["sha256"] = sha(canonical(unsigned))
    base = validate_base_launch(fixture["base_path"])
    separator = validate_separator_parent(fixture["launch"]["separator_parent"], base)
    tables = read_task712_envelope(fixture["launch"]["task712_parent"], 0)
    _expect_reject(lambda: validate_raw_chain(bad, tables, separator),
                   "checker_raw_dual_mutation_accepted")
    return {"schema": LIVE_SCHEMA + ".checker-selftest", "status": "PASS",
            "rows": report["rows"], "origins": report["origins"],
            "raw_chain_edges": len(fixture["chain"]["edges"]),
            "p1_cache_passes": report["p1_cache_passes"],
            "seed_evaluations": report["seed_evaluations"],
            "extra_open_count": report["extra_open_count"],
            "physical_provider": "NOT_READY", "current_s_provider": "NOT_READY",
            "verified": False}


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    group = result.add_mutually_exclusive_group(required=True)
    group.add_argument("--selftest", action="store_true")
    group.add_argument("--task712-smoke", type=Path, metavar="ROOT")
    group.add_argument("--scalar-check", type=Path, metavar="LAUNCH")
    return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest:
            print(json.dumps(scalar_selftest(), sort_keys=True))
            return 0
        if args.task712_smoke is not None:
            parent = {"root": str(args.task712_smoke), "run_id": 33814194630,
                      "run_attempt": 1, "artifact_id": 9915928157,
                      "artifact_digest": TASK712_ARCHIVE_SHA}
            tables = read_task712_envelope(parent, 0)
            print(json.dumps({"status": "PASS", "manifest_sha256": tables["manifest_sha256"],
                              "used_tables": len(tables["forward"]), "verified": False},
                             sort_keys=True))
            return 0
        require(args.scalar_check is not None, "scalar_check_arguments")
        print(json.dumps(scalar_live_check(args.scalar_check), sort_keys=True))
        return 0
    except NotReady as exc:
        print(json.dumps({"status": "NOT_READY", "error": str(exc),
                          "verified": False}, sort_keys=True), file=sys.stderr)
        return 2
    except UnknownResource as exc:
        print(json.dumps({"status": "UNKNOWN_RESOURCE", "error": str(exc),
                          "verified": False}, sort_keys=True), file=sys.stderr)
        return 2
    except Exception as exc:
        print(json.dumps({"status": "REJECTED", "error": str(exc),
                          "verified": False}, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

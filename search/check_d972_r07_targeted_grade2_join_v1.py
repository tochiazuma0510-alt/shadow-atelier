#!/usr/bin/env python3
"""Independent checker for the targeted grade-two join prefix.

The checker deliberately repeats the compact parent gates instead of
importing the producer.  It accepts no producer-only terminal and never
turns an absent physical-to-instruction map into a negative result.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

import numpy as np


SCHEMA = "d972.r07.targeted-grade2-join.v1"
RHO2_SCHEMA = "d972.r07.a0.fresh-precision2-endpoint-signature.v5"
RHO2_MARKER = "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V5_CANDIDATE"
RHO2_CHECKER_MARKER = "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V6_CHECKER_PASS"
P1_SCHEMA = "d972.r07.canonical-p1-dag-degree2-lift.v6"
P1_STATUS = "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE"
JOIN_KEY_SCHEMA = "d972.r07.targeted-grade2-join-key.v1"
PHYSICAL_WIDTH = 48_384
PHYSICAL_PACKED_BYTES = 12_096
PHYSICAL_LOWER_WIDTH = 32_260
P1_ROWS = 8_059
P1_ROW_WIDTH = 145_152
P1_ROW_BYTES = 36_288
P1_CACHE_BYTES = P1_ROWS * P1_ROW_BYTES
ORDER = (0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059)
ACTORS = (1, -1, 2, -2)
CHARACTERS = ((0, 0), (0, 1), (1, 0), (1, 1))
MONOMIALS = ((2, 0, 0), (1, 1, 0), (1, 0, 1),
             (0, 2, 0), (0, 1, 1), (0, 0, 2))
RHO2_FILES = {
    "rho2_packed": "rho2.bin",
    "rho2_dense": "rho2-dense.bin",
    "lower_dense": "lower-dense.bin",
    "target_dense": "target-dense.bin",
    "path_signatures": "path-signatures.json",
    "signature_buckets": "signature-buckets.json",
    "roots": "authenticated-roots.json",
}
RHO2_FALSE_FLAGS = {
    "direct_occurrence_replay": False,
    "next_degree2_residual": None,
    "grade2_MEMBER": False,
    "grade2_NONMEMBER": False,
    "A0": False,
    "ORDER_54432": False,
    "full_Q0": False,
    "COMMON": False,
    "cofinal_lift": False,
    "FAKE": False,
    "IHARA": False,
    "cross_checked": False,
    "verified": False,
}
P1_FALSE_FLAGS = {"A0": False, "COMMON": False, "FAKE": False,
                  "IHARA": False, "verified": False}


class NotReady(RuntimeError):
    pass


class UnknownResource(RuntimeError):
    pass


def bad(reason: str) -> None:
    raise RuntimeError(reason)


def need(condition: bool, reason: str) -> None:
    if not condition:
        bad(reason)


def is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def digest(value: Any, reason: str) -> None:
    need(isinstance(value, str) and len(value) == 64 and
         all(char in "0123456789abcdef" for char in value), reason)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canon(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def regular(path: Path) -> os.stat_result:
    info = path.lstat()
    need(not path.is_symlink() and path.is_file(), "unsafe_file:" + str(path))
    return info


def read_json(path: Path, cap: int, reason: str) -> tuple[dict[str, Any], bytes]:
    info = regular(path)
    if info.st_size > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    raw = path.read_bytes()
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError(reason + ":json") from exc
    need(isinstance(value, dict) and canon(value) == raw,
         reason + ":canonical")
    return value, raw


def read_receipt(root: Path, rec: Any, cap: int, reason: str) -> bytes:
    need(isinstance(rec, dict) and set(rec) == {"file", "bytes", "sha256"},
         reason + ":receipt")
    name = rec["file"]
    need(isinstance(name, str) and name and Path(name).name == name,
         reason + ":name")
    need(is_int(rec["bytes"]) and rec["bytes"] >= 0,
         reason + ":bytes")
    digest(rec["sha256"], reason + ":digest_shape")
    if rec["bytes"] > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    path = root / name
    info = regular(path)
    need(info.st_size == rec["bytes"], reason + ":size")
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    need(h.hexdigest() == rec["sha256"], reason + ":sha")
    return path.read_bytes()


def unpack(raw: bytes, width: int) -> np.ndarray:
    need(type(raw) is bytes and len(raw) * 4 == width, "packed_width")
    packed = np.frombuffer(raw, dtype=np.uint8)
    need(not np.any(packed > 80), "packed_digit")
    out = np.empty(width, dtype=np.uint8)
    for index, value0 in enumerate(packed):
        value = int(value0)
        out[index * 4:index * 4 + 4] = (
            value % 3, (value // 3) % 3, (value // 9) % 3,
            (value // 27) % 3)
    return out


def pack(row: np.ndarray) -> bytes:
    value = np.asarray(row, dtype=np.uint8).reshape(-1)
    need(value.size % 4 == 0 and not np.any(value > 2), "dense_row")
    return np.sum(value.reshape(-1, 4).astype(np.uint16) *
                  np.asarray((1, 3, 9, 27), dtype=np.uint16),
                  axis=1).astype(np.uint8).tobytes()


def coefficient_expression(value: Any, bound: int, reason: str) -> list[list[int]]:
    need(isinstance(value, list), reason + ":shape")
    acc: dict[int, int] = {}
    for item in value:
        need(isinstance(item, list) and len(item) == 2 and
             is_int(item[0]) and is_int(item[1]) and
             0 <= item[0] < bound and item[1] in (1, 2), reason + ":entry")
        acc[item[0]] = (acc.get(item[0], 0) + item[1]) % 3
    canonical_value = [[index, acc[index]] for index in sorted(acc)
                       if acc[index]]
    need(canonical_value == value, reason + ":canonical")
    return canonical_value


def instruction_origin(origin: Any, node: int, segment: int,
                       local: int) -> None:
    need(isinstance(origin, dict) and isinstance(origin.get("kind"), str),
         "instruction_origin")
    kind = origin["kind"]
    if segment < 4:
        need(kind in ("projected_seed", "actor"), "old_origin_kind")
        if kind == "projected_seed":
            need(set(origin) == {"kind", "seed"} and is_int(origin["seed"])
                 and 1 <= origin["seed"] <= 44, "old_seed_origin")
        else:
            need(set(origin) == {"kind", "parent", "letter"} and
                 is_int(origin["parent"]) and 0 <= origin["parent"] < local
                 and is_int(origin["letter"]) and origin["letter"] in ACTORS,
                 "old_actor_origin")
    else:
        need(kind in ("defect", "actor"), "new_origin_kind")
        if kind == "defect":
            need(set(origin) == {"kind", "origin"} and is_int(origin["origin"])
                 and 0 <= origin["origin"] < 8232, "defect_origin")
        else:
            need(set(origin) == {"kind", "parent", "letter"} and
                 is_int(origin["parent"]) and 0 <= origin["parent"] < local
                 and is_int(origin["letter"]) and origin["letter"] in ACTORS,
                 "new_actor_origin")


def validate_instruction(value: Any, node: int, row: bytes,
                         predecessor: bytes) -> str:
    keys = {"node", "origin", "reductions", "scale", "raw_origin_sha256",
            "raw_origin_components_sha256", "literal_input_sha256",
            "old_defect_literal_input_sha256", "parent_row_sha256",
            "packet_sha256", "packet_row_sha256", "reduction_parent_sha256",
            "p1_sha256", "offset", "length", "row_receipt", "predecessor",
            "ancestry_sha256"}
    need(isinstance(value, dict) and set(value) == keys, "instruction_keys")
    need(value["node"] == node and value["offset"] == node * P1_ROW_BYTES
         and value["length"] == P1_ROW_BYTES, "instruction_position")
    segment = next((i for i in range(8)
                    if ORDER[i] <= node < ORDER[i + 1]), None)
    need(segment is not None, "instruction_segment")
    local = node - ORDER[segment]
    instruction_origin(value["origin"], node, segment, local)
    reduction = coefficient_expression(value["reductions"], local,
                                       "instruction_reductions")
    need(reduction == value["reductions"], "instruction_reduction_order")
    need(is_int(value["scale"]) and value["scale"] in (1, 2),
         "instruction_scale")
    digest(value["raw_origin_sha256"], "raw_origin")
    components = value["raw_origin_components_sha256"]
    need(isinstance(components, dict) and set(components) ==
         {"p0", "p1", "p2", "aux"}, "raw_origin_components")
    for item in components.values():
        digest(item, "raw_origin_component")
    for key in ("literal_input_sha256", "old_defect_literal_input_sha256",
                "packet_sha256", "packet_row_sha256"):
        item = value[key]
        need(item is None or (isinstance(item, str) and len(item) == 64 and
             all(char in "0123456789abcdef" for char in item)),
             "optional_digest:" + key)
    for key in ("parent_row_sha256", "reduction_parent_sha256"):
        need(isinstance(value[key], list), key + ":list")
        for item in value[key]:
            digest(item, key + ":digest")
    need(len(value["reduction_parent_sha256"]) == len(reduction),
         "reduction_parent_count")
    digest(value["p1_sha256"], "p1_digest")
    receipt = value["row_receipt"]
    need(isinstance(receipt, dict) and set(receipt) ==
         {"offset", "length", "sha256"} and receipt["offset"] ==
         value["offset"] and receipt["length"] == value["length"],
         "row_receipt")
    digest(receipt["sha256"], "row_receipt_digest")
    need(receipt["sha256"] == sha(row), "row_receipt_link")
    need(value["predecessor"] == predecessor.hex(), "predecessor_link")
    ancestry = value["ancestry_sha256"]
    digest(ancestry, "ancestry_digest")
    unsigned = dict(value)
    del unsigned["ancestry_sha256"]
    need(ancestry == sha(predecessor + canon(unsigned)), "ancestry_chain")
    return ancestry


def manifest_records(value: dict[str, Any]) -> list[dict[str, Any]]:
    files = value.get("files")
    need(isinstance(files, dict), "parent_files")
    records = []
    for rec in files.values():
        need(isinstance(rec, dict) and set(rec) == {"file", "bytes", "sha256"},
             "parent_file_receipt")
        records.append(rec)
    return sorted(records, key=lambda rec: rec["file"])


def receipt_equal(left: list[dict[str, Any]], right: list[dict[str, Any]],
                  reason: str) -> None:
    need(left == sorted(right, key=lambda rec: rec["file"]), reason)


def check_rho2(parent: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    need(isinstance(parent.get("manifest"), dict) and
         parent["manifest"].get("file") == "manifest.json",
         "rho2_manifest_filename")
    manifest_raw = read_receipt(root, parent["manifest"], caps["manifest_bytes"],
                                "rho2_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    need(manifest.get("schema") == RHO2_SCHEMA and
         manifest.get("marker") == RHO2_MARKER, "rho2_schema_marker")
    need(manifest.get("root") == "Compose(C_<1,C_T)" and
         isinstance(manifest.get("parent"), dict), "rho2_root_parent")
    need({key: manifest.get(key) for key in RHO2_FALSE_FLAGS} ==
         RHO2_FALSE_FLAGS, "rho2_claim_flags")
    need(manifest.get("dimensions") == {"lower": PHYSICAL_LOWER_WIDTH,
         "top": PHYSICAL_WIDTH, "packed_rho2": PHYSICAL_PACKED_BYTES},
         "rho2_dimensions")
    occ = manifest.get("occurrence")
    need(isinstance(occ, dict) and occ.get("count") == 11 and
         occ.get("types") == ["E3"] * 6 + ["E4"] * 5 and
         occ.get("coordinates") == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
         occ.get("all_seven_canary") is True and
         occ.get("first_six_typed_restriction") is True, "rho2_occurrence")
    compression = manifest.get("compression")
    need(isinstance(compression, dict) and
         all(is_int(compression.get(key)) and compression[key] >= 0
             for key in ("L", "U", "G")) and
         compression.get("G_le_L") is (compression["G"] <= compression["L"])
         and compression.get("seed_cache_count") == 44, "rho2_compression")
    listed = manifest_records(manifest)
    receipt_equal(listed, [manifest["files"][key] for key in RHO2_FILES],
                  "rho2_manifest_files")
    receipt_equal(sorted(parent["files"], key=lambda rec: rec["file"]), listed,
                  "rho2_launch_files")
    blobs = {key: read_receipt(root, manifest["files"][key],
                               caps["rho2_durable_bytes"], "rho2_" + key)
             for key in RHO2_FILES}
    need(len(blobs["rho2_packed"]) == PHYSICAL_PACKED_BYTES and
         len(blobs["rho2_dense"]) == PHYSICAL_WIDTH and
         len(blobs["lower_dense"]) == PHYSICAL_LOWER_WIDTH and
         all(item <= 2 for item in blobs["rho2_dense"]) and
         not any(blobs["lower_dense"]), "rho2_dense_shape")
    dense = unpack(blobs["rho2_packed"], PHYSICAL_WIDTH)
    need(dense.tobytes() == blobs["rho2_dense"] and
         pack(dense) == blobs["rho2_packed"], "rho2_packing")
    digest(manifest.get("source_ancestry_sha256"), "rho2_source_ancestry")
    digest(manifest.get("roots_sha256"), "rho2_roots_digest")
    need(manifest.get("roots_sha256") == sha(blobs["roots"]),
         "rho2_roots_link")
    try:
        roots = json.loads(blobs["roots"].decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("rho2_roots_json") from exc
    need(isinstance(roots, dict) and canon(roots) == blobs["roots"] and
         roots.get("C_1") == {"type": "Compose", "left": "C_<1",
                               "right": "C_T"}, "rho2_roots_canonical")
    sparse = [[i, int(value)] for i, value in enumerate(dense) if int(value)]
    rho = manifest.get("rho2")
    need(isinstance(rho, dict) and rho.get("support") == len(sparse) and
         rho.get("sparse_sha256") == sha(canon(sparse)) and
         rho.get("dense_sha256") == sha(blobs["rho2_dense"]) and
         rho.get("packed_sha256") == sha(blobs["rho2_packed"]) and
         rho.get("packing_roundtrip") is True, "rho2_digest")
    checker_raw = read_receipt(root, parent["checker"], caps["manifest_bytes"],
                               "rho2_checker")
    checker = json.loads(checker_raw.decode("ascii"))
    need(set(checker) == {"schema", "marker", "payload_manifest_sha256",
         "rho2_sha256", "lower_coordinates_checked",
         "top_coordinates_checked", "cross_checked", "verified"},
         "rho2_checker_keys")
    need(checker.get("schema") ==
         "d972.r07.a0.fresh-precision2-endpoint-signature.v6.checker" and
         checker.get("marker") == RHO2_CHECKER_MARKER and
         checker.get("payload_manifest_sha256") == sha(manifest_raw) and
         checker.get("rho2_sha256") == sha(blobs["rho2_packed"]) and
         checker.get("lower_coordinates_checked") == PHYSICAL_LOWER_WIDTH and
         checker.get("top_coordinates_checked") == PHYSICAL_WIDTH and
         checker.get("cross_checked") is False and
         checker.get("verified") is False, "rho2_checker_binding")
    return {"root": root, "manifest": manifest, "manifest_raw": manifest_raw,
            "manifest_sha256": sha(manifest_raw), "dense": dense,
            "blobs": blobs, "checker": checker}


def check_p1(parent: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    need(isinstance(parent.get("manifest"), dict) and
         parent["manifest"].get("file") == "manifest.json",
         "p1_manifest_filename")
    manifest_raw = read_receipt(root, parent["manifest"], caps["manifest_bytes"],
                                "p1_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    need(manifest.get("schema") == P1_SCHEMA and
         manifest.get("status") == P1_STATUS, "p1_schema_status")
    need(manifest.get("rows") == P1_ROWS and
         manifest.get("row_trits") == P1_ROW_WIDTH and
         manifest.get("row_bytes") == P1_ROW_BYTES and
         manifest.get("global_order") == list(ORDER) and
         manifest.get("actor_order") == list(ACTORS) and
         manifest.get("character_order") == [list(x) for x in CHARACTERS] and
         manifest.get("monomial_order") == [list(x) for x in MONOMIALS],
         "p1_dimensions_order")
    need(manifest.get("independent_checker") is False and
         {key: manifest.get(key) for key in P1_FALSE_FLAGS} == P1_FALSE_FLAGS,
         "p1_claim_flags")
    source = manifest.get("source_ancestry")
    need(isinstance(source, dict) and isinstance(source.get("parents"), list)
         and len(source["parents"]) == 4, "p1_source_ancestry")
    for item in source["parents"]:
        digest(item, "p1_parent_digest")
    need(isinstance(manifest.get("semantic_file_hashes"), dict),
         "p1_semantic_hashes")
    cache_receipt = manifest.get("cache")
    instruction_receipt = manifest.get("instruction")
    need(isinstance(cache_receipt, dict) and set(cache_receipt) == {
        "path", "rows", "bytes", "sha256", "final_lf", "eof"
    } and isinstance(instruction_receipt, dict) and set(instruction_receipt) == {
        "path", "bytes", "rows", "sha256", "final_lf", "eof", "final_head"
    }, "p1_manifest_file_receipts")
    records = [{"file": cache_receipt["path"],
                "bytes": cache_receipt["bytes"],
                "sha256": cache_receipt["sha256"]},
               {"file": instruction_receipt["path"],
                "bytes": instruction_receipt["bytes"],
                "sha256": instruction_receipt["sha256"]}]
    need([rec["file"] for rec in records] ==
         ["degree2.cache.bin", "instructions.jsonl"], "p1_file_set")
    receipt_equal(sorted(parent["files"], key=lambda rec: rec["file"]), records,
                  "p1_launch_files")
    cache_path = root / "degree2.cache.bin"
    instruction_path = root / "instructions.jsonl"
    cache_info = regular(cache_path)
    instruction_info = regular(instruction_path)
    cache_size = int(cache_info.st_size)
    instruction_size = int(instruction_info.st_size)
    cache_rec = manifest["cache"]
    instruction_rec = manifest["instruction"]
    need(cache_size == P1_CACHE_BYTES and instruction_size ==
         instruction_rec["bytes"] and cache_size + instruction_size <=
         caps["p1_durable_bytes"] and instruction_size <=
         caps["instruction_bytes"] and cache_rec == {
             "path": "degree2.cache.bin", "rows": P1_ROWS,
             "bytes": P1_CACHE_BYTES, "sha256": cache_rec["sha256"],
             "final_lf": False, "eof": True}, "p1_cache_header")
    need(instruction_rec.get("path") == "instructions.jsonl" and
         instruction_rec.get("rows") == P1_ROWS and
         instruction_rec.get("final_lf") is True and
         instruction_rec.get("eof") is True, "p1_instruction_header")
    cache_hash = hashlib.sha256()
    instruction_hash = hashlib.sha256()
    predecessor = b"\0" * 32
    rows = 0
    with cache_path.open("rb") as cache, instruction_path.open("rb") as stream:
        while True:
            line = stream.readline()
            if not line:
                break
            need(line.endswith(b"\n"), "instruction_lf")
            instruction_hash.update(line)
            need(rows < P1_ROWS, "instruction_row_overflow")
            row = cache.read(P1_ROW_BYTES)
            if len(row) != P1_ROW_BYTES:
                raise UnknownResource("UNKNOWN_RESOURCE:p1_cache_eof")
            need(max(row, default=0) <= 80, "p1_cache_row")
            cache_hash.update(row)
            try:
                value = json.loads(line[:-1].decode("ascii"))
            except (UnicodeError, ValueError) as exc:
                raise RuntimeError("instruction_json") from exc
            need(canon(value) == line, "instruction_canonical")
            predecessor = bytes.fromhex(
                validate_instruction(value, rows, row, predecessor))
            rows += 1
        need(cache.read(1) == b"", "p1_cache_trailing_bytes")
    if rows != P1_ROWS:
        raise UnknownResource("UNKNOWN_RESOURCE:instruction_eof")
    need(cache_hash.hexdigest() == cache_rec["sha256"] and
         instruction_hash.hexdigest() == instruction_rec["sha256"] and
         instruction_rec.get("final_head") == manifest.get("ancestry_sha256") and
         predecessor.hex() == manifest.get("ancestry_sha256"), "p1_stream_receipt")
    return {"root": root, "manifest": manifest, "manifest_raw": manifest_raw,
            "manifest_sha256": sha(manifest_raw), "cache_sha256": cache_hash.hexdigest(),
            "instruction_sha256": instruction_hash.hexdigest(),
            "ancestry_sha256": predecessor.hex(), "rows": rows}


def caps(value: Any) -> dict[str, int]:
    required = {"manifest_bytes", "rho2_durable_bytes", "p1_durable_bytes",
                "instruction_bytes", "resident_bytes"}
    need(isinstance(value, dict) and set(value) == required, "cap_keys")
    result = {}
    for key in required:
        need(is_int(value[key]) and value[key] >= 0, "cap:" + key)
        result[key] = value[key]
    need(result["rho2_durable_bytes"] >= PHYSICAL_PACKED_BYTES +
         PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH and
         result["p1_durable_bytes"] >= P1_CACHE_BYTES + 1 and
         result["resident_bytes"] >= PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH,
         "cap_too_small")
    return result


def check_launch(path: Path) -> dict[str, Any]:
    launch, raw = read_json(path, 16 * 1024 * 1024, "launch")
    need(launch.get("schema") == SCHEMA and
         set(launch).issubset({"schema", "rho2_parent", "p1_parent",
                               "caps", "join_key"}) and
         {"schema", "rho2_parent", "p1_parent", "caps"}.issubset(launch),
         "launch_schema")
    limit = caps(launch["caps"])
    for key, has_checker in (("rho2_parent", True), ("p1_parent", False)):
        parent = launch[key]
        required = {"root", "manifest", "files"}
        if has_checker:
            required.add("checker")
        need(isinstance(parent, dict) and set(parent) == required,
             "launch_parent_shape")
        need(isinstance(parent["root"], str) and
             Path(parent["root"]).is_absolute(), "launch_parent_root")
        need(isinstance(parent["manifest"], dict), "launch_manifest_receipt")
    rho2 = check_rho2(launch["rho2_parent"], limit)
    p1 = check_p1(launch["p1_parent"], limit)
    return {"launch": launch, "launch_raw": raw, "launch_sha256": sha(raw),
            "caps": limit, "rho2": rho2, "p1": p1}


def validate_join_key(boundary: dict[str, Any]) -> dict[str, Any]:
    launch = boundary["launch"]
    if "join_key" not in launch:
        raise NotReady("NOT_READY:join_key.selected_physical_to_p1_instruction")
    value = launch["join_key"]
    need(isinstance(value, dict) and value.get("schema") == JOIN_KEY_SCHEMA,
         "join_key_schema")
    required = {"schema", "physical_width", "instruction_nodes",
                "origin_ancestry_sha256", "expression"}
    need(set(value) == required, "join_key_fields")
    need(value["physical_width"] == PHYSICAL_WIDTH, "join_key_width")
    nodes = value["instruction_nodes"]
    need(isinstance(nodes, list) and nodes and
         all(is_int(node) and 0 <= node < P1_ROWS for node in nodes),
         "join_key_nodes")
    need(isinstance(value["origin_ancestry_sha256"], list) and
         len(value["origin_ancestry_sha256"]) == len(nodes),
         "join_key_ancestry_count")
    for item in value["origin_ancestry_sha256"]:
        digest(item, "join_key_ancestry")
    expression = coefficient_expression(value["expression"], len(nodes),
                                        "join_key_expression")
    need(expression == value["expression"], "join_key_expression_order")
    return value


def member_coordinate_check(result: dict[str, Any], rho2: np.ndarray) -> dict[str, Any]:
    """Independent exact check for a future explicit physical replay blob."""
    need(result.get("status") == "MEMBER" and result.get("verified") is False,
         "member_status")
    replay = result.get("physical_replay")
    need(isinstance(replay, list) and len(replay) == PHYSICAL_WIDTH and
         all(is_int(value) and 0 <= value <= 2 for value in replay),
         "member_physical_replay")
    value = np.asarray(replay, dtype=np.uint8)
    need(value.tobytes() == rho2.tobytes(), "member_coordinate_equality")
    expression = result.get("selected_expression")
    need(isinstance(expression, list), "member_expression")
    return {"status": "MEMBER", "coordinates_checked": PHYSICAL_WIDTH,
            "verified": False}


def nonmember_check(result: dict[str, Any], rho2: np.ndarray) -> dict[str, Any]:
    required = {"status", "lambda", "lambda_rho2", "connection_eof",
                "dual_eof", "pairing_eof", "separator_transcript"}
    need(isinstance(result, dict) and set(result) == required,
         "nonmember_keys")
    need(result["status"] == "NONMEMBER" and result["lambda_rho2"] == 1 and
         result["connection_eof"] is True and result["pairing_eof"] is True and
         isinstance(result["dual_eof"], list) and
         result["dual_eof"] == [True, True, True, True] and
         isinstance(result["separator_transcript"], str) and
         result["separator_transcript"], "nonmember_complete")
    need(rho2.size == PHYSICAL_WIDTH, "nonmember_rho2")
    return {"status": "NONMEMBER", "eof": True, "verified": False}


def selftest() -> None:
    row = np.asarray([2, 0, 1, 2], dtype=np.uint8)
    need(pack(row) == bytes((65,)) and
         np.array_equal(unpack(pack(row), 4), row), "fixture_packed_coeff2")
    good_member = {"status": "MEMBER", "verified": False,
                   "physical_replay": [0] * PHYSICAL_WIDTH,
                   "selected_expression": [[0, 1]]}
    member_coordinate_check(good_member, np.zeros(PHYSICAL_WIDTH, dtype=np.uint8))
    incomplete = {"status": "NONMEMBER", "lambda": "x", "lambda_rho2": 1,
                  "connection_eof": True, "dual_eof": [True, True, True, False],
                  "pairing_eof": True, "separator_transcript": "x"}
    try:
        nonmember_check(incomplete, np.zeros(PHYSICAL_WIDTH, dtype=np.uint8))
    except RuntimeError:
        pass
    else:
        bad("fixture_incomplete_nonmember_accepted")
    try:
        validate_join_key({"launch": {}})
    except NotReady as exc:
        need(str(exc) == "NOT_READY:join_key.selected_physical_to_p1_instruction",
             "fixture_join_key_reason")
    print(json.dumps({"selftest": "PASS", "coefficient_2": "PASS",
                      "packed_roundtrip": "PASS", "member_coordinates": "PASS",
                      "incomplete_nonmember_rejected": "PASS",
                      "join_key_absence": "PASS", "verified": False},
                     sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--selftest", action="store_true")
    group.add_argument("--check", action="store_true")
    parser.add_argument("--launch-manifest", type=Path)
    parser.add_argument("--result", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.selftest:
            need(args.launch_manifest is None and args.result is None,
                 "selftest_arguments")
            selftest()
            return 0
        need(args.launch_manifest is not None, "check_launch_argument")
        boundary = check_launch(args.launch_manifest)
        validate_join_key(boundary)
        need(args.result is not None, "NOT_READY:result_receipt")
        result, _ = read_json(args.result, boundary["caps"]["manifest_bytes"],
                              "result")
        if result.get("status") == "MEMBER":
            checked = member_coordinate_check(result, boundary["rho2"]["dense"])
        elif result.get("status") == "NONMEMBER":
            checked = nonmember_check(result, boundary["rho2"]["dense"])
        else:
            bad("result_terminal")
        print(json.dumps(checked, sort_keys=True))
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

#!/usr/bin/env python3
"""Fail-closed targeted grade-two join core.

This executable authenticates two caller-supplied parent payloads and stops
at the first data boundary which is not present in the current v5/v6 and v7
schemas.  It intentionally contains no Task565 fallback and no result
dependent run, rank, or digest constants.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Iterable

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
ACTORS = (1, -1, 2, -2)
CHARACTERS = ((0, 0), (0, 1), (1, 0), (1, 1))
MONOMIALS = ((2, 0, 0), (1, 1, 0), (1, 0, 1),
             (0, 2, 0), (0, 1, 1), (0, 0, 2))
ORDER = (0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059)
FALSE_FLAGS = {
    "A0": False,
    "COMMON": False,
    "FAKE": False,
    "IHARA": False,
    "verified": False,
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
RHO2_FILES = {
    "rho2_packed": "rho2.bin",
    "rho2_dense": "rho2-dense.bin",
    "lower_dense": "lower-dense.bin",
    "target_dense": "target-dense.bin",
    "path_signatures": "path-signatures.json",
    "signature_buckets": "signature-buckets.json",
    "roots": "authenticated-roots.json",
}


class NotReady(RuntimeError):
    """A missing schema datum; never a negative mathematical result."""


class UnknownResource(RuntimeError):
    """A cap or incomplete stream; never a terminal decision."""


def fail(reason: str) -> None:
    raise RuntimeError(reason)


def require(condition: bool, reason: str) -> None:
    if not condition:
        fail(reason)


def plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def digest_string(value: Any, reason: str) -> None:
    require(isinstance(value, str) and len(value) == 64 and
            all(char in "0123456789abcdef" for char in value), reason)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def canonical_json(path: Path, max_bytes: int) -> tuple[dict[str, Any], bytes]:
    info = regular(path)
    require(info.st_size <= max_bytes, "UNKNOWN_RESOURCE:manifest_bytes")
    raw = path.read_bytes()
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("manifest_json") from exc
    require(isinstance(value, dict) and canonical(value) == raw,
            "manifest_canonical")
    return value, raw


def regular(path: Path) -> os.stat_result:
    info = path.lstat()
    require(not path.is_symlink() and os.path.isfile(path),
            "unsafe_file:" + str(path))
    return info


def file_sha(path: Path, cap: int | None = None) -> tuple[int, str]:
    info = regular(path)
    if cap is not None and info.st_size > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:file_bytes")
    hasher = hashlib.sha256()
    total = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            total += len(chunk)
            hasher.update(chunk)
    return total, hasher.hexdigest()


def read_receipt(path: Path, receipt: dict[str, Any], cap: int,
                 reason: str) -> bytes:
    require(isinstance(receipt, dict) and set(receipt) ==
            {"file", "bytes", "sha256"}, reason + ":receipt")
    name = receipt["file"]
    require(isinstance(name, str) and Path(name).name == name and name,
            reason + ":filename")
    require(plain_int(receipt["bytes"]) and receipt["bytes"] >= 0,
            reason + ":bytes")
    digest_string(receipt["sha256"], reason + ":sha256")
    if receipt["bytes"] > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    target = path / name
    size, actual = file_sha(target, cap)
    require(size == receipt["bytes"] and actual == receipt["sha256"],
            reason + ":digest")
    return target.read_bytes()


def pack_trits(row: np.ndarray) -> bytes:
    flat = np.asarray(row, dtype=np.uint8).reshape(-1)
    require(flat.size % 4 == 0 and not np.any(flat > 2), "dense_row")
    weights = np.asarray((1, 3, 9, 27), dtype=np.uint16)
    return np.sum(flat.reshape(-1, 4).astype(np.uint16) * weights,
                  axis=1).astype(np.uint8).tobytes()


def unpack_trits(raw: bytes, width: int) -> np.ndarray:
    require(type(raw) is bytes and len(raw) * 4 == width, "packed_width")
    packed = np.frombuffer(raw, dtype=np.uint8)
    require(not np.any(packed > 80), "packed_digit")
    result = np.empty(width, dtype=np.uint8)
    for index, value in enumerate(packed):
        value = int(value)
        result[4 * index:4 * index + 4] = (
            (value % 3), ((value // 3) % 3), ((value // 9) % 3),
            ((value // 27) % 3))
    return result


def add_mod3(dst: np.ndarray, src: np.ndarray, coefficient: int) -> None:
    coefficient %= 3
    require(coefficient in (0, 1, 2), "coefficient")
    if coefficient:
        dst[:] = ((dst.astype(np.uint16) + coefficient *
                   src.astype(np.uint16)) % 3).astype(np.uint8)


def dot_mod3(left: np.ndarray, right: np.ndarray) -> int:
    a = np.asarray(left, dtype=np.uint8).reshape(-1)
    b = np.asarray(right, dtype=np.uint8).reshape(-1)
    require(a.size == b.size and not np.any(a > 2) and not np.any(b > 2),
            "dot_shape")
    return int(np.sum(a.astype(np.uint16) * b.astype(np.uint16)) % 3)


def normalize_terms(terms: Iterable[Iterable[int]], bound: int) -> list[list[int]]:
    values: dict[int, int] = {}
    for pair in terms:
        pair = list(pair)
        require(len(pair) == 2 and plain_int(pair[0]) and
                plain_int(pair[1]) and 0 <= pair[0] < bound and
                pair[1] in (1, 2), "expression_entry")
        values[pair[0]] = (values.get(pair[0], 0) + pair[1]) % 3
    return [[index, values[index]] for index in sorted(values)
            if values[index]]


def _parent_segment(index: int) -> tuple[int, int, int]:
    require(plain_int(index) and 0 <= index < P1_ROWS, "p1_node_index")
    for segment in range(8):
        if ORDER[segment] <= index < ORDER[segment + 1]:
            return segment, ORDER[segment], ORDER[segment + 1] - ORDER[segment]
    fail("p1_node_segment")


def _validate_p1_origin(origin: Any, node: int, local: int,
                         segment: int) -> None:
    require(isinstance(origin, dict) and isinstance(origin.get("kind"), str),
            "instruction_origin")
    kind = origin["kind"]
    if segment < 4:
        require(kind in ("projected_seed", "actor"), "instruction_old_origin_kind")
        if kind == "projected_seed":
            require(set(origin) == {"kind", "seed"} and
                    plain_int(origin["seed"]) and 1 <= origin["seed"] <= 44,
                    "instruction_seed_origin")
        else:
            require(set(origin) == {"kind", "parent", "letter"} and
                    plain_int(origin["parent"]) and 0 <= origin["parent"] < local and
                    origin["letter"] in ACTORS and plain_int(origin["letter"]),
                    "instruction_old_actor_origin")
    else:
        require(kind in ("defect", "actor"), "instruction_new_origin_kind")
        if kind == "defect":
            require(set(origin) == {"kind", "origin"} and
                    plain_int(origin["origin"]) and 0 <= origin["origin"] < 8232,
                    "instruction_defect_origin")
        else:
            require(set(origin) == {"kind", "parent", "letter"} and
                    plain_int(origin["parent"]) and 0 <= origin["parent"] < local and
                    origin["letter"] in ACTORS and plain_int(origin["letter"]),
                    "instruction_new_actor_origin")


def _digest_list(value: Any, reason: str) -> None:
    require(isinstance(value, list), reason + ":list")
    for entry in value:
        digest_string(entry, reason + ":entry")


def validate_instruction_record(value: Any, node: int, raw_row: bytes,
                                predecessor: bytes) -> str:
    required = {
        "node", "origin", "reductions", "scale", "raw_origin_sha256",
        "raw_origin_components_sha256", "literal_input_sha256",
        "old_defect_literal_input_sha256", "parent_row_sha256",
        "packet_sha256", "packet_row_sha256", "reduction_parent_sha256",
        "p1_sha256", "offset", "length", "row_receipt", "predecessor",
        "ancestry_sha256",
    }
    require(isinstance(value, dict) and set(value) == required,
            "instruction_keys")
    require(value["node"] == node and value["offset"] == node * P1_ROW_BYTES
            and value["length"] == P1_ROW_BYTES, "instruction_position")
    segment, base, _ = _parent_segment(node)
    origin = value["origin"]
    _validate_p1_origin(origin, node, node - base, segment)
    reductions = normalize_terms(value["reductions"], node - base)
    require(reductions == value["reductions"], "instruction_reductions_canonical")
    require(value["scale"] in (1, 2) and plain_int(value["scale"]),
            "instruction_scale")
    digest_string(value["raw_origin_sha256"], "instruction_raw_origin")
    components = value["raw_origin_components_sha256"]
    require(isinstance(components, dict) and set(components) ==
            {"p0", "p1", "p2", "aux"}, "instruction_components")
    for key in components:
        digest_string(components[key], "instruction_component")
    for key in ("literal_input_sha256", "old_defect_literal_input_sha256",
                "packet_sha256", "packet_row_sha256"):
        require(value[key] is None or (isinstance(value[key], str) and
                len(value[key]) == 64 and
                all(char in "0123456789abcdef" for char in value[key])),
                "instruction_optional_digest:" + key)
    _digest_list(value["parent_row_sha256"], "instruction_parent_rows")
    _digest_list(value["reduction_parent_sha256"],
                 "instruction_reduction_parents")
    require(len(value["reduction_parent_sha256"]) == len(reductions),
            "instruction_reduction_parent_count")
    digest_string(value["p1_sha256"], "instruction_p1")
    receipt = value["row_receipt"]
    require(isinstance(receipt, dict) and set(receipt) ==
            {"offset", "length", "sha256"} and
            receipt["offset"] == value["offset"] and
            receipt["length"] == value["length"], "instruction_row_receipt")
    digest_string(receipt["sha256"], "instruction_row_digest")
    require(receipt["sha256"] == sha(raw_row), "instruction_row_hash_link")
    require(value["predecessor"] == predecessor.hex(), "instruction_predecessor")
    unsigned = dict(value)
    del unsigned["ancestry_sha256"]
    ancestry = value["ancestry_sha256"]
    digest_string(ancestry, "instruction_ancestry_digest")
    require(ancestry == sha(predecessor + canonical(unsigned)),
            "instruction_ancestry")
    return ancestry


def validate_p1_stream(root: Path, manifest: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    cache_rec = manifest["cache"]
    instruction_rec = manifest["instruction"]
    require(cache_rec["path"] == "degree2.cache.bin" and
            instruction_rec["path"] == "instructions.jsonl",
            "p1_canonical_paths")
    cache_path = root / cache_rec["path"]
    instruction_path = root / instruction_rec["path"]
    cache_info = regular(cache_path)
    instruction_info = regular(instruction_path)
    cache_size = int(cache_info.st_size)
    instruction_size = int(instruction_info.st_size)
    require(cache_size == P1_CACHE_BYTES and cache_rec["bytes"] == cache_size
            and instruction_size == instruction_rec["bytes"] and
            cache_size + instruction_size <= caps["p1_durable_bytes"] and
            cache_rec["rows"] == P1_ROWS and cache_rec["eof"] is True and
            cache_rec["final_lf"] is False, "p1_cache_receipt")
    require(instruction_rec["rows"] == P1_ROWS and
            instruction_rec["final_lf"] is True and
            instruction_rec["eof"] is True, "p1_instruction_receipt")
    if instruction_size > caps["instruction_bytes"]:
        raise UnknownResource("UNKNOWN_RESOURCE:instruction_bytes")
    cache_digest = hashlib.sha256()
    stream_digest = hashlib.sha256()
    predecessor = b"\0" * 32
    rows = 0
    with cache_path.open("rb") as cache, instruction_path.open("rb") as stream:
        while True:
            line = stream.readline()
            if not line:
                break
            require(line.endswith(b"\n"), "instruction_final_lf")
            stream_digest.update(line)
            require(rows < P1_ROWS, "instruction_row_overflow")
            raw_row = cache.read(P1_ROW_BYTES)
            if len(raw_row) != P1_ROW_BYTES:
                raise UnknownResource("UNKNOWN_RESOURCE:p1_cache_eof")
            require(max(raw_row, default=0) <= 80, "p1_cache_packed_digit")
            try:
                value = json.loads(line[:-1].decode("ascii"))
            except (UnicodeError, ValueError) as exc:
                raise RuntimeError("instruction_json") from exc
            require(canonical(value) == line, "instruction_line_canonical")
            predecessor = bytes.fromhex(
                validate_instruction_record(value, rows, raw_row, predecessor))
            rows += 1
            cache_digest.update(raw_row)
        if cache.read(1) != b"":
            fail("p1_cache_trailing_bytes")
    if rows != P1_ROWS or instruction_size <= 0:
        raise UnknownResource("UNKNOWN_RESOURCE:instruction_eof")
    cache_after = regular(cache_path)
    instruction_after = regular(instruction_path)
    require(cache_after.st_size == cache_info.st_size and
            instruction_after.st_size == instruction_info.st_size,
            "p1_parent_changed")
    cache_sha = cache_digest.hexdigest()
    require(cache_sha == cache_rec["sha256"], "p1_cache_digest")
    digest_string(instruction_rec["sha256"], "instruction_stream_digest_shape")
    require(stream_digest.hexdigest() == instruction_rec["sha256"],
            "instruction_stream_digest")
    require(instruction_rec.get("final_head") == manifest["ancestry_sha256"],
            "instruction_final_head")
    require(predecessor.hex() == manifest["ancestry_sha256"],
            "p1_rolling_ancestry_head")
    return {"rows": rows, "cache_sha256": cache_sha,
            "instruction_sha256": stream_digest.hexdigest(),
            "ancestry_sha256": predecessor.hex(),
            "cache_bytes": cache_size, "instruction_bytes": instruction_size}


def _manifest_file_records(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    files = manifest.get("files")
    require(isinstance(files, dict), "parent_manifest_files")
    result = []
    for key, record in files.items():
        require(isinstance(record, dict) and set(record) ==
                {"file", "bytes", "sha256"}, "parent_manifest_file_receipt")
        result.append(record)
    return sorted(result, key=lambda record: record["file"])


def _same_receipts(left: list[dict[str, Any]], right: list[dict[str, Any]],
                   reason: str) -> None:
    require(left == sorted(right, key=lambda record: record["file"]), reason)


def validate_rho2_parent(parent: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    manifest_rec = parent["manifest"]
    require(isinstance(manifest_rec, dict) and
            manifest_rec.get("file") == "manifest.json",
            "rho2_manifest_filename")
    manifest_raw = read_receipt(root, manifest_rec, caps["manifest_bytes"],
                                "rho2_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(manifest.get("schema") == RHO2_SCHEMA and
            manifest.get("marker") == RHO2_MARKER, "rho2_schema_marker")
    require(manifest.get("root") == "Compose(C_<1,C_T)" and
            isinstance(manifest.get("parent"), dict), "rho2_root_parent")
    require(manifest.get("verified") is False and
            manifest.get("cross_checked") is False, "rho2_candidate_flags")
    require({key: manifest.get(key) for key in RHO2_FALSE_FLAGS} ==
            RHO2_FALSE_FLAGS, "rho2_claim_flags")
    require(manifest.get("dimensions") == {
        "lower": PHYSICAL_LOWER_WIDTH, "top": PHYSICAL_WIDTH,
        "packed_rho2": PHYSICAL_PACKED_BYTES}, "rho2_dimensions")
    occurrence = manifest.get("occurrence")
    require(isinstance(occurrence, dict) and occurrence.get("count") == 11
            and occurrence.get("types") == ["E3"] * 6 + ["E4"] * 5
            and occurrence.get("coordinates") == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9]
            and occurrence.get("all_seven_canary") is True
            and occurrence.get("first_six_typed_restriction") is True,
            "rho2_occurrence_contract")
    compression = manifest.get("compression")
    require(isinstance(compression, dict) and
            all(plain_int(compression.get(key)) for key in ("L", "U", "G"))
            and compression["L"] >= 0 and compression["U"] >= 0
            and compression["G"] >= 0 and
            compression.get("G_le_L") is (compression["G"] <= compression["L"])
            and compression.get("seed_cache_count") == 44,
            "rho2_compression")
    listed = _manifest_file_records(manifest)
    _same_receipts(listed, [manifest["files"][key]
                            for key in RHO2_FILES], "rho2_manifest_receipt_order")
    launch_files = parent["files"]
    require(isinstance(launch_files, list), "rho2_launch_files")
    _same_receipts(sorted(launch_files, key=lambda x: x["file"]), listed,
                   "rho2_launch_file_binding")
    blobs: dict[str, bytes] = {}
    for key, filename in RHO2_FILES.items():
        blobs[key] = read_receipt(root, manifest["files"][key],
                                  caps["rho2_durable_bytes"],
                                  "rho2_" + key)
    packed = blobs["rho2_packed"]
    dense = blobs["rho2_dense"]
    lower = blobs["lower_dense"]
    require(len(packed) == PHYSICAL_PACKED_BYTES and
            len(dense) == PHYSICAL_WIDTH and len(lower) == PHYSICAL_LOWER_WIDTH
            and all(value <= 2 for value in dense)
            and not any(lower), "rho2_dense_shape")
    decoded = unpack_trits(packed, PHYSICAL_WIDTH)
    require(decoded.tobytes() == dense and pack_trits(decoded) == packed,
            "rho2_packing_round_trip")
    digest_string(manifest.get("source_ancestry_sha256"),
                  "rho2_source_ancestry_digest")
    digest_string(manifest.get("roots_sha256"), "rho2_roots_digest")
    require(manifest.get("roots_sha256") == sha(blobs["roots"]),
            "rho2_roots_link")
    try:
        roots = json.loads(blobs["roots"].decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("rho2_roots_json") from exc
    require(isinstance(roots, dict) and canonical(roots) == blobs["roots"] and
            roots.get("C_1") == {"type": "Compose", "left": "C_<1",
                                  "right": "C_T"}, "rho2_roots_canonical")
    sparse = [[index, int(value)] for index, value in enumerate(decoded)
              if int(value)]
    rho = manifest.get("rho2")
    require(isinstance(rho, dict) and rho.get("support") == len(sparse)
            and rho.get("sparse_sha256") == sha(canonical(sparse))
            and rho.get("dense_sha256") == sha(dense)
            and rho.get("packed_sha256") == sha(packed)
            and rho.get("packing_roundtrip") is True, "rho2_manifest_digest")
    checker = parent.get("checker")
    require(isinstance(checker, dict), "rho2_checker_receipt")
    checker_raw = read_receipt(root, checker, caps["manifest_bytes"],
                               "rho2_checker")
    checker_value = json.loads(checker_raw.decode("ascii"))
    require(set(checker_value) == {
        "schema", "marker", "payload_manifest_sha256", "rho2_sha256",
        "lower_coordinates_checked", "top_coordinates_checked",
        "cross_checked", "verified"}, "rho2_checker_keys")
    require(checker_value["schema"] ==
            "d972.r07.a0.fresh-precision2-endpoint-signature.v6.checker" and
            checker_value["marker"] == RHO2_CHECKER_MARKER and
            checker_value["payload_manifest_sha256"] == sha(manifest_raw)
            and checker_value["rho2_sha256"] == sha(packed)
            and checker_value["lower_coordinates_checked"] == PHYSICAL_LOWER_WIDTH
            and checker_value["top_coordinates_checked"] == PHYSICAL_WIDTH
            and checker_value["cross_checked"] is False
            and checker_value["verified"] is False, "rho2_checker_binding")
    return {"root": root, "manifest": manifest, "manifest_raw": manifest_raw,
            "manifest_sha256": sha(manifest_raw), "blobs": blobs,
            "rho2_dense": decoded, "checker": checker_value}


def validate_p1_parent(parent: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    manifest_rec = parent["manifest"]
    require(isinstance(manifest_rec, dict) and
            manifest_rec.get("file") == "manifest.json",
            "p1_manifest_filename")
    manifest_raw = read_receipt(root, manifest_rec, caps["manifest_bytes"],
                                "p1_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(manifest.get("schema") == P1_SCHEMA and
            manifest.get("status") == P1_STATUS, "p1_schema_status")
    require(manifest.get("rows") == P1_ROWS and
            manifest.get("row_trits") == P1_ROW_WIDTH and
            manifest.get("row_bytes") == P1_ROW_BYTES and
            manifest.get("global_order") == list(ORDER)
            and manifest.get("actor_order") == list(ACTORS)
            and manifest.get("character_order") == [list(x) for x in CHARACTERS]
            and manifest.get("monomial_order") == [list(x) for x in MONOMIALS],
            "p1_dimensions_order")
    require(manifest.get("independent_checker") is False and
            {key: manifest.get(key) for key in FALSE_FLAGS} == FALSE_FLAGS,
            "p1_candidate_flags")
    require(isinstance(manifest.get("semantic_file_hashes"), dict)
            and isinstance(manifest.get("source_ancestry"), dict),
            "p1_source_ancestry")
    cache_receipt = manifest.get("cache")
    instruction_receipt = manifest.get("instruction")
    require(isinstance(cache_receipt, dict) and set(cache_receipt) == {
        "path", "rows", "bytes", "sha256", "final_lf", "eof"
    } and isinstance(instruction_receipt, dict) and set(instruction_receipt) == {
        "path", "bytes", "rows", "sha256", "final_lf", "eof", "final_head"
    }, "p1_manifest_file_receipts")
    listed = [{"file": cache_receipt["path"],
               "bytes": cache_receipt["bytes"],
               "sha256": cache_receipt["sha256"]},
              {"file": instruction_receipt["path"],
               "bytes": instruction_receipt["bytes"],
               "sha256": instruction_receipt["sha256"]}]
    require(sorted(record["file"] for record in listed) ==
            ["degree2.cache.bin", "instructions.jsonl"],
            "p1_manifest_file_set")
    launch_files = parent["files"]
    require(isinstance(launch_files, list), "p1_launch_files")
    _same_receipts(sorted(launch_files, key=lambda x: x["file"]), listed,
                   "p1_launch_file_binding")
    stream = validate_p1_stream(root, manifest, caps)
    return {"root": root, "manifest": manifest, "manifest_raw": manifest_raw,
            "manifest_sha256": sha(manifest_raw), "stream": stream}


def validate_caps(value: Any) -> dict[str, int]:
    required = {"manifest_bytes", "rho2_durable_bytes", "p1_durable_bytes",
                "instruction_bytes", "resident_bytes"}
    require(isinstance(value, dict) and set(value) == required,
            "launch_caps_keys")
    result: dict[str, int] = {}
    for key in required:
        require(plain_int(value[key]) and value[key] >= 0,
                "launch_cap:" + key)
        result[key] = int(value[key])
    require(result["manifest_bytes"] >= 1 and
            result["rho2_durable_bytes"] >= PHYSICAL_PACKED_BYTES +
            PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH and
            result["p1_durable_bytes"] >= P1_CACHE_BYTES + 1 and
            result["instruction_bytes"] >= 1 and result["resident_bytes"] >=
            PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH, "launch_cap_too_small")
    return result


def validate_launch(path: Path, caps_override: dict[str, int] | None = None
                    ) -> dict[str, Any]:
    launch, launch_raw = canonical_json(path, 16 * 1024 * 1024)
    require(launch.get("schema") == SCHEMA and
            set(launch).issubset({"schema", "rho2_parent", "p1_parent",
                                  "caps", "join_key"}) and
            {"schema", "rho2_parent", "p1_parent", "caps"}.issubset(launch),
            "launch_schema")
    caps = validate_caps(launch["caps"])
    if caps_override is not None:
        require(caps == caps_override, "launch_cap_override")
    for key in ("rho2_parent", "p1_parent"):
        parent = launch[key]
        require(isinstance(parent, dict) and set(parent) ==
                {"root", "manifest", "files", "checker"} if key == "rho2_parent"
                else isinstance(parent, dict) and set(parent) ==
                {"root", "manifest", "files"}, "launch_parent_shape")
        require(isinstance(parent.get("root"), str) and parent["root"] and
                Path(parent["root"]).is_absolute(),
                "launch_parent_root")
        require(isinstance(parent.get("manifest"), dict),
                "launch_parent_manifest_receipt")
    rho2 = validate_rho2_parent(launch["rho2_parent"], caps)
    p1 = validate_p1_parent(launch["p1_parent"], caps)
    return {"launch": launch, "launch_raw": launch_raw,
            "launch_sha256": sha(launch_raw), "caps": caps,
            "rho2": rho2, "p1": p1}


def require_join_key(boundary: dict[str, Any]) -> dict[str, Any]:
    """The current parent schemas have no physical-to-instruction map."""
    launch = boundary["launch"]
    if "join_key" not in launch:
        raise NotReady("NOT_READY:join_key.selected_physical_to_p1_instruction")
    join_key = launch["join_key"]
    require(isinstance(join_key, dict) and join_key.get("schema") ==
            JOIN_KEY_SCHEMA, "join_key_schema")
    # This is intentionally a small declared boundary.  No inferred mapping
    # from a rho2 coordinate or a cache row is accepted.
    required = {"schema", "physical_width", "instruction_nodes",
                "origin_ancestry_sha256", "expression"}
    require(set(join_key) == required, "join_key_fields")
    require(join_key["physical_width"] == PHYSICAL_WIDTH,
            "join_key_physical_width")
    nodes = join_key["instruction_nodes"]
    require(isinstance(nodes, list) and nodes and
            all(plain_int(node) and 0 <= node < P1_ROWS for node in nodes),
            "join_key_instruction_nodes")
    _digest_list(join_key["origin_ancestry_sha256"],
                 "join_key_origin_ancestry")
    require(len(join_key["origin_ancestry_sha256"]) == len(nodes),
            "join_key_ancestry_count")
    expression = normalize_terms(join_key["expression"], len(nodes))
    require(expression == join_key["expression"], "join_key_expression")
    return join_key


class PackedEchelon:
    """Tiny/reference exact echelon retaining normalized and raw ancestry."""

    def __init__(self, width: int):
        require(plain_int(width) and width > 0 and width % 4 == 0,
                "echelon_width")
        self.width = width
        self.rows: dict[int, np.ndarray] = {}
        self.raw: list[dict[str, Any]] = []

    def insert(self, row: np.ndarray, ancestry: Any = None) -> bool:
        value = np.asarray(row, dtype=np.uint8).reshape(-1).copy()
        require(value.size == self.width and not np.any(value > 2),
                "echelon_row")
        for lead in sorted(self.rows):
            coefficient = int(value[lead])
            if coefficient:
                add_mod3(value, self.rows[lead], -coefficient)
        nonzero = np.flatnonzero(value)
        if not len(nonzero):
            return False
        lead = int(nonzero[0])
        scale = 1 if int(value[lead]) == 1 else 2
        if scale == 2:
            value = ((2 * value.astype(np.uint16)) % 3).astype(np.uint8)
        require(int(value[lead]) == 1 and lead not in self.rows,
                "echelon_lead")
        self.rows[lead] = value
        self.raw.append({"raw": np.asarray(row, dtype=np.uint8).copy(),
                         "lead": lead, "scale": scale,
                         "ancestry": ancestry})
        return True


def member_replay(rows: list[np.ndarray], expression: list[list[int]],
                  residual: np.ndarray) -> dict[str, Any]:
    result = np.zeros_like(np.asarray(residual, dtype=np.uint8))
    for index, coefficient in expression:
        require(0 <= index < len(rows), "member_expression_index")
        add_mod3(result, rows[index], coefficient)
    require(result.tobytes() == np.asarray(residual, dtype=np.uint8).tobytes(),
            "member_replay_coordinates")
    return {"status": "MEMBER", "selected_expression": expression,
            "replay_width": int(result.size), "verified": False}


def nonmember_receipt(receipt: dict[str, Any], residual: np.ndarray
                      ) -> dict[str, Any]:
    required = {"status", "lambda", "lambda_rho2", "connection_eof",
                "dual_eof", "pairing_eof", "separator_transcript"}
    require(isinstance(receipt, dict) and set(receipt) == required,
            "nonmember_receipt_keys")
    require(receipt["status"] == "NONMEMBER" and receipt["lambda_rho2"] == 1
            and receipt["connection_eof"] is True and
            receipt["pairing_eof"] is True and
            isinstance(receipt["separator_transcript"], str) and
            receipt["separator_transcript"], "nonmember_incomplete")
    dual = receipt["dual_eof"]
    require(isinstance(dual, list) and len(dual) == 4 and
            all(value is True for value in dual), "nonmember_dual_eof")
    vector = np.asarray(residual, dtype=np.uint8).reshape(-1)
    require(vector.size == PHYSICAL_WIDTH and not np.any(vector > 2),
            "nonmember_residual")
    return {"status": "NONMEMBER", "verified": False,
            "lambda_rho2": 1, "all_eof": True}


def run_core(boundary: dict[str, Any], out: Path | None = None) -> dict[str, Any]:
    require_join_key(boundary)
    # Current v5/v6 + v7 parents stop before the forward/adjoint map and
    # physical-row replay required by v474.  Do not turn a declared key into
    # a guessed map; the absent map is a separate, exact boundary.
    raise NotReady("NOT_READY:join_key.physical_row_replay_map")


def _expect_reject(call: Any) -> None:
    try:
        call()
    except (RuntimeError, ValueError, OSError, NotReady, UnknownResource):
        return
    raise RuntimeError("fixture_accept")


def selftest() -> None:
    # Coefficient two and packed arithmetic.
    row = np.asarray([2, 0, 1, 2], dtype=np.uint8)
    packed = pack_trits(row)
    require(packed == bytes((2 + 0 * 3 + 1 * 9 + 2 * 27,)),
            "fixture_coefficient_two")
    require(np.array_equal(unpack_trits(packed, 4), row),
            "fixture_packing_roundtrip")
    other = np.asarray([1, 1, 0, 2], dtype=np.uint8)
    require(dot_mod3(row, other) == 0, "fixture_dot")

    # Raw descriptors are not normalized pivots and must remain distinct.
    echelon = PackedEchelon(4)
    raw = np.asarray([2, 0, 0, 0], dtype=np.uint8)
    require(echelon.insert(raw, {"word": [1]}), "fixture_rank_one")
    require(echelon.raw[0]["scale"] == 2 and
            echelon.raw[0]["raw"].tobytes() == raw.tobytes() and
            echelon.rows[0].tobytes() == np.asarray([1, 0, 0, 0],
                                                     dtype=np.uint8).tobytes(),
            "fixture_raw_normalized_ancestry")
    require(not echelon.insert(np.asarray([1, 0, 0, 0], dtype=np.uint8)),
            "fixture_strict_rank")

    # Exact MEMBER replay with a coefficient two.
    members = [np.asarray([1, 0, 0, 0], dtype=np.uint8),
               np.asarray([0, 1, 0, 0], dtype=np.uint8)]
    require(member_replay(members, [[0, 2], [1, 1]],
                          np.asarray([2, 1, 0, 0], dtype=np.uint8))["status"] ==
            "MEMBER", "fixture_member_replay")
    _expect_reject(lambda: member_replay(
        members, [[0, 2]], np.asarray([1, 0, 0, 0], dtype=np.uint8)))

    # Any incomplete NONMEMBER receipt is rejected, including one missing a
    # single character EOF.  It is never converted to a negative result.
    residual = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8)
    good = {"status": "NONMEMBER", "lambda": "lambda",
            "lambda_rho2": 1, "connection_eof": True,
            "dual_eof": [True, True, True, True], "pairing_eof": True,
            "separator_transcript": "receipt"}
    require(nonmember_receipt(good, residual)["status"] == "NONMEMBER",
            "fixture_nonmember")
    bad = dict(good)
    bad["dual_eof"] = [True, True, True, False]
    _expect_reject(lambda: nonmember_receipt(bad, residual))
    print(json.dumps({"selftest": "PASS", "coefficient_2": "PASS",
                      "packed_roundtrip": "PASS",
                      "raw_normalized_ancestry": "PASS",
                      "strict_rank_increase": "PASS",
                      "member_replay": "PASS",
                      "incomplete_nonmember_rejected": "PASS",
                      "verified": False}, sort_keys=True))


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--selftest", action="store_true")
    group.add_argument("--run", action="store_true")
    parser.add_argument("--launch-manifest", type=Path)
    parser.add_argument("--out", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest:
            if args.launch_manifest is not None or args.out is not None:
                fail("selftest_arguments")
            selftest()
            return 0
        require(args.launch_manifest is not None and args.out is not None,
                "run_arguments")
        started = time.monotonic()
        boundary = validate_launch(args.launch_manifest)
        result = run_core(boundary, args.out)
        require(time.monotonic() - started >= 0, "clock")
        args.out.write_bytes(canonical(result))
        print(json.dumps(result, sort_keys=True))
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

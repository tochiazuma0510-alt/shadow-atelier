#!/usr/bin/env python3
"""Owner-generated targeted grade-two join core v7.

This executable authenticates the three independent parents and owns the
forward ancestry of every later row.  It intentionally contains no Task565
fallback, inverse physical-row map, result-dependent run, or result-dependent
digest constant.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable

import numpy as np


SCHEMA = "d972.r07.targeted-grade2-owner-generated-join.v7"
RHO2_VARIANTS = (
    # The first entry is retained only as an authenticated legacy dialect.
    ("d972.r07.a0.fresh-precision2-endpoint-signature.v5",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V5_CANDIDATE",
     "d972.r07.a0.fresh-precision2-endpoint-signature.v6.checker",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V6_CHECKER_PASS"),
    # Task791's producer/checker boundary.  A v5 payload cannot masquerade
    # as this dialect, and a future v6 producer is not tied to old hashes.
    ("d972.r07.a0.fresh-precision2-endpoint-signature.v6",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V6_CANDIDATE",
     "d972.r07.a0.fresh-precision2-endpoint-signature.v7.checker",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V7_CHECKER_PASS"),
    # Task824/829: the accepted endpoint producer/checker pair.  This entry
    # is deliberately a complete dialect tuple, never a loose version.
    ("d972.r07.a0.fresh-precision2-endpoint-signature.v9",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CANDIDATE",
     "d972.r07.a0.fresh-precision2-endpoint-signature.v9.checker",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS"),
)
P1_VARIANTS = {
    "d972.r07.canonical-p1-dag-degree2-lift.v6":
    "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE",
    "d972.r07.canonical-p1-dag-degree2-lift.v7":
    "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE",
    # Task827's completed producer v8 candidate.  Its separate checkpoint
    # schema/status is intentionally not a P1 terminal variant.
    "d972.r07.canonical-p1-dag-degree2-lift.v8":
    "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE",
}

PHYSICAL_WIDTH = 48_384
PHYSICAL_PACKED_BYTES = 12_096
PHYSICAL_LOWER_WIDTH = 32_260
P1_ROWS = 8_059
P1_ROW_WIDTH = 145_152
P1_ROW_BYTES = 36_288
P1_CACHE_BYTES = P1_ROWS * P1_ROW_BYTES
# Task554 is the grade-one source from which the degree-two Presentation1 is
# replayed.  Keeping these widths named prevents a grade-one rank from being
# silently reused as the physical grade-two lower rank.
SOURCE_BASE_WIDTH = 6 * 2 * 504
SOURCE_BLOCK_WIDTH = SOURCE_BASE_WIDTH * 3
SOURCE_TOTAL_WIDTH = SOURCE_BLOCK_WIDTH * 4
# Logical precision-one rows are assembled from the authenticated Task554
# lower/grade blobs.  They are deliberately distinct from the canonical P1
# degree-two cache rows above.
SOURCE_DEGREE0_WIDTH = SOURCE_BASE_WIDTH * 4
SOURCE_DEGREE1_WIDTH = SOURCE_TOTAL_WIDTH
SOURCE_PRECISION1_WIDTH = SOURCE_DEGREE0_WIDTH + SOURCE_DEGREE1_WIDTH + 8
SOURCE_PRECISION1_BYTES = SOURCE_PRECISION1_WIDTH // 4
LOWER_AUX_WIDTH = 8
LOWER_ECHELON_WIDTH = SOURCE_BASE_WIDTH + LOWER_AUX_WIDTH
TASK554_RUN = "33677346616"
TASK554_ATTEMPT = "1"
TASK554_HEAD = "22c6dddb43d107c05e65f53ad898823ae8ebe276"
TASK554_BODY_DIGESTS = (
    "1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865",
    "9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74",
    "d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6",
    "a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac",
    "642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01",
)
TASK554_OLD_RANKS = (505, 503, 503, 503)
TASK554_NEW_RANKS = (1509, 1512, 1512, 1512)
TASK554_ORIGIN_RANGES = ((0, 2064), (2064, 4120),
                         (4120, 6176), (6176, 8232))
TASK554_STATE_HEAD_SCHEMA = "d972.r07.a0.first-rung-grade1.v3.state.head"
TASK554_STATE_SCHEMA = "d972.r07.a0.first-rung-grade1.v3.state"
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

# Task829 binds the external acquisition separately from the payload bytes.
# These values are API/envelope evidence for the accepted artifact; they are
# not inferred from a download-directory name or from the endpoint manifest.
ACQUISITION_SCHEMA = "d972.r07.targeted-grade2.rho2-v9.acquisition.v1"
ACQUISITION_FIELDS = {
    "schema": ACQUISITION_SCHEMA,
    "repository": "tochiazuma0510-alt/shadow-atelier",
    "run_id": 33839962829,
    "run_attempt": 1,
    "head_sha": "17a8439c766d92719d7ae7d35846ea444da598fa",
    "workflow_path": ".github/workflows/d972-r07-a0-fresh-precision2-endpoint-v17.yml",
    "workflow_id": 349904905,
    "event": "push",
    "conclusion": "success",
    "artifact_id": 9925190479,
    "artifact_name": "task640-fresh-rho2-v17-33839962829-1",
    "artifact_archive_bytes": 6049643,
    "artifact_digest": "sha256:01722bfda081e577195aa6ca9c0bba3425a50dcfd829eca6ac23e33cb5d79ca4",
}
V9_MANIFEST_BYTES = 26047
V9_MANIFEST_SHA256 = "55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488"
V9_VERDICT_BYTES = 418
V9_VERDICT_SHA256 = "cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848"
V9_PAYLOAD_RECEIPTS = {
    "rho2_packed": {"file": "rho2.bin", "bytes": 12096,
                    "sha256": "b41b9e69fc1257bb1542062a2496bc94bd3cbe6b01e03aba653dae2e4af17c2e"},
    "rho2_dense": {"file": "rho2-dense.bin", "bytes": 48384,
                   "sha256": "abfafbc7521af43c75f1b5a73a6da5d37b90ec1648b649401d684a58cf16752e"},
    "lower_dense": {"file": "lower-dense.bin", "bytes": 32260,
                    "sha256": "c5657f998c12426cb1f2c1b4ae1e3a99ce4df9d61101eb33fba7921303bb4830"},
    "target_dense": {"file": "target-dense.bin", "bytes": 80644,
                     "sha256": "122dca3cf3dc3299214f1ba4c2bc5b82dbe64e510f8aef482329316c2a935ea2"},
    "path_signatures": {"file": "path-signatures.json", "bytes": 28393211,
                        "sha256": "ef7fbd1d44647c058b33a1c18894ff5411dcd7870e7cf7e24b6763b68557ab25"},
    "signature_buckets": {"file": "signature-buckets.json", "bytes": 46469668,
                          "sha256": "e67876dce3bb144ad6afa4895236c8fc37fbc0488c135f9903d8288039829c43"},
    "roots": {"file": "authenticated-roots.json", "bytes": 255846,
              "sha256": "af1b035e0eb0af6e593770affb52a52905609fd9c19e988b0b7e8cf69e7592c5"},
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


def validate_acquisition_receipt(root: Path, receipt: Any,
                                 cap: int) -> tuple[dict[str, Any], bytes]:
    """Validate the external accepted-artifact envelope independently.

    The run/artifact identity is commissioning evidence.  It is therefore
    compared as a complete canonical object, rather than reconstructed from
    payload bytes or a directory name.
    """
    require(isinstance(receipt, dict) and receipt.get("file") ==
            "acquisition.json", "rho2_acquisition_filename")
    raw = read_receipt(root, receipt, cap, "rho2_acquisition")
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("rho2_acquisition_json") from exc
    require(isinstance(value, dict) and canonical(value) == raw and
            value == ACQUISITION_FIELDS, "rho2_acquisition_fields")
    return value, raw


def validate_v9_receipts(manifest: dict[str, Any], manifest_raw: bytes,
                         root: Path, manifest_receipt: Any) -> None:
    """Bind the exact accepted Task824 manifest and seven payload receipts."""
    require(len(manifest_raw) == V9_MANIFEST_BYTES and
            sha(manifest_raw) == V9_MANIFEST_SHA256 and
            manifest_receipt == {"file": "manifest.json",
                                 "bytes": V9_MANIFEST_BYTES,
                                 "sha256": V9_MANIFEST_SHA256},
            "rho2_v9_manifest_receipt")
    require(manifest.get("files") == V9_PAYLOAD_RECEIPTS,
            "rho2_v9_payload_receipts")


def validate_rho2_checker_dialect(variant: tuple[str, str, str, str],
                                  checker_value: Any) -> None:
    """Keep payload and checker dialects paired, including legacy entries."""
    require(isinstance(checker_value, dict) and
            checker_value.get("schema") == variant[2] and
            checker_value.get("marker") == variant[3],
            "rho2_checker_dialect")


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
            base = ORDER[segment]
            return segment, base, index - base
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


def compact_instruction_descriptor(record: dict[str, Any]
                                   ) -> dict[str, Any]:
    """One topological DAG node with direct parents only."""
    node = int(record["node"])
    segment, base, _ = _parent_segment(node)
    parents: list[dict[str, Any]] = []
    origin = record["origin"]
    if origin["kind"] == "actor":
        parent = base + int(origin["parent"])
        require(parent < node, "dag_origin_parent_order")
        parents.append({"role": "origin_actor", "node": parent,
                        "letter": int(origin["letter"])})
    for local, coefficient in record["reductions"]:
        parent = base + int(local)
        require(parent < node, "dag_reduction_parent_order")
        parents.append({"role": "reduction", "node": parent,
                        "coefficient": int(coefficient)})
    value = {
        "schema": "d972.r07.p1.compact-global-dag-node.v1",
        "node": node, "segment": segment,
        "origin": record["origin"],
        "reductions": [[base + int(local), int(coefficient)]
                       for local, coefficient in record["reductions"]],
        "scale": int(record["scale"]),
        "direct_parents": parents,
        "p1_sha256": record["p1_sha256"],
        "row_receipt": dict(record["row_receipt"]),
        "predecessor": record["predecessor"],
        "ancestry_sha256": record["ancestry_sha256"],
    }
    value["node_descriptor_sha256"] = sha(canonical(value))
    return value


def validate_p1_durable_headers(root: Path, manifest: dict[str, Any],
                                caps: dict[str, int]) -> dict[str, Any]:
    """Authenticate fixed paths/sizes; the owned cursor validates rows once."""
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
    digest_string(cache_rec["sha256"], "p1_cache_digest_shape")
    digest_string(instruction_rec["sha256"], "instruction_stream_digest_shape")
    require(instruction_rec.get("final_head") == manifest["ancestry_sha256"],
            "instruction_final_head")
    digest_string(manifest["ancestry_sha256"], "p1_ancestry_digest_shape")
    return {"rows": P1_ROWS, "cache_sha256": cache_rec["sha256"],
            "instruction_sha256": instruction_rec["sha256"],
            "ancestry_sha256": manifest["ancestry_sha256"],
            "cache_bytes": cache_size, "instruction_bytes": instruction_size,
            "cursor_authenticated": False}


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


def rho2_variant(schema: Any, marker: Any) -> tuple[str, str, str, str]:
    """Select a complete payload/checker dialect, never a loose version."""
    for variant in RHO2_VARIANTS:
        if schema == variant[0] and marker == variant[1]:
            return variant
    raise NotReady("NOT_READY:parent.rho2.versioned_schema")


def validate_rho2_parent(parent: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    manifest_rec = parent["manifest"]
    require(isinstance(manifest_rec, dict) and
            manifest_rec.get("file") == "manifest.json",
            "rho2_manifest_filename")
    manifest_raw = read_receipt(root, manifest_rec, caps["manifest_bytes"],
                                "rho2_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    variant = rho2_variant(manifest.get("schema"), manifest.get("marker"))
    acquisition, acquisition_raw = validate_acquisition_receipt(
        root, parent.get("acquisition"), caps["manifest_bytes"])
    if variant[0] == RHO2_VARIANTS[-1][0]:
        validate_v9_receipts(manifest, manifest_raw, root, manifest_rec)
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
    if variant[0] == RHO2_VARIANTS[-1][0]:
        require(sorted(launch_files, key=lambda x: x["file"]) ==
                sorted(V9_PAYLOAD_RECEIPTS.values(),
                       key=lambda x: x["file"]),
                "rho2_v9_launch_file_binding")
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
    if variant[0] == RHO2_VARIANTS[-1][0]:
        require(checker == {"file": "task640-verdict.json",
                            "bytes": V9_VERDICT_BYTES,
                            "sha256": V9_VERDICT_SHA256},
                "rho2_v9_verdict_receipt")
    checker_raw = read_receipt(root, checker, caps["manifest_bytes"],
                               "rho2_checker")
    checker_value = json.loads(checker_raw.decode("ascii"))
    if variant[0] == RHO2_VARIANTS[-1][0]:
        require(len(checker_raw) == V9_VERDICT_BYTES and
                sha(checker_raw) == V9_VERDICT_SHA256 and
                canonical(checker_value) == checker_raw,
                "rho2_v9_verdict_canonical")
    require(set(checker_value) == {
        "schema", "marker", "payload_manifest_sha256", "rho2_sha256",
        "lower_coordinates_checked", "top_coordinates_checked",
        "cross_checked", "verified"}, "rho2_checker_keys")
    validate_rho2_checker_dialect(variant, checker_value)
    require(checker_value["payload_manifest_sha256"] == sha(manifest_raw)
            and checker_value["rho2_sha256"] == sha(packed)
            and checker_value["lower_coordinates_checked"] == PHYSICAL_LOWER_WIDTH
            and checker_value["top_coordinates_checked"] == PHYSICAL_WIDTH
            and checker_value["cross_checked"] is False
            and checker_value["verified"] is False, "rho2_checker_binding")
    return {"root": root, "manifest": manifest, "manifest_raw": manifest_raw,
            "manifest_sha256": sha(manifest_raw), "blobs": blobs,
            "rho2_dense": decoded, "checker": checker_value,
            "acquisition": acquisition, "acquisition_raw": acquisition_raw,
            "variant": {"schema": variant[0], "marker": variant[1],
                        "checker_schema": variant[2],
                        "checker_marker": variant[3]}}


def validate_p1_parent(parent: dict[str, Any], caps: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    manifest_rec = parent["manifest"]
    require(isinstance(manifest_rec, dict) and
            manifest_rec.get("file") == "manifest.json",
            "p1_manifest_filename")
    manifest_raw = read_receipt(root, manifest_rec, caps["manifest_bytes"],
                                "p1_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(manifest.get("schema") in P1_VARIANTS and
            manifest.get("status") == P1_VARIANTS[manifest.get("schema")],
            "p1_schema_status")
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
    stream = validate_p1_durable_headers(root, manifest, caps)
    return {"root": root, "manifest": manifest, "manifest_raw": manifest_raw,
            "manifest_sha256": sha(manifest_raw), "stream": stream}


def _task554_receipt_list(root: Path, value: Any, caps: dict[str, int],
                          reason: str) -> dict[str, dict[str, Any]]:
    require(isinstance(value, list) and value, reason + ":list")
    by_name: dict[str, dict[str, Any]] = {}
    for receipt in value:
        require(isinstance(receipt, dict) and set(receipt) ==
                {"file", "bytes", "sha256"}, reason + ":entry")
        name = receipt.get("file")
        require(isinstance(name, str) and name and Path(name).name == name,
                reason + ":name")
        require(name not in by_name and plain_int(receipt.get("bytes")) and
                receipt["bytes"] >= 0, reason + ":duplicate")
        digest_string(receipt.get("sha256"), reason + ":sha256")
        # Authenticate each durable blob now, but retain only its receipt.
        # Presentation1 reopens one packed row on demand, keeping the
        # Task554 family out of the resident working set.
        size, actual = file_sha(root / name, caps["task554_durable_bytes"])
        require(size == receipt["bytes"] and actual == receipt["sha256"],
                reason + ":digest")
        by_name[name] = dict(receipt)
    return by_name


def _task554_blob_names(body: dict[str, Any], index: int) -> set[str]:
    """Derive the raw-state roster from the authenticated body, never a map."""
    names: set[str] = set()
    if index == -1:
        old_blocks = body.get("old_blocks")
        packets = body.get("packets")
        residual = body.get("residual_blob")
        require(isinstance(old_blocks, list) and len(old_blocks) == 4,
                "task554_prepare_old_blocks")
        require(isinstance(packets, list) and len(packets) == 4,
                "task554_prepare_packets")
        require(isinstance(residual, dict), "task554_prepare_residual")
        for old in old_blocks:
            require(isinstance(old, dict), "task554_old_block")
            for key in ("lower_basis_blob", "lifted_grade_blob"):
                receipt = old.get(key)
                require(isinstance(receipt, dict) and
                        isinstance(receipt.get("file"), str),
                        "task554_old_blob:" + key)
                names.add(receipt["file"])
        for packet in packets:
            require(isinstance(packet, dict) and
                    isinstance(packet.get("blob"), dict) and
                    isinstance(packet["blob"].get("file"), str),
                    "task554_packet_blob")
            names.add(packet["blob"]["file"])
        require(isinstance(residual.get("file"), str),
                "task554_residual_file")
        names.add(residual["file"])
    else:
        receipt = body.get("basis_blob")
        require(isinstance(receipt, dict) and
                isinstance(receipt.get("file"), str),
                "task554_basis_blob")
        names.add(receipt["file"])
    return names


def _validate_expression_stream(value: Any, bound: int, reason: str,
                                earlier_than: int | None = None) -> None:
    """Validate a flat GF(3) expression and its prior-only bound."""
    require(isinstance(value, list), reason + ":shape")
    limit = bound if earlier_than is None else earlier_than
    previous = -1
    for pair in value:
        require(isinstance(pair, list) and len(pair) == 2 and
                plain_int(pair[0]) and plain_int(pair[1]) and
                0 <= pair[0] < limit and pair[1] in (1, 2),
                reason + ":entry")
        require(pair[0] > previous, reason + ":canonical")
        previous = pair[0]


def _validate_task554_body(body: dict[str, Any], index: int) -> None:
    require(isinstance(body, dict), "task554_body_object")
    if index == -1:
        old_blocks = body.get("old_blocks")
        origins = body.get("defect_origins")
        packets = body.get("packets")
        require(isinstance(old_blocks, list) and len(old_blocks) == 4,
                "task554_old_block_count")
        require(isinstance(origins, list) and len(origins) == 8232,
                "task554_defect_origin_count")
        require(isinstance(packets, list) and len(packets) == 4,
                "task554_packet_count")
        cursor = 0
        for character, old in enumerate(old_blocks):
            rank = TASK554_OLD_RANKS[character]
            require(isinstance(old, dict) and
                    old.get("character_index") == character and
                    old.get("character") == list(CHARACTERS[character]) and
                    old.get("rank") == rank,
                    "task554_old_rank")
            record = old.get("record")
            require(isinstance(record, dict) and
                    record.get("character") == list(CHARACTERS[character]) and
                    record.get("rank") == rank and
                    record.get("attempts") == 44 + 4 * rank and
                    record.get("actor_order") == list(ACTORS) and
                    record.get("queue_exhausted") is True and
                    isinstance(record.get("seed_reductions"), list) and
                    len(record["seed_reductions"]) == 44 and
                    isinstance(record.get("dag_nodes"), list) and
                    len(record["dag_nodes"]) == rank and
                    isinstance(record.get("actor_transitions"), list) and
                    len(record["actor_transitions"]) == rank and
                    all(isinstance(row, list) and len(row) == 4
                        for row in record["actor_transitions"]),
                    "task554_old_record")
            for expression in record["seed_reductions"]:
                _validate_expression_stream(expression, rank,
                                            "task554_seed_reduction")
            for row in record["actor_transitions"]:
                for expression in row:
                    _validate_expression_stream(expression, rank,
                                                "task554_actor_transition")
            for pivot, node in enumerate(record["dag_nodes"]):
                require(isinstance(node, dict) and node.get("pivot") == pivot
                        and plain_int(node.get("lead"))
                        and 0 <= node["lead"] < LOWER_ECHELON_WIDTH
                        and node.get("scale") in (1, 2),
                        "task554_old_dag_node")
                _validate_expression_stream(node.get("reductions"), rank,
                                            "task554_old_dag_reduction", pivot)
            expected_range = TASK554_ORIGIN_RANGES[character]
            require(old.get("defect_origin_range") == list(expected_range)
                    and expected_range[0] == cursor,
                    "task554_origin_range")
            for seed in range(1, 45):
                origin = origins[cursor]
                require(isinstance(origin, dict) and origin.get("id") == cursor
                        and origin.get("kind") == "seed"
                        and origin.get("lower_character") == character
                        and origin.get("seed") == seed,
                        "task554_seed_origin")
                cursor += 1
            for pivot in range(rank):
                for letter in ACTORS:
                    origin = origins[cursor]
                    require(isinstance(origin, dict) and
                            origin.get("id") == cursor and
                            origin.get("kind") == "transition" and
                            origin.get("lower_character") == character and
                            origin.get("pivot") == pivot and
                            origin.get("letter") == letter,
                            "task554_transition_origin")
                    cursor += 1
        require(cursor == len(origins), "task554_origin_eof")
        for packet_index, packet in enumerate(packets):
            require(isinstance(packet, dict) and
                    packet.get("character") == list(CHARACTERS[packet_index])
                    and packet.get("origin_count") == len(origins) and
                    isinstance(packet.get("blob"), dict),
                    "task554_packet_record")
    else:
        rank = TASK554_NEW_RANKS[index]
        require(body.get("phase") == "block" and
                body.get("character_index") == index and
                body.get("character") == list(CHARACTERS[index]) and
                body.get("origin_count") == 8232 and
                body.get("attempts") == 8232 + 4 * rank and
                body.get("actor_order") == list(ACTORS) and
                body.get("queue_exhausted") is True and
                body.get("rank") == rank, "task554_new_metadata")
        nodes = body.get("dag_nodes")
        reductions = body.get("origin_reductions")
        transitions = body.get("actor_transitions")
        leads = body.get("pivot_leads")
        require(isinstance(nodes, list) and len(nodes) == rank,
                "task554_new_dag_count")
        require(isinstance(reductions, list) and len(reductions) == 8232,
                "task554_new_origin_count")
        require(isinstance(transitions, list) and len(transitions) == rank
                and all(isinstance(row, list) and len(row) == 4
                        for row in transitions),
                "task554_new_transition_count")
        require(isinstance(leads, list) and len(leads) == rank and
                len(set(leads)) == rank, "task554_new_leads")
        for expression in reductions:
            _validate_expression_stream(expression, rank,
                                        "task554_new_origin_reduction")
        for row in transitions:
            for expression in row:
                _validate_expression_stream(expression, rank,
                                            "task554_new_actor_transition")
        for pivot, node in enumerate(nodes):
            require(isinstance(node, dict) and node.get("pivot") == pivot
                    and node.get("lead") == leads[pivot]
                    and plain_int(leads[pivot])
                    and 0 <= leads[pivot] < SOURCE_BLOCK_WIDTH
                    and node.get("scale") in (1, 2),
                    "task554_new_dag_node")
            _validate_expression_stream(node.get("reductions"), rank,
                                        "task554_new_dag_reduction", pivot)
        digest_string(body.get("dag_sha256"), "task554_new_dag_digest_shape")
        require(body["dag_sha256"] == sha(canonical(nodes)),
                "task554_new_dag_digest")


def _validate_task554_state(value: Any, index: int,
                            caps: dict[str, int]) -> dict[str, Any]:
    require(isinstance(value, dict) and set(value) ==
            {"root", "head", "body", "files"},
            "task554_state_descriptor")
    root_value = value["root"]
    require(isinstance(root_value, str) and root_value and
            Path(root_value).is_absolute(), "task554_state_root")
    root = Path(root_value).absolute()
    stem = "prepare" if index == -1 else "block-" + str(index)
    expected_digest = TASK554_BODY_DIGESTS[0 if index == -1 else index + 1]
    head_receipt = value["head"]
    body_receipt = value["body"]
    require(isinstance(head_receipt, dict) and
            head_receipt.get("file") == stem + ".HEAD",
            "task554_head_receipt")
    require(isinstance(body_receipt, dict) and
            body_receipt.get("file") == stem + "." + expected_digest + ".json"
            and body_receipt.get("sha256") == expected_digest,
            "task554_body_receipt")
    files = _task554_receipt_list(root, value["files"], caps,
                                  "task554_state_files")
    require(set(files) >= {head_receipt["file"], body_receipt["file"]},
            "task554_state_receipt_membership")
    head_raw = read_receipt(root, files[head_receipt["file"]],
                            caps["task554_durable_bytes"],
                            "task554_head")
    body_raw = read_receipt(root, files[body_receipt["file"]],
                            caps["task554_durable_bytes"],
                            "task554_body")
    try:
        head = json.loads(head_raw.decode("ascii"))
        body = json.loads(body_raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("task554_state_json") from exc
    require(canonical(head) == head_raw and canonical(body) == body_raw,
            "task554_state_canonical")
    require(body.get("schema") == TASK554_STATE_SCHEMA and
            body.get("phase") == ("prepare" if index == -1 else "block"),
            "task554_state_schema")
    require(body.get("parent_sha256") ==
            (None if index == -1 else TASK554_BODY_DIGESTS[0]),
            "task554_state_parent")
    require(head == {"body_sha256": expected_digest,
                     "parent_sha256": None if index == -1 else
                     TASK554_BODY_DIGESTS[0],
                     "schema": TASK554_STATE_HEAD_SCHEMA,
                     "stem": stem}, "task554_head_binding")
    _validate_task554_body(body, index)
    expected_blobs = _task554_blob_names(body, index)
    require(set(files) == expected_blobs | {head_receipt["file"],
                                            body_receipt["file"]},
            "task554_state_roster")
    return {"root": root, "head": head, "body": body, "files": files,
            "body_sha256": expected_digest, "index": index,
            "durable_cap": caps["task554_durable_bytes"]}


def validate_task554_parent(parent: Any, caps: dict[str, int]) -> dict[str, Any]:
    """Authenticate the five immutable Task554 states used as raw source."""
    if parent is None:
        raise NotReady("NOT_READY:parent.task554")
    required = {"source_run", "source_attempt", "source_head",
                "prepare", "blocks"}
    require(isinstance(parent, dict) and set(parent) == required,
            "task554_parent_shape")
    require(parent["source_run"] == TASK554_RUN and
            isinstance(parent["source_run"], str) and
            parent["source_attempt"] == TASK554_ATTEMPT and
            isinstance(parent["source_attempt"], str) and
            parent["source_head"] == TASK554_HEAD and
            isinstance(parent["source_head"], str), "task554_parent_identity")
    prepare = _validate_task554_state(parent["prepare"], -1, caps)
    blocks_value = parent["blocks"]
    require(isinstance(blocks_value, list) and len(blocks_value) == 4,
            "task554_block_count")
    blocks = []
    for index, value in enumerate(blocks_value):
        block = _validate_task554_state(value, index, caps)
        require(block["head"].get("parent_sha256") ==
                prepare["body_sha256"], "task554_block_parent")
        blocks.append(block)
    return {"source_run": TASK554_RUN, "source_attempt": TASK554_ATTEMPT,
            "source_head": TASK554_HEAD, "prepare": prepare,
            "blocks": blocks}


def validate_caps(value: Any) -> dict[str, int]:
    required = {"manifest_bytes", "rho2_durable_bytes", "p1_durable_bytes",
                "task554_durable_bytes", "instruction_bytes", "resident_bytes"}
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
            result["task554_durable_bytes"] >= 1 and
            result["instruction_bytes"] >= 1 and result["resident_bytes"] >=
            PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH, "launch_cap_too_small")
    return result


def validate_launch(path: Path, caps_override: dict[str, int] | None = None
                    ) -> dict[str, Any]:
    launch, launch_raw = canonical_json(path, 16 * 1024 * 1024)
    require(launch.get("schema") == SCHEMA and
            set(launch) == {"schema", "rho2_parent", "p1_parent",
                            "task554_parent", "caps"}, "launch_schema")
    caps = validate_caps(launch["caps"])
    if caps_override is not None:
        require(caps == caps_override, "launch_cap_override")
    for key in ("rho2_parent", "p1_parent"):
        parent = launch[key]
        expected_keys = ({"root", "manifest", "files", "checker",
                          "acquisition"} if key == "rho2_parent" else
                         {"root", "manifest", "files"})
        require(isinstance(parent, dict) and set(parent) == expected_keys,
                "launch_parent_shape")
        require(isinstance(parent.get("root"), str) and parent["root"] and
                Path(parent["root"]).is_absolute(),
                "launch_parent_root")
        require(isinstance(parent.get("manifest"), dict),
                "launch_parent_manifest_receipt")
    rho2 = validate_rho2_parent(launch["rho2_parent"], caps)
    p1 = validate_p1_parent(launch["p1_parent"], caps)
    task554 = validate_task554_parent(launch.get("task554_parent"), caps)
    return {"launch": launch, "launch_raw": launch_raw,
            "launch_sha256": sha(launch_raw), "caps": caps,
            "rho2": rho2, "p1": p1, "task554": task554}


def descriptor_digest(value: Any) -> str:
    """Hash a canonical descriptor; the hash never replaces its contents."""
    return sha(canonical(value))


def validate_connection_source(value: Any) -> None:
    """Bind a connection offer to its nested lift2 and basis nodes."""
    require(isinstance(value, dict) and value.get("kind") == "connection",
            "connection_source_descriptor")
    offer = value.get("offer")
    require(plain_int(offer) and 0 <= offer < P1_ROWS,
            "connection_source_offer")
    lift2 = value.get("lift2")
    require(isinstance(lift2, dict), "connection_lift2_receipt")
    basis = lift2.get("basis")
    require(isinstance(basis, dict) and plain_int(lift2.get("node")) and
            plain_int(basis.get("node")), "connection_basis_receipt")
    require(basis["node"] == lift2["node"] == offer,
            "connection_basis_node")


def validate_orbit_references(value: Any) -> None:
    """Bind every orbit reference to the node inside its attached basis."""
    require(isinstance(value, list), "orbit_reference_list")
    for reference in value:
        require(isinstance(reference, dict) and plain_int(reference.get("node"))
                and isinstance(reference.get("basis"), dict),
                "orbit_reference")
        basis = reference["basis"]
        require(plain_int(basis.get("node")), "orbit_basis_node_shape")
        require(basis["node"] == reference["node"], "orbit_basis_node")


class PackedEchelon:
    """Exact GF(3) reducer with separate raw and normalized representations.

    Rows are keyed by their actual leading coordinate; ``pivot_order`` is the
    insertion order used by all flat expressions.  Production callers attach
    only a typed descriptor, so a 12,096-byte physical row is not retained.
    The optional row copy is kept solely for bounded fixtures.
    """

    def __init__(self, width: int):
        require(plain_int(width) and width > 0 and width % 4 == 0,
                "echelon_width")
        self.width = width
        self.rows: dict[int, np.ndarray] = {}
        self.raw: list[dict[str, Any]] = []
        self.pivot_order: list[int] = []
        self.pivot_ids: dict[int, int] = {}

    def reduce_with_transcript(self, row: np.ndarray
                               ) -> tuple[np.ndarray, list[list[int]]]:
        value = np.asarray(row, dtype=np.uint8).reshape(-1).copy()
        require(value.size == self.width and not np.any(value > 2),
                "echelon_row")
        transcript: list[list[int]] = []
        for lead in sorted(self.rows):
            coefficient = int(value[lead])
            if coefficient:
                add_mod3(value, self.rows[lead], -coefficient)
                transcript.append([self.pivot_ids[lead], coefficient])
        return value, transcript

    def insert(self, row: np.ndarray, ancestry: Any = None) -> bool:
        value, transcript = self.reduce_with_transcript(row)
        nonzero = np.flatnonzero(value)
        if not len(nonzero):
            return False
        lead = int(nonzero[0])
        scale = 1 if int(value[lead]) == 1 else 2
        if scale == 2:
            value = ((2 * value.astype(np.uint16)) % 3).astype(np.uint8)
        require(int(value[lead]) == 1 and lead not in self.rows,
                "echelon_lead")
        pivot_id = len(self.raw)
        self.rows[lead] = value
        self.pivot_ids[lead] = pivot_id
        self.pivot_order.append(lead)
        keep_raw = ancestry is None or (isinstance(ancestry, dict) and
                                        ancestry.get("keep_raw") is True)
        self.raw.append({"raw": np.asarray(row, dtype=np.uint8).copy()
                         if keep_raw else None,
                         "lead": lead, "scale": scale,
                         "reductions": transcript,
                         "ancestry": ancestry})
        return True

    def insert_descriptor(self, row: np.ndarray, descriptor: dict[str, Any]
                          ) -> dict[str, Any]:
        """Insert one row and return its complete flat physical receipt."""
        before = len(self.raw)
        value, reductions = self.reduce_with_transcript(row)
        nonzero = np.flatnonzero(value)
        if not len(nonzero):
            return {"accepted": False, "reductions": reductions,
                    "raw_descriptor": descriptor_digest(descriptor),
                    "raw": descriptor}
        lead = int(nonzero[0])
        scale = 1 if int(value[lead]) == 1 else 2
        raw = np.asarray(row, dtype=np.uint8).reshape(-1)
        raw_receipt = dict(descriptor)
        raw_receipt["raw_row_sha256"] = sha(raw.tobytes())
        raw_receipt["raw_descriptor_sha256"] = descriptor_digest(descriptor)
        accepted = self.insert(raw, {"raw_descriptor": raw_receipt})
        require(accepted and len(self.raw) == before + 1, "descriptor_insert")
        return {"accepted": True, "pivot": len(self.raw) - 1,
                "lead": lead, "scale": scale, "reductions": reductions,
                "raw": raw_receipt}

    def physical_insert(self, row: np.ndarray, raw_descriptor: dict[str, Any]
                        ) -> dict[str, Any]:
        """Insert with a complete raw-to-normalized physical receipt."""
        reduced, reductions = self.reduce_with_transcript(row)
        nonzero = np.flatnonzero(reduced)
        if not len(nonzero):
            return {"accepted": False, "prior_S_reductions": reductions,
                    "raw": raw_descriptor}
        lead = int(nonzero[0])
        scale = 1 if int(reduced[lead]) == 1 else 2
        normalized = {
            "kind": "physical-insertion",
            "raw": raw_descriptor,
            "raw_descriptor_sha256": descriptor_digest(raw_descriptor),
            "prior_S_reductions": reductions,
            "actual_lead": lead,
            "normalization_scale": scale,
        }
        accepted = self.insert(np.asarray(row, dtype=np.uint8),
                               {"raw_descriptor": normalized,
                                "keep_raw": False})
        require(accepted, "physical_insert_acceptance")
        return {"accepted": True, "pivot": len(self.raw) - 1,
                "lead": lead, "scale": scale,
                "ancestry": normalized}


OCCURRENCES = ((0, 0, 1), (1, 0, 2), (2, 0, 1),
               (3, 1, 2), (4, 1, 2), (5, 1, 1))
PURE_WORDS = {
    (0, 0): (),
    (0, 1): (-2,) * 9,
    (1, 0): (-2, -2, 1, 1, 2, 1, 2, 1, 1),
    (1, 1): (-2, -2, -2, -1, -2, -1, -1, -1, -2, -1),
}
PREFIX_DERIVATION = (
    "identity", "tags(g760)[2]", "tags(g760)[2]",
    "tags(g760)[5] * tags(g760)[4]^-1", "tags(g760)[5]",
    "tags(g760)[5]",
)


def source_coord(tag: int, component: int, monomial: int, psl: int) -> int:
    require(0 <= tag < 6 and 0 <= component < 2 and 0 <= monomial < 6
            and 0 <= psl < 504, "source_coordinate")
    return (((tag * 2 + component) * 6 + monomial) * 504) + psl


def physical_coord(character: int, block: int, component: int,
                   monomial: int, psl: int) -> int:
    require(0 <= character < 4 and 0 <= block < 2 and 0 <= component < 2
            and 0 <= monomial < 6 and 0 <= psl < 504,
            "physical_coordinate")
    return ((((character * 2 + block) * 2 + component) * 6 + monomial)
            * 504) + psl


def decode_source(index: int) -> tuple[int, int, int, int]:
    require(plain_int(index) and 0 <= index < 6 * 2 * 6 * 504,
            "source_decode")
    psl = index % 504
    value = index // 504
    monomial = value % 6
    value //= 6
    component = value % 2
    return value // 2, component, monomial, psl


def decode_physical(index: int) -> tuple[int, int, int, int, int]:
    require(plain_int(index) and 0 <= index < PHYSICAL_WIDTH,
            "physical_decode")
    psl = index % 504
    value = index // 504
    monomial = value % 6
    value //= 6
    component = value % 2
    value //= 2
    block = value % 2
    return value // 2, block, component, monomial, psl


def canonical_sparse_entries(raw: Iterable[Iterable[int]], source_width: int,
                             destination_width: int
                             ) -> list[tuple[int, int, int]]:
    """Combine a forward sparse table in deterministic coordinate order."""
    accumulator: dict[tuple[int, int], int] = {}
    for entry in raw:
        pair = list(entry)
        require(len(pair) == 3 and all(plain_int(x) for x in pair),
                "map_entry")
        source, destination, coefficient = pair
        require(0 <= source < source_width and
                0 <= destination < destination_width, "map_coordinate")
        key = source, destination
        accumulator[key] = (accumulator.get(key, 0) + coefficient) % 3
    return [(source, destination, coefficient)
            for (source, destination), coefficient in sorted(accumulator.items())
            if coefficient]


def derive_adjoint(entries: Iterable[Iterable[int]], source_width: int,
                   destination_width: int) -> list[tuple[int, int, int]]:
    return canonical_sparse_entries(
        ((int(destination), int(source), int(coefficient))
         for source, destination, coefficient in entries),
        destination_width, source_width)


class SparseMap:
    """Canonical forward map and its mechanically derived transpose."""

    def __init__(self, source_width: int, destination_width: int,
                 entries: Iterable[Iterable[int]]):
        self.source_width = source_width
        self.destination_width = destination_width
        self.entries = canonical_sparse_entries(entries, source_width,
                                                destination_width)
        self.adjoint = derive_adjoint(self.entries, source_width,
                                      destination_width)

    def forward(self, vector: np.ndarray) -> np.ndarray:
        value = np.asarray(vector, dtype=np.uint8).reshape(-1)
        require(value.size == self.source_width and not np.any(value > 2),
                "map_forward_width")
        output = np.zeros(self.destination_width, dtype=np.uint8)
        for source, destination, coefficient in self.entries:
            output[destination] = (int(output[destination]) + coefficient *
                                   int(value[source])) % 3
        return output

    def transpose(self, covector: np.ndarray) -> np.ndarray:
        value = np.asarray(covector, dtype=np.uint8).reshape(-1)
        require(value.size == self.destination_width and not np.any(value > 2),
                "map_adjoint_width")
        output = np.zeros(self.source_width, dtype=np.uint8)
        for source, destination, coefficient in self.entries:
            output[source] = (int(output[source]) + coefficient *
                              int(value[destination])) % 3
        return output

    def structural_transpose(self) -> bool:
        require(self.adjoint == derive_adjoint(self.entries,
                                                self.source_width,
                                                self.destination_width),
                "map_transpose_structure")
        return True


def T_fwd(table: SparseMap, vector: np.ndarray) -> np.ndarray:
    return table.forward(vector)


def T_adj(table: SparseMap, covector: np.ndarray) -> np.ndarray:
    return table.transpose(covector)


def B_fwd(table: SparseMap, vector: np.ndarray) -> np.ndarray:
    return table.forward(vector)


def B_adj(table: SparseMap, covector: np.ndarray) -> np.ndarray:
    return table.transpose(covector)


def check_sparse_transpose(table: SparseMap, vector: np.ndarray,
                           covector: np.ndarray) -> None:
    require(dot_mod3(table.forward(vector), covector) ==
            dot_mod3(vector, table.transpose(covector)),
            "map_transpose_pairing")


def actor_word_apply(maps: dict[int, SparseMap], vector: np.ndarray,
                     word: Iterable[int]) -> np.ndarray:
    """Evaluate the recorded tuple as T[t1]...T[tm] on a column vector."""
    output = np.asarray(vector, dtype=np.uint8).reshape(-1).copy()
    exact_word = tuple(word)
    for letter in reversed(exact_word):
        require(letter in ACTORS and plain_int(letter), "actor_word_letter")
        output = maps[letter].forward(output)
    return output


def actor_word_adjoint_extend(maps: dict[int, SparseMap], covector: np.ndarray,
                              word: Iterable[int], appended: int
                              ) -> np.ndarray:
    """Right extension uses T_adj(a,t), not a reversed primal word."""
    require(appended in maps and plain_int(appended), "actor_extension_letter")
    # ``covector`` is already q[a,w].  The word is carried only as a
    # topological audit witness; no hidden reversal/re-evaluation is allowed.
    exact_word = tuple(word)
    require(all(letter in ACTORS for letter in exact_word),
            "actor_extension_word")
    return maps[appended].transpose(np.asarray(covector, dtype=np.uint8))


def dual_word_from_empty(maps: dict[int, SparseMap], empty: np.ndarray,
                         word: Iterable[int]) -> np.ndarray:
    """Construct q[a,w] by repeated right extension in actor order."""
    value = np.asarray(empty, dtype=np.uint8).reshape(-1).copy()
    exact_word: list[int] = []
    for letter in word:
        require(letter in maps and plain_int(letter), "dual_word_letter")
        value = maps[letter].transpose(value)
        exact_word.append(int(letter))
    return value


def compile_occurrence_map(raw_tables: Iterable[Iterable[int]]) -> SparseMap:
    """Build B occurrence-first, before any physical aggregation."""
    table = canonical_sparse_entries(raw_tables, 6 * 2 * 6 * 504,
                                     PHYSICAL_WIDTH)
    return SparseMap(6 * 2 * 6 * 504, PHYSICAL_WIDTH, table)


def compile_actor_map(raw_table: Iterable[Iterable[int]]) -> SparseMap:
    return SparseMap(6 * 2 * 6 * 504, 6 * 2 * 6 * 504, raw_table)


def build_forward_maps(actor_tables: dict[tuple[int, int], Iterable[Iterable[int]]],
                       occurrence_tables: dict[int, Iterable[Iterable[int]]]
                       ) -> dict[str, Any]:
    """Compile T/B tables from frozen coordinate records and check adjoints."""
    actors: dict[tuple[int, int], SparseMap] = {}
    for key in ((character, actor) for character in range(4)
                for actor in range(4)):
        require(key in actor_tables, "map_actor_table_missing")
        table = compile_actor_map(actor_tables[key])
        require(table.structural_transpose(), "map_actor_transpose")
        actors[key] = table
    aggregates: dict[int, SparseMap] = {}
    for character in range(4):
        require(character in occurrence_tables, "map_occurrence_missing")
        table = compile_occurrence_map(occurrence_tables[character])
        require(table.structural_transpose(), "map_occurrence_transpose")
        aggregates[character] = table
    return {"T": actors, "B": aggregates,
            "coordinate_order": {
                "characters": [list(x) for x in CHARACTERS],
                "actors": list(ACTORS), "monomials": [list(x) for x in MONOMIALS],
                "occurrences": [list(x) for x in OCCURRENCES]},
            "maps_sha256": descriptor_digest({
                "T": {str(key): table.entries for key, table in actors.items()},
                "B": {str(key): table.entries for key, table in aggregates.items()}})}


def inverse_actor_check(actor_maps: dict[int, SparseMap],
                        inverse_pairs: Iterable[tuple[int, int]],
                        basis_vectors: Iterable[np.ndarray]) -> None:
    for left, right in inverse_pairs:
        require(left in actor_maps and right in actor_maps,
                "actor_inverse_map_missing")
        for vector in basis_vectors:
            require(np.array_equal(actor_maps[right].forward(
                actor_maps[left].forward(vector)), vector),
                    "actor_inverse_map")


class Presentation1:
    """Read-only bridge from the authenticated parents to typed source rows.

    The Task554 bodies provide the independently reconstructed precision-one
    truncation; the P1 stream provides the authenticated source degree-two
    row.  No inverse map or caller-supplied lift payload is accepted.  A row
    is addressed only by its forward node index or origin.
    """

    def __init__(self, p1_parent: dict[str, Any],
                 task554_parent: dict[str, Any]):
        require(isinstance(p1_parent, dict) and
                isinstance(task554_parent, dict), "presentation_parents")
        self.p1 = p1_parent
        self.task554 = task554_parent
        manifest = p1_parent["manifest"]
        self.root = Path(p1_parent["root"]).absolute()
        self.cache_path = self.root / manifest["cache"]["path"]
        self.instruction_path = self.root / manifest["instruction"]["path"]
        prepare = task554_parent["prepare"]["body"]
        self.prepare = prepare
        self.blocks = [entry["body"] for entry in task554_parent["blocks"]]
        self.origins = prepare["defect_origins"]
        self._cache = self.cache_path.open("rb")
        self._instructions = self.instruction_path.open("rb")
        self._cache_digest = hashlib.sha256()
        self._instruction_digest = hashlib.sha256()
        self._cursor = -1
        self._predecessor = b"\0" * 32
        self._dag_nodes: list[dict[str, Any]] = []
        self._basis_descriptors: list[dict[str, Any]] = []
        self._current: tuple[int, dict[str, Any], bytes] | None = None
        self._current_basis: dict[str, Any] | None = None
        self._last_lift_node = -1
        self.accounting = {
            "instruction_lines_read": 0, "cache_rows_read": 0,
            "direct_cache_seeks": 0,
            "distinct_task554_reconstructions": 0,
            "dag_nodes_parsed": 0, "dag_nodes_emitted": 0,
        }

    def _instruction(self, node: int) -> tuple[dict[str, Any], bytes]:
        require(plain_int(node) and 0 <= node < P1_ROWS,
                "presentation_node")
        require(node == self._cursor + 1, "presentation_instruction_order")
        line = self._instructions.readline()
        require(line.endswith(b"\n"), "presentation_instruction_eof")
        expected_offset = node * P1_ROW_BYTES
        require(self._cache.tell() == expected_offset,
                "presentation_cache_cursor")
        raw_row = self._cache.read(P1_ROW_BYTES)
        require(len(raw_row) == P1_ROW_BYTES, "presentation_cache_eof")
        self.accounting["instruction_lines_read"] += 1
        self.accounting["cache_rows_read"] += 1
        self._instruction_digest.update(line)
        self._cache_digest.update(raw_row)
        try:
            record = json.loads(line[:-1].decode("ascii"))
        except (UnicodeError, ValueError) as exc:
            raise RuntimeError("presentation_instruction_json") from exc
        require(canonical(record) == line,
                "presentation_instruction_canonical")
        ancestry = validate_instruction_record(record, node, raw_row,
                                                self._predecessor)
        self._predecessor = bytes.fromhex(ancestry)
        self._cursor = node
        root = compact_instruction_descriptor(record)
        self._dag_nodes.append(root)
        self.accounting["dag_nodes_parsed"] += 1
        self.accounting["dag_nodes_emitted"] += 1
        self._current = (node, record, raw_row)
        self._current_basis = None
        if node == P1_ROWS - 1:
            require(self._instructions.read(1) == b"" and
                    self._cache.read(1) == b"", "presentation_stream_eof")
            manifest = self.p1["manifest"]
            require(self._instruction_digest.hexdigest() ==
                    manifest["instruction"]["sha256"],
                    "presentation_instruction_digest")
            require(self._cache_digest.hexdigest() ==
                    manifest["cache"]["sha256"],
                    "presentation_cache_digest")
            require(self._predecessor.hex() == manifest["ancestry_sha256"] and
                    manifest["instruction"]["final_head"] ==
                    manifest["ancestry_sha256"],
                    "presentation_final_ancestry")
            self.p1["stream"]["cursor_authenticated"] = True
        return record, raw_row

    def close(self) -> None:
        self._cache.close()
        self._instructions.close()

    def accounting_receipt(self) -> dict[str, int]:
        return {key: int(value) for key, value in self.accounting.items()}

    def _segment(self, node: int) -> tuple[int, int, int]:
        return _parent_segment(node)

    def _blob_row(self, state: dict[str, Any], local: int,
                  receipt: dict[str, Any], width: int, rows: int,
                  reason: str) -> np.ndarray:
        """Decode one authenticated Task554 packed row, without a family copy."""
        require(isinstance(state, dict) and isinstance(state.get("files"), dict),
                reason + ":state")
        require(isinstance(receipt, dict) and isinstance(receipt.get("file"), str),
                reason + ":receipt")
        name = receipt["file"]
        stored = state["files"].get(name)
        row_bytes = width // 4
        require(width % 4 == 0 and plain_int(rows) and rows > 0 and
                plain_int(local) and 0 <= local < rows and
                isinstance(stored, dict) and plain_int(stored.get("bytes")) and
                stored["bytes"] == rows * row_bytes,
                reason + ":shape")
        target = Path(state["root"]) / name
        info = regular(target)
        require(info.st_size == stored["bytes"], reason + ":size")
        start = local * row_bytes
        with target.open("rb") as stream:
            stream.seek(start)
            packed = stream.read(row_bytes)
        require(len(packed) == row_bytes, reason + ":eof")
        return unpack_trits(packed, width)

    def _precision_one(self, node: int) -> np.ndarray:
        """Reconstruct the exact 96,776-coordinate source row for ``node``.

        Old rows combine the character-local 6,048-coordinate lower slice,
        the complete 72,576-coordinate grade companion, and its eight
        auxiliary coordinates.  New rows contain only one character's
        18,144-coordinate degree-one slice.  This is the source presentation
        used by the degree-two truncation gate; it is not the 145,152-trit
        degree-two cache row.
        """
        segment, _base, local = self._segment(node)
        if segment < 4:
            state = self.task554["prepare"]
            body = self.prepare["old_blocks"][segment]
            lower = self._blob_row(
                state, local, body["lower_basis_blob"],
                LOWER_ECHELON_WIDTH, TASK554_OLD_RANKS[segment],
                "presentation_old_lower")
            grade = self._blob_row(
                state, local, body["lifted_grade_blob"],
                SOURCE_TOTAL_WIDTH, TASK554_OLD_RANKS[segment],
                "presentation_old_grade")
            degree0 = np.zeros(SOURCE_DEGREE0_WIDTH, dtype=np.uint8)
            start = segment * SOURCE_BASE_WIDTH
            degree0[start:start + SOURCE_BASE_WIDTH] = lower[:SOURCE_BASE_WIDTH]
            auxiliary = lower[SOURCE_BASE_WIDTH:]
            require(auxiliary.size == LOWER_AUX_WIDTH,
                    "presentation_old_auxiliary")
            row = np.concatenate((degree0, grade, auxiliary))
        else:
            character = segment - 4
            state = self.task554["blocks"][character]
            body = self.blocks[character]
            local_row = self._blob_row(
                state, local, body["basis_blob"], SOURCE_BLOCK_WIDTH,
                TASK554_NEW_RANKS[character], "presentation_new_basis")
            degree0 = np.zeros(SOURCE_DEGREE0_WIDTH, dtype=np.uint8)
            degree1 = np.zeros(SOURCE_DEGREE1_WIDTH, dtype=np.uint8)
            start = character * SOURCE_BLOCK_WIDTH
            degree1[start:start + SOURCE_BLOCK_WIDTH] = local_row
            auxiliary = np.zeros(LOWER_AUX_WIDTH, dtype=np.uint8)
            row = np.concatenate((degree0, degree1, auxiliary))
        require(row.size == SOURCE_PRECISION1_WIDTH and
                not np.any(row > 2), "presentation_precision_one_width")
        return row

    def basis_descriptor(self, node: int) -> dict[str, Any]:
        require(0 <= node < len(self._basis_descriptors),
                "presentation_basis_descriptor_order")
        return dict(self._basis_descriptors[node])

    def basis(self, node: int) -> dict[str, Any]:
        require(self._current is not None and self._current[0] == node,
                "presentation_basis_current")
        if self._current_basis is not None:
            return self._current_basis
        record, _raw = self._current[1], self._current[2]
        segment, base, local = self._segment(node)
        row = self._precision_one(node)
        self.accounting["distinct_task554_reconstructions"] += 1
        packed = pack_trits(row)
        positions = np.flatnonzero(row)
        require(len(positions), "presentation_descriptor_zero_basis")
        refs = [[base + int(index), int(coefficient)]
                for index, coefficient in record["reductions"]]
        descriptor = {
            "kind": "p1_basis",
            "node": node,
            "segment": segment,
            "local": local,
            "origin": record["origin"],
            "reductions": refs,
            "lead": int(positions[0]),
            "scale": int(record["scale"]),
            "raw_row_sha256": sha(packed),
            "instruction_row_sha256": record["row_receipt"]["sha256"],
            "instruction_ancestry_sha256": record["ancestry_sha256"],
        }
        require(len(self._basis_descriptors) == node,
                "presentation_basis_descriptor_sequence")
        self._basis_descriptors.append(descriptor)
        self._current_basis = {
            "node": node, "row": row, "packed": packed,
            "lead": int(positions[0]), "scale": int(record["scale"]),
            "descriptor": descriptor, "dag_root": self.dag_root(node)}
        return self._current_basis

    def _old_record(self, character: int) -> dict[str, Any]:
        require(0 <= character < 4, "presentation_character")
        return self.prepare["old_blocks"][character]["record"]

    def seed_reduction(self, seed: int, character: int = 0
                       ) -> list[list[int]]:
        require(1 <= seed <= 44 and 0 <= character < 4,
                "presentation_seed")
        expression = self._old_record(character)["seed_reductions"][seed - 1]
        _validate_expression_stream(expression, TASK554_OLD_RANKS[character],
                                    "presentation_seed_reduction")
        return [list(pair) for pair in expression]

    def actor_reduction(self, node: int, letter: int) -> list[list[int]]:
        require(letter in ACTORS and plain_int(letter),
                "presentation_actor")
        segment, base, local = self._segment(node)
        if segment < 4:
            expression = self._old_record(segment)["actor_transitions"][local][
                ACTORS.index(letter)]
            bound = TASK554_OLD_RANKS[segment]
        else:
            body = self.blocks[segment - 4]
            expression = body["actor_transitions"][local][ACTORS.index(letter)]
            bound = TASK554_NEW_RANKS[segment - 4]
        _validate_expression_stream(expression, bound,
                                    "presentation_actor_reduction")
        return [list(pair) for pair in expression]

    def dag_root(self, node: int) -> dict[str, Any]:
        """Return one compact root in the authenticated global DAG."""
        require(0 <= node < len(self._dag_nodes), "presentation_dag_root")
        return dict(self._dag_nodes[node])

    def origin_descriptor(self, origin_id: int) -> dict[str, Any]:
        require(plain_int(origin_id) and 0 <= origin_id < len(self.origins),
                "presentation_origin")
        origin = self.origins[origin_id]
        require(isinstance(origin, dict) and origin.get("id") == origin_id,
                "presentation_origin_identity")
        character = int(origin["lower_character"])
        base = ORDER[character]
        if origin["kind"] == "seed":
            expression = self.seed_reduction(int(origin["seed"]), character)
            source = {"kind": "seed", "seed": int(origin["seed"])}
        elif origin["kind"] == "transition":
            pivot = int(origin["pivot"])
            letter = int(origin["letter"])
            expression = self._old_record(character)["actor_transitions"][
                pivot][ACTORS.index(letter)]
            _validate_expression_stream(expression,
                                        TASK554_OLD_RANKS[character],
                                        "presentation_origin_transition")
            expression = [list(pair) for pair in expression]
            source = {"kind": "transition", "pivot": pivot,
                      "letter": letter}
        else:
            fail("presentation_origin_kind")
        refs = [{"node": base + int(index), "coefficient": int(coefficient),
                 "basis": self.basis_descriptor(base + int(index))}
                for index, coefficient in expression]
        validate_orbit_references(refs)
        return {"kind": "task554_origin", "id": origin_id,
                "character": list(CHARACTERS[character]),
                "lower_character": character, "source": source,
                "expression": expression, "referenced_p1": refs,
                "origin_record": dict(origin),
                "source_digest": descriptor_digest({
                    "source": source, "expression": expression,
                    "character": character})}

    def lift2(self, node: int) -> dict[str, Any]:
        """Bridge one authenticated P1 cache row to a typed source record.

        ``_instruction`` returns the exact packed 36,288-byte row beside its
        instruction.  The separate ``basis`` call reconstructs the
        96,776-trit Task554 precision-one truncation.  Neither grade is
        supplied by a caller, inferred from a physical row, or concatenated.
        """
        require(node == self._last_lift_node + 1, "lift2_order")
        record, raw = self._instruction(node)
        require(type(raw) is bytes and len(raw) == P1_ROW_BYTES,
                "lift2_degree2_width")
        require(record["offset"] == node * P1_ROW_BYTES and
                record["length"] == P1_ROW_BYTES,
                "lift2_instruction_position")
        receipt = record["row_receipt"]
        require(receipt["offset"] == record["offset"] and
                receipt["length"] == record["length"] and
                receipt["sha256"] == sha(raw),
                "lift2_cache_row_receipt")
        digest_string(record["predecessor"], "lift2_predecessor_digest")
        digest_string(record["ancestry_sha256"], "lift2_ancestry_digest")
        unsigned = dict(record)
        del unsigned["ancestry_sha256"]
        require(record["ancestry_sha256"] == sha(
            bytes.fromhex(record["predecessor"]) + canonical(unsigned)),
            "lift2_ancestry_binding")
        # ``basis`` is a separate Task554 replay, not a view of ``raw``.
        base = self.basis(node)
        degree1_packed = bytes(base["packed"])
        require(len(degree1_packed) == SOURCE_PRECISION1_BYTES and
                record["p1_sha256"] == sha(degree1_packed),
                "lift2_precision_one_receipt")
        row = unpack_trits(raw, P1_ROW_WIDTH)
        degree2_packed = bytes(raw)
        instruction = {
            "offset": int(record["offset"]),
            "length": int(record["length"]),
            "row_receipt_sha256": receipt["sha256"],
            "p1_sha256": record["p1_sha256"],
            "predecessor": record["predecessor"],
            "ancestry_sha256": record["ancestry_sha256"],
        }
        descriptor = {
            "kind": "lift2", "node": node,
            "basis": base["descriptor"],
            "dag_root": base["dag_root"],
            "source_degree2": {
                "trits": P1_ROW_WIDTH, "packed_bytes": P1_ROW_BYTES,
                "offset": int(record["offset"]),
                "length": int(record["length"]),
                "packed_sha256": sha(degree2_packed),
                "row_receipt_sha256": receipt["sha256"],
            },
            "source_precision1": {
                "trits": SOURCE_PRECISION1_WIDTH,
                "packed_bytes": len(degree1_packed),
                "packed_sha256": sha(degree1_packed),
                "p1_sha256": record["p1_sha256"],
            },
            "instruction": instruction,
            "physical_evaluation": None,
        }
        self._last_lift_node = node
        return {
            "node": node,
            "source_degree2": {
                "row": row, "packed": degree2_packed,
                "trits": P1_ROW_WIDTH, "packed_bytes": P1_ROW_BYTES,
                "offset": int(record["offset"]),
                "row_receipt": dict(receipt),
            },
            "source_precision1": {
                "row": base["row"], "packed": degree1_packed,
                "trits": SOURCE_PRECISION1_WIDTH,
                "packed_bytes": len(degree1_packed),
                "p1_sha256": record["p1_sha256"],
            },
            "literal": {
                "basis": base["descriptor"],
                "dag_root": base["dag_root"],
                "origin": record["origin"],
                "reductions": [list(pair) for pair in record["reductions"]],
            },
            "physical": None,
            "descriptor": descriptor,
            # Kept as explicit pending fields for the downstream physical
            # interface; no physical value is guessed from either source grade.
            "ell": None, "g": None,
        }


def _vector(value: Any, width: int, reason: str) -> np.ndarray:
    result = np.asarray(value, dtype=np.uint8).reshape(-1)
    require(result.size == width and not np.any(result > 2), reason)
    return result.copy()


def physical_lift(node: int, lift: dict[str, Any]
                  ) -> tuple[np.ndarray, np.ndarray]:
    """Read the owner-produced (ell_i,g_i), with no row-to-node inversion."""
    require(plain_int(node) and 0 <= node < P1_ROWS and
            isinstance(lift, dict), "physical_lift_descriptor")
    ell = lift.get("ell")
    g = lift.get("g")
    if ell is None or g is None:
        raise NotReady("NOT_READY:implementation.physical_lift.occurrence_aggregation")
    return (_vector(ell, PHYSICAL_LOWER_WIDTH, "physical_lift_lower_width"),
            _vector(g, PHYSICAL_WIDTH, "physical_lift_top_width"))


def _subtract_companion(value: np.ndarray, companions: list[np.ndarray],
                        reductions: list[list[int]], reason: str
                        ) -> np.ndarray:
    output = value.copy()
    for pivot, coefficient in reductions:
        require(0 <= pivot < len(companions) and coefficient in (1, 2),
                reason)
        add_mod3(output, companions[pivot], -coefficient)
    return output


class ForwardAncestryOwner:
    """Owner-side source descriptor and lower-first connection transducer."""

    def __init__(self, presentation: Presentation1):
        self.presentation = presentation

    def connection_descriptor(self, node: int, ell: Any = None, g: Any = None
                              ) -> dict[str, Any]:
        require(plain_int(node) and 0 <= node < P1_ROWS,
                "connection_offer_index")
        actual = self.presentation.lift2(node)
        if ell is None or g is None:
            ell, g = physical_lift(node, actual)
        else:
            ell = _vector(ell, PHYSICAL_LOWER_WIDTH, "connection_lower_width")
            g = _vector(g, PHYSICAL_WIDTH, "connection_top_width")
        literal = actual.get("descriptor")
        require(isinstance(literal, dict), "connection_lift_descriptor")
        result = {
            "kind": "connection",
            "offer": node,
            "ell_sha256": sha(ell.tobytes()),
            "g_sha256": sha(g.tobytes()),
            "lift2": literal,
            "dag_root": literal.get("dag_root"),
            "lower_reductions": [],
            "recursive_u": [],
            "raw_row_authority": "forward-generated",
        }
        validate_connection_source(result)
        return result

    def orbit_descriptor(self, character: int, origin: int,
                         word: Iterable[int]) -> dict[str, Any]:
        require(plain_int(character) and 0 <= character < 4,
                "orbit_character")
        exact_word = tuple(int(letter) for letter in word)
        require(all(letter in ACTORS for letter in exact_word),
                "orbit_actor_word")
        source = self.presentation.origin_descriptor(origin)
        validate_orbit_references(source["referenced_p1"])
        path: list[dict[str, Any]] = []
        parent = {"kind": "defect", "origin": origin}
        for index, letter in enumerate(exact_word):
            child = {"parent": index, "actor": letter}
            path.append({"id": index, "parent": parent, "append": child})
            parent = child
        return {
            "kind": "orbit",
            "character": list(CHARACTERS[character]),
            "character_index": character,
            "origin": origin,
            "actor_word": list(exact_word),
            "word_path": path,
            "source_expression": source["expression"],
            "source_origin": source,
            "referenced_p1": source["referenced_p1"],
            "raw_descriptor_sha256": descriptor_digest({
                "character": character, "origin": origin,
                "actor_word": list(exact_word),
                "source_expression": source["expression"]}),
        }

    def normalize_physical(self, raw: dict[str, Any], reductions: list[list[int]],
                           lead: int, scale: int) -> dict[str, Any]:
        require(isinstance(raw, dict) and raw.get("kind") in
                ("connection", "orbit"), "physical_raw_descriptor")
        require(plain_int(lead) and 0 <= lead < PHYSICAL_WIDTH and
                scale in (1, 2), "physical_normalization")
        _validate_expression_stream(reductions, P1_ROWS,
                                    "physical_prior_reduction")
        return {
            "kind": "physical-insertion",
            "raw": raw,
            "raw_descriptor_sha256": descriptor_digest(raw),
            "prior_S_reductions": [list(pair) for pair in reductions],
            "actual_lead": lead,
            "normalization_scale": scale,
        }

    def new_lower_state(self) -> dict[str, Any]:
        return {"echelon": PackedEchelon(PHYSICAL_LOWER_WIDTH),
                "companions": [], "next_offer": 0,
                "dependent": 0, "accepted": 0, "records": []}

    def connection_step(self, node: int, lower_state: dict[str, Any],
                        ell: Any, g: Any, raw: dict[str, Any] | None = None
                        ) -> dict[str, Any]:
        """Production entry: callers may never inject a raw descriptor."""
        if raw is not None:
            require(self.presentation is None, "connection_live_raw_forbidden")
            fail("connection_raw_fixture_only")
        return self._connection_step(node, lower_state, ell, g, None)

    def _fixture_connection_step(self, node: int,
                                 lower_state: dict[str, Any], ell: Any, g: Any,
                                 raw: dict[str, Any]) -> dict[str, Any]:
        """Bounded-fixture-only synthetic descriptor injection."""
        require(self.presentation is None, "fixture_connection_live_owner")
        require(isinstance(raw, dict) and raw.get("kind") == "connection",
                "fixture_connection_raw")
        return self._connection_step(node, lower_state, ell, g, raw)

    def _connection_step(self, node: int, lower_state: dict[str, Any],
                         ell: Any, g: Any,
                         fixture_raw: dict[str, Any] | None
                         ) -> dict[str, Any]:
        """Consume exactly one increasing offer and retain a raw receipt."""
        require(isinstance(lower_state, dict) and
                isinstance(lower_state.get("echelon"), PackedEchelon),
                "connection_state")
        require(node == lower_state.get("next_offer") and
                0 <= node < P1_ROWS, "connection_order")
        ell_value = _vector(ell, PHYSICAL_LOWER_WIDTH, "connection_ell")
        g_value = _vector(g, PHYSICAL_WIDTH, "connection_g")
        echelon: PackedEchelon = lower_state["echelon"]
        companions: list[np.ndarray] = lower_state["companions"]
        remainder, reductions = echelon.reduce_with_transcript(ell_value)
        if self.presentation is not None:
            require(fixture_raw is None, "connection_live_raw_forbidden")
            # On the live owner path the source descriptor is generated from
            # the same node, not supplied as an inverse physical lookup.
            raw_descriptor = self.connection_descriptor(
                node, ell=ell_value, g=g_value)
        else:
            raw_descriptor = fixture_raw if fixture_raw is not None else {
                "kind": "connection", "offer": node,
                "ell_sha256": sha(ell_value.tobytes()),
                "g_sha256": sha(g_value.tobytes()),
                "raw_row_authority": "forward-generated",
            }
        require(isinstance(raw_descriptor, dict) and
                raw_descriptor.get("kind") == "connection",
                "connection_raw_descriptor")
        if "lift2" in raw_descriptor:
            validate_connection_source(raw_descriptor)
        companion = _subtract_companion(g_value, companions, reductions,
                                        "connection_companion_reduction")
        raw_receipt = dict(raw_descriptor)
        raw_receipt["lower_reductions"] = [list(pair) for pair in reductions]
        raw_receipt["recursive_u"] = [
            {"pivot": int(pivot), "coefficient": int(coefficient),
             "companion_sha256": sha(companions[int(pivot)].tobytes())}
            for pivot, coefficient in reductions]
        if np.any(remainder):
            lead = int(np.flatnonzero(remainder)[0])
            scale = 1 if int(remainder[lead]) == 1 else 2
            if scale == 2:
                companion = ((2 * companion.astype(np.uint16)) % 3).astype(
                    np.uint8)
            inserted = echelon.insert(remainder, {
                "raw_descriptor": raw_descriptor,
                "keep_raw": False,
            })
            require(inserted, "connection_acceptance")
            pivot = len(companions)
            companions.append(companion)
            lower_state["accepted"] += 1
            result = {
                "status": "accepted", "offer": node, "pivot": pivot,
                "lead": lead, "scale": scale,
                "lower_reductions": reductions,
                "u_j": {"pivot": pivot, "scale": scale,
                        "reduction": reductions},
                "companion_sha256": sha(companion.tobytes()),
                "raw": raw_receipt,
            }
        else:
            lower_state["dependent"] += 1
            result = {
                "status": "dependent", "offer": node,
                "lower_reductions": reductions,
                "k_i": {"offer": node, "reductions": reductions},
                "c_i": {"row_sha256": sha(companion.tobytes()),
                        "zero": not bool(np.any(companion))},
                "raw": raw_receipt,
            }
        lower_state["next_offer"] += 1
        lower_state["records"].append(result)
        return result


def defect_slice(presentation: Presentation1, character: int, origin: int,
                 evaluator: Any = None) -> dict[str, Any]:
    """Evaluate one origin only after the complete precision-one gate."""
    require(plain_int(character) and 0 <= character < 4,
            "defect_character")
    source = presentation.origin_descriptor(origin)
    if evaluator is None:
        raise NotReady("NOT_READY:implementation.defect_slice.precision2_evaluator")
    require(callable(evaluator), "defect_evaluator")
    value = evaluator(source, character)
    require(isinstance(value, dict) and set(value) >=
            {"precision_one", "slice"},
            "defect_evaluator_result")
    precision_one = _vector(value["precision_one"], 96_776,
                            "defect_precision_one_width")
    require(not np.any(precision_one), "defect_precision_one_nonzero")
    direct = _vector(value["slice"], 36_288, "defect_slice_width")
    return {"character": list(CHARACTERS[character]), "origin": origin,
            "slice": direct, "source_origin": source,
            "precision_one_zero": True,
            "source_expression_sha256": descriptor_digest(source["expression"])}


def expand_raw_descriptor(descriptor: dict[str, Any],
                          resolver: Any = None) -> list[dict[str, Any]]:
    """Check and return the topological flat ancestry of one physical row."""
    require(isinstance(descriptor, dict) and descriptor.get("kind") in
            ("connection", "orbit", "physical-insertion"),
            "ancestry_descriptor_kind")
    if descriptor["kind"] == "physical-insertion":
        parent = descriptor.get("raw")
        require(isinstance(parent, dict), "ancestry_physical_raw")
        prior = descriptor.get("prior_S_reductions")
        _validate_expression_stream(prior, P1_ROWS,
                                    "ancestry_physical_reduction")
        return [descriptor] + expand_raw_descriptor(parent, resolver)
    if descriptor["kind"] == "connection":
        require(plain_int(descriptor.get("offer")) and
                0 <= descriptor["offer"] < P1_ROWS and
                descriptor.get("raw_row_authority") == "forward-generated",
                "ancestry_connection")
        require(isinstance(descriptor.get("lift2"), dict) or
                descriptor.get("lift2") is None, "ancestry_connection_lift")
        reductions = descriptor.get("lower_reductions", [])
        _validate_expression_stream(reductions, P1_ROWS,
                                    "ancestry_connection_reduction")
        recursive = descriptor.get("recursive_u", [])
        require(isinstance(recursive, list) and len(recursive) ==
                len(reductions), "ancestry_connection_recursive")
        for item, pair in zip(recursive, reductions):
            require(isinstance(item, dict) and item.get("pivot") == pair[0]
                    and item.get("coefficient") == pair[1],
                    "ancestry_connection_recursive_edge")
            digest_string(item.get("companion_sha256"),
                          "ancestry_connection_companion")
        return [descriptor]
    require(plain_int(descriptor.get("character_index")) and
            0 <= descriptor["character_index"] < 4 and
            plain_int(descriptor.get("origin")) and
            isinstance(descriptor.get("actor_word"), list),
            "ancestry_orbit")
    word = descriptor["actor_word"]
    require(all(plain_int(letter) and letter in ACTORS for letter in word),
            "ancestry_orbit_word")
    path = descriptor.get("word_path")
    require(isinstance(path, list) and len(path) == len(word),
            "ancestry_orbit_path")
    parent: dict[str, Any] = {"kind": "defect",
                              "origin": descriptor["origin"]}
    for index, (step, letter) in enumerate(zip(path, word)):
        child = {"parent": index, "actor": letter}
        require(step == {"id": index, "parent": parent, "append": child},
                "ancestry_orbit_path_exact")
        parent = child
    return [descriptor]


def _row_space_expression(rows: list[np.ndarray], target: np.ndarray
                          ) -> list[list[int]] | None:
    """Return a coefficient expression for target, or None if independent."""
    width = int(target.size)
    echelon: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    for row_index, row in enumerate(rows):
        value = _vector(row, width, "separator_row")
        coefficients = np.zeros(len(rows), dtype=np.uint8)
        coefficients[row_index] = 1
        for lead in sorted(echelon):
            factor = int(value[lead])
            if factor:
                add_mod3(value, echelon[lead][0], -factor)
                add_mod3(coefficients, echelon[lead][1], -factor)
        positions = np.flatnonzero(value)
        if len(positions):
            lead = int(positions[0])
            scale = 1 if int(value[lead]) == 1 else 2
            if scale == 2:
                value = ((2 * value.astype(np.uint16)) % 3).astype(np.uint8)
                coefficients = ((2 * coefficients.astype(np.uint16)) % 3).astype(
                    np.uint8)
            echelon[lead] = value, coefficients
    value = _vector(target, width, "separator_target")
    coefficients = np.zeros(len(rows), dtype=np.uint8)
    for lead in sorted(echelon):
        factor = int(value[lead])
        if factor:
            add_mod3(value, echelon[lead][0], -factor)
            add_mod3(coefficients, echelon[lead][1], factor)
    if np.any(value):
        return None
    return [[index, int(coefficient)] for index, coefficient in
            enumerate(coefficients) if int(coefficient)]


def canonical_separator(rows: Iterable[np.ndarray], rho2: np.ndarray
                       ) -> dict[str, Any]:
    """Compute the canonical annihilator or a MEMBER row-operation receipt."""
    constraints = [_vector(row, PHYSICAL_WIDTH, "separator_constraint")
                   for row in rows]
    target = _vector(rho2, PHYSICAL_WIDTH, "separator_rho2")
    member_expression = _row_space_expression(constraints, target)
    if member_expression is not None:
        return {"status": "MEMBER", "lambda": None,
                "lambda_sha256": None, "pivot_columns": [],
                "transcript_sha256": sha(canonical(member_expression)),
                "member_expression": member_expression}
    count = len(constraints) + 1
    matrix = np.zeros((count, PHYSICAL_WIDTH + 1), dtype=np.uint8)
    for index, row in enumerate(constraints):
        matrix[index, :-1] = row
    matrix[-1, :-1] = target
    matrix[-1, -1] = 1
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(PHYSICAL_WIDTH):
        candidates = np.flatnonzero(matrix[pivot_row:, column])
        if not len(candidates):
            continue
        selected = pivot_row + int(candidates[0])
        if selected != pivot_row:
            matrix[[pivot_row, selected]] = matrix[[selected, pivot_row]]
        value = int(matrix[pivot_row, column])
        if value == 2:
            matrix[pivot_row] = ((2 * matrix[pivot_row].astype(np.uint16)) %
                                 3).astype(np.uint8)
        for other in range(count):
            if other == pivot_row:
                continue
            factor = int(matrix[other, column])
            if factor:
                matrix[other] = ((matrix[other].astype(np.uint16) -
                                  factor * matrix[pivot_row].astype(np.uint16))
                                 % 3).astype(np.uint8)
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == count:
            break
    for row in matrix:
        require(not np.all(row[:-1] == 0) or int(row[-1]) == 0,
                "separator_row_operation")
    # The final column is the right side, and each free variable is fixed to
    # zero.  RREF therefore gives one deterministic lambda.
    lam = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8)
    for row_index, column in enumerate(pivot_columns):
        lam[column] = matrix[row_index, -1]
    require(dot_mod3(target, lam) == 1, "separator_lambda_normalization")
    return {"status": "SEPARATOR", "lambda": lam,
            "lambda_sha256": sha(lam.tobytes()),
            "pivot_columns": pivot_columns,
            "transcript_sha256": sha(matrix.tobytes()),
            "member_expression": None}


def cegar_step(state: dict[str, Any], event: str,
               payload: Any = None) -> dict[str, Any]:
    """Advance the finite targeted state machine in its only legal order."""
    order = {
        "AUTH_INPUTS": ("BUILD_OR_AUTH_PRESENTATION", "auth"),
        "BUILD_OR_AUTH_PRESENTATION": ("PRIMAL_PREFIX", "presentation"),
        "PRIMAL_PREFIX": ("SEPARATOR", "prefix"),
        "SEPARATOR": ("CONNECTION_SCAN", "separator"),
        "CONNECTION_SCAN": ("DUAL_CHAR_0", "connection_eof"),
        "DUAL_CHAR_0": ("DUAL_CHAR_1", "dual_eof"),
        "DUAL_CHAR_1": ("DUAL_CHAR_2", "dual_eof"),
        "DUAL_CHAR_2": ("DUAL_CHAR_3", "dual_eof"),
        "DUAL_CHAR_3": ("MEMBER", "member"),
    }
    require(isinstance(state, dict) and isinstance(state.get("phase"), str),
            "cegar_state")
    phase = state["phase"]
    if event in ("MEMBER", "NONMEMBER", "UNKNOWN_RESOURCE"):
        require(phase == "DUAL_CHAR_3" or event == "UNKNOWN_RESOURCE",
                "cegar_terminal_phase")
        result = dict(state)
        result["phase"] = event
        result["terminal"] = event
        result["payload"] = payload
        return result
    require(phase in order and event == order[phase][1],
            "cegar_transition")
    result = dict(state)
    result["phase"] = order[phase][0]
    result["last_event"] = event
    result["payload"] = payload
    return result


def validate_orbit_eof(receipt: dict[str, Any], rank: int,
                       origin_count: int = 8_232) -> None:
    """Enforce complete FIFO and pairing EOF for one character."""
    require(isinstance(receipt, dict) and set(receipt) == {
        "character", "rank", "offers", "fifo_eof", "pairings",
        "pairing_eof", "raw_descriptor_digest"}, "orbit_eof_keys")
    require(receipt["rank"] == rank and receipt["offers"] == 1 + 4 * rank
            and receipt["fifo_eof"] is True and receipt["pairing_eof"] is True
            and receipt["pairings"] == origin_count * rank,
            "orbit_eof")
    digest_string(receipt["raw_descriptor_digest"], "orbit_eof_digest")


def _bounded_member_replay(rows: list[np.ndarray], expression: list[list[int]],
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
    raise NotReady("NOT_READY:implementation.physical_column_generator")


def member_replay(rows: list[np.ndarray], expression: list[list[int]],
                  residual: np.ndarray) -> dict[str, Any]:
    raise NotReady("NOT_READY:implementation.physical_column_generator")


def run_core(boundary: dict[str, Any], out: Path | None = None) -> dict[str, Any]:
    require(isinstance(boundary, dict) and
            all(key in boundary for key in ("p1", "task554", "rho2")),
            "run_boundary")
    presentation = Presentation1(boundary["p1"], boundary["task554"])
    owner = ForwardAncestryOwner(presentation)
    # This call is deliberately first in the hot path.  It proves that the
    # owner starts from node 0, consumes the authenticated two source grades,
    # and then stops at the missing physical occurrence data rather than
    # asking the caller for an inverse map.
    try:
        owner.connection_descriptor(0)
        raise NotReady(
            "NOT_READY:implementation.physical_lift.occurrence_aggregation")
    except NotReady as exc:
        exc.accounting = presentation.accounting_receipt()
        raise
    finally:
        presentation.close()


def _expect_reject(call: Any) -> None:
    try:
        call()
    except (RuntimeError, ValueError, OSError, NotReady, UnknownResource):
        return
    raise RuntimeError("fixture_accept")


def _expect_reason(call: Any, reason: str) -> None:
    try:
        call()
    except RuntimeError as exc:
        require(str(exc) == reason, "fixture_wrong_reject:" + reason)
        return
    raise RuntimeError("fixture_accept:" + reason)


def _v9_fixture_contracts() -> dict[str, Any]:
    """Exercise the narrow v9/provenance gates without production payloads."""
    v9 = RHO2_VARIANTS[-1]
    require(rho2_variant(v9[0], v9[1]) == v9, "fixture_v9_variant")
    checker = {"schema": v9[2], "marker": v9[3]}
    validate_rho2_checker_dialect(v9, checker)
    mixed = 0
    for legacy in RHO2_VARIANTS[:-1]:
        _expect_reason(lambda legacy=legacy:
                       validate_rho2_checker_dialect(v9, {
                           "schema": legacy[2], "marker": legacy[3]}),
                       "rho2_checker_dialect")
        _expect_reason(lambda legacy=legacy:
                       validate_rho2_checker_dialect(legacy, checker),
                       "rho2_checker_dialect")
        mixed += 2
    require("d972.r07.canonical-p1-dag-degree2-lift.checkpoint.v8" not in
            P1_VARIANTS, "fixture_checkpoint_schema_rejected")
    require(P1_VARIANTS["d972.r07.canonical-p1-dag-degree2-lift.v8"] ==
            "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE",
            "fixture_p1_v8_candidate")
    raw = canonical(ACQUISITION_FIELDS)
    with tempfile.TemporaryDirectory(prefix="d972-v7-acquisition-") as temp:
        root = Path(temp)
        path = root / "acquisition.json"
        path.write_bytes(raw)
        receipt = {"file": path.name, "bytes": len(raw), "sha256": sha(raw)}
        value, retained = validate_acquisition_receipt(root, receipt, len(raw))
        require(value == ACQUISITION_FIELDS and retained == raw,
                "fixture_acquisition_accept")
        _expect_reason(lambda: validate_acquisition_receipt(
            root, None, len(raw)), "rho2_acquisition_filename")
        for key in ACQUISITION_FIELDS:
            mutated = dict(ACQUISITION_FIELDS)
            old = mutated[key]
            mutated[key] = ((old + 1) if isinstance(old, int)
                            else ("mutated" if key != "schema"
                                  else ACQUISITION_SCHEMA + ".mutated"))
            path.write_bytes(canonical(mutated))
            mutated_receipt = {"file": path.name,
                               "bytes": path.stat().st_size,
                               "sha256": sha(path.read_bytes())}
            _expect_reason(lambda mutated_receipt=mutated_receipt:
                           validate_acquisition_receipt(
                               root, mutated_receipt, len(raw) + 128),
                           "rho2_acquisition_fields")
        path.write_bytes(raw)
        path.write_bytes(raw[:-1] + b"!")
        bad_receipt = {"file": path.name, "bytes": len(raw),
                       "sha256": sha(path.read_bytes())}
        _expect_reason(lambda: validate_acquisition_receipt(
            root, bad_receipt, len(raw)), "rho2_acquisition_json")
    _expect_reason(lambda: validate_v9_receipts(
        {"files": V9_PAYLOAD_RECEIPTS}, b"{}\n", Path("."),
        {"file": "manifest.json", "bytes": 3, "sha256": sha(b"{}\n")}),
        "rho2_v9_manifest_receipt")
    return {"mixed_dialect_rejections": mixed,
            "acquisition_mutation_rejections": len(ACQUISITION_FIELDS) + 2,
            "v9_manifest_mutation_rejection": 1}


def _bounded_v9_parent_fixture() -> bool:
    """Run the complete v9 parent validator on a tiny injected backend.

    The production constants are restored in ``finally``.  This fixture is
    deliberately not reachable from the CLI and does not alter the accepted
    endpoint pins used by a real launch.
    """
    dense = np.asarray([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], dtype=np.uint8)
    packed = pack_trits(dense)
    payload = {
        "rho2_packed": packed, "rho2_dense": dense.tobytes(),
        "lower_dense": bytes(4), "target_dense": bytes((2, 1, 0, 2)),
        "path_signatures": b"{}\n", "signature_buckets": b"[]\n",
        "roots": canonical({"C_1": {"type": "Compose", "left": "C_<1",
                                       "right": "C_T"}}),
    }
    records = {key: {"file": RHO2_FILES[key], "bytes": len(raw),
                     "sha256": sha(raw)} for key, raw in payload.items()}
    false_flags = dict(RHO2_FALSE_FLAGS)
    manifest_value = {"schema": RHO2_VARIANTS[-1][0],
                      "marker": RHO2_VARIANTS[-1][1],
                      "root": "Compose(C_<1,C_T)", "parent": {"fixture": True},
                      **false_flags,
                      "dimensions": {"lower": 4, "top": 12,
                                     "packed_rho2": len(packed)},
                      "occurrence": {"count": 11,
                          "types": ["E3"] * 6 + ["E4"] * 5,
                          "coordinates": [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9],
                          "all_seven_canary": True,
                          "first_six_typed_restriction": True},
                      "compression": {"L": 1, "U": 0, "G": 1,
                                      "G_le_L": True, "seed_cache_count": 44},
                      "files": records,
                      "source_ancestry_sha256": "a" * 64,
                      "roots_sha256": sha(payload["roots"]),
                      "rho2": {"support": 1,
                               "sparse_sha256": sha(canonical([[0, 1]])),
                               "dense_sha256": sha(dense.tobytes()),
                               "packed_sha256": sha(packed),
                               "packing_roundtrip": True}}
    manifest_raw = canonical(manifest_value)
    verdict_value = {"schema": RHO2_VARIANTS[-1][2],
                     "marker": RHO2_VARIANTS[-1][3],
                     "payload_manifest_sha256": sha(manifest_raw),
                     "rho2_sha256": sha(packed),
                     "lower_coordinates_checked": 4,
                     "top_coordinates_checked": 12,
                     "cross_checked": False, "verified": False}
    verdict_raw = canonical(verdict_value)
    acquisition_raw = canonical(ACQUISITION_FIELDS)
    saved = {name: globals()[name] for name in (
        "PHYSICAL_WIDTH", "PHYSICAL_PACKED_BYTES", "PHYSICAL_LOWER_WIDTH",
        "V9_MANIFEST_BYTES", "V9_MANIFEST_SHA256", "V9_VERDICT_BYTES",
        "V9_VERDICT_SHA256", "V9_PAYLOAD_RECEIPTS", "RHO2_FALSE_FLAGS")}
    try:
        globals().update({"PHYSICAL_WIDTH": 12, "PHYSICAL_PACKED_BYTES": 3,
                          "PHYSICAL_LOWER_WIDTH": 4,
                          "V9_MANIFEST_BYTES": len(manifest_raw),
                          "V9_MANIFEST_SHA256": sha(manifest_raw),
                          "V9_VERDICT_BYTES": len(verdict_raw),
                          "V9_VERDICT_SHA256": sha(verdict_raw),
                          "V9_PAYLOAD_RECEIPTS": records,
                          "RHO2_FALSE_FLAGS": false_flags})
        with tempfile.TemporaryDirectory(prefix="d972-v8-rho2-fixture-") as temp:
            root = Path(temp)
            for key, raw in payload.items():
                (root / records[key]["file"]).write_bytes(raw)
            (root / "manifest.json").write_bytes(manifest_raw)
            (root / "task640-verdict.json").write_bytes(verdict_raw)
            (root / "acquisition.json").write_bytes(acquisition_raw)
            parent = {"root": str(root),
                      "manifest": {"file": "manifest.json",
                                   "bytes": len(manifest_raw),
                                   "sha256": sha(manifest_raw)},
                      "files": list(records.values()),
                      "checker": {"file": "task640-verdict.json",
                                  "bytes": len(verdict_raw),
                                  "sha256": sha(verdict_raw)},
                      "acquisition": {"file": "acquisition.json",
                                      "bytes": len(acquisition_raw),
                                      "sha256": sha(acquisition_raw)}}
            caps = {"manifest_bytes": 1 << 20,
                    "rho2_durable_bytes": 1 << 20,
                    "p1_durable_bytes": 1, "task554_durable_bytes": 1,
                    "instruction_bytes": 1, "resident_bytes": 16}
            result = validate_rho2_parent(parent, caps)
            require(result["variant"]["schema"] == RHO2_VARIANTS[-1][0] and
                    result["rho2_dense"].tobytes() == dense.tobytes(),
                    "fixture_v9_parent_result")
            return True
    finally:
        globals().update(saved)


def _fixture_instruction_record(node: int, raw: bytes, source_packed: bytes,
                                predecessor: bytes,
                                origin: dict[str, Any] | None = None,
                                reductions: list[list[int]] | None = None,
                                scale: int = 1) -> dict[str, Any]:
    """Build one complete canonical instruction solely for bounded fixtures."""
    segment, _base, _local = _parent_segment(node)
    if origin is None:
        origin = ({"kind": "projected_seed", "seed": 1}
                  if segment < 4 else {"kind": "defect", "origin": 0})
    terms = [] if reductions is None else [list(pair) for pair in reductions]
    record: dict[str, Any] = {
        "node": node, "origin": dict(origin), "reductions": terms,
        "scale": scale,
        "raw_origin_sha256": sha(b"fixture-raw-origin" + bytes((node % 251,))),
        "raw_origin_components_sha256": {
            key: sha(("fixture-" + key + "-" + str(node)).encode("ascii"))
            for key in ("p0", "p1", "p2", "aux")},
        "literal_input_sha256": None,
        "old_defect_literal_input_sha256": None,
        "parent_row_sha256": [],
        "packet_sha256": None, "packet_row_sha256": None,
        "reduction_parent_sha256": [sha(
            ("fixture-reduction-" + str(node) + "-" + str(index)).encode(
                "ascii")) for index in range(len(terms))],
        "p1_sha256": sha(source_packed),
        "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES,
        "row_receipt": {"offset": node * P1_ROW_BYTES,
                        "length": P1_ROW_BYTES, "sha256": sha(raw)},
        "predecessor": predecessor.hex(),
    }
    record["ancestry_sha256"] = sha(predecessor + canonical(record))
    return record


def selftest() -> None:
    v9_fixture = _v9_fixture_contracts()
    v9_parent_positive = _bounded_v9_parent_fixture()
    # Coefficient two and packed arithmetic.
    row = np.asarray([2, 0, 1, 2], dtype=np.uint8)
    packed = pack_trits(row)
    require(packed == bytes((2 + 0 * 3 + 1 * 9 + 2 * 27,)),
            "fixture_coefficient_two")
    require(np.array_equal(unpack_trits(packed, 4), row),
            "fixture_packing_roundtrip")
    other = np.asarray([1, 1, 0, 2], dtype=np.uint8)
    require(dot_mod3(row, other) == 0, "fixture_dot")

    # The live segment method returns node-base.  Tiny one-byte rows exercise
    # the same local-row range and fixed-offset gate as Task554 blobs for the
    # first and last node of every segment, without loading a production blob.
    segment_bridge = object.__new__(Presentation1)
    with tempfile.TemporaryDirectory(prefix="d972-v6-segments-") as temp_root:
        fixture_root = Path(temp_root)
        for segment in range(8):
            base, end = ORDER[segment], ORDER[segment + 1]
            rows = end - base
            payload = bytes(index % 3 for index in range(rows))
            name = "segment-" + str(segment) + ".bin"
            (fixture_root / name).write_bytes(payload)
            state = {"root": fixture_root,
                     "files": {name: {"bytes": len(payload)}}}
            receipt = {"file": name}
            for node, expected_local in ((base, 0), (end - 1, rows - 1)):
                actual = Presentation1._segment(segment_bridge, node)
                require(actual == (segment, base, expected_local),
                        "fixture_segment_local_index")
                decoded = Presentation1._blob_row(
                    segment_bridge, state, actual[2], receipt, 4, rows,
                    "fixture_segment_" + str(segment))
                require(int(decoded[0]) == payload[expected_local],
                        "fixture_segment_fixed_offset")
            _expect_reason(lambda state=state, receipt=receipt, rows=rows,
                           segment=segment: Presentation1._blob_row(
                               segment_bridge, state, rows, receipt, 4, rows,
                               "fixture_segment_" + str(segment)),
                           "fixture_segment_" + str(segment) + ":shape")

    # Raw descriptors are not normalized pivots and must remain distinct.
    echelon = PackedEchelon(4)
    raw = np.asarray([2, 0, 0, 0], dtype=np.uint8)
    require(echelon.insert(raw, {"word": [1], "keep_raw": True}),
            "fixture_rank_one")
    require(echelon.raw[0]["scale"] == 2 and
            echelon.raw[0]["raw"].tobytes() == raw.tobytes() and
            echelon.rows[0].tobytes() == np.asarray([1, 0, 0, 0],
                                                     dtype=np.uint8).tobytes(),
            "fixture_raw_normalized_ancestry")
    require(not echelon.insert(np.asarray([1, 0, 0, 0], dtype=np.uint8)),
            "fixture_strict_rank")

    # Actual leading coordinates need not be monotone.
    nonmonotone = PackedEchelon(8)
    require(nonmonotone.insert(np.asarray([0, 0, 0, 1, 0, 0, 0, 0],
                                           dtype=np.uint8)),
            "fixture_nonmonotone_first")
    require(nonmonotone.insert(np.asarray([0, 1, 0, 0, 0, 0, 0, 0],
                                           dtype=np.uint8)),
            "fixture_nonmonotone_second")
    require(nonmonotone.pivot_order == [3, 1],
            "fixture_nonmonotone_leads")

    # Two duplicate sparse entries cancel; the remaining coefficient is 2.
    sparse = SparseMap(4, 4, ((0, 1, 1), (0, 1, 2), (2, 3, 2)))
    require(sparse.entries == [(2, 3, 2)], "fixture_sparse_cancellation")
    sparse.structural_transpose()
    vector = np.asarray([1, 0, 2, 0], dtype=np.uint8)
    covector = np.asarray([0, 0, 0, 1], dtype=np.uint8)
    check_sparse_transpose(sparse, vector, covector)
    altered = list(sparse.adjoint)
    altered[0] = (altered[0][0], altered[0][1], 1)
    _expect_reject(lambda: require(altered == derive_adjoint(
        sparse.entries, 4, 4), "fixture_transpose_mutation"))

    # Coordinate order keeps monomials coupled and is independently
    # decodable; occurrence aggregation is six-tag-first.
    coordinate = source_coord(1, 0, 4, 3)
    require(decode_source(coordinate) == (1, 0, 4, 3),
            "fixture_monomial_split")
    pcoordinate = physical_coord(2, 1, 1, 5, 7)
    require(decode_physical(pcoordinate) == (2, 1, 1, 5, 7),
            "fixture_physical_coordinate")
    require(OCCURRENCES == ((0, 0, 1), (1, 0, 2), (2, 0, 1),
                            (3, 1, 2), (4, 1, 2), (5, 1, 1)),
            "fixture_occurrence_order")
    require(PREFIX_DERIVATION[3] ==
            "tags(g760)[5] * tags(g760)[4]^-1",
            "fixture_prefix_sign")

    # Actor word order is observable.  The maps are intentionally
    # noncommuting tiny permutations, so reversal cannot pass accidentally.
    actor_x = SparseMap(4, 4, ((0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)))
    actor_y = SparseMap(4, 4, ((0, 0, 1), (1, 2, 1), (2, 1, 1), (3, 3, 1)))
    actor_x_inv = SparseMap(4, 4, ((0, 3, 1), (1, 0, 1), (2, 1, 1),
                                  (3, 2, 1)))
    actors = {1: actor_x, 2: actor_y, -1: actor_x_inv, -2: actor_y}
    inverse_actor_check(actors, ((1, -1), (2, -2)),
                        (np.eye(4, dtype=np.uint8)[index] for index in range(4)))
    base_actor = np.asarray([1, 0, 0, 0], dtype=np.uint8)
    registered_word = (1, 2)
    forward_word = actor_word_apply(actors, base_actor, registered_word)
    expected_word = actor_x.forward(actor_y.forward(base_actor))
    wrong_word = actor_y.forward(actor_x.forward(base_actor))
    require(registered_word == (1, 2) and
            np.array_equal(forward_word, expected_word) and
            np.array_equal(expected_word,
                           np.asarray([0, 1, 0, 0], dtype=np.uint8)) and
            not np.array_equal(forward_word, wrong_word),
            "fixture_actor_word_registered_side")
    _ = actor_word_adjoint_extend(actors, base_actor, (1,), 2)

    # The owner emits dependent nonzero and dependent zero connections, in
    # increasing offer order, without an external source map.
    live_owner = ForwardAncestryOwner(object())  # type: ignore[arg-type]
    _expect_reason(lambda: live_owner.connection_step(
        0, live_owner.new_lower_state(),
        np.zeros(PHYSICAL_LOWER_WIDTH, dtype=np.uint8),
        np.zeros(PHYSICAL_WIDTH, dtype=np.uint8),
        raw={"kind": "connection"}), "connection_live_raw_forbidden")
    owner = ForwardAncestryOwner(None)  # type: ignore[arg-type]
    lower_state = owner.new_lower_state()
    ell0 = np.zeros(PHYSICAL_LOWER_WIDTH, dtype=np.uint8)
    ell0[0] = 1
    top1 = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8)
    top1[1] = 1
    accepted = owner.connection_step(0, lower_state, ell0, top1)
    require(accepted["status"] == "accepted", "fixture_connection_accept")
    nonzero_dependent = owner.connection_step(
        1, lower_state, ell0, np.eye(1, PHYSICAL_WIDTH, 2,
                                    dtype=np.uint8).reshape(-1))
    require(nonzero_dependent["status"] == "dependent" and
            nonzero_dependent["c_i"]["zero"] is False,
            "fixture_connection_dependent_nonzero")
    zero_dependent = owner.connection_step(
        2, lower_state, np.zeros(PHYSICAL_LOWER_WIDTH, dtype=np.uint8),
        np.zeros(PHYSICAL_WIDTH, dtype=np.uint8))
    require(zero_dependent["status"] == "dependent" and
            zero_dependent["c_i"]["zero"] is True,
            "fixture_connection_dependent_zero")
    injected_owner = ForwardAncestryOwner(None)  # type: ignore[arg-type]
    injected_state = injected_owner.new_lower_state()
    injected_raw = {"kind": "connection", "offer": 0,
                    "fixture_only": True}
    injected = injected_owner._fixture_connection_step(
        0, injected_state, ell0, top1, injected_raw)
    require(injected["raw"].get("fixture_only") is True,
            "fixture_connection_private_injection")
    _expect_reason(lambda: ForwardAncestryOwner(
        None).connection_step(  # type: ignore[arg-type]
            0, ForwardAncestryOwner(None).new_lower_state(),  # type: ignore[arg-type]
            ell0, top1, raw=injected_raw), "connection_raw_fixture_only")

    # A physical wrapper retains the complete raw source descriptor and its
    # prior reductions, while the normalized row stores only lead/scale.
    raw_orbit = {"kind": "orbit", "character_index": 0, "origin": 0,
                 "actor_word": [1], "word_path": [
                     {"id": 0,
                      "parent": {"kind": "defect", "origin": 0},
                      "append": {"parent": 0, "actor": 1}}]}
    physical = owner.normalize_physical(raw_orbit, [[0, 2]], 3, 2)
    require(expand_raw_descriptor(physical)[0]["kind"] ==
            "physical-insertion", "fixture_forward_dag_edge")
    actor_mutation = dict(raw_orbit)
    actor_mutation["actor_word"] = [3]
    _expect_reason(lambda: expand_raw_descriptor(actor_mutation),
                   "ancestry_orbit_word")
    path_mutation = dict(raw_orbit)
    path_mutation["word_path"] = [{"id": 0,
        "parent": {"kind": "defect", "origin": 0},
        "append": {"parent": 0, "actor": 2}}]
    _expect_reason(lambda: expand_raw_descriptor(path_mutation),
                   "ancestry_orbit_path_exact")

    # A bounded Presentation1 stand-in exercises the exact degree-one
    # truncation rule without opening a production parent.
    fake_presentation = object.__new__(Presentation1)
    fake_source_row = np.zeros(SOURCE_PRECISION1_WIDTH, dtype=np.uint8)
    fake_source_row[0] = 1
    fake_source_packed = pack_trits(fake_source_row)
    fake_degree2_row = np.zeros(P1_ROW_WIDTH, dtype=np.uint8)
    fake_degree2_row[0] = 1
    fake_degree2_packed = pack_trits(fake_degree2_row)
    fake_record = _fixture_instruction_record(
        0, fake_degree2_packed, fake_source_packed, bytes(32),
        {"kind": "projected_seed", "seed": 1})
    require(validate_instruction_record(
        fake_record, 0, fake_degree2_packed, bytes(32)) ==
        fake_record["ancestry_sha256"], "fixture_first_full_instruction")

    def fake_bridge(raw: bytes = fake_degree2_packed,
                    source: np.ndarray = fake_source_row,
                    record: dict[str, Any] = fake_record
                    ) -> Presentation1:
        bridge = object.__new__(Presentation1)
        bridge._last_lift_node = -1
        source_copy = np.asarray(source, dtype=np.uint8).copy()
        source_bytes = pack_trits(source_copy)
        bridge.basis = lambda node: {
            "node": node, "row": source_copy, "packed": source_bytes,
            "descriptor": {"node": node}, "dag_root": {"node": node}}
        bridge._instruction = lambda node: (record, raw)
        return bridge

    lift = Presentation1.lift2(fake_bridge(), 0)
    require(lift["source_degree2"]["packed"] == fake_degree2_packed and
            lift["source_precision1"]["packed"] == fake_source_packed and
            lift["physical"] is None,
            "fixture_lift2_distinct_grades")
    bad_cache = bytes((fake_degree2_packed[0] ^ 1,)) + fake_degree2_packed[1:]
    _expect_reject(lambda: Presentation1.lift2(fake_bridge(bad_cache), 0))
    second_degree2 = fake_degree2_row.copy()
    second_degree2[0] = 2
    second_packed = pack_trits(second_degree2)
    second_source = fake_source_row.copy()
    second_source[1] = 1
    second_source_packed = pack_trits(second_source)
    second_predecessor = bytes.fromhex(fake_record["ancestry_sha256"])
    second_record = _fixture_instruction_record(
        1, second_packed, second_source_packed, second_predecessor,
        {"kind": "projected_seed", "seed": 2})
    require(validate_instruction_record(
        second_record, 1, second_packed, second_predecessor) ==
        second_record["ancestry_sha256"], "fixture_second_full_instruction")

    def two_row_bridge(rows: list[bytes]) -> Presentation1:
        bridge = object.__new__(Presentation1)
        bridge._last_lift_node = -1
        records = [fake_record, second_record]
        sources = [fake_source_row, second_source]
        packed_sources = [fake_source_packed, second_source_packed]
        bridge._instruction = lambda node: (records[node], rows[node])
        bridge.basis = lambda node: {
            "node": node, "row": sources[node],
            "packed": packed_sources[node], "descriptor": {"node": node},
            "dag_root": {"node": node}}
        return bridge

    chained = two_row_bridge([fake_degree2_packed, second_packed])
    Presentation1.lift2(chained, 0)
    Presentation1.lift2(chained, 1)
    node1_bridge = fake_bridge(raw=second_packed, source=second_source,
                               record=second_record)
    node1_bridge._last_lift_node = 0
    node1_lift = Presentation1.lift2(node1_bridge, 1)
    connection0 = {"kind": "connection", "offer": 0,
                   "lift2": lift["descriptor"]}
    connection1 = {"kind": "connection", "offer": 1,
                   "lift2": node1_lift["descriptor"]}
    validate_connection_source(connection0)
    validate_connection_source(connection1)
    foreign_connection = json.loads(json.dumps(connection0))
    foreign_connection["lift2"]["basis"] = json.loads(json.dumps(
        node1_lift["descriptor"]["basis"]))
    _expect_reason(lambda: validate_connection_source(foreign_connection),
                   "connection_basis_node")
    _expect_reason(lambda: owner._fixture_connection_step(
        0, owner.new_lower_state(), ell0, top1, foreign_connection),
                   "connection_basis_node")
    orbit_reference0 = {"node": 0, "coefficient": 1,
                        "basis": lift["descriptor"]["basis"]}
    orbit_reference1 = {"node": 1, "coefficient": 1,
                        "basis": node1_lift["descriptor"]["basis"]}
    validate_orbit_references([orbit_reference0, orbit_reference1])
    foreign_reference = {"node": 0, "coefficient": 1,
                         "basis": node1_lift["descriptor"]["basis"]}
    _expect_reason(lambda: validate_orbit_references([foreign_reference]),
                   "orbit_basis_node")
    foreign_presentation = object.__new__(Presentation1)
    foreign_presentation.origin_descriptor = lambda origin: {
        "referenced_p1": [foreign_reference]}
    foreign_owner = ForwardAncestryOwner(foreign_presentation)
    _expect_reason(lambda: foreign_owner.orbit_descriptor(0, 0, ()),
                   "orbit_basis_node")
    swapped = two_row_bridge([second_packed, fake_degree2_packed])
    _expect_reason(lambda: Presentation1.lift2(swapped, 0),
                   "lift2_cache_row_receipt")
    _expect_reject(lambda: Presentation1.lift2(
        fake_bridge(fake_degree2_packed[:-1]), 0))
    bad_offset = dict(fake_record)
    bad_offset["offset"] = P1_ROW_BYTES
    _expect_reject(lambda: Presentation1.lift2(
        fake_bridge(record=bad_offset), 0))
    bad_source = fake_source_row.copy()
    bad_source[1] = 1
    _expect_reject(lambda: Presentation1.lift2(
        fake_bridge(source=bad_source), 0))
    _expect_reject(lambda: Presentation1.lift2(
        fake_bridge(fake_source_packed), 0))

    # One-character direct slicing is legal only after its complete lower /
    # auxiliary packet is zero.  A nonzero packet is rejected.
    fake_presentation.origin_descriptor = lambda origin: {
        "expression": [], "id": origin, "source": {"kind": "seed"},
        "referenced_p1": []}
    zero_slice = lambda source, character: {
        "precision_one": np.zeros(96_776, dtype=np.uint8),
        "slice": np.zeros(36_288, dtype=np.uint8)}
    require(defect_slice(fake_presentation, 0, 0, zero_slice)[
        "precision_one_zero"] is True, "fixture_defect_slice")
    bad_slice = lambda source, character: {
        "precision_one": np.asarray([1] + [0] * 96_775, dtype=np.uint8),
        "slice": np.zeros(36_288, dtype=np.uint8)}
    _expect_reject(lambda: defect_slice(fake_presentation, 0, 0, bad_slice))

    # Canonical separator and the finite CEGAR transition graph.
    zero = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8)
    target = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8)
    target[4] = 1
    separator = canonical_separator([zero], target)
    require(separator["status"] == "SEPARATOR" and
            int(separator["lambda"][4]) == 1,
            "fixture_separator")
    member_target = target.copy()
    member_target[4] = 0
    member = canonical_separator([target], member_target)
    require(member["status"] == "MEMBER" and
            member["member_expression"] == [], "fixture_member_separator")
    state = {"phase": "AUTH_INPUTS"}
    for event in ("auth", "presentation", "prefix", "separator",
                  "connection_eof", "dual_eof", "dual_eof", "dual_eof"):
        state = cegar_step(state, event)
    require(state["phase"] == "DUAL_CHAR_3", "fixture_cegar_path")
    _expect_reject(lambda: cegar_step(state, "dual_eof"))

    # Exact MEMBER replay with a coefficient two.
    members = [np.asarray([1, 0, 0, 0], dtype=np.uint8),
               np.asarray([0, 1, 0, 0], dtype=np.uint8)]
    require(_bounded_member_replay(members, [[0, 2], [1, 1]],
                          np.asarray([2, 1, 0, 0], dtype=np.uint8))["status"] ==
            "MEMBER", "fixture_member_replay")
    _expect_reject(lambda: _bounded_member_replay(
        members, [[0, 2]], np.asarray([1, 0, 0, 0], dtype=np.uint8)))
    _expect_reject(lambda: member_replay(members, [], members[0]))

    # Any incomplete NONMEMBER receipt is rejected, including one missing a
    # single character EOF.  It is never converted to a negative result.
    residual = np.zeros(PHYSICAL_WIDTH, dtype=np.uint8)
    good = {"status": "NONMEMBER", "lambda": "lambda",
            "lambda_rho2": 1, "connection_eof": True,
            "dual_eof": [True, True, True, True], "pairing_eof": True,
            "separator_transcript": "receipt"}
    _expect_reject(lambda: nonmember_receipt(good, residual))
    bad = dict(good)
    bad["dual_eof"] = [True, True, True, False]
    _expect_reject(lambda: nonmember_receipt(bad, residual))
    orbit_receipt = {"character": [0, 0], "rank": 1, "offers": 5,
                     "fifo_eof": True, "pairings": 8_232,
                     "pairing_eof": True, "raw_descriptor_digest": "a" * 64}
    validate_orbit_eof(orbit_receipt, 1)
    orbit_bad = dict(orbit_receipt)
    orbit_bad["pairing_eof"] = False
    _expect_reject(lambda: validate_orbit_eof(orbit_bad, 1))
    print(json.dumps({"selftest": "PASS", "coefficient_2": "PASS",
                      "packed_roundtrip": "PASS",
                      "segment_endpoint_addressing": "PASS",
                      "raw_normalized_ancestry": "PASS",
                      "strict_rank_increase": "PASS",
                      "nonmonotone_leads": "PASS",
                      "owner_connection_nonzero_zero": "PASS",
                      "live_raw_injection_rejected": "PASS",
                      "fixture_raw_private_path": "PASS",
                      "forward_dag": "PASS",
                      "actor_word_registered_side": "PASS",
                      "actor_path_mutations_rejected": "PASS",
                      "maps_transpose": "PASS",
                      "lift2_distinct_grades": "PASS",
                      "lift2_cache_binding": "PASS",
                      "lift2_cache_row_swap": "PASS",
                      "lift2_full_instruction_rows": "PASS",
                       "lift2_wrong_width": "PASS",
                       "lift2_offset_mutation": "PASS",
                       "lift2_precision1_mutation": "PASS",
                       "lift2_grade_substitution": "PASS",
                       "contextual_connection_basis_node": "PASS",
                       "contextual_orbit_basis_node": "PASS",
                       "defect_lower_gate": "PASS",
                      "separator_cegar": "PASS",
                      "member_replay": "PASS",
                      "orbit_eof": "PASS",
                      "incomplete_nonmember_rejected": "PASS",
                      "v9_tuple": "PASS",
                      "v9_mixed_dialect_rejections": v9_fixture[
                          "mixed_dialect_rejections"],
                      "v9_acquisition_mutations": v9_fixture[
                          "acquisition_mutation_rejections"],
                      "v9_manifest_mutation_rejection": v9_fixture[
                          "v9_manifest_mutation_rejection"],
                      "v9_parent_positive_path": ("PASS" if
                                                   v9_parent_positive else
                                                   "FAIL"),
                      "p1_v8_candidate": "PASS",
                      "p1_checkpoint_rejected": "PASS",
                      "verified": False}, sort_keys=True))


SCALAR_SCHEMA = "d972.r07.targeted-grade2.scalar.v9"
SCALAR_ACTORS = (1, -1, 2, -2)
SCALAR_ORIGINS = 44 + 4 * P1_ROWS
SCALAR_CALLS = {"task712_tables": 0, "p1_cache_passes": 0,
                "p1_rows": 0, "scalar_records": 0,
                "materialization_callbacks": 0, "pivot_callbacks": 0}


def _sealed(kind: str, body: dict[str, Any]) -> dict[str, Any]:
    out = {"schema": SCALAR_SCHEMA + "." + kind, **body}
    out["sha256"] = sha(canonical(out)); return out


def validate_raw_dual(value: Any) -> dict[str, Any]:
    keys = {"schema", "separator_generation", "lambda_sha256", "character",
            "B_adj_table_identity", "word_node", "actor_table_identities_along_w",
            "raw_q_packed_sha256", "raw_q_packed_offset", "raw_q_packed_length",
            "raw_predecessor_sha256", "sha256"}
    require(isinstance(value, dict) and set(value) == keys and
            value["schema"] == SCALAR_SCHEMA + ".RawDual", "raw_dual_type")
    body = dict(value); seal = body.pop("sha256")
    require(seal == sha(canonical(body)), "raw_dual_seal")
    require(plain_int(value["separator_generation"]) and
            plain_int(value["character"]) and 0 <= value["character"] < 4 and
            plain_int(value["raw_q_packed_offset"]) and
            plain_int(value["raw_q_packed_length"]), "raw_dual_integer")
    for key in ("lambda_sha256", "raw_q_packed_sha256"):
        digest_string(value[key], "raw_dual_" + key)
    require(isinstance(value["word_node"], dict) and
            isinstance(value["actor_table_identities_along_w"], list), "raw_dual_word")
    return value


def read_task712_tables(root: Path, character: int) -> dict[str, Any]:
    """Authenticate manifest and used JSONL tables; derive adjoints by transpose."""
    manifest, raw = canonical_json(root / "manifest.json", 1 << 24)
    require(manifest.get("coordinate_order", {}).get("actors") == list(SCALAR_ACTORS),
            "task712_actor_order")
    receipts = manifest.get("tables"); require(isinstance(receipts, list), "task712_tables")
    wanted = {f"B_fwd_a{character}.jsonl"} | {
        f"T_fwd_a{character}_t{j}.jsonl" for j in range(4)}
    result: dict[str, Any] = {"manifest_sha256": sha(raw), "forward": {}, "adjoint": {}}
    for receipt in receipts:
        if not isinstance(receipt, dict) or receipt.get("file") not in wanted: continue
        name = receipt["file"]
        require(Path(name).name == name and set(receipt) ==
                ({"file", "schema", "source_width", "destination_width", "entry_count",
                  "body_bytes", "body_sha256", "bytes", "sha256", "eof", "encoding",
                  "map_kind", "map_direction", "character"} |
                 ({"actor"} if receipt.get("map_kind") == "T" else set())),
                "task712_receipt_keys")
        require(receipt["map_direction"] == "forward" and
                receipt["character"] == character and receipt["schema"] ==
                "d972.r07.grade2.forward-adjoint-maps.v3.sparse-jsonl", "task712_identity")
        path = root / name; size, actual = file_sha(path, 1 << 27)
        require(size == receipt["bytes"] and actual == receipt["sha256"], "task712_table_digest")
        data = path.read_bytes()
        lines = data.splitlines(); require(lines, "task712_jsonl")
        eof = json.loads(lines[-1]); body = b"".join(line + b"\n" for line in lines[:-1])
        require(eof == {"body_bytes": len(body), "body_sha256": sha(body),
                        "count": len(lines) - 1, "eof": True}, "task712_eof")
        entries = canonical_sparse_entries((json.loads(x) for x in lines[:-1]),
                                           receipt["source_width"], receipt["destination_width"])
        require(len(entries) == receipt["entry_count"], "task712_count")
        key = receipt.get("actor", "B"); result["forward"][key] = entries
        result["adjoint"][key] = derive_adjoint(entries, receipt["source_width"],
                                                 receipt["destination_width"])
        SCALAR_CALLS["task712_tables"] += 1
    require(set(result["forward"]) == {"B", *SCALAR_ACTORS}, "task712_used_roster")
    return result


def one_pass_five_values(rows: Iterable[np.ndarray], covectors: list[np.ndarray],
                         expected_rows: int = P1_ROWS) -> tuple[list[np.ndarray], dict[str, Any]]:
    require(len(covectors) == 5, "five_covectors")
    values = [np.empty(expected_rows, dtype=np.uint8) for _ in range(5)]
    SCALAR_CALLS["p1_cache_passes"] += 1
    rolling = b"\0" * 32; count = 0
    for count, row in enumerate(rows, 1):
        require(count <= expected_rows, "p1_cache_extra")
        row = np.asarray(row, dtype=np.uint8).reshape(-1)
        require(all(q.size == row.size for q in covectors), "p1_slice_width")
        for j, q in enumerate(covectors): values[j][count - 1] = dot_mod3(q, row)
        rolling = hashlib.sha256(rolling + pack_trits(row)).digest()
        SCALAR_CALLS["p1_rows"] += 1
    require(count == expected_rows, "p1_cache_truncated")
    return values, {"rows": count, "cache_eof": True, "rolling_sha256": rolling.hex(),
                    "value_sha256": [sha(v.tobytes()) for v in values]}


def _pair(direct: int, terms: Any, base: np.ndarray) -> int:
    total = direct % 3
    for index, coefficient in terms:
        require(plain_int(index) and 0 <= index < P1_ROWS and coefficient in (1, 2),
                "global_relation_term")
        total = (total - coefficient * int(base[index])) % 3
    return total


def scan_defect_pairings(raw_dual: dict[str, Any], values: list[np.ndarray],
                         relations: dict[str, Any], cache_receipt: dict[str, Any]) -> dict[str, Any]:
    validate_raw_dual(raw_dual); require(len(values) == 5 and all(len(v) == P1_ROWS for v in values),
                                      "scalar_value_vectors")
    seeds = relations.get("seeds"); actors = relations.get("actors")
    require(isinstance(seeds, list) and len(seeds) == 44 and
            isinstance(actors, list) and len(actors) == P1_ROWS, "global_relation_eof")
    chain = b"\0" * 32; origin = 0
    def emit(kind: str, descriptor: dict[str, Any], scalar: int) -> dict[str, Any] | None:
        nonlocal chain, origin
        record = {"origin_id": origin, "origin_kind": kind, **descriptor, "scalar": scalar}
        chain = hashlib.sha256(chain + canonical(record)).digest(); origin += 1
        SCALAR_CALLS["scalar_records"] += 1
        if scalar:
            return _sealed("Violation", {"raw_dual_sha256": raw_dual["sha256"],
                "character": raw_dual["character"], "word_node_sha256": sha(canonical(raw_dual["word_node"])),
                **record, "scalar_prefix_digest": chain.hex(),
                "p1_cache_manifest_sha256": cache_receipt["manifest_sha256"],
                "global_relation_stream_sha256": relations["sha256"]})
        return None
    for s, item in enumerate(seeds):
        hit = emit("seed", {"seed": s}, _pair(item["direct"], item["terms"], values[0]))
        if hit: return hit
    for i, row in enumerate(actors):
        require(isinstance(row, list) and len(row) == 4, "actor_relation_row")
        for j, actor in enumerate(SCALAR_ACTORS):
            hit = emit("actor", {"basis_i": i, "actor": actor},
                       _pair(int(values[j + 1][i]), row[j], values[0]))
            if hit: return hit
    require(origin == SCALAR_ORIGINS, "scalar_32280_eof")
    return _sealed("ScalarEOF", {"raw_dual_sha256": raw_dual["sha256"],
        "origins": origin, "seed_pairings": 44, "actor_pairings": 4 * P1_ROWS,
        "next_origin": origin, "coefficient_stream_eof": True,
        "p1_cache_pass_eof": bool(cache_receipt.get("cache_eof")),
        "rolling_scalar_sha256": chain.hex()})


def materialize_violation(violation: dict[str, Any], provider: Any = None) -> dict[str, Any]:
    require(violation.get("schema") == SCALAR_SCHEMA + ".Violation", "materialization_violation")
    if provider is None: raise NotReady("NOT_READY:authenticated_physical_provider")
    SCALAR_CALLS["materialization_callbacks"] += 1
    return provider.materialize(violation)


def insert_physical(materialization: dict[str, Any], provider: Any = None) -> dict[str, Any]:
    if provider is None: raise NotReady("NOT_READY:authenticated_current_S_provider")
    SCALAR_CALLS["pivot_callbacks"] += 1
    return provider.insert(materialization)


def scalar_selftest() -> dict[str, Any]:
    q = np.array([1, 2, 0, 1], dtype=np.uint8)
    children = [q.copy() for _ in range(5)]
    rows = (np.array([(i+j) % 3 for j in range(4)], dtype=np.uint8) for i in range(P1_ROWS))
    values, cache = one_pass_five_values(rows, children); cache["manifest_sha256"] = "1" * 64
    word = {"kind": "root"}
    raw0 = {"schema": SCALAR_SCHEMA + ".RawDual", "separator_generation": 7,
        "lambda_sha256": "2" * 64, "character": 0, "B_adj_table_identity": "B_adj_a0",
        "word_node": word, "actor_table_identities_along_w": [],
        "raw_q_packed_sha256": sha(pack_trits(q)), "raw_q_packed_offset": 0,
        "raw_q_packed_length": 1, "raw_predecessor_sha256": None}
    raw0["sha256"] = sha(canonical(raw0)); validate_raw_dual(raw0)
    seeds = [{"direct": int(values[0][s]), "terms": [[s, 1]]} for s in range(44)]
    actors = [[[[i, 1]] for _ in SCALAR_ACTORS] for i in range(P1_ROWS)]
    relations = {"seeds": seeds, "actors": actors}; relations["sha256"] = sha(canonical(relations))
    eof = scan_defect_pairings(raw0, values, relations, cache)
    require(eof["origins"] == SCALAR_ORIGINS and SCALAR_CALLS["p1_cache_passes"] == 1,
            "scalar_fixture")
    stopped = False
    violation_rel = json.loads(json.dumps(relations)); violation_rel["seeds"][0]["direct"] += 1
    violation_rel["sha256"] = sha(canonical({k:v for k,v in violation_rel.items() if k != "sha256"}))
    violation = scan_defect_pairings(raw0, values, violation_rel, cache)
    try: materialize_violation(violation)
    except NotReady as exc: stopped = str(exc) == "NOT_READY:authenticated_physical_provider"
    require(stopped, "materialization_stop")
    return {"schema": SCALAR_SCHEMA + ".selftest", "status": "PASS", "origins": SCALAR_ORIGINS,
            "counters": dict(SCALAR_CALLS), "five_value_bytes": sum(v.nbytes for v in values),
            "dense_defect_matrix": False, "materialization": "NOT_READY", "verified": False}


LIVE_SCHEMA = "d972.r07.targeted-grade2.scalar-live.v10"
TASK712_MANIFEST_SHA = "48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47"
TASK712_ARCHIVE_SHA = "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"


def validate_task712_envelope(value: Any, character: int) -> dict[str, Any]:
    require(isinstance(value, dict) and set(value) ==
            {"root", "run_id", "run_attempt", "artifact_id", "artifact_digest"},
            "task712_envelope_keys")
    require(value["run_id"] == 33814194630 and value["run_attempt"] == 1 and
            value["artifact_id"] == 9915928157 and value["artifact_digest"] == TASK712_ARCHIVE_SHA,
            "task712_acquisition")
    root = Path(value["root"]); data = root / "r07-grade2-maps-v4"
    manifest_raw = (data / "manifest.json").read_bytes()
    require(len(manifest_raw) == 24277 and sha(manifest_raw) == TASK712_MANIFEST_SHA,
            "task712_manifest_pin")
    workflow_raw = (root / "r07-grade2-maps-v4-receipt.json").read_bytes()
    checker_raw = (root / "r07-grade2-maps-v4-checker.json").read_bytes()
    workflow = json.loads(workflow_raw); checker = json.loads(checker_raw)
    require(canonical(workflow) == workflow_raw and canonical(checker) == checker_raw,
            "task712_envelope_canonical")
    require(workflow.get("schema") == "d972.r07.grade2.forward-adjoint-maps.v4.workflow-receipt" and
            workflow.get("run_id") == 33814194630 and workflow.get("run_attempt") == 1 and
            workflow.get("manifest_sha256") == TASK712_MANIFEST_SHA and
            workflow.get("commit_sha") == "5ff2c5a30b604536df12acba8801828a5a7e5fe0" and
            workflow.get("producer", {}).get("sha256") == "7d6243901ef34b5c00e56e7be517beb8775fe83aedd277b23c4ed4fb29a72b84" and
            workflow.get("checker", {}).get("sha256") == "7ba94ee884db49bbe42d11a84228a6bdf7c88a3918407928af90c71b65fe4a29",
            "task712_workflow")
    require(checker.get("schema") == "d972.r07.grade2.forward-adjoint-maps.v3.checker" and
            checker.get("terminal") == "R07_GRADE2_FORWARD_ADJOINT_MAPS_V4_CHECKER_PASS" and
            checker.get("producer_manifest_sha256") == TASK712_MANIFEST_SHA,
            "task712_checker")
    manifest = json.loads(manifest_raw)
    require(set(manifest.get("output_roster", [])) == {p.name for p in data.iterdir()},
            "task712_complete_roster")
    tables = read_task712_tables(data, character)
    manifest = json.loads(manifest_raw); by_name={x["file"]:x for x in manifest["tables"]}
    for key, slot in [("B",None), *[(actor,j) for j,actor in enumerate(ACTORS)]]:
        name=(f"B_adj_a{character}.jsonl" if slot is None else f"T_adj_a{character}_t{slot}.jsonl")
        rec=by_name.get(name); require(isinstance(rec,dict) and rec.get("map_direction")=="adjoint",
                                      "task712_adjoint_receipt")
        raw=(data/name).read_bytes(); require(len(raw)==rec["bytes"] and sha(raw)==rec["sha256"],
                                             "task712_adjoint_digest")
        lines=raw.splitlines(); entries=canonical_sparse_entries((json.loads(x) for x in lines[:-1]),
                                                                 rec["source_width"],rec["destination_width"])
        require(entries==tables["adjoint"][key],"task712_adjoint_transpose")
    tables["envelope_root"] = root; return tables


def _global_relations(task554: dict[str, Any]) -> dict[str, Any]:
    prepare = task554["prepare"]["body"]
    blocks = [x["body"] for x in task554["blocks"]]
    old_offsets=[]; cursor=0
    for old in prepare["old_blocks"]: old_offsets.append(cursor); cursor += old["rank"]
    new_offsets=[]
    for block in blocks: new_offsets.append(cursor); cursor += block["rank"]
    seeds=[]
    for seed in range(44):
        entries=[]
        for character, old in enumerate(prepare["old_blocks"]):
            entries += [[old_offsets[character]+p,c] for p,c in old["record"]["seed_reductions"][seed]]
            origin=old["defect_origin_range"][0]+seed
            for target, block in enumerate(blocks):
                entries += [[new_offsets[target]+p,c] for p,c in block["origin_reductions"][origin]]
        seeds.append(normalize_terms(entries, P1_ROWS))
    transitions=[]
    for character, old in enumerate(prepare["old_blocks"]):
        for pivot in range(old["rank"]):
            row=[]
            for j in range(4):
                entries=[[old_offsets[character]+p,c] for p,c in old["record"]["actor_transitions"][pivot][j]]
                origin=old["defect_origin_range"][0]+44+4*pivot+j
                for target, block in enumerate(blocks):
                    entries += [[new_offsets[target]+p,c] for p,c in block["origin_reductions"][origin]]
                row.append(normalize_terms(entries, P1_ROWS))
            transitions.append(row)
    for character, block in enumerate(blocks):
        for row0 in block["actor_transitions"]:
            transitions.append([normalize_terms([[new_offsets[character]+p,c] for p,c in expr], P1_ROWS)
                                for expr in row0])
    require(len(transitions)==P1_ROWS, "live_relation_rows")
    out={"actor_order":list(ACTORS),"seeds":seeds,"actors":transitions,
         "old_offsets":old_offsets,"new_offsets":new_offsets,"eof":True}
    out["sha256"]=sha(canonical(out)); return out


def _seed_direct_values(q: np.ndarray, character: int) -> list[int]:
    path=ROOT / "search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py"
    spec=importlib.util.spec_from_file_location("task854_seed_eval", path)
    require(spec is not None and spec.loader is not None, "seed_eval_loader")
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    words=json.loads((ROOT/"scratchpad/a0_paper_words_v1.json").read_text(encoding="utf-8"))
    context=module.Context(words)
    output=[]
    for relator in words["relators"]:
        seed=module.evaluate_seed(context, tuple(int(x) for x in relator))
        projected=module.full_project(context, seed, CHARACTERS[character])
        output.append(dot_mod3(q, projected[2][character]))
    require(len(output)==44, "live_seed_count"); return output


def scalar_live_owner(launch_path: Path) -> dict[str, Any]:
    launch, _ = canonical_json(launch_path, 1 << 24)
    require(set(launch)=={"schema","base_launch","task712_parent","lambda","character","word","separator_generation","current_S_head","out"}
            and launch["schema"]==LIVE_SCHEMA, "scalar_live_launch")
    boundary=validate_launch(Path(launch["base_launch"]))
    tables=validate_task712_envelope(launch["task712_parent"], int(launch["character"]))
    lrec=launch["lambda"]; require(set(lrec)=={"file","bytes","sha256"}, "lambda_receipt")
    lraw=read_receipt(launch_path.parent, lrec, PHYSICAL_PACKED_BYTES, "lambda")
    require(len(lraw)==PHYSICAL_PACKED_BYTES, "lambda_width")
    lam=unpack_trits(lraw, PHYSICAL_WIDTH)
    b=SparseMap(SOURCE_DEGREE1_WIDTH//2, PHYSICAL_WIDTH, tables["forward"]["B"])
    q=b.transpose(lam); chain=[]
    actor_maps={actor:SparseMap(36288,36288,tables["forward"][actor]) for actor in ACTORS}
    for actor in launch["word"]:
        require(actor in ACTORS and plain_int(actor), "live_word")
        q=actor_maps[actor].transpose(q); chain.append(actor)
    children=[q]+[actor_maps[a].transpose(q) for a in ACTORS]
    raw=_sealed("RawDual", {"separator_generation":launch["separator_generation"],
        "lambda_sha256":sha(lraw),"character":launch["character"],"B_adj_table_identity":"B_adj",
        "word_node":{"actors":chain},"actor_table_identities_along_w":chain,
        "raw_q_packed_sha256":sha(pack_trits(q)),"raw_q_packed_offset":0,
        "raw_q_packed_length":len(pack_trits(q)),"raw_predecessor_sha256":None})
    presentation=Presentation1(boundary["p1"], boundary["task554"])
    values=[np.empty(P1_ROWS,dtype=np.uint8) for _ in range(5)]
    try:
        SCALAR_CALLS["p1_cache_passes"] += 1
        for node in range(P1_ROWS):
            lift=presentation.lift2(node); row=lift["source_degree2"]["row"].reshape(4,36288)[launch["character"]]
            for j,cov in enumerate(children): values[j][node]=dot_mod3(cov,row)
            SCALAR_CALLS["p1_rows"] += 1
    finally: presentation.close()
    relations=_global_relations(boundary["task554"])
    seed_direct=_seed_direct_values(q, launch["character"])
    scalar_rel={"actor_order":list(ACTORS),"seeds":[{"direct":seed_direct[i],"terms":relations["seeds"][i]} for i in range(44)],
                "actors":relations["actors"],"sha256":relations["sha256"]}
    cache={"cache_eof":True,"manifest_sha256":boundary["p1"]["manifest_sha256"]}
    result=scan_defect_pairings(raw,values,scalar_rel,cache)
    envelope={"schema":LIVE_SCHEMA+".result","raw_dual":raw,"value_sha256":[sha(v.tobytes()) for v in values],
              "relation_sha256":relations["sha256"],"result":result,"verified":False}
    Path(launch["out"]).write_bytes(canonical(envelope)); return envelope


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--selftest", action="store_true")
    group.add_argument("--run", action="store_true")
    group.add_argument("--task712-smoke", type=Path, metavar="DIR")
    group.add_argument("--scalar-run", type=Path, metavar="LAUNCH")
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
            print(json.dumps(scalar_selftest(), sort_keys=True))
            return 0
        if args.task712_smoke is not None:
            require(args.launch_manifest is None and args.out is None, "task712_smoke_arguments")
            tables = validate_task712_envelope({"root":str(args.task712_smoke),"run_id":33814194630,
                "run_attempt":1,"artifact_id":9915928157,"artifact_digest":TASK712_ARCHIVE_SHA},0)
            print(json.dumps({"status": "PASS", "manifest_sha256": tables["manifest_sha256"],
                              "used_tables": len(tables["forward"]), "verified": False}, sort_keys=True))
            return 0
        if args.scalar_run is not None:
            require(args.launch_manifest is None and args.out is None, "scalar_run_arguments")
            print(json.dumps(scalar_live_owner(args.scalar_run), sort_keys=True)); return 0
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
        report = {"status": "NOT_READY", "error": str(exc),
                  "verified": False}
        if hasattr(exc, "accounting"):
            report["accounting"] = exc.accounting
        print(json.dumps(report, sort_keys=True), file=sys.stderr)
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

#!/usr/bin/env python3
"""Independent checker for the owner-generated targeted grade-two join v7.

The checker has no import edge to the producer or to a project arithmetic
helper.  It authenticates all three launch parents and replays typed ancestry
from the forward source descriptors.  A missing precision-two result is
NOT_READY; it is never interpreted as a negative mathematical result.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any, Iterable

import numpy as np


SCHEMA = "d972.r07.targeted-grade2-owner-generated-join.v7"
RHO2_VARIANTS = (
    ("d972.r07.a0.fresh-precision2-endpoint-signature.v5",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V5_CANDIDATE",
     "d972.r07.a0.fresh-precision2-endpoint-signature.v6.checker",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V6_CHECKER_PASS"),
    ("d972.r07.a0.fresh-precision2-endpoint-signature.v6",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V6_CANDIDATE",
     "d972.r07.a0.fresh-precision2-endpoint-signature.v7.checker",
     "R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V7_CHECKER_PASS"),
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
    # Task827's completed producer v8 candidate.  The checkpoint dialect is
    # deliberately absent so an unchecked prefix cannot be consumed.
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
_LIVE_SCALAR_COVECTORS: list[np.ndarray] | None = None
_LIVE_SCALAR_CHARACTER: int | None = None
SOURCE_BASE_WIDTH = 6 * 2 * 504
SOURCE_BLOCK_WIDTH = SOURCE_BASE_WIDTH * 3
SOURCE_TOTAL_WIDTH = SOURCE_BLOCK_WIDTH * 4
SOURCE_DEGREE0_WIDTH = SOURCE_BASE_WIDTH * 4
SOURCE_DEGREE1_WIDTH = SOURCE_TOTAL_WIDTH
SOURCE_PRECISION1_WIDTH = SOURCE_DEGREE0_WIDTH + SOURCE_DEGREE1_WIDTH + 8
SOURCE_PRECISION1_BYTES = SOURCE_PRECISION1_WIDTH // 4
LOWER_ECHELON_WIDTH = SOURCE_BASE_WIDTH + 8
ORDER = (0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059)
ACTORS = (1, -1, 2, -2)
CHARACTERS = ((0, 0), (0, 1), (1, 0), (1, 1))
MONOMIALS = ((2, 0, 0), (1, 1, 0), (1, 0, 1),
             (0, 2, 0), (0, 1, 1), (0, 0, 2))
OCCURRENCES = ((0, 0, 1), (1, 0, 2), (2, 0, 1),
               (3, 1, 2), (4, 1, 2), (5, 1, 1))
TASK554_RUN = "33677346616"
TASK554_ATTEMPT = "1"
TASK554_HEAD = "22c6dddb43d107c05e65f53ad898823ae8ebe276"
TASK554_DIGESTS = (
    "1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865",
    "9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74",
    "d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6",
    "a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac",
    "642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01",
)
OLD_RANKS = (505, 503, 503, 503)
NEW_RANKS = (1509, 1512, 1512, 1512)
ORIGIN_RANGES = ((0, 2064), (2064, 4120), (4120, 6176), (6176, 8232))
STATE_HEAD_SCHEMA = "d972.r07.a0.first-rung-grade1.v3.state.head"
STATE_SCHEMA = "d972.r07.a0.first-rung-grade1.v3.state"
RHO2_FILES = {"rho2_packed": "rho2.bin", "rho2_dense": "rho2-dense.bin",
              "lower_dense": "lower-dense.bin", "target_dense": "target-dense.bin",
              "path_signatures": "path-signatures.json",
              "signature_buckets": "signature-buckets.json",
              "roots": "authenticated-roots.json"}

# External API/envelope evidence for the accepted Task824 artifact.  It is
# deliberately checked as an immutable object rather than inferred from a
# download-directory name or from payload bytes.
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
FALSE_FLAGS = {"A0": False, "COMMON": False, "FAKE": False,
               "IHARA": False, "verified": False}
RHO2_FLAGS = {
    "direct_occurrence_replay": False, "next_degree2_residual": None,
    "grade2_MEMBER": False, "grade2_NONMEMBER": False, "A0": False,
    "ORDER_54432": False, "full_Q0": False, "COMMON": False,
    "cofinal_lift": False, "FAKE": False, "IHARA": False,
    "cross_checked": False, "verified": False,
}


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
    need(not path.is_symlink() and path.is_file(),
         "unsafe_file:" + str(path))
    return info


def read_receipt(root: Path, record: Any, cap: int, reason: str) -> bytes:
    need(isinstance(record, dict) and set(record) ==
         {"file", "bytes", "sha256"}, reason + ":receipt")
    name = record["file"]
    need(isinstance(name, str) and name and Path(name).name == name,
         reason + ":name")
    need(is_int(record["bytes"]) and record["bytes"] >= 0,
         reason + ":bytes")
    digest(record["sha256"], reason + ":digest_shape")
    if record["bytes"] > cap:
        raise UnknownResource("UNKNOWN_RESOURCE:" + reason + ":bytes")
    path = root / name
    info = regular(path)
    need(info.st_size == record["bytes"], reason + ":size")
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            hasher.update(chunk)
    need(hasher.hexdigest() == record["sha256"], reason + ":sha")
    return path.read_bytes()


def validate_acquisition_receipt(root: Path, record: Any,
                                 cap: int) -> tuple[dict[str, Any], bytes]:
    """Independently bind the exact accepted external acquisition object."""
    need(isinstance(record, dict) and record.get("file") ==
         "acquisition.json", "rho2_acquisition_filename")
    raw = read_receipt(root, record, cap, "rho2_acquisition")
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeError, ValueError) as exc:
        raise RuntimeError("rho2_acquisition_json") from exc
    need(isinstance(value, dict) and canon(value) == raw and
         value == ACQUISITION_FIELDS, "rho2_acquisition_fields")
    return value, raw


def validate_v9_receipts(manifest: dict[str, Any], manifest_raw: bytes,
                         manifest_record: Any) -> None:
    """Bind Task824's accepted manifest and all seven fixed file receipts."""
    need(len(manifest_raw) == V9_MANIFEST_BYTES and
         sha(manifest_raw) == V9_MANIFEST_SHA256 and
         manifest_record == {"file": "manifest.json",
                             "bytes": V9_MANIFEST_BYTES,
                             "sha256": V9_MANIFEST_SHA256},
         "rho2_v9_manifest_receipt")
    need(manifest.get("files") == V9_PAYLOAD_RECEIPTS,
         "rho2_v9_payload_receipts")


def validate_rho2_checker_dialect(variant: tuple[str, str, str, str],
                                  checker_value: Any) -> None:
    """Keep payload and checker dialects paired, including legacy entries."""
    need(isinstance(checker_value, dict) and
         checker_value.get("schema") == variant[2] and
         checker_value.get("marker") == variant[3],
         "rho2_checker_dialect")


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


def pack(value: np.ndarray) -> bytes:
    row = np.asarray(value, dtype=np.uint8).reshape(-1)
    need(row.size % 4 == 0 and not np.any(row > 2), "dense_row")
    return np.sum(row.reshape(-1, 4).astype(np.uint16) *
                  np.asarray((1, 3, 9, 27), dtype=np.uint16), axis=1
                  ).astype(np.uint8).tobytes()


def unpack(raw: bytes, width: int) -> np.ndarray:
    need(type(raw) is bytes and len(raw) * 4 == width, "packed_width")
    values = np.frombuffer(raw, dtype=np.uint8)
    need(not np.any(values > 80), "packed_digit")
    result = np.empty(width, dtype=np.uint8)
    for index, value in enumerate(values):
        value = int(value)
        result[4 * index:4 * index + 4] = (
            value % 3, (value // 3) % 3, (value // 9) % 3,
            (value // 27) % 3)
    return result


def add_mod3(dst: np.ndarray, src: np.ndarray, coefficient: int) -> None:
    coefficient %= 3
    need(coefficient in (0, 1, 2), "coefficient")
    if coefficient:
        dst[:] = ((dst.astype(np.uint16) + coefficient *
                   src.astype(np.uint16)) % 3).astype(np.uint8)


def dot(left: np.ndarray, right: np.ndarray) -> int:
    a = np.asarray(left, dtype=np.uint8).reshape(-1)
    b = np.asarray(right, dtype=np.uint8).reshape(-1)
    need(a.size == b.size and not np.any(a > 2) and not np.any(b > 2),
         "dot_shape")
    return int(np.sum(a.astype(np.uint16) * b.astype(np.uint16)) % 3)


def canonical_entries(raw: Iterable[Iterable[int]], source_width: int,
                      destination_width: int) -> list[tuple[int, int, int]]:
    accumulator: dict[tuple[int, int], int] = {}
    for item in raw:
        row = list(item)
        need(len(row) == 3 and all(is_int(x) for x in row), "map_entry")
        source, destination, coefficient = row
        need(0 <= source < source_width and 0 <= destination < destination_width,
             "map_coordinate")
        key = source, destination
        accumulator[key] = (accumulator.get(key, 0) + coefficient) % 3
    return [(source, destination, coefficient)
            for (source, destination), coefficient in sorted(accumulator.items())
            if coefficient]


def derive_adjoint(entries: Iterable[Iterable[int]], source_width: int,
                   destination_width: int) -> list[tuple[int, int, int]]:
    return canonical_entries(((int(destination), int(source), int(coefficient))
                              for source, destination, coefficient in entries),
                             destination_width, source_width)


def sparse_forward(entries: Iterable[Iterable[int]], vector: np.ndarray,
                   source_width: int, destination_width: int) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1)
    need(value.size == source_width and not np.any(value > 2),
         "map_forward_width")
    output = np.zeros(destination_width, dtype=np.uint8)
    for source, destination, coefficient in entries:
        output[destination] = (int(output[destination]) + int(coefficient) *
                               int(value[source])) % 3
    return output


def sparse_adjoint(entries: Iterable[Iterable[int]], vector: np.ndarray,
                   source_width: int, destination_width: int) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1)
    need(value.size == destination_width and not np.any(value > 2),
         "map_adjoint_width")
    output = np.zeros(source_width, dtype=np.uint8)
    for source, destination, coefficient in entries:
        output[source] = (int(output[source]) + int(coefficient) *
                          int(value[destination])) % 3
    return output


def structural_transpose_check(entries: Iterable[Iterable[int]], source_width: int,
                               destination_width: int) -> None:
    frozen = [tuple(map(int, item)) for item in entries]
    actual = derive_adjoint(frozen, source_width, destination_width)
    expected = canonical_entries(((destination, source, coefficient)
                                  for source, destination, coefficient in frozen),
                                 destination_width, source_width)
    need(actual == expected, "map_transpose_structure")


def actor_word(entries_by_actor: dict[int, list[tuple[int, int, int]]],
               vector: np.ndarray, word: Iterable[int]) -> np.ndarray:
    value = np.asarray(vector, dtype=np.uint8).reshape(-1).copy()
    exact_word = tuple(word)
    for letter in reversed(exact_word):
        need(letter in ACTORS, "actor_word_letter")
        value = sparse_forward(entries_by_actor[letter], value, value.size,
                               value.size)
    return value


def expression(value: Any, bound: int, reason: str,
               earlier: int | None = None) -> list[list[int]]:
    need(isinstance(value, list), reason + ":shape")
    limit = bound if earlier is None else earlier
    previous = -1
    for pair in value:
        need(isinstance(pair, list) and len(pair) == 2 and
             is_int(pair[0]) and is_int(pair[1]) and
             0 <= pair[0] < limit and pair[1] in (1, 2),
             reason + ":entry")
        need(pair[0] > previous, reason + ":canonical")
        previous = pair[0]
    return [list(pair) for pair in value]


def variant_for(schema: Any, marker: Any) -> tuple[str, str, str, str]:
    for variant in RHO2_VARIANTS:
        if (schema, marker) == variant[:2]:
            return variant
    raise NotReady("NOT_READY:parent.rho2.versioned_schema")


def rho2_parent(parent: dict[str, Any], limits: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    manifest_raw = read_receipt(root, parent["manifest"], limits["manifest_bytes"],
                                "rho2_manifest")
    manifest = json.loads(manifest_raw.decode("ascii"))
    variant = variant_for(manifest.get("schema"), manifest.get("marker"))
    acquisition, acquisition_raw = validate_acquisition_receipt(
        root, parent.get("acquisition"), limits["manifest_bytes"])
    if variant[0] == RHO2_VARIANTS[-1][0]:
        validate_v9_receipts(manifest, manifest_raw, parent["manifest"])
    need(manifest.get("root") == "Compose(C_<1,C_T)" and
         isinstance(manifest.get("parent"), dict), "rho2_root")
    need({key: manifest.get(key) for key in RHO2_FLAGS} == RHO2_FLAGS,
         "rho2_flags")
    need(manifest.get("dimensions") == {"lower": PHYSICAL_LOWER_WIDTH,
         "top": PHYSICAL_WIDTH, "packed_rho2": PHYSICAL_PACKED_BYTES},
         "rho2_dimensions")
    occurrence = manifest.get("occurrence")
    need(isinstance(occurrence, dict) and occurrence.get("count") == 11 and
         occurrence.get("types") == ["E3"] * 6 + ["E4"] * 5 and
         occurrence.get("coordinates") == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
         occurrence.get("all_seven_canary") is True and
         occurrence.get("first_six_typed_restriction") is True,
         "rho2_occurrence")
    compression = manifest.get("compression")
    need(isinstance(compression, dict) and
         all(is_int(compression.get(key)) and compression[key] >= 0
             for key in ("L", "U", "G")) and
         compression.get("G_le_L") is (compression["G"] <= compression["L"]) and
         compression.get("seed_cache_count") == 44, "rho2_compression")
    files = manifest.get("files")
    need(isinstance(files, dict) and set(files) == set(RHO2_FILES),
         "rho2_file_set")
    listed = sorted(files.values(), key=lambda x: x["file"])
    need(sorted(parent["files"], key=lambda x: x["file"]) == listed,
         "rho2_parent_files")
    if variant[0] == RHO2_VARIANTS[-1][0]:
        need(sorted(parent["files"], key=lambda x: x["file"]) ==
             sorted(V9_PAYLOAD_RECEIPTS.values(), key=lambda x: x["file"]),
             "rho2_v9_parent_files")
    blobs = {key: read_receipt(root, files[key], limits["rho2_durable_bytes"],
                               "rho2_" + key) for key in RHO2_FILES}
    need(len(blobs["rho2_packed"]) == PHYSICAL_PACKED_BYTES and
         len(blobs["rho2_dense"]) == PHYSICAL_WIDTH and
         len(blobs["lower_dense"]) == PHYSICAL_LOWER_WIDTH and
         all(value <= 2 for value in blobs["rho2_dense"]) and
         not any(blobs["lower_dense"]), "rho2_shapes")
    dense = unpack(blobs["rho2_packed"], PHYSICAL_WIDTH)
    need(dense.tobytes() == blobs["rho2_dense"] and
         pack(dense) == blobs["rho2_packed"], "rho2_packing")
    digest(manifest.get("source_ancestry_sha256"), "rho2_source_ancestry")
    digest(manifest.get("roots_sha256"), "rho2_roots_digest")
    need(manifest["roots_sha256"] == sha(blobs["roots"]), "rho2_roots_link")
    roots = json.loads(blobs["roots"].decode("ascii"))
    need(isinstance(roots, dict) and canon(roots) == blobs["roots"] and
         roots.get("C_1") == {"type": "Compose", "left": "C_<1",
                               "right": "C_T"}, "rho2_roots")
    sparse = [[i, int(value)] for i, value in enumerate(dense) if int(value)]
    need(manifest.get("rho2") == {
        "support": len(sparse), "sparse_sha256": sha(canon(sparse)),
        "dense_sha256": sha(blobs["rho2_dense"]),
        "packed_sha256": sha(blobs["rho2_packed"]), "packing_roundtrip": True,
    }, "rho2_digest")
    if variant[0] == RHO2_VARIANTS[-1][0]:
        need(parent["checker"] == {"file": "task640-verdict.json",
                                   "bytes": V9_VERDICT_BYTES,
                                   "sha256": V9_VERDICT_SHA256},
             "rho2_v9_verdict_receipt")
    checker_raw = read_receipt(root, parent["checker"], limits["manifest_bytes"],
                               "rho2_checker")
    checker = json.loads(checker_raw.decode("ascii"))
    if variant[0] == RHO2_VARIANTS[-1][0]:
        need(len(checker_raw) == V9_VERDICT_BYTES and
             sha(checker_raw) == V9_VERDICT_SHA256 and
             canon(checker) == checker_raw, "rho2_v9_verdict_canonical")
    need(set(checker) == {"schema", "marker", "payload_manifest_sha256",
         "rho2_sha256", "lower_coordinates_checked", "top_coordinates_checked",
         "cross_checked", "verified"}, "rho2_checker_keys")
    validate_rho2_checker_dialect(variant, checker)
    need(checker["payload_manifest_sha256"] == sha(manifest_raw) and
         checker["rho2_sha256"] == sha(blobs["rho2_packed"]) and
         checker["lower_coordinates_checked"] == PHYSICAL_LOWER_WIDTH and
         checker["top_coordinates_checked"] == PHYSICAL_WIDTH and
         checker["cross_checked"] is False and checker["verified"] is False,
         "rho2_checker_binding")
    return {"root": root, "manifest": manifest, "dense": dense,
            "variant": variant, "blobs": blobs,
            "acquisition": acquisition, "acquisition_raw": acquisition_raw}


def instruction_origin(value: Any, node: int, segment: int, local: int) -> None:
    need(isinstance(value, dict) and isinstance(value.get("kind"), str),
         "instruction_origin")
    kind = value["kind"]
    if segment < 4:
        need(kind in ("projected_seed", "actor"), "old_origin_kind")
        if kind == "projected_seed":
            need(set(value) == {"kind", "seed"} and is_int(value["seed"])
                 and 1 <= value["seed"] <= 44, "old_seed_origin")
        else:
            need(set(value) == {"kind", "parent", "letter"} and
                 is_int(value["parent"]) and 0 <= value["parent"] < local and
                 is_int(value["letter"]) and value["letter"] in ACTORS,
                 "old_actor_origin")
    else:
        need(kind in ("defect", "actor"), "new_origin_kind")
        if kind == "defect":
            need(set(value) == {"kind", "origin"} and is_int(value["origin"])
                 and 0 <= value["origin"] < 8232, "defect_origin")
        else:
            need(set(value) == {"kind", "parent", "letter"} and
                 is_int(value["parent"]) and 0 <= value["parent"] < local and
                 is_int(value["letter"]) and value["letter"] in ACTORS,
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
    need(value["node"] == node and value["offset"] == node * P1_ROW_BYTES and
         value["length"] == P1_ROW_BYTES, "instruction_position")
    segment = next((i for i in range(8) if ORDER[i] <= node < ORDER[i + 1]), None)
    need(segment is not None, "instruction_segment")
    local = node - ORDER[segment]
    instruction_origin(value["origin"], node, segment, local)
    reduced = expression(value["reductions"], local, "instruction_reductions")
    need(reduced == value["reductions"], "instruction_reduction_order")
    need(is_int(value["scale"]) and value["scale"] in (1, 2),
         "instruction_scale")
    digest(value["raw_origin_sha256"], "instruction_raw_origin")
    components = value["raw_origin_components_sha256"]
    need(isinstance(components, dict) and set(components) ==
         {"p0", "p1", "p2", "aux"}, "instruction_components")
    for item in components.values():
        digest(item, "instruction_component")
    for key in ("literal_input_sha256", "old_defect_literal_input_sha256",
                "packet_sha256", "packet_row_sha256"):
        item = value[key]
        need(item is None or (isinstance(item, str) and len(item) == 64 and
             all(char in "0123456789abcdef" for char in item)),
             "instruction_optional_digest")
    for key in ("parent_row_sha256", "reduction_parent_sha256"):
        need(isinstance(value[key], list), key + ":list")
        for item in value[key]:
            digest(item, key + ":digest")
    need(len(value["reduction_parent_sha256"]) == len(reduced),
         "instruction_reduction_parent_count")
    digest(value["p1_sha256"], "instruction_p1")
    receipt = value["row_receipt"]
    need(isinstance(receipt, dict) and set(receipt) ==
         {"offset", "length", "sha256"} and receipt["offset"] == value["offset"]
         and receipt["length"] == value["length"], "instruction_receipt")
    digest(receipt["sha256"], "instruction_row_digest")
    need(receipt["sha256"] == sha(row) and value["predecessor"] ==
         predecessor.hex(), "instruction_row_binding")
    digest(value["ancestry_sha256"], "instruction_ancestry_digest")
    unsigned = dict(value)
    del unsigned["ancestry_sha256"]
    need(value["ancestry_sha256"] == sha(predecessor + canon(unsigned)),
         "instruction_ancestry")
    return value["ancestry_sha256"]


def p1_parent(parent: dict[str, Any], limits: dict[str, int]) -> dict[str, Any]:
    root = Path(parent["root"]).absolute()
    raw = read_receipt(root, parent["manifest"], limits["manifest_bytes"],
                       "p1_manifest")
    manifest = json.loads(raw.decode("ascii"))
    need(manifest.get("schema") in P1_VARIANTS and
         manifest.get("status") == P1_VARIANTS[manifest["schema"]],
         "p1_schema_status")
    need(manifest.get("rows") == P1_ROWS and manifest.get("row_trits") ==
         P1_ROW_WIDTH and manifest.get("row_bytes") == P1_ROW_BYTES and
         manifest.get("global_order") == list(ORDER) and
         manifest.get("actor_order") == list(ACTORS) and
         manifest.get("character_order") == [list(x) for x in CHARACTERS] and
         manifest.get("monomial_order") == [list(x) for x in MONOMIALS],
         "p1_dimensions_order")
    need(manifest.get("independent_checker") is False and
         {key: manifest.get(key) for key in FALSE_FLAGS} == FALSE_FLAGS,
         "p1_flags")
    need(isinstance(manifest.get("source_ancestry"), dict) and
         isinstance(manifest.get("semantic_file_hashes"), dict),
         "p1_source_ancestry")
    cache = manifest.get("cache")
    stream = manifest.get("instruction")
    need(isinstance(cache, dict) and set(cache) ==
         {"path", "rows", "bytes", "sha256", "final_lf", "eof"} and
         isinstance(stream, dict) and set(stream) ==
         {"path", "bytes", "rows", "sha256", "final_lf", "eof", "final_head"},
         "p1_receipts")
    need(cache["path"] == "degree2.cache.bin" and
         stream["path"] == "instructions.jsonl" and
         sorted(parent["files"], key=lambda x: x["file"]) == sorted([
             {"file": cache["path"], "bytes": cache["bytes"],
              "sha256": cache["sha256"]},
             {"file": stream["path"], "bytes": stream["bytes"],
              "sha256": stream["sha256"]}], key=lambda x: x["file"]),
         "p1_parent_files")
    cache_path = root / cache["path"]
    stream_path = root / stream["path"]
    cache_info = regular(cache_path)
    stream_info = regular(stream_path)
    need(cache_info.st_size == P1_CACHE_BYTES and cache["bytes"] ==
         P1_CACHE_BYTES and stream_info.st_size == stream["bytes"] and
         cache["bytes"] + stream["bytes"] <= limits["p1_durable_bytes"] and
         stream["bytes"] <= limits["instruction_bytes"] and
         cache["rows"] == P1_ROWS and cache["final_lf"] is False and
         cache["eof"] is True and stream["rows"] == P1_ROWS and
         stream["final_lf"] is True and stream["eof"] is True,
         "p1_headers")
    cache_hash = hashlib.sha256()
    stream_hash = hashlib.sha256()
    predecessor = b"\0" * 32
    rows = 0
    metadata: list[dict[str, Any]] = []
    live_values = ([np.empty(P1_ROWS, dtype=np.uint8) for _ in range(5)]
                   if _LIVE_SCALAR_COVECTORS is not None else None)
    with cache_path.open("rb") as cache_file, stream_path.open("rb") as stream_file:
        while True:
            line = stream_file.readline()
            if not line:
                break
            need(line.endswith(b"\n") and rows < P1_ROWS, "p1_instruction_eof")
            row = cache_file.read(P1_ROW_BYTES)
            need(len(row) == P1_ROW_BYTES and max(row, default=0) <= 80,
                 "p1_cache_row")
            stream_hash.update(line)
            cache_hash.update(row)
            value = json.loads(line[:-1].decode("ascii"))
            need(canon(value) == line, "p1_instruction_canonical")
            predecessor = bytes.fromhex(validate_instruction(value, rows, row,
                                                              predecessor))
            if live_values is not None:
                need(_LIVE_SCALAR_CHARACTER is not None and
                     _LIVE_SCALAR_COVECTORS is not None, "live_scalar_hook")
                decoded = unpack(row, P1_ROW_WIDTH).reshape(4, 36288)[_LIVE_SCALAR_CHARACTER]
                for j, covector in enumerate(_LIVE_SCALAR_COVECTORS):
                    live_values[j][rows] = dot(covector, decoded)
            segment = next(i for i in range(8)
                           if ORDER[i] <= rows < ORDER[i + 1])
            base = ORDER[segment]
            parents = []
            origin = value["origin"]
            if origin["kind"] == "actor":
                parents.append({"role": "origin_actor",
                                "node": base + int(origin["parent"]),
                                "letter": int(origin["letter"])})
            parents.extend({"role": "reduction", "node": base + int(i),
                            "coefficient": int(c)}
                           for i, c in value["reductions"])
            need(all(item["node"] < rows for item in parents),
                 "p1_direct_parent_order")
            compact = {"schema": "d972.r07.p1.compact-global-dag-node.v1",
                       "node": rows, "segment": segment,
                       "origin": origin,
                       "reductions": [[base + int(i), int(c)]
                                      for i, c in value["reductions"]],
                       "scale": int(value["scale"]),
                       "direct_parents": parents,
                       "p1_sha256": value["p1_sha256"],
                       "row_receipt": value["row_receipt"],
                       "predecessor": value["predecessor"],
                       "ancestry_sha256": value["ancestry_sha256"]}
            compact["node_descriptor_sha256"] = sha(canon(compact))
            metadata.append(compact)
            rows += 1
        need(cache_file.read(1) == b"", "p1_cache_trailing")
    need(rows == P1_ROWS and cache_hash.hexdigest() == cache["sha256"] and
         stream_hash.hexdigest() == stream["sha256"] and
         predecessor.hex() == manifest.get("ancestry_sha256") and
         stream.get("final_head") == manifest.get("ancestry_sha256"),
         "p1_stream_receipt")
    return {"root": root, "manifest": manifest, "manifest_raw": raw,
            "ancestry_sha256": predecessor.hex(), "rows": rows,
            "metadata": metadata, "cache_path": cache_path,
            "precision_one_receipts": {},
            "live_scalar_values": live_values,
            "accounting": {"instruction_lines_read": rows,
                "cache_rows_read": rows, "direct_cache_seeks": 0,
                "distinct_task554_reconstructions": 0,
                "dag_nodes_parsed": rows, "dag_nodes_emitted": 0}}


def task554_state(value: Any, index: int, limits: dict[str, int]) -> dict[str, Any]:
    need(isinstance(value, dict) and set(value) ==
         {"root", "head", "body", "files"}, "task554_state_shape")
    root_value = value["root"]
    need(isinstance(root_value, str) and Path(root_value).is_absolute(),
         "task554_state_root")
    root = Path(root_value).absolute()
    stem = "prepare" if index == -1 else "block-" + str(index)
    expected = TASK554_DIGESTS[0 if index == -1 else index + 1]
    head = value["head"]
    body = value["body"]
    need(isinstance(head, dict) and head.get("file") == stem + ".HEAD" and
         isinstance(body, dict) and body.get("file") == stem + "." + expected +
         ".json" and body.get("sha256") == expected, "task554_receipts")
    files = value["files"]
    need(isinstance(files, list) and files, "task554_files")
    loaded: dict[str, dict[str, Any]] = {}
    for record in files:
        need(isinstance(record, dict) and set(record) ==
             {"file", "bytes", "sha256"}, "task554_file_receipt")
        name = record["file"]
        need(isinstance(name, str) and Path(name).name == name and name not in loaded,
             "task554_file_name")
        digest(record["sha256"], "task554_file_digest_shape")
        need(is_int(record["bytes"]) and record["bytes"] >= 0,
             "task554_file_bytes")
        if record["bytes"] > limits["task554_durable_bytes"]:
            raise UnknownResource("UNKNOWN_RESOURCE:task554_blob:bytes")
        info = regular(root / name)
        need(info.st_size == record["bytes"], "task554_file_size")
        hasher = hashlib.sha256()
        with (root / name).open("rb") as stream:
            for chunk in iter(lambda: stream.read(1 << 20), b""):
                hasher.update(chunk)
        need(hasher.hexdigest() == record["sha256"], "task554_file_sha")
        loaded[name] = dict(record)
    need(head["file"] in loaded and body["file"] in loaded,
         "task554_head_body_membership")
    head_raw = read_receipt(root, loaded[head["file"]],
                            limits["task554_durable_bytes"],
                            "task554_head")
    body_raw = read_receipt(root, loaded[body["file"]],
                            limits["task554_durable_bytes"],
                            "task554_body")
    head_value = json.loads(head_raw.decode("ascii"))
    body_value = json.loads(body_raw.decode("ascii"))
    need(canon(head_value) == head_raw and canon(body_value) == body_raw and
         body_value.get("schema") == STATE_SCHEMA and
         body_value.get("phase") == ("prepare" if index == -1 else "block") and
         body_value.get("parent_sha256") ==
         (None if index == -1 else TASK554_DIGESTS[0]),
         "task554_state_canonical")
    need(head_value == {"body_sha256": expected,
         "parent_sha256": None if index == -1 else TASK554_DIGESTS[0],
         "schema": STATE_HEAD_SCHEMA, "stem": stem}, "task554_head_binding")
    return {"root": root, "head": head_value, "body": body_value,
            "body_sha256": expected, "files": loaded, "index": index,
            "durable_cap": limits["task554_durable_bytes"]}


def task554_body(body: dict[str, Any], index: int) -> None:
    if index == -1:
        old = body.get("old_blocks")
        origins = body.get("defect_origins")
        packets = body.get("packets")
        need(isinstance(old, list) and len(old) == 4 and
             isinstance(origins, list) and len(origins) == 8232 and
             isinstance(packets, list) and len(packets) == 4,
             "task554_prepare_roster")
        cursor = 0
        for character, block in enumerate(old):
            rank = OLD_RANKS[character]
            need(isinstance(block, dict) and block.get("character_index") == character
                 and block.get("character") == list(CHARACTERS[character]) and
                 block.get("rank") == rank, "task554_old_block")
            record = block.get("record")
            need(isinstance(record, dict) and record.get("rank") == rank and
                 record.get("character") == list(CHARACTERS[character]) and
                 record.get("attempts") == 44 + 4 * rank and
                 record.get("actor_order") == list(ACTORS) and
                 record.get("queue_exhausted") is True and
                 isinstance(record.get("seed_reductions"), list) and
                 len(record["seed_reductions"]) == 44 and
                 isinstance(record.get("actor_transitions"), list) and
                 len(record["actor_transitions"]) == rank and
                 all(isinstance(row, list) and len(row) == 4
                     for row in record["actor_transitions"]) and
                 isinstance(record.get("dag_nodes"), list) and
                 len(record["dag_nodes"]) == rank, "task554_old_record")
            for item in record["seed_reductions"]:
                expression(item, rank, "task554_seed")
            for row in record["actor_transitions"]:
                for item in row:
                    expression(item, rank, "task554_actor")
            for pivot, node in enumerate(record["dag_nodes"]):
                need(isinstance(node, dict) and node.get("pivot") == pivot and
                     is_int(node.get("lead")) and
                     0 <= node["lead"] < LOWER_ECHELON_WIDTH and
                     node.get("scale") in (1, 2), "task554_old_dag")
                expression(node.get("reductions"), rank, "task554_old_reduction",
                           pivot)
            expected_range = ORIGIN_RANGES[character]
            need(block.get("defect_origin_range") == list(expected_range) and
                 expected_range[0] == cursor, "task554_origin_range")
            for seed in range(1, 45):
                origin = origins[cursor]
                need(origin == {"id": cursor, "kind": "seed",
                     "lower_character": character, "seed": seed},
                     "task554_seed_origin")
                cursor += 1
            for pivot in range(rank):
                for letter in ACTORS:
                    origin = origins[cursor]
                    need(origin == {"id": cursor, "kind": "transition",
                         "lower_character": character, "pivot": pivot,
                         "letter": letter}, "task554_transition_origin")
                    cursor += 1
        need(cursor == len(origins), "task554_origin_eof")
        for character, packet in enumerate(packets):
            need(isinstance(packet, dict) and packet.get("character") ==
                 list(CHARACTERS[character]) and packet.get("origin_count") ==
                 len(origins) and isinstance(packet.get("blob"), dict),
                 "task554_packet")
    else:
        rank = NEW_RANKS[index]
        need(body.get("character_index") == index and body.get("character") ==
             list(CHARACTERS[index]) and body.get("origin_count") == 8232 and
             body.get("attempts") == 8232 + 4 * rank and
             body.get("actor_order") == list(ACTORS) and
             body.get("queue_exhausted") is True and body.get("rank") == rank,
             "task554_block_meta")
        reductions = body.get("origin_reductions")
        transitions = body.get("actor_transitions")
        nodes = body.get("dag_nodes")
        leads = body.get("pivot_leads")
        need(isinstance(reductions, list) and len(reductions) == 8232 and
             isinstance(transitions, list) and len(transitions) == rank and
             all(isinstance(row, list) and len(row) == 4 for row in transitions) and
             isinstance(nodes, list) and len(nodes) == rank and
             isinstance(leads, list) and len(leads) == rank and
             len(set(leads)) == rank, "task554_block_roster")
        for item in reductions:
            expression(item, rank, "task554_origin_reduction")
        for row in transitions:
            for item in row:
                expression(item, rank, "task554_block_actor")
        for pivot, node in enumerate(nodes):
            need(isinstance(node, dict) and node.get("pivot") == pivot and
                 node.get("lead") == leads[pivot] and is_int(leads[pivot]) and
                 0 <= leads[pivot] < SOURCE_BLOCK_WIDTH and
                 node.get("scale") in (1, 2), "task554_block_dag")
            expression(node.get("reductions"), rank, "task554_block_reduction",
                       pivot)
        digest_value = body.get("dag_sha256")
        digest(digest_value, "task554_block_dag_digest")
        need(digest_value == sha(canon(nodes)), "task554_block_dag_binding")


def check_task554(parent: Any, limits: dict[str, int]) -> dict[str, Any]:
    if parent is None:
        raise NotReady("NOT_READY:parent.task554")
    required = {"source_run", "source_attempt", "source_head", "prepare", "blocks"}
    need(isinstance(parent, dict) and set(parent) == required,
         "task554_parent_shape")
    need(parent["source_run"] == TASK554_RUN and
         parent["source_attempt"] == TASK554_ATTEMPT and
         parent["source_head"] == TASK554_HEAD, "task554_parent_identity")
    prepare = task554_state(parent["prepare"], -1, limits)
    task554_body(prepare["body"], -1)
    blocks_value = parent["blocks"]
    need(isinstance(blocks_value, list) and len(blocks_value) == 4,
         "task554_blocks")
    blocks = []
    for index, value in enumerate(blocks_value):
        block = task554_state(value, index, limits)
        need(block["head"]["parent_sha256"] == prepare["body_sha256"],
             "task554_block_parent")
        task554_body(block["body"], index)
        blocks.append(block)
    return {"source_run": TASK554_RUN, "source_attempt": TASK554_ATTEMPT,
            "source_head": TASK554_HEAD, "prepare": prepare, "blocks": blocks}


def task554_origin_descriptor(parent: dict[str, Any], origin_id: int
                               ) -> dict[str, Any]:
    """Independently derive one seed/transition source expression."""
    origins = parent["prepare"]["body"]["defect_origins"]
    need(is_int(origin_id) and 0 <= origin_id < len(origins),
         "origin_descriptor_id")
    origin = origins[origin_id]
    character = int(origin["lower_character"])
    record = parent["prepare"]["body"]["old_blocks"][character]["record"]
    base = ORDER[character]
    if origin["kind"] == "seed":
        source = {"kind": "seed", "seed": int(origin["seed"])}
        values = record["seed_reductions"][int(origin["seed"]) - 1]
    else:
        source = {"kind": "transition", "pivot": int(origin["pivot"]),
                  "letter": int(origin["letter"])}
        values = record["actor_transitions"][int(origin["pivot"])][
            ACTORS.index(int(origin["letter"]))]
    values = expression(values, OLD_RANKS[character], "origin_expression")
    refs = [{"node": base + int(index),
             "coefficient": int(coefficient)}
            for index, coefficient in values]
    return {"kind": "task554_origin", "id": origin_id,
            "character": list(CHARACTERS[character]),
            "lower_character": character, "source": source,
            "expression": values, "referenced_p1": refs,
            "origin_record": dict(origin),
            "source_digest": sha(canon({
                "source": source, "expression": values,
                "character": character}))}


def task554_blob_row(state: dict[str, Any], local: int,
                     receipt: dict[str, Any], width: int, rows: int,
                     reason: str) -> np.ndarray:
    """Decode one source row from the independently authenticated state."""
    need(isinstance(state, dict) and isinstance(state.get("files"), dict),
         reason + ":state")
    need(isinstance(receipt, dict) and isinstance(receipt.get("file"), str),
         reason + ":receipt")
    stored = state["files"].get(receipt["file"])
    row_bytes = width // 4
    need(width % 4 == 0 and is_int(rows) and rows > 0 and is_int(local) and
         0 <= local < rows and isinstance(stored, dict) and
         is_int(stored.get("bytes")) and stored["bytes"] == rows * row_bytes,
         reason + ":shape")
    target = Path(state["root"]) / receipt["file"]
    need(regular(target).st_size == stored["bytes"], reason + ":size")
    start = local * row_bytes
    with target.open("rb") as stream:
        stream.seek(start)
        packed = stream.read(row_bytes)
    need(len(packed) == row_bytes, reason + ":eof")
    return unpack(packed, width)


def precision_one_basis(parent: dict[str, Any], node: int) -> np.ndarray:
    """Independent replay of the 96,776-coordinate source presentation."""
    need(is_int(node) and 0 <= node < P1_ROWS, "precision_one_node")
    segment = next((i for i in range(8)
                    if ORDER[i] <= node < ORDER[i + 1]), None)
    need(segment is not None, "precision_one_segment")
    local = node - ORDER[segment]
    if segment < 4:
        state = parent["prepare"]
        body = state["body"]
        old = body["old_blocks"][segment]
        lower = task554_blob_row(state, local, old["lower_basis_blob"],
                                 LOWER_ECHELON_WIDTH, OLD_RANKS[segment],
                                 "precision_one_old_lower")
        grade = task554_blob_row(state, local, old["lifted_grade_blob"],
                                 SOURCE_TOTAL_WIDTH, OLD_RANKS[segment],
                                 "precision_one_old_grade")
        degree0 = np.zeros(SOURCE_DEGREE0_WIDTH, dtype=np.uint8)
        start = segment * SOURCE_BASE_WIDTH
        degree0[start:start + SOURCE_BASE_WIDTH] = lower[:SOURCE_BASE_WIDTH]
        auxiliary = lower[SOURCE_BASE_WIDTH:]
        need(auxiliary.size == 8, "precision_one_old_auxiliary")
        row = np.concatenate((degree0, grade, auxiliary))
    else:
        character = segment - 4
        state = parent["blocks"][character]
        body = state["body"]
        local_row = task554_blob_row(
            state, local, body["basis_blob"], SOURCE_BLOCK_WIDTH,
            NEW_RANKS[character], "precision_one_new_basis")
        degree0 = np.zeros(SOURCE_DEGREE0_WIDTH, dtype=np.uint8)
        degree1 = np.zeros(SOURCE_DEGREE1_WIDTH, dtype=np.uint8)
        start = character * SOURCE_BLOCK_WIDTH
        degree1[start:start + SOURCE_BLOCK_WIDTH] = local_row
        row = np.concatenate((degree0, degree1,
                              np.zeros(8, dtype=np.uint8)))
    need(row.size == SOURCE_PRECISION1_WIDTH and not np.any(row > 2),
         "precision_one_width")
    return row


def check_connection_eof(value: Any) -> None:
    need(isinstance(value, dict) and set(value) >=
         {"next_offer", "lower_rank", "dependent", "eof",
          "rolling_digest"}, "connection_receipt")
    need(value["next_offer"] == P1_ROWS and is_int(value["lower_rank"]) and
         0 <= value["lower_rank"] <= P1_ROWS and
         value["dependent"] == P1_ROWS - value["lower_rank"] and
         value["eof"] is True, "connection_eof")
    digest(value["rolling_digest"], "connection_digest")


def check_orbit_eof(value: Any) -> None:
    need(isinstance(value, dict) and set(value) >=
         {"character", "rank", "offers", "pairings", "fifo_eof",
          "pairing_eof", "raw_descriptor_digest"}, "orbit_receipt")
    rank = value["rank"]
    need(is_int(rank) and 0 <= rank <= 36_288 and
         value["offers"] == 1 + 4 * rank and value["pairings"] == 8_232 * rank
         and value["fifo_eof"] is True and value["pairing_eof"] is True,
         "orbit_eof")
    digest(value["raw_descriptor_digest"], "orbit_digest")


def check_caps(value: Any) -> dict[str, int]:
    required = {"manifest_bytes", "rho2_durable_bytes", "p1_durable_bytes",
                "task554_durable_bytes", "instruction_bytes", "resident_bytes"}
    need(isinstance(value, dict) and set(value) == required, "cap_keys")
    result = {}
    for key in required:
        need(is_int(value[key]) and value[key] >= 0, "cap:" + key)
        result[key] = int(value[key])
    need(result["manifest_bytes"] >= 1 and
         result["rho2_durable_bytes"] >= PHYSICAL_PACKED_BYTES +
         PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH and
         result["p1_durable_bytes"] >= P1_CACHE_BYTES + 1 and
         result["task554_durable_bytes"] >= 1 and
         result["instruction_bytes"] >= 1 and
         result["resident_bytes"] >= PHYSICAL_WIDTH + PHYSICAL_LOWER_WIDTH,
         "cap_too_small")
    return result


def check_launch(path: Path) -> dict[str, Any]:
    launch, raw = read_json(path, 16 * 1024 * 1024, "launch")
    need(launch.get("schema") == SCHEMA and set(launch) == {
        "schema", "rho2_parent", "p1_parent", "task554_parent", "caps"},
         "launch_schema")
    limits = check_caps(launch["caps"])
    for key, has_checker in (("rho2_parent", True), ("p1_parent", False)):
        parent = launch[key]
        required = {"root", "manifest", "files"}
        if has_checker:
            required.update({"checker", "acquisition"})
        need(isinstance(parent, dict) and set(parent) == required,
             "launch_parent_shape")
        need(isinstance(parent["root"], str) and
             Path(parent["root"]).is_absolute() and
             isinstance(parent["manifest"], dict), "launch_parent_receipt")
    rho2 = rho2_parent(launch["rho2_parent"], limits)
    p1 = p1_parent(launch["p1_parent"], limits)
    task554 = check_task554(launch.get("task554_parent"), limits)
    return {"launch": launch, "launch_raw": raw, "launch_sha256": sha(raw),
            "caps": limits, "rho2": rho2, "p1": p1, "task554": task554}


def validate_raw_descriptor(value: Any) -> None:
    need(isinstance(value, dict) and value.get("kind") in
         ("connection", "orbit", "physical-insertion"), "raw_descriptor_kind")
    if value["kind"] == "physical-insertion":
        need(isinstance(value.get("raw"), dict), "physical_raw_parent")
        expression(value.get("prior_S_reductions"), P1_ROWS,
                   "physical_prior_reduction")
        validate_raw_descriptor(value["raw"])
    elif value["kind"] == "connection":
        need(is_int(value.get("offer")) and 0 <= value["offer"] < P1_ROWS and
             value.get("raw_row_authority") == "forward-generated",
             "connection_descriptor")
        digest(value.get("ell_sha256"), "connection_ell_digest")
        digest(value.get("g_sha256"), "connection_g_digest")
        reductions = expression(value.get("lower_reductions", []), P1_ROWS,
                                "connection_reductions")
        recursive = value.get("recursive_u", [])
        need(isinstance(recursive, list) and len(recursive) == len(reductions),
             "connection_recursive")
        for item, pair in zip(recursive, reductions):
            need(isinstance(item, dict) and item.get("pivot") == pair[0] and
                 item.get("coefficient") == pair[1], "connection_edge")
            digest(item.get("companion_sha256"), "connection_companion")
    else:
        need(is_int(value.get("character_index")) and
             0 <= value["character_index"] < 4 and
             is_int(value.get("origin")) and 0 <= value["origin"] < 8232 and
             isinstance(value.get("actor_word"), list), "orbit_descriptor")
        need(all(is_int(letter) and letter in ACTORS
                 for letter in value["actor_word"]), "orbit_word")
        path = value.get("word_path")
        need(isinstance(path, list) and len(path) == len(value["actor_word"]),
             "orbit_word_path")
        parent: dict[str, Any] = {"kind": "defect",
                                  "origin": value["origin"]}
        for index, (step, letter) in enumerate(zip(path,
                                                   value["actor_word"])):
            child = {"parent": index, "actor": letter}
            need(step == {"id": index, "parent": parent,
                          "append": child}, "orbit_word_path_exact")
            parent = child


def validate_connection_context(value: Any) -> dict[str, Any]:
    """Require the connection offer, lift2 node, and basis node to agree."""
    need(isinstance(value, dict) and value.get("kind") == "connection",
         "connection_source_descriptor")
    lift2 = value.get("lift2")
    need(isinstance(lift2, dict), "connection_lift2_receipt")
    need(is_int(value.get("offer")) and 0 <= value["offer"] < P1_ROWS and
         is_int(lift2.get("node")) and value.get("offer") ==
         lift2.get("node"), "connection_lift2_node")
    basis = lift2.get("basis")
    need(isinstance(basis, dict) and is_int(basis.get("node")) and
         basis["node"] == lift2["node"] == value.get("offer"),
         "connection_basis_node")
    return lift2


def validate_orbit_reference_context(value: Any) -> None:
    """Require each rich orbit reference to carry its own node's basis."""
    need(isinstance(value, dict) and is_int(value.get("node")) and
         isinstance(value.get("basis"), dict) and
         is_int(value["basis"].get("node")), "orbit_p1_reference")
    need(value["basis"]["node"] == value["node"], "orbit_basis_node")


def validate_source_basis(boundary: dict[str, Any], value: Any) -> None:
    """Check a producer basis receipt against raw Task554 bytes."""
    required = {"kind", "node", "segment", "local", "origin",
                "reductions", "lead", "scale", "raw_row_sha256",
                "instruction_row_sha256", "instruction_ancestry_sha256"}
    need(isinstance(value, dict) and set(value) >= required and
         value.get("kind") == "p1_basis", "p1_basis_descriptor")
    node = value["node"]
    need(is_int(node) and 0 <= node < P1_ROWS, "p1_basis_node")
    segment = next((i for i in range(8)
                    if ORDER[i] <= node < ORDER[i + 1]), None)
    need(segment is not None and value.get("segment") == segment and
         value.get("local") == node - ORDER[segment], "p1_basis_position")
    receipt = precision_one_receipt(boundary, node)
    need(value.get("lead") == receipt["lead"],
         "p1_basis_lead")
    digest(value.get("raw_row_sha256"), "p1_basis_source_digest")
    need(value["raw_row_sha256"] == receipt["packed_sha256"],
         "p1_basis_source_replay")
    digest(value.get("instruction_row_sha256"), "p1_basis_instruction_digest")
    digest(value.get("instruction_ancestry_sha256"),
           "p1_basis_instruction_ancestry")
    p1 = boundary["p1"]
    meta = p1["metadata"][node]
    need(value.get("origin") == meta["origin"], "p1_basis_origin")
    need(value.get("reductions") == meta["reductions"],
         "p1_basis_reductions")
    need(is_int(value.get("scale")) and value["scale"] == meta["scale"],
         "p1_basis_scale")
    need(value["instruction_row_sha256"] == meta["row_receipt"]["sha256"] and
         value["instruction_ancestry_sha256"] ==
         meta["ancestry_sha256"] and
         value["raw_row_sha256"] == receipt["packed_sha256"] and
         meta["p1_sha256"] == receipt["packed_sha256"],
         "p1_basis_instruction_replay")


def precision_one_receipt(boundary: dict[str, Any], node: int) -> dict[str, Any]:
    cache = boundary["p1"]["precision_one_receipts"]
    if node not in cache:
        row = precision_one_basis(boundary["task554"], node)
        packed = pack(row)
        positions = np.flatnonzero(row)
        need(len(positions), "precision_one_zero")
        cache[node] = {"trits": SOURCE_PRECISION1_WIDTH,
                       "packed_bytes": len(packed),
                       "packed_sha256": sha(packed),
                       "lead": int(positions[0])}
        boundary["p1"]["accounting"][
            "distinct_task554_reconstructions"] += 1
    return cache[node]


def p1_instruction_row(boundary: dict[str, Any], node: int
                       ) -> tuple[dict[str, Any], bytes]:
    """Read one authenticated cache row by its fixed direct offset."""
    need(is_int(node) and 0 <= node < P1_ROWS, "lift2_instruction_node")
    p1 = boundary["p1"]
    record = p1["metadata"][node]
    with Path(p1["cache_path"]).open("rb") as cache:
        cache.seek(node * P1_ROW_BYTES)
        raw = cache.read(P1_ROW_BYTES)
    p1["accounting"]["direct_cache_seeks"] += 1
    need(len(raw) == P1_ROW_BYTES and
         sha(raw) == record["row_receipt"]["sha256"],
         "lift2_cache_direct_binding")
    return record, raw


def validate_lift2_source(record: Any, raw: bytes,
                          precision_one: np.ndarray,
                          expected_predecessor: str | None = None,
                          expected_ancestry: str | None = None
                          ) -> dict[str, Any]:
    """Independently bind one raw P1 degree-two row to its P1 instruction."""
    required = {"node", "p1_sha256", "offset", "length", "row_receipt",
                "predecessor", "ancestry_sha256"}
    need(isinstance(record, dict) and set(record) >= required,
         "lift2_instruction_record")
    node = record["node"]
    need(is_int(node) and 0 <= node < P1_ROWS and
         record["offset"] == node * P1_ROW_BYTES and
         record["length"] == P1_ROW_BYTES,
         "lift2_instruction_position")
    need(type(raw) is bytes and len(raw) == P1_ROW_BYTES,
         "lift2_degree2_width")
    receipt = record["row_receipt"]
    need(isinstance(receipt, dict) and set(receipt) ==
         {"offset", "length", "sha256"} and
         receipt["offset"] == record["offset"] and
         receipt["length"] == record["length"],
         "lift2_row_receipt")
    digest(receipt["sha256"], "lift2_row_digest")
    need(receipt["sha256"] == sha(raw), "lift2_row_binding")
    degree2 = unpack(raw, P1_ROW_WIDTH)
    one = np.asarray(precision_one, dtype=np.uint8).reshape(-1)
    need(one.size == SOURCE_PRECISION1_WIDTH and not np.any(one > 2),
         "lift2_precision1_width")
    one_packed = pack(one)
    digest(record["p1_sha256"], "lift2_p1_digest")
    need(record["p1_sha256"] == sha(one_packed),
         "lift2_precision1_binding")
    digest(record["predecessor"], "lift2_predecessor_digest")
    digest(record["ancestry_sha256"], "lift2_ancestry_digest")
    if expected_predecessor is not None:
        need(record["predecessor"] == expected_predecessor,
             "lift2_predecessor_replay")
    if expected_ancestry is not None:
        need(record["ancestry_sha256"] == expected_ancestry,
             "lift2_ancestry_replay")
    unsigned = dict(record)
    del unsigned["ancestry_sha256"]
    need(record["ancestry_sha256"] ==
         sha(bytes.fromhex(record["predecessor"]) + canon(unsigned)),
         "lift2_ancestry_binding")
    instruction = {
        "offset": int(record["offset"]),
        "length": int(record["length"]),
        "row_receipt_sha256": receipt["sha256"],
        "p1_sha256": record["p1_sha256"],
        "predecessor": record["predecessor"],
        "ancestry_sha256": record["ancestry_sha256"],
    }
    descriptor = {
        "source_degree2": {
            "trits": P1_ROW_WIDTH, "packed_bytes": P1_ROW_BYTES,
            "offset": int(record["offset"]),
            "length": int(record["length"]),
            "packed_sha256": sha(raw),
            "row_receipt_sha256": receipt["sha256"],
        },
        "source_precision1": {
            "trits": SOURCE_PRECISION1_WIDTH,
            "packed_bytes": len(one_packed),
            "packed_sha256": sha(one_packed),
            "p1_sha256": record["p1_sha256"],
        },
        "instruction": instruction,
    }
    return {"node": node, "source_degree2": {
                "row": degree2, "packed": raw,
                "trits": P1_ROW_WIDTH, "packed_bytes": P1_ROW_BYTES,
                "offset": int(record["offset"]),
                "row_receipt": dict(receipt)},
            "source_precision1": {
                "row": one, "packed": one_packed,
                "trits": SOURCE_PRECISION1_WIDTH,
                "packed_bytes": len(one_packed),
                "p1_sha256": record["p1_sha256"]},
            "instruction": instruction, "descriptor": descriptor}


def validate_live_lift2(boundary: dict[str, Any], node: int,
                        descriptor: dict[str, Any]) -> None:
    """Direct-seek the exact row and reuse one compact Task554 receipt."""
    record, raw = p1_instruction_row(boundary, node)
    one = precision_one_receipt(boundary, node)
    expected = {"descriptor": {
        "source_degree2": {"trits": P1_ROW_WIDTH,
            "packed_bytes": P1_ROW_BYTES, "offset": node * P1_ROW_BYTES,
            "length": P1_ROW_BYTES, "packed_sha256": sha(raw),
            "row_receipt_sha256": record["row_receipt"]["sha256"]},
        "source_precision1": {"trits": SOURCE_PRECISION1_WIDTH,
            "packed_bytes": one["packed_bytes"],
            "packed_sha256": one["packed_sha256"],
            "p1_sha256": record["p1_sha256"]},
        "instruction": {"offset": node * P1_ROW_BYTES,
            "length": P1_ROW_BYTES,
            "row_receipt_sha256": record["row_receipt"]["sha256"],
            "p1_sha256": record["p1_sha256"],
            "predecessor": record["predecessor"],
            "ancestry_sha256": record["ancestry_sha256"]}}}
    need(descriptor.get("source_degree2") ==
         expected["descriptor"]["source_degree2"],
         "lift2_descriptor_degree2")
    need(descriptor.get("source_precision1") ==
         expected["descriptor"]["source_precision1"],
         "lift2_descriptor_precision1")
    need(descriptor.get("instruction") == expected["descriptor"]["instruction"],
         "lift2_descriptor_instruction")
    need(descriptor.get("dag_root") == record, "lift2_compact_dag_root")


def validate_descriptor_sources(value: Any, boundary: dict[str, Any]) -> None:
    """Replay every P1 source receipt carried by one raw ancestry node."""
    need(isinstance(value, dict), "source_descriptor_object")
    if value.get("kind") == "physical-insertion":
        validate_descriptor_sources(value.get("raw"), boundary)
        return
    if value.get("kind") == "connection":
        lift2 = validate_connection_context(value)
        validate_source_basis(boundary, lift2.get("basis"))
        validate_live_lift2(boundary, lift2["node"], lift2)
        return
    if value.get("kind") == "orbit":
        validate_raw_descriptor(value)
        expected = task554_origin_descriptor(boundary["task554"],
                                             value.get("origin"))
        character_index = value.get("character_index")
        need(is_int(character_index) and 0 <= character_index < 4 and
             value.get("character") == list(CHARACTERS[character_index]),
             "orbit_character")
        need(value.get("source_expression") == expected["expression"],
             "orbit_source_expression")
        refs = value.get("referenced_p1")
        source_origin = value.get("source_origin")
        need(isinstance(refs, list) and isinstance(source_origin, dict),
             "orbit_p1_receipts")
        source_refs = source_origin.get("referenced_p1")
        need(isinstance(source_refs, list), "orbit_reference_copy")
        for ref in refs:
            validate_orbit_reference_context(ref)
        for ref in source_refs:
            validate_orbit_reference_context(ref)
        need(refs == source_refs, "orbit_reference_copy")
        actual_roster = []
        for ref in refs:
            need(isinstance(ref, dict) and is_int(ref.get("node")) and
                  ref.get("coefficient") in (1, 2), "orbit_p1_reference")
            validate_orbit_reference_context(ref)
            actual_roster.append({"node": ref["node"],
                                  "coefficient": ref["coefficient"]})
        need(actual_roster == expected["referenced_p1"],
             "orbit_referenced_p1")
        normalized_origin = dict(source_origin)
        normalized_origin["referenced_p1"] = actual_roster
        need(normalized_origin == expected, "orbit_source_origin")
        need(value.get("raw_descriptor_sha256") == sha(canon({
            "character": character_index,
            "origin": expected["id"],
            "actor_word": value["actor_word"],
            "source_expression": expected["expression"]})),
             "orbit_raw_descriptor_digest")
        for ref in refs:
            validate_source_basis(boundary, ref.get("basis"))
        return
    bad("source_descriptor_kind")


def member_coordinate_check(result: dict[str, Any], rho2: np.ndarray,
                            boundary: dict[str, Any] | None = None
                            ) -> dict[str, Any]:
    raise NotReady("NOT_READY:implementation.physical_column_generator")


def nonmember_check(result: dict[str, Any], rho2: np.ndarray) -> dict[str, Any]:
    raise NotReady("NOT_READY:implementation.physical_column_generator")


def bounded_nonmember_gate(value: dict[str, Any]) -> dict[str, Any]:
    """Complete tiny analogue of the future physical terminal gate."""
    required = {"connection", "orbits", "dual", "columns", "rho2",
                "pairings", "separator"}
    need(isinstance(value, dict) and set(value) == required,
         "bounded_nonmember_families")
    columns = value["columns"]
    need(isinstance(columns, list) and columns and
         all(isinstance(row, list) for row in columns), "bounded_columns")
    width = len(columns[0])
    need(width > 0 and all(len(row) == width for row in columns),
         "bounded_column_width")
    dual = np.asarray(value["dual"], dtype=np.uint8)
    rho = np.asarray(value["rho2"], dtype=np.uint8)
    need(dual.shape == (width,) and rho.shape == (width,) and
         not np.any(dual > 2) and not np.any(rho > 2), "bounded_dual_type")
    expected = [int(np.dot(dual.astype(np.uint16),
                           np.asarray(row, dtype=np.uint16)) % 3)
                for row in columns]
    need(value["pairings"] == expected and all(x == 0 for x in expected),
         "bounded_pairings")
    need(int(np.dot(dual.astype(np.uint16), rho.astype(np.uint16)) % 3) != 0,
         "bounded_rho_pairing")
    connection = value["connection"]
    need(connection == {"eof": True, "count": 1,
                         "columns_sha256": sha(canon(columns[:1]))},
         "bounded_connection_eof")
    orbits = value["orbits"]
    need(isinstance(orbits, list) and len(orbits) == 4,
         "bounded_orbit_families")
    for index, receipt in enumerate(orbits):
        need(receipt == {"character": index, "eof": True, "count": 1,
                         "columns_sha256": sha(canon(columns[index+1:index+2]))},
             "bounded_orbit_eof")
    separator = value["separator"]
    need(separator == {"eof": True,
                        "rolling_sha256": sha(canon({"dual": value["dual"],
                                                     "pairings": expected}))},
         "bounded_separator")
    return {"status": "NONMEMBER", "verified": False}


class CheckerConnection:
    """Small independent lower-first transducer used by live fixtures."""

    def __init__(self, width: int):
        need(width > 0, "checker_connection_width")
        self.width = width
        self.rows: dict[int, np.ndarray] = {}
        self.companions: dict[int, np.ndarray] = {}

    def step(self, ell: np.ndarray, top: np.ndarray) -> tuple[str, np.ndarray]:
        value = np.asarray(ell, dtype=np.uint8).reshape(-1).copy()
        companion = np.asarray(top, dtype=np.uint8).reshape(-1).copy()
        need(value.size == self.width and not np.any(value > 2),
             "checker_connection_ell")
        for lead in sorted(self.rows):
            coefficient = int(value[lead])
            if coefficient:
                add_mod3(value, self.rows[lead], -coefficient)
                need(lead in self.companions, "checker_connection_companion")
                add_mod3(companion, self.companions[lead], -coefficient)
        positions = np.flatnonzero(value)
        if not len(positions):
            return "dependent", companion
        lead = int(positions[0])
        scale = 1 if int(value[lead]) == 1 else 2
        if scale == 2:
            value = ((2 * value.astype(np.uint16)) % 3).astype(np.uint8)
            companion = ((2 * companion.astype(np.uint16)) % 3).astype(np.uint8)
        self.rows[lead] = value
        self.companions[lead] = companion
        return "accepted", companion


def _v9_fixture_contracts() -> dict[str, int]:
    """Exercise the v9/provenance gates without allocating production blobs."""
    v9 = RHO2_VARIANTS[-1]
    need(variant_for(v9[0], v9[1]) == v9, "fixture_v9_variant")
    checker = {"schema": v9[2], "marker": v9[3]}
    validate_rho2_checker_dialect(v9, checker)
    mixed = 0
    for legacy in RHO2_VARIANTS[:-1]:
        reject = lambda legacy=legacy: validate_rho2_checker_dialect(
            v9, {"schema": legacy[2], "marker": legacy[3]})
        try:
            reject()
        except RuntimeError as exc:
            need(str(exc) == "rho2_checker_dialect",
                 "fixture_mixed_dialect_reason")
        else:
            bad("fixture_mixed_dialect_accept")
        try:
            validate_rho2_checker_dialect(legacy, checker)
        except RuntimeError as exc:
            need(str(exc) == "rho2_checker_dialect",
                 "fixture_mixed_dialect_reason")
        else:
            bad("fixture_mixed_dialect_accept")
        mixed += 2
    need("d972.r07.canonical-p1-dag-degree2-lift.checkpoint.v8" not in
         P1_VARIANTS and
         P1_VARIANTS["d972.r07.canonical-p1-dag-degree2-lift.v8"] ==
         "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE",
         "fixture_p1_v8_candidate")
    raw = canon(ACQUISITION_FIELDS)
    with tempfile.TemporaryDirectory(prefix="d972-v7-checker-acquisition-") as temp:
        root = Path(temp)
        path = root / "acquisition.json"
        path.write_bytes(raw)
        receipt = {"file": path.name, "bytes": len(raw), "sha256": sha(raw)}
        value, retained = validate_acquisition_receipt(root, receipt, len(raw))
        need(value == ACQUISITION_FIELDS and retained == raw,
             "fixture_acquisition_accept")
        try:
            validate_acquisition_receipt(root, None, len(raw))
        except RuntimeError as exc:
            need(str(exc) == "rho2_acquisition_filename",
                 "fixture_acquisition_absent_reason")
        else:
            bad("fixture_acquisition_absent_accept")
        for key in ACQUISITION_FIELDS:
            altered = dict(ACQUISITION_FIELDS)
            old = altered[key]
            altered[key] = ((old + 1) if isinstance(old, int)
                            else ("mutated" if key != "schema"
                                  else ACQUISITION_SCHEMA + ".mutated"))
            path.write_bytes(canon(altered))
            altered_receipt = {"file": path.name,
                               "bytes": path.stat().st_size,
                               "sha256": sha(path.read_bytes())}
            try:
                validate_acquisition_receipt(root, altered_receipt,
                                             len(raw) + 128)
            except RuntimeError as exc:
                need(str(exc) == "rho2_acquisition_fields",
                     "fixture_acquisition_mutation_reason")
            else:
                bad("fixture_acquisition_mutation_accept")
        path.write_bytes(raw)
        path.write_bytes(raw[:-1] + b"!")
        bad_receipt = {"file": path.name, "bytes": len(raw),
                       "sha256": sha(path.read_bytes())}
        try:
            validate_acquisition_receipt(root, bad_receipt, len(raw))
        except RuntimeError as exc:
            need(str(exc) == "rho2_acquisition_json",
                 "fixture_acquisition_byte_reason")
        else:
            bad("fixture_acquisition_byte_accept")
    try:
        validate_v9_receipts({"files": V9_PAYLOAD_RECEIPTS}, b"{}\n",
                             {"file": "manifest.json", "bytes": 3,
                              "sha256": sha(b"{}\n")})
    except RuntimeError as exc:
        need(str(exc) == "rho2_v9_manifest_receipt",
             "fixture_manifest_mutation_reason")
    else:
        bad("fixture_manifest_mutation_accept")
    return {"mixed_dialect_rejections": mixed,
            "acquisition_mutation_rejections": len(ACQUISITION_FIELDS) + 2,
            "v9_manifest_mutation_rejections": 1}


def _bounded_v9_parent_fixture() -> bool:
    """Run the complete v9 parent validator on a tiny injected backend."""
    dense = np.asarray([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], dtype=np.uint8)
    packed = pack(dense)
    payload = {
        "rho2_packed": packed, "rho2_dense": dense.tobytes(),
        "lower_dense": bytes(4), "target_dense": bytes((2, 1, 0, 2)),
        "path_signatures": b"{}\n", "signature_buckets": b"[]\n",
        "roots": canon({"C_1": {"type": "Compose", "left": "C_<1",
                                  "right": "C_T"}}),
    }
    records = {key: {"file": RHO2_FILES[key], "bytes": len(raw),
                     "sha256": sha(raw)} for key, raw in payload.items()}
    flags = dict(RHO2_FLAGS)
    manifest_value = {"schema": RHO2_VARIANTS[-1][0],
                      "marker": RHO2_VARIANTS[-1][1],
                      "root": "Compose(C_<1,C_T)", "parent": {"fixture": True},
                      **flags,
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
                               "sparse_sha256": sha(canon([[0, 1]])),
                               "dense_sha256": sha(dense.tobytes()),
                               "packed_sha256": sha(packed),
                               "packing_roundtrip": True}}
    manifest_raw = canon(manifest_value)
    verdict_value = {"schema": RHO2_VARIANTS[-1][2],
                     "marker": RHO2_VARIANTS[-1][3],
                     "payload_manifest_sha256": sha(manifest_raw),
                     "rho2_sha256": sha(packed),
                     "lower_coordinates_checked": 4,
                     "top_coordinates_checked": 12,
                     "cross_checked": False, "verified": False}
    verdict_raw = canon(verdict_value)
    acquisition_raw = canon(ACQUISITION_FIELDS)
    saved = {name: globals()[name] for name in (
        "PHYSICAL_WIDTH", "PHYSICAL_PACKED_BYTES", "PHYSICAL_LOWER_WIDTH",
        "V9_MANIFEST_BYTES", "V9_MANIFEST_SHA256", "V9_VERDICT_BYTES",
        "V9_VERDICT_SHA256", "V9_PAYLOAD_RECEIPTS", "RHO2_FLAGS")}
    try:
        globals().update({"PHYSICAL_WIDTH": 12, "PHYSICAL_PACKED_BYTES": 3,
                          "PHYSICAL_LOWER_WIDTH": 4,
                          "V9_MANIFEST_BYTES": len(manifest_raw),
                          "V9_MANIFEST_SHA256": sha(manifest_raw),
                          "V9_VERDICT_BYTES": len(verdict_raw),
                          "V9_VERDICT_SHA256": sha(verdict_raw),
                          "V9_PAYLOAD_RECEIPTS": records,
                          "RHO2_FLAGS": flags})
        with tempfile.TemporaryDirectory(prefix="d972-v8-checker-fixture-") as temp:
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
            limits = {"manifest_bytes": 1 << 20,
                      "rho2_durable_bytes": 1 << 20,
                      "p1_durable_bytes": 1, "task554_durable_bytes": 1,
                      "instruction_bytes": 1, "resident_bytes": 16}
            result = rho2_parent(parent, limits)
            need(result["variant"][0] == RHO2_VARIANTS[-1][0] and
                 result["dense"].tobytes() == dense.tobytes(),
                 "fixture_v9_parent_result")
            return True
    finally:
        globals().update(saved)


def fixture_instruction_record(node: int, row: bytes, source_packed: bytes,
                               predecessor: bytes,
                               origin: dict[str, Any]) -> dict[str, Any]:
    """Complete canonical instruction for bounded checker fixtures only."""
    value: dict[str, Any] = {
        "node": node, "origin": dict(origin), "reductions": [], "scale": 1,
        "raw_origin_sha256": sha(b"checker-fixture-origin" +
                                 bytes((node % 251,))),
        "raw_origin_components_sha256": {
            key: sha(("checker-fixture-" + key + "-" + str(node)).encode(
                "ascii")) for key in ("p0", "p1", "p2", "aux")},
        "literal_input_sha256": None,
        "old_defect_literal_input_sha256": None,
        "parent_row_sha256": [], "packet_sha256": None,
        "packet_row_sha256": None, "reduction_parent_sha256": [],
        "p1_sha256": sha(source_packed),
        "offset": node * P1_ROW_BYTES, "length": P1_ROW_BYTES,
        "row_receipt": {"offset": node * P1_ROW_BYTES,
                        "length": P1_ROW_BYTES, "sha256": sha(row)},
        "predecessor": predecessor.hex(),
    }
    value["ancestry_sha256"] = sha(predecessor + canon(value))
    return value


def selftest() -> None:
    v9_fixture = _v9_fixture_contracts()
    v9_parent_positive = _bounded_v9_parent_fixture()
    def reject_reason(call: Any, expected: str) -> None:
        try:
            call()
        except RuntimeError as exc:
            need(str(exc) == expected, "fixture_wrong_reject:" + expected)
            return
        bad("fixture_accept:" + expected)

    row = np.asarray([2, 0, 1, 2], dtype=np.uint8)
    need(pack(row) == bytes((65,)) and np.array_equal(unpack(pack(row), 4), row),
         "fixture_coefficient_2")
    need(expression([[1, 1], [3, 2]], 4, "fixture_expression") ==
         [[1, 1], [3, 2]], "fixture_nonmonotone_expression")
    bad_expression = lambda: expression([[3, 1], [1, 2]], 4, "fixture_order")
    try:
        bad_expression()
    except RuntimeError:
        pass
    else:
        bad("fixture_nonmonotone_lead_accept")
    # Six-tag occurrence and monomial coordinates are checked independently
    # of any producer table.
    def source_coord(tag: int, component: int, monomial: int, psl: int) -> int:
        return (((tag * 2 + component) * 6 + monomial) * 504) + psl
    def physical_coord(character: int, block: int, component: int,
                       monomial: int, psl: int) -> int:
        return ((((character * 2 + block) * 2 + component) * 6 + monomial)
                * 504) + psl
    need(source_coord(1, 0, 4, 3) == 1 * 2 * 6 * 504 + 4 * 504 + 3,
         "fixture_monomial_split")
    need(physical_coord(2, 1, 1, 5, 7) < PHYSICAL_WIDTH and
         OCCURRENCES[1] == (1, 0, 2), "fixture_occurrences")
    # Sparse transpose is rebuilt from entries, and a mutation is rejected.
    entries = [(0, 1, 1), (0, 1, 2), (2, 3, 2)]
    combined = canonical_entries(entries, 4, 4)
    adjoint = derive_adjoint(combined, 4, 4)
    need(combined == [(2, 3, 2)] and adjoint == [(3, 2, 2)],
         "fixture_sparse_transpose")
    structural_transpose_check(combined, 4, 4)
    altered = [(3, 2, 1)]
    need(altered != adjoint, "fixture_transpose_mutation")
    # Dependent nonzero and zero connections are checked by the independent
    # checker transducer too.
    transducer = CheckerConnection(4)
    ell = np.asarray([0, 0, 1, 0], dtype=np.uint8)
    top = np.asarray([0, 1, 0, 0], dtype=np.uint8)
    need(transducer.step(ell, top)[0] == "accepted", "fixture_checker_accept")
    need(set(transducer.rows) == {2} and set(transducer.companions) == {2},
         "fixture_checker_nonzero_first_lead")
    status, dependent_top = transducer.step(
        ell, np.asarray([0, 0, 1, 0], dtype=np.uint8))
    need(status == "dependent" and bool(np.any(dependent_top)),
         "fixture_checker_dependent_nonzero")
    status, zero_top = transducer.step(np.zeros(4, dtype=np.uint8),
                                       np.zeros(4, dtype=np.uint8))
    need(status == "dependent" and not np.any(zero_top),
         "fixture_checker_dependent_zero")
    # A serialized tuple stays left-to-right, while ordinary forward maps are
    # applied right-to-left to compute T[t1]T[t2]v exactly.
    actor_x = canonical_entries(
        ((0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)), 4, 4)
    actor_y = canonical_entries(
        ((0, 0, 1), (1, 2, 1), (2, 1, 1), (3, 3, 1)), 4, 4)
    actor_tables = {1: actor_x, 2: actor_y}
    actor_base = np.asarray([1, 0, 0, 0], dtype=np.uint8)
    serialized_word = (1, 2)
    actor_actual = actor_word(actor_tables, actor_base, serialized_word)
    actor_expected = sparse_forward(
        actor_x, sparse_forward(actor_y, actor_base, 4, 4), 4, 4)
    actor_wrong = sparse_forward(
        actor_y, sparse_forward(actor_x, actor_base, 4, 4), 4, 4)
    need(serialized_word == (1, 2) and
         np.array_equal(actor_actual, actor_expected) and
         np.array_equal(actor_expected,
                        np.asarray([0, 1, 0, 0], dtype=np.uint8)) and
         not np.array_equal(actor_actual, actor_wrong),
         "fixture_actor_registered_side")
    need("tags(g760)[5] * tags(g760)[4]^-1" in
         ("identity", "tags(g760)[2]", "tags(g760)[2]",
          "tags(g760)[5] * tags(g760)[4]^-1", "tags(g760)[5]",
          "tags(g760)[5]"), "fixture_actor_prefix")
    raw_orbit = {"kind": "orbit", "character_index": 0, "origin": 0,
                 "actor_word": [1], "word_path": [{"id": 0,
                    "parent": {"kind": "defect", "origin": 0},
                    "append": {"parent": 0, "actor": 1}}]}
    physical = {"kind": "physical-insertion", "raw": raw_orbit,
                "prior_S_reductions": [[0, 2]]}
    validate_raw_descriptor(physical)
    actor_mutation = dict(raw_orbit)
    actor_mutation["actor_word"] = [3]
    reject_reason(lambda: validate_raw_descriptor(actor_mutation), "orbit_word")
    path_mutation = dict(raw_orbit)
    path_mutation["word_path"] = [{"id": 0,
        "parent": {"kind": "defect", "origin": 0},
        "append": {"parent": 0, "actor": 2}}]
    reject_reason(lambda: validate_raw_descriptor(path_mutation),
                  "orbit_word_path_exact")
    # The two source grades are a bounded, independently checked pair.  The
    # cache row is bound to its instruction receipt; Task554 precision one is
    # bound separately through p1_sha256.
    fixture_one = np.zeros(SOURCE_PRECISION1_WIDTH, dtype=np.uint8)
    fixture_one[0] = 1
    fixture_one_packed = pack(fixture_one)
    fixture_two = np.zeros(P1_ROW_WIDTH, dtype=np.uint8)
    fixture_two[0] = 1
    fixture_two_packed = pack(fixture_two)
    fixture_record = fixture_instruction_record(
        0, fixture_two_packed, fixture_one_packed, bytes(32),
        {"kind": "projected_seed", "seed": 1})
    need(validate_instruction(fixture_record, 0, fixture_two_packed,
                              bytes(32)) ==
         fixture_record["ancestry_sha256"],
         "fixture_first_full_instruction")
    checked_lift2 = validate_lift2_source(
        fixture_record, fixture_two_packed, fixture_one,
        "0" * 64, fixture_record["ancestry_sha256"])
    need(checked_lift2["source_degree2"]["packed"] == fixture_two_packed and
         checked_lift2["source_precision1"]["packed"] == fixture_one_packed,
         "fixture_lift2_distinct_grades")

    def reject_lift2(call: Any, reason: str) -> None:
        try:
            call()
        except (RuntimeError, ValueError):
            return
        bad(reason)

    reject_lift2(lambda: validate_lift2_source(
        fixture_record, bytes((fixture_two_packed[0] ^ 1,)) +
        fixture_two_packed[1:], fixture_one), "fixture_lift2_cache_mutation")
    second_two = fixture_two.copy()
    second_two[0] = 2
    second_packed = pack(second_two)
    second_one = fixture_one.copy()
    second_one[1] = 1
    second_one_packed = pack(second_one)
    second_predecessor = bytes.fromhex(fixture_record["ancestry_sha256"])
    second_record = fixture_instruction_record(
        1, second_packed, second_one_packed, second_predecessor,
        {"kind": "projected_seed", "seed": 2})
    need(validate_instruction(second_record, 1, second_packed,
                              second_predecessor) ==
         second_record["ancestry_sha256"],
         "fixture_second_full_instruction")
    validate_lift2_source(second_record, second_packed, second_one,
                          fixture_record["ancestry_sha256"],
                          second_record["ancestry_sha256"])
    reject_reason(lambda: validate_lift2_source(
        fixture_record, second_packed, fixture_one), "lift2_row_binding")
    reject_reason(lambda: validate_lift2_source(
        second_record, fixture_two_packed, fixture_one), "lift2_row_binding")
    offset_record = dict(fixture_record)
    offset_record["offset"] = P1_ROW_BYTES
    reject_lift2(lambda: validate_lift2_source(
        offset_record, fixture_two_packed, fixture_one),
        "fixture_lift2_offset_mutation")
    mutated_one = fixture_one.copy()
    mutated_one[1] = 1
    reject_lift2(lambda: validate_lift2_source(
        fixture_record, fixture_two_packed, mutated_one),
        "fixture_lift2_precision1_mutation")
    reject_lift2(lambda: validate_lift2_source(
        fixture_record, fixture_two_packed[:-1], fixture_one),
        "fixture_lift2_wrong_width")
    reject_lift2(lambda: validate_lift2_source(
        fixture_record, fixture_one_packed, fixture_one),
        "fixture_lift2_grade_substitution")

    # Basis semantics come from the independently parsed instruction stream,
    # not from a producer dag_root.  Exercise all three load-bearing fields.
    basis_meta = {
        "origin": dict(fixture_record["origin"]), "reductions": [],
        "scale": 1, "row_receipt": dict(fixture_record["row_receipt"]),
        "ancestry_sha256": fixture_record["ancestry_sha256"],
        "p1_sha256": fixture_record["p1_sha256"],
    }
    basis_value = {
        "kind": "p1_basis", "node": 0, "segment": 0, "local": 0,
        "origin": dict(fixture_record["origin"]), "reductions": [],
        "lead": 0, "scale": 1,
        "raw_row_sha256": sha(fixture_one_packed),
        "instruction_row_sha256": fixture_record["row_receipt"]["sha256"],
        "instruction_ancestry_sha256": fixture_record["ancestry_sha256"],
    }
    basis_meta_one = {
        "origin": dict(second_record["origin"]), "reductions": [],
        "scale": 1, "row_receipt": dict(second_record["row_receipt"]),
        "ancestry_sha256": second_record["ancestry_sha256"],
        "p1_sha256": second_record["p1_sha256"],
    }
    basis_value_one = {
        "kind": "p1_basis", "node": 1, "segment": 0, "local": 1,
        "origin": dict(second_record["origin"]), "reductions": [],
        "lead": 0, "scale": 1,
        "raw_row_sha256": sha(second_one_packed),
        "instruction_row_sha256": second_record["row_receipt"]["sha256"],
        "instruction_ancestry_sha256": second_record["ancestry_sha256"],
    }
    origin_record = {"id": 0, "kind": "seed", "lower_character": 0,
                     "seed": 1}
    task554_fixture = {"prepare": {"body": {
        "defect_origins": [origin_record],
        "old_blocks": [{"record": {"seed_reductions": [[[0, 1]]]}}],
    }}}
    semantic_boundary = {
        "p1": {"metadata": [basis_meta, basis_meta_one],
               "precision_one_receipts": {0: {
                   "trits": SOURCE_PRECISION1_WIDTH,
                   "packed_bytes": len(fixture_one_packed),
                   "packed_sha256": sha(fixture_one_packed), "lead": 0},
                   1: {
                    "trits": SOURCE_PRECISION1_WIDTH,
                    "packed_bytes": len(second_one_packed),
                    "packed_sha256": sha(second_one_packed), "lead": 0}},
               "accounting": {"distinct_task554_reconstructions": 0}},
        "task554": task554_fixture,
    }
    validate_source_basis(semantic_boundary, basis_value)
    validate_source_basis(semantic_boundary, basis_value_one)
    bad_basis_origin = dict(basis_value)
    bad_basis_origin["origin"] = {"kind": "projected_seed", "seed": 2}
    reject_reason(lambda: validate_source_basis(
        semantic_boundary, bad_basis_origin), "p1_basis_origin")
    bad_basis_reductions = dict(basis_value)
    bad_basis_reductions["reductions"] = [[0, 1]]
    reject_reason(lambda: validate_source_basis(
        semantic_boundary, bad_basis_reductions), "p1_basis_reductions")
    bad_basis_scale = dict(basis_value)
    bad_basis_scale["scale"] = 2
    reject_reason(lambda: validate_source_basis(
        semantic_boundary, bad_basis_scale), "p1_basis_scale")

    # Orbit semantics are independently regenerated from Task554, compared
    # exactly, and only then are the referenced P1 basis receipts accepted.
    expected_origin = task554_origin_descriptor(task554_fixture, 0)
    rich_refs = [{"node": ref["node"], "coefficient": ref["coefficient"],
                  "basis": dict(basis_value)}
                 for ref in expected_origin["referenced_p1"]]
    source_origin = dict(expected_origin)
    source_origin["referenced_p1"] = rich_refs
    orbit_word = [1, 2]
    orbit_path = [
        {"id": 0, "parent": {"kind": "defect", "origin": 0},
         "append": {"parent": 0, "actor": 1}},
        {"id": 1, "parent": {"parent": 0, "actor": 1},
         "append": {"parent": 1, "actor": 2}},
    ]
    orbit_value = {
        "kind": "orbit", "character": list(CHARACTERS[0]),
        "character_index": 0, "origin": 0, "actor_word": orbit_word,
        "word_path": orbit_path,
        "source_expression": expected_origin["expression"],
        "source_origin": source_origin, "referenced_p1": rich_refs,
        "raw_descriptor_sha256": sha(canon({
            "character": 0, "origin": 0, "actor_word": orbit_word,
            "source_expression": expected_origin["expression"]})),
    }
    validate_descriptor_sources(orbit_value, semantic_boundary)

    def cloned(value: Any) -> Any:
        return json.loads(json.dumps(value))

    connection0 = {"kind": "connection", "offer": 0,
                   "lift2": {"kind": "lift2", "node": 0,
                              "basis": basis_value}}
    validate_connection_context(connection0)
    foreign_connection = cloned(connection0)
    foreign_connection["lift2"]["basis"] = cloned(basis_value_one)
    reject_reason(lambda: validate_descriptor_sources(
        foreign_connection, semantic_boundary), "connection_basis_node")
    foreign_orbit = cloned(orbit_value)
    foreign_orbit["referenced_p1"][0]["basis"] = cloned(basis_value_one)
    foreign_orbit["source_origin"]["referenced_p1"][0][
        "basis"] = cloned(basis_value_one)
    reject_reason(lambda: validate_descriptor_sources(
        foreign_orbit, semantic_boundary), "orbit_basis_node")

    bad_origin_id = cloned(orbit_value)
    bad_origin_id["source_origin"]["id"] = 1
    reject_reason(lambda: validate_descriptor_sources(
        bad_origin_id, semantic_boundary), "orbit_source_origin")
    bad_origin_character = cloned(orbit_value)
    bad_origin_character["source_origin"]["character"] = list(CHARACTERS[1])
    reject_reason(lambda: validate_descriptor_sources(
        bad_origin_character, semantic_boundary), "orbit_source_origin")
    bad_character = cloned(orbit_value)
    bad_character["character"] = list(CHARACTERS[1])
    reject_reason(lambda: validate_descriptor_sources(
        bad_character, semantic_boundary), "orbit_character")
    bad_source_expression = cloned(orbit_value)
    bad_source_expression["source_expression"] = [[0, 2]]
    reject_reason(lambda: validate_descriptor_sources(
        bad_source_expression, semantic_boundary), "orbit_source_expression")
    bad_roster = cloned(orbit_value)
    bad_roster["referenced_p1"][0]["coefficient"] = 2
    bad_roster["source_origin"]["referenced_p1"][0]["coefficient"] = 2
    reject_reason(lambda: validate_descriptor_sources(
        bad_roster, semantic_boundary), "orbit_referenced_p1")
    bad_referenced_basis = cloned(orbit_value)
    bad_referenced_basis["referenced_p1"][0]["basis"]["origin"]["seed"] = 2
    bad_referenced_basis["source_origin"]["referenced_p1"][0][
        "basis"]["origin"]["seed"] = 2
    reject_reason(lambda: validate_descriptor_sources(
        bad_referenced_basis, semantic_boundary), "p1_basis_origin")

    # All terminal EOF obligations are explicit; a missing character is not
    # silently upgraded to NONMEMBER.
    incomplete = {"status": "NONMEMBER", "lambda": "x", "lambda_rho2": 1,
                  "connection_eof": True, "dual_eof": [True, True, True, False],
                  "pairing_eof": True, "separator_transcript": "x"}
    try:
        nonmember_check(incomplete, np.zeros(PHYSICAL_WIDTH, dtype=np.uint8))
    except NotReady:
        pass
    else:
        bad("fixture_incomplete_nonmember_accepted")
    connection_receipt = {"next_offer": P1_ROWS, "lower_rank": 1,
                          "dependent": P1_ROWS - 1, "eof": True,
                          "rolling_digest": "b" * 64}
    check_connection_eof(connection_receipt)
    bad_connection = dict(connection_receipt)
    bad_connection["eof"] = False
    try:
        check_connection_eof(bad_connection)
    except RuntimeError:
        pass
    else:
        bad("fixture_connection_eof_accepted")
    orbit_receipt = {"character": [0, 0], "rank": 1, "offers": 5,
                     "pairings": 8_232, "fifo_eof": True,
                     "pairing_eof": True, "raw_descriptor_digest": "c" * 64}
    check_orbit_eof(orbit_receipt)
    bad_orbit = dict(orbit_receipt)
    bad_orbit["pairing_eof"] = False
    try:
        check_orbit_eof(bad_orbit)
    except RuntimeError:
        pass
    else:
        bad("fixture_orbit_eof_accepted")
    columns = [[0, 1], [0, 2], [0, 0], [0, 0], [0, 0]]
    tiny = {"connection": {"eof": True, "count": 1,
                            "columns_sha256": sha(canon(columns[:1]))},
            "orbits": [{"character": i, "eof": True, "count": 1,
                         "columns_sha256": sha(canon(columns[i+1:i+2]))}
                        for i in range(4)],
            "dual": [1, 0], "columns": columns, "rho2": [1, 0],
            "pairings": [0, 0, 0, 0, 0],
            "separator": {"eof": True,
                "rolling_sha256": sha(canon({"dual": [1, 0],
                                              "pairings": [0, 0, 0, 0, 0]}))}}
    need(bounded_nonmember_gate(tiny)["status"] == "NONMEMBER",
         "fixture_complete_nonmember")
    for family in ("connection", "orbits", "dual", "pairings", "separator"):
        altered = dict(tiny)
        altered.pop(family)
        reject_lift2(lambda altered=altered: bounded_nonmember_gate(altered),
                     "fixture_nonmember_omission_" + family)
    altered = dict(tiny)
    altered["pairings"] = [1, 0, 0, 0, 0]
    reject_lift2(lambda: bounded_nonmember_gate(altered),
                 "fixture_nonmember_pairing_mutation")
    print(json.dumps({"selftest": "PASS", "coefficient_2": "PASS",
                      "nonmonotone_leads": "PASS", "forward_dag": "PASS",
                      "actor_word_registered_side": "PASS",
                      "actor_path_mutations_rejected": "PASS",
                      "monomial_split": "PASS",
                      "transpose_mutation": "PASS",
                      "dependent_nonzero_zero": "PASS",
                      "lead_keyed_companions": "PASS",
                      "lift2_distinct_grades": "PASS",
                      "lift2_cache_binding": "PASS",
                      "lift2_cache_row_swap": "PASS",
                      "lift2_full_instruction_rows": "PASS",
                      "lift2_offset_mutation": "PASS",
                      "lift2_precision1_mutation": "PASS",
                      "lift2_wrong_width": "PASS",
                      "lift2_grade_substitution": "PASS",
                      "contextual_connection_basis_node": "PASS",
                      "contextual_orbit_basis_node": "PASS",
                      "basis_metadata_mutations_rejected": "PASS",
                      "task554_origin_roster_replayed": "PASS",
                      "all_eof_classes": "PASS",
                      "incomplete_nonmember_rejected": "PASS",
                      "v9_tuple": "PASS",
                      "v9_mixed_dialect_rejections": v9_fixture[
                          "mixed_dialect_rejections"],
                      "v9_acquisition_mutations": v9_fixture[
                          "acquisition_mutation_rejections"],
                      "v9_manifest_mutation_rejections": v9_fixture[
                          "v9_manifest_mutation_rejections"],
                      "v9_parent_positive_path": ("PASS" if
                                                   v9_parent_positive else
                                                   "FAIL"),
                      "p1_v8_candidate": "PASS",
                      "p1_checkpoint_rejected": "PASS",
                      "verified": False}, sort_keys=True))


SCALAR_SCHEMA = "d972.r07.targeted-grade2.scalar.v9"
SCALAR_ACTORS = (1, -1, 2, -2)
SCALAR_ORIGINS = 44 + 4 * P1_ROWS
SCALAR_CHECK_CALLS = {"p1_cache_passes": 0, "p1_rows": 0,
                      "scalar_records": 0, "receipt_checks": 0}


def checker_task712_tables(root: Path, character: int) -> dict[str, Any]:
    manifest, raw = read_json(root / "manifest.json", 1 << 24, "task712_manifest")
    need(manifest.get("coordinate_order", {}).get("actors") == list(SCALAR_ACTORS),
         "checker_task712_actor_order")
    receipts = manifest.get("tables"); need(isinstance(receipts, list), "checker_task712_tables")
    wanted = {f"B_fwd_a{character}.jsonl"} | {f"T_fwd_a{character}_t{j}.jsonl" for j in range(4)}
    found: dict[Any, Any] = {}
    for record in receipts:
        if not isinstance(record, dict) or record.get("file") not in wanted: continue
        name = record["file"]; need(Path(name).name == name and record.get("map_direction") == "forward" and
             record.get("character") == character and record.get("schema") ==
             "d972.r07.grade2.forward-adjoint-maps.v3.sparse-jsonl", "checker_task712_identity")
        path = root / name; info = regular(path); data = path.read_bytes()
        need(info.st_size == record.get("bytes") and sha(data) == record.get("sha256"),
             "checker_task712_digest")
        lines = data.splitlines(); need(bool(lines), "checker_task712_jsonl")
        eof = json.loads(lines[-1]); body = b"".join(x + b"\n" for x in lines[:-1])
        need(eof == {"body_bytes": len(body), "body_sha256": sha(body), "count": len(lines)-1,
                     "eof": True}, "checker_task712_eof")
        entries = canonical_entries((json.loads(x) for x in lines[:-1]),
                                    record["source_width"], record["destination_width"])
        need(len(entries) == record["entry_count"], "checker_task712_count")
        key = record.get("actor", "B")
        found[key] = {"forward": entries, "adjoint": derive_adjoint(entries,
            record["source_width"], record["destination_width"])}
    need(set(found) == {"B", *SCALAR_ACTORS}, "checker_task712_roster")
    return {"manifest_sha256": sha(raw), "tables": found}


def scalar_raw_dual(value: Any) -> None:
    keys = {"schema", "separator_generation", "lambda_sha256", "character",
            "B_adj_table_identity", "word_node", "actor_table_identities_along_w",
            "raw_q_packed_sha256", "raw_q_packed_offset", "raw_q_packed_length",
            "raw_predecessor_sha256", "sha256"}
    need(isinstance(value, dict) and set(value) == keys and value["schema"] ==
         SCALAR_SCHEMA + ".RawDual", "scalar_raw_type")
    body = dict(value); seal = body.pop("sha256")
    need(seal == sha(canon(body)), "scalar_raw_seal")
    need(is_int(value["separator_generation"]) and is_int(value["character"]) and
         0 <= value["character"] < 4 and is_int(value["raw_q_packed_offset"]) and
         is_int(value["raw_q_packed_length"]), "scalar_raw_integer")


def checker_five_values(rows: Iterable[np.ndarray], covectors: list[np.ndarray]
                       ) -> tuple[list[np.ndarray], dict[str, Any]]:
    need(len(covectors) == 5, "checker_five_covectors")
    values = [np.empty(P1_ROWS, dtype=np.uint8) for _ in range(5)]
    rolling = b"\0" * 32; count = 0; SCALAR_CHECK_CALLS["p1_cache_passes"] += 1
    for count, row in enumerate(rows, 1):
        need(count <= P1_ROWS, "checker_cache_extra")
        row = np.asarray(row, dtype=np.uint8).reshape(-1)
        need(all(q.size == row.size for q in covectors), "checker_slice_width")
        for j, q in enumerate(covectors): values[j][count - 1] = dot(q, row)
        rolling = hashlib.sha256(rolling + pack(row)).digest()
        SCALAR_CHECK_CALLS["p1_rows"] += 1
    need(count == P1_ROWS, "checker_cache_truncated")
    return values, {"cache_eof": True, "rows": count, "rolling_sha256": rolling.hex(),
                    "value_sha256": [sha(v.tobytes()) for v in values]}


def checker_pair(direct: int, terms: Any, base: np.ndarray, sign: int = -1) -> int:
    need(sign == -1, "checker_wrong_sign")
    total = direct % 3
    for item in terms:
        need(isinstance(item, list) and len(item) == 2 and is_int(item[0]) and
             0 <= item[0] < P1_ROWS and is_int(item[1]) and item[1] in (1, 2),
             "checker_relation_term")
        total = (total + sign * item[1] * int(base[item[0]])) % 3
    return total


def replay_scalar_receipt(raw_dual: dict[str, Any], values: list[np.ndarray],
                          relations: dict[str, Any], receipt: dict[str, Any],
                          cache_manifest: str) -> None:
    scalar_raw_dual(raw_dual); SCALAR_CHECK_CALLS["receipt_checks"] += 1
    need(set(relations) == {"actor_order", "seeds", "actors", "sha256"} and
         relations.get("actor_order") == list(SCALAR_ACTORS), "checker_actor_order")
    seeds = relations.get("seeds"); actors = relations.get("actors")
    need(isinstance(seeds, list) and len(seeds) == 44 and isinstance(actors, list) and
         len(actors) == P1_ROWS, "checker_relation_eof")
    chain = b"\0" * 32; origin = 0; first: dict[str, Any] | None = None
    def consume(kind: str, descriptor: dict[str, Any], scalar: int) -> None:
        nonlocal chain, origin, first
        record = {"origin_id": origin, "origin_kind": kind, **descriptor, "scalar": scalar}
        chain = hashlib.sha256(chain + canon(record)).digest(); origin += 1
        SCALAR_CHECK_CALLS["scalar_records"] += 1
        if scalar and first is None: first = record
    for s, item in enumerate(seeds):
        consume("seed", {"seed": s}, checker_pair(item["direct"], item["terms"], values[0]))
        if first: break
    if first is None:
        for i, row in enumerate(actors):
            need(isinstance(row, list) and len(row) == 4, "checker_actor_row")
            for j, actor in enumerate(SCALAR_ACTORS):
                consume("actor", {"basis_i": i, "actor": actor},
                        checker_pair(int(values[j + 1][i]), row[j], values[0]))
                if first: break
            if first: break
    body = dict(receipt); seal = body.pop("sha256", None)
    need(seal == sha(canon(body)), "checker_receipt_seal")
    if first is None:
        need(receipt.get("schema") == SCALAR_SCHEMA + ".ScalarEOF" and origin ==
             SCALAR_ORIGINS and receipt.get("origins") == SCALAR_ORIGINS and
             receipt.get("seed_pairings") == 44 and receipt.get("actor_pairings") == 32236 and
             receipt.get("next_origin") == SCALAR_ORIGINS and
             receipt.get("coefficient_stream_eof") is True and
             receipt.get("p1_cache_pass_eof") is True and
             receipt.get("rolling_scalar_sha256") == chain.hex(), "checker_scalar_eof")
    else:
        need(receipt.get("schema") == SCALAR_SCHEMA + ".Violation" and
             all(receipt.get(k) == v for k, v in first.items()) and
             receipt.get("raw_dual_sha256") == raw_dual["sha256"] and
             receipt.get("character") == raw_dual["character"] and
             receipt.get("p1_cache_manifest_sha256") == cache_manifest and
             receipt.get("global_relation_stream_sha256") == relations["sha256"],
             "checker_violation")


def check_joined_layers(violation: dict[str, Any], materialization: Any,
                        pivot: Any, lambda_row: Any) -> None:
    if materialization is None:
        need(pivot is None, "checker_pivot_without_materialization"); return
    need(isinstance(materialization, dict) and materialization.get("schema") ==
         SCALAR_SCHEMA + ".RawMaterialization" and
         materialization.get("violation_sha256") == violation.get("sha256") and
         materialization.get("word_direction") == "nonreversed-forward" and
         materialization.get("lower_zero_count") == 96776 and
         materialization.get("source_pairing") == violation.get("scalar") ==
         materialization.get("physical_pairing") and
         materialization.get("forward_B_direction") == "forward", "checker_materialization")
    body = dict(materialization); seal = body.pop("sha256", None)
    need(seal == sha(canon(body)), "checker_materialization_seal")
    if pivot is None: return
    need(isinstance(pivot, dict) and pivot.get("schema") == SCALAR_SCHEMA + ".PhysicalPivot" and
         pivot.get("raw_materialization_sha256") == materialization["sha256"] and
         pivot.get("S_generation_before") == violation.get("separator_generation") and
         pivot.get("rank_after") == pivot.get("rank_before") + 1 and
         pivot.get("remainder_nonzero") is True and pivot.get("normalization_scale") in (1, 2) and
         pivot.get("raw_pairing") == violation.get("scalar") and
         pivot.get("remainder_pairing") == violation.get("scalar") and
         pivot.get("normalized_pairing") == (pivot.get("normalization_scale") *
                                              violation.get("scalar")) % 3,
         "checker_physical_pivot")
    need(callable(lambda_row), "checker_lambda_provider")


def scalar_checker_selftest() -> dict[str, Any]:
    q = np.array([1, 2, 0, 1], dtype=np.uint8)
    covectors = [q.copy() for _ in range(5)]
    rows = (np.array([(i+j) % 3 for j in range(4)], dtype=np.uint8) for i in range(P1_ROWS))
    values, cache = checker_five_values(rows, covectors)
    raw = {"schema": SCALAR_SCHEMA + ".RawDual", "separator_generation": 7,
        "lambda_sha256": "2" * 64, "character": 0, "B_adj_table_identity": "B_adj_a0",
        "word_node": {"kind": "root"}, "actor_table_identities_along_w": [],
        "raw_q_packed_sha256": sha(pack(q)), "raw_q_packed_offset": 0,
        "raw_q_packed_length": 1, "raw_predecessor_sha256": None}
    raw["sha256"] = sha(canon(raw))
    relations = {"actor_order": list(SCALAR_ACTORS),
        "seeds": [{"direct": int(values[0][s]), "terms": [[s, 1]]} for s in range(44)],
        "actors": [[[] for _ in SCALAR_ACTORS] for _ in range(P1_ROWS)]}
    relations["sha256"] = sha(canon(relations))
    chain = b"\0" * 32; origin = 0
    for s in range(44):
        chain = hashlib.sha256(chain + canon({"origin_id": origin, "origin_kind": "seed",
            "seed": s, "scalar": 0})).digest(); origin += 1
    for i in range(P1_ROWS):
        for j, actor in enumerate(SCALAR_ACTORS):
            scalar = int(values[j + 1][i])
            # Make the direct actor stream coefficient-for-coefficient zero.
            relations["actors"][i][j] = [[i, 1]]
            chain = hashlib.sha256(chain + canon({"origin_id": origin, "origin_kind": "actor",
                "basis_i": i, "actor": actor, "scalar": 0})).digest(); origin += 1
    relations["sha256"] = sha(canon({k:v for k,v in relations.items() if k != "sha256"}))
    eof = {"schema": SCALAR_SCHEMA + ".ScalarEOF", "raw_dual_sha256": raw["sha256"],
        "origins": SCALAR_ORIGINS, "seed_pairings": 44, "actor_pairings": 32236,
        "next_origin": SCALAR_ORIGINS, "coefficient_stream_eof": True,
        "p1_cache_pass_eof": True, "rolling_scalar_sha256": chain.hex()}
    eof["sha256"] = sha(canon(eof)); replay_scalar_receipt(raw, values, relations, eof, "1" * 64)
    rejected = 0
    mutations = []
    for name, mutate in (
        ("normalized_dual", lambda r, rel: r.update({"schema": SCALAR_SCHEMA + ".DualPivot"})),
        ("generation", lambda r, rel: r.update({"separator_generation": 8})),
        ("direction", lambda r, rel: rel.update({"table_direction": "adjoint-as-forward"})),
        ("reversed_word", lambda r, rel: r.update({"actor_table_identities_along_w": [2, 1]})),
        ("omitted_new", lambda r, rel: rel["actors"].pop()),
        ("wrong_sign", lambda r, rel: rel.update({"actor_order": [1, -1, -2, 2]})),
        ("8232", lambda r, rel: None),
    ):
        rr=json.loads(json.dumps(raw)); rel=json.loads(json.dumps(relations)); mutate(rr, rel)
        if name == "8232": bad_receipt=json.loads(json.dumps(eof)); bad_receipt["origins"]=8232
        else: bad_receipt=eof
        try: replay_scalar_receipt(rr, values, rel, bad_receipt, "1" * 64)
        except Exception: rejected += 1; mutations.append(name)
    # Truncated cache is independently rejected.
    try: checker_five_values(iter([np.zeros(4, dtype=np.uint8)]), covectors)
    except Exception: rejected += 1; mutations.append("truncated_cache")
    broken = json.loads(json.dumps(eof)); broken["rolling_scalar_sha256"] = "0" * 64
    unsigned = dict(broken); unsigned.pop("sha256"); broken["sha256"] = sha(canon(unsigned))
    try: replay_scalar_receipt(raw, values, relations, broken, "1" * 64)
    except Exception: rejected += 1; mutations.append("broken_digest_join")
    violation = {"schema": SCALAR_SCHEMA + ".Violation", "sha256": "3" * 64,
                 "scalar": 2, "separator_generation": 7}
    material = {"schema": SCALAR_SCHEMA + ".RawMaterialization", "violation_sha256": "3" * 64,
        "word_direction": "nonreversed-forward", "lower_zero_count": 96776,
        "source_pairing": 2, "physical_pairing": 2, "forward_B_direction": "forward"}
    material["sha256"] = sha(canon(material))
    pivot = {"schema": SCALAR_SCHEMA + ".PhysicalPivot", "raw_materialization_sha256": material["sha256"],
        "S_generation_before": 7, "rank_before": 1, "rank_after": 2, "remainder_nonzero": True,
        "normalization_scale": 2, "raw_pairing": 2, "remainder_pairing": 2,
        "normalized_pairing": 1}
    check_joined_layers(violation, material, pivot, lambda row: 0)
    for name, key, value in (("dependent_remainder", "remainder_nonzero", False),
                             ("unscaled_pairing", "normalized_pairing", 2)):
        changed=dict(pivot); changed[key]=value
        try: check_joined_layers(violation, material, changed, lambda row: 0)
        except Exception: rejected += 1; mutations.append(name)
    need(rejected == 11, "scalar_checker_mutations:" + str(rejected) + ":" + ",".join(mutations))
    return {"schema": SCALAR_SCHEMA + ".checker-selftest", "status": "PASS",
            "origins": SCALAR_ORIGINS, "rejections": mutations,
            "counters": dict(SCALAR_CHECK_CALLS), "cache_reopens_per_origin": 0,
            "cross_checked": False, "verified": False}


LIVE_SCHEMA = "d972.r07.targeted-grade2.scalar-live.v10"
TASK712_MANIFEST_SHA = "48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47"
TASK712_ARCHIVE_SHA = "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"


def checker_task712_envelope(value: Any, character: int) -> dict[str, Any]:
    need(isinstance(value, dict) and set(value) ==
         {"root", "run_id", "run_attempt", "artifact_id", "artifact_digest"},
         "checker_task712_envelope")
    need(value["run_id"] == 33814194630 and value["run_attempt"] == 1 and
         value["artifact_id"] == 9915928157 and value["artifact_digest"] == TASK712_ARCHIVE_SHA,
         "checker_task712_acquisition")
    root=Path(value["root"]); data=root/"r07-grade2-maps-v4"
    manifest_raw=(data/"manifest.json").read_bytes()
    need(len(manifest_raw)==24277 and sha(manifest_raw)==TASK712_MANIFEST_SHA,
         "checker_task712_manifest_pin")
    workflow_raw=(root/"r07-grade2-maps-v4-receipt.json").read_bytes()
    checker_raw=(root/"r07-grade2-maps-v4-checker.json").read_bytes()
    workflow=json.loads(workflow_raw); report=json.loads(checker_raw)
    need(canon(workflow)==workflow_raw and canon(report)==checker_raw,
         "checker_task712_canonical")
    need(workflow.get("schema")=="d972.r07.grade2.forward-adjoint-maps.v4.workflow-receipt" and
         workflow.get("run_id")==33814194630 and workflow.get("run_attempt")==1 and
         workflow.get("manifest_sha256")==TASK712_MANIFEST_SHA and
         workflow.get("commit_sha")=="5ff2c5a30b604536df12acba8801828a5a7e5fe0" and
         workflow.get("producer",{}).get("sha256")=="7d6243901ef34b5c00e56e7be517beb8775fe83aedd277b23c4ed4fb29a72b84" and
         workflow.get("checker",{}).get("sha256")=="7ba94ee884db49bbe42d11a84228a6bdf7c88a3918407928af90c71b65fe4a29",
         "checker_task712_workflow")
    need(report.get("schema")=="d972.r07.grade2.forward-adjoint-maps.v3.checker" and
         report.get("terminal")=="R07_GRADE2_FORWARD_ADJOINT_MAPS_V4_CHECKER_PASS" and
         report.get("producer_manifest_sha256")==TASK712_MANIFEST_SHA,
         "checker_task712_report")
    manifest=json.loads(manifest_raw)
    need(set(manifest.get("output_roster",[]))=={p.name for p in data.iterdir()},
         "checker_task712_roster")
    tables=checker_task712_tables(data,character); by_name={x["file"]:x for x in manifest["tables"]}
    for key,slot in [("B",None), *[(actor,j) for j,actor in enumerate(ACTORS)]]:
        name=(f"B_adj_a{character}.jsonl" if slot is None else f"T_adj_a{character}_t{slot}.jsonl")
        rec=by_name.get(name); need(isinstance(rec,dict) and rec.get("map_direction")=="adjoint",
                                   "checker_task712_adjoint_receipt")
        raw=(data/name).read_bytes(); need(len(raw)==rec["bytes"] and sha(raw)==rec["sha256"],
                                          "checker_task712_adjoint_digest")
        lines=raw.splitlines(); entries=canonical_entries((json.loads(x) for x in lines[:-1]),
                                                          rec["source_width"],rec["destination_width"])
        need(entries==tables["tables"][key]["adjoint"],"checker_task712_adjoint_transpose")
    return tables


def checker_global_relations(task554: dict[str, Any]) -> dict[str, Any]:
    prepare=task554["prepare"]["body"]; blocks=[x["body"] for x in task554["blocks"]]
    old_offsets=[]; cursor=0
    for old in prepare["old_blocks"]: old_offsets.append(cursor); cursor+=old["rank"]
    new_offsets=[]
    for block in blocks: new_offsets.append(cursor); cursor+=block["rank"]
    def norm(entries: Any) -> list[list[int]]:
        values={}
        for p,c in entries: values[p]=(values.get(p,0)+c)%3
        return [[p,values[p]] for p in sorted(values) if values[p]]
    seeds=[]
    for seed in range(44):
        entries=[]
        for character,old in enumerate(prepare["old_blocks"]):
            entries += [[old_offsets[character]+p,c] for p,c in old["record"]["seed_reductions"][seed]]
            origin=old["defect_origin_range"][0]+seed
            for target,block in enumerate(blocks):
                entries += [[new_offsets[target]+p,c] for p,c in block["origin_reductions"][origin]]
        seeds.append(norm(entries))
    actors=[]
    for character,old in enumerate(prepare["old_blocks"]):
        for pivot in range(old["rank"]):
            row=[]
            for j in range(4):
                entries=[[old_offsets[character]+p,c] for p,c in old["record"]["actor_transitions"][pivot][j]]
                origin=old["defect_origin_range"][0]+44+4*pivot+j
                for target,block in enumerate(blocks):
                    entries += [[new_offsets[target]+p,c] for p,c in block["origin_reductions"][origin]]
                row.append(norm(entries))
            actors.append(row)
    for character,block in enumerate(blocks):
        for row in block["actor_transitions"]:
            actors.append([norm([[new_offsets[character]+p,c] for p,c in expr]) for expr in row])
    need(len(actors)==P1_ROWS,"checker_live_relations")
    out={"actor_order":list(ACTORS),"seeds":seeds,"actors":actors,
         "old_offsets":old_offsets,"new_offsets":new_offsets,"eof":True}
    out["sha256"]=sha(canon(out)); return out


def checker_seed_values(q: np.ndarray, character: int) -> list[int]:
    path=ROOT/"search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py"
    spec=importlib.util.spec_from_file_location("task855_seed_eval",path)
    need(spec is not None and spec.loader is not None,"checker_seed_loader")
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    words=json.loads((ROOT/"scratchpad/a0_paper_words_v1.json").read_text(encoding="utf-8"))
    context=module.Context(words); output=[]
    for relator in words["relators"]:
        seed=module.evaluate_seed(context,tuple(int(x) for x in relator))
        projected=module.full_project(context,seed,CHARACTERS[character])
        output.append(dot(q,projected[2][character]))
    return output


def scalar_live_check(launch_path: Path, result_path: Path) -> dict[str, Any]:
    global _LIVE_SCALAR_COVECTORS, _LIVE_SCALAR_CHARACTER
    launch, _ = read_json(launch_path, 1 << 24, "scalar_live_launch")
    need(set(launch)=={"schema","base_launch","task712_parent","lambda","character","word","separator_generation","current_S_head","out"}
         and launch["schema"]==LIVE_SCHEMA, "scalar_live_launch_schema")
    tables=checker_task712_envelope(launch["task712_parent"], int(launch["character"]))
    lrec=launch["lambda"]; need(set(lrec)=={"file","bytes","sha256"}, "checker_lambda_receipt")
    lraw=read_receipt(launch_path.parent,lrec,PHYSICAL_PACKED_BYTES,"checker_lambda")
    lam=unpack(lraw,PHYSICAL_WIDTH)
    q=sparse_adjoint(tables["tables"]["B"]["forward"],lam,36288,48384)
    for actor in launch["word"]:
        need(actor in ACTORS and is_int(actor), "checker_live_word")
        q=sparse_adjoint(tables["tables"][actor]["forward"],q,36288,36288)
    children=[q]+[sparse_adjoint(tables["tables"][actor]["forward"],q,36288,36288)
                  for actor in ACTORS]
    _LIVE_SCALAR_COVECTORS=children; _LIVE_SCALAR_CHARACTER=int(launch["character"])
    try: boundary=check_launch(Path(launch["base_launch"]))
    finally: _LIVE_SCALAR_COVECTORS=None; _LIVE_SCALAR_CHARACTER=None
    envelope,_=read_json(result_path,1<<26,"scalar_result")
    need(envelope.get("schema")==LIVE_SCHEMA+".result" and envelope.get("verified") is False,
         "scalar_result_schema")
    raw=envelope.get("raw_dual"); scalar_raw_dual(raw)
    need(raw.get("separator_generation")==launch["separator_generation"] and
         raw.get("character")==launch["character"] and raw.get("lambda_sha256")==sha(lraw) and
         raw.get("raw_q_packed_sha256")==sha(pack(q)), "checker_live_raw_join")
    terminal=envelope.get("result"); need(isinstance(terminal,dict),"checker_live_terminal")
    body=dict(terminal); seal=body.pop("sha256",None); need(seal==sha(canon(body)),"checker_live_terminal_seal")
    need(terminal.get("schema") in (SCALAR_SCHEMA+".Violation",SCALAR_SCHEMA+".ScalarEOF"),
         "checker_live_terminal_kind")
    if terminal["schema"].endswith("ScalarEOF"):
        need(terminal.get("origins")==SCALAR_ORIGINS and terminal.get("next_origin")==SCALAR_ORIGINS and
             terminal.get("coefficient_stream_eof") is True and terminal.get("p1_cache_pass_eof") is True,
             "checker_live_eof")
    values=boundary["p1"].get("live_scalar_values")
    need(isinstance(values,list) and len(values)==5,"checker_live_value_pass")
    relations=checker_global_relations(boundary["task554"])
    seed_values=checker_seed_values(q,int(launch["character"]))
    scalar_rel={"actor_order":list(ACTORS),
        "seeds":[{"direct":seed_values[i],"terms":relations["seeds"][i]} for i in range(44)],
        "actors":relations["actors"],"sha256":relations["sha256"]}
    replay_scalar_receipt(raw,values,scalar_rel,terminal,boundary["p1"]["manifest_raw"] and
                          sha(boundary["p1"]["manifest_raw"]))
    return {"schema":LIVE_SCHEMA+".checker","status":"PASS","task712_manifest":tables["manifest_sha256"],
            "p1_manifest":boundary["p1"]["manifest_sha256"],"verified":False,"cross_checked":False}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--selftest", action="store_true")
    group.add_argument("--check", action="store_true")
    group.add_argument("--task712-smoke", type=Path, metavar="DIR")
    group.add_argument("--scalar-check", type=Path, metavar="LAUNCH")
    parser.add_argument("--launch-manifest", type=Path)
    parser.add_argument("--result", type=Path)
    args = parser.parse_args(argv)
    boundary: dict[str, Any] | None = None
    try:
        if args.selftest:
            need(args.launch_manifest is None and args.result is None,
                 "selftest_arguments")
            selftest()
            print(json.dumps(scalar_checker_selftest(), sort_keys=True))
            return 0
        if args.task712_smoke is not None:
            need(args.launch_manifest is None and args.result is None, "task712_smoke_arguments")
            tables = checker_task712_envelope({"root":str(args.task712_smoke),"run_id":33814194630,
                "run_attempt":1,"artifact_id":9915928157,"artifact_digest":TASK712_ARCHIVE_SHA},0)
            print(json.dumps({"status": "PASS", "manifest_sha256": tables["manifest_sha256"],
                              "used_tables": len(tables["tables"]), "verified": False}, sort_keys=True))
            return 0
        if args.scalar_check is not None:
            need(args.launch_manifest is None and args.result is not None, "scalar_check_arguments")
            print(json.dumps(scalar_live_check(args.scalar_check,args.result),sort_keys=True)); return 0
        need(args.launch_manifest is not None, "check_launch_argument")
        boundary = check_launch(args.launch_manifest)
        need(args.result is not None, "NOT_READY:result_receipt")
        result, _ = read_json(args.result,
                              boundary["caps"]["manifest_bytes"], "result")
        if result.get("status") == "MEMBER":
            checked = member_coordinate_check(result, boundary["rho2"]["dense"],
                                              boundary)
        elif result.get("status") == "NONMEMBER":
            checked = nonmember_check(result, boundary["rho2"]["dense"])
        else:
            bad("result_terminal")
        print(json.dumps(checked, sort_keys=True))
        return 0
    except NotReady as exc:
        report = {"status": "NOT_READY", "error": str(exc),
                  "verified": False}
        if boundary is not None:
            report["accounting"] = boundary["p1"]["accounting"]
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

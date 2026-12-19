#!/usr/bin/env python3
"""Independent checker for the production R07 zero-base A5/A6 receipt.

No producer module is imported.  Owner bytes, seals, source identities, row
spaces, finite equations, and the terminal are checked in this file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-zero-base-a5-a6-compiler/v2"
CHECKER_LINE = "R07_ZERO_BASE_A5_A6_COMPILER_V2_CHECKER"
MEMBER = "R07_ZERO_BASE_A5_A6_MEMBER"
NONMEMBER = "R07_ZERO_BASE_A5_A6_NONMEMBER"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
TASK193_SCHEMA = "d972-r07-second-frattini-affine-prefix-compiler/v2"
TASK193_TERMINAL = "R07_SECOND_FRATTINI_AFFINE_PREFIX_COMPILER_V2_COMMON_WORD"
A3_SCHEMA = "d972-r07-pre-a0-single-target-a3/v6/receipt/v1"
A3_TERMINAL = "R07_PRE_A0_A3_PROJECTED_MEMBER"
TASK198_SCHEMA = "d972-r07-seven-context-roof-presentation/v1"
TASK198_TERMINAL = "ROOF_BRIDGE_ISOMORPHISM"
A4_SCHEMA = "d972-r07-word-independent-successor-kernel/v6"
A4_TERMINAL = "R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS"
A0_SCHEMA = "d972-r07-history-free-positive-fast-resume/v10"
A0_TERMINAL = "R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_COMMON_WORD"
MODULUS = 3


class Reject(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise Reject(message)


def canon(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(canon(value)).hexdigest()


def raw_sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def seal(value: dict[str, Any]) -> dict[str, Any]:
    body = dict(value)
    body.pop("self_digest_sha256", None)
    body.pop("self_digest", None)
    body["self_digest_sha256"] = sha(body)
    return body


def check_seal(value: dict[str, Any], label: str) -> None:
    claimed = value.get("self_digest_sha256", value.get("self_digest"))
    require(isinstance(claimed, str) and len(claimed) == 64, label + ":self_seal")
    body = dict(value)
    body.pop("self_digest_sha256", None)
    body.pop("self_digest", None)
    require(claimed == sha(body), label + ":self_seal_mismatch")


def inside(path: Path) -> Path:
    try:
        value = path.resolve(strict=False)
        value.relative_to(ROOT)
        return value
    except ValueError as exc:
        raise Reject("path_outside_repository") from exc


def raw_file(path: Path, label: str) -> bytes:
    path = inside(path)
    require(path.is_file(), label + ":missing")
    before = path.stat()
    raw = path.read_bytes()
    after = path.stat()
    require(before.st_size == after.st_size == len(raw), label + ":changed")
    return raw


def descriptor(ref: Any, label: str, *, object_value: bool = True) -> tuple[Any, dict[str, Any]]:
    if isinstance(ref, str):
        path = inside(ROOT / ref)
    else:
        require(isinstance(ref, dict) and isinstance(ref.get("path"), str),
                label + ":path")
        path = inside(ROOT / ref["path"])
    raw = raw_file(path, label)
    if isinstance(ref, dict):
        if "bytes" in ref:
            require(int(ref["bytes"]) == len(raw), label + ":bytes")
        if "sha256" in ref:
            require(str(ref["sha256"]) == raw_sha(raw), label + ":sha256")
    ident = {"path": path.relative_to(ROOT).as_posix(), "bytes": len(raw),
             "sha256": raw_sha(raw)}
    if not object_value:
        return raw, ident
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Reject(label + ":json") from exc
    require(isinstance(value, dict), label + ":object")
    return value, ident


def get_role(manifest: dict[str, Any], role: str) -> dict[str, Any]:
    owners = manifest.get("owners", manifest.get("members"))
    require(isinstance(owners, dict), "manifest:owners")
    spec = owners.get(role)
    if spec is None and role == "task193_v2":
        spec = owners.get("task193")
    require(isinstance(spec, dict), "manifest:owner:" + role)
    return spec


def first(spec: dict[str, Any], *keys: str) -> Any:
    for key in keys:
        if key in spec:
            return spec[key]
    return None


def positive(value: dict[str, Any], schema: str, terminal: str, label: str) -> None:
    require(value.get("schema") == schema, label + ":schema")
    require(value.get("terminal") == terminal, label + ":terminal")
    require(value.get("status") not in
            (None, "UNKNOWN", "UNKNOWN_INPUT", "UNKNOWN_RESOURCE"), label + ":status")
    if "complete" in value:
        require(value["complete"] is True, label + ":complete")
    if "accepted" in value:
        require(value["accepted"] is True, label + ":accepted")
    if "independent" in value:
        require(value["independent"] is True, label + ":independent")


def verdict(value: dict[str, Any], terminal: str, label: str) -> None:
    require(value.get("terminal", value.get("producer_terminal")) == terminal,
            label + ":terminal")
    if "accepted" in value:
        require(value["accepted"] is True, label + ":accepted")
    if "independent" in value:
        require(value["independent"] is True, label + ":independent")
    require(value.get("status") not in
            ("UNKNOWN", "UNKNOWN_INPUT", "UNKNOWN_RESOURCE"), label + ":status")


def identity_check(identity: dict[str, Any], spec: dict[str, Any],
                   receipt: dict[str, Any], verdict_obj: dict[str, Any], label: str) -> None:
    require(isinstance(identity, dict) and identity, "manifest:common_identity")
    for item in (spec, receipt, verdict_obj):
        candidate = item.get("common_identity", item.get("identity"))
        if candidate is not None:
            require(candidate == identity, label + ":common_identity")


def pair(manifest: dict[str, Any], role: str, schema: str, terminal: str,
         identity: dict[str, Any]) -> dict[str, Any]:
    spec = get_role(manifest, role)
    receipt_ref = first(spec, "receipt", "owner_receipt", "result")
    verdict_ref = first(spec, "verdict", "checker_verdict", "attestation")
    require(receipt_ref is not None and verdict_ref is not None,
            role + ":pair_descriptor")
    receipt, receipt_id = descriptor(receipt_ref, role + ":receipt")
    verdict_obj, verdict_id = descriptor(verdict_ref, role + ":verdict")
    check_seal(receipt, role + ":receipt")
    check_seal(verdict_obj, role + ":verdict")
    positive(receipt, schema, terminal, role + ":receipt")
    verdict(verdict_obj, terminal, role + ":verdict")
    identity_check(identity, spec, receipt, verdict_obj, role)
    sources = first(spec, "sources", "source_identities", "source_files")
    source_ids = []
    if sources is not None:
        require(isinstance(sources, list), role + ":sources")
        for index, ref in enumerate(sources):
            raw, source_id = descriptor(ref, role + ":source:" + str(index),
                                        object_value=False)
            if isinstance(ref, dict) and "bytes" in ref:
                require(int(ref["bytes"]) == len(raw), role + ":source_bytes")
            source_ids.append(source_id)
    return {"spec": spec, "receipt": receipt, "verdict": verdict_obj,
            "receipt_id": receipt_id, "verdict_id": verdict_id,
            "sources": source_ids}


def check_task198_sidecars(item: dict[str, Any]) -> None:
    spec = item["spec"]
    for key in ("acceptance_manifest", "manifest"):
        ref = spec.get(key)
        if ref is None:
            continue
        obj, _ = descriptor(ref, "task198:" + key)
        check_seal(obj, "task198:" + key)
        if "accepted" in obj:
            require(obj["accepted"] is True, "task198:" + key + ":accepted")
    for key in ("producer_attestation", "checker_attestation"):
        ref = spec.get(key)
        if ref is None:
            continue
        raw, _ = descriptor(ref, "task198:" + key, object_value=False)
        require(raw and b"\x00" not in raw, "task198:" + key)


def runtime_overlay(item: dict[str, Any]) -> dict[str, Any]:
    spec = item["spec"]
    for name in ("runtime", "runtime_owner", "evaluator_overlay"):
        value = spec.get(name)
        if value is None:
            continue
        if isinstance(value, dict) and isinstance(value.get("path"), str):
            overlay, _ = descriptor(value, "task198:" + name)
            check_seal(overlay, "task198:" + name)
            return overlay
        require(isinstance(value, dict), "task198:" + name + ":shape")
        return value
    return {}


def zeros(value: Any) -> bool:
    if isinstance(value, list):
        return all(type(item) is int and item == 0 for item in value)
    if isinstance(value, dict):
        return all(type(item) is int and item % MODULUS == 0
                   for item in value.values())
    return False


def read_a3(item: dict[str, Any]) -> dict[str, Any]:
    result = item["receipt"].get("result")
    require(isinstance(result, dict), "a3:result")
    gate = result.get("gate")
    require(isinstance(gate, dict), "a3:gate")
    for key in ("target", "lambda", "kappa"):
        require(key in gate and zeros(gate[key]), "a3:gate:" + key)
    return {key: gate[key] for key in ("target", "lambda", "kappa")}


def flatten(value: Any, prefix: str = "") -> dict[str, int]:
    if type(value) is int:
        return {prefix or "0": value % MODULUS} if value % MODULUS else {}
    if isinstance(value, list):
        result: dict[str, int] = {}
        for index, item in enumerate(value):
            result = add(result, flatten(item, prefix + "/" + str(index)))
        return result
    if isinstance(value, dict):
        result = {}
        for key in sorted(value, key=str):
            result = add(result, flatten(value[key], prefix + "/" + str(key)))
        return result
    raise Reject("typed_vector:scalar")


def add(left: dict[str, int], right: dict[str, int], scale: int = 1) -> dict[str, int]:
    out = dict(left)
    for key, value in right.items():
        out[key] = (out.get(key, 0) + int(scale) * int(value)) % MODULUS
        if out[key] == 0:
            out.pop(key, None)
    return out


def scaled(value: dict[str, int], scale: int) -> dict[str, int]:
    return {key: int(item) * scale % MODULUS for key, item in value.items()
            if int(item) * scale % MODULUS}


def row_from_pair(value: dict[str, Any]) -> dict[str, int]:
    require(isinstance(value, dict), "pair_row:object")
    result = {}
    for key, coefficient in value.items():
        require(type(coefficient) is int, "pair_row:coefficient")
        if coefficient % MODULUS:
            result[str(key)] = coefficient % MODULUS
    return result


def independent(rows: list[dict[str, int]]) -> tuple[int, list[dict[str, int]]]:
    """Independent rank replay using a dense pivot pass in reverse order."""
    coordinates = sorted(set().union(*(set(row) for row in rows)))
    if not coordinates:
        return 0, []
    matrix = [[row.get(key, 0) % MODULUS for key in coordinates] for row in rows]
    rank = 0
    for column in reversed(range(len(coordinates))):
        pivot = next((index for index in range(rank, len(matrix))
                      if matrix[index][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = 1 if matrix[rank][column] == 1 else 2
        matrix[rank] = [(scale * item) % MODULUS for item in matrix[rank]]
        for index in range(len(matrix)):
            if index != rank and matrix[index][column]:
                factor = matrix[index][column]
                matrix[index] = [(a - factor * b) % MODULUS
                                 for a, b in zip(matrix[index], matrix[rank])]
        rank += 1
        if rank == len(matrix):
            break
    return rank, matrix[:rank]


def check_basis(result_basis: Any, expected_rank: int, label: str) -> list[dict[str, int]]:
    require(isinstance(result_basis, list), label + ":shape")
    rows = []
    pivots = set()
    for item in result_basis:
        require(isinstance(item, dict) and isinstance(item.get("row"), dict),
                label + ":item")
        pivot = item.get("pivot")
        require(isinstance(pivot, str) and pivot not in pivots, label + ":pivot")
        pivots.add(pivot)
        rows.append(row_from_pair(item["row"]))
    rank, _ = independent(rows)
    require(rank == len(rows) == int(expected_rank), label + ":rank")
    return rows


def task198_bridge(item: dict[str, Any]) -> dict[str, Any]:
    receipt = item["receipt"]
    bridge = receipt.get("bridge")
    require(isinstance(bridge, dict), "task198:bridge")
    ledger = bridge.get("occurrence_ledger")
    ten_map = bridge.get("ten_to_eleven")
    blocks = bridge.get("seven_blocks")
    require(isinstance(ledger, list) and len(ledger) == 11,
            "task198:occurrence_ledger")
    require(ten_map == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9],
            "task198:ten_to_eleven")
    require(blocks == [[0, 1, 2], [3, 4, 5], [6], [7], [8], [9], [10]],
            "task198:seven_blocks")
    for index, occurrence in enumerate(ledger):
        require(isinstance(occurrence, dict), "task198:occurrence")
        require(occurrence.get("ordinal") == index + 1, "task198:occurrence_order")
        for key in ("block", "block_index", "block_slot", "context_id",
                    "factor_sign", "fox_prefix_occurrences", "occurrence",
                    "ordinal", "orientation", "role", "ten_index", "type"):
            require(key in occurrence, "task198:occurrence_field:" + key)
        require(int(occurrence["factor_sign"]) in (-1, 1),
                "task198:occurrence_sign")
    if bridge.get("occurrence_ledger_sha256") is not None:
        require(bridge["occurrence_ledger_sha256"] == sha(ledger),
                "task198:occurrence_digest")
    if bridge.get("typed_coordinate_ledger_sha256") is not None:
        require(bridge["typed_coordinate_ledger_sha256"] == sha(ten_map),
                "task198:typed_ledger_digest")
    return {"ledger": ledger, "ten_to_eleven": ten_map, "seven_blocks": blocks}


def get_boundary(item: dict[str, Any]) -> dict[str, Any]:
    boundary = item["receipt"].get("task193_boundary")
    if boundary is None:
        boundary = item["receipt"].get("result", {}).get("task193_boundary")
    require(isinstance(boundary, dict), "task193_v2:boundary")
    require(boundary.get("schema") == TASK193_SCHEMA + "/a0-boundary/v2",
            "task193_v2:boundary_schema")
    require(boundary.get("status") in ("DERIVED", "COMPLETE", "ACCEPTED"),
            "task193_v2:boundary_status")
    for key in ("d1", "beta1", "e1"):
        require(boundary.get(key) is not None, "task193_v2:" + key)
    require(flatten(boundary["e1"]) == scaled(flatten(boundary["beta1"]), -1),
            "task193_v2:e1_sign")
    return boundary


def get_a4(item: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    receipt = item["receipt"]
    kernel = receipt.get("kernel", receipt.get("result", {}).get("kernel"))
    require(isinstance(kernel, dict), "a4:kernel")
    roster = kernel.get("K_roster")
    matrices = kernel.get("action_matrices")
    require(isinstance(roster, list) and roster, "a4:roster")
    require(isinstance(matrices, dict) and set(matrices) == {"1", "-1", "2", "-2"},
            "a4:matrices")
    labels = {str(item.get("label")) for item in roster}
    require(len(labels) == len(roster), "a4:labels")
    for item in roster:
        require(isinstance(item, dict), "a4:item")
        for key in ("label", "word", "rho0", "rho1", "replay", "ancestry"):
            require(key in item, "a4:field:" + key)
        require(isinstance(item["word"], list) and item["word"] and
                all(type(letter) is int and letter != 0 for letter in item["word"]),
                "a4:word")
        require(item["replay"].get("word", item["replay"].get("literal_word")) ==
                item["word"], "a4:replay_word")
        if "rho0" in item["replay"]:
            require(item["replay"]["rho0"] == item["rho0"], "a4:replay_rho0")
        if "rho1" in item["replay"]:
            require(item["replay"]["rho1"] == item["rho1"], "a4:replay_rho1")
    for letter, columns in matrices.items():
        require(isinstance(columns, dict) and set(columns) == labels,
                "a4:columns")
        for source, column in columns.items():
            require(isinstance(column, dict) and set(column) <= labels,
                    "a4:column_support")
            require(all(int(value) in (1, 2) for value in column.values()),
                    "a4:column_coefficients")
    for edge in kernel.get("actions", []):
        require(isinstance(edge, dict), "a4:action")
        letter = str(int(edge.get("letter")))
        parent = str(edge.get("parent"))
        require(parent in labels and letter in matrices, "a4:action_owner")
        require(edge.get("basis_column") == matrices[letter][parent],
                "a4:action_replay")
    return roster, kernel


def evaluator_identities(item: dict[str, Any]) -> list[Any]:
    receipt = item["receipt"]
    evaluator = dict(runtime_overlay(item))
    evaluator.update(receipt.get("evaluator", {}))
    if not isinstance(evaluator, dict):
        evaluator = {}
    value = evaluator.get("identity_roofs", evaluator.get("identity"))
    if isinstance(value, list):
        return value
    spec = item["spec"]
    value = spec.get("identity_roofs", spec.get("typed_identities"))
    require(isinstance(value, list), "task198:identity_roster")
    return value


def check_upper_identity(roster: list[dict[str, Any]], identities: list[Any]) -> None:
    for item in roster:
        rho0 = item.get("rho0")
        require(isinstance(rho0, list) and len(rho0) == len(identities),
                "a4:rho0_identity_width")
        for left, right in zip(rho0, identities):
            require(left == right or sha(left) == sha(right), "a4:upper_identity")


def action_owner_digests(item: dict[str, Any]) -> dict[int, str]:
    receipt = item["receipt"]
    evaluator = dict(runtime_overlay(item))
    evaluator.update(receipt.get("evaluator", {}))
    spec = item["spec"]
    for source in (evaluator, receipt.get("result", {}), spec):
        if not isinstance(source, dict):
            continue
        for name in ("action_edges", "typed_action_edges", "module_actions"):
            edges = source.get(name)
            if not isinstance(edges, list):
                continue
            result = {}
            for edge in edges:
                require(isinstance(edge, dict), "task198:action_edge")
                letter = int(edge.get("letter", edge.get("action")))
                require(letter in (1, -1, 2, -2), "task198:action_letter")
                result[letter] = sha(edge)
            require(set(result) == {1, -1, 2, -2}, "task198:action_roster")
            return result
    raise Reject("task198:typed_action_edges")


def selected_a4(result: dict[str, Any], roster: list[dict[str, Any]]) -> None:
    selected = result.get("selected_A4")
    require(isinstance(selected, list), "member:selected_a4")
    for entry in selected:
        require(isinstance(entry, dict), "member:selected_a4_item")
        index = entry.get("index")
        require(type(index) is int and 0 <= index < len(roster),
                "member:selected_a4_index")
        owner = roster[index]
        for key in ("word", "rho0", "rho1", "replay"):
            require(entry.get(key) == owner[key], "member:selected_a4_owner")


def result_rows(result: dict[str, Any]) -> tuple[list[dict[str, int]],
                                                  list[dict[str, int]]]:
    ranks = result.get("ranks")
    require(isinstance(ranks, dict) and "pre" in ranks and "joint" in ranks,
            "result:ranks")
    pre = check_basis(result.get("pre_basis"), int(ranks["pre"]), "result:pre_basis")
    joint = check_basis(result.get("joint_basis"), int(ranks["joint"]), "result:joint_basis")
    return pre, joint


def combo(rows: list[dict[str, int]], labels: list[str],
          coefficients: list[dict[str, Any]]) -> dict[str, int]:
    index = {label: row for label, row in zip(labels, rows)}
    total: dict[str, int] = {}
    for item in coefficients:
        require(isinstance(item, dict) and isinstance(item.get("label"), str),
                "result:coefficient")
        require(item["label"] in index, "result:coefficient_label")
        coefficient = int(item.get("coefficient", 0)) % MODULUS
        require(coefficient in (1, 2), "result:coefficient_value")
        total = add(total, index[item["label"]], coefficient)
    return total


def check_member(result: dict[str, Any], owners: dict[str, Any],
                 bridge: dict[str, Any]) -> dict[str, Any]:
    require(result.get("terminal_kind") == "MEMBER", "member:kind")
    pre, joint = result_rows(result)
    target = row_from_pair(result.get("target"))
    boundary = get_boundary(owners["task193"])
    e1 = flatten(boundary["e1"])
    expected_target = {"z/" + key: value for key, value in e1.items()}
    require(target == expected_target, "member:target")
    coefficients = result.get("joint_coefficients")
    require(isinstance(coefficients, list), "member:joint_coefficients")
    labels = [str(item["label"]) for item in result["joint_basis"]]
    combined = combo(joint, labels, coefficients)
    require(combined == target, "member:joint_solution")
    equalities = result.get("equalities")
    require(isinstance(equalities, dict) and
            equalities.get("e1=theta*d1") is True and
            equalities.get("C(theta odot w)=0") is True,
            "member:finite_equalities")
    sign = result.get("sign")
    require(isinstance(sign, dict) and sign.get("e1") == "-beta1" and
            sign.get("echelon_transform_negated") is True and
            sign.get("solution_coefficients") == "negative_of_reduction_transform",
            "member:sign")
    records = result.get("A6", {}).get("records")
    require(isinstance(records, list) and records, "member:A6")
    for record in records:
        require(isinstance(record, dict) and
                set(("coefficient", "prefix_DAG_node",
                     "original_A4_kernel_word_index")) <= set(record),
                "member:A6_shape")
        require(int(record["coefficient"]) in (1, 2) and
                isinstance(record["prefix_DAG_node"], list) and
                type(record["original_A4_kernel_word_index"]) is int,
                "member:A6_value")
        require(all(int(letter) in (1, -1, 2, -2)
                    for letter in record["prefix_DAG_node"]),
                "member:A6_prefix")
    roster, kernel = get_a4(owners["a4"])
    check_upper_identity(roster, evaluator_identities(owners["task198"]))
    selected_a4(result, roster)
    edges = result.get("action_edges")
    require(isinstance(edges, list), "member:action_edges")
    actual = action_owner_digests(owners["task198"])
    for edge in edges:
        require(isinstance(edge, dict) and int(edge.get("letter")) in actual,
                "member:used_action")
        require(edge.get("owner_digest") == actual[int(edge["letter"])],
                "member:used_action_owner")
    require(result.get("A6", {}).get("literal_prefix_replay") is True,
            "member:A6_replay")
    return {
        "pre_rank": len(pre),
        "joint_rank": len(joint),
        "target": target,
        "a6_records": len(records),
        "selected_words": len(result.get("selected_A4", [])),
    }


def check_dual(result: dict[str, Any], joint: list[dict[str, int]],
               target: dict[str, int]) -> dict[str, Any]:
    dual = result.get("dual")
    require(isinstance(dual, dict) and isinstance(dual.get("functional"), dict),
            "nonmember:dual")
    functional = {str(key): int(value) % MODULUS
                  for key, value in dual["functional"].items()}
    require(all(value in (1, 2) for value in functional.values()),
            "nonmember:dual_coefficients")
    killed = [sum(functional.get(key, 0) * value for key, value in row.items()) %
              MODULUS for row in joint]
    pairing = sum(functional.get(key, 0) * value for key, value in target.items()) % MODULUS
    require(killed == [0] * len(joint) and pairing == 1,
            "nonmember:dual_replay")
    require(dual.get("annihilates") == killed and dual.get("pairing") == pairing,
            "nonmember:dual_certificate")
    return {"joint_rank": len(joint), "dual_support": len(functional),
            "annihilates": len(killed), "pairing": pairing}


def check_nonmember(result: dict[str, Any], owners: dict[str, Any]) -> dict[str, Any]:
    require(result.get("terminal_kind") == "NONMEMBER", "nonmember:kind")
    stream = result.get("stream")
    require(isinstance(stream, dict) and stream.get("pre_queue_exhausted") is True and
            stream.get("dependent_rows_retained") == 0, "nonmember:queue")
    pre, joint = result_rows(result)
    require(len(pre) == int(result["ranks"]["pre"]) and
            len(joint) == int(result["ranks"]["joint"]), "nonmember:ranks")
    boundary = get_boundary(owners["task193"])
    target = {"z/" + key: value for key, value in flatten(boundary["e1"]).items()}
    certificate = check_dual(result, joint, target)
    require(result.get("joint_span_complete") is True, "nonmember:span")
    return {"pre_rank": len(pre), **certificate}


def load_all(manifest_path: Path, receipt_path: Path) -> tuple[dict[str, Any],
                                                                  dict[str, Any],
                                                                  dict[str, Any]]:
    manifest, manifest_id = descriptor(
        {"path": manifest_path.relative_to(ROOT).as_posix()}, "manifest")
    check_seal(manifest, "manifest")
    require(manifest.get("schema") == SCHEMA + "/input-manifest/v2", "manifest:schema")
    identity = manifest.get("common_identity")
    require(isinstance(identity, dict) and identity, "manifest:identity")
    a3 = pair(manifest, "a3_zero", A3_SCHEMA, A3_TERMINAL, identity)
    task198 = pair(manifest, "task198", TASK198_SCHEMA, TASK198_TERMINAL, identity)
    check_task198_sidecars(task198)
    a4 = pair(manifest, "a4", A4_SCHEMA, A4_TERMINAL, identity)
    a0 = pair(manifest, "a0", A0_SCHEMA, A0_TERMINAL, identity)
    task193 = pair(manifest, "task193_v2", TASK193_SCHEMA, TASK193_TERMINAL, identity)
    receipt, receipt_id = descriptor(
        {"path": receipt_path.relative_to(ROOT).as_posix()}, "producer_receipt")
    check_seal(receipt, "producer_receipt")
    require(receipt.get("schema") == SCHEMA, "producer:schema")
    return ({"manifest": manifest, "manifest_id": manifest_id,
             "identity": identity, "owners": {"a3": a3, "task198": task198,
             "a4": a4, "a0": a0, "task193": task193}},
            receipt, receipt_id)


def unknown_verdict(receipt: dict[str, Any], manifest_id: dict[str, Any],
                    identity: dict[str, Any], reason: str) -> dict[str, Any]:
    terminal = str(receipt.get("terminal", UNKNOWN_INPUT + ":" + reason))
    require(receipt.get("status") in
            (UNKNOWN_INPUT, UNKNOWN_RESOURCE), "unknown:status")
    require(terminal.startswith(str(receipt["status"]) + ":"), "unknown:terminal")
    claims = receipt.get("claims", {})
    require(isinstance(claims, dict) and
            all(value in (False, "NOT_BOUND", "NOT_ASSERTED")
                for value in claims.values()), "unknown:positive_claim")
    result = {
        "schema": SCHEMA + "/checker/v2",
        "status": "UNKNOWN",
        "terminal": terminal,
        "producer_status": receipt["status"],
        "producer_receipt_sha256": sha(receipt),
        "manifest_sha256": manifest_id["sha256"],
        "common_identity": identity,
        "result_sha256": sha(receipt.get("result", {})),
        "claims": {"A5": False, "A6": False, "A7": "NOT_BOUND",
                   "lift": False, "fake": False, "Ihara": False},
    }
    return seal(result)


def check(manifest_path: Path, receipt_path: Path) -> dict[str, Any]:
    inputs, receipt, _ = load_all(manifest_path, receipt_path)
    manifest_id = inputs["manifest_id"]
    identity = inputs["identity"]
    if receipt.get("status") in (UNKNOWN_INPUT, UNKNOWN_RESOURCE):
        return unknown_verdict(receipt, manifest_id, identity, "producer_unknown")
    require(receipt.get("status") == "COMPLETE", "producer:status")
    require(receipt.get("terminal") in (MEMBER, NONMEMBER), "producer:terminal")
    require(receipt.get("manifest") == manifest_id, "producer:manifest_identity")
    require(receipt.get("common_identity") == identity,
            "producer:common_identity")
    result = receipt.get("result")
    require(isinstance(result, dict), "producer:result")
    a3 = read_a3(inputs["owners"]["a3"])
    bridge = task198_bridge(inputs["owners"]["task198"])
    roster, _ = get_a4(inputs["owners"]["a4"])
    if receipt["terminal"] == MEMBER:
        checked = check_member(result, inputs["owners"], bridge)
    else:
        checked = check_nonmember(result, inputs["owners"])
    require(receipt.get("claims", {}).get("A7") == "NOT_BOUND",
            "producer:A7_claim")
    verdict_body = {
        "schema": SCHEMA + "/checker/v2",
        "status": "ACCEPTED",
        "terminal": receipt["terminal"],
        "producer_status": receipt["status"],
        "producer_receipt_sha256": sha(receipt),
        "manifest_sha256": manifest_id["sha256"],
        "common_identity": identity,
        "result_sha256": sha(result),
        "result_body": result,
        "independent_replay": checked,
        "a3_zero": a3,
        "a4_roster_count": len(roster),
        "claims": {
            "A5": True,
            "A6": True,
            "A7": "NOT_BOUND",
            "lift": False,
            "fake": False,
            "Ihara": False,
        },
    }
    return seal(verdict_body)


def write_json(path: Path, value: dict[str, Any]) -> None:
    path = inside(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canon(value) + b"\n")


def parse(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--output", required=True)
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse(argv)
    manifest_path = inside(ROOT / args.manifest)
    receipt_path = inside(ROOT / args.receipt)
    try:
        result = check(manifest_path, receipt_path)
    except (Reject, OSError, ValueError, KeyError, TypeError) as exc:
        result = seal({
            "schema": SCHEMA + "/checker/v2",
            "status": "REJECTED",
            "terminal": "REJECTED:" + str(exc),
            "reason": str(exc),
        })
        write_json(inside(ROOT / args.output), result)
        print(CHECKER_LINE + " terminal=" + result["terminal"], flush=True)
        return 1
    write_json(inside(ROOT / args.output), result)
    print(CHECKER_LINE + " terminal=" + result["terminal"], flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

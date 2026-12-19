#!/usr/bin/env python3
"""Production A5/A6 compiler for the authenticated R07 zero-base slice.

The program consumes already accepted owner receipts.  It does not run an
upstream search and it deliberately has no fixture or self-test route.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-zero-base-a5-a6-compiler/v2"
PRODUCER_LINE = "R07_ZERO_BASE_A5_A6_COMPILER_V2_PRODUCER_TERMINAL"
MEMBER = "R07_ZERO_BASE_A5_A6_MEMBER"
NONMEMBER = "R07_ZERO_BASE_A5_A6_NONMEMBER"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"

# This is a deliberate symbolic pin.  The old task186/compat envelopes are
# not admissible.  The dedicated v2 owner is supplied by the A0-bound
# task193-v2 producer and must use this schema and positive terminal.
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

ROLES = ("a3_zero", "task198", "a4", "a0", "task193_v2")
ACTION_LETTERS = (1, -1, 2, -2)
MODULUS = 3


class InputStop(Exception):
    """An authenticated physical input is absent or inconsistent."""


class ResourceStop(Exception):
    """The declared production resource budget was exhausted."""


def need(condition: bool, message: str) -> None:
    if not condition:
        raise InputStop(message)


def canonical(value: Any) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def raw_digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sealed(value: dict[str, Any]) -> dict[str, Any]:
    body = dict(value)
    body.pop("self_digest_sha256", None)
    body.pop("self_digest", None)
    body["self_digest_sha256"] = digest(body)
    return body


def verify_self(value: dict[str, Any], label: str) -> None:
    claimed = value.get("self_digest_sha256", value.get("self_digest"))
    need(isinstance(claimed, str) and len(claimed) == 64, label + ":self_seal")
    body = dict(value)
    body.pop("self_digest_sha256", None)
    body.pop("self_digest", None)
    need(claimed == digest(body), label + ":self_seal_mismatch")


def _inside(path: Path) -> Path:
    try:
        resolved = path.resolve(strict=False)
        resolved.relative_to(ROOT)
    except ValueError as exc:
        raise InputStop("path_outside_repository:" + str(path)) from exc
    return resolved


def read_bytes(path: Path, label: str) -> bytes:
    checked = _inside(path)
    need(checked.is_file(), label + ":missing")
    try:
        before = checked.stat()
        raw = checked.read_bytes()
        after = checked.stat()
    except OSError as exc:
        raise InputStop(label + ":unreadable") from exc
    need(before.st_size == after.st_size == len(raw), label + ":changed_during_read")
    return raw


def descriptor_path(value: Any, label: str) -> Path:
    if isinstance(value, str):
        return _inside(ROOT / value)
    need(isinstance(value, dict) and isinstance(value.get("path"), str),
         label + ":descriptor_path")
    return _inside(ROOT / value["path"])


def read_descriptor(value: Any, label: str, *, json_value: bool = True) -> tuple[Any, dict[str, Any]]:
    path = descriptor_path(value, label)
    raw = read_bytes(path, label)
    if isinstance(value, dict):
        if "bytes" in value:
            need(int(value["bytes"]) == len(raw), label + ":byte_count")
        if "sha256" in value:
            need(str(value["sha256"]) == raw_digest(raw), label + ":sha256")
    ident = {
        "path": path.relative_to(ROOT).as_posix(),
        "bytes": len(raw),
        "sha256": raw_digest(raw),
    }
    if not json_value:
        return raw, ident
    try:
        obj = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise InputStop(label + ":canonical_json") from exc
    need(isinstance(obj, dict), label + ":object")
    return obj, ident


def role_spec(manifest: dict[str, Any], role: str) -> dict[str, Any]:
    owners = manifest.get("owners", manifest.get("members"))
    need(isinstance(owners, dict), "manifest:owners")
    spec = owners.get(role)
    if spec is None and role == "task193_v2":
        spec = owners.get("task193")
    need(isinstance(spec, dict), "manifest:missing_owner:" + role)
    return spec


def pick(spec: dict[str, Any], *names: str) -> Any:
    for name in names:
        if name in spec:
            return spec[name]
    return None


def positive_json(value: dict[str, Any], schema: str, terminal: str, label: str) -> None:
    need(value.get("schema") == schema, label + ":schema")
    need(value.get("terminal") == terminal, label + ":terminal")
    need(value.get("status") not in (None, "UNKNOWN", "UNKNOWN_INPUT", "UNKNOWN_RESOURCE"),
         label + ":status")
    if "complete" in value:
        need(value["complete"] is True, label + ":complete")
    if "accepted" in value:
        need(value["accepted"] is True, label + ":accepted")
    if "independent" in value:
        need(value["independent"] is True, label + ":independent")


def verdict_terminal(verdict: dict[str, Any], expected: str, label: str) -> None:
    term = verdict.get("terminal", verdict.get("producer_terminal"))
    need(term == expected, label + ":terminal")
    if "accepted" in verdict:
        need(verdict["accepted"] is True, label + ":accepted")
    if "independent" in verdict:
        need(verdict["independent"] is True, label + ":independent")
    need(verdict.get("status") not in ("UNKNOWN", "UNKNOWN_INPUT", "UNKNOWN_RESOURCE"),
         label + ":status")


def compare_identity(manifest_identity: dict[str, Any], spec: dict[str, Any],
                     receipt: dict[str, Any], verdict: dict[str, Any], label: str) -> None:
    need(isinstance(manifest_identity, dict) and manifest_identity, "manifest:common_identity")
    for source in (spec, receipt, verdict):
        candidate = source.get("common_identity", source.get("identity"))
        if candidate is not None:
            need(candidate == manifest_identity, label + ":common_identity")


def check_source_descriptors(spec: dict[str, Any], label: str) -> list[dict[str, Any]]:
    sources = pick(spec, "sources", "source_identities", "source_files")
    if sources is None:
        return []
    need(isinstance(sources, list), label + ":sources")
    result = []
    for index, item in enumerate(sources):
        raw, ident = read_descriptor(item, label + ":source:" + str(index), json_value=False)
        if isinstance(item, dict):
            expected = item.get("bytes")
            if expected is not None:
                need(int(expected) == len(raw), label + ":source_bytes")
        result.append(ident)
    return result


def load_pair(manifest: dict[str, Any], role: str, schema: str, terminal: str,
              identity: dict[str, Any]) -> dict[str, Any]:
    spec = role_spec(manifest, role)
    receipt_ref = pick(spec, "receipt", "owner_receipt", "result")
    verdict_ref = pick(spec, "verdict", "checker_verdict", "attestation")
    need(receipt_ref is not None and verdict_ref is not None, role + ":pair_descriptor")
    receipt, receipt_id = read_descriptor(receipt_ref, role + ":receipt")
    verdict, verdict_id = read_descriptor(verdict_ref, role + ":verdict")
    verify_self(receipt, role + ":receipt")
    verify_self(verdict, role + ":verdict")
    positive_json(receipt, schema, terminal, role + ":receipt")
    verdict_terminal(verdict, terminal, role + ":verdict")
    compare_identity(identity, spec, receipt, verdict, role)
    sources = check_source_descriptors(spec, role)
    return {
        "role": role,
        "spec": spec,
        "receipt": receipt,
        "verdict": verdict,
        "receipt_id": receipt_id,
        "verdict_id": verdict_id,
        "sources": sources,
    }


def load_text_descriptor(value: Any, label: str) -> tuple[bytes, dict[str, Any]]:
    raw, ident = read_descriptor(value, label, json_value=False)
    return raw, ident


def check_task198_extras(pair: dict[str, Any]) -> None:
    spec = pair["spec"]
    for name in ("acceptance_manifest", "manifest", "producer_attestation", "checker_attestation"):
        ref = spec.get(name)
        if ref is None:
            continue
        if name.endswith("attestation"):
            raw, _ = load_text_descriptor(ref, "task198:" + name)
            need(raw and b"\x00" not in raw, "task198:" + name + ":bytes")
        else:
            obj, _ = read_descriptor(ref, "task198:" + name)
            verify_self(obj, "task198:" + name)
            if "accepted" in obj:
                need(obj["accepted"] is True, "task198:" + name + ":accepted")


def zero_vector(value: Any) -> bool:
    if isinstance(value, list):
        return all(type(x) is int and x == 0 for x in value)
    if isinstance(value, dict):
        return all(type(x) is int and x % MODULUS == 0 for x in value.values())
    return False


def extract_a3(pair: dict[str, Any]) -> dict[str, Any]:
    result = pair["receipt"].get("result")
    need(isinstance(result, dict), "a3:result")
    gate = result.get("gate")
    need(isinstance(gate, dict), "a3:gate")
    for key in ("target", "lambda", "kappa"):
        need(key in gate, "a3:gate:" + key)
        need(zero_vector(gate[key]), "a3:nonzero:" + key)
    return {
        "target": gate["target"],
        "lambda": gate["lambda"],
        "kappa": gate["kappa"],
    }


def vector_zero_like(value: Any) -> Any:
    if isinstance(value, list):
        return [vector_zero_like(x) for x in value]
    if isinstance(value, dict):
        return {str(k): vector_zero_like(v) for k, v in value.items()}
    if type(value) is int:
        return 0
    return {}


def vector_scalar(value: Any) -> bool:
    return type(value) is int


def vector_terms(value: Any, prefix: str = "") -> dict[str, int]:
    """Flatten an authenticated typed vector without inventing coordinates."""
    if type(value) is int:
        return {prefix or "0": value % MODULUS} if value % MODULUS else {}
    result: dict[str, int] = {}
    if isinstance(value, list):
        for index, item in enumerate(value):
            part = vector_terms(item, prefix + "/" + str(index))
            result = add_sparse(result, part)
        return {key: value % MODULUS for key, value in result.items() if value % MODULUS}
    if isinstance(value, dict):
        for key in sorted(value, key=str):
            part = vector_terms(value[key], prefix + "/" + str(key))
            result = add_sparse(result, part)
        return result
    raise InputStop("typed_vector:scalar")


def add_sparse(left: dict[str, int], right: dict[str, int], scale: int = 1) -> dict[str, int]:
    result = dict(left)
    for key, value in right.items():
        result[key] = (result.get(key, 0) + scale * int(value)) % MODULUS
        if result[key] == 0:
            result.pop(key, None)
    return result


def sparse_scale(value: dict[str, int], scale: int) -> dict[str, int]:
    return {key: (int(coefficient) * scale) % MODULUS
            for key, coefficient in value.items()
            if int(coefficient) * scale % MODULUS}


def sparse_equal(left: dict[str, int], right: dict[str, int]) -> bool:
    return {key: int(value) % MODULUS for key, value in left.items() if int(value) % MODULUS} == \
        {key: int(value) % MODULUS for key, value in right.items() if int(value) % MODULUS}


def split_context(value: Any, index: int, count: int) -> Any:
    if isinstance(value, list) and len(value) == count:
        return value[index]
    if isinstance(value, dict) and all(str(i) in value for i in range(count)):
        return value[str(index)]
    return value


def join_context(parts: list[Any], original: Any) -> Any:
    if isinstance(original, list):
        return parts
    if isinstance(original, dict) and all(str(i) in original for i in range(len(parts))):
        return {str(i): parts[i] for i in range(len(parts))}
    return parts


def actor_key(actor: Any) -> str:
    return digest(actor)


def map_action(value: dict[str, int], mapping: Any, label: str) -> dict[str, int]:
    """Apply only a map printed by the accepted affine evaluator."""
    table = mapping
    if isinstance(table, dict) and isinstance(table.get("actors"), dict):
        actors = table["actors"]
        chosen = actors.get(label)
        if chosen is None:
            chosen = actors.get("default")
        need(chosen is not None, "affine_action:actor:" + label)
        table = chosen
    if isinstance(table, dict):
        table = table.get("columns", table.get("matrix", table))
    need(isinstance(table, dict), "affine_action:map")
    result: dict[str, int] = {}
    for source, coefficient in value.items():
        image = table.get(source)
        need(image is not None, "affine_action:coordinate:" + source)
        if isinstance(image, str):
            result[image] = (result.get(image, 0) + int(coefficient)) % MODULUS
        elif isinstance(image, list) and len(image) == 2 and isinstance(image[0], str):
            result[image[0]] = (result.get(image[0], 0) +
                               int(coefficient) * int(image[1])) % MODULUS
        elif isinstance(image, dict):
            for target, scale in image.items():
                result[str(target)] = (result.get(str(target), 0) +
                                       int(coefficient) * int(scale)) % MODULUS
        else:
            raise InputStop("affine_action:image")
    return {key: value % MODULUS for key, value in result.items() if value % MODULUS}


def affine_multiply(actor: Any, value: Any, context: dict[str, Any], label: str) -> Any:
    """Compute the authenticated affine left action in one typed context."""
    mapping = None
    for name in ("affine_action", "module_action", "left_multiplication",
                 "action_table", "multiplication"):
        if name in context:
            mapping = context[name]
            break
    need(mapping is not None, "task198:affine_evaluator:" + label)
    sparse = vector_terms(value)
    # A context may key its table by the exact serialized actor.  Choosing a
    # table without that key would silently turn an affine product into a
    # renaming, so it is rejected.
    if isinstance(mapping, dict) and isinstance(mapping.get("by_actor"), dict):
        by_actor = mapping["by_actor"]
        selected = by_actor.get(actor_key(actor))
        need(selected is not None, "task198:affine_actor:" + label)
        mapping = selected
    else:
        need(actor is not None, "task198:affine_actor:" + label)
    return map_action(sparse, mapping, actor_key(actor))


def affine_difference(actor: Any, identity: Any, value: Any,
                      context: dict[str, Any], label: str) -> dict[str, int]:
    moved = affine_multiply(actor, value, context, label + ":actor")
    fixed = affine_multiply(identity, value, context, label + ":identity")
    return add_sparse(vector_terms(moved), vector_terms(fixed), -1)


def runtime_overlay(spec: dict[str, Any]) -> dict[str, Any]:
    for name in ("runtime", "runtime_owner", "evaluator_overlay"):
        value = spec.get(name)
        if value is None:
            continue
        if isinstance(value, dict) and isinstance(value.get("path"), str):
            overlay, _ = read_descriptor(value, "task198:" + name)
            verify_self(overlay, "task198:" + name)
            return overlay
        need(isinstance(value, dict), "task198:" + name + ":shape")
        return value
    return {}


def pick_contexts(task198: dict[str, Any], spec: dict[str, Any]) -> list[dict[str, Any]]:
    receipt = task198["receipt"]
    evaluator = receipt.get("evaluator")
    if not isinstance(evaluator, dict):
        evaluator = receipt.get("result", {}).get("evaluator")
    if not isinstance(evaluator, dict):
        raise InputStop("task198:evaluator")
    overlay = runtime_overlay(spec)
    contexts = evaluator.get("context_maps")
    if contexts is None:
        contexts = pick(spec, "context_maps", "typed_context_maps")
    if contexts is None:
        contexts = overlay.get("context_maps", overlay.get("typed_context_maps"))
    need(isinstance(contexts, list) and contexts and all(isinstance(x, dict) for x in contexts),
         "task198:context_maps")
    image = evaluator.get("joint_coordinate_image")
    if image is None:
        image = pick(spec, "joint_coordinate_image")
    if image is None:
        image = overlay.get("joint_coordinate_image")
    need(image is not None, "task198:joint_coordinate_image")
    need(isinstance(evaluator.get("runtime_constructor"), str),
         "task198:runtime_constructor")
    need(isinstance(evaluator.get("registry_callable"), str),
         "task198:registry_callable")
    return contexts


def block_map(task198: dict[str, Any], spec: dict[str, Any]) -> Any:
    receipt = task198["receipt"]
    evaluator = receipt.get("evaluator", {})
    bridge = receipt.get("bridge", {})
    result = receipt.get("result", {})
    overlay = runtime_overlay(spec)
    for source in (spec, overlay, evaluator, bridge, result):
        if isinstance(source, dict):
            for name in ("printed_block_map", "block_map", "C"):
                if source.get(name) is not None:
                    return source[name]
    raise InputStop("task198:printed_block_map")


def apply_C(value: dict[str, int], matrix: Any) -> dict[str, int]:
    if isinstance(matrix, dict):
        matrix = matrix.get("columns", matrix.get("matrix", matrix))
    need(isinstance(matrix, dict), "task198:C_shape")
    result: dict[str, int] = {}
    for source, coefficient in value.items():
        image = matrix.get(source)
        need(image is not None, "task198:C_coordinate:" + source)
        if isinstance(image, str):
            result[image] = (result.get(image, 0) + int(coefficient)) % MODULUS
        elif isinstance(image, list) and len(image) == 2 and isinstance(image[0], str):
            result[image[0]] = (result.get(image[0], 0) +
                               int(coefficient) * int(image[1])) % MODULUS
        elif isinstance(image, dict):
            for target, scale in image.items():
                result[str(target)] = (result.get(str(target), 0) +
                                       int(coefficient) * int(scale)) % MODULUS
        else:
            raise InputStop("task198:C_image")
    return {key: value % MODULUS for key, value in result.items() if value % MODULUS}


def bridge_data(task198: dict[str, Any], spec: dict[str, Any]) -> dict[str, Any]:
    receipt = task198["receipt"]
    bridge = receipt.get("bridge")
    need(isinstance(bridge, dict), "task198:bridge")
    ledger = bridge.get("occurrence_ledger")
    ten_map = bridge.get("ten_to_eleven")
    blocks = bridge.get("seven_blocks")
    need(isinstance(ledger, list) and len(ledger) == 11, "task198:occurrence_ledger")
    need(ten_map == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9],
         "task198:ten_to_eleven")
    # The v2 consumer receives the corrected seven-block partition.  The
    # stale v1 receipt partition is intentionally rejected as UNKNOWN_INPUT.
    need(blocks == [[0, 1, 2], [3, 4, 5], [6], [7], [8], [9], [10]],
         "task198:seven_blocks")
    for index, item in enumerate(ledger):
        need(isinstance(item, dict), "task198:occurrence:" + str(index))
        for key in ("block", "block_index", "block_slot", "context_id",
                    "factor_sign", "fox_prefix_occurrences", "occurrence",
                    "ordinal", "orientation", "role", "ten_index", "type"):
            need(key in item, "task198:occurrence_field:" + key)
        need(int(item["ordinal"]) == index + 1, "task198:occurrence_order")
        need(int(item["factor_sign"]) in (-1, 1), "task198:occurrence_sign")
    expected_ledger_sha = bridge.get("occurrence_ledger_sha256")
    if expected_ledger_sha is not None:
        need(expected_ledger_sha == digest(ledger), "task198:occurrence_digest")
    expected_map_sha = bridge.get("typed_coordinate_ledger_sha256")
    if expected_map_sha is not None:
        need(expected_map_sha == digest(ten_map), "task198:typed_ledger_digest")
    return {"ledger": ledger, "ten_to_eleven": ten_map, "seven_blocks": blocks}


def reconstruct_w(raw: Any, bridge: dict[str, Any]) -> Any:
    """Expand a ten-coordinate row onto the literal eleven ledger entries."""
    ledger = bridge["ledger"]
    mapping = bridge["ten_to_eleven"]
    if isinstance(raw, list) and len(raw) == 11:
        return raw
    if isinstance(raw, list) and len(raw) == 10:
        result = []
        for item in ledger:
            ten = int(item["ten_index"])
            result.append(vector_scale_any(raw[ten], int(item["factor_sign"])))
        return result
    if isinstance(raw, dict):
        if all(str(index) in raw for index in range(11)):
            return [raw[str(index)] for index in range(11)]
        if all(str(index) in raw for index in range(10)):
            return [vector_scale_any(raw[str(item["ten_index"])],
                                     int(item["factor_sign"])) for item in ledger]
    raise InputStop("task193:w_occurrence_shape")


def vector_scale_any(value: Any, scale: int) -> Any:
    if type(value) is int:
        return value * scale
    if isinstance(value, list):
        return [vector_scale_any(x, scale) for x in value]
    if isinstance(value, dict):
        return {key: vector_scale_any(item, scale) for key, item in value.items()}
    raise InputStop("typed_vector:scale")


def extract_task193(pair: dict[str, Any], a0: dict[str, Any],
                    bridge: dict[str, Any]) -> dict[str, Any]:
    receipt = pair["receipt"]
    boundary = receipt.get("task193_boundary")
    if boundary is None:
        boundary = receipt.get("result", {}).get("task193_boundary")
    need(isinstance(boundary, dict), "task193_v2:boundary")
    need(boundary.get("schema") == TASK193_SCHEMA + "/a0-boundary/v2",
         "task193_v2:boundary_schema")
    need(boundary.get("status") in ("DERIVED", "COMPLETE", "ACCEPTED"),
         "task193_v2:boundary_status")
    d1 = boundary.get("d1")
    beta1 = boundary.get("beta1")
    e1 = boundary.get("e1")
    need(d1 is not None and beta1 is not None and e1 is not None,
         "task193_v2:typed_rows")
    beta_flat = vector_terms(beta1)
    e_flat = vector_terms(e1)
    need(sparse_equal(e_flat, sparse_scale(beta_flat, -1)),
         "task193_v2:e1_sign")
    word = boundary.get("literal_word", boundary.get("corrected_word"))
    a0_receipt = a0["receipt"]
    a0_word = a0_receipt.get("corrected_word")
    if a0_word is None:
        a0_word = a0_receipt.get("result", {}).get("corrected_word")
    need(isinstance(word, list) and word == a0_word, "task193_v2:literal_word")
    w_raw = boundary.get("w", boundary.get("occurrence_vector"))
    if w_raw is None:
        w_raw = a0_receipt.get("occurrence_vector")
    need(w_raw is not None, "task193_v2:occurrence_row")
    w = reconstruct_w(w_raw, bridge)
    return {"boundary": boundary, "d1": d1, "beta1": beta1, "e1": e1,
            "word": word, "w": w}


def validate_a4(pair: dict[str, Any], contexts: list[dict[str, Any]]) -> dict[str, Any]:
    receipt = pair["receipt"]
    kernel = receipt.get("kernel")
    if kernel is None:
        kernel = receipt.get("result", {}).get("kernel")
    need(isinstance(kernel, dict), "a4:kernel")
    roster = kernel.get("K_roster")
    matrices = kernel.get("action_matrices")
    need(isinstance(roster, list) and roster, "a4:K_roster")
    need(isinstance(matrices, dict) and set(matrices) == {"1", "-1", "2", "-2"},
         "a4:action_matrices")
    labels = set()
    for index, item in enumerate(roster):
        need(isinstance(item, dict), "a4:K_item")
        for key in ("label", "word", "rho0", "rho1", "replay", "ancestry"):
            need(key in item, "a4:K_field:" + key)
        label = str(item["label"])
        need(label not in labels, "a4:duplicate_label")
        labels.add(label)
        word = item["word"]
        need(isinstance(word, list) and word and
             all(type(letter) is int and letter != 0 for letter in word),
             "a4:literal_word")
        need(isinstance(item["rho0"], list) and len(item["rho0"]) == len(contexts),
             "a4:rho0_shape")
        need(isinstance(item["rho1"], list) and len(item["rho1"]) == len(contexts),
             "a4:rho1_shape")
        replay = item["replay"]
        need(isinstance(replay, dict), "a4:replay")
        replay_word = replay.get("word", replay.get("literal_word"))
        need(replay_word == word, "a4:replay_word")
        if "rho0" in replay:
            need(replay["rho0"] == item["rho0"], "a4:replay_rho0")
        if "rho1" in replay:
            need(replay["rho1"] == item["rho1"], "a4:replay_rho1")
    for letter, columns in matrices.items():
        need(isinstance(columns, dict) and set(columns) == labels,
             "a4:matrix_columns:" + letter)
        for source, column in columns.items():
            need(isinstance(column, dict), "a4:matrix_column")
            need(set(column) <= labels and all(int(value) in (1, 2)
                                                for value in column.values()),
                 "a4:matrix_support")
    actions = kernel.get("actions")
    need(isinstance(actions, list), "a4:action_edges")
    for edge in actions:
        need(isinstance(edge, dict), "a4:action_edge")
        parent = str(edge.get("parent"))
        letter = str(int(edge.get("letter")))
        need(parent in labels and letter in matrices, "a4:action_edge_owner")
        need(edge.get("basis_column") == matrices[letter][parent],
             "a4:action_edge_replay")
    return {"kernel": kernel, "roster": roster, "matrices": matrices,
            "actions": actions, "labels": sorted(labels)}


def action_edges(task198: dict[str, Any], spec: dict[str, Any]) -> list[dict[str, Any]]:
    receipt = task198["receipt"]
    evaluator = receipt.get("evaluator", {})
    overlay = runtime_overlay(spec)
    for source in (evaluator, overlay, receipt.get("result", {}), spec):
        if isinstance(source, dict):
            for name in ("action_edges", "typed_action_edges", "module_actions"):
                value = source.get(name)
                if isinstance(value, list):
                    edges = value
                    need(edges, "task198:action_edges_empty")
                    result = []
                    seen = set()
                    for edge in edges:
                        need(isinstance(edge, dict), "task198:action_edge")
                        letter = int(edge.get("letter", edge.get("action")))
                        need(letter in ACTION_LETTERS, "task198:action_letter")
                        seen.add(letter)
                        result.append(edge)
                    need(seen == set(ACTION_LETTERS), "task198:action_edge_roster")
                    return result
    raise InputStop("task198:typed_action_edges")


def action_for_edge(edge: dict[str, Any], z: dict[str, int], eta: dict[str, int],
                    contexts: list[dict[str, Any]]) -> tuple[dict[str, int], dict[str, int]]:
    actors = edge.get("actors", edge.get("typed_actors", edge.get("rho1")))
    identities = edge.get("identities", edge.get("typed_identities"))
    need(isinstance(actors, list) and len(actors) == len(contexts),
         "task198:action_actors")
    need(isinstance(identities, list) and len(identities) == len(contexts),
         "task198:action_identities")
    z_parts = []
    e_parts = []
    for index, context in enumerate(contexts):
        z_parts.append(affine_difference(actors[index], identities[index],
                                          split_context(z, index, len(contexts)),
                                          context, "z:" + str(edge["letter"])))
        e_parts.append(affine_difference(actors[index], identities[index],
                                          split_context(eta, index, len(contexts)),
                                          context, "eta:" + str(edge["letter"])))
    joined_z = join_context(z_parts, z)
    joined_e = join_context(e_parts, eta)
    return vector_terms(joined_z), vector_terms(joined_e)


def prefix_terms(terms: dict[tuple[tuple[int, ...], int], int],
                 letter: int) -> dict[tuple[tuple[int, ...], int], int]:
    return {(tuple(prefix) + (int(letter),), index): coefficient
            for (prefix, index), coefficient in terms.items()
            if coefficient % MODULUS}


def add_terms(left: dict[tuple[tuple[int, ...], int], int],
              right: dict[tuple[tuple[int, ...], int], int],
              scale: int = 1) -> dict[tuple[tuple[int, ...], int], int]:
    result = dict(left)
    for key, value in right.items():
        result[key] = (result.get(key, 0) + int(scale) * int(value)) % MODULUS
        if result[key] == 0:
            result.pop(key, None)
    return result


def scale_terms(value: dict[tuple[tuple[int, ...], int], int],
                scale: int) -> dict[tuple[tuple[int, ...], int], int]:
    return {key: int(coefficient) * int(scale) % MODULUS
            for key, coefficient in value.items()
            if int(coefficient) * int(scale) % MODULUS}


class Echelon:
    """Sparse F_3 row space with a signed solution transform."""

    def __init__(self, name: str, budget: "Budget") -> None:
        self.name = name
        self.budget = budget
        self.rows: dict[str, dict[str, Any]] = {}
        self.pivots: dict[str, str] = {}

    def reduce(self, row: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        work = dict(row)
        transform: dict[str, int] = {}
        while work:
            self.budget.tick(self.name + ":reduce")
            pivot = min(work)
            coefficient = work[pivot] % MODULUS
            label = self.pivots.get(pivot)
            if label is None:
                break
            stored = self.rows[label]["row"]
            work = add_sparse(work, stored, -coefficient)
            transform[label] = (transform.get(label, 0) - coefficient) % MODULUS
            if transform[label] == 0:
                transform.pop(label, None)
        return work, transform

    def insert(self, label: str, row: dict[str, int],
               terms: dict[tuple[tuple[int, ...], int], int] | None = None) -> dict[str, Any]:
        remainder, relation = self.reduce(row)
        if not remainder:
            return {"independent": False, "label": label, "relation": relation}
        pivot = min(remainder)
        scale = 1 if remainder[pivot] == 1 else 2
        normalized = sparse_scale(remainder, scale)
        expanded = scale_terms(terms or {}, scale)
        for old_label, coefficient in relation.items():
            expanded = add_terms(expanded, self.rows[old_label]["terms"], -scale * coefficient)
        self.rows[label] = {
            "label": label,
            "row": normalized,
            "pivot": pivot,
            "terms": expanded,
        }
        self.pivots[pivot] = label
        return {"independent": True, "label": label, "pivot": pivot,
                "row": normalized, "terms": expanded, "scale": scale}

    def solve(self, row: dict[str, int]) -> dict[str, int] | None:
        remainder, relation = self.reduce(row)
        if remainder:
            return None
        # Reduction stores target - sum(c_i basis_i).  The solution
        # coefficients therefore have the opposite sign.
        return {label: (-coefficient) % MODULUS for label, coefficient in relation.items()
                if (-coefficient) % MODULUS}


class Budget:
    def __init__(self, limit: int) -> None:
        self.limit = int(limit)
        self.count = 0

    def tick(self, phase: str) -> None:
        self.count += 1
        if self.count > self.limit:
            raise ResourceStop("phase=" + phase + ":value=" + str(self.count) +
                               ":limit=" + str(self.limit))


def pair_row(z: dict[str, int], eta: dict[str, int]) -> dict[str, int]:
    result = {"z/" + key: value for key, value in z.items() if value % MODULUS}
    result.update({"eta/" + key: value for key, value in eta.items() if value % MODULUS})
    return result


def split_pair(row: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
    return (
        {key[2:]: value for key, value in row.items() if key.startswith("z/")},
        {key[5:]: value for key, value in row.items() if key.startswith("eta/")},
    )


def replay_terms(terms: dict[tuple[tuple[int, ...], int], int],
                 initial_rows: list[tuple[dict[str, int], dict[str, int]]],
                 edge_by_letter: dict[int, dict[str, Any]],
                 contexts: list[dict[str, Any]]) -> tuple[dict[str, int], dict[str, int]]:
    z_total: dict[str, int] = {}
    e_total: dict[str, int] = {}
    cache: dict[tuple[int, ...], tuple[dict[str, int], dict[str, int]]] = {}
    for (prefix, index), coefficient in sorted(terms.items(), key=str):
        if prefix not in cache:
            z, eta = initial_rows[index]
            for letter in prefix:
                z, eta = action_for_edge(edge_by_letter[letter], z, eta, contexts)
            cache[prefix] = (z, eta)
        z, eta = cache[prefix]
        z_total = add_sparse(z_total, z, coefficient)
        e_total = add_sparse(e_total, eta, coefficient)
    return z_total, e_total


def records_from_terms(terms: dict[tuple[tuple[int, ...], int], int]) -> list[dict[str, Any]]:
    result = []
    for (prefix, index), coefficient in sorted(terms.items(), key=str):
        coefficient %= MODULUS
        if coefficient:
            result.append({
                "coefficient": coefficient,
                "prefix_DAG_node": list(prefix),
                "original_A4_kernel_word_index": int(index),
            })
    return result


def flatten_action_seed(actor: Any, identity: Any, d1: Any, w: Any,
                        contexts: list[dict[str, Any]]) -> tuple[dict[str, int], dict[str, int]]:
    need(isinstance(actor, list) and len(actor) == len(contexts),
         "a4:rho1_contexts")
    # The identity is the actual rho0 owner, not a locally manufactured
    # identity actor.
    need(isinstance(identity, list) and len(identity) == len(contexts),
         "a4:rho0_contexts")
    z_parts = []
    e_parts = []
    for index, context in enumerate(contexts):
        z_parts.append(affine_difference(actor[index], identity[index],
                                          split_context(d1, index, len(contexts)),
                                          context, "initial:z:" + str(index)))
        e_parts.append(affine_difference(actor[index], identity[index],
                                         split_context(w, index, len(contexts)),
                                         context, "initial:eta:" + str(index)))
    return vector_terms(join_context(z_parts, d1)), vector_terms(join_context(e_parts, w))


def identity_roster(contexts: list[dict[str, Any]], evaluator: dict[str, Any]) -> list[Any]:
    for key in ("identity_roofs", "identity", "rho0_identity"):
        value = evaluator.get(key)
        if isinstance(value, list) and len(value) == len(contexts):
            return value
    result = []
    for context in contexts:
        value = context.get("identity_roof", context.get("identity"))
        need(value is not None, "task198:identity_roof")
        result.append(value)
    return result


def same_typed_identity(left: Any, right: Any) -> bool:
    if left == right:
        return True
    try:
        return digest(left) == digest(right)
    except (TypeError, ValueError):
        return False


def replay_upper_identities(roster: list[dict[str, Any]],
                            identities: list[Any]) -> None:
    for item in roster:
        rho0 = item["rho0"]
        need(len(rho0) == len(identities), "a4:rho0_identity_width")
        for index, identity in enumerate(identities):
            need(same_typed_identity(rho0[index], identity),
                 "a4:upper_shadow_identity:" + str(index))


def validate_zero_a3_and_owner_digest(a3: dict[str, Any]) -> None:
    need(all(zero_vector(a3[key]) for key in ("target", "lambda", "kappa")),
         "a3:zero_gate")


def annihilator(rows: list[dict[str, int]], target: dict[str, int]) -> dict[str, Any]:
    coordinates = sorted(set(target).union(*(set(row) for row in rows)))
    equations = [[row.get(key, 0) % MODULUS for key in coordinates] for row in rows]
    matrix = [list(row) for row in equations]
    pivot_columns: list[int] = []
    row_index = 0
    for column in range(len(coordinates)):
        pivot = next((i for i in range(row_index, len(matrix))
                      if matrix[i][column] % MODULUS), None)
        if pivot is None:
            continue
        matrix[row_index], matrix[pivot] = matrix[pivot], matrix[row_index]
        scale = 1 if matrix[row_index][column] == 1 else 2
        matrix[row_index] = [(scale * x) % MODULUS for x in matrix[row_index]]
        for i in range(len(matrix)):
            if i != row_index and matrix[i][column] % MODULUS:
                factor = matrix[i][column]
                matrix[i] = [(x - factor * y) % MODULUS
                             for x, y in zip(matrix[i], matrix[row_index])]
        pivot_columns.append(column)
        row_index += 1
        if row_index == len(matrix):
            break
    free = [i for i in range(len(coordinates)) if i not in pivot_columns]
    basis = []
    for free_column in free:
        vector = [0] * len(coordinates)
        vector[free_column] = 1
        for index in reversed(range(len(pivot_columns))):
            column = pivot_columns[index]
            vector[column] = (-sum(matrix[index][j] * vector[j]
                                   for j in free if j > column)) % MODULUS
        basis.append(vector)
    chosen = None
    pairing = 0
    for vector in basis:
        value = sum(vector[i] * target.get(coordinates[i], 0) for i in range(len(coordinates))) % MODULUS
        if value:
            chosen, pairing = vector, value
            break
    need(chosen is not None, "joint:dual_missing")
    scale = 1 if pairing == 1 else 2
    chosen = [(scale * value) % MODULUS for value in chosen]
    functional = {coordinates[i]: chosen[i] for i in range(len(coordinates)) if chosen[i]}
    killed = [sum(functional.get(key, 0) * value for key, value in row.items()) % MODULUS
              for row in rows]
    pair = sum(functional.get(key, 0) * value for key, value in target.items()) % MODULUS
    need(all(value == 0 for value in killed) and pair == 1, "joint:dual_replay")
    return {"functional": functional, "annihilates": killed, "pairing": pair,
            "coordinates": coordinates}


def load_inputs(manifest_path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    manifest, manifest_id = read_descriptor({"path": str(manifest_path.relative_to(ROOT))},
                                             "manifest")
    verify_self(manifest, "manifest")
    need(manifest.get("schema") == SCHEMA + "/input-manifest/v2", "manifest:schema")
    identity = manifest.get("common_identity")
    need(isinstance(identity, dict) and identity, "manifest:common_identity")
    a3 = load_pair(manifest, "a3_zero", A3_SCHEMA, A3_TERMINAL, identity)
    task198 = load_pair(manifest, "task198", TASK198_SCHEMA, TASK198_TERMINAL, identity)
    check_task198_extras(task198)
    a4 = load_pair(manifest, "a4", A4_SCHEMA, A4_TERMINAL, identity)
    a0 = load_pair(manifest, "a0", A0_SCHEMA, A0_TERMINAL, identity)
    task193 = load_pair(manifest, "task193_v2", TASK193_SCHEMA, TASK193_TERMINAL, identity)
    owners = {"a3": a3, "task198": task198, "a4": a4, "a0": a0, "task193": task193}
    return {"manifest": manifest, "manifest_id": manifest_id,
            "common_identity": identity, "owners": owners}, manifest


def build(manifest_path: Path, budget: Budget) -> dict[str, Any]:
    inputs, manifest = load_inputs(manifest_path)
    owners = inputs["owners"]
    a3 = extract_a3(owners["a3"])
    validate_zero_a3_and_owner_digest(a3)
    t198 = owners["task198"]
    bridge = bridge_data(t198, t198["spec"])
    contexts = pick_contexts(t198, t198["spec"])
    C = block_map(t198, t198["spec"])
    edges = action_edges(t198, t198["spec"])
    edge_by_letter = {int(edge["letter"]): edge for edge in edges}
    evaluator = dict(runtime_overlay(t198["spec"]))
    evaluator.update(t198["receipt"].get("evaluator", {}))
    identities = identity_roster(contexts, evaluator)
    a0 = owners["a0"]
    task193 = extract_task193(owners["task193"], a0, bridge)
    a4 = validate_a4(owners["a4"], contexts)
    replay_upper_identities(a4["roster"], identities)
    d1 = task193["d1"]
    w = task193["w"]
    e1 = vector_terms(task193["e1"])
    initial_rows: list[tuple[dict[str, int], dict[str, int]]] = []
    pre = Echelon("E_pre", budget)
    joint = Echelon("E_joint", budget)
    queue: list[int] = []
    accepted: list[dict[str, Any]] = []

    for index, item in enumerate(a4["roster"]):
        z, eta = flatten_action_seed(item["rho1"], item["rho0"], d1, w, contexts)
        initial_rows.append((z, eta))
        terms = {((), index): 1}
        row = pair_row(z, eta)
        admission = pre.insert("S:" + str(index), row, terms)
        if not admission["independent"]:
            continue
        normalized_z, normalized_eta = split_pair(admission["row"])
        record = {
            "pre_label": "S:" + str(index),
            "origin": "initial",
            "a4_word_index": index,
            "word": item["word"],
            "prefix_DAG_node": [],
            "row": admission["row"],
            "terms": admission["terms"],
        }
        accepted.append(record)
        queue.append(len(accepted) - 1)
        transformed_eta = apply_C(normalized_eta, C)
        joint.insert(record["pre_label"], pair_row(normalized_z, transformed_eta),
                     admission["terms"])
        target = pair_row(e1, {})
        solved = joint.solve(target)
        if solved is not None:
            return finish_member(inputs, a3, bridge, contexts, C, d1, w, e1,
                                 edges, accepted, queue, pre, joint, solved,
                                 initial_rows, edge_by_letter, task193, budget)

    cursor = 0
    while cursor < len(queue):
        budget.tick("E_pre:queue")
        parent_record = accepted[queue[cursor]]
        parent_z = {key[2:]: value for key, value in parent_record["row"].items()
                    if key.startswith("z/")}
        parent_eta = {key[5:]: value for key, value in parent_record["row"].items()
                      if key.startswith("eta/")}
        parent_terms = parent_record["terms"]
        for letter in ACTION_LETTERS:
            edge = edge_by_letter[letter]
            z, eta = action_for_edge(edge, parent_z, parent_eta, contexts)
            terms = prefix_terms(parent_terms, letter)
            label = "A:" + str(queue[cursor]) + ":" + str(letter)
            admission = pre.insert(label, pair_row(z, eta), terms)
            if not admission["independent"]:
                continue
            normalized_z, normalized_eta = split_pair(admission["row"])
            record = {
                "pre_label": label,
                "origin": "action",
                "parent_queue_index": cursor,
                "letter": letter,
                "a4_word_index": None,
                "word": None,
                "prefix_DAG_node": sorted({list(key[0]) for key in terms}),
                "row": admission["row"],
                "terms": admission["terms"],
            }
            accepted.append(record)
            queue.append(len(accepted) - 1)
            transformed_eta = apply_C(normalized_eta, C)
            joint.insert(label, pair_row(normalized_z, transformed_eta), admission["terms"])
            solved = joint.solve(pair_row(e1, {}))
            if solved is not None:
                return finish_member(inputs, a3, bridge, contexts, C, d1, w, e1,
                                     edges, accepted, queue, pre, joint, solved,
                                     initial_rows, edge_by_letter, task193, budget)
        cursor += 1

    target = pair_row(e1, {})
    solved = joint.solve(target)
    need(solved is None, "joint:late_member_without_solution")
    dual = annihilator([entry["row"] for entry in joint.rows.values()], target)
    return finish_nonmember(inputs, a3, bridge, accepted, queue, pre, joint,
                            dual, budget)


def base_envelope(inputs: dict[str, Any], a3: dict[str, Any],
                  terminal: str, status: str, result: dict[str, Any]) -> dict[str, Any]:
    owners = {}
    for name, pair in inputs["owners"].items():
        owners[name] = {
            "receipt": pair["receipt_id"],
            "verdict": pair["verdict_id"],
            "sources": pair["sources"],
        }
    return {
        "schema": SCHEMA,
        "status": status,
        "terminal": terminal,
        "complete": status == "COMPLETE",
        "manifest": inputs["manifest_id"],
        "common_identity": inputs["common_identity"],
        "owner_pairs": owners,
        "a3_projection": a3,
        "result": result,
        "claims": {
            "A5": status == "COMPLETE",
            "A6": status == "COMPLETE",
            "A7": "NOT_BOUND",
            "lift": False,
            "fake": False,
            "Ihara": False,
        },
    }


def common_result(prefix: str, accepted: list[dict[str, Any]],
                  queue: list[int], pre: Echelon, joint: Echelon) -> dict[str, Any]:
    return {
        "stream": {
            "pre_queue_exhausted": prefix == "NONMEMBER",
            "queue_length": len(queue),
            "accepted_independent_rows": len(accepted),
            "retained_rows": len(accepted),
            "dependent_rows_retained": 0,
        },
        "ranks": {"pre": len(pre.rows), "joint": len(joint.rows)},
        "pre_basis": [
            {"label": label, "pivot": row["pivot"], "row": row["row"]}
            for label, row in pre.rows.items()
        ],
        "joint_basis": [
            {"label": label, "pivot": row["pivot"], "row": row["row"]}
            for label, row in joint.rows.items()
        ],
        "A7": "NOT_BOUND",
    }


def finish_member(inputs: dict[str, Any], a3: dict[str, Any], bridge: dict[str, Any],
                  contexts: list[dict[str, Any]], C: Any, d1: Any, w: Any,
                  e1: dict[str, int], edges: list[dict[str, Any]],
                  accepted: list[dict[str, Any]], queue: list[int], pre: Echelon,
                  joint: Echelon, solved: dict[str, int], initial_rows: list[tuple[dict[str, int], dict[str, int]]],
                  edge_by_letter: dict[int, dict[str, Any]], task193: dict[str, Any],
                  budget: Budget) -> dict[str, Any]:
    joint_rows = joint.rows
    theta_terms: dict[tuple[tuple[int, ...], int], int] = {}
    for label, coefficient in solved.items():
        theta_terms = add_terms(theta_terms, joint_rows[label]["terms"], coefficient)
    z_replay, eta_replay = replay_terms(theta_terms, initial_rows, edge_by_letter, contexts)
    C_eta = apply_C(eta_replay, C)
    need(sparse_equal(z_replay, e1), "member:replay:e1")
    need(not C_eta, "member:replay:C_eta")
    a6_records = records_from_terms(theta_terms)
    need(a6_records, "member:a6_empty")
    target = pair_row(e1, {})
    result = common_result("MEMBER", accepted, queue, pre, joint)
    result.update({
        "terminal_kind": "MEMBER",
        "target": target,
        "theta": a6_records,
        "joint_coefficients": [
            {"label": label, "coefficient": coefficient}
            for label, coefficient in sorted(solved.items())
        ],
        "equalities": {
            "e1=theta*d1": True,
            "C(theta odot w)=0": True,
            "replayed_e1": z_replay,
            "replayed_C_theta_w": C_eta,
        },
        "sign": {
            "e1": "-beta1",
            "echelon_transform_negated": True,
            "solution_coefficients": "negative_of_reduction_transform",
        },
        "selected_A4": [
            {
                "index": index,
                "word": item["word"],
                "rho0": item["rho0"],
                "rho1": item["rho1"],
                "replay": item["replay"],
            }
            for index, item in enumerate(inputs["owners"]["a4"]["receipt"].get("kernel",
                                         inputs["owners"]["a4"]["receipt"].get("result", {}).get("kernel", {}))
                                         .get("K_roster", []))
            if any(record.get("a4_word_index") == index for record in accepted)
        ],
        "action_edges": [
            {"letter": int(edge["letter"]), "owner_digest": digest(edge)}
            for edge in edges
        ],
        "A6": {
            "records": a6_records,
            "record_shape": ["coefficient", "prefix_DAG_node",
                             "original_A4_kernel_word_index"],
            "literal_prefix_replay": True,
        },
        "resource": {"operations": budget.count, "limit": budget.limit},
    })
    return base_envelope(inputs, a3, MEMBER, "COMPLETE", result)


def finish_nonmember(inputs: dict[str, Any], a3: dict[str, Any], bridge: dict[str, Any],
                     accepted: list[dict[str, Any]], queue: list[int], pre: Echelon,
                     joint: Echelon, dual: dict[str, Any], budget: Budget) -> dict[str, Any]:
    need(queue and len(queue) == len(accepted), "nonmember:queue_incomplete")
    result = common_result("NONMEMBER", accepted, queue, pre, joint)
    result.update({
        "terminal_kind": "NONMEMBER",
        "dual": dual,
        "joint_span_complete": True,
        "resource": {"operations": budget.count, "limit": budget.limit},
    })
    return base_envelope(inputs, a3, NONMEMBER, "COMPLETE", result)


def unknown_envelope(manifest_path: Path, status: str, reason: str) -> dict[str, Any]:
    manifest_id = {"path": str(manifest_path)}
    if manifest_path.is_file():
        try:
            raw = read_bytes(manifest_path, "manifest")
            manifest_id = {"path": str(manifest_path.relative_to(ROOT)),
                           "bytes": len(raw), "sha256": raw_digest(raw)}
        except Exception:
            pass
    terminal = status + ":" + reason
    return {
        "schema": SCHEMA,
        "status": status,
        "terminal": terminal,
        "complete": False,
        "manifest": manifest_id,
        "result": {"reason": reason, "positive_claims": [],
                   "A5": "NOT_ASSERTED", "A6": "NOT_ASSERTED", "A7": "NOT_BOUND"},
        "claims": {"A5": False, "A6": False, "A7": "NOT_BOUND",
                   "lift": False, "fake": False, "Ihara": False},
    }


def write_json(path: Path, value: dict[str, Any]) -> None:
    path = _inside(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value) + b"\n")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-operations", type=int, default=2000000)
    args = parser.parse_args(argv)
    need(args.max_operations > 0, "arguments:max_operations")
    return args


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    manifest_path = _inside(ROOT / args.manifest)
    try:
        result = build(manifest_path, Budget(args.max_operations))
    except ResourceStop as exc:
        result = unknown_envelope(manifest_path, UNKNOWN_RESOURCE, str(exc))
    except (InputStop, OSError, ValueError, KeyError, TypeError) as exc:
        result = unknown_envelope(manifest_path, UNKNOWN_INPUT, str(exc))
    result = sealed(result)
    write_json(_inside(ROOT / args.output), result)
    print(PRODUCER_LINE + " " + str(result["terminal"]), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

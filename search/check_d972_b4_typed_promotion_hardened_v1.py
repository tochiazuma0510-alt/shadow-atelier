#!/usr/bin/env python3
"""Independent hardening check for a typed D972 promotion receipt.

The producer-side checker in ``d972_b4_typed_promotion_v1.py`` is a
candidate generator.  In particular, its ``proof`` and ``proof_rows``
helpers check only the shape of a status, a hex string, and a row list; they
do not open the named certificate or replay a row.  This checker therefore
requires a separate, staged evidence manifest.  It opens every referenced
file, rejects symlinks/path escapes, verifies the byte SHA-256, recomputes
the canonical row and collection digests, and requires the marked-rho
derivation receipt.  It deliberately does not import the producer.

This is an anti-forgery/binding gate, not a formal proof of the mathematics
inside an evidence row.  A future producer must supply the replayable
evidence files described by the versioned manifest; an old receipt without
them is UNKNOWN, never A.  It also keeps the PB3 NFI object
``M=K^(9) intersection N_S4`` separate from the PB4 coface-derived
kernel/core refinement: ``M.B4_stable`` is a type error, not a gate.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "search/d972_b4_typed_promotion_hardening_manifest_v1.json"

CONTRACT_SCHEMA = "d972-b4-typed-promotion-hardening-contract/v1"
EVIDENCE_MANIFEST_SCHEMA = "d972-b4-typed-evidence-manifest/v1"
RHO_SCHEMA = "d972-b4-marked-rho-derivation/v1"
RECEIPT_SCHEMA = "d972-b4-typed-promotion/v1"
PROMOTED = "B4_A_TYPED_FINITE_PROMOTED"
GLOBAL_UNKNOWN = "GLOBAL_SURVIVAL_UNKNOWN"

INPUT_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
WORD_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
RHO_SHA = "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed"

FROZEN_RHO = [
    [-6, -5, -3],
    [3],
    [5],
    [-3, -2, -1],
    [-5, -4, -1],
    [1],
]

MARKERS = [
    "F2",
    "M",
    "rho",
    "cofaces",
    "S4_core",
    "fiber972",
    "settled",
    "onto",
    "actual_Dtilde",
]

GATE_CODES = [
    "UNKNOWN_NO_CANONICAL_F6_158_972",
    "UNKNOWN_NO_TYPED_FINITE_IMAGE",
    "UNKNOWN_NO_PB4_SEMANTIC_MAP",
    "UNKNOWN_NO_FIVE_COFASE_BINDING",
    "UNKNOWN_NO_M_BINDING",
    "UNKNOWN_NO_KERNEL_CORE_ISOLATED",
    "UNKNOWN_FACE_CORE_VACUOUS",
    "UNKNOWN_NO_FULL_FIBER_COMPLETENESS",
    "UNKNOWN_NO_PENTAGON_D_TILDE",
    "UNKNOWN_NO_B4_GT_PAIR",
]

# Every gate must point to a real evidence file.  The row counts are part of
# the independent contract rather than a value copied from the receipt.
ENTRY_SPECS = {
    "canonical": ("d972-b4-evidence/canonical/v1", 972),
    "finite_image": ("d972-b4-evidence/finite-image/v1", 158),
    "pb4": ("d972-b4-evidence/pb4/v1", 158),
    "cofaces": ("d972-b4-evidence/cofaces/v1", 5),
    # M=K^(9) intersect N_S4 is a PB3/PB3-NFI object.  It is deliberately
    # not a B4-stable object; the B4 refinement is a separate entry below.
    "m_pb3": ("d972-b4-evidence/m-pb3/v1", 5),
    "kernel_core": ("d972-b4-evidence/kernel-core/v1", 1),
    "face_core": ("d972-b4-evidence/face-core/v1", 1),
    "fibers": ("d972-b4-evidence/fibers/v1", 972),
    "pentagon": ("d972-b4-evidence/pentagon/v1", 1),
    "gt_pair": ("d972-b4-evidence/gt-pair/v1", 5),
    # This is the distinct PB4/K(0,5) kernel/core/refinement made from the
    # five coface images.  It must never be represented by M.B4_stable.
    "b4_refinement": ("d972-b4-evidence/b4-refinement/v1", 5),
}
GATE_TO_ENTRY = {
    "UNKNOWN_NO_CANONICAL_F6_158_972": "canonical",
    "UNKNOWN_NO_TYPED_FINITE_IMAGE": "finite_image",
    "UNKNOWN_NO_PB4_SEMANTIC_MAP": "pb4",
    "UNKNOWN_NO_FIVE_COFASE_BINDING": "cofaces",
    "UNKNOWN_NO_M_BINDING": "m_pb3",
    "UNKNOWN_NO_KERNEL_CORE_ISOLATED": "kernel_core",
    "UNKNOWN_FACE_CORE_VACUOUS": "face_core",
    "UNKNOWN_NO_FULL_FIBER_COMPLETENESS": "fibers",
    "UNKNOWN_NO_PENTAGON_D_TILDE": "pentagon",
    "UNKNOWN_NO_B4_GT_PAIR": "gt_pair",
}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


class HardeningFailure(ValueError):
    """A fail-closed hardening rejection."""


def compact(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(compact(value)).hexdigest()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise HardeningFailure(message)


def load_json(path: Path, where: str) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise HardeningFailure(f"{where} is not readable JSON: {exc}") from exc


def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def safe_relative(root: Path, value: Any, where: str) -> Path:
    require(isinstance(value, str) and value and not Path(value).is_absolute(),
            f"{where} must be a relative path")
    rel = Path(value)
    require(".." not in rel.parts, f"{where} path escape")
    base = root.resolve()
    candidate = root.joinpath(*rel.parts)
    require(candidate.is_file(), f"{where} file is missing")
    require(not candidate.is_symlink(), f"{where} is a symlink")
    for parent in [candidate, *candidate.parents]:
        if parent == root or parent == base:
            break
        require(not parent.is_symlink(), f"{where} contains a symlink")
    resolved = candidate.resolve()
    require(resolved == base or base in resolved.parents,
            f"{where} resolved outside bundle")
    return candidate


def check_hex(value: Any, where: str) -> str:
    require(isinstance(value, str) and HEX64.fullmatch(value),
            f"{where} is not a lowercase SHA-256")
    return value


def check_contract(path: Path) -> dict[str, Any]:
    require(path.is_file() and not path.is_symlink(),
            "hardening contract is missing or symlinked")
    obj = load_json(path, "hardening contract")
    require(obj.get("schema") == CONTRACT_SCHEMA,
            "hardening contract schema drift")
    require(obj.get("version") == 1, "hardening contract version drift")
    require(obj.get("receipt_schema") == RECEIPT_SCHEMA,
            "hardening receipt schema drift")
    require(obj.get("rho_schema") == RHO_SCHEMA,
            "hardening rho schema drift")
    require(obj.get("rho_meaning_version") == "marked-F2-M-rho-v1",
            "marked-rho meaning version is missing")
    require(obj.get("m_type") == "PB3_NFI_M_NO_B4_STABILITY" and
            obj.get("b4_refinement_type") ==
                "PB4_B4_REFINEMENT_FROM_COFASES",
            "M/B4 refinement type separation is missing")
    require(obj.get("required_markers") == MARKERS,
            "typed marker set is incomplete or reordered")
    require(obj.get("gate_codes") == GATE_CODES,
            "hardening gate order drift")
    require(obj.get("rho_words") == FROZEN_RHO and
            obj.get("rho_words_sha256") == RHO_SHA and
            obj.get("relator_sha256") == RELATOR_SHA,
            "hardening rho/relator binding drift")
    binding = obj.get("canonical_binding")
    require(isinstance(binding, dict), "hardening canonical binding missing")
    expected = {
        "input_sha256": INPUT_SHA,
        "roof_sha256": ROOF_SHA,
        "norm_sha256": NORM_SHA,
        "target_key_digest": TARGET_SHA,
        "word_canonical_sha256": WORD_SHA,
        "generator_count": 6,
        "relator_count": 158,
        "roof_count": 972,
        "unique_norm_count": 486,
    }
    require(all(binding.get(k) == v for k, v in expected.items()),
            "hardening canonical constants drift")
    entries = obj.get("entries")
    require(isinstance(entries, dict) and set(entries) == set(ENTRY_SPECS),
            "hardening entry set drift")
    for name, (schema, count) in ENTRY_SPECS.items():
        spec = entries[name]
        require(isinstance(spec, dict) and spec.get("schema") == schema and
                spec.get("row_count") == count,
                f"hardening entry contract drift: {name}")
    return obj


def check_receipt(receipt: Any, contract: dict[str, Any]) -> None:
    require(isinstance(receipt, dict), "typed receipt is not an object")
    require(receipt.get("schema") == RECEIPT_SCHEMA and
            receipt.get("status") == PROMOTED and
            receipt.get("global_status") == GLOBAL_UNKNOWN and
            receipt.get("finite_scope") is True,
            "typed receipt is not a finite promoted candidate")
    binding = receipt.get("canonical_binding")
    expected = contract["canonical_binding"]
    require(isinstance(binding, dict) and
            all(binding.get(k) == v for k, v in expected.items()),
            "typed receipt canonical binding drift")
    finite = receipt.get("finite_image")
    require(isinstance(finite, dict) and finite.get("rho5") is True and
            finite.get("relators_all_pass") is True and
            finite.get("independent_status") == "B4_A_SIDE_CROSSCHECKED",
            "typed receipt finite image is not independently marked")
    gates = receipt.get("gates")
    require(isinstance(gates, list) and len(gates) == len(GATE_CODES),
            "typed receipt gate list is incomplete")
    seen = []
    for row in gates:
        require(isinstance(row, dict) and row.get("status") == "PASS",
                "typed receipt contains a non-PASS gate")
        seen.append(row.get("code"))
    require(seen == GATE_CODES, "typed receipt gate order/content drift")
    defect = receipt.get("defect_permutation")
    require(isinstance(defect, list) and len(defect) > 1 and
            all(isinstance(x, int) and x >= 1 for x in defect) and
            any(x != i + 1 for i, x in enumerate(defect)),
            "typed receipt lacks a nonidentity defect permutation")
    require(receipt.get("typed_markers") == contract["required_markers"],
            "typed receipt lacks the current marked binding set")
    # A legacy bridge may expose M_binding directly.  M is PB3/PB3-NFI
    # data, so accepting M_binding.B4_stable would be a type error; the B4
    # normality/refinement receipt is required separately below.
    for m_key in ("M_binding", "m_binding"):
        m_value = receipt.get(m_key)
        if isinstance(m_value, dict):
            require(m_value.get("B4_stable") is not True and
                    m_value.get("b4_stable") is not True,
                    "M_binding.B4_stable is a type error")
    require(isinstance(receipt.get("evidence_manifest_path"), str) and
            check_hex(receipt.get("evidence_manifest_sha256"),
                      "evidence_manifest_sha256"),
            "typed receipt lacks a bound evidence manifest")
    bindings = receipt.get("certificate_bindings")
    require(isinstance(bindings, dict) and set(bindings) == set(GATE_CODES),
            "typed receipt lacks per-gate certificate bindings")
    rho_binding = receipt.get("rho_derivation_binding")
    require(isinstance(rho_binding, dict) and
            rho_binding.get("entry") == "rho_derivation" and
            check_hex(rho_binding.get("certificate_sha256"),
                      "rho_derivation_binding.certificate_sha256"),
            "typed receipt lacks marked-rho certificate binding")
    refinement_binding = receipt.get("b4_refinement_binding")
    require(isinstance(refinement_binding, dict) and
            refinement_binding.get("entry") == "b4_refinement" and
            check_hex(refinement_binding.get("certificate_sha256"),
                      "b4_refinement_binding.certificate_sha256"),
            "typed receipt lacks separate B4 refinement binding")


def check_row(kind: str, row: Any, index: int) -> None:
    require(isinstance(row, dict), f"{kind} row {index} is not an object")
    require(row.get("source_index") == index,
            f"{kind} source index gap at {index}")
    row_sha = row.get("row_sha256")
    require(isinstance(row_sha, str) and HEX64.fullmatch(row_sha),
            f"{kind} row {index} digest missing")
    unsigned = dict(row)
    del unsigned["row_sha256"]
    require(row_sha == digest(unsigned), f"{kind} row {index} digest mismatch")
    assertion = row.get("assertion")
    require(isinstance(assertion, dict) and
            isinstance(assertion.get("claim"), str) and
            bool(assertion["claim"]),
            f"{kind} row {index} replay assertion missing")
    # The independent checker does not decide the theorem in ``claim``, but
    # it does require a typed signed-word statement rather than a bare flag.
    lhs = assertion.get("lhs")
    rhs = assertion.get("rhs")
    for word, label in ((lhs, "lhs"), (rhs, "rhs")):
        require(isinstance(word, list) and all(
            isinstance(x, int) and not isinstance(x, bool) and x != 0 and
            abs(x) <= 6 for x in word),
            f"{kind} row {index} assertion {label} is not an F6 word")


def check_evidence_file(root: Path, name: str, entry: dict[str, Any],
                        expected_schema: str, expected_count: int) -> None:
    path = safe_relative(root, entry.get("path"), f"entry {name}")
    actual = file_sha(path)
    require(actual == entry.get("sha256") == check_hex(
        entry.get("sha256"), f"entry {name}.sha256"),
        f"entry {name} byte digest mismatch")
    obj = load_json(path, f"entry {name}")
    require(isinstance(obj, dict) and obj.get("schema") == expected_schema and
            obj.get("status") == "PROVED" and
            obj.get("row_count") == expected_count,
            f"entry {name} proof envelope drift")
    if name == "m_pb3":
        require(obj.get("object_type") == "PB3_NFI_M" and
                obj.get("B4_stable") is not True and
                obj.get("b4_stable") is not True,
                "M evidence must be PB3 NFI and cannot claim B4 stability")
    if name == "b4_refinement":
        require(obj.get("object_type") == "PB4_B4_REFINEMENT" and
                obj.get("source_object_type") != "PB3_NFI_M" and
                obj.get("B4_normal") is True,
                "B4 refinement evidence is not separately typed")
    rows = obj.get("rows")
    require(isinstance(rows, list) and len(rows) == expected_count,
            f"entry {name} row count mismatch")
    require(obj.get("rows_sha256") == digest(rows),
            f"entry {name} collection digest mismatch")
    for i, row in enumerate(rows, 1):
        check_row(name, row, i)


def check_rho_file(root: Path, entry: dict[str, Any], contract: dict[str, Any]) -> None:
    path = safe_relative(root, entry.get("path"), "rho_derivation")
    actual = file_sha(path)
    require(actual == entry.get("sha256") == check_hex(
        entry.get("sha256"), "rho_derivation.sha256"),
        "rho derivation byte digest mismatch")
    obj = load_json(path, "rho derivation")
    require(obj.get("schema") == RHO_SCHEMA and obj.get("status") == "PROVED",
            "marked-rho derivation envelope is missing")
    require(obj.get("meaning_version") == "marked-F2-M-rho-v1" and
            obj.get("markers") == contract["required_markers"] and
            obj.get("source_relator_sha256") == RELATOR_SHA and
            obj.get("rho_words") == FROZEN_RHO and
            obj.get("rho_words_sha256") == RHO_SHA,
            "marked-rho derivation is not bound to the current meaning")
    rows = obj.get("rows")
    require(isinstance(rows, list) and len(rows) == 6,
            "marked-rho derivation must have six rows")
    for i, row in enumerate(rows, 1):
        require(isinstance(row, dict) and row.get("source_index") == i,
                f"marked-rho source index gap at {i}")
        source = row.get("source_word")
        marked = row.get("marked_word")
        for word, label in ((source, "source_word"), (marked, "marked_word")):
            require(isinstance(word, list) and bool(word) and all(
                isinstance(x, int) and not isinstance(x, bool) and x != 0 and
                abs(x) <= 6 for x in word),
                f"marked-rho row {i} {label} is not a signed word")
        row_sha = row.get("row_sha256")
        unsigned = dict(row)
        unsigned.pop("row_sha256", None)
        require(isinstance(row_sha, str) and HEX64.fullmatch(row_sha) and
                row_sha == digest(unsigned),
                f"marked-rho row {i} digest mismatch")
    payload = {"meaning_version": obj["meaning_version"],
               "markers": obj["markers"], "rho_words": obj["rho_words"],
               "rows": rows}
    require(obj.get("derivation_sha256") == digest(payload),
            "marked-rho derivation collection digest mismatch")


def verify(receipt_path: Path, bundle_root: Path,
           contract_path: Path = DEFAULT_MANIFEST) -> dict[str, Any]:
    contract = check_contract(contract_path)
    require(bundle_root.is_dir() and not bundle_root.is_symlink(),
            "bundle root is missing or symlinked")
    receipt = load_json(receipt_path, "typed receipt")
    check_receipt(receipt, contract)
    # Receipt itself must be in the staged bundle; a runner cannot bind a
    # checkout-local receipt to a different artifact root by path trickery.
    receipt_resolved = receipt_path.resolve()
    root_resolved = bundle_root.resolve()
    require(receipt_resolved == root_resolved or
            root_resolved in receipt_resolved.parents,
            "typed receipt is outside bundle root")
    manifest_path = safe_relative(bundle_root,
                                  receipt["evidence_manifest_path"],
                                  "evidence manifest")
    require(file_sha(manifest_path) == receipt["evidence_manifest_sha256"],
            "receipt evidence manifest SHA mismatch")
    evidence = load_json(manifest_path, "evidence manifest")
    require(evidence.get("schema") == EVIDENCE_MANIFEST_SCHEMA and
            evidence.get("status") == "PROVED" and
            evidence.get("meaning_version") == "marked-F2-M-rho-v1" and
            evidence.get("markers") == contract["required_markers"],
            "evidence manifest lacks marked typed binding")
    entries = evidence.get("entries")
    expected_entries = set(ENTRY_SPECS) | {"rho_derivation"}
    require(isinstance(entries, dict) and set(entries) == expected_entries,
            "evidence manifest entry set is incomplete")
    check_rho_file(bundle_root, entries["rho_derivation"], contract)
    require(receipt["rho_derivation_binding"]["certificate_sha256"] ==
            entries["rho_derivation"]["sha256"],
            "receipt rho certificate is not bound to the rho file")
    refinement_manifest_binding = evidence.get("b4_refinement_binding")
    refinement_receipt_binding = receipt["b4_refinement_binding"]
    require(isinstance(refinement_manifest_binding, dict) and
            refinement_manifest_binding.get("entry") == "b4_refinement" and
            refinement_manifest_binding.get("certificate_sha256") ==
                refinement_receipt_binding["certificate_sha256"] and
            refinement_receipt_binding["certificate_sha256"] ==
                entries["b4_refinement"]["sha256"],
            "B4 refinement is not separately bound to its evidence file")
    bindings = receipt["certificate_bindings"]
    manifest_bindings = evidence.get("certificate_bindings")
    require(isinstance(manifest_bindings, dict) and
            set(manifest_bindings) == set(GATE_CODES),
            "evidence manifest certificate binding set is incomplete")
    for code in GATE_CODES:
        entry_name = GATE_TO_ENTRY[code]
        b = bindings[code]
        mb = manifest_bindings[code]
        require(isinstance(b, dict) and b.get("entry") == entry_name and
                check_hex(b.get("certificate_sha256"),
                          f"receipt binding {code}"),
                f"receipt binding malformed: {code}")
        require(isinstance(mb, dict) and mb.get("entry") == entry_name and
                mb.get("certificate_sha256") == b["certificate_sha256"] and
                mb["certificate_sha256"] == entries[entry_name]["sha256"],
                f"manifest certificate binding mismatch: {code}")
        schema, count = ENTRY_SPECS[entry_name]
        check_evidence_file(bundle_root, entry_name, entries[entry_name],
                            schema, count)
    return {
        "schema": "d972-b4-typed-promotion-hardening-result/v1",
        "status": "HARDENED_TYPED_PROMOTION_PASS",
        "receipt_sha256": file_sha(receipt_path),
        "evidence_manifest_sha256": file_sha(manifest_path),
        "required_markers": MARKERS,
        "checked_entries": sorted(expected_entries),
        "global_status": GLOBAL_UNKNOWN,
    }


def _fake_receipt() -> dict[str, Any]:
    binding = {
        "input_sha256": INPUT_SHA, "roof_sha256": ROOF_SHA,
        "norm_sha256": NORM_SHA, "target_key_digest": TARGET_SHA,
        "word_canonical_sha256": WORD_SHA, "generator_count": 6,
        "relator_count": 158, "roof_count": 972,
        "unique_norm_count": 486,
    }
    return {
        "schema": RECEIPT_SCHEMA, "status": PROMOTED,
        "global_status": GLOBAL_UNKNOWN, "finite_scope": True,
        "canonical_binding": binding,
        "finite_image": {"rho5": True, "relators_all_pass": True,
                          "independent_status": "B4_A_SIDE_CROSSCHECKED"},
        "gates": [{"code": code, "status": "PASS"} for code in GATE_CODES],
        "defect_permutation": [2, 1],
        "typed_markers": MARKERS,
        "evidence_manifest_path": "typed-evidence/manifest.json",
        "evidence_manifest_sha256": "0" * 64,
        "certificate_bindings": {
            code: {"entry": GATE_TO_ENTRY[code],
                   "certificate_sha256": "0" * 64}
            for code in GATE_CODES
        },
        "rho_derivation_binding": {"entry": "rho_derivation",
                                    "certificate_sha256": "0" * 64},
        "b4_refinement_binding": {"entry": "b4_refinement",
                                   "certificate_sha256": "0" * 64},
    }


def selftest() -> None:
    # This is the exact adversarial class caught by the new gate: the old
    # producer accepts a positive receipt with arbitrary hex and row shape,
    # but no actual evidence or marked-rho derivation exists.
    contract = check_contract(DEFAULT_MANIFEST)
    with tempfile.TemporaryDirectory(prefix="d972-hardening-") as tmp:
        root = Path(tmp)
        receipt = root / "typed-promotion.json"
        bad_m = _fake_receipt()
        bad_m["M_binding"] = {"status": "PROVED", "B4_stable": True}
        receipt.write_text(json.dumps(bad_m), encoding="utf-8")
        try:
            verify(receipt, root, DEFAULT_MANIFEST)
        except HardeningFailure as exc:
            require("type error" in str(exc),
                    "unexpected M type-confusion rejection")
        else:
            raise AssertionError("M_binding.B4_stable forgery was accepted")
        receipt.write_text(json.dumps(_fake_receipt()), encoding="utf-8")
        try:
            verify(receipt, root, DEFAULT_MANIFEST)
        except HardeningFailure as exc:
            require("evidence manifest" in str(exc),
                    "unexpected receipt-only forgery rejection")
        else:
            raise AssertionError("receipt-only forgery was accepted")
        # A manifest-shaped forgery without the marked rho file must also be
        # rejected before any gate evidence can be considered.
        manifest = root / "typed-evidence" / "manifest.json"
        manifest.parent.mkdir()
        fake = _fake_receipt()
        fake["evidence_manifest_sha256"] = "0" * 64
        fake_entries = {
            name: {"path": "typed-evidence/" + name + ".json",
                   "sha256": "0" * 64}
            for name in (set(ENTRY_SPECS) | {"rho_derivation"})
        }
        manifest.write_text(json.dumps({
            "schema": EVIDENCE_MANIFEST_SCHEMA, "status": "PROVED",
            "meaning_version": "marked-F2-M-rho-v1", "markers": MARKERS,
            "entries": fake_entries,
            "certificate_bindings": {
                code: {"entry": GATE_TO_ENTRY[code],
                       "certificate_sha256": "0" * 64}
                for code in GATE_CODES
            },
            "b4_refinement_binding": {
                "entry": "b4_refinement", "certificate_sha256": "0" * 64
            },
        }), encoding="utf-8")
        fake["evidence_manifest_sha256"] = file_sha(manifest)
        receipt.write_text(json.dumps(fake), encoding="utf-8")
        try:
            verify(receipt, root, DEFAULT_MANIFEST)
        except HardeningFailure as exc:
            require("rho_derivation" in str(exc),
                    "unexpected marked-rho forgery rejection")
        else:
            raise AssertionError("manifest-shaped forgery was accepted")
    print("HARDENING_SELFTEST_PASS receipt_only_forgery=covered marked_rho=required m_type_confusion=covered")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--bundle-root", type=Path)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    args = parser.parse_args(argv)
    if args.self_test:
        selftest()
        return 0
    if not args.verify or args.receipt is None or args.bundle_root is None:
        parser.error("--verify requires --receipt and --bundle-root")
    try:
        result = verify(args.receipt, args.bundle_root, args.manifest)
    except (HardeningFailure, OSError, ValueError) as exc:
        print("HARDENING_UNKNOWN " + str(exc), file=sys.stderr)
        return 2
    print("HARDENING_PASS " + json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

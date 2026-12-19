#!/usr/bin/env python3
"""Fail-closed audit of the arithmetic-image input for the B4 roof.

This is deliberately not a membership classifier.  It checks that the frozen
324-row roof and the K9/S4 finite certificates are internally coherent, then
records whether a typed arithmetic morphism and its image are actually
present.  A finite shadow/kernel certificate is not promoted to an arithmetic
image certificate.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "search/certs/a_ar_membership_audit_v1_20260816.json"

PINNED = {
    "preflight": (
        "search/certs/escape28_preflight_v1r2_20260813.json",
        "50b614660db17a560d2e4ef8fc954dcf23705765cb2d2721d28fe19d15f4ce45",
    ),
    "mainrun": (
        "search/certs/escape28_mainrun_raw_v1_20260813.json",
        "5f0718e4c6a6227aa75126b7a8059077b682e4273100eee7775621cdaa34eb50",
    ),
    "k9": (
        "search/certs/k9_sigma_realization_v2_20260813.json",
        "bd0f36b0cb1e071dafff7db69bd2bd9b6fe077476fc5136939153b28d80e8c67",
    ),
    "s4": (
        "search/certs/s4_settled54_v2_20260812.json",
        "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38",
    ),
    "word_key_producer": (
        "search/d972_b4_word_key_artifact_v2.g",
        "f5d679819cbde91427de9d56baafc5253d01427acc558310c72a3e0288f36759",
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_pinned(name: str) -> tuple[Path, Any]:
    rel, expected = PINNED[name]
    path = ROOT / rel
    actual = sha256(path)
    if actual != expected:
        raise RuntimeError(f"pinned input drift: {rel}: {actual} != {expected}")
    return path, json.loads(path.read_text(encoding="utf-8"))


def pin_source(name: str) -> Path:
    rel, expected = PINNED[name]
    path = ROOT / rel
    actual = sha256(path)
    if actual != expected:
        raise RuntimeError(f"pinned source drift: {rel}: {actual} != {expected}")
    return path


def target_signature(row: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(
        row[key]
        for key in (
            "m",
            "t_index",
            "k3_index",
            "t2_index",
            "k_mod3",
            "k3_m_mod6",
            "t2_m_mod9",
        )
    )


def recursive_key_hits(value: Any, needles: tuple[str, ...], path: str = "") -> list[str]:
    hits: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}" if path else key
            lowered = str(key).lower()
            if any(needle in lowered for needle in needles):
                hits.append(child_path)
            hits.extend(recursive_key_hits(child, needles, child_path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            hits.extend(recursive_key_hits(child, needles, f"{path}[{index}]"))
    return hits


def main() -> int:
    paths: dict[str, str] = {}
    data: dict[str, Any] = {}
    for name in ("preflight", "mainrun", "k9", "s4"):
        path, value = load_pinned(name)
        paths[name] = str(path.relative_to(ROOT)).replace("\\", "/")
        data[name] = value
    producer_path = pin_source("word_key_producer")
    paths["word_key_producer"] = str(producer_path.relative_to(ROOT)).replace("\\", "/")

    pre = data["preflight"]
    raw = data["mainrun"]
    k9 = data["k9"]
    s4 = data["s4"]
    pre_targets = pre["roof"]["targets"]
    raw_targets = raw["roof"]["targets"]
    pre_sigs = [target_signature(row) for row in pre_targets]
    raw_sigs = [target_signature(row) for row in raw_targets]

    checks = {
        "preflight_target_count_324": len(pre_targets) == 324,
        "mainrun_target_count_324": len(raw_targets) == 324,
        "preflight_target_signatures_unique": len(set(pre_sigs)) == 324,
        "mainrun_target_signatures_unique": len(set(raw_sigs)) == 324,
        "preflight_mainrun_target_signatures_equal": pre_sigs == raw_sigs,
        "target_table_digest_equal": (
            pre["roof"]["summary"]["target_table_sha256"]
            == raw["roof"]["summary"]["target_table_sha256"]
        ),
        "full_target_digest_equal": (
            pre["roof"]["summary"]["full_target_table_sha256"]
            == raw["roof"]["summary"]["full_target_table_sha256"]
        ),
        "raw_full_campaign_exhausted": (
            raw["full_campaign"]["evaluated_full_rows"]
            == raw["full_campaign"]["expected_full_rows"]
            == 1_099_008
        ),
        "k9_finite_construction_pass": (
            k9["s1_g9"]["g9_size_ok"]
            and k9["s2_alpha_construction"]["alpha1_is_bijective"]
            and k9["s2_alpha_construction"]["alpha2_is_bijective"]
            and k9["s2_alpha_construction"]["braid_relation_holds_on_generators"]
        ),
        "s4_finite_kernel_scan_pass": (
            s4["a_enumeration_completeness"]["shadow_total"] == 54
            and s4["b_kernel_equality"]["well_defined_count"] == 54
            and s4["b_kernel_equality"]["kernel_trivial_count"] == 54
        ),
        "word_key_artifact_present": (
            ROOT / "search/certs/d972_b4_word_key_artifact_v2.json"
        ).is_file(),
    }

    # Required typed arithmetic input.  The strings below are schema-level
    # names, not claims that a similarly named finite-group field is enough.
    required = {
        "source": "G_Q",
        "target": "GT(M)",
        "map_definition": "a_M = PR_M o Ih",
        "image_subgroup": "A_ar = image(a_M)",
        "row_membership_or_complete_image": "324 target assignments or complete subgroup",
        "field_kernel_or_galois_data": "kernel field and compatible Galois action",
    }
    arithmetic_needles = ("arith", "galois", "ih", "rho", "kernel_field")
    arithmetic_key_hits = {}
    for name in ("preflight", "mainrun", "k9", "s4"):
        hits = recursive_key_hits(data[name], arithmetic_needles)
        arithmetic_key_hits[name] = {"count": len(hits), "sample": hits[:12]}
    # The only hits are finite-computation labels (e.g. image distributions,
    # kernel equality, or source hashes); no certificate exposes the required
    # typed G_Q -> GT(M) morphism and its image.
    typed_map_present = False
    checks["typed_arithmetic_map_present"] = typed_map_present
    checks["complete_A_ar_list_present"] = False
    checks["outside_A_ar_witness_present"] = False

    result = {
        "schema": "b4-a-ar-membership-audit/v1",
        "status": "BLOCKED_UNKNOWN",
        "generated_by": {
            "script": "search/a_ar_membership_audit_v1.py",
            "script_sha256": sha256(Path(__file__).resolve()),
            "python": "3.13",
        },
        "claim": "No arithmetic membership or non-membership is inferred.",
        "universe": {
            "roof_target_rows": 324,
            "target_table_sha256": pre["roof"]["summary"]["target_table_sha256"],
            "full_target_table_sha256": pre["roof"]["summary"]["full_target_table_sha256"],
        },
        "checks": checks,
        "inputs": paths,
        "input_sha256": {name: expected for name, (_, expected) in PINNED.items()},
        "arithmetic_schema_required": required,
        "arithmetic_key_hits_in_frozen_certs": arithmetic_key_hits,
        "missing_morphism": (
            "a_M = PR_M o Ih : G_Q -> GT(M), with its marking, image subgroup "
            "A_ar, and a complete row-level membership witness"
        ),
        "missing_bridge": (
            "compatible rho_9/rho_S4 maps and common-field/compositum data; "
            "K9/S4 finite certificates do not supply this bridge"
        ),
        "provenance_note": (
            "escape28 raw cert explicitly says raw machine values/no type adjudication; "
            "S4 cert is a finite kernel/isolation scan; K9 cert is an abstract finite "
            "automorphism/braid construction. None defines arithmetic image membership."
        ),
    }
    OUT.write_text(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": checks}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

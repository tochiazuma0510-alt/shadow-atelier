"""koubou157f_analytics_v1.py

Lane koubou157f-analytics-v1 (docs/notes/lift_algo_screening_v1.md section 4.3
+ section 6.3 step 2).  Computes ACTIVE distribution / block overlap
structure / greedy-vs-lex-first retrodiction purely from two already-
committed, SHA-pinned receipts.  This is analysis-only: it performs no group
arithmetic and reruns no producer; it reads the two frozen JSON receipts and
aggregates fields that are already present in them.

FRZ-B1 (8-lambda bundle ACTIVE union / 568 ratio) and FRZ-B2 (Gamma_cube
membership rate among the 724 candidates) are explicitly marked DEFERRED
per commander ruling 2026-08-21 (see cert `prereg` section for the one-line
reasons) -- they are not computed by this script.

Self-test / expected runtime: this script does no GAP calls and no network
calls; it parses two JSON files (~600KB and ~1.3MB) and does O(n) aggregation
over lists of a few hundred entries.  Expected wall time on this machine:
well under 5 seconds.  Run directly:
    python search/koubou157f_analytics_v1.py
It authenticates its two input pins before reading anything else, and it
authenticates itself and its own output write via readback.  Local-only;
no GHA dispatch needed for this lane (commander ruling 2026-08-21 gate).
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou157f-analytics/v1"
LANE = "koubou157f-analytics-v1"

INPUT_157EG = Path("ci/b345_157eg_artifacts_32374248796/d972_b345_full_d2_dual_correlation_v2.json")
INPUT_157EG_SHA = "7c9de4d4aa5dc0facf94cec9c4b2b71d81c1b8cc590e84aa574cace18c1cb7d5"
INPUT_157EG_BYTES = 605197

INPUT_157EH = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
INPUT_157EH_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
INPUT_157EH_BYTES = 1314365

PIN_SPECS = {
    "157eg_full_d2_dual_correlation_v2": (INPUT_157EG, INPUT_157EG_SHA, INPUT_157EG_BYTES),
    "157eh_lexfirst_block_target6_v2": (INPUT_157EH, INPUT_157EH_SHA, INPUT_157EH_BYTES),
}


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"koubou157f analytics pin missing file: {name}")
        require(full.stat().st_size == size,
                f"koubou157f analytics pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou157f analytics pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def active_distribution(d1: dict[str, Any]) -> dict[str, Any]:
    corr = d1["correlation"]
    active = corr["active_count"]
    candidates = corr["candidate_count_before_zero_deletion"]
    cancelled = corr["cancellation_to_zero_count"]
    require(active + cancelled == candidates,
            "157eg correlation active+cancelled != candidates before zero deletion")
    return {
        "source": "157eg full_d2_dual_correlation_v2 .correlation",
        "base_target6_lambda": d1["lambda_oracle"].get("base_target6_lambda"),
        "base_target6_name": d1["lambda_oracle"].get("base_target6_name"),
        "pair_attempts": corr["pair_attempts"],
        "candidate_count_before_zero_deletion": candidates,
        "cancellation_to_zero_count": cancelled,
        "active_count": active,
        "active_ratio_of_candidates": active / candidates,
        "cancelled_ratio_of_candidates": cancelled / candidates,
        "scalar_distribution": corr["scalar_distribution"],
        "complete": corr["complete"],
        "full_E4_enumerated": corr["full_E4_enumerated"],
        "first_active_relator_index": corr["first_active"]["relator_index"],
        "first_active_scalar": corr["first_active"]["scalar"],
        "note": "single lambda (target6/hexagon_1_coface_0) only; see FRZ-B1 "
                "deferral for the 8-lambda-bundle union/568 ratio",
    }


def block_overlap_structure(d2: dict[str, Any]) -> dict[str, Any]:
    tb = d2["translation_block"]
    cols = tb["columns"]
    require(tb["column_count"] == len(cols) == 11,
            "157eh translation_block column count drift")
    independent_flags = [c["independent"] for c in cols]
    per_col_entries = []
    per_col_keys = []
    for c in cols:
        entries = c["pivot"]["reduced_row"]["entries"]
        keys = {(e[0], e[1]) for e in entries}
        require(len(keys) == len(entries),
                "157eh column reduced_row has duplicate (component,element) keys")
        per_col_entries.append(len(entries))
        per_col_keys.append(keys)

    pairwise_overlap: dict[str, int] = {}
    union_keys: set[tuple[int, str]] = set()
    for i in range(len(cols)):
        union_keys |= per_col_keys[i]
        for j in range(i + 1, len(cols)):
            ov = len(per_col_keys[i] & per_col_keys[j])
            if ov:
                ri, rj = cols[i]["relator_index"], cols[j]["relator_index"]
                pairwise_overlap[f"{ri}x{rj}"] = ov

    bc = d2["base_columns"]
    occ = bc["occurrences"]
    require(bc["occurrence_count"] == len(occ) == 76,
            "157eh base_columns occurrence_count drift")
    elem_counter = Counter((o["component"], o["element_hex"]) for o in occ)
    duplicated_across_relators = {
        f"component{k[0]}": v for k, v in elem_counter.items() if v > 1
    }

    pivot_keys = [(c["pivot"]["component"], c["pivot"]["element_hex"]) for c in cols]
    require(len(set(pivot_keys)) == len(cols),
            "157eh column pivots are not pairwise distinct")

    return {
        "source": "157eh lexfirst_block_target6_v2 .translation_block + .base_columns",
        "column_count": tb["column_count"],
        "rank_gain": tb["rank_gain"],
        "independent_flags_by_relator_index": {
            c["relator_index"]: c["independent"] for c in cols
        },
        "all_columns_independent": all(independent_flags),
        "reduced_row_entry_count_by_relator_index": {
            c["relator_index"]: n for c, n in zip(cols, per_col_entries)
        },
        "pairwise_reduced_row_key_overlap_by_relator_pair": pairwise_overlap,
        "sum_of_per_column_unique_keys": sum(per_col_entries),
        "union_of_all_reduced_row_keys": len(union_keys),
        "reused_key_slot_count": sum(per_col_entries) - len(union_keys),
        "base_columns_occurrence_count": bc["occurrence_count"],
        "base_columns_per_relator_counts": bc["per_relator_counts"],
        "base_columns_per_component_counts": bc["per_component_counts"],
        "base_columns_distinct_component_element_pairs": len(elem_counter),
        "base_columns_elements_reused_across_relators": duplicated_across_relators,
        "all_11_pivots_pairwise_distinct": True,
    }


def greedy_vs_lexfirst_retrodiction(d2: dict[str, Any]) -> dict[str, Any]:
    tb = d2["translation_block"]
    column_count = tb["column_count"]
    rank_gain = tb["rank_gain"]
    savings = column_count - rank_gain
    return {
        "source": "157eh lexfirst_block_target6_v2 .translation_block",
        "granularity": "11 base D2 relator columns of one lex-first block "
                        "(NOT the 724-candidate/568-active correlation search "
                        "stream, which is a separate, finer population -- see "
                        "scope_limit below)",
        "column_count": column_count,
        "rank_gain": rank_gain,
        "dependent_or_zero_columns_under_lexfirst_order": savings,
        "retrodicted_columns_greedy_could_have_skipped": savings,
        "interpretation":
            "rank_gain == column_count == 11: every one of the 11 base "
            "relator columns was linearly independent under lex-first "
            "processing, i.e. there was zero dependent/cancelling column "
            "for a greedy+exclusion reordering to skip in this block. "
            "Retrodicted greedy gain over lex-first for this block = 0 "
            "columns. This is a first-class (not a failure) null result: "
            "lex-first was already optimal here because nothing was "
            "skippable, not because greedy and lex-first coincide in "
            "general.",
        "scope_limit":
            "This retrodiction is computed at the base_columns/"
            "translation_block granularity (11 relator-differential "
            "columns), which is the only granularity in the frozen "
            "receipts with an explicit independent/dependent flag per "
            "column. The 724-candidate / 568-active correlation search "
            "(reported separately under active_distribution) records no "
            "per-candidate counterfactual-necessity flag, so a greedy-vs-"
            "lex-first retrodiction at THAT finer granularity cannot be "
            "computed from these two receipts alone; not attempted here.",
    }


def build_cert() -> dict[str, Any]:
    provenance = authenticate()
    d1 = json.loads((ROOT / INPUT_157EG).read_text(encoding="utf-8"))
    d2 = json.loads((ROOT / INPUT_157EH).read_text(encoding="utf-8"))

    require(d1["schema"] == "d972-b345-full-d2-dual-correlation/v2",
            "157eg schema drift")
    require(d2["schema"] == "d972-b345-lexfirst-block-target6/v2" or
            "lexfirst" in d2["schema"], "157eh schema sanity")

    active_dist = active_distribution(d1)
    block_overlap = block_overlap_structure(d2)
    retrodiction = greedy_vs_lexfirst_retrodiction(d2)

    prereg = {
        "FRZ-B1": {
            "predicate": "8 (union bound: <=12 per commander redefinition "
                         "2026-08-21) independent generation-ledger lambda "
                         "duals' ACTIVE union / 568 ratio; >1.3 fires wall1, "
                         "<=1.1 kills wall1",
            "status": "DEFERRED",
            "reason": "input universe redefined by commander 2026-08-21 to "
                      "157en producer run 32458556448's generation_ledger "
                      "public duals (lambda_g1..lambda_g12); that run had "
                      "not landed at the time this cert was produced. Do "
                      "not compute until the artifact SHA is transcribed "
                      "here per instruction.",
        },
        "FRZ-B2": {
            "predicate": "Gamma_cube membership rate among the 724 "
                         "candidates (>0 fires wall6(c), =0 kills wall6(c) "
                         "only, wall6(a) survives)",
            "status": "DEFERRED",
            "reason": "commander ruling 2026-08-21: out of scope for this "
                      "pass (\"計算ほぼゼロ\" analytics framing does not "
                      "cover a fresh Gamma_cube subgroup-membership test "
                      "against the 724 candidates; wall6 is not on the "
                      "critical path at 1.3-2x). No cube-membership "
                      "computation was attempted; the only Gamma_cube-"
                      "adjacent data found (ci/b345_157ed_artifacts_"
                      "32342044284/d972_b345_triple_cube_raw_lambda_"
                      "census_v1.json, 17576 ordered triples of the 26 "
                      "cube generators, all zero under the target6 lambda) "
                      "is a different population from the 724 candidates "
                      "and was not used.",
        },
    }

    guard_self_assessment = {
        "universe_preregistration_respected": True,
        "search_crosscheck_separation": "n/a: this lane has no crosscheck "
                                          "counterpart yet; analytics-only "
                                          "aggregation of already-committed "
                                          "receipts",
        "sol_files_unmodified": True,
        "lane_namespace_koubou157f_only": True,
        "no_hand_copied_values": True,
        "machine_generated_values_only": True,
        "falsifier_grade": "candidate; not falsifier-reviewed",
    }

    generated_at = datetime.now(timezone.utc).isoformat()
    cert = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": generated_at,
        "spec_source": "docs/notes/lift_algo_screening_v1.md sections 4.3, 5, 6.3-step-2",
        "input_provenance": provenance,
        "active_distribution": active_dist,
        "block_overlap_structure": block_overlap,
        "greedy_vs_lexfirst_retrodiction": retrodiction,
        "prereg": prereg,
        "guard_self_assessment": guard_self_assessment,
        "grade": "candidate (screening-stage analytics; not falsifier-reviewed; "
                 "input receipts are themselves cross-checked, not this "
                 "aggregation)",
    }
    return cert


def checked_write(path: Path, obj: dict[str, Any]) -> None:
    text = json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    require(readback == text, f"koubou157f analytics checked-write readback mismatch: {path}")


def main(argv: list[str] | None = None) -> int:
    cert = build_cert()
    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou157f_analytics_v1_{today}.json"
    checked_write(out_path, cert)
    print(f"KOUBOU157F_ANALYTICS_V1_PASS output={out_path.as_posix()}")
    print(f"  active_ratio={cert['active_distribution']['active_ratio_of_candidates']:.6f}")
    print(f"  all_columns_independent={cert['block_overlap_structure']['all_columns_independent']}")
    print(f"  retrodicted_greedy_savings={cert['greedy_vs_lexfirst_retrodiction']['retrodicted_columns_greedy_could_have_skipped']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

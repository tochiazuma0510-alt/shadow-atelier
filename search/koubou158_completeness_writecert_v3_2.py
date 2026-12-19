"""koubou158_completeness_writecert_v3_2.py

Produces search/certs/koubou158_completeness_v3.2_<date>.json: v3.1 tasks
1+2 (G12/V2, G11 -- unaffected by this round's repairs) plus the repaired
task 3 (D1 v2: 5 falsifier-mandated repairs applied to both producer and
checker). v3.1 stays frozen.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    v31 = json.loads((ROOT / "search/certs/koubou158_completeness_v3.1_20260822.json").read_text(encoding="utf-8"))
    d1v2 = json.loads((ROOT / "search/certs/koubou158_completeness_d1_v3.2_20260822.json").read_text(encoding="utf-8"))
    checker_v2 = json.loads((ROOT / "crosscheck/check_koubou158_completeness_d1_v2_20260822.json").read_text(encoding="utf-8"))

    cert: dict = {
        "schema": "koubou158-completeness/v3.2",
        "lane": "koubou158-completeness-v0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "supersedes": "search/certs/koubou158_completeness_v3.1_20260822.json (frozen, unchanged); "
                      "earlier v1/v2/v3 certs (frozen, unchanged)",
        "spec_source": "falsifier verdict on v3.1: CONFIRMED (発効維持), 5 "
                       "repairs required before the completeness lane "
                       "closes (commander instruction 2026-08-22, fifth "
                       "followup).",
        "task_1_G12_V2": v31["task_1_G12_V2"],
        "task_2_G11": v31["task_2_G11"],
        "task_3_D1": {
            "design_ref": "one-directional check, DIRECTION CORRECTED "
                          "(repair 4): the map established by the core-11 "
                          "check (R_j(v(a)) = 1 in Phat for all j) is "
                          "psi: P4 -> Phat (Pfp's generators F_k -> "
                          "v_k(a) in Phat), NOT 'theta: Phat -> P4' (the "
                          "earlier, backwards labeling in v3/v3.1's "
                          "prose -- the underlying computation was always "
                          "correct, only the arrow-direction label in the "
                          "prose was wrong).",
            "repairs_applied": {
                "1_phat_relators_receipt_check": d1v2["repair_1_phat_relators_receipt_check"],
                "2_rev_catalogue_self_consistency": d1v2["repair_2_rev_catalogue_self_consistency"],
                "3_abelianization_invariant": d1v2["repair_3_abelianization_invariant"],
                "4_direction_wording": "corrected throughout this cert "
                    "section (design_ref, step5_grading, "
                    "theorem_boundary_final.claim_scope/soundness_"
                    "consequence below) plus Hopf argument elevated to "
                    "load-bearing (see step1_triangle_inversion."
                    "hopf_argument_role_repair_4 below).",
                "5_steps_counter_and_encoding": "steps-counter off-by-one "
                    "fixed in both producer and checker's search "
                    "functions (an early return on discovering an empty "
                    "candidate now reports steps+1). Mojibake sweep: "
                    "checked all existing lane JSON certs "
                    "(search/certs/koubou158_completeness_*.json, "
                    "crosscheck/check_koubou158_completeness_*.json) for "
                    "UTF-8 decode errors and known mojibake byte patterns "
                    "-- none found; all writes already used "
                    "ensure_ascii=False with explicit utf-8 encoding "
                    "throughout this lane, so no field needed rewriting.",
            },
            "step1_triangle_inversion": d1v2["step1_triangle_inversion"],
            "step2_17_words": d1v2["step2_17_words"],
            "step3_free_reduction": d1v2["step3_free_reduction"],
            "step4_pc1_selftest": d1v2["step4_pc1_selftest"],
            "step4_residue_reduction": d1v2["step4_residue_reduction"],
            "step5_grading": d1v2["step5_grading"],
            "wall_seconds": d1v2["wall_seconds"],
            "verdict": "PASS -- 11/11 core words trivial in Phat via "
                      "psi: P4 -> Phat; 6/6 canary closure words trivial; "
                      "all 5 falsifier-mandated repairs applied and "
                      "passing (receipt-checked relators, machine-proved "
                      "REV catalogue, exponent-sum invariant theorem for "
                      "the negative side, corrected direction wording, "
                      "steps-counter fix).",
        },
        "independent_reproduction_gap": v31["independent_reproduction_gap"],
        "independent_checker_python_v1": v31["independent_checker_python"],
        "independent_checker_python_v2": {
            "design_ref": "independent checker re-run with the same 5 "
                          "repairs, own implementation (does not import "
                          "the producer or the v1 checker).",
            "checker_script": "crosscheck/check_koubou158_completeness_d1_v2.py",
            "checker_cert": "crosscheck/check_koubou158_completeness_d1_v2_20260822.json",
            "results": {
                "repair_1_receipt": checker_v2["repair_1_receipt_check"]["all_11_relators_match_receipt"],
                "repair_2_rev": checker_v2["repair_2_rev_self_consistency"]["all_11_match"],
                "repair_3_abelianization": checker_v2["repair_3_abelianization_invariant"]["all_22_rules_preserve_abelianization"],
                "step_a": checker_v2["step_a_w_then_v"]["all_6_match"],
                "step_b": checker_v2["step_b_canary_closure_words"]["all_6_established"],
                "step_c": checker_v2["step_c_core_words"]["all_11_established"],
                "step_d": checker_v2["step_d_bidirectional_selftest"]["bidirectional_pass"],
                "all_pass": checker_v2["all_pass"],
            },
            "verdict": checker_v2["verdict"],
        },
        "theorem_boundary_final": {
            "presentation_completeness_assumed": d1v2["theorem_boundary_update"]["presentation_completeness_assumed"],
            "quotient_direction_certified": d1v2["theorem_boundary_update"]["quotient_direction_certified"],
            "claim_scope": "psi: P4 -> Phat is well-defined (established "
                          "one-directionally, via the core-11 check: "
                          "R_j(v(a)) = 1 in Phat for all 11 of Pfp's "
                          "relators R_j). 'Phat = P4' ((D2), the stronger "
                          "bijective identification) is a SEPARATE "
                          "question -- see open_items_for_next_session "
                          "for its current (closable-but-unclaimed) "
                          "status.",
            "soundness_consequence": "non-membership at Phat propagates "
                                     "upward to P4 via "
                                     "H_1(H;F3) -> H_1(Hhat;F3) surjecting "
                                     "(induced by the psi/theta' pair "
                                     "established here), closing the "
                                     "false-positive path originally "
                                     "flagged by the falsifier (design "
                                     "note section 7.1).",
        },
        "open_items_for_next_session": [
            "(D2): closable but NOT claimed here -- falsifier's own Artin-"
            "representation check found M subset M_true; combined with "
            "this lane's (D1) result (M_true subset M, via psi's "
            "well-definedness), M = M_true (i.e. Phat = P4) appears to "
            "follow. However, Artin representation FAITHFULNESS is "
            "outside the canon this project uses without a literature "
            "pin (mathematician note: Artin 1925/1947, Birman 1974 -- "
            "pin pending). v3.2 records this as CLOSABLE, pending the "
            "literature-gate pin, NOT as an established claim.",
        ],
        "overall_grade": "falsifier verdict on v3.1: CONFIRMED (発効維持), "
                         "5 repairs required and now applied: (1) "
                         "PHAT_RELATORS require-checked against the "
                         "frozen receipt (closes mutant M4's blind spot), "
                         "(2) REV_CATALOGUE self-consistency machine-"
                         "proved (11/11), (3) the vacuous [1]-search "
                         "negative control replaced by a proved "
                         "exponent-sum invariant theorem (22/22 rules "
                         "checked) with [1] and [1,1] as provably-"
                         "nontrivial examples, (4) direction wording "
                         "corrected throughout (psi: P4 -> Phat, not "
                         "theta: Phat -> P4) and the Hopf argument's role "
                         "elevated to load-bearing, (5) steps-counter "
                         "off-by-one fixed, mojibake sweep clean. Both "
                         "producer and the independent checker re-ran "
                         "with all 5 repairs and agree: quotient_"
                         "direction_certified: true, presentation_"
                         "completeness_assumed: false. (D2) recorded as "
                         "closable-pending-literature-pin, not claimed.",
        "raw_inputs": {
            "task_1_2": "search/certs/koubou158_completeness_v3.1_20260822.json",
            "task_3": "search/certs/koubou158_completeness_d1_v3.2_20260822.json",
            "checker_v2": "crosscheck/check_koubou158_completeness_d1_v2_20260822.json",
        },
        "scripts": v31["scripts"] + [
            "search/koubou158_completeness_d1_python_v2.py",
            "crosscheck/check_koubou158_completeness_d1_v2.py",
        ],
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_completeness_v3.2_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"KOUBOU158_COMPLETENESS_V3_2 written: {out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

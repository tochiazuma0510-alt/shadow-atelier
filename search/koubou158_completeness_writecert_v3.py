"""koubou158_completeness_writecert_v3.py

Combines task 1+2 (G12-V2, G11 -- both PASS, from v2) with the corrected
task 3 (D1 -- now PASS, mathematician-approved 17-word/8-rule pipeline)
into search/certs/koubou158_completeness_v3_<date>.json. v2 is frozen
unchanged.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    v2 = json.loads((ROOT / "search/certs/koubou158_completeness_v2_20260822.json").read_text(encoding="utf-8"))
    d1 = json.loads((ROOT / "search/certs/koubou158_completeness_d1_v3_20260822.json").read_text(encoding="utf-8"))

    cert = {
        "schema": "koubou158-completeness/v3",
        "lane": "koubou158-completeness-v0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "supersedes": "search/certs/koubou158_completeness_v2_20260822.json (frozen, unchanged); "
                      "search/certs/koubou158_completeness_v1_20260822.json (frozen, unchanged)",
        "spec_source": "docs/notes/direct_membership_design_v1_addendum_v1_1.md "
                       "section 7, as revised by three rounds of commander/"
                       "mathematician instruction on 2026-08-22: (i) route A "
                       "(kbmag/B4 word problem) dropped for a one-directional "
                       "D1 check; (ii) direction correction (check Pfp's "
                       "relators inside Phat, not vice versa); (iii) the "
                       "17-word/theta'-triangle-inversion pipeline, "
                       "mathematician-approved with refinements (Hopf "
                       "argument for the 6 closure words, RS-determinism "
                       "provenance note, no syntax-match shortcut, "
                       "w-then-v free-reduction verification, bidirectional "
                       "PC-1 self-test, length-budget logging).",
        "task_1_G12_V2": v2["task_1_G12_V2_recheck"],
        "task_2_G11": v2["task_2_G11_closure"],
        "task_3_D1": {
            "design_ref": "one-directional check: theta: Phat -> P4 "
                          "(a_ij -> standard pure-braid sigma-word formula) "
                          "sends Phat's 11 relators to the identity, "
                          "established via the theta'-triangle inversion "
                          "(this implementer's own machine-computed theta' "
                          "values) and Phat's own PC-1 normal form -- NOT "
                          "via B4's word problem / kbmag (dropped).",
            "step1_triangle_inversion": d1["step1_triangle_inversion"],
            "step2_17_words": d1["step2_17_words"],
            "step3_free_reduction": d1["step3_free_reduction"],
            "step4_pc1_selftest": d1["step4_pc1_selftest"],
            "step4_residue_reduction": d1["step4_residue_reduction"],
            "step5_grading": d1["step5_grading"],
            "provenance_note_pitfall_A": d1["provenance_note_pitfall_A"],
            "wall_seconds": d1["wall_seconds"],
            "rewrite_rule_note": "the PC-1 rewriter uses 8 rules total: 4 "
                "derived directly from the FWD conjugation data "
                "(g^-1 h g = W, i.e. Phat's own 11 relators) and 4 more "
                "derived from the REV data (g h g^-1 = W', computed via "
                "GAP's InverseGeneralMapping on the same phi_g "
                "automorphisms already confirmed bijective in G12/V1 -- "
                "search/koubou158_completeness_phiinv_v1.g). The first "
                "implementation (4 rules only) got 9/11 core words stuck; "
                "adding the REV-derived 4 rules resolved all remaining "
                "adjacency patterns. A subsequent search-strategy fix "
                "(proper priority queue on word length instead of a "
                "front/back-insertion heuristic) then resolved the last 2 "
                "stuck words (pfp_relator_5, pfp_relator_10) instantly "
                "(wall_seconds dropped from tens of seconds to 0.01s) -- "
                "both fixes are recorded here as the honest history of "
                "getting task 3 to PASS, not smoothed over.",
            "verdict": "PASS -- 11/11 core words (Pfp's relators, "
                      "substituted via v and reduced in Phat) trivial; "
                      "6/6 canary closure words trivial (matches the Hopf "
                      "argument prediction exactly); PC-1 rewriter "
                      "self-tested bidirectionally before use on the "
                      "residue.",
        },
        "theorem_boundary_final": {
            "presentation_completeness_assumed": d1["theorem_boundary_update"]["presentation_completeness_assumed"],
            "quotient_direction_certified": d1["theorem_boundary_update"]["quotient_direction_certified"],
            "claim_scope": "Phat is a QUOTIENT of P4 (theta: Phat -> P4 "
                          "well-defined, established one-directionally). "
                          "'Phat = P4' ((D2), i.e. theta injective / "
                          "presentation completeness in the strong sense) "
                          "is NOT claimed and remains open -- for paper use "
                          "only, per mathematician grading convention, not "
                          "a precondition for the L1/D18 death certificate.",
            "soundness_consequence": "non-membership at Phat propagates "
                                     "upward to P4 via "
                                     "H_1(H;F3) -> H_1(Hhat;F3) surjecting "
                                     "(induced by theta), closing the "
                                     "false-positive path originally "
                                     "flagged by the falsifier (section "
                                     "7.1: 'kernel of theta nontrivial "
                                     "could make [b] nonzero upstairs "
                                     "without descending').",
        },
        "overall_grade": "task_1 PASS (G12/V2 closed), task_2 PASS (G11 "
                         "closed, literature-free), task_3 PASS (D1 "
                         "established via the mathematician-approved "
                         "17-word pipeline). L1/D18's soundness precondition "
                         "(section 7.1) is now closed: "
                         "quotient_direction_certified: true, "
                         "presentation_completeness_assumed: false. G13 "
                         "(the original 'presentation completeness' open "
                         "item) is CLOSED in the direction that matters "
                         "for soundness (D1); the D2 direction (Phat = P4) "
                         "remains open and unclaimed, as instructed.",
        "raw_inputs": {
            "task_1_2": "search/certs/koubou158_completeness_v2_20260822.json",
            "task_3": "search/certs/koubou158_completeness_d1_v3_20260822.json",
        },
        "scripts": [
            "search/koubou158_completeness_v2_g11g12_v1.g",
            "search/koubou158_completeness_d1_v1.g",
            "search/koubou158_completeness_phiinv_v1.g",
            "search/koubou158_completeness_d1_python_v1.py",
        ],
        "open_items_for_next_session": [
            "independent second-system reproduction of theta' (re-run "
            "search/koubou158_completeness_d1_v1.g's GAP call chain from "
            "a checker, SHA-pinned, per pitfall-A provenance note)",
            "(D2): is theta: Phat -> P4 actually injective (Phat = P4)? "
            "Not attempted this session, not needed for L1/D18 soundness, "
            "flagged for paper-grade completeness only if ever wanted",
        ],
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_completeness_v3_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"KOUBOU158_COMPLETENESS_V3 written: {out_path.as_posix()}")
    print(f"  quotient_direction_certified={cert['theorem_boundary_final']['quotient_direction_certified']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

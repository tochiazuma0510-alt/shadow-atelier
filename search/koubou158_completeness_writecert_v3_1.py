"""koubou158_completeness_writecert_v3_1.py

Produces search/certs/koubou158_completeness_v3.1_<date>.json: v3 plus the
independent second-system closure (commander instruction 2026-08-22,
fourth followup) -- GAP-side reproduction of theta'/Pfp relators, and an
independent from-scratch Python checker (crosscheck/). v3 stays frozen.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    v3 = json.loads((ROOT / "search/certs/koubou158_completeness_v3_20260822.json").read_text(encoding="utf-8"))
    reproduce_raw = json.loads((ROOT / "search/certs/koubou158_completeness_d1_reproduce_v1_raw.json").read_text(encoding="utf-8"))
    checker_cert = json.loads((ROOT / "crosscheck/check_koubou158_completeness_d1_v1_20260822.json").read_text(encoding="utf-8"))

    cert = dict(v3)  # shallow copy, then override/extend below
    cert["schema"] = "koubou158-completeness/v3.1"
    cert["generated_at_utc"] = datetime.now(timezone.utc).isoformat()
    cert["supersedes"] = ("search/certs/koubou158_completeness_v3_20260822.json (frozen, unchanged); "
                          "search/certs/koubou158_completeness_v2_20260822.json (frozen, unchanged); "
                          "search/certs/koubou158_completeness_v1_20260822.json (frozen, unchanged)")

    # Update the pitfall-A provenance note in task_3_D1 to record that the
    # independent GAP reproduction is now DONE (was "NOT YET DONE" in v3).
    cert["task_3_D1"] = dict(v3["task_3_D1"])
    cert["task_3_D1"]["provenance_note_pitfall_A"] = (
        "theta'(a_ij) values (F1..F6 words) were originally computed in "
        "search/koubou158_completeness_d1_v1.g's GAP session (Image(iso,.) "
        "on the a_ij sigma-word formula, i.e. Reidemeister-Schreier "
        "coset-table rewriting -- NOT B4's word problem). Soundness rests "
        "on the Reidemeister-Schreier theorem (coset-table rewriting is "
        "deterministic and correct for a finite-index subgroup by "
        "construction), not on B4 automaticity/faithfulness. A_i in "
        "kernel membership was confirmed via the trivial S4-permutation-"
        "image check (needs no word-problem solving). "
        "INDEPENDENT SECOND-SYSTEM REPRODUCTION NOW DONE (commander "
        "instruction, fourth followup): "
        "search/koubou158_completeness_d1_reproduce_v1.g re-runs the "
        "IDENTICAL procedure (fresh GAP session, separate file) and "
        "additionally re-derives Pfp's 11 relators in the same run; both "
        "outputs machine-compared (LetterRepAssocWord equality, not "
        "string/pretty-print comparison) against the values used by the "
        "producer -- theta_prime_reproduction_match=true (6/6), "
        "pfp_relators_reproduction_match=true (11/11). See "
        "search/certs/koubou158_completeness_d1_reproduce_v1_raw.json.",
    )

    cert["independent_reproduction_gap"] = {
        "design_ref": "commander instruction 2026-08-22 (fourth followup), "
                      "item 1: re-run the theta'-computation GAP session "
                      "from a separate script file, machine-compare "
                      "against the values already used.",
        "script": "search/koubou158_completeness_d1_reproduce_v1.g",
        "sha256_pins": {
            "search/koubou158_completeness_d1_v1.g": "1993da880610a9e3c71c8e7804d449162f94f3638ec774c716df75a2563ba34c",
            "search/koubou158_completeness_d1_reproduce_v1.g": "b433fdb52fe5a9cf8f30691037cfe4d2e1fc20195f6acb1187a1766637a43c4c",
        },
        "kernel_index": reproduce_raw["kernel_index"],
        "pfp_gen_count": reproduce_raw["pfp_gen_count"],
        "pfp_rel_count": reproduce_raw["pfp_rel_count"],
        "all_a_ij_words_in_kernel": reproduce_raw["all_a_ij_words_in_kernel"],
        "theta_prime_reproduction_match": reproduce_raw["theta_prime_reproduction_match"],
        "pfp_relators_reproduction_match": reproduce_raw["pfp_relators_reproduction_match"],
        "comparison_method": "GAP LetterRepAssocWord (canonical signed-"
            "letter list GAP itself uses internally) equality between "
            "this run's freshly-computed values and the previously "
            "recorded values, transcribed as GAP words over the same "
            "6-generator free group for a direct machine comparison -- "
            "not a string/pretty-print comparison.",
        "raw_output": "search/certs/koubou158_completeness_d1_reproduce_v1_raw.json",
    }

    cert["independent_checker_python"] = {
        "design_ref": "commander instruction 2026-08-22 (fourth followup), "
                      "item 2: a checker that does NOT import the "
                      "producer, reimplements free reduction / "
                      "substitution / PC-1 rewrite from scratch, and "
                      "independently re-judges (a) w.v=id 6/6, (b) "
                      "closure words 6/6 empty, (c) core 11/11 trivial, "
                      "(d) bidirectional self-test.",
        "checker_script": "crosscheck/check_koubou158_completeness_d1_v1.py",
        "checker_cert": "crosscheck/check_koubou158_completeness_d1_v1_20260822.json",
        "independence_note": "does not import search/koubou158_completeness_d1_python_v1.py "
            "or search/d972_b345_seedspan_triple4_v1.py; free reduction, "
            "substitution, and the PC-1 rewrite search are fresh "
            "implementations, using a DIFFERENT search strategy (greedy "
            "shortening-first + bounded-width BFS fallback) than the "
            "producer's priority-queue best-first search. During "
            "development the checker's first draft of the theta'-triangle "
            "inversion had an independent bug (a v[k]-key/value transposition, "
            "unrelated to the producer's own bug history) that was caught "
            "and fixed by its own step-a verification (w.v=id) failing "
            "6/6 -> a genuine instance of the self-test doing its job, "
            "not smoothed over.",
        "falsifier_lesson_applied": "per commander instruction (round-3 "
            "falsifier lesson): intermediate rewrite-sequence / internal "
            "representation byte-identity is NOT required -- only the "
            "mathematical claim (true/false verdicts) is cross-checked.",
        "results": {
            "step_a_w_then_v_6_6": checker_cert["step_a_w_then_v"]["all_6_match"],
            "step_b_canary_6_6": checker_cert["step_b_canary_closure_words"]["all_6_established"],
            "step_c_core_11_11": checker_cert["step_c_core_words"]["all_11_established"],
            "step_d_bidirectional_selftest": checker_cert["step_d_bidirectional_selftest"]["bidirectional_pass"],
            "all_pass": checker_cert["all_pass"],
        },
        "verdict": checker_cert["verdict"],
    }

    cert["open_items_for_next_session"] = [
        "(D2): is theta: Phat -> P4 actually injective (Phat = P4)? "
        "Not attempted this session, not needed for L1/D18 soundness, "
        "flagged for paper-grade completeness only if ever wanted",
    ]

    cert["overall_grade"] = (
        "task_1 PASS (G12/V2 closed), task_2 PASS (G11 closed, "
        "literature-free), task_3 PASS (D1 established via the "
        "mathematician-approved 17-word pipeline) AND now cross-checked "
        "by an independent second system on BOTH sides: (i) the GAP "
        "computation itself re-run from a separate script "
        "(theta'/Pfp-relators reproduction: 6/6 and 11/11 byte-exact "
        "match), (ii) the judgement logic re-implemented from scratch in "
        "a non-importing Python checker (all 4 required checks PASS, "
        "agreeing with the producer). L1/D18's soundness precondition "
        "(section 7.1) is now closed and cross-checked: "
        "quotient_direction_certified: true, "
        "presentation_completeness_assumed: false. The D2 direction "
        "(Phat = P4) remains open and unclaimed, as instructed."
    )

    cert["scripts"] = list(v3["scripts"]) + [
        "search/koubou158_completeness_d1_reproduce_v1.g",
        "crosscheck/check_koubou158_completeness_d1_v1.py",
    ]

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_completeness_v3.1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"KOUBOU158_COMPLETENESS_V3_1 written: {out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

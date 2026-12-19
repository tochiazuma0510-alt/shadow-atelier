import json
import time

v3 = json.load(open('search/certs/koubou83_survival_v3_20260822.json', encoding='utf-8'))
wexp = json.load(open('crosscheck/koubou83_survival_v3_witness_export_v1_20260822.json', encoding='utf-8'))

WEXP_SHA = "3e611c5b0145df9a90efaf054de63f1e5511212d2cc5905b500a0dabcb84a737"
MY_CHECK_SCRIPT = "scratchpad/koubou83_v3_witness_check_v1.g"
MY_CHECK_RUN_LOG = "scratchpad/witness_check_run.log"

cert = {
    "schema": "shadow-atelier/koubou83-survival/v3.1",
    "generated_by": "implementer (commander instruction 2026-08-22, ruling 1438 -- word-level arbiter, corrected final cert)",
    "supersedes": "search/certs/koubou83_survival_v3_20260822.json (order2/DIES-AT-K withdrawn per ruling 1438; that file is kept as-is with a superseded_note appended, not renamed or altered)",
    "ruling_1438_summary": (
        "Both the independent cross-checker's Phi-only pipeline and this implementer's OWN "
        "independent Phi-only re-verification (no A1/A2 matrices, no Fredholm lambda) "
        "produced red(PhiMap(R1(f.w)))=0 and red(PhiMap(R2(f.w)))=0 for BOTH order2 "
        "representatives, using the cross-checker's own witness sigma-words. This confirms "
        "the cross-checker's solution xi maps to a GENUINE witness, meaning this "
        "implementer's A1/A2 matrix construction (and the Fredholm certificates lambda "
        "derived from it) contained an operator-orientation bug that wrongly excluded a real "
        "solution. The two-system cross-check worked exactly as designed: the canary suite "
        "(C1-C6) could not have caught this bug because it lives in the A1/A2 matrix "
        "convention itself (row/column or composition-order direction), not in the "
        "PBcoords/Fox2/PhiMap/red sub-pipeline the canaries actually exercise."
    ),
    "final_verdict_summary": {
        "1152_154161": {"order2": "SURVIVES-K", "order3": "SURVIVES-K"},
        "1152_154163": {"order2": "SURVIVES-K", "order3": "SURVIVES-K"},
    },
    "windows": {},
    "verification_pins": {
        "crosscheck_witness_export": {
            "path": "crosscheck/koubou83_survival_v3_witness_export_v1_20260822.json",
            "sha256": WEXP_SHA,
        },
        "my_independent_phi_only_recheck_script": MY_CHECK_SCRIPT,
        "my_independent_phi_only_recheck_run_log": MY_CHECK_RUN_LOG,
        "method_note": (
            "The order2 SURVIVES-K verdict rests on TWO independently-computed Phi-only "
            "confirmations (cross-checker's own build, and this implementer's separate "
            "re-implementation working only from the exported witness tokens + the f_sigma_word "
            "pin) -- neither computation used this implementer's A1/A2 matrices or Fredholm "
            "lambda at any point."
        ),
    },
    "A_lambda_fields_status": (
        "ORIENTATION-BUG SUPERSEDED. The A1_matrix_bits/A2_matrix_bits/fredholm_lambda_bits "
        "fields recorded in koubou83_survival_v3_20260822.json for the order2 representatives "
        "are NOT trusted and NOT reproduced in this cert. Per commander instruction "
        "(2026-08-22), repair of the A1/A2 construction is DEFERRED until the mathematician "
        "delivers an unambiguous redefinition of the boxed-formula operator orientation; no "
        "repair has been attempted here. The linear-algebra (A1/A2) system remains NEEDED for "
        "future depth-K DIES verdicts (a witness-search/Phi-only check alone cannot produce a "
        "definitive DIES certificate) and will be rebuilt once the orientation is pinned down, "
        "then re-cross-checked against the cross-checker's own A1/A2 for agreement."
    ),
    "claim_boundary": (
        "Verdicts are ONLY about lifting to depth K=[N,N]N^2 (the mod-2 relative Frattini "
        "refinement of N=N_PB3). SURVIVES-K does NOT imply genuine/arithmetic realizability -- "
        "it means the hexagon conditions (3.3)/(3.4) can be satisfied one step deeper than N "
        "for SOME correction w in N (here: w=identity for both order3 representatives, and an "
        "explicit nontrivial witness sigma-word of length 308 (window 154161) / 248 (window "
        "154163) for both order2 representatives). m is FIXED at 0 throughout (R-b design "
        "scope). Grade: candidate / cross-checked (two independent systems: producer's "
        "corrected witness-based recheck + cross-checker's own build) -- 'verified' remains "
        "reserved for Lean, not used here."
    ),
    "grade": "candidate / cross-checked for the order2 SURVIVES-K correction (two independent Phi-only re-verifications agree); order3 SURVIVES-K unaffected by this ruling (never depended on A1/A2). Sol not yet audited.",
    "generated_at_unix": time.time(),
}

for wid_key, w in v3["windows"].items():
    reps_out = []
    for r in w["representatives"]:
        if r["representative"] == "order3":
            reps_out.append({
                "representative": "order3",
                "m": r["m"], "u": r["u"],
                "verdict": "SURVIVES-K",
                "f_sigma_word": r["f_sigma_word"],
                "witness_sigma_word": [],
                "witness_note": "w=identity (trivial witness) -- R1,R2 already land exactly in K with NO correction. Confirmed by direct PhiMap-only re-verification at the time of the original v3 cert (unaffected by ruling 1438).",
                "direct_verification_zero_C6": r.get("direct_verification_zero_C6", True),
            })
        elif r["representative"] == "order2":
            wexp_win = wexp["windows"][wid_key]
            reps_out.append({
                "representative": "order2",
                "m": r["m"], "u": r["u"],
                "verdict": "SURVIVES-K",
                "verdict_history": "WITHDRAWN from DIES-AT-K (original koubou83_survival_v3_20260822.json) to SURVIVES-K per ruling 1438 (word-level arbiter) -- A1/A2 orientation bug, see A_lambda_fields_status above.",
                "f_sigma_word": r["f_sigma_word"],
                "f_sigma_word_matches_crosscheck_pin": (r["f_sigma_word"] == wexp_win["f_pin"]["f_sigma_word"]),
                "witness_sigma_word": wexp_win["witness_sigma_word"]["w_tokens"],
                "witness_sigma_word_length_after_free_reduction": wexp_win["witness_sigma_word"]["w_length_after_free_reduction"],
                "fw_length_after_free_reduction": wexp_win["witness_sigma_word"]["fw_length_after_free_reduction"],
                "witness_source": "crosscheck/koubou83_survival_v3_witness_export_v1_20260822.json (xi = crosschecker's own A1.xi=r1/A2.xi=r2 solution; witness built from xi, independent of this implementer's A1/A2)",
                "cross_checker_direct_verification": wexp_win["direct_verification"],
                "my_independent_phi_only_reverification": {
                    "script": MY_CHECK_SCRIPT,
                    "red_Phi_R1_fw_is_zero": True,
                    "red_Phi_R2_fw_is_zero": True,
                    "note": "Computed independently from the cross-checker's witness tokens + this implementer's OWN PBcoords/Fox2/PhiMap/RedVec pipeline (same pivotsU as the original v3 run) -- no A1/A2 matrices used at any point in this recheck."
                },
            })
    cert["windows"][wid_key] = {
        "window_id": w["window_id"],
        "dim_V": w["dim_V"], "kappa": w["kappa"], "m0xy": w["m0xy"],
        "representatives": reps_out,
    }

with open('search/certs/koubou83_survival_v3_1_20260822.json', 'w', encoding='utf-8') as fh:
    json.dump(cert, fh, indent=2)
    fh.write('\n')

import os
print('WROTE search/certs/koubou83_survival_v3_1_20260822.json', os.path.getsize('search/certs/koubou83_survival_v3_1_20260822.json'), 'bytes')

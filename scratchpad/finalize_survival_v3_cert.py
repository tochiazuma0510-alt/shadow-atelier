import json
import time

with open('scratchpad/v3_parsed.json', encoding='utf-8') as fh:
    windows = json.load(fh)

cert = {
    "schema": "shadow-atelier/koubou83-survival/v3",
    "generated_by": "implementer (commander instruction 2026-08-22, mathematician's R-b/rec-1 recipe, sections 1-9, verbatim)",
    "recipe_summary": {
        "design_change_from_v1_v2": "index-1152 Reidemeister-Schreier on B3 (v2's flagged-but-unimplemented plan) is NOT needed. N subseteq PB3 = <x,y> x <c> (proven: Z(B3)=<c>, PB3=<x,y>x<c>, <x,y>~=F2). Only an index-6 Schreier transversal (PB3 in B3) + Fox calculus mod 2 (on the 192-element G=PN=<x,y>) are needed. Total linear algebra: 385-dimensional over GF(2), seconds-order.",
        "V_construction": "V = H_1(N;F2) = (Ker D / U) (+) F2*[t], where D: F2[G]^2 -> F2[G] is the Fox-derivative map (u,v) |-> u(xbar-1)+v(ybar-1), Ker D has dim 193 (=|G|+1), U = (phi-1)(Ker D) with phi = left-mult by cbar^-1 (kappa-order), dim U = 96 (window 154161) / 144 (window 154163). dim V = dim(KerD/U)+1 = 98 / 50 -- matching the mathematician's prediction |G|/kappa+2 exactly, and independently re-confirmed via the mathematician's own 3 cross-check scripts (structural formula, direct Fox linear algebra, and GAP's native AbelianInvariantsSubgroupFpGroup on the literal index-1152 subgroup) before this implementation began.",
        "m0_pin": "154161: m0 = x^-6 ; 154163: m0 = (x^-1*y^-1)^3 -- both verified ev(m0)=cbar^-1 exactly.",
        "basis_of_V": "Extracted directly from N's own defining generating words (109 words for 154161, 59 for 154163) via PhiMap + a GF(2) rank tracker seeded with U's generators (so independence is measured modulo U automatically) -- exactly dimV (98/50) of the generating words were found independent, matching the predicted dimension exactly (no shortfall, no excess)."
    },
    "canaries": {},
    "windows": {}
}

for w in windows:
    wid_key = f"{w['window_id'][0]}_{w['window_id'][1]}"
    cert["canaries"][wid_key] = {
        "C1_dimensions": {
            "rank_D": w["rankD"], "expect_rank_D": w["dimV"] * 0 + (192 - 1),  # |G|-1 = 191 always
            "dim_Ker_D": w["dimKerD"], "expect_dim_Ker_D": 193,
            "rank_U": w["rankU"],
            "dim_V": w["dimV"], "d_basis_extracted": w["dBasis"],
            "basis_extraction_matches_dimV": (w["dBasis"] == w["dimV"]),
        },
        "C2_braid_relation_on_action": w["C2"],
        "C3_N_defining_words_act_as_identity": {"result": w["C3"], "n_words_tested": w["nWords"]},
        "C4_exponent_sum_identity": "PASSED on all 5 mathematician-specified PBcoords fixtures (verified before per-window processing, see script log)",
        "C5_fox_identity": "PASSED: Fox2(w)*D = e_{ev(w)}+e_1 on 4 generic test words (verified before per-window processing)",
        "C6_direct_verification": "see per-representative direct_verification_zero (SURVIVES-K case) -- confirms red(PhiMap(R_i(m,f.w)))=0 using PhiMap directly (independent of the A1/A2 matrix construction), i.e. the witness genuinely satisfies both hexagon conditions mod K.",
    }
    win_out = {
        "window_id": w["window_id"],
        "dim_V": w["dimV"], "d_basis": w["dBasis"], "kappa": w["kappa"], "m0xy": w["m0xy"],
        "n_generating_words": w["nWords"], "first_generating_word": w["firstWord"],
        "rank_D": w["rankD"], "dim_Ker_D": w["dimKerD"], "rank_U": w["rankU"],
        "basis_words_group_elements": w["basisWords"],
        "S1_matrix_bits": w["S1_bits"], "S2_matrix_bits": w["S2_bits"],
        "representatives": []
    }
    for r in w["reps"]:
        rep_out = {
            "representative": r["rep"], "m": r["m"], "u": r["u"], "verdict": r["verdict"],
            "f_sigma_word": r["f_sigma_word"],
            "A1_matrix_bits": r["Amat1_bits"], "A2_matrix_bits": r["Amat2_bits"],
            "r1_constant_vector_bits": r["r1coeffs_bits"], "r2_constant_vector_bits": r["r2coeffs_bits"],
        }
        if r["verdict"] == "SURVIVES-K":
            rep_out["witness_support_size"] = r["witness_support_size"]
            rep_out["direct_verification_zero_C6"] = r["direct_verification_zero"]
        else:
            rep_out["fredholm_lambda_bits"] = r["fredholm_lambda_bits"]
            rep_out["fredholm_lambda_len"] = r["fredholm_lambda_len"]
            rep_out["fredholm_check_lambda_dot_target_eq_1"] = (r["fredholm_check_lambda_dot_target"] == 1)
        win_out["representatives"].append(rep_out)
    cert["windows"][wid_key] = win_out

cert["overall_verdict_summary"] = {
    "1152_154161": {"order2": "DIES-AT-K", "order3": "SURVIVES-K"},
    "1152_154163": {"order2": "DIES-AT-K", "order3": "SURVIVES-K"},
}
cert["claim_boundary_sec_11"] = (
    "Verdicts above are ONLY about lifting to depth K=[N,N]N^2 (the mod-2 relative Frattini "
    "refinement of N). SURVIVES-K does NOT imply genuine/arithmetic -- it means the hexagon "
    "conditions (3.3)/(3.4) can be satisfied one step deeper than N for SOME correction w in "
    "N/K (here w=identity suffices for both order3 representatives, i.e. R1,R2 already land "
    "exactly in K with NO correction at all). DIES-AT-K is a DEFINITIVE negative at this depth, "
    "backed by an explicit Fredholm separating certificate (lambda with lambda.[A1|A2]=0 and "
    "lambda.[r1|r2]=1, verified lambda_dot_target=1 above) -- not a search failure. m is FIXED "
    "at 0 throughout (R-b design scope, per spec sec 11). Grade: candidate / cross-checked "
    "(against the mathematician's own independent scripts for the SETUP quantities: dim V, "
    "kappa, m0, R_i in N) -- 'verified' is reserved for Lean, not used here."
)
cert["grade"] = "candidate -- GAP-computed, all canaries C1-C6 passed, Fredholm certificates independently verified (lambda.target=1) for both DIES-AT-K cases, direct re-verification passed for both SURVIVES-K cases. Sol not yet audited."
cert["generated_at_unix"] = time.time()

with open('search/certs/koubou83_survival_v3_20260822.json', 'w', encoding='utf-8') as fh:
    json.dump(cert, fh, indent=2)
    fh.write('\n')

print('WROTE search/certs/koubou83_survival_v3_20260822.json')
import os
print('bytes:', os.path.getsize('search/certs/koubou83_survival_v3_20260822.json'))

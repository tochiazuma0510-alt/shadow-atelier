#!/usr/bin/env python3
"""crosscheck/check_koubou158_L3_bulk162_v1.py

Independent second-system cross-check of implementation A's bulk162 L3
result (search/certs/koubou158_L3_bulk162_v1_20260822.json: 144/162
branches non_member_at_L3 at j=4, 18 member). Commander instruction
2026-08-22.

Reuses THIS SESSION'S OWN crosscheck building blocks (crosscheck/
check_koubou158_L3_radical_v1.py: weight-function verification,
Ij-basis/projection, Pi4[3] enumeration, relator-gradient extraction,
Delta/Schreier construction) -- NOT A's code, which was not opened.

KEY STRUCTURAL FACT (independently confirmed by inspecting how b' is
defined per branch): each of the 162 branches (roof_index in 0..5,
correction_index in 0..26) uses a DIFFERENT candidate_word = roof_word +
correction_word, which changes target6's OWN base gradient nabla_b (via
Cbar and the F-nodes inside target6_expr) -- but does NOT change:
  - the 11 relator gradients (base_columns.occurrences are evaluated on
    bare generators, never through candidate_word) -- so im(D2bar) mod I^4
    is BRANCH-INDEPENDENT, built ONCE and reused for all 162 branches.
  - the Schreier generator WORDS themselves (Delta is built from x0,y0,z0
    evaluated directly via e4.eval, never through candidate_word) -- so
    the SET of words c to evaluate Sigma(c) for is also branch-independent;
    only the VALUES Sigma(c) = target6_expr.grad_delta(e4,c) depend on the
    branch (since target6_expr's Cbar/F-nodes use candidate_word).
This lets the expensive part (im(D2bar) mod I^4, ~11*59049 direct
enumeration) run exactly once; the per-branch cost is only ~28
grad_delta evaluations + a cheap rank-tracker extension (via a shallow
copy of the shared base tracker's pivot dict, safe because F3RankTracker
.add() never mutates an EXISTING pivot's row dict in place, only ever
adds brand-new entries to self.pivots).

DEPTH-SUFFICIENCY CAUTION (commander's own warning, "producer 側の深さ
計測バグと同種の罠に注意"): this script tests ONLY j=4 for all 162
branches, matching A's own j_fixed=4 choice -- it does NOT independently
re-run the full j=2,3,4,... ladder for every branch (that would multiply
the already-expensive one-time im(D2bar) construction by as many distinct
j values, infeasible in this session's time budget). Confidence that j=4
is the RIGHT depth to compare at rests on this session's OWN separate
single-target crosscheck (crosscheck/check_koubou158_L3_radical_v1.py),
which independently reproduced the j=2,3 YES / j=4 NO progression for
target6 at branch pi0 specifically -- this is disclosed, not silently
assumed to generalize.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))
sys.path.insert(0, str(REPO_ROOT / "crosscheck"))

import koubou158_sweep_v2 as sw
import koubou158_sigma_image_v1 as si
import check_koubou158_L3_radical_v1 as l3

CERT_DIR = REPO_ROOT / "search" / "certs"
CROSSCHECK_CERT_DIR = REPO_ROOT / "crosscheck" / "verdicts"
J_FIXED = 4


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def build_target6_expr_with_word(fixed_word):
    f_xy = sw.F(tuple(l3.X0), tuple(l3.Y0), tuple(fixed_word))
    f_xz = sw.F(tuple(l3.X0), tuple(l3.Z0), tuple(fixed_word))
    f_yz = sw.F(tuple(l3.Y0), tuple(l3.Z0), tuple(fixed_word))
    return sw.paper_product([f_xy, sw.Inv(f_xz), f_yz])


def main():
    t0 = time.time()
    e4, colgen, q3 = sw.load_e4_checked()

    weight_check = l3.verify_weight_function(q3)
    weights = weight_check["weights"]

    delta_order, schreier_words = l3.build_delta_schreier_pc(e4)
    n_Delta = len(delta_order)

    canary_check = l3.run_universal_canary(e4, schreier_words)
    print(f"canary D1([c]_t)=cbar-1=0: checked={canary_check['n_checked']} "
          f"violations={canary_check['n_violations']}", flush=True)
    fixture_check = l3.run_regression_fixture_c2(e4, schreier_words)
    print(f"regression fixture c[2]=xy^3x^-1: match_xy={fixture_check['match_xy']} "
          f"match_xz={fixture_check['match_xz']} match_yz={fixture_check['match_yz']}", flush=True)
    linking_check = l3.run_linking_identity_check(e4, schreier_words)
    print(f"linking identity production(c)=translate(bare_yz-bare_xz,Cbar')+bare_xy: "
          f"{linking_check['n_checked']-linking_check['n_violations']}/{linking_check['n_checked']} match", flush=True)

    monomials, index = l3.build_Ij_basis(J_FIXED, weights)
    dim_Lambda_over_Ij = 6 * len(monomials)
    print(f"j={J_FIXED} dim(Lambda/I^j)={dim_Lambda_over_Ij} |Delta|={n_Delta} "
          f"n_schreier={len(schreier_words)}", flush=True)

    relator_gradients = l3.build_relator_gradients(colgen)
    all_group_elts = l3.enumerate_pi4_3()
    require(len(all_group_elts) == 59049, "expected |Pi4[3]|=59049")

    t_imd2 = time.time()
    base_tracker = sw.F3RankTracker()
    n_translate_cols = 0
    for k, vk in relator_gradients.items():
        for g in all_group_elts:
            translated = {}
            for (comp, pcvec), coeff in vk.items():
                new_pc = e4.pc.mul(g, pcvec)
                translated[(comp, new_pc)] = (translated.get((comp, new_pc), 0) + coeff) % 3
            base_tracker.add(l3.project_vec_to_Ij(translated, index))
            n_translate_cols += 1
    rank_imD2 = base_tracker.rank
    print(f"im(D2bar) mod I^{J_FIXED} built: {n_translate_cols} translate columns, "
          f"rank={rank_imD2} ({time.time()-t_imd2:.1f}s)", flush=True)

    roof_rows = q3["canonical_roof_powers"]["rows"]
    correction_records = q3["correction_fibre"]["records"]
    require(len(roof_rows) == 6 and len(correction_records) == 27, "axis size drift")

    per_branch = []
    for roof_index in range(6):
        roof_w = roof_rows[roof_index]["word"]
        for correction_index in range(27):
            tb = time.time()
            corr_w = correction_records[correction_index]["word"]
            candidate_word = sw.reduce_word(list(roof_w) + list(corr_w))
            branch_expr = build_target6_expr_with_word(candidate_word)

            nabla_b_branch = branch_expr.grad_base(e4)
            nabla_b_pc = l3.collapse_e4_vec_to_pc(nabla_b_branch)
            target_proj = l3.project_vec_to_Ij(nabla_b_pc, index)

            tracker = sw.F3RankTracker()
            tracker.pivots = dict(base_tracker.pivots)  # cheap shallow copy, safe (see docstring)
            for c in schreier_words:
                sigma = branch_expr.grad_delta(e4, c)
                sigma_pc = l3.collapse_e4_vec_to_pc(sigma)
                tracker.add(l3.project_vec_to_Ij(sigma_pc, index))

            phi_maybe = tracker.separator_for(target_proj)
            non_member = phi_maybe is not None
            branch_id = f"r{roof_index}_c{correction_index}"
            per_branch.append({
                "branch_id": branch_id, "roof_index": roof_index, "correction_index": correction_index,
                "non_member_at_L3": non_member, "wall_seconds": time.time() - tb,
            })
            print(f"  {branch_id}: non_member_at_L3={non_member} ({time.time()-tb:.2f}s)", flush=True)

    n_non_member = sum(1 for b in per_branch if b["non_member_at_L3"])
    n_member = len(per_branch) - n_non_member
    my_member_ids = sorted(b["branch_id"] for b in per_branch if not b["non_member_at_L3"])
    my_non_member_ids = sorted(b["branch_id"] for b in per_branch if b["non_member_at_L3"])

    cert = {
        "schema": "shadow-atelier/koubou158-L3-bulk162-crosscheck/v1",
        "generated_by": "crosscheck/check_koubou158_L3_bulk162_v1.py",
        "generated_at_unix": time.time(),
        "j_fixed": J_FIXED,
        "depth_sufficiency_caution": (
            "this script tests ONLY j=4 for all 162 branches (matching A's own j_fixed=4), and "
            "does NOT independently re-run the full j-ladder per branch -- confidence that j=4 is "
            "the right depth rests on this session's SEPARATE single-target crosscheck "
            "(crosscheck/check_koubou158_L3_radical_v1.py), which independently reproduced "
            "target6-at-pi0's j=2,3 YES / j=4 NO progression. Not silently assumed to generalize "
            "to all 162 branches."
        ),
        "bug_history_CV9_2026_08_22": {
            "root_cause_CV9_falsifier_ruling": "the E4->Ebar fiber-collapse dict-comprehensions "
                "(nabla_b_pc, sigma_pc) OVERWROTE same-(comp,pcvec) keys instead of summing mod 3, "
                "found via the single-target crosscheck's j=2 rank_V=6 vs A's rank_V=0 mismatch and "
                "the diag_sigma_schreier_v1.py leak test (25/28 spurious gr^1 leaks). Fixed here by "
                "reusing l3.collapse_e4_vec_to_pc() (accumulate mod 3, drop zeros) for both "
                "nabla_b_pc and sigma_pc.",
            "superseded_by_this_run": "the FIRST bulk162 run (pre-fix) was discarded per CV-9 "
                "falsifier ruling 2026-08-22 without being published -- this cert is the first "
                "post-fix run.",
        },
        "universal_canary_D1": canary_check,
        "regression_fixture_c2_mathematician_closed_form": fixture_check,
        "linking_identity_bare_to_production": linking_check,
        "weight_function_independent_verification": weight_check,
        "n_Delta": n_Delta, "n_schreier_generators": len(schreier_words),
        "dim_Lambda_over_Ij": dim_Lambda_over_Ij,
        "im_D2bar_translate_columns": n_translate_cols, "rank_imD2bar_alone": rank_imD2,
        "n_branches_total": len(per_branch),
        "n_member_at_L3": n_member, "n_non_member_at_L3": n_non_member,
        "member_at_L3_branch_ids": my_member_ids,
        "per_branch": per_branch,
        "wall_seconds": time.time() - t0,
    }

    a_path = CERT_DIR / "koubou158_L3_bulk162_v1_20260822.json"
    comparison = {"a_cert_path": str(a_path.relative_to(REPO_ROOT)).replace("\\", "/")}
    if a_path.exists():
        a = json.loads(a_path.read_text(encoding="utf-8"))
        a_member_ids = sorted(a["member_at_L3_branch_ids"])
        comparison["a_n_member_at_L3"] = a["n_member_at_L3"]
        comparison["a_n_non_member_at_L3"] = a["n_non_member_at_L3"]
        comparison["my_n_member_at_L3"] = n_member
        comparison["my_n_non_member_at_L3"] = n_non_member
        comparison["member_id_sets_identical"] = (my_member_ids == a_member_ids)
        comparison["only_in_A_member_set"] = sorted(set(a_member_ids) - set(my_member_ids))
        comparison["only_in_mine_member_set"] = sorted(set(my_member_ids) - set(a_member_ids))
        comparison["144_18_split_matches"] = (comparison["member_id_sets_identical"]
                                               and n_member == a["n_member_at_L3"])
    cert["comparison_vs_implementation_A"] = comparison

    CROSSCHECK_CERT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = CROSSCHECK_CERT_DIR / f"koubou158_L3_bulk162_crosscheck_v1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}", flush=True)
    print(f"comparison: {json.dumps({k: v for k, v in comparison.items() if 'only_in' not in k})}", flush=True)
    return cert


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

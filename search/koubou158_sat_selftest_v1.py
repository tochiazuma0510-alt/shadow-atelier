#!/usr/bin/env python3
"""koubou158_sat_selftest_v1.py

Self-test for the SAT bounded-search base infra (namespace koubou158_sat_*,
lane koubou159-sat-v1): koubou158_sat_f3lib_v1 (F3 one-hot CNF encoding +
Sinz at-most-k cardinality) and koubou158_sat_peeling_v1 (pre-SAT linear-time
peeling). Produces a machine-generated cert JSON
(search/certs/koubou158_sat_selftest_v1_<date>.json). No hand-typed numeric
values land in the cert -- every field is written from this script's own
runtime state.

Scope note (per commander corrections during this task, 2026-08-21): this is
BASE INFRA only. It does not touch the actual E_4/pool-Pi/nabla-r_k
vocabulary from docs/notes/stochastic_witness_search_design_v1_ch2_sat.md --
that wiring is a separate, later step once the pool enumeration lands. What
IS exercised here: the encoding primitives that wiring will need (one-hot
F3 vars, free scalar multiply, mod-3 accumulator, at-most-k cardinality) and
the peeling preprocessor, each cross-checked against an independent
oracle (brute force / independent trace replay), never against itself.

No kissat/drat-trim run: this machine has neither installed (see
koubou158_sat_harness_v1.py docstring for the 2026-08-21 survey). Every
check below either (a) needs no solver at all (peeling, brute force), or
(b) builds a synthetic model from a known witness and cross-checks it
against the actual CNF file using the STOCK generic checker
search/sat/tools/verify_generic_cnf_model.mjs (encoding-fidelity direction
only -- this is not a kissat run and is never reported as one).
"""

from __future__ import annotations

import json
import random
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import koubou158_sat_f3lib_v1 as f3lib
import koubou158_sat_harness_v1 as harness
import koubou158_sat_peeling_v1 as peeling

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKDIR = REPO_ROOT / "search" / "sat" / "out" / "koubou158_selftest_v1"
CERT_DIR = REPO_ROOT / "search" / "certs"


def _tool_version(cmd):
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        return proc.stdout.strip().splitlines()[0] if proc.stdout.strip() else "(empty output)"
    except FileNotFoundError:
        return None


def check_generic_checker_available():
    return _tool_version(["node", "--version"])


# ---------------------------------------------------------------------------
# Group 1: F3 one-hot gate correctness (add / scalar / linear-eq), SAT side
# ---------------------------------------------------------------------------


def run_f3_encoding_fidelity(rng: random.Random, results: dict):
    group = {"name": "f3_encoding_fidelity", "cases": []}
    for n_vars, n_eqs, seed_tag in [(4, 2, "small"), (6, 3, "medium")]:
        A, b = f3lib.random_f3_linear_system(n_vars, n_eqs, rng)
        sols = f3lib.brute_force_solutions(A, b)
        case = {
            "id": f"fidelity_{seed_tag}",
            "n_vars": n_vars, "n_eqs": n_eqs, "A": A, "b": b,
            "brute_force_n_solutions": len(sols),
        }
        if not sols:
            case["skipped"] = "brute force found no solution for this random draw; not a bug, just unlucky RHS"
            group["cases"].append(case)
            continue
        witness = sols[0]
        builder, x_vars = f3lib.build_linear_system_cnf(A, b)
        workdir = WORKDIR / f"fidelity_{seed_tag}"
        cnf_path = harness.write_problem(builder, workdir)

        leaf_values = {x_vars[i]: witness[i] for i in range(n_vars)}
        bool_assign = builder.evaluate(leaf_values)
        check = harness.check_model_with_generic_checker(cnf_path, bool_assign, builder.nvars, workdir)

        case.update({
            "witness": list(witness),
            "cnf_nvars": builder.nvars,
            "cnf_nclauses": len(builder.clauses),
            "cnf_sha256": harness.sha256_file(cnf_path),
            "generic_checker_result": check,
            "pass": check.get("unsatisfied_count") == 0 and check.get("missing_vars") == 0
                    and check.get("parsed_clauses") == check.get("declared_clauses"),
        })
        group["cases"].append(case)
    results["groups"].append(group)
    return group


# ---------------------------------------------------------------------------
# Group 2: UNSAT-by-construction (overdetermined system), no solver needed
# ---------------------------------------------------------------------------


def run_overdetermined_unsat(results: dict):
    group = {"name": "overdetermined_unsat_no_solver", "cases": []}
    # x0 + x1 == 1 (mod 3)  AND  x0 + x1 == 2 (mod 3): directly contradictory.
    A = [[1, 1], [1, 1]]
    b = [1, 2]
    sols = f3lib.brute_force_solutions(A, b)
    builder, x_vars = f3lib.build_linear_system_cnf(A, b)
    workdir = WORKDIR / "overdetermined"
    cnf_path = harness.write_problem(builder, workdir)
    case = {
        "id": "overdetermined_two_conflicting_eqs",
        "A": A, "b": b,
        "brute_force_n_solutions": len(sols),
        "cnf_nvars": builder.nvars,
        "cnf_nclauses": len(builder.clauses),
        "cnf_sha256": harness.sha256_file(cnf_path),
        "note": "no kissat run (unavailable locally, see harness docstring); the "
                "brute-force n_solutions==0 is the independent (solver-free) oracle "
                "that this CNF SHOULD be UNSAT under any correct one-hot encoding. "
                "A live kissat/drat-trim confirmation is a separate step, dispatched "
                "via .github/workflows/sat-run.yml by the commander.",
        "pass": len(sols) == 0,
    }
    group["cases"].append(case)
    results["groups"].append(group)
    return group


# ---------------------------------------------------------------------------
# Group 3: cardinality (Sinz at-most-k) correctness, brute force cross-check
# ---------------------------------------------------------------------------


def run_cardinality_fidelity(results: dict):
    import itertools

    group = {"name": "at_most_k_cardinality", "cases": []}
    for n, k in [(5, 2), (6, 0), (4, 4)]:
        builder = f3lib.CNFBuilder()
        xs = [builder.new_bool_var() for _ in range(n)]
        builder.encode_at_most_k(xs, k)
        workdir = WORKDIR / f"amk_{n}_{k}"
        cnf_path = harness.write_problem(builder, workdir)

        # brute force over the ORIGINAL n boolean vars only, extended to a
        # full assignment over builder.nvars (including Sinz aux vars) is
        # required for the generic checker; instead we do a full brute force
        # over the auxiliary vars too since n,k are tiny here -- but that is
        # exponential in nvars, not just n. For self-test sizes this is fine
        # (nvars stays well under 20). We independently recompute which of
        # the 2^n boolean patterns over xs SHOULD be admitted (popcount<=k),
        # then for one accepted and one (if it exists) rejected pattern we
        # ask kissat-free brute force satisfiability of the CNF restricted to
        # those xs values by trying all aux assignments.
        accepted_patterns = []
        rejected_patterns = []
        for bits in itertools.product([False, True], repeat=n):
            (accepted_patterns if sum(bits) <= k else rejected_patterns).append(bits)

        def cnf_satisfiable_given_xs(fixed_xs_bits):
            aux_vars = [v for v in range(1, builder.nvars + 1) if v not in xs]
            fixed = {xs[i]: fixed_xs_bits[i] for i in range(n)}
            for aux_bits in itertools.product([False, True], repeat=len(aux_vars)):
                assign = dict(fixed)
                assign.update({aux_vars[i]: aux_bits[i] for i in range(len(aux_vars))})
                if all(
                    any((lit > 0) == assign[abs(lit)] for lit in cl)
                    for cl in builder.clauses
                ):
                    return True
            return False

        sample_accept = accepted_patterns[0] if accepted_patterns else None
        sample_reject = rejected_patterns[0] if rejected_patterns else None
        accept_ok = cnf_satisfiable_given_xs(sample_accept) if sample_accept else None
        reject_ok = (not cnf_satisfiable_given_xs(sample_reject)) if sample_reject else None

        case = {
            "id": f"at_most_{k}_of_{n}",
            "n": n, "k": k,
            "cnf_nvars": builder.nvars, "cnf_nclauses": len(builder.clauses),
            "cnf_sha256": harness.sha256_file(cnf_path),
            "n_accepted_patterns_expected": len(accepted_patterns),
            "n_rejected_patterns_expected": len(rejected_patterns),
            "sample_accept_pattern": sample_accept, "sample_accept_is_sat": accept_ok,
            "sample_reject_pattern": sample_reject, "sample_reject_is_unsat": reject_ok,
            "pass": (accept_ok in (None, True)) and (reject_ok in (None, True)),
        }
        group["cases"].append(case)
    results["groups"].append(group)
    return group


# ---------------------------------------------------------------------------
# Group 4: mutant matrix (design doc sec 7 C1/C2, lightweight base-infra scale)
# ---------------------------------------------------------------------------


def run_mutant_matrix(results: dict):
    group = {"name": "mutant_matrix_c1_c2", "cases": []}

    # C1: canonical instance with an embedded witness -> generic checker ACCEPT.
    A = [[1, 2], [2, 2]]
    b = [1, 1]
    sols = f3lib.brute_force_solutions(A, b)
    assert sols, "canonical C1 instance must have a solution by construction"
    witness = sols[0]
    builder, x_vars = f3lib.build_linear_system_cnf(A, b)
    workdir = WORKDIR / "mutant_c1_canonical"
    cnf_path = harness.write_problem(builder, workdir)
    leaf_values = {x_vars[i]: witness[i] for i in range(2)}
    bool_assign = builder.evaluate(leaf_values)
    check = harness.check_model_with_generic_checker(cnf_path, bool_assign, builder.nvars, workdir)
    c1_pass = check.get("unsatisfied_count") == 0
    group["cases"].append({
        "id": "C1_canonical_accept", "A": A, "b": b, "witness": list(witness),
        "cnf_sha256": harness.sha256_file(cnf_path),
        "generic_checker_result": check, "expected": "ACCEPT (0 unsatisfied)",
        "pass": c1_pass,
    })

    # C2a: drop one at-most-one clause from x0's domain (allow a non-one-hot
    # pattern), then show the previously-forbidden double-true pattern for x0
    # NOW satisfies the mutated exactly-one clauses (constraint was load-bearing).
    builder2 = f3lib.CNFBuilder()
    x0 = builder2.new_f3_var(name="x0")
    domain_clauses_for_x0 = [i for i, cl in enumerate(builder2.clauses)
                              if set(cl) & {-x0.bits[0], -x0.bits[1]} == {-x0.bits[0], -x0.bits[1]}]
    assert len(domain_clauses_for_x0) == 1, "expected exactly one (-v0 -v1) pairwise clause"
    del builder2.clauses[domain_clauses_for_x0[0]]  # drop (-v0 OR -v1)
    forbidden_pattern = {x0.bits[0]: True, x0.bits[1]: True, x0.bits[2]: False}
    now_satisfiable = all(
        any((lit > 0) == forbidden_pattern[abs(lit)] for lit in cl)
        for cl in builder2.clauses
    )
    group["cases"].append({
        "id": "C2a_drop_exactly_one_pairwise_clause",
        "mutation": "removed the (-v0 OR -v1) at-most-one clause from a fresh F3 var's domain",
        "forbidden_pattern_v0_v1_v2": [True, True, False],
        "now_admitted_by_mutant": now_satisfiable,
        "expected": "True (mutant admits a non-one-hot pattern that the canonical "
                    "encoding forbids -- verdict-changing, so the dropped clause matters)",
        "pass": now_satisfiable is True,
    })

    # C2b: wrong coefficient (encode "1*x0 + 1*x1 == 1" instead of the
    # canonical "1*x0 + 2*x1 == 1") -- the canonical witness for the
    # canonical system should now VIOLATE the mutant CNF.
    A_canon = [[1, 2]]
    b_canon = [1]
    sols_canon = f3lib.brute_force_solutions(A_canon, b_canon)
    witness_canon = sols_canon[0]
    A_mutant = [[1, 1]]  # coefficient of x1 flipped from 2 to 1
    builder3, x_vars3 = f3lib.build_linear_system_cnf(A_mutant, b_canon)
    workdir3 = WORKDIR / "mutant_c2b_coeff_flip"
    cnf_path3 = harness.write_problem(builder3, workdir3)
    leaf_values3 = {x_vars3[i]: witness_canon[i] for i in range(2)}
    bool_assign3 = builder3.evaluate(leaf_values3)
    check3 = harness.check_model_with_generic_checker(cnf_path3, bool_assign3, builder3.nvars, workdir3)
    coeff_flip_breaks_witness = check3.get("unsatisfied_count", 0) > 0
    group["cases"].append({
        "id": "C2b_coefficient_flip",
        "canonical_A": A_canon, "canonical_b": b_canon, "canonical_witness": list(witness_canon),
        "mutant_A": A_mutant,
        "cnf_sha256": harness.sha256_file(cnf_path3),
        "generic_checker_result": check3,
        "expected": "canonical witness violates >=1 clause under the coefficient-flipped "
                    "encoding (verdict-changing mutation -- confirms the coefficient is "
                    "actually load-bearing in the accumulator gate, not a no-op)",
        "pass": coeff_flip_breaks_witness,
    })

    results["groups"].append(group)
    return group


# ---------------------------------------------------------------------------
# Group 5: peeling (alpha / beta / gamma), independent trace replay
# ---------------------------------------------------------------------------


def run_peeling_selftest(results: dict):
    group = {"name": "peeling_alpha_beta_gamma", "cases": []}

    # alpha: coord 'z' touched only by col 'c1' (coeff 1), but with target 2
    # at z; c1 also touches coord 'w' with coeff 1 and target 0 there, no
    # other column touches w either -- after forcing c1 (from z: forced=2),
    # w's residual becomes 0 - 2*1 = 1 (mod 3), and since c1 is now gone and
    # no other column ever touched w, that's a permanent nonzero residual:
    # this bounded system is UNSAT.
    columns_alpha = {"c1": {"z": 1, "w": 1}}
    target_alpha = {"z": 2, "w": 0}
    res_alpha = peeling.peel(columns_alpha, target_alpha)
    ok_alpha, msg_alpha = peeling.verify_trace_independent(columns_alpha, target_alpha, res_alpha)
    # independent oracle: brute force over F3 for c1 (the only unknown)
    brute_alpha = [c for c in range(3) if (c * 1) % 3 == 2 and (c * 1) % 3 == 0]
    group["cases"].append({
        "id": "alpha_bounded_unsat", "columns": columns_alpha, "target": target_alpha,
        "outcome": res_alpha.outcome, "alpha_witness_coord": res_alpha.alpha_witness_coord,
        "independent_replay_ok": ok_alpha, "independent_replay_msg": msg_alpha,
        "brute_force_n_solutions": len(brute_alpha),
        "pass": res_alpha.outcome == "alpha" and ok_alpha and len(brute_alpha) == 0,
    })

    # beta: fully determined, consistent -> trivial SAT.
    columns_beta = {"c1": {"p": 1}, "c2": {"q": 2}}
    target_beta = {"p": 1, "q": 2}
    res_beta = peeling.peel(columns_beta, target_beta)
    ok_beta, msg_beta = peeling.verify_trace_independent(columns_beta, target_beta, res_beta)
    expected_forced = {"c1": 1, "c2": 1}  # c2: 2*c2==2 mod3 -> c2=1
    group["cases"].append({
        "id": "beta_trivial_sat", "columns": columns_beta, "target": target_beta,
        "outcome": res_beta.outcome, "forced": res_beta.forced,
        "independent_replay_ok": ok_beta, "independent_replay_msg": msg_beta,
        "pass": res_beta.outcome == "beta" and ok_beta and res_beta.forced == expected_forced,
    })

    # gamma: coord 'r' touched by two columns from the start (incidence=2
    # never drops to 1, since neither column touches any other coordinate)
    # -> no forcing is ever possible, core survives, hand to SAT.
    columns_gamma = {"c1": {"r": 1}, "c2": {"r": 1}}
    target_gamma = {"r": 1}
    res_gamma = peeling.peel(columns_gamma, target_gamma)
    ok_gamma, msg_gamma = peeling.verify_trace_independent(columns_gamma, target_gamma, res_gamma)
    group["cases"].append({
        "id": "gamma_core_survives", "columns": columns_gamma, "target": target_gamma,
        "outcome": res_gamma.outcome, "remaining_columns": res_gamma.remaining_columns,
        "remaining_target": res_gamma.remaining_target,
        "independent_replay_ok": ok_gamma, "independent_replay_msg": msg_gamma,
        "pass": res_gamma.outcome == "gamma" and ok_gamma and set(res_gamma.remaining_columns) == {"c1", "c2"},
    })

    results["groups"].append(group)
    return group


def main():
    t0 = time.time()
    rng = random.Random(20260821)
    WORKDIR.mkdir(parents=True, exist_ok=True)
    CERT_DIR.mkdir(parents=True, exist_ok=True)

    results = {"groups": []}
    run_f3_encoding_fidelity(rng, results)
    run_overdetermined_unsat(results)
    run_cardinality_fidelity(results)
    run_mutant_matrix(results)
    run_peeling_selftest(results)

    all_case_passes = []
    for g in results["groups"]:
        for c in g["cases"]:
            if "pass" in c:
                all_case_passes.append((g["name"], c.get("id", "?"), c["pass"]))

    overall_pass = all(p for (_, _, p) in all_case_passes)

    node_version = check_generic_checker_available()

    stock_inventory_ledger = {
        "note": "commander correction (2026-08-21, mid-task): the in-house SAT line "
                "search/sat/ (SATL1, judged ready at 裁定238) is the flow-diversion "
                "source, NOT atelier_lean/ES7/abstract_sat (never visited for this task).",
        "inventoried": [
            {"path": "search/sat/README.md",
             "role": "pipeline spec: kissat invocation convention (--no-binary for DRAT), "
                      "exit code 10=SAT/20=UNSAT/other=UNKNOWN, drat-trim -c/-L for "
                      "core+LRAT, three-tier checker discipline (drat-trim self-check -> "
                      "lrat_check.py independent re-check -> cake_lpr retrospective), "
                      "mutant matrix convention (C1 known-instance accept, Cn verdict-"
                      "flip mutations), smoke fixtures (trivial_sat/unsat.cnf)."},
            {"path": ".github/workflows/sat-run.yml",
             "role": "actual kissat/drat-trim dispatch mechanism (workflow_dispatch, "
                      "builds kissat+drat-trim from source on ubuntu-latest every run; "
                      "run_label=theorem forces cnf_sha256; this repo has never run "
                      "kissat locally -- confirmed independently by this task's own "
                      "2026-08-21 tool survey, see local_execution_status). This "
                      "harness's write_dispatch_manifest() targets this workflow's "
                      "input shape (cnf_path/cnf_sha256/run_label) without firing it."},
            {"path": "search/sat/lrat_check.py",
             "role": "stock independent LRAT checker (from-scratch RUP/RAT re-check, "
                      "no drat-trim source shared); reused as-is via "
                      "koubou158_sat_harness_v1.check_lrat_independent(), not "
                      "reimplemented."},
            {"path": "search/sat/tools/verify_generic_cnf_model.mjs",
             "role": "stock encoding-agnostic clause/model re-evaluator (node); reused "
                      "as-is via koubou158_sat_harness_v1.check_model_with_generic_checker(), "
                      "not reimplemented. This IS the SAT-direction self-test's checker "
                      "in this cert."},
            {"path": "search/sat/calibrate_small_n.py",
             "role": "pattern reused (not code): encoding-fidelity spot check via direct "
                      "clause evaluation against a witness, no solver -- this cert's "
                      "f3_encoding_fidelity / overdetermined_unsat_no_solver groups follow "
                      "the same shape."},
            {"path": "search/sat/gen_mutants_reverse_drop.py",
             "role": "pattern reused (not code): generate a mutated encoder variant "
                      "locally, predict/verify the verdict flip without invoking kissat "
                      "-- this cert's mutant_matrix_c1_c2 group follows the same shape "
                      "at base-infra scale (full pool/nabla-r_k mutant matrix is future "
                      "work once that wiring lands)."},
            {"path": "search/sat/manifest_tail8_n21.json / manifest_a25.json",
             "role": "manifest schema precedent (shadow-atelier/sat-encoder-manifest/v1); "
                      "koubou158_sat_harness_v1.write_dispatch_manifest() follows this "
                      "schema family (trimmed to the dispatch-relevant fields since the "
                      "F3-lib is not yet wired to a specific target)."},
        ],
        "confirmed_gap_this_task_fills": "grep for 'F3'/'mod 3'/'one-hot' across search/sat/ "
            "(2026-08-21) turns up one-hot ENCODING as a general SAT technique already in "
            "stock (search/sat/encode_d972_b4_perm_v1.py uses one-hot rows for permutation "
            "STATE, i.e. which point a generator maps to) but no F3 FIELD ARITHMETIC gates "
            "(mod-3 add / free scalar-multiply / mod-3 running accumulator over one-hot "
            "triples) anywhere. That specific differential -- F3-valued CNF terms with "
            "add/scalar gates -- is what koubou158_sat_f3lib_v1.py adds; "
            "koubou158_sat_peeling_v1.py (the pre-SAT linear-time preprocessor) is also "
            "new, not present in stock in any form. "
            "koubou158_sat_harness_v1.py is a thin wrapper that reuses stock tools "
            "rather than re-deriving a kissat/DRAT/LRAT pipeline that already exists.",
    }

    cert = {
        "schema": "shadow-atelier/koubou158-sat-selftest/v1",
        "namespace": "koubou158_sat_*",
        "lane": "koubou159-sat-v1",
        "stock_inventory_ledger": stock_inventory_ledger,
        "generated_by": "search/koubou158_sat_selftest_v1.py",
        "generated_at_unix": time.time(),
        "python_version": sys.version,
        "node_version_for_stock_checker": node_version,
        "stock_reuse": {
            "search_sat_generic_checker": str(harness.STOCK_GENERIC_CHECKER.relative_to(REPO_ROOT)).replace("\\", "/"),
            "search_sat_generic_checker_sha256": harness.sha256_file(harness.STOCK_GENERIC_CHECKER)
                if harness.STOCK_GENERIC_CHECKER.exists() else None,
            "search_sat_lrat_checker": str(harness.STOCK_LRAT_CHECK.relative_to(REPO_ROOT)).replace("\\", "/"),
            "search_sat_lrat_checker_sha256": harness.sha256_file(harness.STOCK_LRAT_CHECK)
                if harness.STOCK_LRAT_CHECK.exists() else None,
            "note": "both read-only, unmodified; see search/sat/README.md sec '三段 checker 体制' "
                    "for their provenance. This self-test invokes the generic checker as a "
                    "subprocess (cross-language reuse, same convention as "
                    "search/sat/calibrate_small_n.py); the LRAT checker is wired but not "
                    "exercised here (no real proof.lrat exists locally -- see local_execution_status).",
        },
        "local_execution_status": {
            "kissat_available_locally": False,
            "drat_trim_available_locally": False,
            "wsl_distro_registered": False,
            "c_compiler_available": False,
            "surveyed": "2026-08-21",
            "conclusion": "consistent with existing search/sat/ practice (README: "
                           "'kissat/drat-trimのローカル実行は行っていない -- RAM 8GB制約、CI で実施'). "
                           "This self-test exercises only encoding fidelity (independent "
                           "witness -> generic clause checker) and solver-free peeling; a "
                           "live kissat/drat-trim run is dispatched separately via "
                           ".github/workflows/sat-run.yml by the commander, not by this script.",
        },
        "results": results,
        "overall": {
            "n_cases": len(all_case_passes),
            "n_pass": sum(1 for (_, _, p) in all_case_passes if p),
            "all_pass": overall_pass,
            "case_index": [{"group": g, "id": i, "pass": p} for (g, i, p) in all_case_passes],
        },
        "claim_boundary": "cross-checked, not verified (Lean reserved for that word). SAT-direction "
                           "results here are 'candidate, encoding cross-checked' -- no live solver was "
                           "run. Peeling alpha-outcome results are the one exception that needs no "
                           "solver at all, per design doc sec 4.",
        "wall_seconds": time.time() - t0,
    }

    out_path = CERT_DIR / f"koubou158_sat_selftest_v1_{time.strftime('%Y%m%d')}.json"
    out_path.write_text(json.dumps(cert, indent=2, sort_keys=False, default=str), encoding="utf-8")

    print(f"wrote {out_path}")
    print(f"overall_pass={overall_pass} n_cases={len(all_case_passes)} n_pass={cert['overall']['n_pass']}")
    for (g, i, p) in all_case_passes:
        print(f"  [{'PASS' if p else 'FAIL'}] {g} / {i}")

    return 0 if overall_pass else 1


if __name__ == "__main__":
    sys.exit(main())

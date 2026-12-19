#!/usr/bin/env python3
"""koubou158_sat_wired_v1.py

Branch-parameterized real-data wiring of the SAT-BND system (design doc
docs/notes/stochastic_witness_search_design_v1_ch2_sat.md), using the exact
gradient-construction machinery of
docs/notes/direct_membership_design_v1_addendum_v1_1.md sec 2.3'.

*** PAUSED 2026-08-21 (commander/researcher ruling, mid-task) ***
The commander paused live execution of this lane: the branch this file was
first wired against (target6, context (x0,y0,z0)=([4],[6],[-4,-6]), pool
V=6 marked E4 generators, L=1) is showing signs of being a likely-dead
non-member branch, and the instruction is "don't fire positive shots at a
probably-dead branch." The next real target will be a SURVIVING branch that
a branch sweep (mathematician spec in progress) will name. Until then:
  - koubou158_sat_f3lib_v1.py / koubou158_sat_peeling_v1.py /
    koubou158_sat_harness_v1.py (the base infra) stay FROZEN as already
    delivered and self-tested (search/certs/koubou158_sat_selftest_v1_*.json)
    -- nothing in this pause changes them.
  - THIS file was refactored (this pass) from a single hardcoded target6/L=1
    run into a `BranchSpec`-parameterized pipeline, so that swapping in the
    surviving branch's (context, formula, pool vocabulary, support bound) is
    a matter of constructing a new BranchSpec and passing it in, not a
    rewrite. This refactor is generalization ONLY -- it was NOT executed
    against real data after the pause landed (see `main()`: it refuses to
    run without an explicit double-opt-in, and even then only reproduces
    the frozen TARGET6_L1_REFERENCE_BRANCH, which is the same
    likely-dead branch the pause is about -- not a new "positive shot").
  - The canary-reproduction logic (independently recomputing nabla_b and the
    108 seed gradients from FIXED_WORD + the addendum's published formula,
    then cross-checking against the frozen 157en receipt's own claimed
    hashes) is branch-agnostic MACHINERY, not a claim about target6 itself;
    it is safe to keep and reuse for whichever branch comes next, since its
    job is "does my independent implementation reproduce known frozen
    numbers," not "is this branch alive."

WHAT THIS SCRIPT DOES WHEN RUN (unchanged from before the pause, now
parameterized via BranchSpec):

  1. Reuses (import, read-only, same "search/" side -- not the frozen
     producer's *judgment*, only its E4 group-arithmetic primitive)
     `search/d972_b345_seedspan_triple4_v1.py`'s `reconstruct_quotients()` to
     get a working E4 = MatchedQuotient object from the frozen q3 receipt.
  2. Independently recomputes, from FIXED_WORD + the addendum's published
     formula (sec 2, 2.3') alone -- NOT by importing the colgen producer's
     internal classes -- both (a) nabla_b (the target's base row) and
     (b) all 108 seed gradients s_j = Cbar*([c]_j-[b]_j)+[a]_j, and
     cross-checks each against the frozen 157en receipt's own claimed
     hashes. This is the "canary-2 self-proof" the addendum sec 2.3'/5
     calls for.
  3. Takes nabla r_k (k=1..11) DIRECTLY from the frozen `base_columns`
     (76 entries) in the 157en receipt -- frozen numeric data, no
     recomputation.
  4. Materializes pool Pi from a BranchSpec-supplied vocabulary + length L.
  5. Builds the abstract sparse F3 system (koubou158_sat_peeling_v1's dict
     shape, unchanged) and runs peel() + verify_trace_independent().
  6. alpha -> peeling-certified bounded UNSAT (cross-checked). gamma ->
     writes CNF+dispatch-manifest for sat-run.yml (not fired here).

SCOPE NOTE (unchanged from before the pause): the 157eg/157eh "724
candidate / 568 ACTIVE" full-D2 dual-correlation receipt is a DIFFERENT,
much larger, already-in-progress column-generation state (bespoke binary
pivot-set ledger format) for a DIFFERENT question; this script does not
decode it (see git history of this file / prior cert for the full
reasoning). It builds its own bounded system from the 76 base_columns
occurrences + seed words + the addendum's published formula instead.

Claim boundary (restated on the same line as verdict in the cert, design
doc sec 7-8): UNSAT means ONLY "no solution exists for THIS EXACT bounded
system (the BranchSpec's barE, V, L, target)" -- never beta not in im(D2),
never other L, never other targets (G10).
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
import time
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional, Sequence

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))

import koubou158_sat_f3lib_v1 as f3lib
import koubou158_sat_harness_v1 as harness
import koubou158_sat_peeling_v1 as peeling

Q3_PATH = REPO_ROOT / "ci" / "b345_157en_artifacts_32458556448" / "d972_b345_q3_chief_v1.json"
COLGEN_PATH = REPO_ROOT / "ci" / "b345_157en_artifacts_32458556448" / "d972_b345_target6_dual_colgen_v2.json"
SEEDSPAN_MODULE_PATH = REPO_ROOT / "search" / "d972_b345_seedspan_triple4_v1.py"

WORKDIR = REPO_ROOT / "search" / "sat" / "out" / "koubou158_wired_v1"
CERT_DIR = REPO_ROOT / "search" / "certs"


# ---------------------------------------------------------------------------
# BranchSpec: everything that differs from one target/branch to the next.
# Swapping branches = constructing a new BranchSpec, not editing pipeline code.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BranchSpec:
    name: str
    status: str  # e.g. "PAUSED_LIKELY_DEAD" / "CANDIDATE" / "SURVIVING" -- honest, not decorative

    # context (beta'): the two-generator words defining the 3 contexts this
    # target's formula needs (addendum sec 2.2/2.3': x0,y0,z0). Different
    # branches/targets may need a different NUMBER of contexts or a
    # different composition -- compose_fn below owns that, this is just the
    # raw word data for the default 3-context (a,b,c) shape.
    x0: Sequence[int]
    y0: Sequence[int]
    z0: Sequence[int]

    # where in the colgen receipt this branch's target lives
    colgen_path: Path
    target_key_in_initial_target: str  # e.g. "target6"

    # composition: how A,B,C (each a substitute2(word, ctx_left, ctx_right))
    # combine into the target's base gradient nabla_b and the per-seed delta
    # formula. Kept as callables so a future target with a DIFFERENT formula
    # (G10: "他 target を扱うときは各 target の formula フィールドを読むこと")
    # can be wired in without touching the pipeline body.
    compose_base_gradient: Callable  # (gradA,gradB,gradC,Abar,Bbar,Cbar,e4) -> dict
    compose_seed_gradient: Callable  # (grad_a,grad_b,grad_c,Cbar,e4) -> dict

    # pool Pi: vocabulary + word length bound
    pool_generator_indices: Optional[Sequence[int]]  # None = all 6 marked generators
    pool_L: int

    # SAT-side hyperparameter (design doc sec 2.3); not used by peeling,
    # only if a gamma-core CNF gets written
    support_bound_N: int = 8


def _default_compose_base_gradient(gradA, gradB, gradC, Abar, Bbar, Cbar, e4):
    """nabla(C * B^-1 * A), the h1=C*B^-1*A product order registered for
    target6 (formula_checks[].product_order == 'h1=C*B^-1*A'). A DIFFERENT
    target may use a different product order -- pass a different callable in
    that BranchSpec rather than editing this function."""
    Bbar_inv = e4.inverse(Bbar)
    left = e4.mul(Cbar, Bbar_inv)
    term_a = translate_vec_E4(gradA, left, e4)
    term_b = translate_vec_E4(gradB, left, e4)
    return add_vec(gradC, add_vec(term_a, neg_vec(term_b)))


def _default_compose_seed_gradient(grad_a, grad_b, grad_c, Cbar, e4):
    """s_j = Cbar*([c]_j - [b]_j) + [a]_j, target6's registered formula
    'L_C([c]-[b])+L_h1[a]' simplified using h1bar=1 (addendum sec 2.1)."""
    diff = add_vec(grad_c, neg_vec(grad_b))
    translated = translate_vec_E4(diff, Cbar, e4)
    return add_vec(translated, grad_a)


TARGET6_L1_REFERENCE_BRANCH = BranchSpec(
    name="target6_barE-E4_V6gens_L1",
    status="PAUSED_LIKELY_DEAD_BRANCH_2026-08-21 -- do not treat a run of this "
           "BranchSpec as a positive result; it is kept only as the worked "
           "reference example for the BranchSpec shape.",
    x0=[4], y0=[6], z0=[-4, -6],
    colgen_path=COLGEN_PATH,
    target_key_in_initial_target="target6",
    compose_base_gradient=_default_compose_base_gradient,
    compose_seed_gradient=_default_compose_seed_gradient,
    pool_generator_indices=None,
    pool_L=1,
    support_bound_N=8,
)


def load_seedspan_module():
    spec = importlib.util.spec_from_file_location("_koubou158_seedspan", SEEDSPAN_MODULE_PATH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["_koubou158_seedspan"] = mod  # required before exec_module: py3.13
    # dataclasses resolves field types via sys.modules[cls.__module__], which
    # must already point at this module object during class-body execution.
    spec.loader.exec_module(mod)
    return mod


def reduce_word(word):
    out = []
    for l in word:
        if out and out[-1] == -l:
            out.pop()
        else:
            out.append(l)
    return out


def inv_word(w):
    return reduce_word([-x for x in reversed(w)])


def substitute2(word2, x, y):
    """Substitute a 2-generator word (tokens +-1 -> x, +-2 -> y) and free-reduce."""
    out = []
    for l in word2:
        if l == 1:
            out.extend(x)
        elif l == -1:
            out.extend(inv_word(x))
        elif l == 2:
            out.extend(y)
        elif l == -2:
            out.extend(inv_word(y))
        else:
            raise ValueError(f"unexpected 2-generator token {l}")
        out = reduce_word(out)
    return out


def fox_gradient_E4(word, e4):
    """Free-derivative Fox gradient of a flat E4-generator word, mod 3, as a
    dict keyed by (generator_index_1based, prefix_EKey) -> nonzero coeff."""
    acc = defaultdict(int)
    prefix = e4.identity
    for l in word:
        i = abs(l)
        if l > 0:
            acc[(i, prefix)] += 1
            prefix = e4.mul(prefix, e4.generators[i - 1])
        else:
            prefix = e4.mul(prefix, e4.inverse(e4.generators[i - 1]))
            acc[(i, prefix)] += -1
    return {k: v % 3 for k, v in acc.items() if v % 3}


def add_vec(a, b):
    out = defaultdict(int)
    for k, v in a.items():
        out[k] = (out[k] + v) % 3
    for k, v in b.items():
        out[k] = (out[k] + v) % 3
    return {k: v for k, v in out.items() if v}


def neg_vec(a):
    return {k: (-v) % 3 for k, v in a.items()}


def translate_vec_E4(v, g, e4):
    """Left translation: (g . v)_{(comp, g*elt)} = v_{(comp, elt)}."""
    out = defaultdict(int)
    for (comp, elt), c in v.items():
        out[(comp, e4.mul(g, elt))] = (out[(comp, e4.mul(g, elt))] + c) % 3
    return {k: c for k, c in out.items() if c}


def blob_hex(v):
    return (v[0] + v[1]).hex()


def canonical_gradient_sha256(grad):
    """Same canonicalization as the frozen receipt (component, canonical E4
    bytes, coefficient), sorted, JSON-hashed."""
    rows = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in grad.items())
    payload = json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def build_pool(e4, generator_indices, L):
    """Pool Pi = words of length <= L in the given generator subset (1-based
    indices into e4.generators; None = all), deduplicated by E4 value.
    Only L in {0,1} are handled by direct enumeration here (L=0 -> identity
    only, L=1 -> generators+inverses); L>=2 needs a BFS closure, deliberately
    NOT implemented in this pass (the paused branch only needed L=1) -- a
    future branch with L>=2 should extend this function, not duplicate it."""
    gens = list(e4.generators) if generator_indices is None else \
        [e4.generators[i - 1] for i in generator_indices]
    pool_by_hex = {blob_hex(e4.identity): e4.identity}
    if L == 0:
        return list(pool_by_hex.items())
    if L != 1:
        raise NotImplementedError(
            f"build_pool: L={L} requires a BFS word-closure (not yet implemented; "
            f"only L=0,1 are direct-enumerable). Extend this function for the next "
            f"branch rather than hand-rolling a separate pool builder."
        )
    for g in gens:
        pool_by_hex[blob_hex(g)] = g
        pool_by_hex[blob_hex(e4.inverse(g))] = e4.inverse(g)
    return list(pool_by_hex.items())


def run_wired_pipeline(branch: BranchSpec, *, execute: bool) -> dict:
    """Run the full canary-reproduction + peeling pipeline for `branch`.

    If execute is False (the default posture during the pause), this
    returns a cert dict with status="NOT_EXECUTED" and does no E4 arithmetic
    at all -- callers must pass execute=True explicitly, and even then
    `main()` gates that behind a CLI double-opt-in so nothing fires by
    accident.
    """
    if not execute:
        return {
            "schema": "shadow-atelier/koubou158-sat-wired/v1",
            "status": "NOT_EXECUTED",
            "reason": "execute=False (pipeline is paused pending branch sweep; see module docstring)",
            "branch_name": branch.name,
            "branch_status": branch.status,
        }

    t0 = time.time()
    WORKDIR.mkdir(parents=True, exist_ok=True)
    CERT_DIR.mkdir(parents=True, exist_ok=True)

    cert = {
        "schema": "shadow-atelier/koubou158-sat-wired/v1",
        "namespace": "koubou158_sat_*",
        "lane": "koubou159-sat-v1",
        "generated_by": "search/koubou158_sat_wired_v1.py",
        "generated_at_unix": time.time(),
        "branch_name": branch.name,
        "branch_status": branch.status,
        "design_authorities": [
            "docs/notes/stochastic_witness_search_design_v1_ch2_sat.md",
            "docs/notes/direct_membership_design_v1_addendum_v1_1.md sec 2.3'",
        ],
        "frozen_inputs": {},
        "G9_fixed_word_pin": {},
        "canaries": {},
        "pool": {},
        "system": {},
        "peeling": {},
    }

    q3_bytes = Q3_PATH.read_bytes()
    colgen_bytes = branch.colgen_path.read_bytes()
    q3 = json.loads(q3_bytes)
    colgen = json.loads(colgen_bytes)
    cert["frozen_inputs"] = {
        "q3_path": str(Q3_PATH.relative_to(REPO_ROOT)).replace("\\", "/"),
        "q3_sha256": hashlib.sha256(q3_bytes).hexdigest(),
        "colgen_path": str(branch.colgen_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "colgen_sha256": hashlib.sha256(colgen_bytes).hexdigest(),
        "colgen_status_verbatim": colgen.get("status"),
        "colgen_terminal_token_verbatim": colgen.get("terminal_token"),
    }

    ss = load_seedspan_module()
    cert["G9_fixed_word_pin"] = {
        "seedspan_module_sha256": hashlib.sha256(SEEDSPAN_MODULE_PATH.read_bytes()).hexdigest(),
        "FIXED_WORD_length": len(ss.FIXED_WORD),
        "FIXED_WORD_sha256": hashlib.sha256(json.dumps(ss.FIXED_WORD).encode()).hexdigest(),
    }

    e3, e4, extra = ss.reconstruct_quotients(q3)

    A_full = substitute2(ss.FIXED_WORD, branch.x0, branch.y0)
    B_full = substitute2(ss.FIXED_WORD, branch.x0, branch.z0)
    C_full = substitute2(ss.FIXED_WORD, branch.y0, branch.z0)
    Abar, Bbar, Cbar = e4.eval(A_full), e4.eval(B_full), e4.eval(C_full)
    gradA_full = fox_gradient_E4(A_full, e4)
    gradB_full = fox_gradient_E4(B_full, e4)
    gradC_full = fox_gradient_E4(C_full, e4)
    nabla_b = branch.compose_base_gradient(gradA_full, gradB_full, gradC_full, Abar, Bbar, Cbar, e4)

    target_data = colgen["initial_target"][branch.target_key_in_initial_target]
    base_gradient = target_data["base_gradient"]
    my_base_sha = canonical_gradient_sha256(nabla_b)
    base_canary = {
        "my_entry_count": len(nabla_b),
        "expected_entry_count": base_gradient["entry_count"],
        "my_canonical_sha256": my_base_sha,
        "expected_canonical_gradient_sha256": base_gradient["canonical_gradient_sha256"],
        "pass": len(nabla_b) == base_gradient["entry_count"]
                and my_base_sha == base_gradient["canonical_gradient_sha256"],
    }
    cert["canaries"]["nabla_b_base_gradient"] = base_canary

    seed_words = colgen["seed_manifest"]["seed_words"]
    typed_split = target_data["typed_split"]
    typed_by_index = {row["seed_index"]: row for row in typed_split}

    seed_gradients = []
    seed_canary_results = []
    for j0, w in enumerate(seed_words):
        j = j0 + 1
        grad_a = fox_gradient_E4(substitute2(w, branch.x0, branch.y0), e4)
        grad_b = fox_gradient_E4(substitute2(w, branch.x0, branch.z0), e4)
        grad_c = fox_gradient_E4(substitute2(w, branch.y0, branch.z0), e4)
        s_j = branch.compose_seed_gradient(grad_a, grad_b, grad_c, Cbar, e4)
        seed_gradients.append((j, s_j))
        my_sha = canonical_gradient_sha256(s_j)
        expected_row = typed_by_index.get(j)
        expected_sha = expected_row["gradient_sha256"] if expected_row else None
        ok = expected_sha is not None and my_sha == expected_sha
        row = {"seed_index": j, "pass": ok}
        if not ok:
            row["my_sha256"] = my_sha
            row["expected_sha256"] = expected_sha
        seed_canary_results.append(row)

    n_seed_pass = sum(1 for r in seed_canary_results if r["pass"])
    cert["canaries"]["seed_gradients_vs_typed_split"] = {
        "n_seeds": len(seed_canary_results),
        "n_pass": n_seed_pass,
        "all_pass": n_seed_pass == len(seed_canary_results),
        "failures": [r for r in seed_canary_results if not r["pass"]][:5],
    }

    all_canaries_pass = base_canary["pass"] and (n_seed_pass == len(seed_canary_results))
    cert["canaries"]["all_pass"] = all_canaries_pass

    if not all_canaries_pass:
        cert["STOPPED_BEFORE_PEELING"] = (
            "canary mismatch against frozen receipt hashes -- refusing to build the F3 "
            "system on gradients that don't reproduce the receipt's own claimed values."
        )
        cert["wall_seconds"] = time.time() - t0
        return cert

    occurrences = colgen["base_columns"]["occurrences"]
    relators = defaultdict(dict)
    for occ in occurrences:
        k = int(occ["relator_index"])
        comp = int(occ["component"])
        coeff = int(occ["coefficient"]) % 3
        elt_hex = occ["element_hex"]
        relators[k][(comp, elt_hex)] = (relators[k].get((comp, elt_hex), 0) + coeff) % 3
    cert["frozen_inputs"]["base_columns_occurrence_count"] = len(occurrences)
    cert["frozen_inputs"]["base_columns_relator_count"] = len(relators)

    pool = build_pool(e4, branch.pool_generator_indices, branch.pool_L)
    cert["pool"] = {"L": branch.pool_L, "size": len(pool)}

    columns = {}
    for j, s_j in seed_gradients:
        columns[("x", j)] = {(comp, blob_hex(elt)): coeff for (comp, elt), coeff in s_j.items()}

    for k, rk in relators.items():
        for g_hex, g in pool:
            translated = {}
            for (comp, elt_hex), coeff in rk.items():
                elt = bytes.fromhex(elt_hex)
                elt_ekey = (elt[:144], elt[144:])
                new_hex = blob_hex(e4.mul(g, elt_ekey))
                key = (comp, new_hex)
                translated[key] = (translated.get(key, 0) + coeff) % 3
            columns[("r", k, g_hex)] = {k2: v for k2, v in translated.items() if v}

    target = {(comp, blob_hex(elt)): coeff for (comp, elt), coeff in nabla_b.items()}

    cert["system"] = {
        "n_x_columns": len(seed_gradients),
        "n_relator_translate_columns": len(columns) - len(seed_gradients),
        "n_columns_total": len(columns),
        "n_nonzero_entries_total": sum(len(m) for m in columns.values()),
        "n_target_nonzero": len(target),
    }

    t_peel0 = time.time()
    result = peeling.peel(columns, target)
    peel_wall = time.time() - t_peel0
    ok_replay, msg_replay = peeling.verify_trace_independent(columns, target, result)

    cert["peeling"] = {
        "outcome": result.outcome,
        "trace_length": len(result.trace),
        "wall_seconds": peel_wall,
        "independent_replay_ok": ok_replay,
        "independent_replay_msg": msg_replay,
    }

    universe_desc = {
        "barE": "E4 (pinned roof, direct)",
        "V": "marked E4 generator subset" if branch.pool_generator_indices else "all 6 marked E4 generators",
        "L": branch.pool_L,
        "target": branch.target_key_in_initial_target,
        "n_seed_unknowns": len(seed_gradients),
        "n_relator_translate_unknowns": len(columns) - len(seed_gradients),
    }
    cert["universe_(V,L,N,barE)"] = universe_desc

    if result.outcome == "alpha" and ok_replay:
        cert["verdict"] = (
            f"PEELING-CERTIFIED BOUNDED UNSAT (cross-checked, NOT Lean-verified) for universe "
            f"{json.dumps(universe_desc)} -- says ONLY no F3 solution exists in this exact "
            f"bounded universe; not beta not-in im(D2), not other L, not other targets."
        )
    elif result.outcome == "beta":
        cert["verdict"] = (
            f"trivial SAT via peeling alone for universe {json.dumps(universe_desc)} -- "
            f"candidate only, no solver was invoked."
        )
    else:
        core_builder = f3lib.CNFBuilder()
        core_col_keys = sorted(result.remaining_columns.keys(), key=repr)
        col_vars = {ck: core_builder.new_f3_var(name=repr(ck)) for ck in core_col_keys}
        coord_terms = defaultdict(list)
        for ck, m in result.remaining_columns.items():
            for coord, coeff in m.items():
                coord_terms[coord].append((coeff, col_vars[ck]))
        for coord, terms in coord_terms.items():
            core_builder.encode_linear_eq_const(terms, result.remaining_target.get(coord, 0),
                                                 name_prefix=f"c{repr(coord)}")
        cnf_path = harness.write_problem(core_builder, WORKDIR, basename=f"{branch.name}_core.cnf")
        manifest_path = harness.write_dispatch_manifest(
            cnf_path, WORKDIR, target=f"koubou158 wired {branch.name} gamma-core",
            universe_desc=universe_desc, run_label="calibration",
            extra={"peeling_core_columns": len(core_col_keys),
                   "support_bound_N_intended": branch.support_bound_N,
                   "support_bound_N_encoded": False},
        )
        cert["gamma_core_cnf"] = {
            "cnf_path": str(cnf_path.relative_to(REPO_ROOT)).replace("\\", "/"),
            "cnf_sha256": harness.sha256_file(cnf_path),
            "manifest_path": str(manifest_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        }
        cert["verdict"] = (
            f"gamma: peeling core of {len(core_col_keys)} columns survives for universe "
            f"{json.dumps(universe_desc)}. CNF+manifest written, dispatch-ready for "
            ".github/workflows/sat-run.yml. STATUS: falsifier pre-flight pending -- NOT "
            "dispatched by this script."
        )

    cert["claim_boundary_same_line_as_verdict"] = cert["verdict"]
    cert["wall_seconds"] = time.time() - t0
    return cert


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true",
                         help="Actually run the pipeline (default: refuse, print pause status)")
    parser.add_argument("--i-know-this-may-be-a-dead-branch", action="store_true",
                         help="Required alongside --execute to run the reference "
                              "TARGET6_L1_REFERENCE_BRANCH, which the commander flagged "
                              "as likely dead -- this flag exists so a real branch-sweep "
                              "survivor run is never accidentally this one.")
    args = parser.parse_args()

    execute = args.execute and args.i_know_this_may_be_a_dead_branch
    cert = run_wired_pipeline(TARGET6_L1_REFERENCE_BRANCH, execute=execute)

    CERT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = CERT_DIR / f"koubou158_sat_wired_v1_{time.strftime('%Y%m%d')}.json"
    out_path.write_text(json.dumps(cert, indent=2, default=str), encoding="utf-8")
    print(f"wrote {out_path}")
    print(f"status: {cert.get('status', cert.get('verdict', '?'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

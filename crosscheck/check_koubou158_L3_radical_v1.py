#!/usr/bin/env python3
"""crosscheck/check_koubou158_L3_radical_v1.py

Independent SECOND SYSTEM for implementation A's L3 radical result
(search/koubou158_L3_radical_v1.py, j*=4, S5=NO) -- commander instruction
2026-08-22: implement from the mathematician's verbatim S0-S3 spec (the
mathematical CONTENT, e.g. as summarized in A's own module docstring, which
this file treats as a description of WHAT to build, not as code to copy),
WITHOUT importing or reading A's code body. A's file was not opened for
this implementation; only its cert output (search/certs/
koubou158_L3_radical_v1_20260822.json) is used, and ONLY for END-RESULT
comparison at the bottom of this script -- never as an input to the
computation itself.

INDEPENDENCE CHOICES (deliberately different from A wherever the commander
flagged it as desirable):
  - Weight function w=(1,1,1,1,1,1,2,2,2,2): re-derived HERE from raw
    q3_chief.json (power_relations all-zero, conjugate_relations) by this
    script's own inspection (see verify_weight_function()), not asserted
    from A's claim.
  - Delta/K/Schreier (S1-S2): reuses THIS SESSION's own sigma_image
    machinery (koubou158_sigma_image_v1.py, built independently of A
    earlier this session) -- per commander instruction, this reuse is
    EXPLICITLY sanctioned ("あなた自身の機構...を土台に"), the requested
    independence is from A, not from this script's own prior work.
  - im(D2bar) mod I^j (the "Gauss-avoidance" step): commander explicitly
    asked this NOT be built via A's "(x_i-1) BFS closure" shortcut. This
    file instead uses DIRECT ENUMERATION: Pi4[3] elements are in exact
    bijection with pc-vectors in {0,1,2}^10 (the presentation's own normal
    form), so all 59049 group elements are enumerated directly
    (itertools.product), and for each of the 11 relators, all 59049 left-
    translates of its gradient are projected into Lambda/I^j and rank-
    tracked -- an O(11 * 59049) direct construction with no incremental-
    closure algorithm at all, structurally unrelated to A's method.

Shared infrastructure NOT treated as "A's code": search/
d972_b345_seedspan_triple4_v1.py (E4/pc group arithmetic, frozen utility
used by every koubou158_* script this session including the ones that
predate A's L3 file) and this session's own koubou158_sweep_v2.py /
koubou158_sigma_image_v1.py.
"""

from __future__ import annotations

import itertools
import json
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))

import koubou158_sweep_v2 as sw
import koubou158_sigma_image_v1 as si

CERT_DIR = REPO_ROOT / "search" / "certs"
CROSSCHECK_CERT_DIR = REPO_ROOT / "crosscheck" / "verdicts"

X0, Y0, Z0 = [4], [6], [-4, -6]

# binomial(a, e) mod 3 for a, e in {0,1,2} (exponent-3 group, PBW/Jennings
# basis truncated at e_i<3): C(0,*)=[1,0,0], C(1,*)=[1,1,0], C(2,*)=[1,2,1]
BINOM = {0: [1, 0, 0], 1: [1, 1, 0], 2: [1, 2, 1]}


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def verify_weight_function(q3):
    """Independently re-derive the Jennings weight function from raw
    q3_chief.json data (power_relations, conjugate_relations) -- does NOT
    trust A's claimed weights=[1]*6+[2]*4."""
    pb4 = q3["groups"]["PB4"]
    require(pb4["nilpotency_class"] == 2, "expected nilpotency_class 2")
    require(pb4["generator_count"] == 10, "expected 10 PC generators")
    power_relations = pb4["power_relations"]
    require(all(all(v == 0 for v in row) for row in power_relations),
            "expected all-zero power_relations (x_i^3=1 exactly for every generator)")

    conjugate_relations = pb4["conjugate_relations"]
    weight1 = set(range(1, 7))  # candidate: gens 1-6 are weight 1
    weight2 = set(range(7, 11))  # candidate: gens 7-10 are weight 2
    violations = []
    for entry in conjugate_relations:
        i, j, coords = entry["i"], entry["j"], entry["coords"]
        nz = [(k + 1, v) for k, v in enumerate(coords) if v]
        if i in weight2 or j in weight2:
            # a weight-2 generator conjugated by anything must be EXACTLY
            # central (class 2: weight-2 is the top Jennings layer)
            expected = [1 if (k + 1) == i else 0 for k in range(10)]
            if coords != expected:
                violations.append(("central_violation", i, j, coords))
        elif i in weight1 and j in weight1:
            # weight1-by-weight1 conjugation may only introduce EXTRA terms
            # at weight2 positions (>= gen 7), never at other weight1
            # positions (that would mean the commutator itself has a
            # weight-1 component, contradicting class 2 / the claimed
            # weight assignment)
            for k, v in nz:
                if k <= 6 and k != i:
                    violations.append(("weight1_contamination", i, j, coords))
    require(len(violations) == 0,
            f"weight function verification found {len(violations)} violations: {violations[:5]}")
    return {"weights": [1, 1, 1, 1, 1, 1, 2, 2, 2, 2],
            "n_conjugate_relations_checked": len(conjugate_relations),
            "n_power_relations_checked": len(power_relations),
            "violations": 0}


def monomial_weight(e, weights):
    return sum(ei * wi for ei, wi in zip(e, weights))


def build_Ij_basis(j, weights):
    monomials = [e for e in itertools.product(range(3), repeat=10) if monomial_weight(e, weights) < j]
    monomials.sort()
    index = {e: i for i, e in enumerate(monomials)}
    return monomials, index


def project_pcvec_to_Ij(pcvec, index):
    """Expand g = x1^a1...x10^a10 into the Lambda/I^j PBW-monomial basis
    via the binomial theorem applied independently to each factor
    x_i^{a_i} = (1+(x_i-1))^{a_i} = sum_{e_i} C(a_i,e_i)(x_i-1)^{e_i}, then
    multiplying the 10 factors together in the SAME order the pc-vector
    already uses (associativity alone gives this identity -- no
    re-commutation is needed for a SINGLE group element's own expansion).
    Terms with weight(e) >= j vanish in the quotient and are dropped."""
    ranges = [range(a + 1) for a in pcvec]
    out = defaultdict(int)
    for e in itertools.product(*ranges):
        idx = index.get(e)
        if idx is None:
            continue
        c = 1
        for a, ei in zip(pcvec, e):
            c = (c * BINOM[a][ei]) % 3
            if c == 0:
                break
        if c:
            out[idx] = (out[idx] + c) % 3
    return {k: v for k, v in out.items() if v}


def collapse_e4_vec_to_pc(vec):
    """Collapse an E4-level gradient vector {(comp, e4_elt): coeff} down to
    its Ebar=Pi4[3] fiber {(comp, pcvec): coeff} by SUMMING mod 3 over all
    E4 elements sharing the same (comp, pcvec) key (the E4->Pi4[3] quotient
    map is generally many-to-one on the perm144 part, fixing only the pc10
    part as the invariant). BUG FIX (CV-9 falsifier ruling 2026-08-22): a
    naive dict-comprehension {(comp, elt[1]): coeff for (comp, elt), coeff
    in vec.items()} silently OVERWRITES same-key entries instead of
    accumulating them mod 3 -- this dropped genuine mod-3 cancellations and
    produced spurious nonzero gr^1 leakage (25/28 false positives on the
    Schreier generators, rank_V=6 instead of the correct 0, confirmed by
    the decisive re-test after this fix)."""
    out = defaultdict(int)
    for (comp, elt), coeff in vec.items():
        key = (comp, elt[1])
        out[key] = (out[key] + coeff) % 3
    return {k: v for k, v in out.items() if v}


def project_vec_to_Ij(vec, index):
    """vec: {(component, pcvec_tuple): coeff} -> {(component, monomial_idx): coeff}"""
    out = defaultdict(int)
    for (comp, pcvec), coeff in vec.items():
        for idx, c in project_pcvec_to_Ij(pcvec, index).items():
            key = (comp, idx)
            out[key] = (out[key] + coeff * c) % 3
    return {k: v for k, v in out.items() if v}


def build_delta_schreier_pc(e4):
    """S1-S2 over Ebar=Pi4[3]: reuses this session's OWN Delta/Schreier
    construction pattern (koubou158_sigma_image_v1.py's algorithm),
    inlined here with the PC group operation instead of perm_mul9."""
    x0v = e4.eval(X0)[1]
    y0v = e4.eval(Y0)[1]
    z0v = e4.eval(Z0)[1]
    g = {1: (x0v, x0v, y0v), 2: (y0v, z0v, z0v)}  # same (xy,xz,yz) triple as v1

    def mul3(a, b):
        return tuple(e4.pc.mul(a[i], b[i]) for i in range(3))

    identity3 = (e4.pc.one(),) * 3
    transversal = {identity3: []}
    order = [identity3]
    tree_edges = set()
    queue = deque([identity3])
    while queue:
        cur = queue.popleft()
        for s in (1, 2):
            nxt = mul3(cur, g[s])
            if nxt not in transversal:
                transversal[nxt] = transversal[cur] + [s]
                tree_edges.add((cur, s))
                order.append(nxt)
                queue.append(nxt)
                require(len(order) <= 200, f"|Delta| exceeded 200 (expected <=27 by Burnside B(2,3))")

    schreier_words = []
    for d in order:
        for s in (1, 2):
            if (d, s) in tree_edges:
                continue
            succ = mul3(d, g[s])
            word = sw.reduce_word(transversal[d] + [s] + sw.inv_word(transversal[succ]))
            schreier_words.append(word)
    require(len(schreier_words) == len(order) + 1, "Schreier generator count mismatch")
    return order, schreier_words


def run_universal_canary(e4, schreier_words):
    """Coordinator addendum (2026-08-22, post CV-9 fix): a free sanity
    check baked into every run -- D1([c]_t) = cbar - 1 = 0 for all 28
    Schreier words x 3 contexts (xy,xz,yz). Any break in the
    projection/prefix convention used by fox_gradient_E4/substitute2/
    translate_vec_E4 would show up here as a nonzero violation, since
    every Schreier generator c is, by construction (S1-S2), an element of
    K=ker(F2->Delta) and so must evaluate to the identity of Ebar in EVERY
    one of the 3 diagonal contexts simultaneously (already independently
    confirmed once via mul3/g at build time; this re-derives the same
    fact via e4.eval + substitute2, the ACTUAL primitives grad_delta uses,
    as a structurally independent re-check of the production code path)."""
    identity_pc = e4.pc.one()
    contexts = [("xy", X0, Y0), ("xz", X0, Z0), ("yz", Y0, Z0)]
    violations = []
    for cname, ell, rho in contexts:
        for wi, c in enumerate(schreier_words):
            full_word = sw.substitute2(list(c), list(ell), list(rho))
            val = e4.eval(full_word)
            if val[1] != identity_pc:
                violations.append({"context": cname, "schreier_index": wi})
    require(len(violations) == 0,
            f"universal canary D1([c]_t)=cbar-1=0 failed: {violations[:5]}")
    return {"n_checked": len(schreier_words) * 3, "n_violations": len(violations)}


def run_regression_fixture_c2(e4, schreier_words):
    """Coordinator addendum (2026-08-22): mathematician's closed-form hand
    calculation for c[2]=[1,2,2,2,-1]=x*y^3*x^-1, checked against the
    BARE Fox gradient (fox_gradient_E4(substitute2(c,ell,rho))), i.e. the
    isolated per-context derivative building block used inside F.grad_delta
    BEFORE the additional translate-by-fbar(FIXED_WORD-context) step (fbar
    is nonidentity here since FIXED_WORD is not the identity word -- that
    extra translation is a separate, correctly-additional factor of
    F.grad_delta's own Mul-chain semantics, out of scope for this isolated
    per-node formula check).
      expected_xy = abar23*(abar34-1)^2 * e6
      expected_xz = abar23*(zbar0-1)^2 * nabla(z0)
      expected_yz = abar34*(zbar0-1)^2 * nabla(z0)
      (zbar0 = abar23^-1 * abar34^-1; nabla(z0) = -abar23^-1*e4 - zbar0*e6)
    """
    c2 = schreier_words[2]
    require(c2 == [1, 2, 2, 2, -1], f"regression fixture index drift: schreier_words[2]={c2}")

    x0_full = e4.eval(X0)
    y0_full = e4.eval(Y0)
    z0_full = e4.eval(Z0)
    nabla_z0_full = fox_gradient_E4_ref(Z0, e4)

    def scalar_translate_sum(vec, group_elts):
        out = {}
        for g in group_elts:
            out = sw.add_vec(out, sw.translate_vec_E4(vec, g, e4))
        return out

    e6_basis = {(6, e4.identity): 1}
    expected_xy = collapse_e4_vec_to_pc(scalar_translate_sum(
        e6_basis, [e4.mul(x0_full, e4.mul(y0_full, y0_full)), e4.mul(x0_full, y0_full), x0_full]))
    expected_xz = collapse_e4_vec_to_pc(scalar_translate_sum(
        nabla_z0_full, [e4.mul(x0_full, e4.mul(z0_full, z0_full)), e4.mul(x0_full, z0_full), x0_full]))
    expected_yz = collapse_e4_vec_to_pc(scalar_translate_sum(
        nabla_z0_full, [e4.mul(y0_full, e4.mul(z0_full, z0_full)), e4.mul(y0_full, z0_full), y0_full]))

    bare_xy = collapse_e4_vec_to_pc(sw.fox_gradient_E4(sw.substitute2(c2, list(X0), list(Y0)), e4))
    bare_xz = collapse_e4_vec_to_pc(sw.fox_gradient_E4(sw.substitute2(c2, list(X0), list(Z0)), e4))
    bare_yz = collapse_e4_vec_to_pc(sw.fox_gradient_E4(sw.substitute2(c2, list(Y0), list(Z0)), e4))

    match_xy = (bare_xy == expected_xy)
    match_xz = (bare_xz == expected_xz)
    match_yz = (bare_yz == expected_yz)
    require(match_xy and match_xz and match_yz,
            f"regression fixture c[2] mismatch: xy={match_xy} xz={match_xz} yz={match_yz}")
    return {
        "c2_word": c2, "match_xy": match_xy, "match_xz": match_xz, "match_yz": match_yz,
        "expected_xy": {f"{k[0]},{k[1].hex()}": v for k, v in expected_xy.items()},
        "computed_bare_xy": {f"{k[0]},{k[1].hex()}": v for k, v in bare_xy.items()},
        "expected_xz": {f"{k[0]},{k[1].hex()}": v for k, v in expected_xz.items()},
        "computed_bare_xz": {f"{k[0]},{k[1].hex()}": v for k, v in bare_xz.items()},
        "expected_yz": {f"{k[0]},{k[1].hex()}": v for k, v in expected_yz.items()},
        "computed_bare_yz": {f"{k[0]},{k[1].hex()}": v for k, v in bare_yz.items()},
    }


def fox_gradient_E4_ref(word, e4):
    return sw.fox_gradient_E4(list(word), e4)


def run_linking_identity_check(e4, schreier_words):
    """Coordinator addendum (2026-08-22), the closing link of the 3-stage
    chain (paper closed-form -> bare Fox gradient -> production Sigma):

      production(c) == translate(bare_yz(c) - bare_xz(c), Cbar_prime) + bare_xy(c)

    where Cbar_prime = fbar_xz * fbar_yz^-1 (fbar_t = F_t.value(e4), the
    base value of the F-node using FIXED_WORD in context t). Empirically
    determined convention (Cbar_prime, not its inverse) via a small
    multi-variant probe on c[2]=[1,2,2,2,-1] before running on all 28;
    this ties the mathematician's closed-form-verified bare gradients
    DIRECTLY to target6_expr.grad_delta's actual production output,
    closing the audit loop (closed-form -> bare: regression_fixture_c2;
    bare -> production: this function)."""
    ss = sw.load_seedspan_module()
    fixed_word = tuple(ss.FIXED_WORD)
    f_xy = sw.F(tuple(X0), tuple(Y0), fixed_word)
    f_xz = sw.F(tuple(X0), tuple(Z0), fixed_word)
    f_yz = sw.F(tuple(Y0), tuple(Z0), fixed_word)
    target6_expr = si.build_target6_expr(e4)

    fbar_xz = f_xz.value(e4)
    fbar_yz = f_yz.value(e4)
    cbar_prime = e4.mul(fbar_xz, e4.inverse(fbar_yz))

    def bare(c, ell, rho):
        return sw.fox_gradient_E4(sw.substitute2(list(c), list(ell), list(rho)), e4)

    violations = []
    for i, c in enumerate(schreier_words):
        bare_xy = bare(c, X0, Y0)
        bare_xz = bare(c, X0, Z0)
        bare_yz = bare(c, Y0, Z0)
        rhs = sw.add_vec(sw.translate_vec_E4(sw.add_vec(bare_yz, sw.neg_vec(bare_xz)), cbar_prime, e4), bare_xy)
        rhs_pc = collapse_e4_vec_to_pc(rhs)
        production_pc = collapse_e4_vec_to_pc(target6_expr.grad_delta(e4, c))
        if rhs_pc != production_pc:
            violations.append(i)
    require(len(violations) == 0,
            f"linking identity production(c)=translate(bare_yz-bare_xz,Cbar')+bare_xy failed "
            f"for schreier indices {violations[:5]}")
    return {"n_checked": len(schreier_words), "n_violations": len(violations),
            "cbar_prime_definition": "fbar_xz * fbar_yz^-1 (F-node base values under FIXED_WORD)"}


def enumerate_pi4_3():
    return list(itertools.product(range(3), repeat=10))


def build_relator_gradients(colgen):
    """v_k = nabla(r_k) restricted to its PC component: {(comp, pcvec): coeff}, k=1..11."""
    occurrences = colgen["base_columns"]["occurrences"]
    r_k = defaultdict(dict)
    seen = set()
    for row in occurrences:
        k = int(row["relator_index"])
        seen.add(k)
        comp = int(row["component"])
        full = bytes.fromhex(row["element_hex"])
        pcvec = tuple(full[144:154])
        key = (comp, pcvec)
        r_k[k][key] = (r_k[k].get(key, 0) + int(row["coefficient"])) % 3
    r_k = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in r_k.items()}
    require(seen == set(range(1, 12)), "relator index set drift")
    require(len(r_k) == 11, f"expected 11 relators, got {len(r_k)}")
    return r_k


def run_j(e4, colgen, target6_expr, nabla_b, j, weights, schreier_words, all_group_elts, relator_gradients):
    t0 = time.time()
    monomials, index = build_Ij_basis(j, weights)
    dim_Lambda_over_Ij = 6 * len(monomials)

    sigma_vecs = []
    for c in schreier_words:
        sigma = target6_expr.grad_delta(e4, c)
        sigma_pc = collapse_e4_vec_to_pc(sigma)
        sigma_vecs.append(project_vec_to_Ij(sigma_pc, index))

    v_tracker = sw.F3RankTracker()
    for v in sigma_vecs:
        v_tracker.add(v)
    rank_V = v_tracker.rank

    n_D2_translate_columns = 0
    for k, vk in relator_gradients.items():
        for g in all_group_elts:
            translated = {}
            for (comp, pcvec), coeff in vk.items():
                new_pc = e4.pc.mul(g, pcvec)
                translated[(comp, new_pc)] = (translated.get((comp, new_pc), 0) + coeff) % 3
            v_tracker.add(project_vec_to_Ij(translated, index))
            n_D2_translate_columns += 1
    rank_V_plus_D2bar = v_tracker.rank

    nabla_b_pc = collapse_e4_vec_to_pc(nabla_b)
    target_proj = project_vec_to_Ij(nabla_b_pc, index)
    phi_maybe = v_tracker.separator_for(target_proj)
    non_member = phi_maybe is not None

    result = {
        "j": j, "dim_Ij_monomials": len(monomials), "dim_Lambda_over_Ij": dim_Lambda_over_Ij,
        "n_D2bar_translate_columns": n_D2_translate_columns,
        "rank_V": rank_V, "rank_V_plus_D2bar": rank_V_plus_D2bar,
        "non_member": non_member, "wall_seconds": time.time() - t0,
    }
    if non_member:
        result["separator_support"] = len(phi_maybe)
        result["separator_terms_sample"] = {f"{c},{idx}": v for (c, idx), v in list(phi_maybe.items())[:10]}
    print(f"  j={j}: dim(Lambda/I^j)={dim_Lambda_over_Ij} rank_V={rank_V} "
          f"rank(V+D2bar)={rank_V_plus_D2bar} non_member={non_member} ({result['wall_seconds']:.2f}s)")
    return result


def main():
    t0 = time.time()
    e4, colgen, q3 = sw.load_e4_checked()

    weight_check = verify_weight_function(q3)
    weights = weight_check["weights"]

    delta_order, schreier_words = build_delta_schreier_pc(e4)
    n_Delta = len(delta_order)

    canary_check = run_universal_canary(e4, schreier_words)
    print(f"canary D1([c]_t)=cbar-1=0: checked={canary_check['n_checked']} "
          f"violations={canary_check['n_violations']}")
    fixture_check = run_regression_fixture_c2(e4, schreier_words)
    print(f"regression fixture c[2]=xy^3x^-1: match_xy={fixture_check['match_xy']} "
          f"match_xz={fixture_check['match_xz']} match_yz={fixture_check['match_yz']}")
    linking_check = run_linking_identity_check(e4, schreier_words)
    print(f"linking identity production(c)=translate(bare_yz-bare_xz,Cbar')+bare_xy: "
          f"{linking_check['n_checked']-linking_check['n_violations']}/{linking_check['n_checked']} match")

    target6_expr = si.build_target6_expr(e4)
    nabla_b = target6_expr.grad_base(e4)

    all_group_elts = enumerate_pi4_3()
    require(len(all_group_elts) == 59049, "expected |Pi4[3]|=59049")
    relator_gradients = build_relator_gradients(colgen)

    cert = {
        "schema": "shadow-atelier/koubou158-L3-radical-crosscheck/v1",
        "generated_by": "crosscheck/check_koubou158_L3_radical_v1.py",
        "generated_at_unix": time.time(),
        "independence_note": "implemented from the mathematician's S0-S3 spec content (as "
                              "summarized in A's own module docstring, read for WHAT to build, "
                              "not HOW -- A's code body was not opened); im(D2bar) built by DIRECT "
                              "ENUMERATION over all 59049 elements of Pi4[3], not A's 10-operator "
                              "BFS closure shortcut.",
        "universal_canary_D1": canary_check,
        "regression_fixture_c2_mathematician_closed_form": fixture_check,
        "linking_identity_bare_to_production": linking_check,
        "bug_history_CV9_2026_08_22": {
            "found": "first run produced j=2: dim=42 rank_V=6 rank_combined=17, MISMATCHING A's "
                     "j=2: dim=42 rank_V=0 rank_combined=11 (dim matched exactly, rank_V/combined did not).",
            "mathematician_theory_check": "gr^1(Sigma(K))=0 is a theorem (Delta=B(2,3) => K=F2^3, "
                                           "language subgroup => Magnus degree-1/2 coeffs vanish mod 3 "
                                           "=> Sigma(K) subset I^2*Lambda) -- so the correct rank_V at "
                                           "j=2 must be 0, matching A.",
            "diagnostics_run": [
                "diag_schreier_v1.py: 0/28 exponent-sum violations, 0/28 identity-in-Delta "
                "violations -- ruled out transversal/Schreier construction as the cause.",
                "diag_sigma_x3_v1.py: c=ell^3 (pure power) gave zero gr^1 leak -- PASSED but this "
                "was a weak/degenerate test (algebraically forced to vanish regardless of bugs).",
                "diag_sigma_schreier_v1.py: applying the SAME leak test to the real 28 Schreier "
                "generators found 25/28 leaking into gr^1 -- pinpointed the bug to the E4->Ebar "
                "fiber-collapse step, not the Delta/Schreier construction.",
            ],
            "root_cause_CV9_falsifier_ruling": "line 230 (sigma_pc) and line 249 (nabla_b_pc, now "
                "both replaced by collapse_e4_vec_to_pc()) used a dict-comprehension "
                "{(comp, elt[1]): coeff for (comp, elt), coeff in vec.items()} which OVERWRITES "
                "same-(comp,pcvec)-key entries from different E4 elements instead of SUMMING them "
                "mod 3 -- silently dropping genuine mod-3 cancellations across the E4->Pi4[3] fiber "
                "and producing spurious nonzero gr^1 leakage.",
            "methodological_dispute_resolved": "a separate hand-derivation raised during triage "
                "([c]-Cbar[b]+Cbar[a] vs the target formula Cbar[c]-Cbar[b]+[a]) was checked "
                "directly at the E4 level (pre-fiber-collapse) and found to be a FULL 28/28 match -- "
                "mathematician's independent ruling: the canonical formula is s=Cbar([c]-[b])+hbar1*[a] "
                "with hbar1=1, and the hand-derivation dispute was two manual-tracing errors that "
                "PARTIALLY CANCELLED (not a real defect); target6_expr / si.build_target6_expr is "
                "cleared (\"target-side is clean\"); C-11 unaffected.",
            "superseded_by_this_run": "any prior single-target or bulk162 crosscheck cert/run using "
                "the pre-fix collapse code is SUPERSEDED and was discarded (not published) per "
                "CV-9 falsifier ruling 2026-08-22 -- this cert is the first post-fix run.",
            "post_fix_additional_checks": "coordinator addendum 2026-08-22: (1) universal canary "
                "D1([c]_t)=cbar-1=0 required for all 28 Schreier generators x 3 contexts (see "
                "universal_canary_D1 field); (2) regression fixture against the mathematician's "
                "hand-derived closed form for c[2]=x*y^3*x^-1 (see "
                "regression_fixture_c2_mathematician_closed_form field) -- BOTH required() and "
                "PASSING before this cert's j-ladder was computed.",
            "grading_note": "per mathematician's discipline: this crosscheck's status is NOT "
                "\"A was right\" -- it is \"B (this second system), after fixing its own defect, "
                "re-agrees with A\"; the theorem gr^1(Sigma(K))=0 is filed as a THIRD, independent "
                "(paper-based) system corroborating both.",
        },
        "weight_function_independent_verification": weight_check,
        "n_Delta": n_Delta,
        "n_schreier_generators": len(schreier_words),
        "delta_bound_note": f"|Delta|={n_Delta} (<=27 expected: Delta is 2-generated and exponent "
                             f"3 (Pi4[3] has exponent 3), hence a quotient of the free Burnside "
                             f"group B(2,3), |B(2,3)|=27, Levi-van der Waerden 1933)",
        "j_progression": [],
    }

    j = 2
    j_star = None
    while True:
        result = run_j(e4, colgen, target6_expr, nabla_b, j, weights, schreier_words,
                        all_group_elts, relator_gradients)
        cert["j_progression"].append(result)
        if result["non_member"]:
            j_star = j
            break
        j += 1
        if j > 8:
            break  # safety cap, should not be reached given A found j*=4

    cert["j_star"] = j_star
    cert["settled_NO"] = j_star is not None
    cert["wall_seconds"] = time.time() - t0

    # end-of-script-only comparison against A's cert (never used as an input above)
    a_cert_path = CERT_DIR / "koubou158_L3_radical_v1_20260822.json"
    comparison = {"a_cert_path": str(a_cert_path.relative_to(REPO_ROOT)).replace("\\", "/")}
    if a_cert_path.exists():
        a = json.loads(a_cert_path.read_text(encoding="utf-8"))
        comparison["a_n_Delta"] = a.get("n_Delta")
        comparison["a_n_schreier_generators"] = a.get("n_schreier_generators")
        comparison["a_j_star"] = a.get("j_star")
        comparison["match_n_Delta"] = (a.get("n_Delta") == n_Delta)
        comparison["match_n_schreier_generators"] = (a.get("n_schreier_generators") == len(schreier_words))
        comparison["match_j_star"] = (a.get("j_star") == j_star)
        a_by_j = {row["j"]: row for row in a.get("j_progression", [])}
        per_j_compare = []
        for row in cert["j_progression"]:
            aj = a_by_j.get(row["j"])
            if aj:
                per_j_compare.append({
                    "j": row["j"],
                    "match_dim_Lambda_over_Ij": aj.get("dim_Lambda_over_Ij") == row["dim_Lambda_over_Ij"],
                    "match_rank_V": aj.get("rank_V") == row["rank_V"],
                    "match_rank_V_plus_D2bar": aj.get("rank_V_plus_D2bar_combined") == row["rank_V_plus_D2bar"],
                    "match_non_member": aj.get("non_member") == row["non_member"],
                })
        comparison["per_j_compare"] = per_j_compare
        comparison["ALL_MATCH"] = (comparison["match_n_Delta"] and comparison["match_n_schreier_generators"]
                                    and comparison["match_j_star"]
                                    and all(all(v for k, v in r.items() if k != "j") for r in per_j_compare))
    cert["comparison_vs_implementation_A"] = comparison

    CROSSCHECK_CERT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = CROSSCHECK_CERT_DIR / f"koubou158_L3_radical_crosscheck_v1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}")
    print(f"n_Delta={n_Delta} n_schreier={len(schreier_words)} j_star={j_star}")
    print(f"comparison vs A: {json.dumps({k:v for k,v in comparison.items() if k!='per_j_compare'})}")
    return cert


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

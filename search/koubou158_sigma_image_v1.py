#!/usr/bin/env python3
"""koubou158_sigma_image_v1.py

S1-S5 decisive test (mathematician's verbatim spec, 2026-08-22, replacing
the withdrawn "extended membership test" for witness w -- w=[1,6,6,-4,6,6]
was ruled ineligible: exponent sum (1,0,0,2,0,1) != 0 mod 3 (outside the
D1-cycle) AND legal corrections are 2-letter words c(x,y) in F2, not PB4
6-generator words -- a search-universe mismatch the mathematician's own
spec had left ambiguous and then corrected).

S1  Delta := <(pi(x0)_xy, pi(x0)_xz, pi(y0)_yz), (pi(y0)_xy, pi(z0)_xz, pi(z0)_yz)> <= Ebar_B^3
    Concretely: Delta is the image of the map F2 -> Ebar_B^3, x |-> g1, y |-> g2,
    where g1 = (pi(x0), pi(x0), pi(y0)) and g2 = (pi(y0), pi(z0), pi(z0))
    (this triple IS the "evaluate the length-1 words x and y at each of the
    3 contexts xy=(x0,y0), xz=(x0,z0), yz=(y0,z0)" map -- x always
    substitutes to the LEFT slot of a context, y to the RIGHT slot).
S2  K := ker(F2 -> Delta). Nielsen-Schreier: K is free of rank |Delta|+1;
    a Schreier transversal (BFS spanning tree over Delta, edges = g1/g2)
    gives the |Delta|+1 free generators as words in {x,y} (Reidemeister-
    Schreier construction: transversal word t_d, generator s, non-tree edge
    d->d.g_s gives Schreier generator t_d . s . inverse(t_{d.g_s})).
S3  For each Schreier generator c (itself a 2-letter word, i.e. exactly the
    same shape as the 108 registered seeds w_j and FIXED_WORD's own
    alphabet): Sigma(c) = Cbar.([c]_yz - [c]_xz) + [c]_xy. This is EXACTLY
    koubou158_sweep_v2's target6_expr.grad_delta(e4, c) formula (addendum
    sec 2.3') -- reused as-is (that Expr method is generic in its `w`
    argument, not specific to the 108 registered seeds), then projected
    through pi_B.
S4  V := span_F3{Sigma(c)_bar} (rank, via F3RankTracker).
S5  pi_*(nabla b) in V + im(D2bar_B)? (add the same 11*|Ebar_B| relator-
    translate columns used throughout this lane's other scripts, then test
    membership of the projected base gradient.)

SAFE OVER-APPROXIMATION (mathematician's instruction, recorded verbatim):
Delta (and hence K, hence V) is built from the CONTEXT STRUCTURE ONLY -- it
does not encode whatever the FULL legal-correction-word conditions require
beyond "is a word in x,y". If the true legal-correction kernel K^(31) is a
proper subgroup of this K^(3) (i.e. legality excludes some words this K
allows), then this V is an OVER-approximation of the true reachable span:
a NO verdict here (target not in V+im D2bar) is therefore SAFE/still valid
against the tighter true kernel (a smaller span can only make membership
harder, never easier); a YES verdict here would need re-examination against
the tighter K^(31) before being treated as conclusive.

Run order: D18 blocks (36, 45, 54) first (Delta <= 18^3, seconds), L1
block (0) after (Delta <= 504^3 in principle, bounded in practice by
Delta's actual generated size -- monitored, not assumed small).
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))

import koubou158_sweep_v2 as sw
import koubou158_sat_newcoord_v1 as nc
import koubou158_witness_membership_v1 as wm

CERT_DIR = REPO_ROOT / "search" / "certs"
NM_BLOCK_STARTS_D18_FIRST = [36, 45, 54, 0]

X0, Y0, Z0 = [4], [6], [-4, -6]


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def build_target6_expr(e4):
    ss = sw.load_seedspan_module()
    fixed_word = tuple(ss.FIXED_WORD)
    f_xy = sw.F(tuple(X0), tuple(Y0), fixed_word)
    f_xz = sw.F(tuple(X0), tuple(Z0), fixed_word)
    f_yz = sw.F(tuple(Y0), tuple(Z0), fixed_word)
    return sw.paper_product([f_xy, sw.Inv(f_xz), f_yz])


def build_delta_and_schreier(e4, start, size_cap=2_000_000):
    """Returns (delta_elements_in_bfs_order, schreier_generator_words,
    transversal_words_by_element)."""
    marks, ebar_B = nc.build_pi_B(e4, start)
    x0v = nc.pi_B_of_elt(e4.eval(X0), start)
    y0v = nc.pi_B_of_elt(e4.eval(Y0), start)
    z0v = nc.pi_B_of_elt(e4.eval(Z0), start)
    require(x0v is not None and y0v is not None and z0v is not None,
            f"x0/y0/z0 project outside the block-{start} invariant window")

    g = {1: (x0v, x0v, y0v), 2: (y0v, z0v, z0v)}  # g1=g[1] (letter x), g2=g[2] (letter y)

    def mul3(a, b):
        return tuple(sw.perm_mul9(a[i], b[i]) for i in range(3))

    identity3 = (bytes(range(9)),) * 3
    transversal = {identity3: []}
    order = [identity3]
    tree_edges = set()  # (parent_node, letter) pairs that ARE tree edges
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
                require(len(order) <= size_cap, f"|Delta| exceeded size_cap={size_cap} for block {start}")

    schreier_words = []
    for d in order:
        for s in (1, 2):
            if (d, s) in tree_edges:
                continue
            succ = mul3(d, g[s])
            word = sw.reduce_word(transversal[d] + [s] + sw.inv_word(transversal[succ]))
            schreier_words.append(word)

    require(len(schreier_words) == len(order) + 1,
            f"Schreier generator count {len(schreier_words)} != |Delta|+1={len(order)+1} for block {start}")
    return order, schreier_words, ebar_B


def run_block(e4, colgen, target6_expr, nabla_b, start, size_cap=2_000_000):
    t0 = time.time()
    delta_elements, schreier_words, ebar_B = build_delta_and_schreier(e4, start, size_cap=size_cap)
    n_delta = len(delta_elements)

    sigma_vecs = []
    for c in schreier_words:
        sigma = target6_expr.grad_delta(e4, c)
        sigma_bar = wm.project_via_restrict(sigma, start)
        sigma_vecs.append(sigma_bar)

    v_tracker = sw.F3RankTracker()
    for v in sigma_vecs:
        v_tracker.add(v)
    dim_V = v_tracker.rank

    relator_vecs = wm.build_relator_translate_columns_for_block(colgen, ebar_B, start)
    for v in relator_vecs:
        v_tracker.add(v)
    dim_V_plus_imD2 = v_tracker.rank

    b_bar = wm.project_via_restrict(nabla_b, start)
    phi_maybe = v_tracker.separator_for(b_bar)
    member = phi_maybe is None

    result = {
        "start": start, "size_Ebar": len(ebar_B),
        "n_Delta": n_delta, "n_schreier_generators": len(schreier_words),
        "dim_V": dim_V, "dim_V_plus_imD2": dim_V_plus_imD2,
        "MEMBER (pi_*nabla_b in V+imD2bar)": member,
        "verdict": "YES" if member else "NO",
        "wall_seconds": time.time() - t0,
    }

    if not member:
        raw_vectors = sigma_vecs + relator_vecs
        phi_canonical, detail = wm.find_canonical_separator(raw_vectors, b_bar)
        if phi_canonical is not None:
            verification = wm.verify_phi(phi_canonical, raw_vectors, b_bar)
            require(verification["CONFIRMED"], f"canonical separator FAILED verification at block {start}")
            result["separator_canonical"] = {
                "terms": {f"{c},{e.hex()}": v for (c, e), v in phi_canonical.items()},
                **detail, "verification": verification,
            }
        else:
            fallback_terms = {f"{c},{e.hex()}": v for (c, e), v in phi_maybe.items()}
            result["separator_canonical"] = {"NOT_FOUND": detail}
            result["fallback_separator_backsub"] = {"terms": fallback_terms}

    print(f"  block {start}: |Delta|={n_delta} dim_V={dim_V} dim(V+imD2)={dim_V_plus_imD2} "
          f"verdict={result['verdict']} ({result['wall_seconds']:.2f}s)")
    return result


def annotate_newcoord_cert():
    """Add the mathematician's verbatim 2-line correction to the
    koubou158_sat_newcoord_v1 cert (L=2,4 UNSAT still valid a fortiori;
    L=6 SAT invalid, wrong search universe)."""
    path = sorted(CERT_DIR.glob("koubou158_sat_newcoord_v1_*.json"))[-1]
    data = json.loads(path.read_text(encoding="utf-8"))
    data["mathematician_correction_2026_08_22"] = {
        "verbatim_line_1": "L=2,4 悉皆 UNSAT は宇宙が広い分 a fortiori で有効な有界陰性",
        "verbatim_line_2": "L=6 陽性は宇宙違いで無効",
        "reason": "the search space in this file (free words over the 6 marked PB4 generators) "
                  "is STRICTLY LARGER than the true legal-correction space (2-letter words c(x,y) "
                  "in F2, per the mathematician's corrected spec). The L=2/L=4 exhaustive UNSAT "
                  "results are over-inclusive searches finding no witness -- a fortiori valid as "
                  "bounded negatives for the (smaller) true legal space. The L=6 witness "
                  "w=[1,6,6,-4,6,6] is a 6-generator PB4 word, not a 2-letter c(x,y) word, and its "
                  "exponent sum (1,0,0,2,0,1) is nonzero mod 3 (outside the D1-cycle) -- it does "
                  "not satisfy the legality condition and is WITHDRAWN as a candidate.",
    }
    text = json.dumps(data, indent=2, sort_keys=False) + "\n"
    path.write_text(text, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch (newcoord annotation)")
    print(f"annotated {path}")
    return path


def main():
    t0 = time.time()
    annotated_path = annotate_newcoord_cert()

    e4, colgen, q3 = sw.load_e4_checked()
    target6_expr = build_target6_expr(e4)
    nabla_b = target6_expr.grad_base(e4)

    cert = {
        "schema": "shadow-atelier/koubou158-sigma-image/v1",
        "generated_by": "search/koubou158_sigma_image_v1.py",
        "generated_at_unix": time.time(),
        "spec_source": "mathematician verbatim, 2026-08-22 (S1-S5, replacing withdrawn extended "
                        "membership test on w=[1,6,6,-4,6,6])",
        "newcoord_cert_annotated": str(annotated_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "safe_over_approximation_note": (
            "Delta/K/V are built from context structure ONLY (x |-> g1, y |-> g2 as defined by "
            "the 3 contexts), NOT from any additional legal-correction-word conditions. If the "
            "true legal kernel K^(31) is a proper subgroup of this K^(3), V is an OVER-"
            "approximation of the true reachable span: a NO verdict (target not in V+im D2bar) "
            "is SAFE and still valid against the tighter true kernel; a YES verdict would need "
            "re-examination against K^(31) before being treated as conclusive."
        ),
        "no_prediction": True,
        "blocks": {},
        "x0_y0_z0": {"x0": X0, "y0": Y0, "z0": Z0},
    }

    for start in NM_BLOCK_STARTS_D18_FIRST:
        size_cap = 2_000_000 if start != 0 else 50_000_000
        result = run_block(e4, colgen, target6_expr, nabla_b, start, size_cap=size_cap)
        cert["blocks"][str(start)] = result

    n_yes = sum(1 for b in cert["blocks"].values() if b["verdict"] == "YES")
    n_blocks = len(cert["blocks"])
    all_no_blocks = [s for s, b in cert["blocks"].items() if b["verdict"] == "NO"]
    cert["summary"] = {
        "n_blocks": n_blocks, "n_YES": n_yes, "n_NO": n_blocks - n_yes,
        "ALL_YES": n_yes == n_blocks,
        "any_NO_blocks": all_no_blocks,
    }
    if all_no_blocks:
        cert["interpretation"] = (
            f"S5=NO at block(s) {all_no_blocks} -- non-membership for the FULL legal-correction-"
            f"word space (over-approximated by V) at that/those block(s). Per the mathematician's "
            f"framing, this constitutes a complete discharge of T-56 condition (ii) within the "
            f"2-letter correction-word form, at least at this/these block(s) (a C-11-grade "
            f"upgrade). This does NOT by itself mean the branch is fully dead across all axes -- "
            f"only within this specific legal-correction-word universe at this/these NM block(s)."
        )
    else:
        cert["interpretation"] = (
            "S5=YES at all 4 blocks -- this stage (the 2-letter legal-correction-word universe, "
            "over-approximated via Delta/K/V) has lost its power to kill the branch. The branch "
            "tag remains DEAD-per-prior-sweep -> now UNDECIDED at this finer level (NOT 'revived' "
            "-- that word is not used per instruction). Next step per the mathematician would be "
            "L3."
        )
    cert["wall_seconds"] = time.time() - t0

    out_path = CERT_DIR / f"koubou158_sigma_image_v1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}")
    print(f"summary: {n_yes}/{n_blocks} YES, NO blocks: {all_no_blocks}")
    return cert


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

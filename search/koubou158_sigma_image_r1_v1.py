#!/usr/bin/env python3
"""koubou158_sigma_image_r1_v1.py

R1 (mathematician instruction, 2026-08-22): remove relaxation (1)
(contexts_31_to_3) from koubou158_sigma_image_v1's construction by building
Delta from ALL 31 registered contexts instead of just the 3 that feed
target6's own formula (xy, xz, yz).

D2 := < (pi(x0))_{31 contexts}, (pi(rho))_{31 contexts} > <= Ebar_B^31

Concretely: for each of the 31 registered contexts c_i = (ell_i, rho_i),
"letter x" substitutes to ell_i and "letter y" substitutes to rho_i (same
substitution rule as before, just applied to all 31 contexts at once, not
only 3). So:
    g1 = ( pi_B(eval(ell_1)), pi_B(eval(ell_2)), ..., pi_B(eval(ell_31)) )
    g2 = ( pi_B(eval(rho_1)), pi_B(eval(rho_2)), ..., pi_B(eval(rho_31)) )
D2 = <g1, g2> <= Ebar_B^31 (componentwise multiplication across all 31 slots).

S2-S5 are then re-run EXACTLY as in koubou158_sigma_image_v1.py (Schreier
generators of ker(F2 -> D2), Sigma(c) via the SAME target6-specific chain
rule -- Sigma's own formula only ever needs target6's 3 contexts, it is the
KERNEL c ranges over that gets tighter, not the Sigma formula itself), V
:= span, membership test against V + im(D2bar_B).

RELAXATION (2) (group_E4_to_barE) is UNCHANGED and still present here --
Delta/D2 still live in Ebar_B, not E4 itself. This file removes ONLY
relaxation (1). Per the mathematician's instruction: "NO が出た段でのみ主張
発生・YES は無主張" -- a NO here is a genuine tightened result (since
K_31 subseteq K_3 implies V_31 subseteq V_3, and NO at the smaller V_3 does
NOT already prove NO at V_31 -- V_31 must be checked in its own right,
which is exactly what this file does); a YES here proves nothing (same
one-directional soundness as v1/v1.1: over-approximation is sound only for
non-membership).

Delta definition, |Delta|, and the relaxation list are printed into the
receipt per the mathematician's convention (see cert.delta_definition,
cert.relaxations_remaining).
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))

import koubou158_sweep_v2 as sw
import koubou158_sat_newcoord_v1 as nc
import koubou158_witness_membership_v1 as wm
import koubou158_sigma_image_v1 as si

CERT_DIR = REPO_ROOT / "search" / "certs"
NM_BLOCK_STARTS_D18_FIRST = [36, 45, 54, 0]


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def enumerate_31_contexts(cofaces_3_4):
    """Reconstruct all 31 registered contexts (deduplicated by literal
    (ell,rho) word pair) from the same slot/pentagon/source construction
    used in build_22_targets. Returns a list of (ell_tuple, rho_tuple)."""
    contexts = []

    def add(ell, rho):
        contexts.append((tuple(ell), tuple(rho)))

    for slot in range(5):
        mapping = cofaces_3_4[slot]
        x = list(mapping[0])
        y = list(mapping[2])
        z = sw.inv_word(y + x)
        u = sw.inv_word(x + y)
        add(x, y)
        add(x, z)
        add(y, z)
        add(u, x)
        add(u, y)

    pent_ctx_words = [([1], [4]), ([4], [6]), ([4, 2], [6]), ([2, 1], [6, 5]), ([1], [5, 4])]
    for l, r in pent_ctx_words:
        add(l, r)

    src_ctx = [([1], [4]), ([1], [2]), ([4], [5]), ([4, 2], [6]), ([2, 1], [3]), ([2, 1], [6, 5])]
    for l, r in src_ctx:
        add(l, r)

    uniq = list(dict.fromkeys(contexts))
    require(len(uniq) == 31, f"expected 31 unique registered contexts, got {len(uniq)}")
    return uniq


def mulN(a, b):
    return tuple(sw.perm_mul9(a[i], b[i]) for i in range(len(a)))


def invN_identity(n):
    return (bytes(range(9)),) * n


def build_D2_and_schreier(e4, start, contexts_31, size_cap=2_000_000):
    x0v_list = []
    y0v_list = []
    for ell, rho in contexts_31:
        ellv = nc.pi_B_of_elt(e4.eval(list(ell)), start)
        rhov = nc.pi_B_of_elt(e4.eval(list(rho)), start)
        require(ellv is not None and rhov is not None,
                f"a context projects outside block-{start} invariant window")
        x0v_list.append(ellv)
        y0v_list.append(rhov)
    g = {1: tuple(x0v_list), 2: tuple(y0v_list)}
    n = len(contexts_31)

    identityN = invN_identity(n)
    transversal = {identityN: []}
    order = [identityN]
    tree_edges = set()
    queue = deque([identityN])
    while queue:
        cur = queue.popleft()
        for s in (1, 2):
            nxt = mulN(cur, g[s])
            if nxt not in transversal:
                transversal[nxt] = transversal[cur] + [s]
                tree_edges.add((cur, s))
                order.append(nxt)
                queue.append(nxt)
                require(len(order) <= size_cap, f"|D2| exceeded size_cap={size_cap} for block {start}")

    schreier_words = []
    for d in order:
        for s in (1, 2):
            if (d, s) in tree_edges:
                continue
            succ = mulN(d, g[s])
            word = sw.reduce_word(transversal[d] + [s] + sw.inv_word(transversal[succ]))
            schreier_words.append(word)

    require(len(schreier_words) == len(order) + 1,
            f"Schreier generator count mismatch for block {start} (D2)")
    return order, schreier_words


def run_block_r1(e4, colgen, target6_expr, nabla_b, start, contexts_31, size_cap=2_000_000):
    t0 = time.time()
    marks, ebar_B = nc.build_pi_B(e4, start)
    d2_elements, schreier_words = build_D2_and_schreier(e4, start, contexts_31, size_cap=size_cap)
    n_D2 = len(d2_elements)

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
        "n_D2": n_D2, "n_schreier_generators": len(schreier_words),
        "dim_V": dim_V, "dim_V_plus_imD2": dim_V_plus_imD2,
        "predicate (pi_*nabla_b in V+imD2bar)": member,
        "verdict_this_block": "INCONCLUSIVE_YES" if member else "NO_soundly_confirmed",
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
            result["separator_canonical"] = {"NOT_FOUND": detail}
            result["fallback_separator_backsub"] = {
                "terms": {f"{c},{e.hex()}": v for (c, e), v in phi_maybe.items()},
            }

    print(f"  R1 block {start}: |D2|={n_D2} dim_V={dim_V} dim(V+imD2)={dim_V_plus_imD2} "
          f"verdict={result['verdict_this_block']} ({result['wall_seconds']:.2f}s)")
    return result


def main():
    t0 = time.time()
    e4, colgen, q3 = sw.load_e4_checked()
    target6_expr = si.build_target6_expr(e4)
    nabla_b = target6_expr.grad_base(e4)
    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]
    contexts_31 = enumerate_31_contexts(cofaces_3_4)

    cert = {
        "schema": "shadow-atelier/koubou158-sigma-image-r1/v1",
        "generated_by": "search/koubou158_sigma_image_r1_v1.py",
        "generated_at_unix": time.time(),
        "spec_source": "mathematician verbatim, 2026-08-22 (R1: remove relaxation (1), "
                        "contexts_31_to_3, by rebuilding Delta as D2 <= Ebar_B^31)",
        "delta_definition": {
            "name": "D2",
            "formula": "D2 := <(pi(x0))_{31 contexts}, (pi(rho0))_{31 contexts}> <= Ebar_B^31",
            "generators": "g1[i] = pi_B(eval(context_i.ell)), g2[i] = pi_B(eval(context_i.rho)), "
                          "for i = 1..31 (the same substitution rule as v1's Delta, applied to "
                          "ALL 31 registered contexts instead of only 3)",
            "n_contexts": len(contexts_31),
        },
        "relaxations_remaining": ["group_E4_to_barE"],
        "relaxations_removed_this_pass": ["contexts_31_to_3"],
        "soundness_note": "NO here is a genuinely tightened, soundly-confirmed non-membership "
                          "result (K_31 subseteq K_3 was NOT itself sufficient to conclude NO at "
                          "the tighter V -- this is a fresh, independent measurement at V_31, not "
                          "an inference from v1's NO/YES). YES here is INCONCLUSIVE (same "
                          "one-directional soundness limit as v1/v1.1) -- per instruction, "
                          "no claim is made on YES blocks.",
        "blocks": {},
    }

    for start in NM_BLOCK_STARTS_D18_FIRST:
        size_cap = 2_000_000 if start != 0 else 50_000_000
        result = run_block_r1(e4, colgen, target6_expr, nabla_b, start, contexts_31, size_cap=size_cap)
        cert["blocks"][str(start)] = result

    n_no = sum(1 for b in cert["blocks"].values() if b["verdict_this_block"] == "NO_soundly_confirmed")
    n_inconclusive = len(cert["blocks"]) - n_no
    no_blocks = [s for s, b in cert["blocks"].items() if b["verdict_this_block"] == "NO_soundly_confirmed"]
    cert["summary"] = {
        "n_blocks": len(cert["blocks"]), "n_NO_soundly_confirmed": n_no,
        "n_INCONCLUSIVE_YES": n_inconclusive, "NO_blocks": no_blocks,
    }
    cert["claim"] = (
        f"{n_no}/4 blocks NO (soundly confirmed non-membership at V_31, blocks {no_blocks}); "
        f"{n_inconclusive}/4 blocks YES (INCONCLUSIVE, no claim per instruction). "
        "relaxation (1) removed; relaxation (2) (group E4->Ebar_B) remains -- see R2."
    )
    cert["claim_boundary_same_line_as_verdict"] = cert["claim"]
    cert["wall_seconds"] = time.time() - t0

    out_path = CERT_DIR / f"koubou158_sigma_image_r1_v1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}")
    print(cert["claim"])
    return cert


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

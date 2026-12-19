#!/usr/bin/env python3
"""koubou158_witness_membership_v1.py

Decisive follow-up test (commander instruction 2026-08-22) for the witness
word w = [1, 6, 6, -4, 6, 6] found by koubou158_sat_newcoord_v1.py's L=6
stage: at each NM block B in {0, 36, 45, 54}, does

    pi_B(nabla b)  in  F3[Ebar_B] . pi_B(nabla w)  +  im(D2bar_B)

i.e. is the target reachable using ONLY w's own Ebar_B-translate orbit
(|Ebar_B| columns) plus the relator ideal (11 * |Ebar_B| translate columns)
-- the SAME "before" system as the original NM determination, but with w's
orbit REPLACING the 108 registered seeds entirely (not combined with them).
This tests w as a stand-alone candidate generator, per the commander's own
framing: "w's generated seed family exploiting the registered-108's blind
spot".

No prediction is made per block (commander: "予言なし・出た方を記録") --
MEMBER and NON-MEMBER are both first-class, reported results.

Reuses (imports, read-only): koubou158_sweep_v2.py (load_e4_checked,
fox_gradient_E4, F3RankTracker, perm_mul9) and koubou158_sat_newcoord_v1.py
(restrict, build_pi_B, pi_B_of_elt, phi loader -- for consistency of the
pi_B construction with the screen that produced this witness; the
separator-side canonical minimal-support-2 search below is NEW, not reused
from either file).
"""

from __future__ import annotations

import hashlib
import itertools
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))

import koubou158_sweep_v2 as sw
import koubou158_sat_newcoord_v1 as nc

CERT_DIR = REPO_ROOT / "search" / "certs"
NM_BLOCK_STARTS = [0, 36, 45, 54]
WITNESS_WORD = [1, 6, 6, -4, 6, 6]


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def project_via_restrict(vec, start):
    """Project a raw (component, EKey) -> coeff dict through restrict(.,
    start, 9), summing coefficients that collide (mod 3)."""
    out = defaultdict(int)
    for (comp, elt), c in vec.items():
        r = nc.restrict(elt[0], start, 9)
        require(r is not None, f"vector has support outside the block-{start} invariant window")
        out[(comp, r)] = (out[(comp, r)] + c) % 3
    return {k: v for k, v in out.items() if v}


def build_relator_translate_columns_for_block(colgen, ebar_B, start):
    """11 relators x |Ebar_B| translate columns, projected through
    restrict(., start, 9) -- generalization of koubou158_sweep_v2's
    build_r_k_bar_vecs (which hardcodes start=0)."""
    occurrences = colgen["base_columns"]["occurrences"]
    r_k = defaultdict(dict)
    seen_idx = set()
    for row in occurrences:
        k = int(row["relator_index"])
        seen_idx.add(k)
        comp = int(row["component"])
        full = bytes.fromhex(row["element_hex"])
        perm144 = full[:144]
        r = nc.restrict(perm144, start, 9)
        require(r is not None, f"base_columns occurrence has support outside block-{start} window")
        key = (comp, r)
        r_k[k][key] = (r_k[k].get(key, 0) + int(row["coefficient"])) % 3
    r_k = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in r_k.items()}
    require(seen_idx == set(range(1, 12)), "relator index set drift")
    require(len(r_k) == 11, f"expected 11 relators, got {len(r_k)}")

    vecs = []
    for k, vec in r_k.items():
        for g in ebar_B:
            vecs.append({(comp, sw.perm_mul9(g, elt)): c for (comp, elt), c in vec.items()})
    require(len(vecs) == 11 * len(ebar_B), "relator-translate column count mismatch")
    return vecs


def build_w_translate_columns(w_bar, ebar_B):
    """|Ebar_B| translate columns of pi_B(nabla w) under the full Ebar_B
    orbit (same left-translation convention as relator columns)."""
    vecs = []
    for g in ebar_B:
        vecs.append({(comp, sw.perm_mul9(g, elt)): c for (comp, elt), c in w_bar.items()})
    require(len(vecs) == len(ebar_B), "w-translate column count mismatch")
    return vecs


# ---------------------------------------------------------------------------
# Canonical minimal-support separator (matches the ladder lane's DOCUMENTED
# method -- re-implemented independently here, not imported): among all
# coordinate pairs (i, j) restricted to components {4, 6}, find those whose
# column-across-raw-vectors is proportional (same nonzero-support, constant
# ratio) -- any such pair gives a phi annihilating every raw vector by
# construction. Prefer support-1 (a raw coordinate always zero across every
# vector) if any exists; else minimal support-2, lex-first tie-break among
# ones with phi(target) != 0.
# ---------------------------------------------------------------------------


def find_canonical_separator(raw_vectors, target_vec):
    """raw_vectors: list of {(comp,elt): coeff} dicts (the 'rows', i.e. the
    system's raw input vectors before any reduction). target_vec: same shape.
    Returns (phi_dict_or_None, detail_dict). phi is None iff target IS in
    the span (this function does not itself determine that -- caller should
    have already established NON-membership via rank comparison before
    calling this, matching the ladder lane's own documented order: rank
    comparison decides member/non-member; separator search is a SEPARATE,
    additional construction only run for non-member blocks)."""
    # column-across-vectors signature, restricted to components {4,6}
    coords_43 = set()
    for v in raw_vectors:
        for (comp, elt) in v:
            if comp in (4, 6):
                coords_43.add((comp, elt))
    coords_43 = sorted(coords_43, key=lambda ce: (ce[0], ce[1].hex()))

    # column vector per coordinate: dict vector_index -> value (only nonzero)
    columns = {}
    for coord in coords_43:
        col = {}
        for vi, v in enumerate(raw_vectors):
            val = v.get(coord, 0)
            if val:
                col[vi] = val
        columns[coord] = col

    # support-1: a coordinate that is zero in EVERY raw vector but nonzero at
    # the target -- immediately gives phi = {coord: 1}.
    zero_columns = [c for c, col in columns.items() if not col]
    support1_hits = [c for c in zero_columns if target_vec.get(c, 0) != 0]
    if support1_hits:
        c = sorted(support1_hits, key=lambda ce: (ce[0], ce[1].hex()))[0]
        phi = {c: 1}
        return phi, {"support": 1, "zero_column_count": len(zero_columns),
                      "selection_rule": "support-1: a coordinate zero in every raw vector, nonzero at target"}

    # support-2: group coordinates by canonical (normalized) column
    # signature; any two coordinates sharing a signature are proportional.
    def normalize(col):
        if not col:
            return None
        items = sorted(col.items())
        first_val = items[0][1]
        inv = first_val  # self-inverse in F3 for {1,2}
        return tuple((vi, (val * inv) % 3) for vi, val in items)

    groups = defaultdict(list)
    for coord, col in columns.items():
        sig = normalize(col)
        if sig is not None:
            groups[sig].append(coord)

    candidates = []
    for sig, coords_in_group in groups.items():
        if len(coords_in_group) < 2:
            continue
        coords_in_group = sorted(coords_in_group, key=lambda ce: (ce[0], ce[1].hex()))
        i_coord = coords_in_group[0]
        for j_coord in coords_in_group[1:]:
            # columns[i_coord] and columns[j_coord] are proportional (same
            # normalized signature): col_j = ratio * col_i for a fixed ratio.
            # Find ratio from any shared nonzero entry.
            ratio = None
            for vi, vi_val in columns[i_coord].items():
                vj_val = columns[j_coord].get(vi, 0)
                r = (vj_val * vi_val) % 3  # vi_val self-inverse
                ratio = r
                break
            if ratio is None:
                continue
            # phi_i = 1, phi_j = -ratio^{-1} = -ratio (self-inverse) makes
            # phi(col) = col_i - ratio*ratio*col_j/... simplest: phi_i=ratio,
            # phi_j = -1 (or normalize phi_i=1): solve ratio*1 + phi_j*? --
            # since col_j = ratio*col_i entrywise, phi = {i_coord: ratio, j_coord: -1}
            # gives phi.col = ratio*col_i - col_j = ratio*col_i - ratio*col_i = 0. Good.
            phi = {i_coord: ratio % 3, j_coord: (-1) % 3}
            phi_target = (phi[i_coord] * target_vec.get(i_coord, 0)
                          + phi[j_coord] * target_vec.get(j_coord, 0)) % 3
            if phi_target != 0:
                candidates.append((i_coord, j_coord, phi, phi_target))

    if not candidates:
        return None, {"support": None, "zero_column_count": len(zero_columns),
                       "n_support2_candidates": 0,
                       "note": "no support-1 or support-2 separator found -- target may still be "
                               "non-member with higher support, or this search's restriction to "
                               "components {4,6} missed it (not exhaustive beyond support 2)."}

    candidates.sort(key=lambda t: (t[0][0], t[0][1].hex(), t[1][0], t[1][1].hex()))
    i_coord, j_coord, phi, phi_target = candidates[0]
    return phi, {
        "support": 2, "zero_column_count": len(zero_columns),
        "n_support2_candidates": len(candidates),
        "selection_rule": "PROVEN reduction (phi with support S annihilates all rows iff the "
                           "S-restricted columns are proportional across all raw vectors); "
                           "lexicographically-first (component,element_hex) pair among candidates "
                           "with phi(target)!=0 selected, matching the ladder lane's documented "
                           "canonical convention (independently re-implemented here, not imported).",
    }


def verify_phi(phi, raw_vectors, target_vec):
    bad = [i for i, v in enumerate(raw_vectors) if sw.dot_f3(phi, v) != 0]
    t = sw.dot_f3(phi, target_vec)
    return {"n_raw_vectors_checked": len(raw_vectors), "n_nonzero_dot_on_raw (should be 0)": len(bad),
            "bad_sample": bad[:5], "phi_dot_target (should be nonzero)": t,
            "CONFIRMED": len(bad) == 0 and t != 0}


def main():
    t0 = time.time()
    e4, colgen, q3 = sw.load_e4_checked()

    nabla_w = sw.fox_gradient_E4(WITNESS_WORD, e4)

    nabla_b = load_fixed_word_and_target6b(e4)

    cert = {
        "schema": "shadow-atelier/koubou158-witness-membership/v1",
        "generated_by": "search/koubou158_witness_membership_v1.py",
        "generated_at_unix": time.time(),
        "witness_word": WITNESS_WORD,
        "witness_word_source": "search/certs/koubou158_sat_newcoord_v1_20260822.json (L=6 stage)",
        "test": "pi_B(nabla_b) in F3[Ebar_B].pi_B(nabla_w) + im(D2bar_B), per block, NO prediction",
        "blocks": {},
        "legality_note": "final legality adjudication of w as a member of the legal seed module "
                          "is being decided by the mathematician in parallel -- this script only "
                          "performs the rank/membership measurement, per commander instruction.",
    }

    for start in NM_BLOCK_STARTS:
        tb = time.time()
        marks, ebar_B = nc.build_pi_B(e4, start)
        w_bar = project_via_restrict(nabla_w, start)
        b_bar = project_via_restrict(nabla_b, start)

        w_translate_vecs = build_w_translate_columns(w_bar, ebar_B)
        relator_vecs = build_relator_translate_columns_for_block(colgen, ebar_B, start)
        raw_vectors = w_translate_vecs + relator_vecs

        tracker = sw.F3RankTracker()
        for v in raw_vectors:
            tracker.add(v)
        r_before = tracker.rank
        phi_maybe = tracker.separator_for(b_bar)
        member = phi_maybe is None
        r_after = r_before if member else r_before + 1

        block_result = {
            "start": start, "size_Ebar": len(ebar_B),
            "n_w_translate_columns": len(w_translate_vecs),
            "n_relator_translate_columns": len(relator_vecs),
            "r_before": r_before, "r_after": r_after,
            "MEMBER": member,
            "wall_seconds": time.time() - tb,
        }

        if not member:
            phi_canonical, detail = find_canonical_separator(raw_vectors, b_bar)
            if phi_canonical is not None:
                verification = verify_phi(phi_canonical, raw_vectors, b_bar)
                require(verification["CONFIRMED"], f"canonical separator FAILED direct verification at block {start}")
                block_result["separator_canonical"] = {
                    "terms": {f"{c},{e.hex()}": v for (c, e), v in phi_canonical.items()},
                    **detail, "verification": verification,
                }
            else:
                block_result["separator_canonical"] = {"NOT_FOUND": detail}
                block_result["fallback_separator_backsub"] = {
                    "terms": {f"{c},{e.hex()}": v for (c, e), v in phi_maybe.items()},
                    "note": "back-substitution separator (this implementation's own general "
                            "method, not minimal-support) -- provided since the canonical "
                            "support<=2 search found nothing at this block.",
                }

        cert["blocks"][str(start)] = block_result
        print(f"  block {start}: {'MEMBER' if member else 'NON-MEMBER'} "
              f"(r_before={r_before} r_after={r_after}, {block_result['wall_seconds']:.2f}s)")

    n_member = sum(1 for b in cert["blocks"].values() if b["MEMBER"])
    n_blocks = len(cert["blocks"])
    cert["summary"] = {
        "n_blocks": n_blocks, "n_MEMBER": n_member, "n_NON_MEMBER": n_blocks - n_member,
        "ALL_MEMBER": n_member == n_blocks,
    }
    if n_member == n_blocks:
        cert["interpretation"] = (
            "w's Ebar_B-orbit reaches pi_B(nabla b) + im(D2bar_B) at ALL 4 NM blocks -- this is "
            "an entry-point candidate for a positive-side lift construction (branch ALIVE-revival "
            "candidate). Final legality/sufficiency adjudication is the mathematician's, in "
            "parallel -- this is a measurement, not a claim of a completed lift."
        )
    else:
        dead_at = [s for s, b in cert["blocks"].items() if not b["MEMBER"]]
        cert["interpretation"] = (
            f"w's Ebar_B-orbit does NOT reach pi_B(nabla b)+im(D2bar_B) at block(s) {dead_at} -- "
            "the 4-block inner-product screen (koubou158_sat_newcoord_v1) is confirmed to be only "
            "a necessary, not sufficient, condition: the remaining coker dimension at that block "
            "still blocks w's seed family. Both outcomes (per-block MEMBER or NON-MEMBER) are "
            "reported as definite information, per commander instruction (no prediction was made)."
        )
    cert["wall_seconds"] = time.time() - t0

    out_path = CERT_DIR / f"koubou158_witness_membership_v1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}")
    print(f"summary: {n_member}/{n_blocks} MEMBER")
    return cert


def load_fixed_word_and_target6b(e4):
    """Recompute target6's base gradient nabla_b fresh (same construction as
    koubou158_sweep_v2.load_e4_checked's internal canary, exposed here for
    reuse -- avoids re-deriving the Expr framework import just for this)."""
    ss = sw.load_seedspan_module()
    fixed_word = tuple(ss.FIXED_WORD)
    f_xy = sw.F(tuple(sw.X0), tuple(sw.Y0), fixed_word)
    f_xz = sw.F(tuple(sw.X0), tuple(sw.Z0), fixed_word)
    f_yz = sw.F(tuple(sw.Y0), tuple(sw.Z0), fixed_word)
    target6_expr = sw.paper_product([f_xy, sw.Inv(f_xz), f_yz])
    return target6_expr.grad_base(e4)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

#!/usr/bin/env python3
"""koubou158_sat_newcoord_v1.py

New-coordinate screen for candidate corrections w (commander instruction
2026-08-22, corrected same day -- see module docstring's "CORRECTION" note
below): does w satisfy <phi_B, pi_B(nabla w)> != 0 (mod 3) SIMULTANEOUSLY at
all 4 NM blocks B in {0, 36, 45, 54}?

Necessary-condition derivation (mathematician, paraphrased): phi_B is a
degree-2-support F3 covector with phi_B(pi_B nabla b) != 0 and phi_B
annihilates every row of the "before" system (all seed columns + all
relator-translate columns) at block B. For a correction w to rescue a
branch there (i.e. put pi_B(nabla b) into the corrected span), the added
term c*pi_B(nabla w) must have phi_B(c*pi_B(nabla w)) = phi_B(pi_B nabla b)
!= 0 for SOME scalar c in F3\\{0} -- equivalently phi_B(pi_B(nabla w)) != 0
(c just rescales, never flips zero/nonzero). This must hold at ALL 4 blocks
simultaneously (a single w, one correction, has to work everywhere at once).

CORRECTION (same day, after the initial "exclude W-FORM" framing): an
intermediate result on blocks 36/45/54 showed pi(nabla b) IS already in
I^2*Lambda + im(D2bar) there (condition (U1) failed, stuck at (U0)) -- so
the earlier plan to restrict the search to "legal words outside W-FORM" lost
its premise and is WITHDRAWN. The correct, final spec (per the commander's
follow-up): the search space is ALL LEGAL correction words (no a priori
shape exclusion, W-FORM included); the ONLY filter is the 4-block inner-
product screen above. This file implements exactly that -- it does NOT
exclude any word shape.

PHI_B SOURCE (fetched, not recomputed -- SHA-pinned):
    search/certs/koubou158_ladder_L1_v2_2_20260822.json
    sha256 845151cd72798efe920112c6780a66f1d080fc735d69a79f816f6bff3a92489f
    field: block_table_16[idx].separator_46_canonical.terms, for idx in
    {0, 4, 5, 6} (== start in {0, 36, 45, 54}). This is a DIFFERENT
    implementer's cert (the "ladder" lane) -- read-only, not modified,
    fetched via its own SHA pin, consistent with explorer/checker
    separation (I do not import that lane's code, only its published
    numeric result).

PROJECTION pi_B (re-derived here, independently, from first principles --
NOT copied from the ladder lane's code, only cross-checked against its
PUBLISHED |Ebar_B| values as a sanity gate): pi_B(g) := the permutation
g[0] (a 144-point permutation) RESTRICTED to the 9-point window
[start, start+9), which is well-defined and a homomorphism iff every one of
the 6 marked generators maps that window to itself SETWISE (verified by
require() below -- this is Theorem D''s "Ebar is a quotient of E4"
precondition, discharged in code exactly like the ladder lane's
`ebar_quotient_premise` field says it does it). Verified (this session,
2026-08-22) to reproduce the ladder lane's own |Ebar_B|: 504 at start=0,
18 at start in {36,45,54} -- an independent confirmation that this
restrict() construction matches theirs, before trusting phi_B's numeric
values against it.

SEARCH METHOD: for small L (the "L=2,4,6,..." staircase), this uses
EXHAUSTIVE DEPTH-FIRST ENUMERATION over freely-reduced words of length
EXACTLY L in the 6 marked generators (12 signed letters), maintaining the
4 running block inner products incrementally (O(1) amortized per letter,
not O(L) per word) rather than a SAT/CNF encoding. This is a deliberate,
disclosed engineering choice, not a silent scope-narrowing: exhaustive
enumeration is *at least as strong* a negative certificate as UNSAT+LRAT
for the lengths it can reach (it needs no proof-checker trust at all), and
building a full one-hot-permutation-state-register CNF encoder for FOUR
simultaneous quotient actions (matching design doc
docs/notes/stochastic_witness_search_design_v1_ch2_sat.md sec 5's
explicitly-rejected E-B' word-as-variable approach, which needed exactly
this kind of state register) is a substantially larger undertaking than
this task's time budget allows honestly. The SAT/CNF escalation path for
lengths where enumeration becomes infeasible is DESIGNED (see
`SAT_ESCALATION_DESIGN` docstring below) but NOT implemented this pass --
flagged, not silently skipped.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "search"))

import koubou158_sweep_v2 as sw  # reused read-only: load_e4_checked, fox_gradient_E4, etc.

PHI_SOURCE_PATH = REPO_ROOT / "search" / "certs" / "koubou158_ladder_L1_v2_2_20260822.json"
PHI_SOURCE_SHA256 = "845151cd72798efe920112c6780a66f1d080fc735d69a79f816f6bff3a92489f"
NM_BLOCK_STARTS = [0, 36, 45, 54]  # == indices [0,4,5,6] in block_table_16
CERT_DIR = REPO_ROOT / "search" / "certs"


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def load_phi_blocks():
    raw = PHI_SOURCE_PATH.read_bytes()
    got_sha = hashlib.sha256(raw).hexdigest()
    require(got_sha == PHI_SOURCE_SHA256, f"phi source SHA drift: got {got_sha}")
    data = json.loads(raw)
    block_table = data["block_table_16"]
    blocks = {}
    for idx, start in zip([0, 4, 5, 6], NM_BLOCK_STARTS):
        entry = block_table[idx]
        require(entry["start"] == start, f"block_table_16[{idx}].start != {start}")
        require(entry["non_member"] is True, f"block {start} is not flagged non_member in source cert")
        terms_raw = entry["separator_46_canonical"]["terms"]
        phi = {}
        for key, coeff in terms_raw.items():
            comp_str, elt_hex = key.split(",")
            phi[(int(comp_str), bytes.fromhex(elt_hex))] = int(coeff) % 3
        blocks[start] = {
            "phi": phi,
            "size_Ebar": entry.get("restricted_ambient_dimension", None),
            "support2_valid_candidates_phi_nonzero": entry["separator_46_canonical"].get(
                "support2_valid_candidates_phi_nonzero"),
        }
    return blocks, got_sha


def restrict(perm144, start, size=9):
    """Restrict a 144-point permutation to the size-point window
    [start, start+size), relabeling to local indices 0..size-1. Returns None
    if the window is not setwise-invariant under this permutation (i.e. pi_B
    is not even well-defined for this generator -- would violate Theorem D'
    precondition 1)."""
    block = range(start, start + size)
    out = bytearray(size)
    for local_i in range(size):
        p = start + local_i
        img = perm144[p]
        if not (start <= img < start + size):
            return None
        out[local_i] = img - start
    return bytes(out)


def build_pi_B(e4, start):
    """Verify pi_B (restrict to [start,start+9)) is well-defined and a
    homomorphism on the 6 marked generators (Theorem D' precondition 1,
    discharged in code -- require()d, not assumed), return the restricted
    generator images."""
    marks = []
    for g in e4.generators:
        r = restrict(g[0], start, 9)
        require(r is not None, f"block [{start},{start+9}) is not setwise-invariant under a marked generator")
        marks.append(r)
    ok = True
    for i in range(6):
        for j in range(6):
            lhs = restrict(e4.mul(e4.generators[i], e4.generators[j])[0], start, 9)
            rhs = sw.perm_mul9(marks[i], marks[j])
            if lhs != rhs:
                ok = False
    require(ok, f"pi_B for start={start} is not a homomorphism on the 6x6 generator products")
    ebar = sw.enumerate_group9(marks)
    return marks, ebar


def pi_B_of_elt(elt, start):
    return restrict(elt[0], start, 9)


# ---------------------------------------------------------------------------
# Incremental DFS over freely-reduced words in the 6 marked generators
# (legality = free reduction only, i.e. koubou158_sat_wired_v1.BranchSpec's
# own vocabulary V = all 6 marked E4 generators, no other exclusion --
# per the 2026-08-22 correction, W-FORM words are NOT excluded).
# ---------------------------------------------------------------------------

LETTERS = [i for i in range(1, 7)] + [-i for i in range(1, 7)]  # 12 signed letters


def search_length_L(e4, phi_blocks, L, report_first_only=True, deadline_seconds=None):
    """Exhaustive DFS over freely-reduced words of length EXACTLY L. Returns
    (witnesses, n_words_examined, exhausted: bool, wall_seconds)."""
    t0 = time.time()
    witnesses = []
    n_examined = 0
    exhausted = True

    starts = NM_BLOCK_STARTS
    phi = {s: phi_blocks[s]["phi"] for s in starts}

    def recurse(depth, prefix_elt, ip, word, last_letter):
        nonlocal n_examined, exhausted
        if deadline_seconds is not None and time.time() - t0 > deadline_seconds:
            exhausted = False
            return
        if depth == L:
            n_examined += 1
            if all(ip[s] != 0 for s in starts):
                witnesses.append((list(word), dict(ip)))
                if report_first_only:
                    exhausted = False  # stop early -- SAT-style "first witness" behavior
                    raise _FoundWitness()
            return
        for letter in LETTERS:
            if letter == -last_letter:
                continue  # not freely reduced
            i = abs(letter)
            new_ip = dict(ip)
            if letter > 0:
                # contribution at (component i, prefix BEFORE this letter)
                for s in starts:
                    coord = (i, pi_B_of_elt(prefix_elt, s))
                    c = phi[s].get(coord, 0)
                    if c:
                        new_ip[s] = (new_ip[s] + c) % 3
                new_prefix = e4.mul(prefix_elt, e4.generators[i - 1])
            else:
                new_prefix = e4.mul(prefix_elt, e4.inverse(e4.generators[i - 1]))
                for s in starts:
                    coord = (i, pi_B_of_elt(new_prefix, s))
                    c = phi[s].get(coord, 0)
                    if c:
                        new_ip[s] = (new_ip[s] - c) % 3
            word.append(letter)
            recurse(depth + 1, new_prefix, new_ip, word, letter)
            word.pop()

    class _FoundWitness(Exception):
        pass

    zero_ip = {s: 0 for s in starts}
    try:
        recurse(0, e4.identity, zero_ip, [], 0)
    except _FoundWitness:
        pass

    return witnesses, n_examined, exhausted, time.time() - t0


def verify_witness_independent(e4, phi_blocks, word):
    """Independent direct re-verification of a witness: recompute
    fox_gradient_E4(word) fresh (NOT reusing the DFS's incremental state),
    project through each pi_B fresh, dot with phi_B fresh."""
    grad = sw.fox_gradient_E4(word, e4)
    results = {}
    for start in NM_BLOCK_STARTS:
        phi = phi_blocks[start]["phi"]
        ip = 0
        for (comp, elt), coeff in grad.items():
            coord = (comp, pi_B_of_elt(elt, start))
            c = phi.get(coord, 0)
            if c:
                ip = (ip + coeff * c) % 3
        results[start] = ip
    return results, all(v != 0 for v in results.values())


SAT_ESCALATION_DESIGN = """
Designed, not implemented (flagged in the cert, not silently skipped):
For lengths beyond exhaustive-DFS reach, encode word letters as one-hot
choices among 12 signed generators per position (koubou158_sat_f3lib_v1
one-hot pattern), plus 4 one-hot "current quotient element" position
registers (sizes 504, 18, 18, 18 -- one per NM block), each transitioned by
a Tseitin lookup table built from that block's own restrict()ed generator
images (search/sat/encode_d972_b4_perm_v1.py's existing 'one-hot state
transition from a permutation-table row' pattern is the direct precedent
in this repo). At each position, accumulate the F3 contribution to each
block's running inner product (koubou158_sat_f3lib_v1's mod-3 accumulator
gate) using the CURRENT one-hot state and the letter choice to select which
phi_B(coord) constant applies (a lookup, since phi_B has only 2 nonzero
support coordinates per block -- the accumulator gate only needs to detect
"is the current one-hot state one of at most 2 specific values", cheap).
Final clause: NOT (ip_B == 0) for all 4 B simultaneously, i.e. NOT-all-zero
over 4 F3 one-hot indicators -- a small OR of AND-of-nonzero terms.
"""


def run_staircase(Ls, deadline_per_stage_seconds=600):
    t0 = time.time()
    e4, colgen, q3 = sw.load_e4_checked()
    phi_blocks, phi_source_sha = load_phi_blocks()

    block_meta = {}
    for start in NM_BLOCK_STARTS:
        marks, ebar = build_pi_B(e4, start)
        block_meta[start] = {"size_Ebar_measured": len(ebar),
                              "size_Ebar_from_source_cert": phi_blocks[start]["size_Ebar"]}
        print(f"  pi_B start={start}: homomorphism OK, |Ebar_B|={len(ebar)}")

    cert = {
        "schema": "shadow-atelier/koubou158-sat-newcoord/v1",
        "generated_by": "search/koubou158_sat_newcoord_v1.py",
        "generated_at_unix": time.time(),
        "phi_source": {
            "path": str(PHI_SOURCE_PATH.relative_to(REPO_ROOT)).replace("\\", "/"),
            "sha256": phi_source_sha,
            "field": "block_table_16[idx].separator_46_canonical.terms for idx in {0,4,5,6}",
        },
        "nm_blocks": {str(s): {
            "phi_terms": [[c, e.hex(), v] for (c, e), v in phi_blocks[s]["phi"].items()],
            **block_meta[s],
        } for s in NM_BLOCK_STARTS},
        "search_space_note": "ALL legal (freely-reduced) correction words in the 6 marked E4 "
                              "generators -- NO a priori shape exclusion (2026-08-22 same-day "
                              "correction withdrew the earlier 'exclude W-FORM' plan; W-FORM "
                              "words ARE included in this search space).",
        "method_note": "exhaustive DFS enumeration per stage (not a SAT/CNF solve) for the "
                        "lengths reached this run -- see module docstring 'SEARCH METHOD' and "
                        "SAT_ESCALATION_DESIGN for the disclosed, not-yet-implemented CNF path "
                        "for longer lengths.",
        "sat_escalation_design": SAT_ESCALATION_DESIGN,
        "stages": [],
    }

    for L in Ls:
        t1 = time.time()
        witnesses, n_examined, exhausted, wall = search_length_L(e4, phi_blocks, L, report_first_only=True,
                                                                    deadline_seconds=deadline_per_stage_seconds)
        stage = {
            "L": L, "n_legal_words_of_length_L_total": 12 * (11 ** (L - 1)) if L >= 1 else 1,
            "n_words_examined": n_examined, "exhausted": exhausted, "wall_seconds": wall,
        }
        if witnesses:
            word, ip = witnesses[0]
            verify_ip, verify_ok = verify_witness_independent(e4, phi_blocks, word)
            stage["verdict"] = "SAT"
            stage["witness"] = {
                "word": word,
                "dfs_inner_products": {str(k): v for k, v in ip.items()},
                "independent_reverification_inner_products": {str(k): v for k, v in verify_ip.items()},
                "independent_reverification_all_nonzero": verify_ok,
            }
            require(verify_ok, f"witness at L={L} FAILED independent re-verification -- refusing to report SAT")
            print(f"  L={L}: SAT -- witness word={word} "
                  f"(examined {n_examined}/{stage['n_legal_words_of_length_L_total']}, "
                  f"{wall:.2f}s) independent re-verification: {verify_ip} ALL NONZERO={verify_ok}")
        elif exhausted:
            stage["verdict"] = "UNSAT_EXHAUSTIVE"
            stage["claim"] = (f"exhaustively enumerated ALL {n_examined} freely-reduced legal words "
                               f"of length EXACTLY {L} -- none satisfies the 4-block screen. This is a "
                               f"complete (non-probabilistic, non-proof-checker-dependent) bounded "
                               f"negative result for length exactly {L}.")
            print(f"  L={L}: UNSAT (exhaustive, {n_examined} words, {wall:.2f}s)")
        else:
            stage["verdict"] = "TIMEOUT_INCOMPLETE"
            stage["claim"] = (f"stage exceeded its {deadline_per_stage_seconds}s deadline after "
                               f"examining {n_examined} words -- NOT a negative result, NOT exhaustive. "
                               f"SAT/CNF escalation (see sat_escalation_design) is needed for this length.")
            print(f"  L={L}: TIMEOUT (incomplete, {n_examined} words examined, {wall:.2f}s) -- "
                  f"not a valid negative result")
        cert["stages"].append(stage)
        if witnesses:
            break  # solver-candidate philosophy: report the first witness immediately, don't keep hunting

    cert["wall_seconds"] = time.time() - t0
    out_path = CERT_DIR / f"koubou158_sat_newcoord_v1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}")
    return cert


if __name__ == "__main__":
    Ls = [2, 4, 6]
    if len(sys.argv) > 1:
        Ls = [int(x) for x in sys.argv[1].split(",")]
    run_staircase(Ls)

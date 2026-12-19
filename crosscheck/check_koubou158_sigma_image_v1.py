"""check_koubou158_sigma_image_v1.py

Independent second system for the S1-S5 legal-correction-span measurement
(commander instruction 2026-08-22, mathematician spec, relayed after the
SAT leg's witness was ruled inadmissible: legal corrections must be
2-LETTER WORDS c(x,y) -- not PB4 words -- with an exponent-sum mod 3
pre-filter). Implementer B is building the producer from the SAME spec;
this file is written from the spec text only, without reading B's code
(searcher/checker separation, though per commander instruction 2026-08-22
/ CV-9 ruling 1325, byte-identical intermediate agreement is NOT required
here -- only |Delta|, dim V, dim(V + im D2bar), and the per-block verdict
are the comparison target).

SPEC (S1-S5), as given:

  S1  Delta := < (pi(x0)_xy, pi(x0)_xz, pi(y0)_yz),
                 (pi(y0)_xy, pi(z0)_xz, pi(z0)_yz) >  <=  Ebar^3
      (2-generator; |Delta| measured directly)

  S2  K := ker(F2 -> Delta)  (F2 = free group on {x,y}, the SAME 2-letter
      alphabet FIXED_WORD/legal-correction words live in). By
      Nielsen-Schreier, K is free of rank |Delta|*(2-1)+1 = |Delta|+1.

  S3  for each of the |Delta|+1 Schreier generators c of K:
      Sigma(c) := Cbar*([c]_yz - [c]_xz) + [c]_xy   (the SAME closed-form
      chain-rule formula as the registered-108-seed family, sec 2.3' of
      docs/notes/direct_membership_design_v1_addendum_v1_1.md, applied to
      c instead of a registered seed word)

  S4  V := span_F3{ Sigma(c) }  (rank measured)

  S5  pi_*(nabla b)  IN  V + im(D2bar)  ?   at each NM block (index in
      {0,4,5,6}, i.e. block starts {0,36,45,54} -- the same 4 NON-MEMBER
      blocks from the L1/D18 ladder)

INTERPRETATION OF S1's subscript notation (worked out from the shared
(xy)/(xz)/(yz)-context convention used throughout this lane, X0=[4],
Y0=[6], Z0=[-4,-6]): "pi(x0)_ctx" means "the image, under context ctx's
substitution homomorphism F2 -> Ebar (letter-1 -> ctx's first word,
letter-2 -> ctx's second word), of the free generator that maps to x0
in THAT context". Concretely: letter "1" (=x) maps to X0 in context xy
(subst (X0,Y0)) and ALSO to X0 in context xz (subst (X0,Z0)), but to Y0
in context yz (subst (Y0,Z0)) -- because context yz substitutes
letter-1->Y0, letter-2->Z0. So:
    gen1 = (pi(X0), pi(X0), pi(Y0))   =: (xbar, xbar, ybar)
    gen2 = (pi(Y0), pi(Z0), pi(Z0))   =: (ybar, zbar, zbar)
where xbar=pi(e4.eval(X0)), ybar=pi(e4.eval(Y0)), zbar=pi(e4.eval(Z0))
(block-projected E4 group VALUES, not gradients) -- three fixed,
directly-computable Ebar elements per block. This makes Delta = image of
the diagonal map (psi_xy, psi_xz, psi_yz): F2 -> Ebar^3, where psi_ctx is
context ctx's own substitution homomorphism F2 -> Ebar (x,y |-> the
context's two words' Ebar-images) -- i.e. Delta records exactly how a
general 2-letter correction word c(x,y) behaves simultaneously under all
three chain-rule contexts.

K^(3) OVER-APPROXIMATION CAVEAT (commander's own flag, honestly carried
here): this script builds K = ker(F2 -> Delta) IN FULL -- it does NOT
further intersect K with the exponent-sum-mod-3 pre-filter that the
legal-correction definition (per mathematician's ruling on the SAT
witness) also requires. So V = span{Sigma(c) : c in K's Schreier
generators} is a (possibly strict) SUPERSET of the true legal-correction
image span. Consequence for S5's two directions:
  - S5 = NO (pi_*nabla_b NOT in V+im(D2bar)) at some block: VALID and
    actually STRONGER than needed (true legal span subseteq V, so
    non-membership in the larger V+im(D2bar) implies non-membership in
    the true, smaller span too) -- this soundly discharges condition (ii)
    at that block.
  - S5 = YES (IS in V+im(D2bar)) at ALL blocks: NOT dispositive for the
    TRUE (possibly strictly smaller) legal-correction span -- reported
    honestly as inconclusive-for-this-pass, not as "condition (ii) fails
    to discharge" (that would require checking the true, filtered span).

INDEPENDENCE: own IndependentPc/E4 class (fresh inline copy, same
algorithm class as this repo's other independent checkers but not a
shared import), own Fox-gradient / Schreier-generator / F3BitSpace code.
No import of search/koubou158_*.py or search/d972_b345_seedspan_triple4_v1.py.
q3_chief (raw group-presentation data) is read directly as a frozen,
SHA-pinned INPUT -- not a producer intermediate value.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import defaultdict, deque
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "check-koubou158-sigma-image/v1"

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

BLOCKS = [(36, "D18a"), (45, "D18b"), (54, "D18c"), (0, "L1")]
BLOCK_SIZE = 9
DELTA_SAFETY_CAP = 300000  # abort-and-report-honestly threshold, not a silent cap


def require(cond: Any, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def sha_file(path: Path) -> str:
    d = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            d.update(block)
    return d.hexdigest()


# --- independent E4 arithmetic (fresh inline copy) ---
def perm_mul(a: bytes, b: bytes) -> bytes:
    return bytes(b[a[i]] for i in range(len(a)))


def perm_inv(a: bytes) -> bytes:
    out = [0] * len(a)
    for i, im in enumerate(a):
        out[im] = i
    return bytes(out)


def perm_one(n: int) -> bytes:
    return bytes(range(n))


class IndependentPc:
    def __init__(self, pb4: dict[str, Any]) -> None:
        self.n = int(pb4["generator_count"])
        require(all(o == 3 for o in pb4["relative_orders"]), "pc relative orders")
        self.power = [tuple(int(x) for x in row) for row in pb4["power_relations"]]
        self.conj: dict[tuple[int, int], tuple[int, ...]] = {}
        for row in pb4["conjugate_relations"]:
            self.conj[(row["i"], row["j"])] = tuple(int(x) for x in row["coords"])
        self._inv_gen = [tuple(int(x) for x in row["inverse_coords"]) for row in pb4["marked_generators"]]

    def one(self) -> bytes:
        return bytes(self.n)

    def coords_word(self, coords: tuple[int, ...]) -> list[int]:
        out = []
        for idx, exp in enumerate(coords, start=1):
            out.extend([idx] * exp)
        return out

    def collect(self, word: list[int]) -> bytes:
        tokens: list[int] = []
        for x in word:
            if x > 0:
                tokens.append(x)
            else:
                tokens.extend(self.coords_word(self._inv_gen[-x - 1]))
        changed = True
        while changed:
            changed = False
            for pos in range(len(tokens) - 1):
                a, b = tokens[pos], tokens[pos + 1]
                if a > b:
                    tokens[pos:pos + 2] = [b] + self.coords_word(self.conj[(a, b)])
                    changed = True
                    break
            if changed:
                continue
            pos = 0
            while pos < len(tokens):
                j = pos
                while j < len(tokens) and tokens[j] == tokens[pos]:
                    j += 1
                if j - pos >= 3:
                    tokens[pos:pos + 3] = self.coords_word(self.power[tokens[pos] - 1])
                    changed = True
                    break
                pos = j
        row = [0] * self.n
        for x in tokens:
            row[x - 1] += 1
        require(all(0 <= v < 3 for v in row), "pc collected exponent range")
        return bytes(row)

    def mul(self, a: bytes, b: bytes) -> bytes:
        return self.collect(self.coords_word(tuple(a)) + self.coords_word(tuple(b)))

    def inverse(self, a: bytes) -> bytes:
        word: list[int] = []
        for idx in range(self.n, 0, -1):
            for _ in range(a[idx - 1]):
                word.extend(self.coords_word(self._inv_gen[idx - 1]))
        return self.collect(word)


class E4:
    def __init__(self, q3_data: dict[str, Any]) -> None:
        pb4 = q3_data["groups"]["PB4"]
        q4model = q3_data["coarse_models"]["Q4"]
        self.degree = q4model["degree"]
        self.pc = IndependentPc(pb4)
        self.marks_perm = [bytes(int(x) - 1 for x in row) for row in q4model["marked_permutations"]]
        self.marks_pc = [bytes(int(x) for x in row["coords"]) for row in pb4["marked_generators"]]
        self.identity = (perm_one(self.degree), self.pc.one())

    def mul(self, a, b):
        return perm_mul(a[0], b[0]), self.pc.mul(a[1], b[1])

    def inverse(self, a):
        return perm_inv(a[0]), self.pc.inverse(a[1])

    def gen(self, i: int):
        return self.marks_perm[i - 1], self.marks_pc[i - 1]

    def eval(self, word: list[int]):
        val = self.identity
        for letter in word:
            val = self.mul(val, self.gen(letter) if letter > 0 else self.inverse(self.gen(-letter)))
        return val


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inv_word(word: list[int]) -> list[int]:
    return reduce_word([-x for x in reversed(word)])


def substitute2(word2: list[int], x_word: list[int], y_word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word2:
        if letter == 1:
            out.extend(x_word)
        elif letter == -1:
            out.extend(inv_word(x_word))
        elif letter == 2:
            out.extend(y_word)
        elif letter == -2:
            out.extend(inv_word(y_word))
        else:
            raise RuntimeError("alphabet")
        out = reduce_word(out)
    return out


def fox_gradient(e4: E4, word: list[int]) -> dict:
    acc: dict = defaultdict(int)
    prefix = e4.identity
    for letter in word:
        i = abs(letter)
        if letter > 0:
            acc[(i, prefix)] += 1
            prefix = e4.mul(prefix, e4.gen(i))
        else:
            prefix = e4.mul(prefix, e4.inverse(e4.gen(i)))
            acc[(i, prefix)] += -1
    return {k: v % 3 for k, v in acc.items() if v % 3}


def add_vec(a: dict, b: dict) -> dict:
    out: dict = defaultdict(int)
    for k, v in a.items():
        out[k] = (out[k] + v) % 3
    for k, v in b.items():
        out[k] = (out[k] + v) % 3
    return {k: v for k, v in out.items() if v}


def neg_vec(a: dict) -> dict:
    return {k: (-v) % 3 for k, v in a.items()}


def translate_vec(e4: E4, v: dict, g) -> dict:
    out: dict = defaultdict(int)
    for (comp, elt), c in v.items():
        new_elt = e4.mul(g, elt)
        out[(comp, new_elt)] = (out[(comp, new_elt)] + c) % 3
    return {k: c for k, c in out.items() if c}


# --- PB4 relators (own reimplementation) ---
def pb_pairs(rank: int) -> list[list[int]]:
    return [[i, j] for i in range(1, rank) for j in range(i + 1, rank + 1)]


def pair_index(rank: int, pair: list[int]) -> int:
    return pb_pairs(rank).index(pair) + 1


def artin_step(rank: int, letter: int) -> list[list[int]]:
    i = abs(letter)
    images = [[j] for j in range(1, rank + 1)]
    if letter > 0:
        images[i - 1], images[i] = [i, i + 1, -i], [i]
    else:
        images[i - 1], images[i] = [i + 1], [-(i + 1), i, i + 1]
    return images


def word_substitute_letters(word: list[int], images: list[list[int]]) -> list[int]:
    out: list[int] = []
    for letter in word:
        out.extend(images[letter - 1] if letter > 0 else inv_word(images[-letter - 1]))
        out = reduce_word(out)
    return out


def artin_images(rank: int, braid: list[int]) -> list[list[int]]:
    images = [[j] for j in range(1, rank + 1)]
    for letter in braid:
        step = artin_step(rank, letter)
        images = [word_substitute_letters(w, step) for w in images]
    return images


def aij_braid(i: int, j: int) -> list[int]:
    return list(range(j - 1, i, -1)) + [i, i] + [-k for k in range(i + 1, j)]


def pure_relations(rank: int) -> list[list[int]]:
    if rank == 2:
        return []
    old_pairs = pb_pairs(rank - 1)
    old_map = [[pair_index(rank, p)] for p in old_pairs]
    rels = [word_substitute_letters(w, old_map) for w in pure_relations(rank - 1)]
    kernel = [[pair_index(rank, [k, rank])] for k in range(1, rank)]
    for i, j in old_pairs:
        g = pair_index(rank, [i, j])
        action = artin_images(rank - 1, aij_braid(i, j))
        for k in range(1, rank):
            h = pair_index(rank, [k, rank])
            rels.append(reduce_word([-g, h, g] + inv_word(word_substitute_letters(action[k - 1], kernel))))
    return rels


# --- F3 bit-packed linear algebra ---
class F3BitSpace:
    def __init__(self, n: int) -> None:
        self.n = n
        self.mask = (1 << n) - 1

    def vec(self, d: dict) -> tuple[int, int]:
        p1 = p2 = 0
        for i, c in d.items():
            c %= 3
            if c == 1:
                p1 |= (1 << i)
            elif c == 2:
                p2 |= (1 << i)
        return (p1, p2)

    def add(self, v, w):
        v1, v2 = v
        w1, w2 = w
        zero_v = self.mask & ~(v1 | v2)
        zero_w = self.mask & ~(w1 | w2)
        out1 = (v1 & zero_w) | (zero_v & w1) | (v2 & w2)
        out2 = (v2 & zero_w) | (zero_v & w2) | (v1 & w1)
        return (out1, out2)

    def neg(self, v):
        return (v[1], v[0])

    def sub(self, v, w):
        return self.add(v, self.neg(w))

    def scale(self, v, c):
        c %= 3
        if c == 0:
            return (0, 0)
        return v if c == 1 else self.neg(v)

    def leading(self, v) -> int:
        u = v[0] | v[1]
        if u == 0:
            return -1
        return (u & -u).bit_length() - 1

    def coeff_at(self, v, pos: int) -> int:
        if (v[0] >> pos) & 1:
            return 1
        if (v[1] >> pos) & 1:
            return 2
        return 0

    def dot(self, v, w) -> int:
        v1, v2 = v
        w1, w2 = w
        ones = (v1 & w1) | (v2 & w2)
        twos = (v1 & w2) | (v2 & w1)
        return (bin(ones).count("1") + 2 * bin(twos).count("1")) % 3


class F3BitEchelon:
    def __init__(self, sp: F3BitSpace, pivots=None) -> None:
        self.sp = sp
        self.pivots: dict = dict(pivots) if pivots else {}

    def clone(self) -> "F3BitEchelon":
        return F3BitEchelon(self.sp, self.pivots)

    def reduce(self, v):
        sp = self.sp
        while True:
            p = sp.leading(v)
            if p < 0:
                return v, -1
            basis = self.pivots.get(p)
            if basis is None:
                return v, p
            c = sp.coeff_at(v, p)
            v = sp.sub(v, sp.scale(basis, c))

    def add(self, v) -> bool:
        sp = self.sp
        v, p = self.reduce(v)
        if p < 0:
            return False
        c = sp.coeff_at(v, p)
        if c == 2:
            v = sp.neg(v)
        self.pivots[p] = v
        return True

    def rank(self) -> int:
        return len(self.pivots)

    def rref(self) -> None:
        sp = self.sp
        ordered = sorted(self.pivots, reverse=True)
        for p in ordered:
            v = self.pivots[p]
            for q in sorted(x for x in self.pivots if x > p):
                c = sp.coeff_at(v, q)
                if c:
                    v = sp.sub(v, sp.scale(self.pivots[q], c))
            self.pivots[p] = v

    def extract_separator(self, target):
        sp = self.sp
        self.rref()
        v, f0 = self.reduce(target)
        if f0 < 0:
            return None
        cd = {f0: 1}
        for p, rv in self.pivots.items():
            co = sp.coeff_at(rv, f0)
            if co:
                cd[p] = (-co) % 3
        return sp.vec(cd)


def enumerate_group9(gens: list[bytes]) -> list[bytes]:
    identity = bytes(range(9))
    seen = {identity}
    queue = deque([identity])
    while queue:
        cur = queue.popleft()
        for g in gens:
            nxt = perm_mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return sorted(seen)


def restrict(g: bytes, start: int, size: int) -> bytes:
    seg = g[start:start + size]
    require(sorted(seg) == list(range(start, start + size)), f"block[{start}:{start+size}] not invariant")
    return bytes(x - start for x in seg)


def enum_delta(g1: tuple, g2: tuple, size: int, cap: int) -> dict:
    """Forward-only BFS (multiplying by g1/g2 only, no explicit inverses --
    valid because Delta is a FINITE group: every element's inverse is some
    positive power of itself, so the sub-MONOID generated by {g1,g2}
    equals the SUBGROUP generated by {g1,g2}). Returns transversal:
    Ebar^3-element -> Schreier transversal word (list of ints, alphabet
    {1,2} only -- positive letters, standard R-S convention), PLUS
    tree_edge: Ebar^3-element -> (parent_element, letter) for every
    non-root element (needed to classify Schreier generators as
    trivial/nontrivial below)."""
    identity3 = (bytes(range(size)),) * 3
    transversal = {identity3: []}
    tree_edge: dict = {}
    queue = deque([identity3])
    gens = {1: g1, 2: g2}
    while queue:
        cur = queue.popleft()
        cur_word = transversal[cur]
        for s in (1, 2):
            g = gens[s]
            nxt = tuple(perm_mul(cur[i], g[i]) for i in range(3))
            if nxt not in transversal:
                require(len(transversal) < cap, f"Delta enumeration exceeded safety cap {cap}")
                transversal[nxt] = cur_word + [s]
                tree_edge[nxt] = (cur, s)
                queue.append(nxt)
    return transversal, tree_edge


def schreier_generators(transversal: dict, tree_edge: dict, g1: tuple, g2: tuple, size: int) -> list[list[int]]:
    """|Delta|+1 nontrivial Schreier generators of K=ker(F2->Delta), per
    the standard Reidemeister-Schreier construction: for each delta in
    Delta (transversal element) and each POSITIVE letter s in {1,2},
    the candidate c_{delta,s} = t_delta + [s] + inv(t_{delta*g_s}) is
    TRIVIAL iff (delta,s) is exactly the tree edge that discovered
    delta*g_s (i.e. this edge IS a spanning-tree edge); otherwise it is
    one of the |Delta|+1 free generators of K."""
    gens = {1: g1, 2: g2}
    out: list[list[int]] = []
    for delta, t_delta in transversal.items():
        for s in (1, 2):
            g = gens[s]
            nxt = tuple(perm_mul(delta[i], g[i]) for i in range(3))
            edge = tree_edge.get(nxt)
            if edge is not None and edge == (delta, s):
                continue  # tree edge -- trivial Schreier generator
            t_nxt = transversal[nxt]
            word = reduce_word(t_delta + [s] + inv_word(t_nxt))
            out.append(word)
    return out


def project(v: dict, start: int, size: int) -> dict:
    out: dict = defaultdict(int)
    for (comp, elt), c in v.items():
        key = (comp, bytes(x - start for x in elt[0][start:start + size]))
        out[key] = (out[key] + c) % 3
    return {k: c for k, c in out.items() if c}


def main() -> int:
    t_start = time.perf_counter()

    full = ROOT / Q3_CHIEF
    require(full.is_file(), "q3_chief receipt missing")
    require(full.stat().st_size == Q3_CHIEF_BYTES, "q3_chief byte drift")
    got_sha = sha_file(full)
    require(got_sha == Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))

    e4 = E4(q3)

    pb4_rels = q3["formulas"]["presentations"]["PB4"]["relations"]
    require(len(pb4_rels) == 11, "PB4 relation count")
    rk = [fox_gradient(e4, r) for r in pb4_rels]

    A_word = substitute2(FIXED_WORD, X0, Y0)
    B_word = substitute2(FIXED_WORD, X0, Z0)
    C_word = substitute2(FIXED_WORD, Y0, Z0)
    Cbar_E4 = e4.eval(C_word)
    h1_word = reduce_word(C_word + inv_word(B_word) + A_word)
    nabla_b_E4 = fox_gradient(e4, h1_word)

    x0_val = e4.eval(X0)
    y0_val = e4.eval(Y0)
    z0_val = e4.eval(Z0)

    gens_perm = [e4.gen(i)[0] for i in range(1, 7)]

    print(f"[{time.strftime('%H:%M:%S')}] E4 built, relator/target gradients computed "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    block_results = []
    for start, label in BLOCKS:
        t_block = time.perf_counter()
        size = BLOCK_SIZE
        gens_b = [restrict(g, start, size) for g in gens_perm]
        E = enumerate_group9(gens_b)
        n_ebar = len(E)
        print(f"[{time.strftime('%H:%M:%S')}] block {label} start={start}: |Ebar|={n_ebar}", flush=True)

        idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
        n = len(idx)
        sp = F3BitSpace(n)

        # S1: Delta <= Ebar^3
        xbar = restrict(x0_val[0], start, size)
        ybar = restrict(y0_val[0], start, size)
        zbar = restrict(z0_val[0], start, size)
        g1 = (xbar, xbar, ybar)
        g2 = (ybar, zbar, zbar)
        transversal, tree_edge = enum_delta(g1, g2, size, DELTA_SAFETY_CAP)
        n_delta = len(transversal)
        print(f"[{time.strftime('%H:%M:%S')}] block {label}: |Delta|={n_delta} "
              f"({time.perf_counter() - t_block:.1f}s so far)", flush=True)

        # S2: Schreier generators of K = ker(F2 -> Delta)
        sgens = schreier_generators(transversal, tree_edge, g1, g2, size)
        require(len(sgens) == n_delta + 1,
                f"block {label}: expected {n_delta+1} Schreier generators, got {len(sgens)}")

        # S3/S4: Sigma(c) for each Schreier generator, projected, spanned
        sigma_vectors_b = []
        for c_word in sgens:
            ga = fox_gradient(e4, substitute2(c_word, X0, Y0))
            gb = fox_gradient(e4, substitute2(c_word, X0, Z0))
            gc = fox_gradient(e4, substitute2(c_word, Y0, Z0))
            diff = add_vec(gc, neg_vec(gb))
            sigma_c = add_vec(translate_vec(e4, diff, Cbar_E4), ga)
            sigma_vectors_b.append(project(sigma_c, start, size))

        ech_v = F3BitEchelon(sp)
        for v in sigma_vectors_b:
            ech_v.add(sp.vec({idx[k]: co for k, co in v.items()}))
        rank_v = ech_v.rank()

        # D2bar rows (11 * |Ebar| relator-translate rows)
        rk_b = [project(v, start, size) for v in rk]
        d2_rows = []
        for v in rk_b:
            for g in E:
                d2_rows.append({idx[(c, perm_mul(g, e))]: co for (c, e), co in v.items()})
        n_rel = len(d2_rows)
        require(n_rel == 11 * n_ebar, "D2bar row exhaustiveness")

        ech_combined = F3BitEchelon(sp, ech_v.pivots)
        for r in d2_rows:
            ech_combined.add(sp.vec(r))
        rank_combined = ech_combined.rank()

        nb_b = project(nabla_b_E4, start, size)
        target = {idx[k]: co for k, co in nb_b.items()}
        tv = sp.vec(target)
        _, pivot = ech_combined.reduce(tv)
        non_member = pivot >= 0  # S5 = NO (not in V + im D2bar)

        separator_info = None
        if non_member:
            sep = ech_combined.extract_separator(tv)
            require(sep is not None, f"block {label}: separator extraction failed unexpectedly")
            violations = [i for i, r in enumerate(sigma_vectors_b)
                          if sp.dot(sep, sp.vec({idx[k]: co for k, co in r.items()})) != 0]
            violations += [i for i, r in enumerate(d2_rows) if sp.dot(sep, sp.vec(r)) != 0]
            phi_val = sp.dot(sep, tv)
            require(not violations, f"block {label}: separator fails direct check: {violations[:5]}")
            require(phi_val != 0, f"block {label}: separator gives phi(target)==0")
            support = bin(sep[0] | sep[1]).count("1")
            terms = {}
            for (c, e), i in idx.items():
                co = sp.coeff_at(sep, i)
                if co:
                    terms[f"{c},{e.hex()}"] = co
            separator_info = {"support": support, "terms": terms, "phi_nabla_b": phi_val}

        elapsed_block = time.perf_counter() - t_block
        block_results.append({
            "block_label": label, "start": start, "size_Ebar": n_ebar, "dimension": n,
            "n_Delta": n_delta,
            "n_schreier_generators": len(sgens),
            "n_relator_translate_rows_D2bar": n_rel,
            "rank_V": rank_v,
            "rank_V_plus_D2bar_combined": rank_combined,
            "s5_non_member": non_member,
            "verdict": ("S5=NO: pi_*(nabla_b) NOT in V + im(D2bar) at this block -- "
                        "condition (ii) DISCHARGED here (sound: V is an over-approximation "
                        "of the true legal-correction span, see K^(3) caveat in module docstring)"
                        if non_member else
                        "S5=YES: pi_*(nabla_b) IS in V + im(D2bar) at this block -- "
                        "NOT dispositive for the TRUE (possibly smaller, exponent-sum-mod-3 "
                        "filtered) legal-correction span; reported as inconclusive-for-this-pass"),
            "separator": separator_info,
            "wall_seconds": elapsed_block,
        })
        print(f"[{time.strftime('%H:%M:%S')}] block {label}: rank_V={rank_v} "
              f"rank_combined={rank_combined} s5_non_member={non_member} "
              f"({elapsed_block:.1f}s for this block)", flush=True)

    elapsed = time.perf_counter() - t_start
    n_no = sum(1 for b in block_results if b["s5_non_member"])
    n_yes = sum(1 for b in block_results if not b["s5_non_member"])
    any_no = n_no > 0
    all_yes = n_yes == len(block_results)

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22, mathematician S1-S5 spec "
                       "(independent second system vs implementer B's producer; "
                       "byte-identical intermediate agreement NOT required per CV-9 "
                       "ruling 1325 -- comparison target is |Delta|, dim V, "
                       "dim(V+im D2bar), and per-block verdict only)",
        "input_provenance": {"q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"),
                                                   "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES}},
        "independence_note": "own IndependentPc/E4 class, own Fox-gradient / PB4-relator / "
                             "Schreier-generator / F3BitSpace code written from the S1-S5 spec "
                             "text alone; no import of search/koubou158_*.py or "
                             "search/d972_b345_seedspan_triple4_v1.py",
        "k3_overapproximation_caveat": "V is built from the FULL kernel K=ker(F2->Delta), "
                                       "not further restricted by the exponent-sum-mod-3 "
                                       "pre-filter that the true legal-correction definition "
                                       "also requires -- see module docstring for the two-"
                                       "direction consequence (S5=NO is sound/stronger; "
                                       "S5=YES is inconclusive for the true, smaller span)",
        "blocks": block_results,
        "n_blocks_s5_no": n_no,
        "n_blocks_s5_yes": n_yes,
        "any_block_s5_no": any_no,
        "all_blocks_s5_yes": all_yes,
        "overall_reading": (
            "at least one NM block gives S5=NO: condition (ii) is DISCHARGED "
            "(soundly, given the over-approximation caveat) -- target6 is NOT in "
            "the legal-correction span at that block"
            if any_no else
            "ALL NM blocks give S5=YES: this pass does NOT discharge condition (ii); "
            "the DEAD verdict built on the 108-registered-seed family alone does not "
            "extend to the full (over-approximated) legal-correction span here -- "
            "stage reverts to UNDETERMINED at this rung, proceed to L3 per commander "
            "instruction, NOT re-asserted as DEAD"
        ),
        "wall_clock_seconds": elapsed,
        "grade": "candidate, independent second system (written from spec text only, "
                "not from implementer B's code); cross-check against B's producer "
                "output is at the |Delta|/dim V/dim combined/verdict level "
                "(non-canonical intermediates not required to match, CV-9 ruling 1325)",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "crosscheck" / f"check_koubou158_sigma_image_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"CHECK_KOUBOU158_SIGMA_IMAGE_V1 any_block_s5_no={any_no} all_blocks_s5_yes={all_yes} "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

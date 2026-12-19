"""f3space_v1.py

Independent, self-contained F3 linear algebra on bit-planes (two Python
big-integers per vector: one bit-plane for "coefficient==1" positions, one
for "coefficient==2"). This is a genuinely separate implementation from
search/d972_b345_seedspan_triple4_v1.py's AffineSystem (dict-of-int-keyed
rows) -- no shared code, no shared representation. Written by the
falsifier during the 2026-08-21 L1 repair review
(docs/notes koubou158 ladder), promoted here from a scratchpad probe to a
tracked file per commander instruction item 7 ("独立照合器を... 3条件形へ
... falsifier実装が第3系統の手本").

Used by both search/koubou158_ladder_L1_v2.py (producer, for the 16-block
table and separator extraction) and search/check_koubou158_ladder_L1_v2.py
(independent checker) -- the SAME file is legitimately shared between
producer and checker here because it is a generic, math-only linear-
algebra utility (like Python's own arithmetic), not project-specific
"exact device" logic; the checker's independence requirement is about not
sharing the GROUP ARITHMETIC / GRADIENT CONSTRUCTION / membership-testing
logic with the producer, which check_koubou158_ladder_L1_v2.py maintains
by reimplementing those parts separately (see that file).
"""
from __future__ import annotations


class F3Space:
    def __init__(self, n: int) -> None:
        self.n = n
        self.MASK = (1 << n) - 1

    def vec(self, d: dict[int, int]) -> tuple[int, int]:
        A = B = 0
        for i, c in d.items():
            c %= 3
            if c == 1:
                A |= 1 << i
            elif c == 2:
                B |= 1 << i
        return (A, B)

    def add(self, v: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
        A1, B1 = v
        A2, B2 = w
        M = self.MASK
        Z1 = M & ~(A1 | B1)
        Z2 = M & ~(A2 | B2)
        return ((A1 & Z2) | (Z1 & A2) | (B1 & B2), (B1 & Z2) | (Z1 & B2) | (A1 & A2))

    def neg(self, v: tuple[int, int]) -> tuple[int, int]:
        return (v[1], v[0])

    def sub(self, v: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
        return self.add(v, self.neg(w))

    def smul(self, v: tuple[int, int], c: int) -> tuple[int, int]:
        c %= 3
        if c == 0:
            return (0, 0)
        return v if c == 1 else self.neg(v)

    def is_zero(self, v: tuple[int, int]) -> bool:
        return v[0] == 0 and v[1] == 0

    def lead(self, v: tuple[int, int]) -> int:
        s = v[0] | v[1]
        if not s:
            return -1
        return (s & -s).bit_length() - 1

    def coeff(self, v: tuple[int, int], i: int) -> int:
        if (v[0] >> i) & 1:
            return 1
        if (v[1] >> i) & 1:
            return 2
        return 0

    def dot(self, v: tuple[int, int], w: tuple[int, int]) -> int:
        A1, B1 = v
        A2, B2 = w
        p1 = (A1 & A2) | (B1 & B2)
        p2 = (A1 & B2) | (B1 & A2)
        return (bin(p1).count("1") + 2 * bin(p2).count("1")) % 3


class Echelon:
    """Incremental row-echelon (rank tracker) over F3Space; NOT AffineSystem."""

    def __init__(self, sp: F3Space) -> None:
        self.sp = sp
        self.rows: dict[int, tuple[int, int]] = {}

    def reduce(self, v: tuple[int, int]) -> tuple[tuple[int, int], int]:
        sp = self.sp
        while True:
            p = sp.lead(v)
            if p < 0:
                return v, -1
            r = self.rows.get(p)
            if r is None:
                return v, p
            c = sp.coeff(v, p)
            v = sp.sub(v, sp.smul(r, c))

    def add(self, v: tuple[int, int]) -> bool:
        sp = self.sp
        v, p = self.reduce(v)
        if p < 0:
            return False
        c = sp.coeff(v, p)
        if c == 2:
            v = sp.neg(v)
        self.rows[p] = v
        return True

    def rank(self) -> int:
        return len(self.rows)

    def rref(self) -> None:
        sp = self.sp
        piv = sorted(self.rows, reverse=True)
        for p in piv:
            v = self.rows[p]
            for q in sorted(x for x in self.rows if x > p):
                c = sp.coeff(v, q)
                if c:
                    v = sp.sub(v, sp.smul(self.rows[q], c))
            self.rows[p] = v

    def extract_separator(self, target: tuple[int, int]) -> tuple[int, int] | None:
        """Given target NOT in the current span (reduce() returns a pivot
        p >= 0 not already in self.rows), build an explicit separator
        vector phi (as an F3Space vector, to be read via sp.dot) with
        phi(target) != 0 and phi(row) == 0 for every row already added.
        Returns None if target IS in the span."""
        sp = self.sp
        self.rref()
        _, f0 = self.reduce(target)
        if f0 < 0:
            return None
        cd = {f0: 1}
        for p, rv in self.rows.items():
            co = sp.coeff(rv, f0)
            if co:
                cd[p] = (-co) % 3
        return sp.vec(cd)


def canonical_separator(rows: "list[dict[int, int]]", target: "dict[int, int]",
                         n: int, coord_labels: "list[str]") -> dict:
    """Canonicalized separator search (mathematician/falsifier repair,
    2026-08-22). A separator phi with support S annihilates every row iff
    Sum_{i in S} phi_i * col_i == 0, where col_i is the i-th COLUMN of the
    row matrix (the vector, over row-index space, of coordinate i's value
    across all rows) -- i.e. phi's annihilation condition is exactly a
    linear dependency among the columns indexed by S.

    support-1 exists  <=> some col_i is the ZERO column (and target has a
                           nonzero coordinate there).
    support-2 exists  <=> some pair col_i, col_j are PROPORTIONAL over F3
                           (col_i == col_j, giving (1,2), or
                           col_i == -col_j, giving (1,1)).

    This function enumerates ALL such support-1 and support-2
    possibilities (not just one), then applies the canonical selection
    rule: among support-2 candidates with phi(target) != 0, pick the one
    whose two coordinates are lexicographically smallest under
    coord_labels (sorted as a pair), with the lexicographically-first
    coordinate's own coefficient normalized to 1.

    Returns a dict with zero_column_count, support1_exists,
    support2_total_candidates, support2_valid_candidates (phi(target)!=0),
    and "canonical" (None if no valid support-2 candidate exists).
    """
    n_rows = len(rows)
    col_space = F3Space(n_rows)
    columns: list[tuple[int, int]] = []
    for i in range(n):
        d: dict[int, int] = {}
        for ridx, r in enumerate(rows):
            v = r.get(i, 0)
            if v:
                d[ridx] = v
        columns.append(col_space.vec(d))

    zero_columns = [i for i in range(n) if col_space.is_zero(columns[i])]
    support1_candidates = [i for i in zero_columns if target.get(i, 0) != 0]

    nonzero_idx = [i for i in range(n) if i not in zero_columns]
    support2_candidates: list[tuple[int, int, int, int]] = []
    for a in range(len(nonzero_idx)):
        ci = columns[nonzero_idx[a]]
        for b in range(a + 1, len(nonzero_idx)):
            i, j = nonzero_idx[a], nonzero_idx[b]
            cj = columns[j]
            if ci == cj:
                support2_candidates.append((i, j, 1, 2))
            elif ci == col_space.neg(cj):
                support2_candidates.append((i, j, 1, 1))

    valid = []
    for i, j, ai, aj in support2_candidates:
        if coord_labels[i] <= coord_labels[j]:
            lo, hi, alo, ahi = i, j, ai, aj
        else:
            lo, hi, alo, ahi = j, i, aj, ai
        phi_val = (alo * target.get(lo, 0) + ahi * target.get(hi, 0)) % 3
        if phi_val != 0:
            valid.append((coord_labels[lo], coord_labels[hi], lo, hi, alo, ahi, phi_val))
    valid.sort(key=lambda t: (t[0], t[1]))

    canonical = None
    if valid:
        lo_label, hi_label, lo, hi, alo, ahi, phi_val = valid[0]
        canonical = {"lo_index": lo, "hi_index": hi, "lo_label": lo_label,
                     "hi_label": hi_label, "coeff_lo": alo, "coeff_hi": ahi,
                     "phi_target": phi_val}

    return {
        "n_coordinates": n, "n_rows": n_rows,
        "zero_column_count": len(zero_columns),
        "support1_exists": len(support1_candidates) > 0,
        "support1_candidate_count": len(support1_candidates),
        "support2_total_candidates": len(support2_candidates),
        "support2_valid_candidates": len(valid),
        "canonical": canonical,
    }

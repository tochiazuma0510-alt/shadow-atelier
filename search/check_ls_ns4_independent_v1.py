"""Independent finite replay of Lochak--Schneps equations for the S4 window.

This checker intentionally does not import search/ or crosscheck/ code.  It rebuilds
GF(8), P^1(GF(8)), the marked PSL(2,8) image, a canonical BFS word table, and then
solves both finite equations of paper (2405.11725), Corollary 1.8, for every one of
the 54 lossless (m,f_word) rows in the pinned settled54 certificate.

The product convention is the one used by the certificate's permutation action:
mul(p,q)[i] = q[p[i]].  Words are evaluated by prepending letters, matching the
certificate's GAP word serialization.  No arithmetic/genuineness conclusion is
encoded here; this is a raw finite equation receipt.
"""

from __future__ import annotations

import hashlib
import json
import math
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "search/certs/s4_settled54_v2_20260812.json"
BASE_CERT = ROOT / "certificates/S4.v2.json"
PDF = ROOT / "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf"
NPTS = 9
IDENT = tuple(range(NPTS))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def add(a: int, b: int) -> int:
    return a ^ b


def mul8(a: int, b: int) -> int:
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1:
            r ^= 0b1011 << (i - 3)
    return r & 7


def inv8(a: int) -> int:
    if a == 0:
        raise ValueError("zero has no inverse")
    for b in range(1, 8):
        if mul8(a, b) == 1:
            return b
    raise AssertionError("GF(8) inverse missing")


def det(M: tuple[tuple[int, int], tuple[int, int]]) -> int:
    return add(mul8(M[0][0], M[1][1]), mul8(M[0][1], M[1][0]))


def mat_perm(M: tuple[tuple[int, int], tuple[int, int]]) -> tuple[int, ...]:
    a, b = M[0]
    c, d = M[1]
    out = [0] * NPTS
    out[0] = 0 if c == 0 else 1 + mul8(a, inv8(c))
    for v in range(8):
        num = add(mul8(a, v), b)
        den = add(mul8(c, v), d)
        out[1 + v] = 0 if den == 0 else 1 + mul8(num, inv8(den))
    return tuple(out)


def pmul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(q[p[i]] for i in range(NPTS))


def pinv(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * NPTS
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def ppow(p: tuple[int, ...], n: int) -> tuple[int, ...]:
    if n < 0:
        return ppow(pinv(p), -n)
    out = IDENT
    base = p
    while n:
        if n & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        n >>= 1
    return out


def closure(gens: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
    seen = {IDENT}
    todo = [IDENT]
    while todo:
        cur = todo.pop()
        for g in gens:
            nxt = pmul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return seen


def pgl8() -> list[tuple[int, ...]]:
    seen = set()
    out = []
    for a, b, c, d in product(range(8), repeat=4):
        M = ((a, b), (c, d))
        if det(M) == 0:
            continue
        flat = [a, b, c, d]
        first = next(v for v in flat if v)
        scale = inv8(first)
        key = tuple(mul8(v, scale) for v in flat)
        if key not in seen:
            seen.add(key)
            out.append(mat_perm(((key[0], key[1]), (key[2], key[3]))))
    return out


def bfs_words(X: tuple[int, ...], Y: tuple[int, ...]) -> dict[tuple[int, ...], list[tuple[str, int]]]:
    words = {IDENT: []}
    todo = [IDENT]
    letters = [("x", 1, X), ("x", -1, pinv(X)), ("y", 1, Y), ("y", -1, pinv(Y))]
    while todo:
        cur = todo.pop(0)
        for letter, exponent, gen in letters:
            nxt = pmul(gen, cur)  # prepend, as in the pinned GAP serialization
            if nxt not in words:
                words[nxt] = words[cur] + [(letter, exponent)]
                todo.append(nxt)
    return words


def eval_word(word: list[tuple[str, int]], xg: tuple[int, ...], yg: tuple[int, ...]) -> tuple[int, ...]:
    out = IDENT
    for letter, exponent in word:
        gen = xg if letter == "x" else yg
        out = pmul(ppow(gen, exponent), out)
    return out


def main() -> int:
    # Marking from the exact S4 setup: S=[[1,0],[1,1]], T=[[4,3],[1,5]].
    S = mat_perm(((1, 0), (1, 1)))
    T = mat_perm(((4, 3), (1, 5)))
    assert ppow(S, 2) == IDENT and ppow(T, 3) == IDENT
    w = pmul(S, pinv(T))
    X = ppow(w, 2)
    Y = pmul(pinv(S), pmul(X, S))
    G = closure([X, Y])
    assert len(G) == 504
    words = bfs_words(X, Y)
    assert len(words) == 504
    assert eval_word(words[X], Y, X) == Y  # theta(X)=Y
    assert eval_word(words[Y], Y, X) == X  # theta(Y)=X
    tau_y = pmul(pinv(Y), pinv(X))
    assert eval_word(words[X], Y, tau_y) == Y
    assert eval_word(words[Y], Y, tau_y) == tau_y

    cert = json.loads(CERT.read_text(encoding="utf-8"))
    base = json.loads(BASE_CERT.read_text(encoding="utf-8"))
    assert base["ambient_group"] == "PSL(2,8)"
    assert base["marking"]["S"] == "[[1,0],[1,1]]"
    assert base["marking"]["T"] == "[[4,3],[1,5]]"
    assert base["universe"]["n_ord"] == 9 and base["hexagon_free_certificate"]["shadow_total"] == 54
    detail = cert["b_kernel_equality"]["detail"]
    assert cert["ambient_group"] == "PSL(2,8)"
    assert len(detail) == 54
    canonical_rows = json.dumps(detail, separators=(",", ":"), ensure_ascii=True)
    row_digest = hashlib.sha256(canonical_rows.encode()).hexdigest()

    eq1_count = 0
    eq2_count = 0
    both_count = 0
    eq1_solution_hist: dict[int, int] = {}
    eq2_solution_hist: dict[int, int] = {}
    by_m: dict[int, dict[str, int]] = {}
    failures = []
    passes = []
    for idx, entry in enumerate(detail):
        m = int(entry["m"])
        f_word = [(str(letter), int(exp)) for letter, exp in entry["f_word"]]
        f = eval_word(f_word, X, Y)
        theta_solutions = [g for g in G if f == pmul(pinv(eval_word(words[g], Y, X)), g)]
        # Cor. 1.8 (1.16): branch is selected by u=2m+1 modulo 3.
        u = 2 * m + 1
        lhs = pmul(f, ppow(X, m))
        branch = "tau_h_inv_h" if u % 3 == 1 else "tau_h_inv_xyh"
        second_solutions = []
        for h in G:
            tau_h = eval_word(words[h], Y, tau_y)
            rhs = pmul(pinv(tau_h), h) if branch == "tau_h_inv_h" else pmul(pmul(pinv(tau_h), pmul(X, Y)), h)
            if lhs == rhs:
                second_solutions.append(h)
        n1 = len(theta_solutions)
        n2 = len(second_solutions)
        eq1_count += n1 > 0
        eq2_count += n2 > 0
        both_count += n1 > 0 and n2 > 0
        eq1_solution_hist[n1] = eq1_solution_hist.get(n1, 0) + 1
        eq2_solution_hist[n2] = eq2_solution_hist.get(n2, 0) + 1
        row = by_m.setdefault(str(m), {"rows": 0, "eq1_pass": 0, "eq2_pass": 0, "both_pass": 0})
        row["rows"] += 1
        row["eq1_pass"] += n1 > 0
        row["eq2_pass"] += n2 > 0
        row["both_pass"] += n1 > 0 and n2 > 0
        if not (n1 > 0 and n2 > 0):
            failures.append({"index": idx, "m": m, "branch": branch, "eq1_solutions": n1, "eq2_solutions": n2})
        else:
            passes.append({"index": idx, "m": m, "branch": branch, "f_word": f_word,
                           "eq1_solutions": n1, "eq2_solutions": n2})

    result = {
        "schema": "ls-ns4-independent/v1",
        "input": {
            "cert": str(CERT.relative_to(ROOT)).replace("\\", "/"),
            "cert_sha256": sha256(CERT),
            "base_cert": str(BASE_CERT.relative_to(ROOT)).replace("\\", "/"),
            "base_cert_sha256": sha256(BASE_CERT),
            "pdf": str(PDF.relative_to(ROOT)).replace("\\", "/"),
            "pdf_sha256": sha256(PDF),
            "rows": len(detail),
            "rows_canonical_sha256": row_digest,
        },
        "marking": {"G_order": len(G), "X_order": next(n for n in range(1, 20) if ppow(X, n) == IDENT), "n_ord": 9},
        "paper_convention": {
            "theta": {"x": "y", "y": "x"},
            "tau": {"x": "y", "y": "y^-1*x^-1"},
            "source": "2405.11725 PDF p6 Cor.1.8 (1.16); definitions visibly on p9 (1.22)-(1.23)",
        },
        "counts": {
            "rows": len(detail),
            "first_equation_pass": eq1_count,
            "second_equation_pass": eq2_count,
            "both_equations_pass": both_count,
            "both_equations_fail": len(detail) - both_count,
            "eq1_solution_histogram": {str(k): v for k, v in sorted(eq1_solution_hist.items())},
            "eq2_solution_histogram": {str(k): v for k, v in sorted(eq2_solution_hist.items())},
            "by_m": by_m,
        },
        "passed_rows": passes,
        "failed_rows": failures,
        "all_rows_replayed": len(detail) == 54,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

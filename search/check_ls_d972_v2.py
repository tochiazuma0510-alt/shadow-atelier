"""Independent checker for ``ls_d972_producer_v1.g`` (v2).

This is a fresh reconstruction, not an import of the superseded v1 checker.
It parses the producer's lossless 972-row stream, rebuilds K(9) and the
explicit GF(8) projective-line PSL(2,8) marking, and tests both Corollary 1.8
equations in every row.  The v1 checker is retained as an audit artifact but
is invalid: it encoded tau(y) with the wrong noncommutative product.

GAP uses right action, so ``mul(a,b)`` is the GAP product ``a*b``.  Paper
words are reversed when evaluated in GAP (the same convention as
``AbstractProd`` in the producer):

    theta(g)^-1*g       -> g*theta(g)^-1
    f*x^m               -> x^m*f
    tau(h)^-1*h         -> h*tau(h)^-1
    tau(h)^-1*x*y*h     -> h*y*x*tau(h)^-1.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import deque
from pathlib import Path
from typing import Dict, Iterable, Tuple

Perm = Tuple[int, ...]


def mul(a: Perm, b: Perm) -> Perm:
    return tuple(b[i] for i in a)


def inv(a: Perm) -> Perm:
    r = [0] * len(a)
    for i, j in enumerate(a):
        r[j] = i
    return tuple(r)


def power(a: Perm, n: int) -> Perm:
    r = tuple(range(len(a)))
    if n < 0:
        return power(inv(a), -n)
    while n:
        if n & 1:
            r = mul(r, a)
        a = mul(a, a)
        n >>= 1
    return r


def paper_prod(word: Iterable[Perm]) -> Perm:
    letters = list(word)
    if not letters:
        raise ValueError("empty paper word")
    r = tuple(range(len(letters[0])))
    for letter in reversed(letters):
        r = mul(r, letter)
    return r


def perm_ok(p: object, n: int) -> bool:
    return isinstance(p, list) and len(p) == n and sorted(p) == list(range(1, n + 1))


def to_perm(p: list[int]) -> Perm:
    return tuple(x - 1 for x in p)


def restrict(p: Perm, offset: int, n: int) -> Perm:
    return tuple(p[offset + i] - offset for i in range(n))


def d9_generators() -> tuple[Perm, Perm]:
    return tuple(list(range(1, 9)) + [0]), tuple(8 - i for i in range(9))


def block_perm(p: Perm, block: int, n: int = 9, blocks: int = 3) -> Perm:
    out = list(range(n * blocks))
    for i, j in enumerate(p):
        out[block * n + i] = block * n + j
    return tuple(out)


def expected_g9_xy() -> tuple[Perm, Perm]:
    r, s = d9_generators()
    sr = mul(s, r)
    x = mul(mul(block_perm(r, 0), block_perm(s, 1)), block_perm(s, 2))
    y = mul(mul(block_perm(sr, 0), block_perm(r, 1)), block_perm(sr, 2))
    return x, y


def gf8_mul(a: int, b: int) -> int:
    z = 0
    for i in range(3):
        if (b >> i) & 1:
            z ^= a << i
    for i in (4, 3):
        if (z >> i) & 1:
            z ^= 11 << (i - 3)
    return z


def gf8_inv(a: int) -> int:
    if a == 0:
        raise ZeroDivisionError
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise AssertionError("GF(8) inverse failure")


def mat_perm(a: int, b: int, c: int, d: int) -> Perm:
    image = [0 if c == 0 else 1 + gf8_mul(a, gf8_inv(c))]
    for x in range(8):
        num = gf8_mul(a, x) ^ b
        den = gf8_mul(c, x) ^ d
        image.append(0 if den == 0 else 1 + gf8_mul(num, gf8_inv(den)))
    return tuple(image)


def expected_psl_xy() -> tuple[Perm, Perm]:
    s = mat_perm(1, 0, 1, 1)
    t = mat_perm(4, 3, 1, 5)
    w = mul(s, inv(t))
    x = mul(w, w)
    y = mul(mul(inv(s), x), s)
    return x, y


def enumerate_factor(x: Perm, y: Perm, expected_order: int) -> dict[str, object]:
    n = len(x)
    one = tuple(range(n))
    # Paper tau(y)=y^-1*x^-1.  AbstractProd reverses this to GAP
    # x^-1*y^-1 = inv(y*x), not inv(x*y).  Keep both assertions/canary.
    tau_y = inv(mul(y, x))
    if tau_y != mul(inv(x), inv(y)):
        raise AssertionError("tau generator reversal arithmetic drift")
    wrong_tau_y = inv(mul(x, y))
    if wrong_tau_y == tau_y:
        raise AssertionError("noncommutative tau negative canary collapsed")
    tx, ty = y, x
    ux, uy = y, tau_y
    if uy != mul(inv(x), inv(y)):
        raise AssertionError("tau(y) GAP generator assertion failed")
    edges = ((x, tx, ux), (y, ty, uy),
             (inv(x), inv(tx), inv(ux)), (inv(y), inv(ty), inv(uy)))
    seen: Dict[Perm, tuple[Perm, Perm]] = {one: (one, one)}
    q = deque([one])
    while q:
        g = q.popleft()
        th, ta = seen[g]
        for sg, sth, sta in edges:
            ng = mul(g, sg)
            nth, nta = mul(th, sth), mul(ta, sta)
            if ng not in seen:
                seen[ng] = (nth, nta)
                q.append(ng)
            elif seen[ng] != (nth, nta):
                raise AssertionError("theta/tau map consistency drift")
    if len(seen) != expected_order:
        raise AssertionError(f"factor order {len(seen)} != {expected_order}")
    theta_set: set[Perm] = set()
    tau_set: set[Perm] = set()
    tau_xy_set: set[Perm] = set()
    theta_witness: dict[Perm, Perm] = {}
    tau_witness: dict[Perm, Perm] = {}
    tau_xy_witness: dict[Perm, Perm] = {}
    for g, (th, ta) in seen.items():
        a = mul(g, inv(th))
        b = mul(g, inv(ta))
        c = mul(mul(mul(g, y), x), inv(ta))
        theta_set.add(a); theta_witness.setdefault(a, g)
        tau_set.add(b); tau_witness.setdefault(b, g)
        tau_xy_set.add(c); tau_xy_witness.setdefault(c, g)
    return {"seen": seen, "theta": theta_set, "tau": tau_set,
            "tau_xy": tau_xy_set, "theta_witness": theta_witness,
            "tau_witness": tau_witness, "tau_xy_witness": tau_xy_witness}


def product_member(a: Perm, b: Perm, left: set[Perm], right: set[Perm]) -> bool:
    return a in left and b in right


def read_producer(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    begin, end = "LS_D972_JSON_BEGIN", "LS_D972_JSON_END"
    i, j = raw.find(begin), raw.find(end)
    if i < 0 or j < 0 or j <= i:
        raise ValueError("producer markers missing")
    obj = json.loads(raw[i + len(begin):j].strip())
    if obj.get("schema") != "ls-d972-producer/v1":
        raise ValueError("producer schema drift")
    if obj.get("q0_order") != 1469664 or obj.get("m_ord") != 18:
        raise ValueError("Q0/M order anchor drift")
    if obj.get("row_count") != 972 or len(obj.get("rows", [])) != 972:
        raise ValueError("lossless row count drift")
    gens = obj.get("q0_generators")
    if not (isinstance(gens, list) and len(gens) == 2 and all(perm_ok(p, 36) for p in gens)):
        raise ValueError("Q0 generator shape")
    rows = obj["rows"]
    seen_mf = set(); m_counts: dict[int, int] = {}
    for i, row in enumerate(rows, 1):
        if row.get("row") != i:
            raise ValueError(f"row index drift at {i}")
        if not (isinstance(row.get("m"), int) and 0 <= row["m"] < 18
                and perm_ok(row.get("f"), 36)):
            raise ValueError(f"row shape at {i}")
        key = (row["m"], tuple(row["f"]))
        if key in seen_mf:
            raise ValueError(f"duplicate (m,f) row at {i}")
        seen_mf.add(key); m_counts[row["m"]] = m_counts.get(row["m"], 0) + 1
    charming = [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17]
    if obj.get("charming_m") != charming or set(m_counts) != set(charming):
        raise ValueError("charming set drift")
    if set(m_counts.values()) != {81}:
        raise ValueError(f"lossless m-row census drift: {m_counts}")
    return obj


def audit(obj: dict) -> dict:
    qx, qy = map(to_perm, obj["q0_generators"])
    g9x, g9y = restrict(qx, 0, 27), restrict(qy, 0, 27)
    px, py = restrict(qx, 27, 9), restrict(qy, 27, 9)
    if (g9x, g9y) != expected_g9_xy():
        raise AssertionError("G9 canonical x,y convention drift")
    if (px, py) != expected_psl_xy():
        raise AssertionError("PSL(2,8) canonical x,y convention drift")
    k9 = enumerate_factor(g9x, g9y, 2916)
    psl = enumerate_factor(px, py, 504)
    counts = {"theta": 0, "tau": 0, "both": 0}; by_m: dict[int, dict[str, int]] = {}
    failures = []
    for row in obj["rows"]:
        m = row["m"]; f = to_perm(row["f"])
        f9, fp = restrict(f, 0, 27), restrict(f, 27, 9)
        theta_ok = product_member(f9, fp, k9["theta"], psl["theta"])
        q = mul(power(qx, m), f)  # paper f*x^m, reversed for GAP
        q9, qp = restrict(q, 0, 27), restrict(q, 27, 9)
        branch = "tau" if (2 * m + 1) % 3 == 1 else "tau_xy"
        tau_ok = product_member(q9, qp, k9[branch], psl[branch])
        both = theta_ok and tau_ok
        counts["theta"] += int(theta_ok); counts["tau"] += int(tau_ok); counts["both"] += int(both)
        bm = by_m.setdefault(m, {"rows": 0, "theta": 0, "tau": 0, "both": 0})
        bm["rows"] += 1; bm["theta"] += int(theta_ok); bm["tau"] += int(tau_ok); bm["both"] += int(both)
        if not both:
            failures.append({"row": row["row"], "m": m, "f": row["f"],
                             "theta_equation": theta_ok, "tau_equation": tau_ok,
                             "branch": branch})
    return {
        "schema": "ls-d972-checker/v2", "producer_schema": obj["schema"],
        "q0_order": obj["q0_order"], "m_ord": obj["m_ord"],
        "factor_orders": [len(k9["seen"]), len(psl["seen"])],
        "factor_image_sizes": {"G9": {k: len(k9[k]) for k in ("theta", "tau", "tau_xy")},
                                "PSL28": {k: len(psl[k]) for k in ("theta", "tau", "tau_xy")}},
        "row_count": len(obj["rows"]), "counts": counts, "by_m": by_m,
        "all_972_pass_both_equations": len(failures) == 0, "failures": failures,
        "requested_outside_648": "not separately encoded; every one of the 972 rows was tested",
        "paper_gap_receipt": {"tau_y": "inv(mul(y,x))=mul(inv(x),inv(y))",
                               "paper_f_xm": "mul(x^m,f)",
                               "paper_tau_inv_xy_h": "mul(h,y,x,tau(h)^-1)"},
        "terminal_status": "PASS_LS_ALL_972" if not failures else "LS_OBSTRUCTION_FOUND",
    }


def selftest() -> None:
    assert gf8_mul(2, 2) == 4 and gf8_mul(4, 2) == 3
    s = mat_perm(1, 0, 1, 1)
    assert len(set(s)) == 9 and s[0] == 2
    x, y = expected_g9_xy(); assert len(x) == len(y) == 27
    px, py = expected_psl_xy()
    assert mul(px, py) != mul(py, px)
    assert inv(mul(py, px)) == mul(inv(px), inv(py))
    assert paper_prod([inv(py), inv(px)]) == inv(mul(py, px))
    assert paper_prod([px, power(px, 2)]) == mul(power(px, 2), px)
    tau_y = inv(mul(py, px)); wrong = inv(mul(px, py))
    assert tau_y != wrong  # negative canary for the former v1 bug
    assert paper_prod([inv(tau_y), px, py, py]) == mul(mul(mul(py, py), px), inv(tau_y))
    # Exercise enumerate_factor's explicit tau assertion and noncommutative canary.
    enumerate_factor(px, py, 504)
    print("LS_D972_CHECKER_V2_SELFTEST_PASS")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--producer-output", type=Path)
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        selftest(); return
    if args.producer_output is None:
        raise SystemExit("--producer-output is required")
    path = args.producer_output
    result = audit(read_producer(path))
    result["producer_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()

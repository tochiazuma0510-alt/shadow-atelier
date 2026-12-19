#!/usr/bin/env python3
"""Independent replay checker for the degree-four Magnus lane.

No producer module is imported.  The checker rebuilds the canonical words,
ordinary index-32 Schreier presentation, degree-two annihilator, projected
degree-four rows, and all two-sided ideal constraints over F3.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_RELATORS = ROOT / "ci" / "out" / "d972_b4_u_relators_v1.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
MOD = 3
D = 10
D2 = 100
D3 = 1000
QDIM = 9
PARAM = 900
WIDTH = 161
GEN_BITS = (1, 2, 4, 8, 16, 31)
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
PINS = {
    "source_sha256": "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9",
    "relator_sha256": "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e",
    "rho_words_sha256": "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed",
    "target_key_digest": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "frozen_tuple_sha256": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "normalized_rows_sha256": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
    "roof_norm_words_sha256": "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e",
}


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        if not x:
            raise ValueError("zero letter")
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        im = list(RHO[abs(x) - 1])
        if x < 0:
            im = [-y for y in reversed(im)]
        out.extend(im)
    return reduce_word(out)


def exact_norm(word: list[int]) -> list[int]:
    cur = reduce_word([(1 if x > 0 else -1) if abs(x) == 1 else
                       (4 if x > 0 else -4) for x in word])
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(cur)
        cur = rho_word(cur)
    out: list[int] = []
    for w in reversed(orbit):
        out = reduce_word(out + w)
    return out


def load_inputs(source: Path, relpath: Path, wordpath: Path) -> tuple[list[list[int]], list[list[int]], str]:
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PINS["source_sha256"]:
        raise ValueError("source SHA drift")
    sobj = json.loads(raw.decode())
    if sobj.get("schema") != "d972-b4-p2-magnus-input/v2" or sobj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("source schema/rho drift")
    robj = json.loads(relpath.read_text(encoding="utf-8"))
    rels = [[int(x) for x in row] for row in robj["relators"]]
    if robj.get("schema") != "d972-b4-u-relators/v1" or len(rels) != 158 or digest(rels) != PINS["relator_sha256"]:
        raise ValueError("relator drift")
    if rels != [[int(x) for x in row] for row in sobj["all_relators"]]:
        raise ValueError("source relator mismatch")
    wraw = wordpath.read_bytes()
    wobj = json.loads(wraw.decode())
    if wobj.get("schema") != "d972-b4-word-key-artifact/v1" or wobj.get("count") != 972:
        raise ValueError("word artifact drift")
    if wobj.get("source_target_key_digest") != PINS["target_key_digest"] or wobj.get("frozen_tuple_sha256") != PINS["frozen_tuple_sha256"]:
        raise ValueError("word artifact pins drift")
    rows = []
    keys = []
    for idx, row in enumerate(wobj["rows"]):
        m, key, word = row
        if word == "":
            if idx not in (0, 891):
                raise ValueError("legacy empty-row drift")
            word = []
        if not isinstance(word, list):
            raise ValueError("word row type drift")
        rows.append([m, key, [int(x) for x in word]])
        flat = [int(x) for pair in key[1] for x in pair]
        keys.append("(" + str(m) + ";" + ",".join(map(str, flat)) + ";" + ",".join(map(str, key[2])) + ")")
    if digest(rows) != PINS["normalized_rows_sha256"] or hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != PINS["target_key_digest"]:
        raise ValueError("word digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != PINS["roof_norm_words_sha256"]:
        raise ValueError("norm digest drift")
    return rels, norms, hashlib.sha256(wraw).hexdigest()


def pair_ids() -> tuple[dict[tuple[int, int], int | None], list[list[int]]]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    ids: dict[tuple[int, int], int | None] = {}
    words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            w = reduce_word(reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])])
            ids[(mask, gen)] = None if not w else len(words) + 1
            if w:
                words.append(w)
    if len(words) != WIDTH:
        raise ValueError("RS width drift")
    return ids, words


def rewrite(word: list[int], ids: dict[tuple[int, int], int | None], start: int = 0) -> tuple[list[int], int]:
    mask = start
    out: list[int] = []
    for x in word:
        bit = GEN_BITS[abs(x) - 1]
        if x > 0:
            j = ids[(mask, abs(x))]
            if j is not None:
                out.append(j)
            mask ^= bit
        else:
            mask ^= bit
            j = ids[(mask, abs(x))]
            if j is not None:
                out.append(-j)
    return reduce_word(out), mask


def sparse_basis(rows: list[list[int]], width: int) -> dict[int, dict[int, int]]:
    basis: dict[int, dict[int, int]] = {}
    for raw in rows:
        row = {i: int(x) % MOD for i, x in enumerate(raw) if int(x) % MOD}
        while row:
            p = min(row)
            prior = basis.get(p)
            if prior is None:
                inv = 1 if row[p] == 1 else 2
                basis[p] = {i: inv * x % MOD for i, x in row.items()}
                break
            fac = row[p]
            for i, x in prior.items():
                y = (row.get(i, 0) - fac * x) % MOD
                if y:
                    row[i] = y
                else:
                    row.pop(i, None)
    return basis


def nullspace(basis: dict[int, dict[int, int]], width: int) -> list[list[int]]:
    pivots = sorted(basis)
    pset = set(pivots)
    out = []
    for free in [i for i in range(width) if i not in pset]:
        v = [0] * width
        v[free] = 1
        for p in reversed(pivots):
            v[p] = (-sum(x * v[i] for i, x in basis[p].items() if i > p)) % MOD
        out.append(v)
    return out


def magnus3(word: list[int], columns: list[list[int]]) -> tuple[list[int], list[int], list[int]]:
    l = [0] * D; q = [0] * D2; c = [0] * D3
    for x in word:
        p = columns[abs(x) - 1]
        if x < 0:
            for qi, qv in enumerate(q):
                if qv:
                    for j, pv in enumerate(p):
                        c[qi * D + j] = (c[qi * D + j] - qv * pv) % MOD
            for i, lv in enumerate(l):
                if lv:
                    for j, a in enumerate(p):
                        if a:
                            for k, b in enumerate(p):
                                if b:
                                    c[(i * D + j) * D + k] = (c[(i * D + j) * D + k] + lv * a * b) % MOD
            for i, a in enumerate(p):
                if a:
                    for j, b in enumerate(p):
                        if b:
                            for k, z in enumerate(p):
                                if z:
                                    c[(i * D + j) * D + k] = (c[(i * D + j) * D + k] - a * b * z) % MOD
            for i, lv in enumerate(l):
                if lv:
                    for j, pv in enumerate(p):
                        q[i * D + j] = (q[i * D + j] - lv * pv) % MOD
            for i, a in enumerate(p):
                if a:
                    for j, b in enumerate(p):
                        q[i * D + j] = (q[i * D + j] + a * b) % MOD
            l = [(a - b) % MOD for a, b in zip(l, p)]
        else:
            for qi, qv in enumerate(q):
                if qv:
                    for j, pv in enumerate(p):
                        c[qi * D + j] = (c[qi * D + j] + qv * pv) % MOD
            for i, lv in enumerate(l):
                if lv:
                    for j, pv in enumerate(p):
                        q[i * D + j] = (q[i * D + j] + lv * pv) % MOD
            l = [(a + b) % MOD for a, b in zip(l, p)]
    return l, q, c


def project3(c: list[int], qp: list[list[int]]) -> list[int]:
    return np.einsum("aij,ijk->ak", np.asarray(qp).reshape(QDIM, D, D), np.asarray(c).reshape(D, D, D), optimize=True).astype(int).reshape(-1).tolist()


def prepare4(columns: list[list[int]], qp: list[list[int]]) -> tuple[list[np.ndarray], list[np.ndarray], list[np.ndarray]]:
    pvec = [np.asarray(x, dtype=np.int16) % MOD for x in columns]
    qpa = np.asarray(qp, dtype=np.int16).reshape(QDIM, D2)
    lmap = [np.einsum("aij,j->ai", qpa.reshape(QDIM, D, D), p, optimize=True).astype(np.int16) for p in pvec]
    ppmap = [np.einsum("aij,i,j->a", qpa.reshape(QDIM, D, D), p, p, optimize=True).astype(np.int16) for p in pvec]
    return pvec, lmap, ppmap


def collect4(word: list[int], qp: list[list[int]], pvec: list[np.ndarray],
             lmap: list[np.ndarray], ppmap: list[np.ndarray]) -> list[int]:
    qpa = np.asarray(qp, dtype=np.int16).reshape(QDIM, D2)
    l = np.zeros(D, dtype=np.int16); q = np.zeros(D2, dtype=np.int16)
    c = np.zeros(QDIM * D, dtype=np.int16); d = np.zeros(PARAM, dtype=np.int16)
    for x in word:
        i = abs(x) - 1; p = pvec[i]; lp = lmap[i] @ l % MOD; qj = qpa @ q % MOD; pp = ppmap[i]; p2 = np.outer(p, p) % MOD
        if x > 0:
            d = (d.reshape(QDIM, D, D) + c.reshape(QDIM, D, 1) * p.reshape(1, 1, D)) % MOD
            c = (c.reshape(QDIM, D) + qj.reshape(QDIM, 1) * p.reshape(1, D)) % MOD
            q = (q + np.outer(l, p).reshape(-1)) % MOD; l = (l + p) % MOD
        else:
            d = (d.reshape(QDIM, D, D) - c.reshape(QDIM, D, 1) * p.reshape(1, 1, D) + qj.reshape(QDIM, 1, 1) * p2.reshape(1, D, D) - lp.reshape(QDIM, 1, 1) * p2.reshape(1, D, D) + pp.reshape(QDIM, 1, 1) * p2.reshape(1, D, D)) % MOD
            c = (c.reshape(QDIM, D) - qj.reshape(QDIM, 1) * p.reshape(1, D) + lp.reshape(QDIM, 1) * p.reshape(1, D) - pp.reshape(QDIM, 1) * p.reshape(1, D)) % MOD
            q = (q - np.outer(l, p).reshape(-1) + p2.reshape(-1)) % MOD; l = (l - p) % MOD
        c = c.reshape(-1); d = d.reshape(-1)
    if np.any(l):
        raise ValueError("linear drift")
    return d.astype(int).tolist()


def constraints(qbasis: list[list[int]], qp: list[list[int]], cbasis: list[list[int]]) -> list[list[int]]:
    qpa = np.asarray(qp, dtype=np.int16).reshape(QDIM, D, D); out: list[list[int]] = []
    for i in range(D):
        for q in qbasis:
            z = np.einsum("ab,bj->aj", qpa[:, i, :], np.asarray(q).reshape(D, D), optimize=True)
            for k in range(D):
                row = np.zeros((QDIM, D, D), dtype=np.int16); row[:, :, k] = z
                out.append(row.reshape(-1).astype(int).tolist())
    for a in range(QDIM):
        for q in qbasis:
            row = [0] * PARAM; row[a * D2:(a + 1) * D2] = list(map(int, q)); out.append(row)
    for c in cbasis:
        pc = project3(c, qp)
        for k in range(D):
            row = [0] * PARAM
            for j, value in enumerate(pc): row[(j // D) * D2 + (j % D) * D + k] = value
            out.append(row)
    for c in cbasis:
        # Emit each first-slot contraction independently, in (a,j,k) order.
        cmat = np.asarray(c).reshape(D, D, D)
        for i in range(D):
            out.append(np.einsum("ab,bjk->ajk", qpa[:, i, :], cmat, optimize=True).reshape(-1).astype(int).tolist())
    return out


def verify(receipt: dict[str, Any], rels: list[list[int]], norms: list[list[int]], raw_sha: str) -> dict[str, Any]:
    if receipt.get("schema") != "d972-b4-u-magnus4-functional/v1" or receipt.get("status") != "UNKNOWN_ALLPASS_MAGNUS4_LANE":
        raise ValueError("receipt schema/status drift")
    for key, value in PINS.items():
        if receipt.get(key) != value:
            raise ValueError(key + " pin drift")
    if receipt.get("rho_words") != [list(x) for x in RHO] or receipt.get("word_key_artifact_raw_sha256") != raw_sha:
        raise ValueError("receipt canonical field drift")
    ids, pairs = pair_ids(); rs: list[list[int]] = []
    for start in range(32):
        for rel in rels:
            row, end = rewrite(rel, ids, start)
            # Rebuild starts explicitly for the endpoint check.
            if end != start:
                raise ValueError("RS relator endpoint drift")
            if row: rs.append(row)
    nrs: list[list[int]] = []
    for norm in norms:
        row, end = rewrite(norm, ids)
        if end != 0: raise ValueError("norm endpoint drift")
        nrs.append(row)
    if len(rs) != 5056 or digest(rs) != receipt.get("rs_relators_sha256") or digest(pairs) != receipt.get("rs_pair_words_sha256") or digest(nrs) != receipt.get("rs_norm_words_sha256"):
        raise ValueError("RS digest drift")
    relv = []
    for row in rs:
        v = [0] * WIDTH
        for x in row: v[abs(x) - 1] += 1 if x > 0 else -1
        relv.append(v)
    lb = sparse_basis(relv, WIDTH); ln = nullspace(lb, WIDTH)
    if len(ln) != D: raise ValueError("linear dimension drift")
    columns = [[ln[j][i] for j in range(D)] for i in range(WIDTH)]
    relq: list[list[int]] = []; relc: list[list[int]] = []
    for row in rs:
        l, q, c = magnus3(row, columns)
        if any(l): raise ValueError("cubic linear drift")
        relq.append(q); relc.append(c)
    normq: list[list[int]] = []
    for row in nrs:
        l, q, _ = magnus3(row, columns)
        if any(l): raise ValueError("norm linear drift")
        normq.append(q)
    qb = sparse_basis(relq, D2); qbd = []
    for _, row in sorted(qb.items()):
        z = [0] * D2
        for i, x in row.items(): z[i] = x
        qbd.append(z)
    qp = nullspace(qb, D2)
    if len(qbd) != 91 or len(qp) != QDIM: raise ValueError("degree-two drift")
    cb = sparse_basis(relc, D3); cbd = []
    for _, row in sorted(cb.items()):
        z = [0] * D3
        for i, x in row.items(): z[i] = x
        cbd.append(z)
    pvec, lmap, ppmap = prepare4(columns, qp)
    rel_d = [collect4(row, qp, pvec, lmap, ppmap) for row in rs]
    norm_d = [collect4(row, qp, pvec, lmap, ppmap) for row in nrs]
    con = constraints(qbd, qp, cbd); cbase = sparse_basis(con, PARAM); cnull = nullspace(cbase, PARAM)
    if len(cbase) != receipt.get("degree4_constraint_rank_mod3") or len(cnull) != receipt.get("degree4_functional_nullity") or len(cbase) != 900 or cnull:
        raise ValueError("degree-four constraint drift")
    if digest(relc) != receipt.get("degree3_relator_rows_sha256") or digest(rel_d) != receipt.get("degree4_projected_relator_rows_sha256") or digest(norm_d) != receipt.get("degree4_projected_norm_rows_sha256"):
        raise ValueError("degree-four row digest drift")
    if receipt.get("degree4_null_basis") != [] or receipt.get("degree4_functional_projected") != [] or receipt.get("norm_pairings_mod3") != [0] * 972:
        raise ValueError("all-pass witness fields drift")
    return {"schema": "d972-b4-u-magnus4-independent-check/v1", "status": "UNKNOWN_ALLPASS_MAGNUS4_CROSSCHECKED", "exit_code": 2}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--receipt", type=Path, required=True); ap.add_argument("--output", type=Path, required=True); ap.add_argument("--source", type=Path, default=DEFAULT_SOURCE); ap.add_argument("--relators", type=Path, default=DEFAULT_RELATORS); ap.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    args = ap.parse_args(argv)
    rels, norms, raw_sha = load_inputs(args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    raw = args.receipt.resolve().read_bytes(); result = verify(json.loads(raw.decode()), rels, norms, raw_sha)
    result["producer_receipt_sha256"] = hashlib.sha256(raw).hexdigest(); args.output.resolve().parent.mkdir(parents=True, exist_ok=True); args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True)); return 2


if __name__ == "__main__":
    raise SystemExit(main())

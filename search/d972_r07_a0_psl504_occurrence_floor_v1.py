#!/usr/bin/env python3
"""Exact bounded PSL(2,8) occurrence-floor producer (Task 538)."""
from __future__ import annotations
import ast, hashlib, json, re, sys
import numpy as np
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JSON_IN = ROOT / "scratchpad/a0_paper_words_v1.json"
G_IN = ROOT / "scratchpad/fuda1_a0_rmax_data.g"
COARSE = ROOT / "scratchpad/a0_paper_coarse_v2.py"
FABLE = ROOT / "sol/fable_reply_r07_a0_paper_closure_v1.md"
V436 = ROOT / "sol/proof_r07_a0_seed12_coarse_obstruction_live_bridge_v436.md"
V437 = ROOT / "sol/proof_r07_a0_psl504_occurrence_floor_v437.md"
TASK537 = ROOT / "sol/sol_reply_537_audit_r07_a0_psl504_floor_v1.md"
EXPECTED = {
    str(JSON_IN.relative_to(ROOT)): "90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893",
    str(G_IN.relative_to(ROOT)): "625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba",
    str(COARSE.relative_to(ROOT)): "d2844ed315b6e7702a841ccd06a210d6f2e90b956161a2c132bf4d9a66daacd8",
}
Perm = tuple[int, ...]
ID = tuple(range(9))

def digest_bytes(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def pmul(a: Perm, b: Perm) -> Perm:
    return tuple(b[a[i]] for i in range(9))

def pin_inputs() -> dict[str, str]:
    out = {}
    for rel, h in EXPECTED.items():
        p = ROOT / rel
        if digest_bytes(p) != h:
            raise RuntimeError("frozen_hash_mismatch:" + rel)
        out[rel] = h
    for p in (FABLE, V436, V437):
        out[str(p.relative_to(ROOT))] = digest_bytes(p)
    if not TASK537.is_file(): raise RuntimeError("task537_descent_audit_missing")
    out[str(TASK537.relative_to(ROOT))] = digest_bytes(TASK537)
    return out

def parse_q0() -> tuple[Perm, Perm]:
    txt = G_IN.read_text(encoding="utf-8")
    m = re.search(r"FUDA1_Q0PERMS\s*:=\s*\[\s*(\[.*?\])\s*,\s*(\[.*?\])\s*\]\s*;;", txt, re.S)
    if not m:
        raise RuntimeError("q0_permutations_missing")
    p = [tuple(x - 1 for x in ast.literal_eval(m.group(i))) for i in (1, 2)]
    if any(len(x) != 36 or sorted(x) != list(range(36)) for x in p):
        raise RuntimeError("q0_permutation_shape")
    return tuple(x[:9] for x in p)  # type: ignore[return-value]

def enumerate_group(gens: tuple[Perm, Perm]) -> tuple[list[Perm], dict[Perm, int]]:
    # Producer order: generators, then inverses; checker uses a different order.
    def inv(a: Perm) -> Perm:
        z = [0] * 9
        for i, j in enumerate(a): z[j] = i
        return tuple(z)
    steps = (gens[0], gens[1], inv(gens[0]), inv(gens[1]))
    elems = [ID]; where = {ID: 0}; q = deque([ID])
    while q:
        a = q.popleft()
        for b in steps:
            c = pmul(a, b)
            if c not in where:
                where[c] = len(elems); elems.append(c); q.append(c)
    return elems, where

def winv(w: list[int]) -> list[int]: return [-x for x in reversed(w)]
def wmul(*parts: list[int]) -> list[int]:
    out: list[int] = []
    for p in parts:
        for x in p:
            if out and out[-1] == -x: out.pop()
            else: out.append(x)
    return out

def substitute(w: list[int], sx: list[int], sy: list[int]) -> list[int]:
    out: list[int] = []
    for x in w:
        z = sx if x > 0 and x == 1 else sy if x > 0 else winv(sx) if x == -1 else winv(sy)
        out = wmul(out, z)
    return out

def eval_word(w: list[int], imgs: tuple[Perm, Perm]) -> Perm:
    z = ID
    for x in w:
        z = pmul(z, imgs[0 if abs(x) == 1 else 1] if x > 0 else inv_perm(imgs[0 if abs(x) == 1 else 1]))
    return z

def inv_perm(a: Perm) -> Perm:
    z = [0] * 9
    for i, j in enumerate(a): z[j] = i
    return tuple(z)

def fox(w: list[int], imgs: tuple[Perm, Perm], index: dict[Perm, int]) -> dict[tuple[int, int], int]:
    """Left-prefix Fox gradient, evaluated in G; components are x=1,y=2."""
    out: dict[tuple[int, int], int] = {}
    pref = ID
    for x in w:
        j = abs(x) - 1
        if x > 0:
            key = (j, index[pref]); out[key] = (out.get(key, 0) + 1) % 3
            pref = pmul(pref, imgs[j])
        else:
            gi = inv_perm(imgs[j]); pref = pmul(pref, gi)
            key = (j, index[pref]); out[key] = (out.get(key, 0) - 1) % 3
        if out.get(key) == 0: out.pop(key, None)
    return out

def add(a: dict, b: dict, scale: int = 1) -> dict:
    out = dict(a)
    for k, v in b.items():
        x = (out.get(k, 0) + scale * int(v)) % 3
        if x: out[k] = x
        else: out.pop(k, None)
    return out

def left_translate(row: dict, g: Perm, pm: dict[Perm, int]) -> dict:
    return {(tag, comp, pm[pmul(g, elems_key)]): v for (tag, comp, elems_key), v in row.items()}

def occurrences() -> list[tuple[str, list[int], list[int]]]:
    u = [-2, -1]; z = [-1, -2]
    return [("fxy", [1], [2]), ("fxz", [1], z), ("fyz", [2], z),
            ("fux", u, [1]), ("fxy", [1], [2]), ("fuy", u, [2])]

def j_occ(w: list[int], sx: list[int], sy: list[int], a: Perm, b: Perm, c: Perm,
          index: dict[Perm, int]) -> dict[tuple[int, int, int], int]:
    grad = fox(substitute(w, sx, sy), (a, c), index)
    out: dict[tuple[int, int, int], int] = {}
    for (comp, hidx), val in grad.items():
        h = elems[hidx]
        if comp == 0:
            out[(0, 0, 0)] = (out.get((0, 0, 0), 0) + val) % 3
            kb = (0, 1, index[pmul(h, a)])
            kc = (0, 2, index[pmul(pmul(h, a), b)])
            out[kb] = (out.get(kb, 0) - val) % 3
            out[kc] = (out.get(kc, 0) - val) % 3
        else:
            # The source y-letter is embedded as PB3 generator c (not b).
            key = (0, 2, hidx); out[key] = (out.get(key, 0) + val) % 3
    return {k: v for k, v in out.items() if v % 3}

def j_all(w: list[int], a: Perm, b: Perm, c: Perm, index: dict[Perm, int]) -> dict[tuple[int, int, int], int]:
    out = {}
    for tag, (_, sx, sy) in enumerate(occurrences()):
        for k, v in j_occ(w, sx, sy, a, b, c, index).items():
            key = (tag, k[1], k[2]); out[key] = (out.get(key, 0) + v) % 3
            if not out[key]: out.pop(key, None)
    return out

def pb3(w: list[int], a: Perm, b: Perm, c: Perm, index: dict[Perm, int]) -> dict[tuple[int, int], int]:
    """One untagged PB3 row after the fixed boundary normal form."""
    grad = fox(w, (a, c), index); out = {}
    for (comp, hidx), val in grad.items():
        h = elems[hidx]
        if comp == 0:
            out[(0, 0)] = (out.get((0, 0), 0) + val) % 3
            out[(1, index[pmul(h, a)])] = (out.get((1, index[pmul(h, a)]), 0) - val) % 3
            hab = pmul(pmul(h, a), b)
            out[(2, index[hab])] = (out.get((2, index[hab]), 0) - val) % 3
        else: out[(2, hidx)] = (out.get((2, hidx), 0) + val) % 3
    return {k:v for k,v in out.items() if v}

def exps(w: list[int]) -> tuple[int, int]:
    return (sum(1 if x == 1 else -1 if x == -1 else 0 for x in w),
            sum(1 if x == 2 else -1 if x == -2 else 0 for x in w))

def aug(w: list[int], a: Perm, b: Perm, c: Perm, index: dict[Perm, int]) -> dict:
    row = j_all(w, a, b, c, index)
    ex, ey = exps(w)
    if ex % 18 or ey % 18: raise RuntimeError("seed_exponent_not_divisible_by_18")
    row["N1"] = (ex // 18) % 3; row["N2"] = (ey // 18) % 3
    if not row["N1"]: row.pop("N1")
    if not row["N2"]: row.pop("N2")
    return row

def actor(row: dict, s: int, images: list[Perm], index: dict[Perm, int]) -> dict:
    out = {}
    for k, v in row.items():
        if isinstance(k, str): out[k] = v; continue
        tag, comp, h = k; g = images[tag]
        nk = (tag, comp, index[pmul(g, elems[h])])
        out[nk] = (out.get(nk, 0) + v) % 3
    return {k: v for k, v in out.items() if v}

class Echelon:
    def __init__(self, width: int, reverse: bool = False):
        self.width = width; self.order = []; self.rows = {}; self.reverse = reverse; self.expr = {}; self.last_p = None
    def dense(self, row: dict) -> np.ndarray:
        out = np.zeros(self.width, dtype=np.uint8)
        for k, v in row.items(): out[key_coord(k)] = int(v) % 3
        return out
    def sparse(self, row: np.ndarray) -> dict:
        return {coord_key(i): int(v) for i, v in enumerate(row) if v}
    def add(self, row, source=None) -> bool:
        work = self.dense(row) if isinstance(row, dict) else row.copy()
        formula = dict(source or {})
        for p in self.order:
            c = int(work[p])
            if c:
                work[:] = (work.astype(np.int16) - c * self.rows[p]) % 3
                for k,v in self.expr[p].items():
                    formula[k] = (formula.get(k,0) - c*v) % 3
                    if not formula[k]: formula.pop(k,None)
        nz = np.flatnonzero(work)
        if len(nz) == 0: return False
        p = int(nz[-1] if self.reverse else nz[0]); c = int(work[p]); scale = 1 if c == 1 else 2
        self.rows[p] = ((scale * work) % 3).astype(np.uint8)
        self.expr[p] = {k:(scale*v)%3 for k,v in formula.items() if (scale*v)%3}
        self.order.append(p); self.last_p = p; return True
    def reduce(self, row):
        work = self.dense(row) if isinstance(row, dict) else row.copy()
        for p in self.order:
            c = int(work[p])
            if c: work[:] = (work.astype(np.int16) - c * self.rows[p]) % 3
        return self.sparse(work)
    def reduce_coeff(self, row):
        work = self.dense(row) if isinstance(row, dict) else row.copy(); coeff = {}
        for p in self.order:
            c = int(work[p])
            if c:
                coeff[p] = (coeff.get(p, 0) + c) % 3
                work[:] = (work.astype(np.int16) - c * self.rows[p]) % 3
        return self.sparse(work), {p:c for p,c in coeff.items() if c}
    def dual(self, target: dict) -> dict:
        rem = self.reduce(target)
        if not rem: return {}
        # This is a sparse functional on coordinates; rows are normalized pivots.
        free = min(rem); dual = {free: 1}
        for p in reversed(self.order):
            x = (-sum(int(v) * dual.get(coord_key(k), 0) for k, v in enumerate(self.rows[p]) if v and k != p)) % 3
            if x: dual[coord_key(p)] = x
        return dual

def key_coord(k) -> int:
    if isinstance(k, str): return 6054 if k == "N1" else 6055
    tag, comp, h = k
    return tag * 1009 + (0 if comp == 0 else (1 if comp == 1 else 505) + h)

def coord_key(i: int):
    if i == 6054: return "N1"
    if i == 6055: return "N2"
    tag, q = divmod(i, 1009)
    if q == 0: return (tag, 0, 0)
    if q <= 504: return (tag, 1, q - 1)
    return (tag, 2, q - 505)

def row_dense(row: dict, width: int) -> np.ndarray:
    out = np.zeros(width, dtype=np.uint8)
    for k, v in row.items(): out[key_coord(k)] = int(v) % 3
    return out

def dense_actor(row: np.ndarray, s: int, images: list[Perm], index: dict[Perm, int]) -> np.ndarray:
    out = np.zeros_like(row)
    for tag, g in enumerate(images):
        base = tag * 1009; out[base] = row[base]
        for comp in (1, 2):
            src = base + (1 if comp == 1 else 505)
            for h in range(504): out[src + index[pmul(g, elems[h])]] = row[src + h]
    out[6054:] = row[6054:]
    return out

def dense_aggregate(row: np.ndarray, gyz: Perm, guy: Perm, gxy: Perm, index: dict[Perm, int], width: int) -> np.ndarray:
    out = np.zeros(width, dtype=np.uint8)
    for tag, block, sign, shift in ((0,0,1,ID),(1,0,-1,gyz),(2,0,1,gyz),(3,1,-1,pmul(guy,inv_perm(gxy))),(4,1,-1,guy),(5,1,1,guy)):
        sb = tag * 1009; db = block * 1009
        out[db] = (int(out[db]) + sign * int(row[sb])) % 3
        for comp in (1,2):
            for h in range(504):
                dest = db + (1 if comp == 1 else 505) + index[pmul(shift, elems[h])]
                out[dest] = (int(out[dest]) + sign * int(row[sb + (1 if comp == 1 else 505) + h])) % 3
    if width >= 2020: out[2018:] = row[6054:]
    return out

def aggregate(row: dict, gyz: Perm, guy: Perm, gxy: Perm, index: dict[Perm, int]) -> dict:
    out = {"N1": row.get("N1", 0), "N2": row.get("N2", 0)}
    terms = [(0, 0, 1), (1, 0, -1), (2, 0, 1),
             (3, 1, -1), (4, 1, -1), (5, 1, 1)]
    shifts = [ID, gyz, gyz, pmul(guy, inv_perm(gxy)), guy, guy]
    for tag, block, sign in terms:
        shift = shifts[tag]
        for key, v in row.items():
            if isinstance(key, str): continue
            t, comp, h = key
            if t != tag: continue
            key = (block, comp, index[pmul(shift, elems[h])])
            out[key] = (out.get(key, 0) + sign * v) % 3
            if not out[key]: out.pop(key, None)
    return {k: v for k, v in out.items() if v}

def run() -> dict:
    global elems
    hashes = pin_inputs(); data = json.loads(JSON_IN.read_text(encoding="utf-8"))
    q01, q02 = parse_q0(); elems, index = enumerate_group((q01, q02))
    if len(elems) != 504: raise RuntimeError("group_size_not_504")
    a, c = q01, q02; b = inv_perm(pmul(c, a)); z = pmul(pmul(a, b), c)
    if z != ID: raise RuntimeError("pb3_boundary_not_identity")
    rels = [list(x) for x in data["relators"]]
    for w in rels:
        if any(eval_word(substitute(w, sx, sy), (a, c)) != ID for _, sx, sy in occurrences()):
            raise RuntimeError("seed_occurrence_not_identity")
    # The two source hexagons are exactly the fixed products in v437.
    g = list(data["g760"]); occ = occurrences()
    gs = [eval_word(substitute(g, sx, sy), (a, c)) for _, sx, sy in occ]
    h1 = wmul(substitute(g, occ[2][1], occ[2][2]), winv(substitute(g, occ[1][1], occ[1][2])), substitute(g, occ[0][1], occ[0][2]))
    h2 = wmul(substitute(g, occ[5][1], occ[5][2]), winv(substitute(g, occ[4][1], occ[4][2])), winv(substitute(g, occ[3][1], occ[3][2])))
    if eval_word(h1, (a, c)) != ID or eval_word(h2, (a, c)) != ID: raise RuntimeError("base_hexagon_not_identity")
    base1 = pb3(h1, a, b, c, index); base2 = pb3(h2, a, b, c, index)
    target = {}
    for (comp, h), v in base1.items(): target[(0, comp, h)] = (-v) % 3
    for (comp, h), v in base2.items(): target[(1, comp, h)] = (target.get((1, comp, h), 0) - v) % 3
    target = {k: v for k, v in target.items() if v}
    # Occurrence ambient rows and seed closure.
    ambient = 6 * (2 * len(elems) + 1) + 2
    E = Echelon(6056); queue = deque(); attempts = rises = 0
    seed_rows = []
    for i, w in enumerate(rels, 1):
        row = aug(w, a, b, c, index); seed_rows.append(row)
        if E.add(row, {('seed', i):1}): queue.append((E.rows[E.last_p].copy(), ('basis', E.last_p))); rises += 1
    seed_rank = len(E.order)
    action_images = []
    for _, sx, sy in occ:
        action_images.append((eval_word(sx, (a, c)), eval_word(sy, (a, c))))
    while queue:
        row, parent_node = queue.popleft(); parent_p = parent_node[1]
        for letter in (1, -1, 2, -2):
            attempts += 1
            imgs = [eval_word(sx if letter > 0 and abs(letter) == 1 else sy if letter > 0 else winv(sx) if abs(letter) == 1 else winv(sy), (a, c)) for _, sx, sy in occ]
            child = dense_actor(row, letter, imgs, index)
            if E.add(child, {('action', parent_p, letter):1}): queue.append((E.rows[E.last_p].copy(), ('basis', E.last_p))); rises += 1
            if len(E.order) > 507: raise RuntimeError("invariant_rank_failure:rank=" + str(len(E.order)))
    image = Echelon(2020)
    # Aggregate each retained occurrence basis row; exponent keys pass through.
    for p in E.order:
        image.add(dense_aggregate(E.rows[p], gs[2], gs[5], gs[4], index, 2020), {('occurrence_basis', p):1})
    rem, image_coeff = image.reduce_coeff(target); member = not rem
    dual = image.dual(target) if not member else {}
    def physical(word: list[int]) -> dict:
        o = occurrences()
        h_one = wmul(substitute(word,o[2][1],o[2][2]), winv(substitute(word,o[1][1],o[1][2])), substitute(word,o[0][1],o[0][2]))
        h_two = wmul(substitute(word,o[5][1],o[5][2]), winv(substitute(word,o[4][1],o[4][2])), winv(substitute(word,o[3][1],o[3][2])))
        out = {(0, comp, h): v for (comp,h),v in pb3(h_one,a,b,c,index).items()}
        out.update({(1, comp, h): v for (comp,h),v in pb3(h_two,a,b,c,index).items()})
        return {k:v for k,v in out.items() if v}
    direct_ok = True
    base_physical = physical(g)
    for w, seed in zip(rels, seed_rows):
        lhs = aggregate(seed, gs[2], gs[5], gs[4], index)
        rhs = add(physical(wmul(g,w)), base_physical, -1)
        ex, ey = exps(w)
        if ex // 18 % 3: rhs["N1"] = (ex // 18) % 3
        if ey // 18 % 3: rhs["N2"] = (ey // 18) % 3
        # Remove absent zero exponent entries before comparing.
        if lhs != rhs: direct_ok = False; break
    terminal = "PSL504_FLOOR_MEMBER" if member else "PSL504_FLOOR_NONMEMBER"
    if not direct_ok: raise RuntimeError("direct_seed_formula_mismatch")
    flags = {"A0_NONMEMBER": False, "A0_COMMON": False, "FAKE": False, "IHARA": False,
             "verified": False, "descent_precondition": True, "quotient_member": member,
             "producer_candidate": True, "descent_audit": "PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR"}
    result = {"schema": "d972-r07-a0-psl504-occurrence-floor/v1", "frozen_hashes": hashes,
              "group_size": len(elems), "occurrence_ambient_key_count": ambient,
              "seed_rank": seed_rank, "exhausted_correction_rank": len(E.order),
              "action_attempts": attempts, "action_rises": rises - seed_rank,
              "physical_image_rank": len(image.order), "target_pair": [0, 0],
              "target_remainder_nnz": len(rem), "target_remainder_digest": hashlib.sha256(json.dumps(sorted((str(k),v) for k,v in rem.items()),separators=(",", ":")).encode()).hexdigest(),
              "terminal": terminal, "dual": sorted((str(k), v) for k, v in dual.items()),
              "member_coefficients": sorted((int(p), int(v)) for p,v in image_coeff.items()) if member else [],
              "source_seed_conjugation_product_DAG": {"kind":"retained-occurrence-basis",
                  "replayable": True, "node_count": len(E.order),
                  "basis_expressions": {str(p): [[list(k),int(v)] for k,v in E.expr[p].items()] for p in E.order},
                  "image_expressions": {str(p): [[list(k),int(v)] for k,v in image.expr[p].items()] for p in image.order},
                  "note":"quotient source basis replay; no A0 lift is asserted"} if member else {},
              "dual_target_pair": (sum(v * target.get(ast.literal_eval(k), 0) for k, v in []) if False else None),
              "direct_seed_formula_check": direct_ok, "task537_reply_present": True,
              "downstream_claim_flags": flags}
    print(json.dumps(result, sort_keys=True))
    return result

if __name__ == "__main__":
    try: run()
    except Exception as e:
        print(json.dumps({"schema":"d972-r07-a0-psl504-occurrence-floor/v1","terminal":"UNKNOWN_RESOURCE","error":str(e),"downstream_claim_flags":{"A0_NONMEMBER":False,"A0_COMMON":False,"FAKE":False,"IHARA":False,"verified":False}}, sort_keys=True))
        raise

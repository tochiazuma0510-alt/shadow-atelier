"""check_koubou158_sweep_p5_v1.py

Independent re-verification of the P5 sweep's 162 "branch DEAD" claims
(producer: search/koubou158_sweep_v2.py, GHA run 32509466511, artifacts at
ci/koubou158_sweep_artifacts_32509466511/koubou158-sweep-p5-shard-*-of-24/
*.jsonl). Commander instruction (2026-08-22): "P5 の CONFIRMED は producer
内部の直接計算で、第二系統の生値再検証は未実施 -- これを埋める."

SCOPE-SIMPLIFYING FACT (verified before writing this file, not assumed):
scanning all 24 shard JSONL files shows every one of the 162 branch
records has status=="DEAD", killer_target=="T6_hexagon_1_coface_0", and
n_targets_tested==1 -- i.e. EVERY branch was killed by the SAME single
target (T6), found on the first target tried (early-exit). T6 is slot 0
of cofaces_3_4, whose (x,y) = ([4],[6]) and whose z := inv(y+x) reduces
to [-4,-6] -- i.e. T6 IS exactly the constant-context target6 expression
(X0=[4], Y0=[6], Z0=[-4,-6]) already used (and independently re-derived)
in search/check_koubou158_ladder_L1_v2_2.py's own canary. This checker
therefore only needs that closed-form T6 gradient formula, not the
generic 22-target Expr(Mul/Inv/paper_product)/cofaces_3_4 DAG machinery
the producer uses for T7-T27.

INDEPENDENCE DISCIPLINE: producer intermediate values are not imported or
trusted. From each shard JSONL record this file reads ONLY:
  - branch identification (branch_id, roof_index, correction_index)
  - killer_target name (cross-checked, not assumed)
  - claimed r108 / r109 / NM
  - claimed phi (separator.phi_rows) raw coordinates
Everything else is reimplemented from scratch here: E4 group arithmetic
(own IndependentPc/E4 class -- a fresh inline copy, not an import),
PB4 relators (own pure_relations/aij_braid/artin_step/artin_images
reimplementation), roof_word/correction_word (read directly from the
frozen, SHA-pinned q3_chief receipt -- a raw INPUT, not a producer
intermediate value -- same category as FIXED_WORD is for the ladder
checkers), the T6 gradient formula, the block[0:9] projection, and the
F3 rank system (own F3BitSpace/F3BitEchelon). No import of
search/koubou158_sweep_v1.py, search/koubou158_sweep_v2.py,
search/koubou158_ladder_L1_v2_2.py, search/f3space_v1.py, or
search/d972_b345_seedspan_triple4_v1.py.

PERFORMANCE NOTE (not a shortcut -- a genuine mathematical reuse, same
one the design doc's own sec 2.2 "reuse insight" describes): the raw
per-seed fox gradients ga_j = grad(w_j @ (X0,Y0)), gb_j = grad(w_j @
(X0,Z0)), gc_j = grad(w_j @ (Y0,Z0)) do NOT depend on the branch (roof,
correction) at all -- only the translation point Cbar = eval(candidate
word substituted at (Y0,Z0)) does. So this checker precomputes
ga_j/gb_j/gc_j/diff_j=(gc_j-gb_j) ONCE (108 seeds), and the 11 PB4
relator gradients + their 11*504 block-translate rows ONCE, then for
each of the 162 branches only recomputes: candidate_word, Cbar, the
branch's own nabla_b (via one fresh fox_gradient over the h1 word), and
the 108 translated s_j. This makes a FULL (not sampled) independent
r108/r109 recomputation of all 162 branches tractable in one run, in
addition to the required phi re-verification.

Output: crosscheck/check_koubou158_sweep_p5_v1_<date>.json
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

SCHEMA = "check-koubou158-sweep-p5/v1"

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

P3_CERT = Path("search/certs/koubou158_sweep_P3_v1_20260822.json")

SHARD_GLOB_DIR = ROOT / "ci" / "koubou158_sweep_artifacts_32509466511"

X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

N_ROOFS = 6
N_CORRECTIONS = 27
N_BRANCHES = 162
EXPECTED_KILLER = "T6_hexagon_1_coface_0"


def require(cond: Any, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def require_equal(got: Any, expected: Any, msg: str) -> None:
    if got != expected:
        raise RuntimeError(f"{msg}: got={got!r} expected={expected!r}")


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


# --- independent E4 arithmetic (fresh inline copy, not shared with any
#     other checker file in this repo) ---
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

    def mul(self, a: tuple[bytes, bytes], b: tuple[bytes, bytes]) -> tuple[bytes, bytes]:
        return perm_mul(a[0], b[0]), self.pc.mul(a[1], b[1])

    def inverse(self, a: tuple[bytes, bytes]) -> tuple[bytes, bytes]:
        return perm_inv(a[0]), self.pc.inverse(a[1])

    def gen(self, i: int) -> tuple[bytes, bytes]:
        return self.marks_perm[i - 1], self.marks_pc[i - 1]

    def eval(self, word: list[int]) -> tuple[bytes, bytes]:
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


def fox_gradient(e4: E4, word: list[int]) -> dict[tuple[int, tuple[bytes, bytes]], int]:
    acc: dict[tuple[int, tuple[bytes, bytes]], int] = defaultdict(int)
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


def translate_vec(e4: E4, v: dict, g: tuple[bytes, bytes]) -> dict:
    out: dict = defaultdict(int)
    for (comp, elt), c in v.items():
        new_elt = e4.mul(g, elt)
        out[(comp, new_elt)] = (out[(comp, new_elt)] + c) % 3
    return {k: c for k, c in out.items() if c}


def project9(v: dict) -> dict:
    """block[0:9] projection: E4 element key -> its first-9-coords perm."""
    out: dict = defaultdict(int)
    for (comp, elt), c in v.items():
        key = (comp, elt[0][:9])
        out[key] = (out[key] + c) % 3
    return {k: c for k, c in out.items() if c}


# --- PB4 relators (own reimplementation, same algorithm as the ladder
#     checkers, fresh inline copy here) ---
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


# --- fresh, independent bit-packed F3 vector space ---
class F3BitSpace:
    def __init__(self, n: int) -> None:
        self.n = n
        self.mask = (1 << n) - 1

    def vec(self, d: dict[int, int]) -> tuple[int, int]:
        p1 = p2 = 0
        for i, c in d.items():
            c %= 3
            if c == 1:
                p1 |= (1 << i)
            elif c == 2:
                p2 |= (1 << i)
        return (p1, p2)

    def add(self, v: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
        v1, v2 = v
        w1, w2 = w
        zero_v = self.mask & ~(v1 | v2)
        zero_w = self.mask & ~(w1 | w2)
        out1 = (v1 & zero_w) | (zero_v & w1) | (v2 & w2)
        out2 = (v2 & zero_w) | (zero_v & w2) | (v1 & w1)
        return (out1, out2)

    def neg(self, v: tuple[int, int]) -> tuple[int, int]:
        return (v[1], v[0])

    def sub(self, v: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
        return self.add(v, self.neg(w))

    def scale(self, v: tuple[int, int], c: int) -> tuple[int, int]:
        c %= 3
        if c == 0:
            return (0, 0)
        return v if c == 1 else self.neg(v)

    def leading(self, v: tuple[int, int]) -> int:
        u = v[0] | v[1]
        if u == 0:
            return -1
        return (u & -u).bit_length() - 1

    def coeff_at(self, v: tuple[int, int], pos: int) -> int:
        if (v[0] >> pos) & 1:
            return 1
        if (v[1] >> pos) & 1:
            return 2
        return 0

    def dot(self, v: tuple[int, int], w: tuple[int, int]) -> int:
        v1, v2 = v
        w1, w2 = w
        ones = (v1 & w1) | (v2 & w2)
        twos = (v1 & w2) | (v2 & w1)
        return (bin(ones).count("1") + 2 * bin(twos).count("1")) % 3


class F3BitEchelon:
    def __init__(self, sp: F3BitSpace, pivots: dict[int, tuple[int, int]] | None = None) -> None:
        self.sp = sp
        self.pivots: dict[int, tuple[int, int]] = dict(pivots) if pivots else {}

    def clone(self) -> "F3BitEchelon":
        return F3BitEchelon(self.sp, self.pivots)

    def reduce(self, v: tuple[int, int]) -> tuple[tuple[int, int], int]:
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

    def add(self, v: tuple[int, int]) -> bool:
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


def perm_mul9(a: bytes, b: bytes) -> bytes:
    return bytes(b[a[i]] for i in range(9))


def enumerate_group9(gens: list[bytes]) -> list[bytes]:
    identity = bytes(range(9))
    seen = {identity}
    queue = deque([identity])
    while queue:
        cur = queue.popleft()
        for g in gens:
            nxt = perm_mul9(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return sorted(seen)


def dot_f3_plain(phi: dict, v: dict) -> int:
    s = 0
    for k, c in v.items():
        if k in phi:
            s = (s + c * phi[k]) % 3
    return s


def roof_word(q3: dict, roof_index: int) -> list[int]:
    return q3["canonical_roof_powers"]["rows"][roof_index]["word"]


def correction_word(q3: dict, correction_index: int) -> list[int]:
    return q3["correction_fibre"]["records"][correction_index]["word"]


def load_shard_records() -> dict[str, dict]:
    records: dict[str, dict] = {}
    shard_files = sorted(SHARD_GLOB_DIR.glob("koubou158-sweep-p5-shard-*-of-*/*.jsonl"))
    require(len(shard_files) > 0, f"no shard JSONL files found under {SHARD_GLOB_DIR}")
    for f in shard_files:
        for line in f.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            bid = row["branch_id"]
            require(bid not in records, f"duplicate branch_id {bid} across shard files")
            records[bid] = row
    return records


def main() -> int:
    t_start = time.perf_counter()

    full = ROOT / Q3_CHIEF
    require(full.is_file(), "q3_chief receipt missing")
    require(full.stat().st_size == Q3_CHIEF_BYTES, "q3_chief byte drift")
    got_sha = sha_file(full)
    require(got_sha == Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))

    require_equal(len(q3["canonical_roof_powers"]["rows"]), N_ROOFS, "roof row count")
    require_equal(len(q3["correction_fibre"]["records"]), N_CORRECTIONS, "correction record count")

    e4 = E4(q3)

    # colgen (108 seed words) -- same frozen receipt the ladder lane uses.
    colgen_path = ROOT / "ci" / "b345_157en_artifacts_32458556448" / "d972_b345_target6_dual_colgen_v2.json"
    colgen = json.loads(colgen_path.read_text(encoding="utf-8"))
    seed_words = colgen["seed_manifest"]["seed_words"]
    require_equal(len(seed_words), 108, "seed count")

    print(f"[{time.strftime('%H:%M:%S')}] loaded q3_chief + colgen; building E4 (degree {e4.degree})...", flush=True)

    # branch-independent: relator gradients -> block[0:9] translate rows.
    rels = pure_relations(4)
    require_equal(len(rels), 11, "relation count")
    receipt_pb4_relations = q3["formulas"]["presentations"]["PB4"]["relations"]
    require_equal(len(receipt_pb4_relations), 11, "receipt PB4 relation count")
    require(rels == receipt_pb4_relations, "pure_relations(4) does not match q3_chief PB4.relations word-for-word")
    rk = [fox_gradient(e4, r) for r in rels]
    rk_b = [project9(v) for v in rk]

    gens_perm = [e4.gen(i)[0] for i in range(1, 7)]
    seg9 = [g[:9] for g in gens_perm]
    require(all(sorted(s) == list(range(9)) for s in seg9), "block[0:9] not invariant under generators")
    E = enumerate_group9(seg9)
    require_equal(len(E), 504, "|Ebar| for block[0:9]")

    idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
    n_dim = len(idx)
    require_equal(n_dim, 6 * 504, "block[0:9] dimension")
    sp = F3BitSpace(n_dim)

    rk_translate_rows: list[dict] = []
    for v in rk_b:
        for g in E:
            rk_translate_rows.append({(c, perm_mul9(g, e)): co for (c, e), co in v.items()})
    n_rel = len(rk_translate_rows)
    require_equal(n_rel, 11 * len(E), "exhaustive relator-translate columns")

    baseline_ech = F3BitEchelon(sp)
    for r in rk_translate_rows:
        baseline_ech.add(sp.vec({idx[k]: co for k, co in r.items()}))
    r_rel = baseline_ech.rank()
    print(f"[{time.strftime('%H:%M:%S')}] baseline relator-only rank r_rel={r_rel} "
          f"({n_rel} relator-translate rows, dim={n_dim})", flush=True)

    # branch-independent: per-seed raw gradients (ga_j, gb_j, gc_j, diff_j).
    ga_list, diff_list = [], []
    for w in seed_words:
        ga = fox_gradient(e4, substitute2(w, X0, Y0))
        gb = fox_gradient(e4, substitute2(w, X0, Z0))
        gc = fox_gradient(e4, substitute2(w, Y0, Z0))
        ga_list.append(ga)
        diff_list.append(add_vec(gc, neg_vec(gb)))

    print(f"[{time.strftime('%H:%M:%S')}] precomputed 108 seed raw gradients "
          f"(elapsed {time.perf_counter() - t_start:.1f}s). Loading shard records...", flush=True)

    shard_records = load_shard_records()
    require_equal(len(shard_records), N_BRANCHES, "shard record count")

    # --- selftest: branch r1_c0 (roof_index=1, correction_index=0), the
    # producer's own canary branch, must reproduce the P3 cert's r108/r109.
    def compute_branch(roof_index: int, correction_index: int) -> dict:
        rw = roof_word(q3, roof_index)
        cw = correction_word(q3, correction_index)
        candidate_word = reduce_word(list(rw) + list(cw))
        c_word = substitute2(candidate_word, Y0, Z0)
        b_word = substitute2(candidate_word, X0, Z0)
        a_word = substitute2(candidate_word, X0, Y0)
        cbar = e4.eval(c_word)
        h1_word = reduce_word(c_word + inv_word(b_word) + a_word)
        nabla_b = fox_gradient(e4, h1_word)

        s_vectors = []
        for ga, diff in zip(ga_list, diff_list):
            s_vectors.append(add_vec(translate_vec(e4, diff, cbar), ga))

        nb_b = project9(nabla_b)
        s_b = [project9(v) for v in s_vectors]

        ech = baseline_ech.clone()
        for r in s_b:
            ech.add(sp.vec({idx[k]: co for k, co in r.items()}))
        r108 = ech.rank()

        target_full = {idx[k]: co for k, co in nb_b.items()}
        tv = sp.vec(target_full)
        _, pivot = ech.reduce(tv)
        non_member = pivot >= 0

        sep = None
        if non_member:
            ech.rref()
            _, f0 = ech.reduce(tv)
            require(f0 >= 0, "separator extraction: target unexpectedly in span after rref")
            cd = {f0: 1}
            for p, rv in ech.pivots.items():
                co = sp.coeff_at(rv, f0)
                if co:
                    cd[p] = (-co) % 3
            sep = sp.vec(cd)

        r109 = r108 + 1 if non_member else r108

        return {
            "candidate_word_len": len(candidate_word),
            "nb_b": nb_b, "s_b": s_b,
            "r108": r108, "r109": r109, "non_member": non_member,
            "sep_bitvec": sep,
        }

    baseline_branch = compute_branch(1, 0)
    require(baseline_branch["non_member"], "selftest branch r1_c0 expected NON-MEMBER")

    p3_path = ROOT / P3_CERT
    selftest_report: dict[str, Any] = {"branch": "r1_c0", "mine": {
        "r108": baseline_branch["r108"], "r109": baseline_branch["r109"],
        "non_member": baseline_branch["non_member"],
    }}
    if p3_path.is_file():
        p3 = json.loads(p3_path.read_text(encoding="utf-8"))
        p3_t6 = next(r for r in p3["per_target_results"] if r["target"] == EXPECTED_KILLER)
        selftest_report["p3_reference"] = {"r108": p3_t6["r108"], "r109": p3_t6["r109"], "NM": p3_t6["NM"]}
        require(baseline_branch["r108"] == p3_t6["r108"] and baseline_branch["r109"] == p3_t6["r109"]
                and baseline_branch["non_member"] == p3_t6["NM"],
                f"SELFTEST FAILED: mine={selftest_report['mine']} p3={selftest_report['p3_reference']}")
        selftest_report["match_p3"] = True
    else:
        rec = shard_records.get("r1_c0")
        require(rec is not None, "r1_c0 missing from shard records and no P3 cert found for selftest")
        t6 = rec["per_target"][0]
        selftest_report["shard_reference"] = {"r108": t6["r108"], "r109": t6["r109"], "NM": t6["NM"]}
        require(baseline_branch["r108"] == t6["r108"] and baseline_branch["r109"] == t6["r109"]
                and baseline_branch["non_member"] == t6["NM"],
                f"SELFTEST FAILED (vs shard): mine={selftest_report['mine']} shard={selftest_report['shard_reference']}")
        selftest_report["match_p3"] = "no P3 cert found; matched shard record instead"
    print(f"[{time.strftime('%H:%M:%S')}] SELFTEST PASS r1_c0: {selftest_report}", flush=True)

    # --- full 162-branch sweep ---
    per_branch_results = []
    n_phi_confirmed = 0
    n_rank_match = 0
    n_verdict_match = 0
    n_total = 0
    t_sweep0 = time.perf_counter()
    t_last_progress = t_sweep0

    for r in range(N_ROOFS):
        for c in range(N_CORRECTIONS):
            bid = f"r{r}_c{c}"
            rec = shard_records.get(bid)
            require(rec is not None, f"branch {bid} missing from shard records")
            require_equal(rec["status"], "DEAD", f"branch {bid} status")
            require_equal(rec["killer_target"], EXPECTED_KILLER, f"branch {bid} killer_target")
            require_equal(rec["n_targets_tested"], 1, f"branch {bid} n_targets_tested")
            claimed = rec["per_target"][0]
            require_equal(claimed["target"], EXPECTED_KILLER, f"branch {bid} per_target[0].target")

            mine = compute_branch(r, c)

            # phi re-verification: build phi_dict from the SHARD's claimed
            # coordinates (the only producer-derived input used here beyond
            # branch identification), then directly dot it against every
            # ROW THIS CHECKER independently constructed (11*504 relator-
            # translate rows [branch-independent, reused] + 108 seed rows
            # [rebuilt this branch]) and against this checker's OWN
            # projected target vector.
            require("separator" in claimed, f"branch {bid}: no separator block in shard record")
            phi_rows_raw = claimed["separator"]["phi_rows"]
            phi_dict = {(int(comp), bytes.fromhex(hexstr)): int(coeff) for comp, hexstr, coeff in phi_rows_raw}

            bad_rel = [i for i, row in enumerate(rk_translate_rows) if dot_f3_plain(phi_dict, row) != 0]
            bad_seed = [i for i, row in enumerate(mine["s_b"]) if dot_f3_plain(phi_dict, row) != 0]
            target_dot = dot_f3_plain(phi_dict, mine["nb_b"])
            phi_confirmed = (len(bad_rel) == 0 and len(bad_seed) == 0 and target_dot != 0)
            if phi_confirmed:
                n_phi_confirmed += 1

            rank_match = (mine["r108"] == claimed["r108"] and mine["r109"] == claimed["r109"]
                          and mine["non_member"] == claimed["NM"])
            if rank_match:
                n_rank_match += 1
            verdict_match = (mine["non_member"] == claimed["NM"] == True)
            if verdict_match:
                n_verdict_match += 1
            n_total += 1

            per_branch_results.append({
                "branch_id": bid, "roof_index": r, "correction_index": c,
                "claimed": {"r108": claimed["r108"], "r109": claimed["r109"], "NM": claimed["NM"],
                            "phi_entry_count": len(phi_rows_raw)},
                "mine": {"r108": mine["r108"], "r109": mine["r109"], "non_member": mine["non_member"]},
                "phi_reverify": {
                    "n_relator_rows_checked": len(rk_translate_rows),
                    "n_seed_rows_checked": len(mine["s_b"]),
                    "n_relator_rows_nonzero_dot": len(bad_rel),
                    "n_seed_rows_nonzero_dot": len(bad_seed),
                    "target_dot": target_dot,
                    "CONFIRMED": phi_confirmed,
                },
                "rank_recompute_match": rank_match,
            })

            require(phi_confirmed, f"branch {bid}: independent phi re-verification FAILED "
                    f"(bad_rel={bad_rel[:3]}, bad_seed={bad_seed[:3]}, target_dot={target_dot})")
            require(rank_match, f"branch {bid}: independent r108/r109/NM recomputation "
                    f"disagrees with shard claim: mine={mine['r108'],mine['r109'],mine['non_member']} "
                    f"claimed=({claimed['r108']},{claimed['r109']},{claimed['NM']})")

            now = time.perf_counter()
            if now - t_last_progress >= 1800:
                elapsed_min = (now - t_sweep0) / 60.0
                print(f"[{time.strftime('%H:%M:%S')}] progress: {n_total}/{N_BRANCHES} branches "
                      f"({elapsed_min:.1f} min elapsed), phi_confirmed={n_phi_confirmed}, "
                      f"rank_match={n_rank_match}", flush=True)
                t_last_progress = now

    elapsed = time.perf_counter() - t_start

    result: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "checked_artifact_dir": str(SHARD_GLOB_DIR.relative_to(ROOT)).replace("\\", "/"),
        "checked_branch_count": len(shard_records),
        "input_provenance": {
            "q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"), "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES},
            "colgen_receipt": {"path": "ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json"},
        },
        "independence_note": "no import of search/koubou158_sweep_v1.py, search/koubou158_sweep_v2.py, "
                             "search/koubou158_ladder_L1_v2_2.py, search/f3space_v1.py, or "
                             "search/d972_b345_seedspan_triple4_v1.py; E4 arithmetic, PB4 relations, "
                             "roof_word/correction_word (read directly from the frozen q3_chief receipt "
                             "as raw inputs, not producer intermediate values), the T6 closed-form "
                             "gradient formula, block[0:9] projection, and F3 bit-packed linear algebra "
                             "(F3BitSpace/F3BitEchelon) are all reimplemented from scratch in this file",
        "scope_simplifying_fact": "all 162 shard records have killer_target==T6_hexagon_1_coface_0 "
                                  "and n_targets_tested==1 (verified by scanning all 24 shards before "
                                  "writing this checker) -- so only the T6 target's closed-form gradient "
                                  "(not the generic 22-target Expr/cofaces_3_4 machinery) is needed here",
        "selftest": selftest_report,
        "baseline_relator_only_rank_r_rel": r_rel,
        "n_relator_translate_rows": n_rel,
        "block_dimension": n_dim,
        "n_branches_checked": n_total,
        "n_phi_reverify_CONFIRMED": n_phi_confirmed,
        "n_rank_recompute_match": n_rank_match,
        "n_both_NM_true": n_verdict_match,
        "all_162_phi_confirmed": n_phi_confirmed == N_BRANCHES,
        "all_162_rank_match": n_rank_match == N_BRANCHES,
        "coverage_note": "FULL coverage: phi re-verification AND independent r108/r109/NM "
                         "recomputation performed for all 162/162 branches (not a sample) -- "
                         "made tractable by the branch-independent precomputation described in "
                         "this file's module docstring (relator-translate rows + per-seed raw "
                         "gradients computed once, reused via echelon-clone across all 162 branches)",
        "per_branch_results": per_branch_results,
        "wall_clock_seconds": elapsed,
        "grade": "cross-checked (independent re-implementation, full 162/162 phi re-verification "
                "and full 162/162 rank recomputation) IF all_162_phi_confirmed and "
                "all_162_rank_match are both true; NOT falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "crosscheck" / f"check_koubou158_sweep_p5_v1_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require_equal(readback, text, "checked-write readback mismatch")

    print(f"CHECK_KOUBOU158_SWEEP_P5_V1 all_162_phi_confirmed={result['all_162_phi_confirmed']} "
          f"all_162_rank_match={result['all_162_rank_match']} elapsed_s={elapsed:.2f} "
          f"output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

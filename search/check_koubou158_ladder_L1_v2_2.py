"""check_koubou158_ladder_L1_v2.py

Independent checker v2 for search/certs/koubou158_ladder_L1_v2_20260821.json
(commander instruction 2026-08-21, task 1): "AffineSystem 不使用・射影も
別実装・分離子 phi の再検証(全行 phi(row)=0 と phi(pi.nabla_b)!=0 の直接
確認)込み" checker, covering all 4 NON-MEMBER blocks [0, 36, 45, 54].

Independence from BOTH the v1 checker (search/check_koubou158_ladder_L1_v1.py)
and the producer (search/koubou158_ladder_L1_v2.py, search/f3space_v1.py):
  - E4 group arithmetic (perm/pc) is reimplemented here from scratch again
    (same algorithm class as the v1 checker's IndependentPc, but this is a
    SEPARATE inline copy, not an import).
  - F3 linear algebra here is a FRESH bit-packed vector space class
    (F3BitSpace/F3BitEchelon below) -- NOT an import of
    search/f3space_v1.py (which the v2 PRODUCER uses), and NOT
    AffineSystem. Same representation idea as the falsifier's scratchpad
    f3.py (two big-integer bit-planes per vector) but retyped
    independently here.
  - Projection (block restriction) is reimplemented independently.
  - Separator re-verification is NEW in this checker (not present in the
    v1 checker): for each of the 4 NON-MEMBER blocks, this script
    independently extracts a separator phi from ITS OWN echelon form and
    directly verifies (a) phi(row) == 0 for EVERY one of the 108+11*|Ebar|
    rows (not just via the echelon invariant -- an explicit dot-product
    check per row) and (b) phi(pi(nabla_b)) != 0.

Self-test / expected runtime: pure Python, no imports of any other
project module. Rebuilds E4-level gradients (~15-25s, same cost as the
producer) then does 4 independent block computations (a few seconds each
given the fast bit-packed representation). Expected wall time a few
minutes.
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

SCHEMA = "check-koubou158-ladder-L1/v2.2"
# v2.1: item 4 of the commander's 2026-08-22 repair order (checker
# strengthening): (1) pure_relations(4) == receipt's 11 PB4 relations,
# require()'d AND recorded in the cert (falsifier: "not asserted or
# recorded" in v2); (2) FIXED_WORD transcription check over its FULL text
# (v2 only checked a leading substring); (3) PRODUCER_CERT SHA-pinned and
# switched to the v2.1 producer cert; (4) the {4,6}-restricted separator
# (primary as of producer v2.1/D18 v1.2) independently re-verified here.

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

PRODUCER_CERT = Path("search/certs/koubou158_ladder_L1_v2_2_20260822.json")
PRODUCER_CERT_SHA = "845151cd72798efe920112c6780a66f1d080fc735d69a79f816f6bff3a92489f"
PRODUCER_CERT_BYTES = 30415

FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
# item 4.2: the FULL two-line source text of the FIXED_WORD assignment,
# checked verbatim (not just a leading substring) against the pinned
# module's actual bytes.
FIXED_WORD_FULL_SOURCE_TEXT = (
    "FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,\n"
    "              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]"
)
X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

CHECK_BLOCKS = [0, 36, 45, 54]

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "157eh_lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "seedspan_triple4_v1_module_FIXED_WORD_source_only": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
    "producer_cert_L1_v2_2": (PRODUCER_CERT, PRODUCER_CERT_SHA, PRODUCER_CERT_BYTES),
}


def require_equal(got: Any, expected: Any, message: str) -> None:
    if got != expected:
        raise RuntimeError(f"{message}: got={got!r} expected={expected!r}")


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"check pin missing: {name}")
        require(full.stat().st_size == size, f"check pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"check pin SHA drift: {name}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    src = (ROOT / SEEDSPAN_MODULE).read_text(encoding="utf-8")
    require(FIXED_WORD_FULL_SOURCE_TEXT in src,
            "FIXED_WORD transcription check (item 4.2, 2026-08-22: full "
            "two-line text, not a leading substring)")
    return rows


# --- independent E4 arithmetic (fresh copy, not shared with v1 checker) ---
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


def blob(value: tuple[bytes, bytes]) -> bytes:
    return value[0] + value[1]


def blob_hex(value: tuple[bytes, bytes]) -> str:
    return blob(value).hex()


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


# --- fresh, independent bit-packed F3 vector space (NOT f3space_v1.py) ---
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
        # sum mod 3 per bit-position via carry logic on two-bit-plane repr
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
    def __init__(self, sp: F3BitSpace) -> None:
        self.sp = sp
        self.pivots: dict[int, tuple[int, int]] = {}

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


def main(argv: list[str] | None = None) -> int:
    t_start = time.perf_counter()
    provenance = authenticate()

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    e4 = E4(q3_data)

    A_word = substitute2(FIXED_WORD, X0, Y0)
    B_word = substitute2(FIXED_WORD, X0, Z0)
    C_word = substitute2(FIXED_WORD, Y0, Z0)
    Cbar = e4.eval(C_word)
    h1_word = reduce_word(C_word + inv_word(B_word) + A_word)
    nabla_b = fox_gradient(e4, h1_word)

    seed_words = colgen["seed_manifest"]["seed_words"]
    require_equal(len(seed_words), 108, "seed count")
    s_vectors = []
    for w in seed_words:
        ga = fox_gradient(e4, substitute2(w, X0, Y0))
        gb = fox_gradient(e4, substitute2(w, X0, Z0))
        gc = fox_gradient(e4, substitute2(w, Y0, Z0))
        diff = add_vec(gc, neg_vec(gb))
        s_vectors.append(add_vec(translate_vec(e4, diff, Cbar), ga))

    # canary-2 independent re-check
    raw_parent_rows = colgen["raw_parent_manifest"]["rows"]

    def sha_obj(v: Any) -> str:
        return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    def canonical(v: dict) -> tuple[int, str]:
        rows = sorted([c, blob_hex(e), co] for (c, e), co in v.items())
        return len(rows), sha_obj(rows)

    tcount, tsha = canonical(nabla_b)
    canary2_ok = (tcount == raw_parent_rows[0]["gradient_entry_count"] and tsha == raw_parent_rows[0]["gradient_sha256"])
    for idx, s in enumerate(s_vectors, start=1):
        c, sh = canonical(s)
        row = raw_parent_rows[idx]
        canary2_ok = canary2_ok and (c == row["gradient_entry_count"] and sh == row["gradient_sha256"])
    require(canary2_ok, "canary-2 independent check failed")

    # relators from PB4 presentation, independently rebuilt (not from 157eh).
    rels = pure_relations(4)
    require_equal(len(rels), 11, "relation count")
    rk = [fox_gradient(e4, r) for r in rels]

    # item 4.1 (2026-08-22 repair): pure_relations(4) (this checker's own
    # independent reimplementation) MUST equal, WORD-FOR-WORD (same
    # letter, same order, not just "generates the same subgroup"), the 11
    # relations recorded in the pinned q3_chief receipt
    # (formulas.presentations.PB4.relations) -- require()'d AND recorded
    # in the cert (falsifier finding: this fact was true but neither
    # asserted nor recorded anywhere).
    receipt_pb4_relations = q3_data["formulas"]["presentations"]["PB4"]["relations"]
    require_equal(len(receipt_pb4_relations), 11, "receipt PB4 relation count")
    relations_match_word_for_word = (rels == receipt_pb4_relations)
    require(relations_match_word_for_word,
            "pure_relations(4) (independent reimplementation) does NOT match "
            "q3_chief formulas.presentations.PB4.relations word-for-word")
    per_relation_word_match = [rels[i] == receipt_pb4_relations[i] for i in range(11)]

    def project(v: dict, start: int, size: int) -> dict:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, bytes(x - start for x in elt[0][start:start + size]))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    gens_perm = [e4.gen(i)[0] for i in range(1, 7)]

    def make_block(start: int, size: int) -> list[bytes]:
        out = []
        for g in gens_perm:
            seg = g[start:start + size]
            require(sorted(seg) == list(range(start, start + size)), f"block[{start}:{start+size}] not invariant")
            out.append(bytes(x - start for x in seg))
        return out

    block_results = []
    for start in CHECK_BLOCKS:
        size = 9
        gens = make_block(start, size)
        E = enumerate_group9(gens)
        idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
        n = len(idx)
        sp = F3BitSpace(n)

        rk_b = [project(v, start, size) for v in rk]
        rows: list[dict[int, int]] = []
        for v in rk_b:
            for g in E:
                rows.append({idx[(c, perm_mul9(g, e))]: co for (c, e), co in v.items()})
        n_rel = len(rows)
        require_equal(n_rel, 11 * len(E), "exhaustive relator-translate columns")
        s_b = [project(v, start, size) for v in s_vectors]
        for v in s_b:
            rows.append({idx[k]: co for k, co in v.items()})
        nb_b = project(nabla_b, start, size)
        target = {idx[k]: co for k, co in nb_b.items()}

        ech = F3BitEchelon(sp)
        for r in rows[:n_rel]:
            ech.add(sp.vec(r))
        r_rel = ech.rank()
        for r in rows[n_rel:]:
            ech.add(sp.vec(r))
        r108 = ech.rank()

        tv = sp.vec(target)
        _, pivot = ech.reduce(tv)
        non_member = pivot >= 0

        sep = None
        sep_verified_all_rows_zero = None
        sep_verified_target_nonzero = None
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
            # DIRECT per-row re-verification (not relying on the echelon
            # invariant): explicit dot product against EVERY one of the
            # n_rel + 108 rows.
            violations = [i for i, r in enumerate(rows) if sp.dot(sep, sp.vec(r)) != 0]
            sep_verified_all_rows_zero = (len(violations) == 0)
            phi_val = sp.dot(sep, tv)
            sep_verified_target_nonzero = (phi_val != 0)
            require(sep_verified_all_rows_zero, f"block[{start}] separator FAILED direct per-row check: {violations[:5]}")
            require(sep_verified_target_nonzero, f"block[{start}] separator gives phi(target)==0")

        ech.add(tv)
        r109 = ech.rank()

        sep_terms = None
        if sep is not None:
            sep_terms = {}
            for (c, e), i in idx.items():
                co = sp.coeff_at(sep, i)
                if co:
                    sep_terms[f"{c},{e.hex()}"] = co

        # item 2 (falsifier 3rd-pass repair, 2026-08-22): independent
        # CANONICAL {4,6}-restricted separator, reimplemented HERE from
        # scratch (own F3BitSpace-based column construction, NOT an
        # import of search/f3space_v1.py's canonical_separator -- this
        # checker's own design commitment is to avoid that module
        # entirely, unlike the producer). Same proven reduction: support-1
        # existence <=> a zero column; support-2 candidates <=> a
        # proportional column pair; canonical choice = lex-first
        # (component, element_hex) pair among phi(target)!=0 candidates,
        # leading coefficient normalized to 1.
        canonical46_info = None
        if non_member:
            coord_of46 = {i: (c, e) for (c, e), i in idx.items()}
            idx46c = {(c, e): i for i, (c, e) in enumerate((c, e) for c in (4, 6) for e in E)}
            n46c = len(idx46c)
            rows46c = [{idx46c[coord_of46[i]]: v for i, v in r.items() if coord_of46[i][0] in (4, 6)} for r in rows]
            target46c = {idx46c[coord_of46[i]]: v for i, v in target.items() if coord_of46[i][0] in (4, 6)}
            labels46c = [None] * n46c
            for (c, e), i in idx46c.items():
                labels46c[i] = f"{c},{e.hex()}"
            col_sp = F3BitSpace(len(rows46c))
            columns = []
            for ci in range(n46c):
                d = {ridx: r[ci] for ridx, r in enumerate(rows46c) if ci in r}
                columns.append(col_sp.vec(d))
            zero_cols = [ci for ci in range(n46c) if columns[ci] == (0, 0)]
            support1_exists = any(target46c.get(ci, 0) != 0 for ci in zero_cols)
            nonzero_ci = [ci for ci in range(n46c) if ci not in zero_cols]
            valid_pairs = []
            for a_i in range(len(nonzero_ci)):
                ci = nonzero_ci[a_i]
                for b_i in range(a_i + 1, len(nonzero_ci)):
                    cj = nonzero_ci[b_i]
                    if columns[ci] == columns[cj]:
                        ai_coef, aj_coef = 1, 2
                    elif columns[ci] == col_sp.neg(columns[cj]):
                        ai_coef, aj_coef = 1, 1
                    else:
                        continue
                    lo, hi = (ci, cj) if labels46c[ci] <= labels46c[cj] else (cj, ci)
                    alo, ahi = (ai_coef, aj_coef) if lo == ci else (aj_coef, ai_coef)
                    phi_t = (alo * target46c.get(lo, 0) + ahi * target46c.get(hi, 0)) % 3
                    if phi_t != 0:
                        valid_pairs.append((labels46c[lo], labels46c[hi], lo, hi, alo, ahi, phi_t))
            valid_pairs.sort(key=lambda t: (t[0], t[1]))
            require(len(zero_cols) == 0, f"block[{start}]: checker found zero column(s) in {{4,6}} space (unexpected)")
            require(not support1_exists, f"block[{start}]: checker found a support-1 separator (unexpected)")
            require(valid_pairs, f"block[{start}]: checker found no valid canonical support-2 separator")
            lo_label, hi_label, lo, hi, alo, ahi, phi_t = valid_pairs[0]
            lo_c, lo_hex = lo_label.split(",", 1)
            hi_c, hi_hex = hi_label.split(",", 1)
            can_full = {idx[(int(lo_c), bytes.fromhex(lo_hex))]: alo, idx[(int(hi_c), bytes.fromhex(hi_hex))]: ahi}
            can_full_vec = sp.vec(can_full)
            can_violations = [i for i, r in enumerate(rows) if sp.dot(can_full_vec, sp.vec(r)) != 0]
            can_phi_on_full = sp.dot(can_full_vec, tv)
            require(not can_violations, f"block[{start}]: checker's canonical separator fails on full rows: {can_violations[:5]}")
            require(can_phi_on_full != 0, f"block[{start}]: checker's canonical separator gives phi(target)==0")
            canonical46_info = {
                "support": 2, "terms": {lo_label: alo, hi_label: ahi},
                "zero_column_count": len(zero_cols),
                "support1_exists": support1_exists,
                "support1_nonexistence_proved": (len(zero_cols) == 0),
                "support2_valid_candidates": len(valid_pairs),
                "verified_zero_on_all_full_rows": (len(can_violations) == 0),
                "verified_target_nonzero": (can_phi_on_full != 0),
            }

        # item 4.4 (2026-08-22 repair): independently re-verify the
        # {4,6}-restricted separator (primary as of producer v2.1). Build
        # it fresh in the {4,6}-restricted coordinate space using this
        # checker's OWN F3BitSpace/F3BitEchelon, then verify directly
        # (dot product) against the FULL unrestricted rows -- not merely
        # citing the producer's value.
        sep46_info = None
        if non_member:
            idx46 = {(c, e): i for i, (c, e) in enumerate((c, e) for c in (4, 6) for e in E)}
            n46 = len(idx46)
            sp46 = F3BitSpace(n46)
            ech46 = F3BitEchelon(sp46)
            coord_of = {i: (c, e) for (c, e), i in idx.items()}
            rows46 = [{idx46[coord_of[i]]: v for i, v in r.items() if coord_of[i][0] in (4, 6)} for r in rows]
            for r in rows46:
                ech46.add(sp46.vec(r))
            target46 = {idx46[coord_of[i]]: v for i, v in target.items() if coord_of[i][0] in (4, 6)}
            tv46 = sp46.vec(target46)
            _, f0_46 = ech46.reduce(tv46)
            require(f0_46 >= 0, f"block[{start}]: {{4,6}}-restricted target unexpectedly in span")
            ech46.rref()
            _, f0_46b = ech46.reduce(tv46)
            require(f0_46b >= 0, f"block[{start}]: {{4,6}}-restricted rref inconsistency")
            cd46 = {f0_46b: 1}
            for p, rv in ech46.pivots.items():
                co = sp46.coeff_at(rv, f0_46b)
                if co:
                    cd46[p] = (-co) % 3
            sep46 = sp46.vec(cd46)
            support46 = bin(sep46[0] | sep46[1]).count("1")
            phi46_val = sp46.dot(sep46, tv46)
            # verify against FULL unrestricted rows directly.
            sep46_full: dict[int, int] = {}
            for (c, e), i46 in idx46.items():
                co = sp46.coeff_at(sep46, i46)
                if co:
                    sep46_full[idx[(c, e)]] = co
            sep46_as_full = sp.vec(sep46_full)
            violations46 = [i for i, r in enumerate(rows) if sp.dot(sep46_as_full, sp.vec(r)) != 0]
            phi46_on_full = sp.dot(sep46_as_full, tv)
            require(not violations46, f"block[{start}]: {{4,6}}-restricted separator FAILS on full rows: {violations46[:5]}")
            require(phi46_on_full != 0, f"block[{start}]: {{4,6}}-restricted separator gives phi(target)==0")
            sep46_terms = {}
            for (c, e), i46 in idx46.items():
                co = sp46.coeff_at(sep46, i46)
                if co:
                    sep46_terms[f"{c},{e.hex()}"] = co
            sep46_info = {
                "support": support46,
                "terms": sep46_terms,
                "phi_nabla_b_restricted": phi46_val,
                "phi_nabla_b_on_full_rows": phi46_on_full,
                "verified_zero_on_all_full_rows": (len(violations46) == 0),
                "verified_target_nonzero": (phi46_on_full != 0),
                "support_matches_deterministic_minimum_observed": (support46 == 2),
            }

        block_results.append({
            "start": start, "size_Ebar": len(E), "dimension": n,
            "relator_translate_columns": n_rel,
            "relator_translate_columns_exhaustive": (n_rel == 11 * len(E)),
            "r_rel": r_rel, "r108": r108, "r109": r109, "non_member": non_member,
            "separator_support": None if sep is None else bin(sep[0] | sep[1]).count("1"),
            "separator_terms": sep_terms,
            "separator_all_rows_verified_zero_direct_dot_product": sep_verified_all_rows_zero,
            "separator_target_verified_nonzero_direct_dot_product": sep_verified_target_nonzero,
            "separator_46_restricted_independent": sep46_info,
            "separator_46_canonical_independent": canonical46_info,
        })

    producer = json.loads((ROOT / PRODUCER_CERT).read_text(encoding="utf-8"))
    producer_by_start = {b["start"]: b for b in producer["block_table_16"]}
    all_match_producer = True
    per_block_match = {}
    per_block_sep46_raw_coordinate_agreement = {}
    per_block_canonical_raw_coordinate_agreement = {}
    for res in block_results:
        pb = producer_by_start[res["start"]]
        match = (pb["r108"] == res["r108"] and pb["r109"] == res["r109"] and
                 pb["non_member"] == res["non_member"])
        per_block_match[res["start"]] = match
        all_match_producer = all_match_producer and match
        # item 1 (falsifier 3rd-pass repair, 2026-08-22): raw-coordinate
        # agreement on separator_46_restricted is RECORDED ONLY, not
        # require()'d. Rationale (falsifier): the separator is not
        # canonically defined at that stage (arbitrary echelon output), so
        # two independent implementations landing on the SAME raw
        # coordinates is a consequence of running the same rref order, not
        # evidence of independence -- a genuinely independent checker that
        # finds a DIFFERENT but equally valid separator should not be
        # treated as having failed. The real health checks (all rows
        # dot=0, phi(target)!=0, computed independently above) already
        # establish soundness and are require()'d where relevant.
        prod_sep46 = pb.get("separator_46_restricted")
        my_sep46 = res.get("separator_46_restricted_independent")
        if prod_sep46 is not None and my_sep46 is not None:
            raw_match = (prod_sep46.get("terms") == my_sep46.get("terms") and
                        prod_sep46.get("support") == my_sep46.get("support"))
        else:
            raw_match = (prod_sep46 is None and my_sep46 is None)
        per_block_sep46_raw_coordinate_agreement[res["start"]] = raw_match
        # item 2: the CANONICAL separator IS well-defined (deterministic
        # selection rule), so raw-coordinate agreement here IS meaningful
        # evidence -- still recorded rather than require()'d, for
        # uniformity with the note above, but expected to (and does) match.
        prod_canonical = pb.get("separator_46_canonical")
        my_canonical = res.get("separator_46_canonical_independent")
        if prod_canonical is not None and my_canonical is not None:
            canon_match = (prod_canonical.get("terms") == my_canonical.get("terms"))
        else:
            canon_match = (prod_canonical is None and my_canonical is None)
        per_block_canonical_raw_coordinate_agreement[res["start"]] = canon_match
    require(all_match_producer, f"independent computation disagrees with producer v2.2 cert "
            f"on rank/verdict: {per_block_match}")

    elapsed = time.perf_counter() - t_start

    result: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "checked_cert": PRODUCER_CERT.as_posix(),
        "input_provenance": provenance,
        "independence_note": "no import of search/d972_b345_seedspan_triple4_v1.py, "
                             "search/f3space_v1.py, search/koubou158_ladder_L1_v2.py, "
                             "or search/check_koubou158_ladder_L1_v1.py; E4 arithmetic, "
                             "PB4 relations, F3 bit-packed linear algebra "
                             "(F3BitSpace/F3BitEchelon, distinct from f3space_v1.py's "
                             "F3Space/Echelon), and separator extraction all "
                             "reimplemented independently in this file",
        "pb4_relations_word_for_word_match": {
            "all_11_match": relations_match_word_for_word,
            "per_relation": {str(i + 1): ok for i, ok in enumerate(per_relation_word_match)},
            "note": "this checker's independent pure_relations(4) reimplementation "
                    "compared, relation-by-relation and letter-by-letter (not just "
                    "up-to-equivalence), against q3_chief formulas.presentations.PB4.relations",
        },
        "checked_blocks": CHECK_BLOCKS,
        "block_results": block_results,
        "per_block_matches_producer": per_block_match,
        "per_block_sep46_raw_coordinate_agreement_recorded_not_required": per_block_sep46_raw_coordinate_agreement,
        "per_block_canonical_raw_coordinate_agreement_recorded_not_required": per_block_canonical_raw_coordinate_agreement,
        "all_4_blocks_match_producer": all_match_producer,
        "canary2_independent": canary2_ok,
        "wall_clock_seconds": elapsed,
        "grade": "cross-checked (independent re-implementation, 3-condition "
                "form: no AffineSystem, separate projection, direct "
                "per-row separator re-verification) IF "
                "all_4_blocks_match_producer is true; NOT falsifier-"
                "reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "crosscheck" / f"check_koubou158_ladder_L1_v2_2_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require_equal(readback, text, "checked-write readback mismatch")

    print(f"CHECK_KOUBOU158_LADDER_L1_V2_PASS all_4_blocks_match_producer={all_match_producer} "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

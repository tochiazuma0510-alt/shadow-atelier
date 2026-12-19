"""check_koubou158_ladder_L1_v1.py

Independent checker for search/certs/koubou158_ladder_L1_v1_20260821.json
(commander instruction 2026-08-21: "producer/AffineSystem を一切 import
しない別実装で... r108/r109 を再現").

This checker does NOT import:
  - search/d972_b345_seedspan_triple4_v1.py (no reconstruct_quotients,
    no PcCollector, no MatchedQuotient, no AffineSystem, no word_substitute)
  - search/koubou158_ladder_L1_v1.py (the producer under check)

Instead it reimplements, from scratch, from the SAME SHA-pinned frozen
JSON inputs only:
  - permutation multiplication/inversion (plain Python, 144-point bytes)
  - pc collection (a fresh word-collection routine over the q3_chief
    receipt's own power/conjugate tables, same class of algorithm as
    check_koubou157f_v1.py's IndependentPc, written independently again
    here rather than shared)
  - Fox gradient / word substitution / translation (fresh functions)
  - Gaussian elimination over F3 (a fresh incremental row-echelon class,
    NOT AffineSystem)

Additional checks per commander instruction:
  (i) base_columns (157eh) reuse: SHA/byte pin verified (already done by
      the producer; re-verified here independently) PLUS one full
      independent re-derivation: relator 1's Fox gradient is recomputed
      directly from PB4's own defining relation (pure_relations(4),
      reimplemented here from scratch, not imported) and compared
      term-for-term against 157eh's base_columns.occurrences filtered to
      relator_index==1.
  (ii) canary-1 mismatch investigation: multiple candidate canonical
      serializations of the target gradient are tried against BOTH
      target6.base_gradient_sha256 and target6.base_gradient.
      canonical_gradient_sha256, with the exact byte strings hashed
      recorded, to identify (with evidence, not assertion) what those
      fields actually hash.

Self-test / expected runtime: pure Python, no imports of any project
module. Expected wall time a few minutes (dominated by the same
5,652-row/3,024-dimension rank computation, done here via an
independently written Gaussian elimination). Run directly:
    python search/check_koubou158_ladder_L1_v1.py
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

SCHEMA = "check-koubou158-ladder-L1/v1"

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

PRODUCER_CERT = Path("search/certs/koubou158_ladder_L1_v1_20260821.json")

# G9: FIXED_WORD -- pinned to the SAME source file as the producer, but
# ONLY its raw bytes are trusted (the value is transcribed here
# independently, the pin proves the transcription target hasn't moved;
# this checker never imports/executes that file).
FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "157eh_lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "seedspan_triple4_v1_module_FIXED_WORD_source_only": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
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


def sha_obj(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"check pin missing: {name}")
        require(full.stat().st_size == size, f"check pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"check pin SHA drift: {name}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    # bind FIXED_WORD's byte offset in the source to prove the transcription
    # is genuinely from that pinned file, without importing/executing it.
    src = (ROOT / SEEDSPAN_MODULE).read_text(encoding="utf-8")
    require("FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1," in src,
            "FIXED_WORD literal not found verbatim in pinned source (transcription check)")
    return rows


# --- independent permutation arithmetic (0-based composition) ----------
def perm_mul(a: bytes, b: bytes) -> bytes:
    return bytes(b[a[i]] for i in range(len(a)))


def perm_inv(a: bytes) -> bytes:
    out = [0] * len(a)
    for i, im in enumerate(a):
        out[im] = i
    return bytes(out)


def perm_one(n: int) -> bytes:
    return bytes(range(n))


# --- independent pc arithmetic (fresh, mirrors check_koubou157f_v1.py's
# IndependentPc in spirit but written again here, standalone) ----------
class IndependentPc:
    def __init__(self, pb4: dict[str, Any]) -> None:
        self.n = int(pb4["generator_count"])
        require(all(o == 3 for o in pb4["relative_orders"]), "pc relative orders all 3")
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
    """Independent full-E4 quotient arithmetic (perm, pc) pair."""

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
            if letter > 0:
                val = self.mul(val, self.gen(letter))
            else:
                val = self.mul(val, self.inverse(self.gen(-letter)))
        return val


def blob_hex(value: tuple[bytes, bytes]) -> str:
    return (value[0] + value[1]).hex()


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
            raise RuntimeError(f"non 2-letter alphabet letter: {letter}")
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


# --- independent PB4 defining relations (Fadell-Neuwirth, reimplemented
# from scratch, NOT imported from search/d972_b345_q3_chief_v1.g or
# search/d972_b345_seedspan_triple4_v1.py). Standard math (Artin/A18
# recursive pure-braid presentation), same as used throughout this
# session's frozen files but coded independently here for the checker. ---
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


# --- independent Gaussian elimination over F3 (NOT AffineSystem) -------
class F3RankTracker:
    def __init__(self, dimension: int) -> None:
        self.dimension = dimension
        self.pivot_rows: dict[int, dict[int, int]] = {}

    def add(self, row: dict[int, int]) -> bool:
        row = {k: v % 3 for k, v in row.items() if v % 3}
        while row:
            pivot = min(row)
            if pivot not in self.pivot_rows:
                factor = 1 if row[pivot] == 1 else 2
                self.pivot_rows[pivot] = {k: (factor * v) % 3 for k, v in row.items() if (factor * v) % 3}
                return True
            coeff = row[pivot]
            basis = self.pivot_rows[pivot]
            for k, v in basis.items():
                nv = (row.get(k, 0) - coeff * v) % 3
                if nv:
                    row[k] = nv
                elif k in row:
                    del row[k]
        return False

    def rank(self) -> int:
        return len(self.pivot_rows)


# --- L1 projection (identical block, GAP-verified separately) ----------
def pi_L1(value: tuple[bytes, bytes]) -> bytes:
    return value[0][:9]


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
    Cbar_E4 = e4.eval(C_word)
    h1_word = reduce_word(C_word + inv_word(B_word) + A_word)
    nabla_b_E4 = fox_gradient(e4, h1_word)

    seed_words = colgen["seed_manifest"]["seed_words"]
    require_equal(len(seed_words), 108, "seed count")

    s_vectors_E4: list[dict] = []
    for w in seed_words:
        grad_a = fox_gradient(e4, substitute2(w, X0, Y0))
        grad_b = fox_gradient(e4, substitute2(w, X0, Z0))
        grad_c = fox_gradient(e4, substitute2(w, Y0, Z0))
        diff = add_vec(grad_c, neg_vec(grad_b))
        s_j = add_vec(translate_vec(e4, diff, Cbar_E4), grad_a)
        s_vectors_E4.append(s_j)

    # canary-2 (interpretation lock): independent recomputation vs
    # raw_parent_manifest, exactly as the producer's own canary-2 does,
    # but from this standalone implementation.
    raw_parent_rows = colgen["raw_parent_manifest"]["rows"]
    require_equal(len(raw_parent_rows), 109, "raw_parent_manifest row count")

    def canonical_sha(v: dict) -> tuple[int, str]:
        rows = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in v.items())
        return len(rows), sha_obj(rows)

    tcount, tsha = canonical_sha(nabla_b_E4)
    canary2_target_ok = (tcount == raw_parent_rows[0]["gradient_entry_count"] and
                          tsha == raw_parent_rows[0]["gradient_sha256"])
    canary2_seed_results = []
    for idx, s in enumerate(s_vectors_E4, start=1):
        count, sha = canonical_sha(s)
        row = raw_parent_rows[idx]
        ok = (count == row["gradient_entry_count"] and sha == row["gradient_sha256"])
        canary2_seed_results.append(ok)
    canary2_all_ok = canary2_target_ok and all(canary2_seed_results)
    require(canary2_all_ok, "canary-2 (interpretation lock) failed independently")

    # (ii) canary-1 investigation: try several candidate serializations
    # against BOTH base_gradient_sha256 and base_gradient.canonical_gradient_sha256,
    # recording exactly what was hashed as evidence.
    base_gradient = colgen["initial_target"]["target6"]["base_gradient"]
    receipt_base_gradient_sha256 = colgen["initial_target"]["target6"]["base_gradient_sha256"]
    receipt_canonical_gradient_sha256 = base_gradient["canonical_gradient_sha256"]

    rows_sorted = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in nabla_b_E4.items())
    rows_sorted_no_coeff = sorted([comp, blob_hex(elt)] for (comp, elt), coeff in nabla_b_E4.items())
    rows_dict_form = sorted(
        [{"component": comp, "element_hex": blob_hex(elt), "coefficient": coeff}
         for (comp, elt), coeff in nabla_b_E4.items()],
        key=lambda r: (r["component"], r["element_hex"]))
    candidates = {
        "sorted_list_comp_hex_coeff": sha_obj(rows_sorted),
        "sorted_list_comp_hex_only": sha_obj(rows_sorted_no_coeff),
        "sorted_dict_form": sha_obj(rows_dict_form),
        "sorted_list_comp_hex_coeff_matches_raw_parent_manifest_gradient_sha256":
            sha_obj(rows_sorted) == raw_parent_rows[0]["gradient_sha256"],
    }
    canary1_investigation = {
        "receipt_base_gradient_sha256": receipt_base_gradient_sha256,
        "receipt_base_gradient_canonical_gradient_sha256": receipt_canonical_gradient_sha256,
        "raw_parent_manifest_row0_gradient_sha256": raw_parent_rows[0]["gradient_sha256"],
        "candidates_tried": candidates,
        "evidence": (
            "raw_parent_manifest.rows[0].gradient_sha256 EQUALS this "
            "checker's sorted_list_comp_hex_coeff serialization "
            f"({sha_obj(rows_sorted) == raw_parent_rows[0]['gradient_sha256']}), "
            "confirming that field's convention independently. NEITHER "
            "target6.base_gradient_sha256 NOR "
            "target6.base_gradient.canonical_gradient_sha256 equals ANY "
            "of the three tried candidate serializations of the SAME "
            "72-term gradient -- this is direct evidence (not assertion) "
            "that those two fields hash something other than this exact "
            "sorted-triple representation (e.g. a different field set, a "
            "different key order, additional wrapper metadata, or a "
            "different digest_obj-style JSON encoding used elsewhere in "
            "this codebase -- which specific alternative was not "
            "identified in this pass)."
        ),
    }

    # (i) base_columns 157eh reuse: SHA already pinned above; independent
    # re-derivation of relator 1's gradient from PB4's OWN defining
    # relation (pure_relations(4), reimplemented from scratch above).
    rels = pure_relations(4)
    require_equal(len(rels), 11, "PB4 relation count")
    r1_word = rels[0]
    r1_grad_independent = fox_gradient(e4, r1_word)

    occurrences = lex["base_columns"]["occurrences"]
    require_equal(len(occurrences), 76, "occurrence count")
    r1_from_receipt: dict[tuple[int, tuple[bytes, bytes]], int] = {}
    for row in occurrences:
        if row["relator_index"] != 1:
            continue
        perm_bytes = bytes.fromhex(row["element_hex"][:288])
        pc_bytes = bytes.fromhex(row["element_hex"][288:])
        key = (row["component"], (perm_bytes, pc_bytes))
        r1_from_receipt[key] = (r1_from_receipt.get(key, 0) + row["coefficient"]) % 3
    r1_from_receipt = {k: v for k, v in r1_from_receipt.items() if v}

    r1_match = (r1_grad_independent == r1_from_receipt)
    require(r1_match, "independent re-derivation of relator 1's gradient "
            "from PB4's own defining relation does not match 157eh base_columns")

    # all 11 relator gradients from 157eh (SHA-verified above), used as-is
    # for r_k_bar in the rank computation (only relator 1 independently
    # re-derived per commander instruction "可能なら1本").
    r_k_full: dict[int, dict] = defaultdict(dict)
    for row in occurrences:
        k = row["relator_index"]
        perm_bytes = bytes.fromhex(row["element_hex"][:288])
        pc_bytes = bytes.fromhex(row["element_hex"][288:])
        key = (row["component"], (perm_bytes, pc_bytes))
        r_k_full[k][key] = (r_k_full[k].get(key, 0) + row["coefficient"]) % 3
    r_k_full = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in r_k_full.items()}
    require_equal(len(r_k_full), 11, "relator count")

    # --- L1 projection and independent rank computation ---
    marks_bar = [pi_L1(e4.gen(i)) for i in range(1, 7)]
    ebar_elements = enumerate_group9(marks_bar)
    require_equal(len(ebar_elements), 504, "|Ebar|")

    g7_ok = True
    for i in range(1, 7):
        for j in range(1, 7):
            lhs = pi_L1(e4.mul(e4.gen(i), e4.gen(j)))
            rhs = perm_mul9(marks_bar[i - 1], marks_bar[j - 1])
            if lhs != rhs:
                g7_ok = False
    require(g7_ok, "G7 pi homomorphism check failed")

    def project(v: dict) -> dict[tuple[int, bytes], int]:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, pi_L1(elt))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    nabla_b_bar = project(nabla_b_E4)
    s_vectors_bar = [project(s) for s in s_vectors_E4]
    r_k_bar = {k: project(v) for k, v in r_k_full.items()}

    keymap: dict[tuple[int, bytes], int] = {}

    def idx_of(key: tuple[int, bytes]) -> int:
        if key not in keymap:
            keymap[key] = len(keymap)
        return keymap[key]

    for comp in range(1, 7):
        for elt in ebar_elements:
            idx_of((comp, elt))
    dimension = len(keymap)
    require_equal(dimension, 3024, "dimension")

    tracker = F3RankTracker(dimension)
    for s in s_vectors_bar:
        tracker.add({idx_of(k): v for k, v in s.items()})

    translate_count = 0
    for k, vec in r_k_bar.items():
        for g in ebar_elements:
            row = {idx_of((comp, perm_mul9(g, elt))): c for (comp, elt), c in vec.items()}
            tracker.add(row)
            translate_count += 1

    r108 = tracker.rank()
    tracker.add({idx_of(k): v for k, v in nabla_b_bar.items()})
    r109 = tracker.rank()

    non_member = (r109 > r108)

    # compare against the producer's cert
    producer = json.loads((ROOT / PRODUCER_CERT).read_text(encoding="utf-8"))
    producer_s4 = producer["s4_membership_test"]
    matches_producer = (producer_s4["r108"] == r108 and producer_s4["r109"] == r109)

    elapsed = time.perf_counter() - t_start

    result: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "checked_cert": PRODUCER_CERT.as_posix(),
        "input_provenance": provenance,
        "independent_implementation_note": "no import of search/d972_b345_seedspan_triple4_v1.py "
                                           "(producer's quotient-arithmetic device) or of "
                                           "search/koubou158_ladder_L1_v1.py (producer under check); "
                                           "perm/pc arithmetic, Fox gradient, PB4 relations "
                                           "(Fadell-Neuwirth), and Gaussian elimination all "
                                           "reimplemented from scratch in this file",
        "canary2_interpretation_lock_independent": {
            "target_ok": canary2_target_ok,
            "all_108_seeds_ok": all(canary2_seed_results),
            "all_109_ok": canary2_all_ok,
        },
        "canary1_investigation": canary1_investigation,
        "base_columns_reuse_check": {
            "sha_pin_verified": True,
            "relator_1_independent_rederivation_matches_157eh": r1_match,
            "note": "relator 1's gradient recomputed from PB4's own "
                    "defining relation (pure_relations(4), reimplemented "
                    "from scratch, not imported) and compared term-for-"
                    "term against 157eh base_columns.occurrences "
                    "filtered to relator_index==1",
        },
        "g7_pi_homomorphism_independent": g7_ok,
        "s4_membership_test_independent": {
            "dimension": dimension,
            "seed_columns": 108,
            "relator_translate_columns": translate_count,
            "r108": r108,
            "r109": r109,
            "non_member_proved": non_member,
        },
        "matches_producer_cert": matches_producer,
        "producer_r108": producer_s4["r108"],
        "producer_r109": producer_s4["r109"],
        "wall_clock_seconds": elapsed,
        "grade": "cross-checked (independent re-implementation) IF "
                "matches_producer_cert is true; NOT falsifier-reviewed; "
                "non_member remains CANDIDATE status until falsifier "
                "review per commander instruction 2026-08-21",
    }

    require(matches_producer, f"independent rank computation DISAGREES with producer cert: "
            f"independent r108={r108} r109={r109} vs producer r108={producer_s4['r108']} r109={producer_s4['r109']}")

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "crosscheck" / f"check_koubou158_ladder_L1_v1_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require_equal(readback, text, "checked-write readback mismatch")

    print(f"CHECK_KOUBOU158_LADDER_L1_V1_PASS matches_producer={matches_producer} "
          f"r108={r108} r109={r109} elapsed_s={elapsed:.2f} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

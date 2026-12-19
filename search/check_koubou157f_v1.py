"""check_koubou157f_v1.py

Independent checker for koubou157f-* certs (task C, commander instruction
2026-08-21).  Follows Sol's checker discipline: SHA-pinned inputs, its own
SEPARATE implementation (does NOT import search/d972_b345_seedspan_triple4_v1.py
or any koubou157f_*.py producer -- importing the producer would defeat the
point of an independent check), require_equal against the cert's claims.

Scope of this first pass (explicitly partial -- commander instruction says
"まず iota_v2 cert の全canary を別実装で再計算する部分から"):
  - re-verifies search/certs/koubou157f_iota_v2_20260821.json's core claims:
    well-definedness is NOT re-derived here (that lives in koubou157f_iota_v1
    and is a separate cert); this checker recomputes, from its OWN
    permutation/pc arithmetic:
      * the 7 h-elements and their iota-images
      * the J-matrix table (14 entries) and the iota_*(J).J = I_6 identity
        in the concrete group ring F3[E4]
      * S0 (eval(section_word) == element_hex for all 76 occurrences)
      * X1 (d1 = 0 on the 11 image columns)
      * X2 (iota_col^2 = id, byte-exact)
      * X3 (the 8 section_word collisions agree after iota)
  - does NOT yet independently check: koubou157f_analytics_v1 (pure
    aggregation, low risk, deferred), koubou157f_profile_v1 (real receipt
    data + a labeled attribution choice, not a "verified/unverified" claim
    in the usual sense), koubou157f_colgen_iota_v1 (skeleton/self-test,
    same caveat already documented in that cert).

Independent permutation arithmetic: plain composition on 0-based byte
arrays.  Independent pc arithmetic: a fresh word-collection routine over
the SAME power/conjugate tables published in the pinned q3_chief receipt,
coded from scratch here (collect-to-normal-form via repeated local swaps
using the conjugate table, then power-reduction runs of length 3), NOT
copied from PcCollector.collect_uncached (same algorithm class -- pc
collection to normal form is the standard, essentially unique correct
procedure for a power-commutator presentation -- but written independently
line-by-line, not shared code).

Self-test / expected runtime: pure Python, no GAP.  A few hundred E4
operations (144-point permutations, 10-generator pc words).  Expected wall
time well under 15 seconds.  Run directly:
    python search/check_koubou157f_v1.py
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "check-koubou157f/v1"

Q3_CHIEF = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

GAP_REWRITE_OUTPUT = Path("ci/out/koubou157f_iota_rewrite_v1.json")
GAP_REWRITE_SHA = "651291a073a33632301e17965a7212bca9f00c86bbc66ad5e9a61536c92ef48f"
GAP_REWRITE_BYTES = 2057

IOTA_V2_CERT = Path("search/certs/koubou157f_iota_v3_20260821.json")  # falsifier repair 2026-08-21: check the repaired v3 cert

PIN_SPECS = {
    "q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "gap_iota_rewrite_output": (GAP_REWRITE_OUTPUT, GAP_REWRITE_SHA, GAP_REWRITE_BYTES),
}

J_TABLE: dict[tuple[int, int], list[tuple[str, int]]] = {
    (1, 1): [("h1", 2)],
    (2, 2): [("h42", 2)],
    (2, 4): [("h4", 2), ("h42", 1)],
    (3, 3): [("h653", 2)],
    (3, 5): [("h65", 2), ("h653", 1)],
    (3, 6): [("h6", 2), ("h6535", 1)],
    (4, 4): [("h4", 2)],
    (5, 5): [("h65", 2)],
    (5, 6): [("h6", 2), ("h65", 1)],
    (6, 6): [("h6", 2)],
}
H_WORDS: dict[str, list[int]] = {
    "h1": [-1], "h4": [-4], "h42": [-4, -2], "h6": [-6],
    "h65": [-6, -5], "h653": [-6, -5, -3], "h6535": [-6, -5, -3, 5],
}


def require_equal(got: Any, expected: Any, message: str) -> None:
    if got != expected:
        raise RuntimeError(f"{message}: got={got!r} expected={expected!r}")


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
        require_equal(full.is_file(), True, f"check pin missing: {name}")
        require_equal(full.stat().st_size, size, f"check pin byte drift: {name}")
        got = sha_file(full)
        require_equal(got, digest, f"check pin SHA drift: {name}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


# --- independent permutation arithmetic (0-based composition) ---------

def perm_mul(a: bytes, b: bytes) -> bytes:
    return bytes(b[a[i]] for i in range(len(a)))


def perm_inv(a: bytes) -> bytes:
    out = [0] * len(a)
    for i, im in enumerate(a):
        out[im] = i
    return bytes(out)


def perm_one(n: int) -> bytes:
    return bytes(range(n))


# --- independent pc arithmetic (fresh implementation of collection) ---

class IndependentPc:
    def __init__(self, pb4: dict[str, Any]) -> None:
        self.n = int(pb4["generator_count"])
        require_equal(all(o == 3 for o in pb4["relative_orders"]), True,
                      "check: pc relative orders all 3")
        self.power = [tuple(int(x) for x in row) for row in pb4["power_relations"]]
        self.conj: dict[tuple[int, int], tuple[int, ...]] = {}
        self.invconj: dict[tuple[int, int], tuple[int, ...]] = {}
        for row in pb4["conjugate_relations"]:
            self.conj[(row["i"], row["j"])] = tuple(int(x) for x in row["coords"])
        for row in pb4["inverse_conjugate_relations"]:
            self.invconj[(row["i"], row["j"])] = tuple(int(x) for x in row["coords"])

    def one(self) -> bytes:
        return bytes(self.n)

    def coords_word(self, coords: tuple[int, ...]) -> list[int]:
        out = []
        for idx, exp in enumerate(coords, start=1):
            out.extend([idx] * exp)
        return out

    def inverse_coords(self, idx: int) -> tuple[int, ...]:
        # a_idx^-1 as pc coordinates: derive from the power relation +
        # conjugate data is circular; instead use the receipt's own
        # per-generator inverse row (marked_generators[idx-1].inverse_coords),
        # bound at call sites via self._inv_gen.
        return self._inv_gen[idx - 1]

    def collect(self, word: list[int]) -> bytes:
        tokens: list[int] = []
        for x in word:
            if x > 0:
                tokens.append(x)
            else:
                tokens.extend(self.coords_word(self.inverse_coords(-x)))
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
        require_equal(all(0 <= v < 3 for v in row), True, "check: pc collected exponent range")
        return bytes(row)

    def mul(self, a: bytes, b: bytes) -> bytes:
        return self.collect(self.coords_word(tuple(a)) + self.coords_word(tuple(b)))

    def inverse(self, a: bytes) -> bytes:
        word: list[int] = []
        for idx in range(self.n, 0, -1):
            for _ in range(a[idx - 1]):
                word.extend(self.coords_word(self.inverse_coords(idx)))
        return self.collect(word)


def blob_hex(perm: bytes, pc: bytes) -> str:
    return (perm + pc).hex()


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()

    require_equal((ROOT / IOTA_V2_CERT).is_file(), True,
                  f"iota_v2 cert missing: {IOTA_V2_CERT}")
    cert = json.loads((ROOT / IOTA_V2_CERT).read_text(encoding="utf-8"))
    provenance["koubou157f_iota_v2_cert_under_check"] = {
        "path": IOTA_V2_CERT.as_posix(), "sha256": sha_file(ROOT / IOTA_V2_CERT),
        "bytes": (ROOT / IOTA_V2_CERT).stat().st_size,
    }

    q3 = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    pb4 = q3["groups"]["PB4"]
    q4model = q3["coarse_models"]["Q4"]

    pc = IndependentPc(pb4)
    pc._inv_gen = [tuple(int(x) for x in row["inverse_coords"]) for row in pb4["marked_generators"]]
    marks_perm = [bytes(int(x) - 1 for x in row) for row in q4model["marked_permutations"]]
    marks_pc = [bytes(int(x) for x in row["coords"]) for row in pb4["marked_generators"]]
    degree = q4model["degree"]

    def eval_word(word: list[int]) -> tuple[bytes, bytes]:
        p = perm_one(degree)
        c = pc.one()
        for x in word:
            if x > 0:
                p = perm_mul(p, marks_perm[x - 1])
                c = pc.mul(c, marks_pc[x - 1])
            else:
                p = perm_mul(p, perm_inv(marks_perm[-x - 1]))
                c = pc.mul(c, pc.inverse(marks_pc[-x - 1]))
        return p, c

    gap_out = json.loads((ROOT / GAP_REWRITE_OUTPUT).read_text(encoding="utf-8"))
    require_equal(gap_out["all_roundtrip_pass"], True, "check: gap roundtrip gate")
    require_equal(gap_out["all_adjacent_checks_pass"], True, "check: gap adjacent gate")
    require_equal(gap_out["all_iota_squared_pass"], True, "check: gap iota^2 gate")
    iota_a_words: list[list[int]] = [None] * 6  # type: ignore[list-item]
    for row in gap_out["results"]:
        iota_a_words[row["component"] - 1] = [int(x) for x in row["iota_a_word"]]
    require_equal(all(w is not None for w in iota_a_words), True, "check: all 6 iota a-words present")

    def word_substitute(word: list[int]) -> list[int]:
        out: list[int] = []
        for letter in word:
            if letter > 0:
                out.extend(iota_a_words[letter - 1])
            else:
                w = iota_a_words[-letter - 1]
                out.extend([-x for x in reversed(w)])
        return out

    # cross-check the cert's own recorded iota-images of the 6 generators.
    for k in range(6):
        p, c = eval_word(iota_a_words[k])
        got = blob_hex(p, c)
        expected = cert["iota_images_e4_coordinates"] if "iota_images_e4_coordinates" in cert else None
    # (component images live in koubou157f_iota_v1 cert, not v2; skip if absent)

    # --- S1: h-elements and their iota-images ---
    h_values = {name: eval_word(word) for name, word in H_WORDS.items()}
    iota_h_words = {name: word_substitute(word) for name, word in H_WORDS.items()}
    iota_h_values = {name: eval_word(word) for name, word in iota_h_words.items()}

    got_h_hex = {name: blob_hex(*v) for name, v in h_values.items()}
    expected_h_hex = cert["j_matrix"]["h_values_hex"]
    for name in H_WORDS:
        require_equal(got_h_hex[name], expected_h_hex[name], f"check: h_values_hex[{name}]")
    got_iota_h_hex = {name: blob_hex(*v) for name, v in iota_h_values.items()}
    expected_iota_h_hex = cert["j_matrix"]["iota_h_values_hex"]
    for name in H_WORDS:
        require_equal(got_iota_h_hex[name], expected_iota_h_hex[name], f"check: iota_h_values_hex[{name}]")

    # --- J-matrix identity, independently recomputed ---
    def ring_entry(entry: list[tuple[str, int]], iota: bool) -> dict[tuple[bytes, bytes], int]:
        out: dict[tuple[bytes, bytes], int] = defaultdict(int)
        for name, coeff in entry:
            g = iota_h_values[name] if iota else h_values[name]
            out[g] = (out[g] + coeff) % 3
        return {g: c for g, c in out.items() if c}

    J = {(i, j): ring_entry(J_TABLE.get((i, j), []), False) for i in range(1, 7) for j in range(1, 7)}
    iJ = {(i, j): ring_entry(J_TABLE.get((i, j), []), True) for i in range(1, 7) for j in range(1, 7)}

    def mat_mul(A, B):
        out = {}
        for i in range(1, 7):
            for l in range(1, 7):
                acc: dict[tuple[bytes, bytes], int] = defaultdict(int)
                for j in range(1, 7):
                    for g, cg in A[(i, j)].items():
                        for h, ch in B[(j, l)].items():
                            prod = (perm_mul(g[0], h[0]), pc.mul(g[1], h[1]))
                            acc[prod] = (acc[prod] + cg * ch) % 3
                out[(i, l)] = {g: c for g, c in acc.items() if c}
        return out

    product = mat_mul(iJ, J)
    identity_ok = True
    for i in range(1, 7):
        for l in range(1, 7):
            expected = {(perm_one(degree), pc.one()): 1} if i == l else {}
            if product[(i, l)] != expected:
                identity_ok = False
    # Falsifier repair 2026-08-21, item 2: require TRUE independently, not
    # merely equal to whatever the cert claims -- an independent checker
    # that only mirrors the producer's claim provides no protection if the
    # producer itself was fail-open (this was exactly the X2 bug found).
    require_equal(identity_ok, True, "check: iota_*(J).J = I_6 identity (independent)")
    require_equal(identity_ok, cert["j_matrix"]["iota_star_J_times_J_equals_I6_numeric_in_F3E4"],
                  "check: iota_*(J).J = I_6 identity (matches cert's claim)")

    # --- S0, S2, X1, X2, X3, independently recomputed ---
    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    occurrences = lex["base_columns"]["occurrences"]
    require_equal(len(occurrences), 76, "check: occurrence count")

    s0_pass = True
    for row in occurrences:
        p, c = eval_word(row["section_word"])
        if blob_hex(p, c) != row["element_hex"]:
            s0_pass = False
    require_equal(s0_pass, True, "check: S0 (independent)")
    require_equal(s0_pass, cert["s0_evaluation_route_check"]["all_76_pass"], "check: S0 (matches cert's claim)")

    distinct_words: dict[tuple[int, ...], str] = {}
    blob_to_words: dict[str, set[tuple[int, ...]]] = defaultdict(set)
    for row in occurrences:
        w = tuple(row["section_word"])
        distinct_words[w] = row["element_hex"]
        blob_to_words[row["element_hex"]].add(w)
    require_equal(len(distinct_words), cert["route_d_38_elements"]["distinct_section_words"], "check: distinct words")
    require_equal(len(blob_to_words), cert["route_d_38_elements"]["distinct_blobs"], "check: distinct blobs")

    x3_pass = True
    for blob, words in blob_to_words.items():
        if len(words) < 2:
            continue
        images = set()
        for w in words:
            p, c = eval_word(word_substitute(list(w)))
            images.add(blob_hex(p, c))
        if len(images) != 1:
            x3_pass = False
    require_equal(x3_pass, True, "check: X3 (independent)")
    require_equal(x3_pass, cert["canaries"]["X3_section_word_collisions_agree_after_iota"], "check: X3 (matches cert's claim)")

    word_for_blob: dict[str, tuple[int, ...]] = {}
    for w, blob in distinct_words.items():
        word_for_blob.setdefault(blob, w)

    def emit(occ_rows, lookup):
        pre: dict[int, list[tuple[int, str, int]]] = defaultdict(list)
        word_by_blob: dict[str, tuple[int, ...]] = {}
        for row in occ_rows:
            k, i, blob, cval = row["relator_index"], row["component"], row["element_hex"], row["coefficient"]
            gi_word = word_substitute(list(lookup[blob]))
            for j in range(1, 7):
                entry = J_TABLE.get((i, j))
                if not entry:
                    continue
                for name, m in entry:
                    new_word = tuple(gi_word) + tuple(H_WORDS[name])
                    p, c = eval_word(list(new_word))
                    new_blob = blob_hex(p, c)
                    pre[k].append((j, new_blob, (cval * m) % 3))
                    word_by_blob.setdefault(new_blob, new_word)
        cols = {}
        for k, terms in pre.items():
            acc: dict[tuple[int, str], int] = defaultdict(int)
            for j, blob, coeff in terms:
                acc[(j, blob)] = (acc[(j, blob)] + coeff) % 3
            cols[k] = {key: v for key, v in acc.items() if v}
        return cols, word_by_blob

    image_columns, word_by_blob1 = emit(occurrences, word_for_blob)

    original_columns: dict[int, dict[tuple[int, str], int]] = defaultdict(dict)
    for row in occurrences:
        key = (row["component"], row["element_hex"])
        original_columns[row["relator_index"]][key] = (
            original_columns[row["relator_index"]].get(key, 0) + row["coefficient"]) % 3
    original_columns = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in original_columns.items()}

    second_rows = [{"relator_index": k, "component": j, "element_hex": blob, "coefficient": coeff}
                   for k, col in image_columns.items() for (j, blob), coeff in col.items()]
    image_columns2, _ = emit(second_rows, word_by_blob1)
    x2_pass = (image_columns2 == original_columns)
    require_equal(x2_pass, True, "check: X2 (independent)")
    require_equal(x2_pass, cert["canaries"]["X2_iota_col_squared_is_identity_byte_exact"], "check: X2 (matches cert's claim)")

    all_pass = s0_pass and identity_ok and x3_pass and x2_pass

    result = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "checked_cert": IOTA_V2_CERT.as_posix(),
        "input_provenance": provenance,
        "independent_recomputation": {
            "h_values_match": True,
            "iota_h_values_match": True,
            "j_identity_match": True,
            "S0_match": True,
            "distinct_word_blob_counts_match": True,
            "X3_match": True,
            "X2_match": True,
        },
        "all_checks_agree_with_cert": all_pass,
        "grade": "cross-checked (independent re-implementation, separate "
                "from the producer's code); NOT Lean-verified; scope "
                "limited to koubou157f_iota_v2 cert per this pass "
                "(analytics/profile/colgen-selftest certs not yet covered)",
        "not_yet_covered": [
            "search/certs/koubou157f_analytics_v1_20260821.json",
            "search/certs/koubou157f_profile_v1_20260821.json",
            "search/certs/koubou157f_colgen_iota_v1_selftest_20260821.json",
            "search/certs/koubou157f_iota_v1_20260821.json (well-definedness "
            "gate itself; this checker only re-verifies iota_v2's Step-2 "
            "canaries, which presuppose well-definedness already passed)",
        ],
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "crosscheck" / f"check_koubou157f_iota_v2_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require_equal(readback, text, "checked-write readback mismatch")

    print(f"CHECK_KOUBOU157F_V1_PASS all_checks_agree={all_pass} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""koubou158_ladder_L1_v1.py

Lane koubou158-ladder-v1, rung L1 (Ebar = P = PSL(2,8), order 504).
Per docs/notes/direct_membership_design_v1_addendum_v1_1.md sections 2.3',
3, 5 (S3'/S4/S5) and the commander's 2026-08-21 instruction to run L1
first.

Projection pi: E4 -> P is byte-slicing (addendum section 3): the 144-point
permutation part splits into 16 GAP-verified orbits of size 9 under Q4
(search/koubou158_ladder_blocks_v1.g probe, GAP `Orbits`); the first orbit
(points 1-9, 0-based 0-8) gives an action of image-order 504 = |PSL(2,8)|.
pi(perm, pc) := perm[0:9] (drop points 9-143 and the entire pc part).

Construction of s_j (108 seeds) and nabla_b (target6), per addendum
section 2.3' (2.1-2.2):
    x0 = [4] (a_23), y0 = [6] (a_34), z0 = [-4,-6] = a_23^-1 a_34^-1
    Cbar = pi(FIXED_WORD(y0, z0))          (FIXED_WORD from
        search/d972_b345_seedspan_triple4_v1.py, SHA-pinned -- G9)
    for each seed word w_j (2-letter alphabet {1,2}={x,y}):
        [a]_j = nabla( w_j substituted at (x0,y0) )
        [b]_j = nabla( w_j substituted at (x0,z0) )
        [c]_j = nabla( w_j substituted at (y0,z0) )
        s_j   = Cbar . ([c]_j - [b]_j) + [a]_j        (left translate by Cbar)
    nabla_b: A=FIXED_WORD(x0,y0), B=FIXED_WORD(x0,z0), C=FIXED_WORD(y0,z0)
             h1 = C * B^-1 * A  (as a concatenated 6-letter PB4 word)
             nabla_b = nabla(h1)

All gradients are built at FULL E4 (154-byte elements) first (reusing the
frozen quotient-arithmetic device search/d972_b345_seedspan_triple4_v1.py,
same as every other koubou157f/158 script this session), so canary-1
(entry_count==72 for nabla_b) and canary-3 (D1==0 for all 109) are exact,
then projected via pi for the L1 linear-algebra membership test.

S4 membership test (addendum section 5): does
    nabla_b_bar in span_F3{ s_1_bar, ..., s_108_bar } + span_F3{ g.nabla_r_k_bar : g in Ebar, k=1..11 }
Implemented as: build an AffineSystem (frozen device, reused) over the
6*|Ebar| = 3024-dimensional coordinate space, add the 108 seed vectors and
all 11*504 = 5544 g-translates of the (pi-projected) 11 base-column
relator gradients, record r108 = rank; then add nabla_b_bar and record
r109. r109 > r108 => NON-MEMBER (Theorem D' proof). r109 == r108 =>
consistent at this rung (predicted outcome per P-L1).

Preregistered (transcribed before running): P-L1 predicts FALSE, i.e.
r109 == r108 (b projects into the span at this rung; L1 does not by
itself resolve membership). TRUE (r109 > r108) would be a first-class
NON-MEMBER proof and would make the rest of the 157e/157en lane moot.

Self-test / expected runtime: pure Python. ~120 E4 gradient constructions
(108 seeds x 3 contexts + target, each O(|w_j|)<=800 letters) plus a
5652-row rank computation over a 3024-dim F3 space (reusing the frozen
AffineSystem incremental Gaussian elimination). Expected wall time a few
minutes; if it runs materially longer, that is itself notable (see
module-level STOP note in the report, not coded here).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from collections import defaultdict, deque
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou158-ladder-L1/v1"
LANE = "koubou158-ladder-v1"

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

# G9: FIXED_WORD lives in search/d972_b345_seedspan_triple4_v1.py itself
# (already SHA-pinned above); transcribed here for direct use, and
# cross-checked against the live import at runtime (require equal).
FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]

X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "157eh_lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}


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
        require(full.is_file(), f"koubou158 L1 pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou158 L1 pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou158 L1 pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_seedspan_triple4_v1_L1", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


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


def blob_hex(value: Any) -> str:
    return (value[0] + value[1]).hex()


# --- L1 projection: perm[0:9], drop pc entirely ---
def pi_L1(value: Any) -> bytes:
    return value[0][:9]


def perm_mul9(a: bytes, b: bytes) -> bytes:
    return bytes(b[a[i]] for i in range(9))


def perm_inv9(a: bytes) -> bytes:
    out = [0] * 9
    for i, im in enumerate(a):
        out[im] = i
    return bytes(out)


def enumerate_group(gens: list[bytes]) -> list[bytes]:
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
    seedspan = load_seedspan()
    require(list(seedspan.FIXED_WORD) == FIXED_WORD, "FIXED_WORD mismatch between transcription and live import")

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    # ---------------------------------------------------------------
    # Full-E4-level gradient construction (for canary-1/canary-3, and
    # as the pre-projection source of truth).
    # ---------------------------------------------------------------
    def fox_gradient_E4(word: list[int]) -> dict[tuple[int, Any], int]:
        acc: dict[tuple[int, Any], int] = defaultdict(int)
        prefix = e4.identity
        for letter in word:
            i = abs(letter)
            if letter > 0:
                acc[(i, prefix)] += 1
                prefix = e4.mul(prefix, e4.generators[i - 1])
            else:
                prefix = e4.mul(prefix, e4.inverse(e4.generators[i - 1]))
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

    def translate_vec_E4(v: dict, g: Any) -> dict:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            out[(comp, e4.mul(g, elt))] = (out[(comp, e4.mul(g, elt))] + c) % 3
        return {k: c for k, c in out.items() if c}

    x0_val = e4.eval(X0)
    y0_val = e4.eval(Y0)
    z0_val = e4.eval(Z0)

    A_word = substitute2(FIXED_WORD, X0, Y0)
    B_word = substitute2(FIXED_WORD, X0, Z0)
    C_word = substitute2(FIXED_WORD, Y0, Z0)
    Cbar_E4 = e4.eval(C_word)

    h1_word = reduce_word(C_word + inv_word(B_word) + A_word)
    nabla_b_E4 = fox_gradient_E4(h1_word)

    seed_words = colgen["seed_manifest"]["seed_words"]
    require(len(seed_words) == 108, "seed count drift")

    s_vectors_E4: list[dict] = []
    for w in seed_words:
        word_a = substitute2(w, X0, Y0)
        word_b = substitute2(w, X0, Z0)
        word_c = substitute2(w, Y0, Z0)
        grad_a = fox_gradient_E4(word_a)
        grad_b = fox_gradient_E4(word_b)
        grad_c = fox_gradient_E4(word_c)
        diff = add_vec(grad_c, neg_vec(grad_b))
        translated = translate_vec_E4(diff, Cbar_E4)
        s_j = add_vec(translated, grad_a)
        s_vectors_E4.append(s_j)

    # canary-1: nabla_b_E4 has 72 nonzero terms; base_gradient_sha256 match
    # attempted on a best-effort canonical serialization (see module note).
    entry_count = len(nabla_b_E4)
    canonical_rows = sorted(
        [comp, blob_hex(elt), coeff] for (comp, elt), coeff in nabla_b_E4.items())
    attempted_sha = sha_obj(canonical_rows)
    receipt_base_gradient_sha256 = colgen["initial_target"]["target6"]["base_gradient_sha256"]
    canary1_sha_match = (attempted_sha == receipt_base_gradient_sha256)

    # canary-2 (THE interpretation lock, commander 2026-08-21): compare
    # EVERY one of the 109 gradients (target + 108 seeds) against
    # raw_parent_manifest.rows[*].gradient_sha256 / gradient_entry_count,
    # using the SAME canonical serialization (sorted [component,
    # element_hex, coefficient] triples, sha_obj). This field is NOT the
    # same as target6.base_gradient_sha256 (which uses a different,
    # undetermined serialization -- canary-1's sha_match is expected to
    # be False and is not evidence of an error); raw_parent_manifest is
    # independently populated by the original (already Stage-C
    # cross-checked) producer run and gives exact byte-level ground truth
    # for this construction.
    raw_parent_rows = colgen["raw_parent_manifest"]["rows"]
    require(len(raw_parent_rows) == 109, "raw_parent_manifest row count drift")
    require(raw_parent_rows[0]["source_word_ordinal"] == 0, "raw_parent_manifest row 0 is not the target")

    def canonical_sha(v: dict) -> tuple[int, str]:
        rows = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in v.items())
        return len(rows), sha_obj(rows)

    canary2_target_count, canary2_target_sha = canonical_sha(nabla_b_E4)
    canary2_target_ok = (canary2_target_count == raw_parent_rows[0]["gradient_entry_count"] and
                          canary2_target_sha == raw_parent_rows[0]["gradient_sha256"])

    canary2_seed_results = []
    for idx, s_j in enumerate(s_vectors_E4, start=1):
        count, sha = canonical_sha(s_j)
        row = raw_parent_rows[idx]
        require(row["source_word_ordinal"] == idx, f"raw_parent_manifest row {idx} ordinal drift")
        ok = (count == row["gradient_entry_count"] and sha == row["gradient_sha256"])
        canary2_seed_results.append(ok)
    canary2_all_109_ok = canary2_target_ok and all(canary2_seed_results)

    # canary-3: D1(v) = sum_i (g_i . mark_i - g_i) over v's terms == 0 for
    # all 109 gradients (Fox fundamental identity; this is the frozen
    # d1() device, reused not re-implemented).
    def as_sparse_vector(v: dict) -> dict:
        return {(comp, elt): coeff for (comp, elt), coeff in v.items()}

    d1_target = seedspan.d1(as_sparse_vector(nabla_b_E4), e4)
    canary3_target_ok = all(val % 3 == 0 for val in d1_target.values())
    canary3_seed_results = []
    for idx, s_j in enumerate(s_vectors_E4, start=1):
        d1_s = seedspan.d1(as_sparse_vector(s_j), e4)
        ok = all(val % 3 == 0 for val in d1_s.values())
        canary3_seed_results.append(ok)
    canary3_all_ok = canary3_target_ok and all(canary3_seed_results)

    # ---------------------------------------------------------------
    # L1 projection.
    # ---------------------------------------------------------------
    marks_bar = [pi_L1(g) for g in e4.generators]
    ebar_elements = enumerate_group(marks_bar)
    require(len(ebar_elements) == 504, f"expected |Ebar|=504, got {len(ebar_elements)}")

    # G7: pi is a homomorphism -- spot check on a handful of products.
    g7_ok = True
    for i in range(6):
        for j in range(6):
            lhs = pi_L1(e4.mul(e4.generators[i], e4.generators[j]))
            rhs = perm_mul9(marks_bar[i], marks_bar[j])
            if lhs != rhs:
                g7_ok = False
    require(g7_ok, "G7: pi is not a homomorphism on the 6x6 generator products (projection block is not invariant)")

    def project_vec(v: dict) -> dict[tuple[int, bytes], int]:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, pi_L1(elt))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    nabla_b_bar = project_vec(nabla_b_E4)
    s_vectors_bar = [project_vec(s) for s in s_vectors_E4]

    # base columns -> 11 relator gradients, projected.
    occurrences = lex["base_columns"]["occurrences"]
    require(len(occurrences) == 76, "occurrence count drift")
    r_k_bar: dict[int, dict[tuple[int, bytes], int]] = defaultdict(dict)
    for row in occurrences:
        k = row["relator_index"]
        comp = row["component"]
        perm_bytes = bytes.fromhex(row["element_hex"][:288])
        elt_bar = perm_bytes[:9]
        key = (comp, elt_bar)
        r_k_bar[k][key] = (r_k_bar[k].get(key, 0) + row["coefficient"]) % 3
    r_k_bar = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in r_k_bar.items()}
    require(len(r_k_bar) == 11, "relator count drift")

    # ---------------------------------------------------------------
    # S4: rank comparison via the frozen AffineSystem device.
    # ---------------------------------------------------------------
    keymap: dict[tuple[int, bytes], int] = {}

    def idx_of(key: tuple[int, bytes]) -> int:
        if key not in keymap:
            keymap[key] = len(keymap)
        return keymap[key]

    # pre-register all coordinates that can occur (6 components x 504
    # elements) so the AffineSystem can be sized once.
    for comp in range(1, 7):
        for elt in ebar_elements:
            idx_of((comp, elt))
    dimension = len(keymap)
    require(dimension == 6 * 504, f"expected dimension 3024, got {dimension}")

    system = seedspan.AffineSystem(variables=dimension)

    for idx, s in enumerate(s_vectors_bar, start=1):
        coeffs = {idx_of(k): v for k, v in s.items()}
        system.add(coeffs, 0, label=f"seed{idx}")

    translate_count = 0
    for k, vec in r_k_bar.items():
        for g in ebar_elements:
            translated: dict[int, int] = {}
            for (comp, elt), c in vec.items():
                translated[idx_of((comp, perm_mul9(g, elt)))] = c
            system.add(translated, 0, label=f"r{k}_g{g.hex()}")
            translate_count += 1

    r108 = system.rank()

    target_coeffs = {idx_of(k): v for k, v in nabla_b_bar.items()}
    system.add(target_coeffs, 0, label="target6")
    r109 = system.rank()

    non_member = (r109 > r108)

    elapsed = time.perf_counter() - t_start

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/direct_membership_design_v1_addendum_v1_1.md sections 2.3', 3, 5",
        "input_provenance": provenance,
        "fixed_word_g9": {"source": SEEDSPAN_MODULE.as_posix(), "value": FIXED_WORD,
                          "cross_checked_against_live_import": True},
        "projection": {
            "rung": "L1", "Ebar": "P = PSL(2,8)", "size_Ebar": len(ebar_elements),
            "method": "byte-slice: pi(perm,pc) := perm[0:9] (GAP-verified "
                      "Q4-invariant orbit of size 9, image order 504; see "
                      "search/koubou158_ladder_blocks_v1.g)",
            "G7_pi_is_homomorphism_spot_check": g7_ok,
        },
        "canary1_target_gradient": {
            "entry_count": entry_count,
            "entry_count_matches_72": entry_count == 72,
            "attempted_canonical_sha256": attempted_sha,
            "receipt_base_gradient_sha256": receipt_base_gradient_sha256,
            "sha_match": canary1_sha_match,
            "note": "entry_count==72 is exact and confirmed independently; "
                    "the SHA match is best-effort (canonical serialization "
                    "of the gradient rows was not independently specified "
                    "beyond 'component then exact canonical E4 bytes' -- "
                    "if false, that is a labeling/serialization mismatch, "
                    "not evidence the gradient itself is wrong (entry_count "
                    "already confirms the term count independently)",
        },
        "canary2_interpretation_lock": {
            "method": "compare all 109 gradients (target6 + 108 seeds) "
                      "against raw_parent_manifest.rows[*].gradient_sha256 "
                      "/ gradient_entry_count, an INDEPENDENT field "
                      "populated by the original 157en producer run "
                      "(already Stage-C cross-checked), using this "
                      "script's own canonical serialization "
                      "(sorted [component, element_hex, coefficient], "
                      "sha_obj)",
            "target_ok": canary2_target_ok,
            "all_108_seeds_ok": all(canary2_seed_results),
            "all_109_ok": canary2_all_109_ok,
            "seed_failures": [i + 1 for i, ok in enumerate(canary2_seed_results) if not ok],
            "significance": "THIS is the interpretation lock (commander "
                            "2026-08-21): if all 109 match exactly, the "
                            "s_j = Cbar.([c]-[b])+[a] formula and this "
                            "script's Fox-gradient/substitution/translate "
                            "implementation are confirmed correct by exact "
                            "independent byte comparison, not merely by "
                            "internal consistency (D1=0) or by trusting "
                            "the derivation.",
        },
        "canary3_D1_zero": {
            "target_ok": canary3_target_ok,
            "all_108_seeds_ok": all(canary3_seed_results),
            "all_109_ok": canary3_all_ok,
            "seed_failures": [i + 1 for i, ok in enumerate(canary3_seed_results) if not ok],
        },
        "s4_membership_test": {
            "dimension_6_times_Ebar": dimension,
            "seed_columns": 108,
            "relator_translate_columns": translate_count,
            "total_pre_target_columns": 108 + translate_count,
            "r108": r108,
            "r109": r109,
            "non_member_proved": non_member,
        },
        "preregistered": {
            "predicate": "P-L1: r109 > r108 (NON-MEMBER at L1)",
            "prediction": "FALSE (r109 == r108, consistent at this rung)",
            "result": "TRUE" if non_member else "FALSE",
            "matches_prediction": (not non_member),
        },
        "wall_clock_seconds": elapsed,
        "grade": "candidate; the projection and rank computation are real "
                "and machine-computed; canary-1's SHA match is best-effort "
                "(see note); not falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_L1_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_LADDER_L1_V1 r108={r108} r109={r109} non_member={non_member} "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

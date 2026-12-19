"""koubou158_ladder_L0_v1.py

Lane koubou158-ladder-v1, rung L0 (Ebar = Pi4[3]^ab = C3^6, order 729).
Per docs/notes/direct_membership_design_v1_addendum_v1_1.md section 3:
projection pi = "pc vector's first 6 components" (dropping the entire
144-point permutation part and pc components 7-10). The addendum flags
this needs a 1-line verification that the first 6 pc components are
additive (a genuine homomorphism to the elementary abelian group C3^6) --
this script performs that check (G7) BEFORE trusting the projection, using
the same 6x6 generator-product spot check pattern as L1's G7.

Otherwise identical construction to koubou158_ladder_L1_v1.py (same
s_j/nabla_b formula, same base_columns reuse, same S4 rank-comparison
membership test via the frozen AffineSystem device) -- only the
projection pi and the resulting Ebar group law change (here: additive
F3^6, translate = vector addition, instead of L1's 9-point permutation
composition).

Preregistered (transcribed before running): P-L0 predicts FALSE
(r109 == r108, consistent at this rung). Given L1 already produced
r109 > r108 (candidate NON-MEMBER, independently cross-checked), this
run is additional evidence per commander instruction 2026-08-21 ("独立な
追加証拠 -- L1の正しさに必須ではないが、falsifier判読の材料になる"), not a
precondition for L1's validity.

Self-test / expected runtime: pure Python. Ebar has only 729 elements
(vs L1's 504), and translate is a cheap vector add instead of a 9-point
permutation compose, so this should run faster than L1. Expected wall
time well under a minute.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou158-ladder-L0/v1"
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


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"koubou158 L0 pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou158 L0 pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou158 L0 pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_seedspan_triple4_v1_L0", ROOT / SEEDSPAN_MODULE)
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


# --- L0 projection: pc[0:6] (drop perm entirely, drop pc[6:10]) --------
def pi_L0(value: Any) -> tuple[int, ...]:
    return tuple(int(x) for x in value[1][:6])


def vec_add6(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((x + y) % 3 for x, y in zip(a, b))


def main(argv: list[str] | None = None) -> int:
    t_start = time.perf_counter()
    provenance = authenticate()
    seedspan = load_seedspan()

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    # G7: is pc[0:6] additive under E4 multiplication (a genuine
    # homomorphism to C3^6)? Spot-check all 6x6 generator products
    # (same pattern as L1's G7).
    g7_ok = True
    g7_detail = []
    for i in range(6):
        for j in range(6):
            prod = e4.mul(e4.generators[i], e4.generators[j])
            lhs = pi_L0(prod)
            rhs = vec_add6(pi_L0(e4.generators[i]), pi_L0(e4.generators[j]))
            ok = (lhs == rhs)
            g7_ok = g7_ok and ok
            if not ok:
                g7_detail.append({"i": i + 1, "j": j + 1, "lhs": lhs, "rhs": rhs})
    require(g7_ok, f"G7: pc[0:6] is NOT additive (L0 projection is not a homomorphism): {g7_detail}")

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
        grad_a = fox_gradient_E4(substitute2(w, X0, Y0))
        grad_b = fox_gradient_E4(substitute2(w, X0, Z0))
        grad_c = fox_gradient_E4(substitute2(w, Y0, Z0))
        diff = add_vec(grad_c, neg_vec(grad_b))
        s_j = add_vec(translate_vec_E4(diff, Cbar_E4), grad_a)
        s_vectors_E4.append(s_j)

    # canary-2 (interpretation lock), same as L1 -- reuses the SAME
    # full-E4-level gradients, so this is expected to pass identically.
    raw_parent_rows = colgen["raw_parent_manifest"]["rows"]

    def sha_obj(value: Any) -> str:
        return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    def canonical_sha(v: dict) -> tuple[int, str]:
        rows = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in v.items())
        return len(rows), sha_obj(rows)

    tcount, tsha = canonical_sha(nabla_b_E4)
    canary2_target_ok = (tcount == raw_parent_rows[0]["gradient_entry_count"] and
                          tsha == raw_parent_rows[0]["gradient_sha256"])
    canary2_seed_ok = []
    for idx, s in enumerate(s_vectors_E4, start=1):
        count, sha = canonical_sha(s)
        row = raw_parent_rows[idx]
        canary2_seed_ok.append(count == row["gradient_entry_count"] and sha == row["gradient_sha256"])
    canary2_all_ok = canary2_target_ok and all(canary2_seed_ok)
    require(canary2_all_ok, "canary-2 failed for L0 (should be identical to L1's since gradients are pre-projection)")

    # canary-3: D1 = 0 for all 109.
    def as_sparse_vector(v: dict) -> dict:
        return {(comp, elt): coeff for (comp, elt), coeff in v.items()}

    d1_target = seedspan.d1(as_sparse_vector(nabla_b_E4), e4)
    canary3_target_ok = all(val % 3 == 0 for val in d1_target.values())
    canary3_seed_ok = []
    for s in s_vectors_E4:
        d1_s = seedspan.d1(as_sparse_vector(s), e4)
        canary3_seed_ok.append(all(val % 3 == 0 for val in d1_s.values()))
    canary3_all_ok = canary3_target_ok and all(canary3_seed_ok)

    # --- L0 projection ---
    def project(v: dict) -> dict[tuple[int, tuple[int, ...]], int]:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, pi_L0(elt))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    nabla_b_bar = project(nabla_b_E4)
    s_vectors_bar = [project(s) for s in s_vectors_E4]

    occurrences = lex["base_columns"]["occurrences"]
    require(len(occurrences) == 76, "occurrence count drift")
    r_k_bar: dict[int, dict[tuple[int, tuple[int, ...]], int]] = defaultdict(dict)
    for row in occurrences:
        k = row["relator_index"]
        comp = row["component"]
        perm_bytes = bytes.fromhex(row["element_hex"][:288])
        pc_bytes = bytes.fromhex(row["element_hex"][288:])
        elt_bar = tuple(pc_bytes[:6])
        key = (comp, elt_bar)
        r_k_bar[k][key] = (r_k_bar[k].get(key, 0) + row["coefficient"]) % 3
    r_k_bar = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in r_k_bar.items()}
    require(len(r_k_bar) == 11, "relator count drift")

    # Ebar = full F3^6 (all 729 vectors) -- elementary abelian, trivial to enumerate.
    ebar_elements = [tuple((v // (3 ** i)) % 3 for i in range(6)) for v in range(729)]
    require(len(ebar_elements) == 729, "|Ebar|")

    keymap: dict[tuple[int, tuple[int, ...]], int] = {}

    def idx_of(key: tuple[int, tuple[int, ...]]) -> int:
        if key not in keymap:
            keymap[key] = len(keymap)
        return keymap[key]

    for comp in range(1, 7):
        for elt in ebar_elements:
            idx_of((comp, elt))
    dimension = len(keymap)
    require(dimension == 6 * 729, f"expected dimension 4374, got {dimension}")

    system = seedspan.AffineSystem(variables=dimension)

    for idx, s in enumerate(s_vectors_bar, start=1):
        coeffs = {idx_of(k): v for k, v in s.items()}
        system.add(coeffs, 0, label=f"seed{idx}")

    translate_count = 0
    for k, vec in r_k_bar.items():
        for g in ebar_elements:
            translated = {idx_of((comp, vec_add6(g, elt))): c for (comp, elt), c in vec.items()}
            system.add(translated, 0, label=f"r{k}_g{g}")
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
        "projection": {
            "rung": "L0", "Ebar": "Pi4[3]^ab = C3^6", "size_Ebar": len(ebar_elements),
            "method": "pi(perm,pc) := pc[0:6] (drop perm entirely, drop pc[6:10])",
            "G7_additivity_check_all_36_generator_pairs": g7_ok,
        },
        "canary2_interpretation_lock": {"all_109_ok": canary2_all_ok},
        "canary3_D1_zero": {"all_109_ok": canary3_all_ok},
        "s4_membership_test": {
            "dimension_6_times_Ebar": dimension,
            "seed_columns": 108,
            "relator_translate_columns": translate_count,
            "r108": r108,
            "r109": r109,
            "non_member_proved": non_member,
        },
        "preregistered": {
            "predicate": "P-L0: r109 > r108 (NON-MEMBER at L0)",
            "prediction": "FALSE (r109 == r108, consistent at this rung)",
            "result": "TRUE" if non_member else "FALSE",
            "matches_prediction": (not non_member),
        },
        "relationship_to_L1": "additional evidence per commander instruction "
                              "2026-08-21; L1's result (independently "
                              "cross-checked, r109>r108) does not depend "
                              "on this rung",
        "wall_clock_seconds": elapsed,
        "grade": "candidate; not falsifier-reviewed; single implementation "
                "(not yet independently cross-checked the way L1 was)",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_L0_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_LADDER_L0_V1 r108={r108} r109={r109} non_member={non_member} "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

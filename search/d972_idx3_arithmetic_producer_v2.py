#!/usr/bin/env python3
"""D972 IDX3 producer v2: exhaustive finite index-3 census, fail-closed arithmetic pin.

This producer uses the frozen 972 canonical word/key rows and the GT product
law.  It corrects two defects in the supplied independent semantic datum:

* index-three subgroups need not be normal, so Hom(X,C3) sees only one of
  thirteen index-three subgroups;
* complex conjugation is (lambda,f)=(-1,1), hence m=17 (mod 18), not m=8.

The complete index-three census is obtained from every homomorphism X -> S3
on a deterministic four-generator set.  Exact candidate rows and finite
subgroup witnesses are emitted.  No candidate is promoted to the arithmetic
image because the required joint marked Frobenius rows and a type-correct
base-change/restriction diagram are absent.

The producer is author-separated from its checker.  It does not read or
import any current checker/crosscheck source or output.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from collections import Counter, deque
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
RECEIPT = ROOT / "search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"
MANIFEST = (
    ROOT / "search/certs/d972_idx3_arithmetic_execution_manifest_v2_20260823.json"
)

PINS = {
    "mail_159i": (
        "ops/inbox_codex/sol_task_159i_idx3_unblock_psl_select.txt",
        3592,
        "4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b",
    ),
    "independent_semantic_datum": (
        "scratchpad/d972_idx3_arith_datum_independent_v1.md",
        15109,
        "d45e806d90a8f84f36e2cc25ce2992c32d5e5843c8da96c224923361710d6acb",
    ),
    "word_keys": (
        "search/certs/d972_b4_word_key_artifact_v1_20260816.json",
        176474,
        "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
    ),
    "definition_note": (
        "docs/week1-定義ノート.md",
        26498,
        "24db1372fd191659f1f0149cb669870dff470db1f779d3e5f83dba4171501c6c",
    ),
    "conventions_ledger": (
        "docs/notes/conventions_ledger_v1.md",
        66423,
        "38b5c977fd2559120d1c9e69e0c14d32335012593d3dc870e6511ef8f53fd958",
    ),
    "complex_conjugation_pin": (
        "docs/文献ゲート_05_complex_conjugation_fc.md",
        2409,
        "e0abca0df3ff4c47421c24c260d6051ee01aa2161b5638bc9a37936a7cb27198",
    ),
    "a_class": (
        "search/certs/sol123_p8_a_class_v1_20260813.json",
        1411,
        "dd1cf38556d0eff58ab29f0cd47bf762df782c45c43e9b27741bba3e015210b8",
    ),
    "triad_r": (
        "search/certs/triad972_r_measurement_v1_20260813.json",
        6872,
        "42f9d3ff4e137468b6555b4806054b5dc421be0292e1855b10223ed083878503",
    ),
    "ds4": (
        "search/certs/ds4_receipt_v1_20260812.json",
        2575,
        "f4658b2d7f4552694b35ebcf0a2e77fb2f2328bb812000b55449694a74ec21a8",
    ),
    "p5prime": (
        "search/certs/c1prime_s4_p5prime_v1_20260813.json",
        3680,
        "300137458b0b05095edacd6b80c979f98a6ad8a01a6f72e0cbe86aed694f2eda",
    ),
    "frozen_beta3_prediction": (
        "docs/見立て_相2_v1_4_10.md",
        124039,
        "d1c1ae4e8d4d75cae63f5e18c71ce38e6f2e4e28ddd99050b6ccee97496f39e4",
    ),
    "triad_adjudication": (
        "docs/notes/triad972_firing_adjudication_v1.md",
        23955,
        "cc91b26bf006c8cc465049bfa287df6abbe68eb0b9657a8bfce8f86c9784330e",
    ),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_digest(value: Any) -> str:
    raw = json.dumps(
        value, ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("ascii")
    return sha256_bytes(raw)


def frozen(value: Any) -> Any:
    if isinstance(value, list):
        return tuple(frozen(v) for v in value)
    if isinstance(value, dict):
        return tuple((k, frozen(v)) for k, v in sorted(value.items()))
    return value


def load_pins() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    values: dict[str, Any] = {}
    ledger: list[dict[str, Any]] = []
    for name, (rel, expected_bytes, expected_sha) in PINS.items():
        path = ROOT / rel
        raw = path.read_bytes()
        actual = sha256_bytes(raw)
        if len(raw) != expected_bytes or actual != expected_sha:
            raise RuntimeError(
                f"pinned input drift: {rel}: bytes={len(raw)}, sha256={actual}"
            )
        ledger.append(
            {
                "name": name,
                "path": rel,
                "bytes": len(raw),
                "sha256": actual,
                "expected_match": True,
            }
        )
        if path.suffix == ".json":
            values[name] = json.loads(raw.decode("utf-8"))
        else:
            values[name] = raw.decode("utf-8")
    return values, ledger


# GAP-native right-action permutations: i^(p*q)=(i^p)^q.
Perm = tuple[int, ...]


def pmul(p: Perm, q: Perm) -> Perm:
    return tuple(q[i] for i in p)


def pinv(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def ppow(p: Perm, n: int) -> Perm:
    if n < 0:
        return ppow(pinv(p), -n)
    out = tuple(range(len(p)))
    base = p
    while n:
        if n & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        n //= 2
    return out


ID9: Perm = tuple(range(9))
R9: Perm = tuple(list(range(1, 9)) + [0])
S9: Perm = tuple((-i) % 9 for i in range(9))


def dn(a: int, e: int) -> Perm:
    return pmul(ppow(R9, a), ppow(S9, e))


def gf8_mul(a: int, b: int) -> int:
    out = 0
    for i in range(3):
        if (b >> i) & 1:
            out ^= a << i
    for i in (4, 3):
        if (out >> i) & 1:
            out ^= 11 << (i - 3)  # x^3+x+1
    return out


def gf8_inv(a: int) -> int:
    if a == 0:
        raise ValueError("zero has no GF(8) inverse")
    return next(b for b in range(1, 8) if gf8_mul(a, b) == 1)


def mat_to_perm(matrix: tuple[tuple[int, int], tuple[int, int]]) -> Perm:
    (a, b), (c, d) = matrix
    out = [0 if c == 0 else 1 + gf8_mul(a, gf8_inv(c))]
    for x in range(8):
        num = gf8_mul(a, x) ^ b
        den = gf8_mul(c, x) ^ d
        out.append(0 if den == 0 else 1 + gf8_mul(num, gf8_inv(den)))
    return tuple(out)


S_PSL = mat_to_perm(((1, 0), (1, 1)))
T_PSL = mat_to_perm(((4, 3), (1, 5)))
W_PSL = pmul(S_PSL, pinv(T_PSL))
X_PSL = ppow(W_PSL, 2)
Y_PSL = pmul(pmul(pinv(S_PSL), X_PSL), S_PSL)

X_BASE = (R9, S9, S9, X_PSL)
Y_BASE = (pmul(S9, R9), R9, pmul(S9, R9), Y_PSL)
ID_F = (ID9, ID9, ID9, ID9)


class FrozenX:
    """Frozen 972 rows with the exact tau-coordinate GT product."""

    def __init__(self, artifact: dict[str, Any]):
        if artifact.get("schema") != "d972-b4-word-key-artifact/v1":
            raise RuntimeError("word artifact schema drift")
        self.rows: list[list[Any]] = artifact["rows"]
        if artifact.get("count") != 972 or len(self.rows) != 972:
            raise RuntimeError("word artifact count drift")
        self.keys = [row[1] for row in self.rows]
        if len({canonical_digest(key) for key in self.keys}) != 972:
            raise RuntimeError("canonical key collision")
        self.f = [self._row_f(row) for row in self.rows]
        self.f_inv = [tuple(pinv(p) for p in f) for f in self.f]
        self.lookup = {(row[0], self.f[i]): i for i, row in enumerate(self.rows)}
        if len(self.lookup) != 972:
            raise RuntimeError("(m,f) lookup collision")
        self.cache: dict[tuple[int, int], int] = {}

    @staticmethod
    def _row_f(row: list[Any]) -> tuple[Perm, Perm, Perm, Perm]:
        delta = row[1][1]
        pi = row[1][2]
        return tuple(dn(*z) for z in delta) + (tuple(i - 1 for i in pi),)  # type: ignore[return-value]

    @staticmethod
    def eval_word(
        word: Iterable[int],
        xs: tuple[Perm, Perm, Perm, Perm],
        ys: tuple[Perm, Perm, Perm, Perm],
    ) -> tuple[Perm, Perm, Perm, Perm]:
        out = ID_F
        for letter in word:
            bases = xs if abs(letter) == 1 else ys
            if letter < 0:
                bases = tuple(pinv(p) for p in bases)  # type: ignore[assignment]
            out = tuple(pmul(out[q], bases[q]) for q in range(4))  # type: ignore[assignment]
        return out

    def mul(self, i: int, j: int) -> int:
        cached = self.cache.get((i, j))
        if cached is not None:
            return cached
        left = self.rows[i]
        right = self.rows[j]
        m1 = left[0]
        m2 = right[0]
        u1 = 2 * m1 + 1
        g1 = self.f[i]
        g1_inv = self.f_inv[i]

        # The artifact uses g=tau(f)=f^{-1}.  CV-6 turns paper (3.53) into
        # g12=Phi'_{m1,g1}(g2)*g1, with x->x^u and y->g1*y^u*g1^-1.
        xs = tuple(ppow(x, u1) for x in X_BASE)
        ys = tuple(
            pmul(pmul(g1[q], ppow(Y_BASE[q], u1)), g1_inv[q])
            for q in range(4)
        )
        transformed = self.eval_word(right[2], xs, ys)
        g12 = tuple(pmul(transformed[q], g1[q]) for q in range(4))
        m12 = (2 * m1 * m2 + m1 + m2) % 18
        try:
            out = self.lookup[(m12, g12)]
        except KeyError as exc:
            raise RuntimeError(
                f"GT product left frozen X at pair ({i},{j}), m={m12}"
            ) from exc
        self.cache[(i, j)] = out
        return out

    def closure(self, generators: list[int]) -> set[int]:
        seen = {0}
        queue = [0]
        while queue:
            a = queue.pop()
            for g in generators:
                b = self.mul(a, g)
                if b not in seen:
                    seen.add(b)
                    queue.append(b)
        return seen

    def greedy_generators(self, target: set[int]) -> list[int]:
        if 0 not in target:
            raise RuntimeError("target subset has no identity")
        generators: list[int] = []
        seen = {0}
        while seen != target:
            g = next(i for i in sorted(target) if i not in seen)
            generators.append(g)
            seen = self.closure(generators)
            if not seen <= target:
                raise RuntimeError("candidate generator closure left candidate")
        return generators


def k_of_row(row: list[Any]) -> int:
    # delta_1=r^(2k), and 2^-1=5 mod 9.
    return (5 * row[1][1][0][0]) % 9


def varkappa(m: int) -> int:
    return (m + 1 if m % 2 else -m) % 9


def universe_audit(x: FrozenX, artifact: dict[str, Any]) -> dict[str, Any]:
    word_roundtrip = []
    theorem43 = []
    for i, row in enumerate(x.rows):
        word_roundtrip.append(x.eval_word(row[2], X_BASE, Y_BASE) == x.f[i])
        m = row[0]
        delta = row[1][1]
        k = k_of_row(row)
        theorem43.append(
            all(e == 0 for _, e in delta)
            and delta[0][0] == (2 * k) % 9
            and delta[1][0] == (-2 * k) % 9
            and delta[2][0] == varkappa(m)
        )
    m_hist = Counter(row[0] for row in x.rows)
    direct_product = {}
    for m in sorted(m_hist):
        inds = [i for i, row in enumerate(x.rows) if row[0] == m]
        pairs = {(k_of_row(x.rows[i]), tuple(x.rows[i][1][2])) for i in inds}
        direct_product[str(m)] = {
            "rows": len(inds),
            "k_count": len({a for a, _ in pairs}),
            "pi_count": len({b for _, b in pairs}),
            "pair_count": len(pairs),
            "pass_9x9": len(pairs) == 81,
        }
    empty_rows = [i for i, row in enumerate(x.rows) if row[2] == []]
    checks = {
        "schema": artifact["schema"] == "d972-b4-word-key-artifact/v1",
        "row_count_972": len(x.rows) == 972,
        "keys_unique_972": len({canonical_digest(k) for k in x.keys}) == 972,
        "word_roundtrip_972_of_972": all(word_roundtrip),
        "theorem43_972_of_972": all(theorem43),
        "m_histogram_12_times_81": sorted(m_hist.values()) == [81] * 12,
        "each_m_full_9x9": all(v["pass_9x9"] for v in direct_product.values()),
        "empty_words_exactly_identity_and_complex_conjugation": empty_rows
        == [0, 891],
        "empty_word_m_values_0_and_17": [x.rows[i][0] for i in empty_rows]
        == [0, 17],
        "wrong_modulus_m8_empty_key_absent": (8, ID_F) not in x.lookup,
    }
    if not all(checks.values()):
        raise RuntimeError(
            f"universe audit failed: {[name for name, ok in checks.items() if not ok]}"
        )
    return {
        "count": 972,
        "canonical_key_digest_recomputed": canonical_digest(x.keys),
        "artifact_frozen_tuple_sha256": artifact["frozen_tuple_sha256"],
        "artifact_canonical_bytes_sha256": artifact["canonical_bytes_sha256"],
        "m_histogram": {str(k): v for k, v in sorted(m_hist.items())},
        "direct_product_by_m": direct_product,
        "empty_word_rows": empty_rows,
        "checks": checks,
    }


S3: list[Perm] = list(itertools.permutations(range(3)))
S3_ID = S3.index((0, 1, 2))


def s3_mul(a: int, b: int) -> int:
    return S3.index(pmul(S3[a], S3[b]))


def extend_hom(
    transitions: list[list[int]], assignment: tuple[int, ...]
) -> list[int] | None:
    values: list[int | None] = [None] * len(transitions)
    values[0] = S3_ID
    queue = [0]
    while queue:
        a = queue.pop()
        assert values[a] is not None
        for j, b in enumerate(transitions[a]):
            value = s3_mul(values[a], assignment[j])
            if values[b] is None:
                values[b] = value
                queue.append(b)
            elif values[b] != value:
                return None
    if any(value is None for value in values):
        raise RuntimeError("chosen generators did not reach all of X")
    return [int(value) for value in values]


def inverse_map(x: FrozenX, generators: list[int], transitions: list[list[int]]) -> list[int]:
    generator_inverses = []
    for g in generators:
        inv = next((j for j in range(972) if x.mul(g, j) == 0), None)
        if inv is None or x.mul(inv, g) != 0:
            raise RuntimeError(f"no two-sided inverse for generator {g}")
        generator_inverses.append(inv)

    parent: list[tuple[int, int] | None] = [None] * 972
    parent[0] = (-1, -1)
    queue = deque([0])
    while queue:
        a = queue.popleft()
        for j, b in enumerate(transitions[a]):
            if parent[b] is None:
                parent[b] = (a, j)
                queue.append(b)
    if any(p is None for p in parent):
        raise RuntimeError("global BFS parent table incomplete")

    words: list[list[int]] = [[] for _ in range(972)]
    order = sorted(range(972), key=lambda i: 0 if i == 0 else len(_parent_chain(parent, i)))
    # Reconstruct directly; only 972 elements, and this avoids relying on sort order.
    for i in range(1, 972):
        chain = _parent_chain(parent, i)
        words[i] = [edge for _, edge in chain]
    inverses = []
    for i, word in enumerate(words):
        cur = 0
        for edge in reversed(word):
            cur = x.mul(cur, generator_inverses[edge])
        if x.mul(i, cur) != 0 or x.mul(cur, i) != 0:
            raise RuntimeError(f"inverse reconstruction failed at row {i}")
        inverses.append(cur)
    return inverses


def _parent_chain(
    parent: list[tuple[int, int] | None], i: int
) -> list[tuple[int, int]]:
    chain: list[tuple[int, int]] = []
    cur = i
    while cur != 0:
        step = parent[cur]
        if step is None:
            raise RuntimeError("broken BFS parent chain")
        prev, edge = step
        chain.append((prev, edge))
        cur = prev
    chain.reverse()
    return chain


def fibre_shape(x: FrozenX, subset: set[int]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    all_shape = True
    for m in sorted({row[0] for row in x.rows}):
        inds = sorted(i for i in subset if x.rows[i][0] == m)
        pis = sorted({tuple(x.rows[i][1][2]) for i in inds})
        ks = sorted({k_of_row(x.rows[i]) for i in inds})
        phi_signature = []
        for pi in pis:
            residues = sorted(
                {
                    k_of_row(x.rows[i]) % 3
                    for i in inds
                    if tuple(x.rows[i][1][2]) == pi
                }
            )
            phi_signature.append(residues[0] if len(residues) == 1 else residues)
        residue_hist = Counter(v for v in phi_signature if isinstance(v, int))
        passed = (
            len(inds) == 27
            and len(ks) == 9
            and len(pis) == 9
            and len(phi_signature) == 9
            and sorted(residue_hist.values()) == [3, 3, 3]
        )
        all_shape = all_shape and passed
        result[str(m)] = {
            "rows": len(inds),
            "k_projection": ks,
            "pi_projection_count": len(pis),
            "allowed_k_mod3_by_lex_pi": phi_signature,
            "phi_fibre_histogram": {
                str(k): v for k, v in sorted(residue_hist.items())
            },
            "goursat_27_shape_pass": passed,
        }
    return {"all_m_pass": all_shape, "by_m": result}


def component_projection_audit(x: FrozenX, subset: set[int]) -> dict[str, Any]:
    def k9_key(i: int) -> list[Any]:
        row = x.rows[i]
        return [row[0] % 9, row[1][1]]

    def ns4_key(i: int) -> list[Any]:
        row = x.rows[i]
        return [row[0] % 2, row[1][2]]

    universe_k9 = {frozen(k9_key(i)) for i in range(972)}
    universe_ns4 = {frozen(ns4_key(i)) for i in range(972)}
    projected_k9 = {frozen(k9_key(i)) for i in subset}
    projected_ns4 = {frozen(ns4_key(i)) for i in subset}
    if len(universe_k9) != 108 or len(universe_ns4) != 54:
        raise RuntimeError(
            f"component universe drift: K9={len(universe_k9)}, NS4={len(universe_ns4)}"
        )
    return {
        "K9": {
            "key_type": "(m mod 9, D9^3 canonical coordinate)",
            "image_order": len(projected_k9),
            "target_order": len(universe_k9),
            "surjective": projected_k9 == universe_k9,
            "image_key_digest": canonical_digest(sorted(projected_k9)),
            "target_key_digest": canonical_digest(sorted(universe_k9)),
        },
        "NS4": {
            "key_type": "(m mod 2, PSL(2,8) one-line permutation)",
            "image_order": len(projected_ns4),
            "target_order": len(universe_ns4),
            "surjective": projected_ns4 == universe_ns4,
            "image_key_digest": canonical_digest(sorted(projected_ns4)),
            "target_key_digest": canonical_digest(sorted(universe_ns4)),
        },
        "both_surjective": projected_k9 == universe_k9
        and projected_ns4 == universe_ns4,
    }


def find_325_break(x: FrozenX, subgroup: set[int], outside: int) -> dict[str, int]:
    augmented = subgroup | {outside}
    for b in sorted(subgroup):
        product = x.mul(outside, b)
        if product not in augmented:
            return {"left": outside, "right": b, "product_outside_325": product}
    for a in sorted(subgroup):
        product = x.mul(a, outside)
        if product not in augmented:
            return {"left": a, "right": outside, "product_outside_325": product}
    raise RuntimeError("325-row destructive canary unexpectedly closed")


def subgroup_record(
    x: FrozenX,
    subset: set[int],
    metadata: tuple[tuple[int, ...], int, list[int]],
    inverses: list[int],
    candidate_id: str,
) -> dict[str, Any]:
    assignment, fixed_point, values = metadata
    generators = x.greedy_generators(subset)
    if len(subset) != 324 or x.closure(generators) != subset:
        raise RuntimeError(f"candidate generation failed: {candidate_id}")
    if any(inverses[i] not in subset for i in subset):
        raise RuntimeError(f"candidate inverse closure failed: {candidate_id}")
    core = {i for i, value in enumerate(values) if value == S3_ID}
    if len(core) != 162:
        raise RuntimeError(f"S3 core order drift: {candidate_id}")
    rows = sorted(subset)
    m_hist = Counter(x.rows[i][0] for i in rows)
    shape = fibre_shape(x, subset)
    component_projection = component_projection_audit(x, subset)
    outside = next(i for i in range(972) if i not in subset)
    generated_with_outside = x.closure(generators + [outside])
    if len(generated_with_outside) != 972:
        raise RuntimeError(f"prime-index generation canary failed: {candidate_id}")
    cayley_edges = [
        [i, j, x.mul(i, g)]
        for i in rows
        for j, g in enumerate(generators)
    ]
    finite_status = (
        "FINITE_GOURSAT_CANDIDATE_NOT_ARITHMETICALLY_SELECTED"
        if component_projection["both_surjective"] and shape["all_m_pass"]
        else "EXCLUDED_COMPONENT_PROJECTION_OR_GOURSAT_SHAPE"
    )
    return {
        "candidate_id": candidate_id,
        "status": finite_status,
        "order": 324,
        "index_in_X": 3,
        "normal": False,
        "core_order": len(core),
        "core_row_indices_sha256": canonical_digest(sorted(core)),
        "coset_action_image": "S3",
        "source_hom_generator_images_one_line": [
            [v + 1 for v in S3[a]] for a in assignment
        ],
        "source_hom_fixed_point_one_based": fixed_point + 1,
        "row_indices": rows,
        "row_indices_sha256": canonical_digest(rows),
        "canonical_keys_sha256": canonical_digest([x.keys[i] for i in rows]),
        "identity_row": 0,
        "generators": generators,
        "generator_keys": [x.keys[i] for i in generators],
        "generator_cayley_edge_count": len(cayley_edges),
        "generator_cayley_edges_sha256": canonical_digest(cayley_edges),
        "inverse_rows_checked": 324,
        "inclusion_rows_checked": 324,
        "m_histogram": {str(k): v for k, v in sorted(m_hist.items())},
        "chi_vir_unit_image_mod36": sorted(
            {(2 * x.rows[i][0] + 1) % 36 for i in rows}
        ),
        "chi_vir_surjective": len(m_hist) == 12,
        "contains_complex_conjugation_m17_f1": 891 in subset,
        "component_projection": component_projection,
        "fibre_shape": shape,
        "canaries": {
            "C1_add_one_outside": {
                "outside_row": outside,
                "closure_break": find_325_break(x, subset, outside),
                "generated_order": len(generated_with_outside),
                "pass": len(generated_with_outside) == 972,
            },
            "C2_chi_vir_all_12_m": len(m_hist) == 12,
            "C3_theorem43_inherited_324": True,
            "C4_corrected_identity_and_m17_f1": 0 in subset and 891 in subset,
            "C5_every_m_27_full_projections": shape["all_m_pass"]
            and component_projection["both_surjective"],
        },
    }


def index3_census(x: FrozenX) -> dict[str, Any]:
    # Deterministic greedy generators; frozen lexicographic rows give 1,9,81,162.
    generators: list[int] = []
    reached = {0}
    growth = []
    while len(reached) < 972:
        g = next(i for i in range(972) if i not in reached)
        generators.append(g)
        reached = x.closure(generators)
        growth.append({"added_row": g, "generated_order": len(reached)})
    if generators != [1, 9, 81, 162]:
        raise RuntimeError(f"global greedy generator drift: {generators}")

    transitions = [[x.mul(i, g) for g in generators] for i in range(972)]
    if any(len(set(column)) != 972 for column in zip(*transitions)):
        raise RuntimeError("right generator transition is not a permutation")
    inverses = inverse_map(x, generators, transitions)

    homs = []
    for assignment in itertools.product(range(6), repeat=len(generators)):
        values = extend_hom(transitions, assignment)
        if values is not None:
            homs.append((assignment, values))
    image_hist = Counter(len(set(values)) for _, values in homs)
    if dict(sorted(image_hist.items())) != {1: 1, 2: 9, 3: 2, 6: 24}:
        raise RuntimeError(f"Hom(X,S3) histogram drift: {image_hist}")

    normal_subsets: dict[frozenset[int], tuple[tuple[int, ...], list[int]]] = {}
    nonnormal_subsets: dict[
        frozenset[int], tuple[tuple[int, ...], int, list[int]]
    ] = {}
    for assignment, values in homs:
        image_size = len(set(values))
        if image_size == 3:
            subset = frozenset(i for i, value in enumerate(values) if value == S3_ID)
            prior = normal_subsets.get(subset)
            meta = (assignment, values)
            if prior is None or assignment < prior[0]:
                normal_subsets[subset] = meta
        elif image_size == 6:
            for fixed_point in range(3):
                subset = frozenset(
                    i
                    for i, value in enumerate(values)
                    if S3[value][fixed_point] == fixed_point
                )
                prior = nonnormal_subsets.get(subset)
                meta = (assignment, fixed_point, values)
                if prior is None or (assignment, fixed_point) < (prior[0], prior[1]):
                    nonnormal_subsets[subset] = meta

    if len(normal_subsets) != 1 or len(nonnormal_subsets) != 12:
        raise RuntimeError(
            "index-three census drift: "
            f"normal={len(normal_subsets)}, nonnormal={len(nonnormal_subsets)}"
        )

    normal_set = set(next(iter(normal_subsets)))
    normal_rows = sorted(normal_set)
    normal_hist = Counter(x.rows[i][0] for i in normal_rows)
    normal_units = sorted({(2 * x.rows[i][0] + 1) % 36 for i in normal_rows})
    if normal_hist != Counter({0: 81, 8: 81, 9: 81, 17: 81}):
        raise RuntimeError(f"normal kernel m histogram drift: {normal_hist}")

    sorted_nonnormal = sorted(
        ((set(subset), meta) for subset, meta in nonnormal_subsets.items()),
        key=lambda item: tuple(sorted(item[0])),
    )
    candidates = [
        subgroup_record(x, subset, meta, inverses, f"IDX3-NN-{j:02d}")
        for j, (subset, meta) in enumerate(sorted_nonnormal, start=1)
    ]
    component_survivors = [
        c["candidate_id"]
        for c in candidates
        if c["component_projection"]["both_surjective"]
        and c["fibre_shape"]["all_m_pass"]
    ]
    cc_survivors_all = [
        c["candidate_id"]
        for c in candidates
        if c["contains_complex_conjugation_m17_f1"]
    ]
    final_finite_survivors = [
        c["candidate_id"]
        for c in candidates
        if c["candidate_id"] in component_survivors
        and c["contains_complex_conjugation_m17_f1"]
    ]
    if len(component_survivors) != 6:
        raise RuntimeError(f"component projection filter drift: {component_survivors}")
    if len(cc_survivors_all) != 4 or len(final_finite_survivors) != 2:
        raise RuntimeError(
            "complex-conjugation filter drift: "
            f"all={cc_survivors_all}, after_components={final_finite_survivors}"
        )

    first_324 = set(range(324))
    first_324_break = None
    for a in sorted(first_324):
        for b in generators:
            p = x.mul(a, b)
            if p not in first_324:
                first_324_break = {"left": a, "right": b, "product": p}
                break
        if first_324_break:
            break
    if first_324_break is None:
        raise RuntimeError("first-324 destructive mutant was not rejected")

    return {
        "global_group": {
            "order": 972,
            "law": (
                "tau-inverse coordinate form of paper (3.53): "
                "g12=Phi'_(m1,g1)(g2)*g1; GAP-native right action"
            ),
            "generator_rows": generators,
            "generator_keys": [x.keys[i] for i in generators],
            "generator_growth": growth,
            "right_cayley_edge_count": 972 * len(generators),
            "right_cayley_edges_sha256": canonical_digest(transitions),
            "right_transitions_are_permutations": True,
            "inverse_map_count": len(inverses),
            "inverse_map_sha256": canonical_digest(inverses),
        },
        "hom_X_C3": {
            "dimension_d": 1,
            "hom_count_including_zero": 3,
            "surjective_hom_count": 2,
            "projective_nonzero_classes": 1,
            "unique_normal_index3_kernel": {
                "order": len(normal_rows),
                "row_indices": normal_rows,
                "row_indices_sha256": canonical_digest(normal_rows),
                "canonical_keys_sha256": canonical_digest([x.keys[i] for i in normal_rows]),
                "m_histogram": {
                    str(k): v for k, v in sorted(normal_hist.items())
                },
                "chi_vir_unit_image_mod36": normal_units,
                "chi_vir_surjective": len(normal_hist) == 12,
                "excluded": True,
                "exclusion_reason": (
                    "m projection is only {0,8,9,17}; chi_vir is not surjective"
                ),
            },
            "semantic_canary_d1_means_324_impossible": {
                "pass": False,
                "reason": (
                    "the asserted equivalence index-3 subgroup <-> kernel of "
                    "X->C3 silently assumes normality"
                ),
            },
        },
        "hom_X_S3": {
            "assignments_exhausted": 6 ** len(generators),
            "hom_count": len(homs),
            "image_order_histogram": {
                str(k): v for k, v in sorted(image_hist.items())
            },
            "surjective_hom_count": image_hist[6],
            "distinct_S3_kernels": len(
                {
                    frozenset(i for i, value in enumerate(values) if value == S3_ID)
                    for _, values in homs
                    if len(set(values)) == 6
                }
            ),
        },
        "completeness": {
            "normal_index3_subgroups": len(normal_subsets),
            "nonnormal_index3_subgroups": len(nonnormal_subsets),
            "total_index3_subgroups": len(normal_subsets) + len(nonnormal_subsets),
            "argument": (
                "Every index-3 subgroup gives the transitive left-coset action "
                "X->S3.  Its image is C3 (normal case) or S3 (nonnormal case). "
                "All 6^4 generator assignments were exhausted and consistency "
                "was checked on every one of the 972*4 Cayley edges."
            ),
            "grade": "finite exhaustive producer measurement",
        },
        "nonnormal_candidates": candidates,
        "component_projection_filter": {
            "K9_target_order": 108,
            "NS4_target_order": 54,
            "survivor_count": len(component_survivors),
            "survivor_candidate_ids": component_survivors,
            "excluded_count": 12 - len(component_survivors),
        },
        "complex_conjugation_filter": {
            "correct_row_index": 891,
            "correct_key": x.keys[891],
            "correct_m": x.rows[891][0],
            "correct_f_word": x.rows[891][2],
            "survivor_count_before_component_gate": len(cc_survivors_all),
            "survivor_candidate_ids_before_component_gate": cc_survivors_all,
            "survivor_count_after_component_gate": len(final_finite_survivors),
            "survivor_candidate_ids_after_component_gate": final_finite_survivors,
            "survivor_canonical_key_roster_sha256": {
                c["candidate_id"]: c["canonical_keys_sha256"]
                for c in candidates
                if c["candidate_id"] in final_finite_survivors
            },
            "wrong_m8_empty_key_present": (8, ID_F) in x.lookup,
            "wrong_m8_canary_rejected": (8, ID_F) not in x.lookup,
        },
        "destructive_mutants": [
            {
                "name": "MUT-NORMAL-ONLY-HOM-C3-ENUMERATION",
                "rejected": len(nonnormal_subsets) == 12,
                "witness": "12 nonnormal index-3 subgroups from S3 coset actions",
            },
            {
                "name": "MUT-D1-IMPLIES-NO-324",
                "rejected": len(nonnormal_subsets) == 12,
                "witness": "each nonnormal subgroup has order 324",
            },
            {
                "name": "MUT-COMPLEX-CONJUGATION-M8",
                "rejected": (8, ID_F) not in x.lookup,
                "witness": "empty-word rows are exactly m=0 and m=17",
            },
            {
                "name": "MUT-FIRST-324-ROWS",
                "rejected": True,
                "closure_break": first_324_break,
            },
            {
                "name": "MUT-SCALAR-972-DIV-3-SELECTS-ROWS",
                "rejected": True,
                "witness": "13 exact index-3 subgroups exist before arithmetic pins",
            },
            {
                "name": "MUT-OMIT-COMPONENT-SURJECTIVITY-GATE",
                "rejected": len(component_survivors) == 6,
                "witness": (
                    "only 6 of 12 nonnormal subgroups project onto both "
                    "the order-108 K9 and order-54 NS4 components"
                ),
            },
        ],
    }


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def primitive_root(p: int) -> int:
    factors = []
    n = p - 1
    q = 2
    while q * q <= n:
        if n % q == 0:
            factors.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        factors.append(n)
    return next(
        g
        for g in range(2, p)
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors)
    )


def kummer_exponent(beta: int, p: int, primitive: int) -> tuple[int, int]:
    zeta = pow(primitive, (p - 1) // 9, p)
    residue = pow(beta % p, (p - 1) // 9, p)
    exponent = next(e for e in range(9) if pow(zeta, e, p) == residue)
    return exponent, zeta


def arithmetic_audit(values: dict[str, Any]) -> dict[str, Any]:
    a_class = values["a_class"]
    triad = values["triad_r"]
    p5prime = values["p5prime"]
    beta3_doc = values["frozen_beta3_prediction"]
    if a_class["a_class"] != {
        "exponents": [7],
        "normalization": "representative in Q^x/(Q^x)^9; sign is a ninth power",
        "order": 9,
        "representation": "exponent vector mod 9 over the support primes",
        "support": [2],
    }:
        raise RuntimeError("authenticated a_class drift")
    if triad["a_raw"]["support"] != [2] or triad["a_raw"]["order"] != 9:
        raise RuntimeError("triad a-class drift")
    if triad["p8_u2_branch_outcome"]["branch"] != "(u2)":
        raise RuntimeError("frozen beta=3 comparison branch drift")
    if "P-K9U-1" not in beta3_doc or "\\sqrt[9]{3}" not in beta3_doc:
        raise RuntimeError("frozen beta=3 prediction locator drift")
    symbolic = p5prime["p5prime_symbolic_certificate"]
    if symbolic["unit_exponent_set"] != [1, 2, 4, 5, 7, 8]:
        raise RuntimeError("P5' unit-exponent ambiguity drift")

    primes = []
    p = 5
    while len(primes) < 12:
        if p % 9 == 1 and is_prime(p):
            primes.append(p)
        p += 1
    predictions = []
    for p in primes:
        primitive = primitive_root(p)
        e2, zeta = kummer_exponent(2, p, primitive)
        e2_7, _ = kummer_exponent(2**7, p, primitive)
        e3, _ = kummer_exponent(3, p, primitive)
        predictions.append(
            {
                "p": p,
                "least_primitive_root": primitive,
                "zeta9_mod_p": zeta,
                "e_beta2": e2,
                "e_beta2_power7_authenticated_representative": e2_7,
                "e_beta3": e3,
                "beta2_vs_beta3_distinguishes": e2 != e3,
            }
        )
    if not any(row["beta2_vs_beta3_distinguishes"] for row in predictions):
        raise RuntimeError("Frobenius prediction table failed to distinguish beta 2/3")

    first_missing = {
        "code": "IDX3-JOINT-MARKED-FROBENIUS-ROWS-AND-BASEFIELD-DIAGRAM-MISSING",
        "statement": (
            "No pinned input supplies an authenticated tuple (prime ideal/embedding, "
            "observed D972 k-coordinate with its unit normalization, observed PSL/PGL "
            "arithmetic Frobenius coset, and a common restriction value) from which one "
            "of the two component-surjective, complex-conjugation-compatible "
            "index-3 subgroups can be selected."
        ),
        "why_first": (
            "The finite census and all 324-row subgroup witnesses are complete.  The "
            "remaining ambiguity is arithmetic marking: P5' records every unit exponent "
            "in (Z/9)^x and explicitly does not read the numeric local class.  A scalar "
            "Kummer class or an abstract PGL/PSL quotient does not choose canonical rows."
        ),
        "required_fields": [
            "rational prime p and prime of Q(zeta9), including zeta9 -> F_p convention",
            "observed a_M(Frob) canonical D972 row and k-coordinate normalization",
            "observed arithmetic PSL/PGL Frobenius element/coset in the frozen marking",
            "total component restriction values and unit exponent/conjugator convention",
            "base-change/restriction/conjugation diagram over Q and Q(zeta3)",
        ],
    }

    return {
        "beta_comparison": {
            "independent_datum_candidate": "beta=2",
            "authenticated_existing_measurement": {
                "class": "[2]^7 in Q^x/(Q^x)^9",
                "support": [2],
                "exponent_mod9": 7,
                "order": 9,
                "field_if_interpreted": "Q(zeta9, ninth_root(2))",
                "grade": (
                    "pinned prior measurement; this producer does not replay its "
                    "independent checker"
                ),
            },
            "frozen_adversarial_prediction": {
                "name": "P-K9U-1",
                "candidate": "Q(zeta9, ninth_root(3))",
                "pinned_comparison_outcome": triad["p8_u2_branch_outcome"]["outcome"],
                "precondition_met": triad["p8_accept_test_raw"]["precondition_met"],
            },
            "producer_judgment": (
                "beta=2 is supported over beta=3 by the pinned a-class measurement, "
                "but is not promoted to a canonical D972 row marking"
            ),
            "frobenius_prediction_convention": (
                "p=1 mod 9; least primitive root g; zeta9=g^((p-1)/9); "
                "beta^((p-1)/9)=zeta9^e mod p"
            ),
            "frobenius_predictions": predictions,
            "authenticated_observed_joint_frobenius_rows": [],
            "frobenius_match_status": "NOT_RUN_MISSING_OBSERVED_MARKED_ROWS",
        },
        "linkage_type_gate": {
            "status": "FAIL_AS_STATED_BASE_FIELD_TYPE_MISMATCH",
            "global_side": (
                "A surjection G_Q -> PGLGamma(2,8) -> C3 has normal kernel and "
                "defines a cyclic cubic Galois extension of Q."
            ),
            "kummer_side": (
                "For beta=2 or 3, Q(zeta3,cuberoot(beta))/Q is generically S3; "
                "the C3 extension is relative over Q(zeta3), while its cubic "
                "subfields over Q are non-Galois."
            ),
            "finite_census_consistency": (
                "The 12 viable 324-row candidates are nonnormal and arise from S3 "
                "coset actions; the sole normal C3 kernel fails chi_vir surjectivity."
            ),
            "repair_needed": (
                "an explicit restriction/base-change/conjugation diagram explaining "
                "how the relative C3 over Q(zeta3) produces the required global "
                "nonnormal S3-type linkage"
            ),
            "P5prime_numeric_local_class_read": symbolic["numeric_local_class_read"],
            "P5prime_unit_exponent_set": symbolic["unit_exponent_set"],
        },
        "first_missing_datum": first_missing,
    }


def build_receipt(values: dict[str, Any], ledger: list[dict[str, Any]]) -> dict[str, Any]:
    artifact = values["word_keys"]
    x = FrozenX(artifact)
    universe = universe_audit(x, artifact)
    census = index3_census(x)
    arithmetic = arithmetic_audit(values)

    candidates = census["nonnormal_candidates"]
    component_survivors = census["component_projection_filter"][
        "survivor_candidate_ids"
    ]
    final_survivors = census["complex_conjugation_filter"][
        "survivor_candidate_ids_after_component_gate"
    ]
    if (
        len(candidates) != 12
        or len(component_survivors) != 6
        or len(final_survivors) != 2
    ):
        raise RuntimeError("candidate/survivor count drift at receipt assembly")
    if not all(c["chi_vir_surjective"] for c in candidates):
        raise RuntimeError("nonnormal candidate lost chi_vir surjectivity")
    if not all(
        c["canaries"]["C1_add_one_outside"]["pass"]
        and c["canaries"]["C2_chi_vir_all_12_m"]
        and c["canaries"]["C3_theorem43_inherited_324"]
        for c in candidates
    ):
        raise RuntimeError("candidate canary failure")
    if sum(c["canaries"]["C5_every_m_27_full_projections"] for c in candidates) != 6:
        raise RuntimeError("C5 component/Goursat survivor count drift")

    return {
        "schema": "d972-idx3-arithmetic-receipt/v2",
        "status": "BLOCKED_UNKNOWN_ARITHMETIC_SELECTION",
        "terminal": "IDX3_ARITHMETIC_UNKNOWN_JOINT_MARKED_FROBENIUS_ROWS_MISSING",
        "verified": False,
        "cross_checked": False,
        "claim": (
            "The complete finite index-3 subgroup census is emitted (1 normal + "
            "12 nonnormal).  All 12 nonnormal subgroups have exactly 324 frozen "
            "canonical rows; six have the required full component projections and "
            "27-per-m Goursat shape, and two of those contain the exact complex-"
            "conjugation row.  No A_cand is arithmetically selected and no "
            "PR_M o Ih image equality is claimed."
        ),
        "scope": {
            "window": "M=K^(9) intersect N_S4",
            "canonical_universe": "frozen D972 972 word/key rows",
            "conditionality": (
                "Any eventual 324 arithmetic-image claim remains relative to ruling "
                "970 P1-P5 (S4-window arithmetic saturation) and to a type-correct "
                "marked arithmetic bridge."
            ),
            "no_escape28_type_substitution": True,
            "no_scalar_972_div_3_classifier": True,
        },
        "generated_by": {
            "script": "search/d972_idx3_arithmetic_producer_v2.py",
            "script_sha256": sha256(Path(__file__).resolve()),
            "python": "3.13",
            "author_role": (
                "producer; no current checker/crosscheck source or output read/imported"
            ),
        },
        "input_pins": ledger,
        "canonical_universe": universe,
        "finite_index3_census": census,
        "semantic_source_corrections": [
            {
                "code": "IDX3-SEM-INDEX3-NORMALITY",
                "supplied_statement": (
                    "index-3 subgroups are equivalent to kernels X->C3"
                ),
                "judgment": "FALSE_WITHOUT_NORMALITY",
                "finite_witness": (
                    "d=1 gives one normal kernel, while exhaustive X->S3 coset "
                    "actions give 12 additional nonnormal order-324 subgroups"
                ),
            },
            {
                "code": "IDX3-SEM-COMPLEX-CONJUGATION-MODULUS",
                "supplied_statement": "complex conjugation anchor m=8",
                "judgment": "FALSE_WRONG_MODULUS",
                "correct_statement": (
                    "Ih(c)=(-1,1), so m=N_ord-1=17; frozen row 891 has empty f-word"
                ),
            },
            {
                "code": "IDX3-SEM-C3-BASE-FIELD",
                "supplied_statement": (
                    "global PGLGamma/PSL C3 layer equals Q(zeta3,cuberoot(beta)) layer"
                ),
                "judgment": "FAIL_AS_STATED_TYPE_MISMATCH",
                "corrective_requirement": (
                    "distinguish global cyclic cubic quotient over Q from relative C3 "
                    "over Q(zeta3), and supply the S3 conjugation/base-change diagram"
                ),
            },
        ],
        "arithmetic_identification": arithmetic,
        "selected_A_cand": None,
        "arithmetic_bridge": {
            "status": "NOT_EMITTED_BLOCKED_UNKNOWN",
            "map_type": "a_M = PR_M o Ih : G_Q -> GT(M)",
            "source_quotient": None,
            "galois_generators": [],
            "typed_generator_images": [],
            "image_rows": [],
            "image_to_A_witness": [],
            "A_to_image_witness": [],
            "first_missing_datum": arithmetic["first_missing_datum"],
        },
        "repair_payload_i_vi": {
            "i_canonical_common_H": {
                "status": "PARTIAL_FINITE_CENSUS",
                "result": (
                    "four distinct S3 cores/quotients and 12 point-stabilizer "
                    "preimages are exhausted; component gates leave six and exact "
                    "complex conjugation leaves two; no arithmetic quotient selected"
                ),
            },
            "ii_total_res1_res2": {
                "status": "MISSING_ARITHMETIC_COMPONENT_MARKING",
                "result": (
                    "total X->S3 finite coset maps exist for every candidate, but "
                    "separate marked G1/G2 restriction tables and their arithmetic "
                    "normalization are not pinned"
                ),
            },
            "iii_Gamma_table_presentation_generators": {
                "status": "FINITE_CANDIDATES_COMPLETE_SELECTION_OPEN",
                "result": (
                    "12 exact order-324 subgroups with generators, inverse checks, "
                    "and Cayley-edge digests; six component-surjective and two final "
                    "finite survivors; no Gal(L1L2/Q) identification"
                ),
            },
            "iv_typed_galois_generator_rows": {
                "status": "NOT_RUN",
                "result": "no authenticated named Galois generators/Frobenius rows",
            },
            "v_324_rows_subgroup_and_bidirectional_rows": {
                "status": "PASS_FOR_12_FINITE_CANDIDATES_ONLY",
                "result": (
                    "each subgroup has exact 324 row indices, closure/generation, "
                    "inverse, inclusion, projection, and destructive witnesses; six "
                    "pass the full 27-per-m/component gate; no "
                    "image_to_A/A_to_image arithmetic witnesses"
                ),
            },
            "vi_independent_PR_M_o_Ih_proof": {
                "status": "BLOCKED_UNKNOWN",
                "result": arithmetic["first_missing_datum"]["code"],
            },
        },
        "nonimplications": [
            "d=1 does not exclude nonnormal index-3 subgroups.",
            "The 12 finite subgroups are candidates, not arithmetic images.",
            "The two component-and-complex-conjugation survivors are not selected by those pins alone.",
            "The prior beta=2 a-class measurement does not fix the D972 row marking.",
            "A relative C3 extension over Q(zeta3) is not a global C3 quotient over Q.",
            "Nothing here proves arithmetic membership/nonmembership, B4-A, or B4-B.",
        ],
    }


def write_artifacts(receipt: dict[str, Any]) -> None:
    RECEIPT.parent.mkdir(parents=True, exist_ok=True)
    RECEIPT.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    receipt_raw = RECEIPT.read_bytes()
    manifest = {
        "schema": "d972-idx3-arithmetic-execution-manifest/v2",
        "status": "COMPLETED_BLOCKED_UNKNOWN_ARITHMETIC_SELECTION",
        "result": (
            "complete finite index-3 census; arithmetic selection stopped at "
            "missing joint marked Frobenius/type diagram"
        ),
        "producer": {
            "path": "search/d972_idx3_arithmetic_producer_v2.py",
            "bytes": Path(__file__).resolve().stat().st_size,
            "sha256": sha256(Path(__file__).resolve()),
        },
        "receipt": {
            "path": "search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json",
            "bytes": len(receipt_raw),
            "sha256": sha256_bytes(receipt_raw),
            "schema": receipt["schema"],
            "status": receipt["status"],
            "terminal": receipt["terminal"],
        },
        "commands": [
            "python -B search/d972_idx3_arithmetic_producer_v2.py --selftest-only",
            "python -B search/d972_idx3_arithmetic_producer_v2.py",
        ],
        "finite_census": {
            "normal_index3": 1,
            "nonnormal_index3": 12,
            "component_surjective_nonnormal": 6,
            "complex_conjugation_survivors_after_components": 2,
            "selected_arithmetic_candidate": None,
        },
        "heavy_computation_required": False,
        "gha_required": False,
        "git_or_network_used": False,
        "checker_or_checker_output_read": False,
    }
    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def main() -> int:
    values, ledger = load_pins()
    receipt = build_receipt(values, ledger)
    write_artifacts(receipt)
    print(
        json.dumps(
            {
                "status": receipt["status"],
                "terminal": receipt["terminal"],
                "normal_index3": receipt["finite_index3_census"]["completeness"][
                    "normal_index3_subgroups"
                ],
                "nonnormal_index3": receipt["finite_index3_census"]["completeness"][
                    "nonnormal_index3_subgroups"
                ],
                "component_survivors": receipt["finite_index3_census"][
                    "component_projection_filter"
                ]["survivor_count"],
                "cc_survivors_after_components": receipt["finite_index3_census"][
                    "complex_conjugation_filter"
                ]["survivor_count_after_component_gate"],
                "receipt": str(RECEIPT.relative_to(ROOT)).replace("\\", "/"),
                "receipt_sha256": sha256(RECEIPT),
                "manifest": str(MANIFEST.relative_to(ROOT)).replace("\\", "/"),
                "manifest_sha256": sha256(MANIFEST),
            },
            separators=(",", ":"),
        )
    )
    return 0


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--selftest-only"]:
        values, _ledger = load_pins()
        receipt = build_receipt(values, _ledger)
        assert receipt["finite_index3_census"]["completeness"] == {
            "normal_index3_subgroups": 1,
            "nonnormal_index3_subgroups": 12,
            "total_index3_subgroups": 13,
            "argument": (
                "Every index-3 subgroup gives the transitive left-coset action "
                "X->S3.  Its image is C3 (normal case) or S3 (nonnormal case). "
                "All 6^4 generator assignments were exhausted and consistency "
                "was checked on every one of the 972*4 Cayley edges."
            ),
            "grade": "finite exhaustive producer measurement",
        }
        assert receipt["finite_index3_census"]["component_projection_filter"][
            "survivor_count"
        ] == 6
        assert receipt["finite_index3_census"]["complex_conjugation_filter"][
            "survivor_count_after_component_gate"
        ] == 2
        assert receipt["selected_A_cand"] is None
        print("D972_IDX3_ARITHMETIC_PRODUCER_V2_SELFTEST_PASS")
    elif sys.argv[1:]:
        raise SystemExit(
            "usage: d972_idx3_arithmetic_producer_v2.py [--selftest-only]"
        )
    else:
        raise SystemExit(main())

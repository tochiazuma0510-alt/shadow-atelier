#!/usr/bin/env python3
"""Independent fail-closed checker for D972/IDX3 arithmetic receipt v2.

This checker deliberately does not import any search-side module.  It rebuilds
the 972-element group from the frozen word/key corpus, enumerates both normal
and nonnormal index-three subgroups, and audits the semantic claims disclosed
in task 159i.  A producer receipt is optional: without one the program emits a
checker-readiness baseline; with one it additionally checks the immutable
receipt/manifest envelope and the selected 324-row candidate.

The permutation convention used below is the convention of the frozen JSON:
``mul(a,b)`` is the permutation obtained by reading the word ``a`` followed by
``b``.  Thus its point map is b o a.  This translates the paper display
f1 E(f2) into E(f2) f1 at the tuple-array level; the translation is guarded by
the full frozen-word replay and the exact left-regular group reconstruction.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path
from typing import Any, Iterable, Sequence


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
SEMANTIC_SOURCE = ROOT / "scratchpad/d972_idx3_arith_datum_independent_v1.md"
TASK_MAIL = ROOT / "ops/inbox_codex/sol_task_159i_idx3_unblock_psl_select.txt"
CONFLICT_SOURCE = ROOT / "docs/見立て_相2_v1_4_10.md"

PINNED_SHA256 = {
    "artifact": "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
    "semantic_source": "d45e806d90a8f84f36e2cc25ce2992c32d5e5843c8da96c224923361710d6acb",
    "task_mail": "4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b",
    "conflict_source": "d1c1ae4e8d4d75cae63f5e18c71ce38e6f2e4e28ddd99050b6ccee97496f39e4",
}

EXPECTED_M = (0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17)
EXPECTED_KAPPA = {0: 0, 2: 7, 3: 4, 5: 6, 6: 3, 8: 1,
                  9: 1, 11: 3, 12: 6, 14: 4, 15: 7, 17: 0}

# Independently solved from the 972 word/output equations.  These are not
# imported from a producer.  All 972 equations are replayed below.
P_ID = tuple(range(1, 10))
P_X = (8, 5, 2, 1, 9, 7, 4, 3, 6)
P_Y = (2, 6, 7, 5, 8, 4, 1, 9, 3)

# r^a s^e coordinates in D9.  The third marked y is sr=r^-1 s in
# tuple-array convention; this is forced by all 972 word equations.
D_ID = (0, 0)
D_X = ((1, 0), (0, 1), (0, 1))
D_Y = ((1, 1), (1, 0), (8, 1))


class CheckFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_sha256(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def dinv(a: tuple[int, int]) -> tuple[int, int]:
    x, e = a
    return ((-x if e == 0 else x) % 9, e)


def dmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    x, e = a
    y, f = b
    return ((x + (-y if e else y)) % 9, (e + f) % 2)


def dpow(a: tuple[int, int], n: int) -> tuple[int, int]:
    if n < 0:
        return dpow(dinv(a), -n)
    out, base = D_ID, a
    while n:
        if n & 1:
            out = dmul(out, base)
        base = dmul(base, base)
        n //= 2
    return out


def pinv(a: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(a)
    for i, value in enumerate(a):
        out[value - 1] = i + 1
    return tuple(out)


def pmul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    """Frozen-array product: word a followed by word b (point map b o a)."""
    return tuple(b[a[i] - 1] for i in range(len(a)))


def ppow(a: tuple[int, ...], n: int) -> tuple[int, ...]:
    if n < 0:
        return ppow(pinv(a), -n)
    out, base = tuple(range(1, len(a) + 1)), a
    while n:
        if n & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        n //= 2
    return out


def eval_word(
    word: Sequence[int],
    x: tuple[int, ...] | tuple[int, int],
    y: tuple[int, ...] | tuple[int, int],
    mul: Any,
    inv: Any,
    identity: tuple[int, ...] | tuple[int, int],
) -> Any:
    out = identity
    for letter in word:
        if letter == 1:
            value = x
        elif letter == -1:
            value = inv(x)
        elif letter == 2:
            value = y
        elif letter == -2:
            value = inv(y)
        else:
            raise CheckFailure(f"word has invalid letter {letter}")
        out = mul(out, value)
    return out


def key_tuple(key: Sequence[Any]) -> tuple[Any, ...]:
    return (int(key[0]), tuple(tuple(int(z) for z in q) for q in key[1]),
            tuple(int(z) for z in key[2]))


def subgroup_id(indices: Iterable[int]) -> str:
    one_based = [i + 1 for i in sorted(indices)]
    return "idx3-" + sha256_bytes(canonical_json(one_based))[:24]


def cycle_type(p: tuple[int, ...]) -> tuple[int, ...]:
    seen: set[int] = set()
    lengths: list[int] = []
    for start in range(1, len(p) + 1):
        if start in seen:
            continue
        x, length = start, 0
        while x not in seen:
            seen.add(x)
            length += 1
            x = p[x - 1]
        lengths.append(length)
    return tuple(sorted(lengths))


def compose_degree_permutations(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(b[a[i]] for i in range(len(a)))


def reconstruct() -> dict[str, Any]:
    paths = {
        "artifact": ARTIFACT,
        "semantic_source": SEMANTIC_SOURCE,
        "task_mail": TASK_MAIL,
        "conflict_source": CONFLICT_SOURCE,
    }
    hashes = {name: file_sha256(path) for name, path in paths.items()}
    require(hashes == PINNED_SHA256, f"pinned input hash mismatch: {hashes}")

    conflict_text = CONFLICT_SOURCE.read_text(encoding="utf-8")
    require("P-K9U-1" in conflict_text, "beta=3 conflict row missing")
    require("\\sqrt[9]{3}" in conflict_text,
            "beta=3 conflict value missing from P-K9U-1")

    artifact = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    require(artifact.get("schema") == "d972-b4-word-key-artifact/v1",
            "wrong frozen artifact schema")
    rows = artifact.get("rows")
    require(isinstance(rows, list) and len(rows) == 972, "frozen row count != 972")

    keys: list[tuple[Any, ...]] = []
    words: list[tuple[int, ...]] = []
    coords: list[tuple[int, int, tuple[int, ...]]] = []
    key_index: dict[tuple[Any, ...], int] = {}
    row_shape_counts: collections.Counter[int] = collections.Counter()
    direct_word_replay = 0
    for index, row in enumerate(rows):
        require(isinstance(row, list) and len(row) == 3,
                f"malformed row {index + 1}")
        outer_m, raw_key, raw_word = row
        key = key_tuple(raw_key)
        word = tuple(int(z) for z in raw_word)
        require(int(outer_m) == key[0], f"outer/key m mismatch at row {index + 1}")
        require(key not in key_index, f"duplicate canonical key at row {index + 1}")
        require(all(abs(z) in (1, 2) for z in word),
                f"bad free-word alphabet at row {index + 1}")

        d_actual = tuple(eval_word(word, D_X[c], D_Y[c], dmul, dinv, D_ID)
                         for c in range(3))
        p_actual = eval_word(word, P_X, P_Y, pmul, pinv, P_ID)
        require(d_actual == key[1], f"D9 marked replay mismatch at row {index + 1}")
        require(p_actual == key[2], f"PSL marked replay mismatch at row {index + 1}")
        direct_word_replay += 1

        m = key[0]
        k = (5 * key[1][0][0]) % 9  # inverse of 2 modulo 9
        require(key[1] == ((2 * k % 9, 0), (-2 * k % 9, 0),
                           (EXPECTED_KAPPA[m], 0)),
                f"Thm 4.3 coordinate mismatch at row {index + 1}")
        keys.append(key)
        words.append(word)
        coords.append((m, k, key[2]))
        key_index[key] = index
        row_shape_counts[m] += 1

    require(tuple(sorted(row_shape_counts)) == EXPECTED_M, "wrong m support")
    require(all(row_shape_counts[m] == 81 for m in EXPECTED_M),
            "m fibre is not 81")

    coord_index = {coord: i for i, coord in enumerate(coords)}
    require(len(coord_index) == 972, "(m,k,pi) coordinates are not unique")
    pi_words: dict[tuple[int, ...], tuple[int, ...]] = {}
    for coord, word in zip(coords, words):
        pi_words.setdefault(coord[2], word)
    require(len(pi_words) == 27, "global pi count != 27")

    fibre_cartesian = 0
    pi_sets: dict[int, set[tuple[int, ...]]] = {}
    for m in EXPECTED_M:
        fibre = {(k, p) for mm, k, p in coords if mm == m}
        ks = {k for k, _ in fibre}
        ps = {p for _, p in fibre}
        require(ks == set(range(9)), f"k fibre incomplete for m={m}")
        require(len(ps) == 9 and fibre == set(itertools.product(ks, ps)),
                f"fibre not Cartesian for m={m}")
        pi_sets[m] = ps
        fibre_cartesian += 1

    # The three u-bar classes use exactly three distinct nine-element pi sets.
    pi_class_signature: dict[tuple[tuple[int, ...], ...], list[int]] = {}
    for m, ps in pi_sets.items():
        pi_class_signature.setdefault(tuple(sorted(ps)), []).append(m)
    require(sorted(len(v) for v in pi_class_signature.values()) == [4, 4, 4],
            "Pi_m three-class split failed")

    # Precompute the tuple-array action of every row on each of the 27 P values.
    p_actions: list[dict[tuple[int, ...], tuple[int, ...]]] = []
    for m, _, f in coords:
        u = 2 * m + 1
        x_image = ppow(P_X, u)
        y_image = pmul(pmul(f, ppow(P_Y, u)), pinv(f))
        p_actions.append({
            p: pmul(eval_word(w, x_image, y_image, pmul, pinv, P_ID), f)
            for p, w in pi_words.items()
        })

    # Build the exact multiplication table.  The dihedral translation law is
    # k3=k1+u1*k2; the P action is independently evaluated from frozen words.
    table: list[list[int]] = []
    for a, (m1, k1, _) in enumerate(coords):
        u1 = 2 * m1 + 1
        action = p_actions[a]
        products: list[int] = []
        for m2, k2, p2 in coords:
            result = ((2 * m1 * m2 + m1 + m2) % 18,
                      (k1 + u1 * k2) % 9, action[p2])
            require(result in coord_index, "972-key multiplication is not closed")
            products.append(coord_index[result])
        table.append(products)
    closure_pairs = 972 * 972

    identity = coord_index[(0, 0, P_ID)]
    require(identity == 0, "identity row drift")
    require(all(table[identity][i] == i and table[i][identity] == i
                for i in range(972)), "identity law failed")
    require(all(len(set(row)) == 972 for row in table),
            "a left translation is not a permutation")

    inverses: list[int] = []
    for i in range(972):
        candidates = [j for j in range(972)
                      if table[i][j] == identity and table[j][i] == identity]
        require(len(candidates) == 1, f"inverse failure at row {i + 1}")
        inverses.append(candidates[0])

    # Frozen deterministic generators (found greedily, then checked here).
    generators = [162, 9, 81]
    generator_steps = generators + [inverses[g] for g in generators]

    def generated_subgroup(gens: Sequence[int]) -> set[int]:
        steps = list(dict.fromkeys(list(gens) + [inverses[g] for g in gens]))
        seen = {identity}
        queue: collections.deque[int] = collections.deque([identity])
        while queue:
            a = queue.popleft()
            for g in steps:
                result = table[a][g]
                if result not in seen:
                    seen.add(result)
                    queue.append(result)
        return seen

    require(len(generated_subgroup(generators)) == 972,
            "three frozen rows do not generate all keys")

    # Exact associativity certificate: the 972 left translations are rebuilt
    # as an honest permutation group generated by the three left translations.
    left_rows = [tuple(row) for row in table]
    require(len(set(left_rows)) == 972, "left regular rows are not unique")
    left_set = set(left_rows)
    degree_identity = tuple(range(972))
    perm_generators = [left_rows[g] for g in generator_steps]
    generated_perms = {degree_identity}
    queue_p: collections.deque[tuple[int, ...]] = collections.deque([degree_identity])
    while queue_p:
        current = queue_p.popleft()
        for gen in perm_generators:
            result = compose_degree_permutations(current, gen)
            if result not in generated_perms:
                generated_perms.add(result)
                queue_p.append(result)
    require(generated_perms == left_set,
            "left translations do not form the reconstructed 972-element group")

    # Direct generator-action replay prevents an accidental closed formula from
    # replacing (3.53): every frozen representative is acted on by each of the
    # three generators and their inverses in all four marked factors.
    generator_action_replays = 0
    for a in generator_steps:
        m1, k1, p1 = coords[a]
        u1 = 2 * m1 + 1
        for b in range(972):
            # P factor, using this row's actual representative rather than the
            # cached representative for its pi value.
            x_p = ppow(P_X, u1)
            y_p = pmul(pmul(p1, ppow(P_Y, u1)), pinv(p1))
            p3 = pmul(eval_word(words[b], x_p, y_p, pmul, pinv, P_ID), p1)
            expected = coords[table[a][b]]
            require(p3 == expected[2],
                    f"direct P action mismatch at {a + 1},{b + 1}")

            # Three D9 factors.  This also independently checks the k law.
            d3: list[tuple[int, int]] = []
            for c in range(3):
                f_d = keys[a][1][c]
                x_d = dpow(D_X[c], u1)
                y_d = dmul(dmul(f_d, dpow(D_Y[c], u1)), dinv(f_d))
                acted = eval_word(words[b], x_d, y_d, dmul, dinv, D_ID)
                d3.append(dmul(acted, f_d))
            require(tuple(d3) == keys[table[a][b]][1],
                    f"direct D action mismatch at {a + 1},{b + 1}")
            generator_action_replays += 1

    def target_inverses(target_table: list[list[int]], target_identity: int) -> list[int]:
        return [next(j for j in range(len(target_table))
                     if target_table[i][j] == target_identity
                     and target_table[j][i] == target_identity)
                for i in range(len(target_table))]

    def hom_from_generator_values(
        values: Sequence[int], target_table: list[list[int]], target_identity: int
    ) -> list[int] | None:
        target_inv = target_inverses(target_table, target_identity)
        steps = list(zip(generators, values)) + [
            (inverses[g], target_inv[value]) for g, value in zip(generators, values)
        ]
        images: list[int | None] = [None] * 972
        images[identity] = target_identity
        queue: collections.deque[int] = collections.deque([identity])
        while queue:
            a = queue.popleft()
            image_a = images[a]
            assert image_a is not None
            for g, image_g in steps:
                result = table[a][g]
                target_result = target_table[image_a][image_g]
                if images[result] is None:
                    images[result] = target_result
                    queue.append(result)
                elif images[result] != target_result:
                    return None
        require(all(value is not None for value in images), "hom propagation incomplete")
        return [int(value) for value in images]

    c3_table = [[(a + b) % 3 for b in range(3)] for a in range(3)]
    c3_homs: list[list[int]] = []
    for values in itertools.product(range(3), repeat=len(generators)):
        hom = hom_from_generator_values(values, c3_table, 0)
        if hom is not None:
            c3_homs.append(hom)
    require(len(c3_homs) == 3, f"Hom(X,C3) count is {len(c3_homs)}, not 3")
    hom_dimension = round(math.log(len(c3_homs), 3))
    require(3 ** hom_dimension == len(c3_homs) and hom_dimension == 1,
            "Hom(X,C3) dimension is not 1")
    normal_subgroups = {
        frozenset(i for i, value in enumerate(hom) if value == 0)
        for hom in c3_homs if len(set(hom)) == 3
    }
    require(len(normal_subgroups) == 1 and
            {len(group) for group in normal_subgroups} == {324},
            "normal index-three kernel census failed")

    # Every nonnormal index-three subgroup is a point-stabilizer inverse image
    # for an epimorphism X -> S3.  Enumerate all generator assignments.
    s3_perms = list(itertools.permutations(range(3)))
    s3_index = {p: i for i, p in enumerate(s3_perms)}
    s3_table = [[
        s3_index[tuple(s3_perms[b][s3_perms[a][i]] for i in range(3))]
        for b in range(6)] for a in range(6)]
    s3_identity = s3_index[(0, 1, 2)]
    s3_surjections: list[list[int]] = []
    for values in itertools.product(range(6), repeat=len(generators)):
        hom = hom_from_generator_values(values, s3_table, s3_identity)
        if hom is not None and len(set(hom)) == 6:
            s3_surjections.append(hom)
    require(len(s3_surjections) == 24,
            f"X->S3 epimorphism count is {len(s3_surjections)}, not 24")

    nonnormal_subgroups: set[frozenset[int]] = set()
    for hom in s3_surjections:
        for point in range(3):
            subgroup = frozenset(
                i for i, value in enumerate(hom) if s3_perms[value][point] == point
            )
            nonnormal_subgroups.add(subgroup)
    require(len(nonnormal_subgroups) == 12 and
            {len(group) for group in nonnormal_subgroups} == {324},
            "nonnormal index-three subgroup census failed")

    cc_index = coord_index[(17, 0, P_ID)]
    m8_identity_coset_index = coord_index[(8, 0, P_ID)]
    require(words[cc_index] == (), "complex-conjugation row word is not empty")
    require(cc_index + 1 == 892, "complex-conjugation row index drift")
    # The cache itself supplies the destructive control: only m=0 and m=17
    # have literal empty-word representatives.  The m=8 identity-coset key has
    # a nonempty representative and must never be relabelled as conjugation.
    require(words[m8_identity_coset_index] != (),
            "m=8 destructive-control word unexpectedly empty")

    full_candidates: list[frozenset[int]] = []
    cc_candidates: list[frozenset[int]] = []
    candidate_records: list[dict[str, Any]] = []
    all_index3 = list(normal_subgroups | nonnormal_subgroups)
    for subgroup in sorted(all_index3, key=subgroup_id):
        m_values = {coords[i][0] for i in subgroup}
        chi_values = {(2 * coords[i][0] + 1) % 18 for i in subgroup}
        # K9 projection keeps m modulo 18; the PSL window has order 54 and
        # identifies the m and m+9 roof representatives.
        d_projection = {(coords[i][0], coords[i][1]) for i in subgroup}
        p_projection = {(coords[i][0] % 9, coords[i][2]) for i in subgroup}
        fibres = collections.Counter(coords[i][0] for i in subgroup)
        per_m_k = {m: {coords[i][1] for i in subgroup if coords[i][0] == m}
                   for m in EXPECTED_M}
        per_m_p = {m: {coords[i][2] for i in subgroup if coords[i][0] == m}
                   for m in EXPECTED_M}
        goursat_fibres = all(
            fibres[m] == 27 and per_m_k[m] == set(range(9))
            and per_m_p[m] == pi_sets[m] for m in EXPECTED_M
        )
        full_projection = len(d_projection) == 108 and len(p_projection) == 54
        if full_projection and goursat_fibres:
            full_candidates.append(subgroup)
            if cc_index in subgroup:
                cc_candidates.append(subgroup)
        candidate_records.append({
            "candidate_id": subgroup_id(subgroup),
            "normal": subgroup in normal_subgroups,
            "order": len(subgroup),
            "m_count": len(m_values),
            "chi_count": len(chi_values),
            "d_projection_count": len(d_projection),
            "psl_projection_count": len(p_projection),
            "per_m_27_and_both_fibre_surjective": goursat_fibres,
            "contains_identity": identity in subgroup,
            "contains_complex_conjugation_m17_empty": cc_index in subgroup,
            "contains_m8_identity_coset_key": m8_identity_coset_index in subgroup,
            "row_indices_sha256": sha256_bytes(canonical_json(
                [i + 1 for i in sorted(subgroup)])),
        })

    require(len(full_candidates) == 6,
            f"full-projection index-three candidates = {len(full_candidates)}, not 6")
    require(len(cc_candidates) == 2,
            f"full-projection + complex-conjugation candidates = {len(cc_candidates)}, not 2")
    require(next(iter(normal_subgroups)) not in full_candidates,
            "the unique normal kernel was not excluded")

    # Canary C-1 for every surviving finite candidate: adding the first outside
    # element generates X, and the 325-element set has an explicit closure break.
    canary_c1: dict[str, Any] = {}
    for subgroup in cc_candidates:
        outside = next(i for i in range(972) if i not in subgroup)
        require(len(generated_subgroup(list(subgroup) + [outside])) == 972,
                "C-1 outside element did not generate X")
        augmented = set(subgroup)
        augmented.add(outside)
        witness: tuple[int, int, int] | None = None
        for a in sorted(augmented):
            for b in sorted(augmented):
                result = table[a][b]
                if result not in augmented:
                    witness = (a + 1, b + 1, result + 1)
                    break
            if witness is not None:
                break
        require(witness is not None, "C-1 augmented set unexpectedly closed")
        canary_c1[subgroup_id(subgroup)] = {
            "outside_row": outside + 1,
            "closure_break_rows": list(witness),
            "generated_order": 972,
        }

    return {
        "hashes": hashes,
        "artifact_header": {
            key: artifact.get(key) for key in (
                "schema", "count", "source_target_key_digest",
                "frozen_tuple_sha256", "canonical_bytes_sha256")
        },
        "rows": rows,
        "keys": keys,
        "words": words,
        "coords": coords,
        "table": table,
        "identity": identity,
        "inverses": inverses,
        "generators": generators,
        "pi_sets": pi_sets,
        "normal_subgroups": normal_subgroups,
        "nonnormal_subgroups": nonnormal_subgroups,
        "full_candidates": full_candidates,
        "cc_candidates": cc_candidates,
        "candidate_records": candidate_records,
        "cc_index": cc_index,
        "m8_identity_coset_index": m8_identity_coset_index,
        "canary_c1": canary_c1,
        "metrics": {
            "direct_word_replay": direct_word_replay,
            "thm43_m_rows": 12,
            "cartesian_m_fibres": fibre_cartesian,
            "closure_pairs": closure_pairs,
            "generator_action_replays": generator_action_replays,
            "group_order": 972,
            "generator_rows_1_based": [g + 1 for g in generators],
            "hom_x_c3_count": len(c3_homs),
            "hom_x_c3_dimension": hom_dimension,
            "normal_index3_count": len(normal_subgroups),
            "s3_surjection_count": len(s3_surjections),
            "nonnormal_index3_count": len(nonnormal_subgroups),
            "all_index3_count": len(all_index3),
            "full_component_projection_count": len(full_candidates),
            "full_projection_plus_cc_count": len(cc_candidates),
            "complex_conjugation_row_1_based": cc_index + 1,
            "m8_identity_coset_row_1_based": m8_identity_coset_index + 1,
        },
    }


def find_manifest_entry(manifest: Any, receipt_path: Path) -> dict[str, Any] | None:
    target_names = {str(receipt_path), receipt_path.as_posix(), receipt_path.name}
    stack = [manifest]
    while stack:
        value = stack.pop()
        if isinstance(value, dict):
            path_value = value.get("path") or value.get("file") or value.get("name")
            if isinstance(path_value, str) and (path_value in target_names
                                                or Path(path_value).name == receipt_path.name):
                return value
            stack.extend(value.values())
        elif isinstance(value, list):
            stack.extend(value)
    return None


def extract_contract_items(receipt: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Accept keyed or record-list packaging, but not semantic omission."""
    payload = receipt.get("repair_payload")
    if payload is None:
        payload = receipt.get("repair_payload_i_vi")
    require(isinstance(payload, (dict, list)),
            "receipt omits repair payload items (i)-(vi)")
    items: dict[str, dict[str, Any]] = {}
    roman = ("i", "ii", "iii", "iv", "v", "vi")
    if isinstance(payload, list):
        for value in payload:
            if not isinstance(value, dict):
                continue
            label = str(value.get("id", "")).lower().strip("(). ")
            if label in roman:
                items[label] = value
    else:
        for key, value in payload.items():
            if not isinstance(value, dict):
                continue
            label = str(value.get("id", key)).lower().strip("(). ")
            # Permit descriptive keys such as ii_total_marked_res while keeping
            # the roman identity machine-visible.
            label = label.split("_", 1)[0]
            if label in roman:
                items[label] = value
    require(set(items) == set(roman),
            f"repair payload does not expose all six items: {sorted(items)}")
    allowed = {
        "PASS", "FAIL", "FAIL_CLOSED", "BLOCKED_UNKNOWN", "NOT_RUN",
        "PARTIAL_FINITE_CENSUS", "MISSING_ARITHMETIC_COMPONENT_MARKING",
        "FINITE_CANDIDATES_COMPLETE_SELECTION_OPEN",
        "PASS_FOR_12_FINITE_CANDIDATES_ONLY",
    }
    for label, item in items.items():
        status = item.get("status")
        require(status in allowed, f"repair item {label} has invalid status {status}")
        if status != "PASS":
            explanation = item.get("reason") or item.get("result")
            require(isinstance(explanation, str) and explanation.strip(),
                    f"repair item {label} {status} lacks a reason")
    return items


def check_receipt(state: dict[str, Any], receipt_path: Path,
                  manifest_path: Path) -> dict[str, Any]:
    receipt_bytes = receipt_path.read_bytes()
    manifest_bytes = manifest_path.read_bytes()
    receipt = json.loads(receipt_bytes.decode("utf-8"))
    manifest = json.loads(manifest_bytes.decode("utf-8"))
    receipt_hash = sha256_bytes(receipt_bytes)
    manifest_hash = sha256_bytes(manifest_bytes)

    entry = find_manifest_entry(manifest, receipt_path)
    require(entry is not None, "manifest has no receipt entry")
    recorded_hash = entry.get("sha256") or entry.get("hash")
    require(recorded_hash == receipt_hash, "manifest receipt hash mismatch")
    if "bytes" in entry:
        require(int(entry["bytes"]) == len(receipt_bytes), "manifest receipt byte mismatch")

    require(receipt.get("schema") == "d972-idx3-arithmetic-receipt/v2",
            "wrong/missing v2 receipt schema")
    require(receipt.get("verified") is False,
            "receipt may not claim Lean verification")
    require(receipt.get("cross_checked") is False,
            "producer may not self-claim cross-checking")

    scope = receipt.get("scope", {})
    require(isinstance(scope, dict)
            and "ruling 970 P1-P5" in str(scope.get("conditionality", "")),
            "receipt omits the ruling-970 P1-P5 conditional scope")

    # Authenticate every declared producer input without using its source code.
    pins = receipt.get("input_pins")
    require(isinstance(pins, list) and len(pins) >= 4, "receipt input pins missing")
    pins_by_name: dict[str, dict[str, Any]] = {}
    for pin in pins:
        require(isinstance(pin, dict), "malformed input pin")
        name = pin.get("name")
        rel = pin.get("path")
        require(isinstance(name, str) and isinstance(rel, str), "malformed input pin name/path")
        path = (ROOT / rel).resolve()
        require(path == ROOT or ROOT in path.parents, "input pin escapes repository")
        require(path.is_file(), f"pinned input missing: {rel}")
        require(path.name != "d972_idx3_arithmetic_producer_v2.py",
                "producer source may not be a checker input")
        require(file_sha256(path) == pin.get("sha256"), f"input pin hash mismatch: {name}")
        require(path.stat().st_size == pin.get("bytes"), f"input pin byte mismatch: {name}")
        require(pin.get("expected_match") is True, f"input pin not marked matched: {name}")
        pins_by_name[name] = pin
    pin_aliases = {
        "task_mail": "mail_159i",
        "semantic_source": "independent_semantic_datum",
        "artifact": "word_keys",
        "conflict_source": "frozen_beta3_prediction",
    }
    for state_name, pin_name in pin_aliases.items():
        require(pins_by_name.get(pin_name, {}).get("sha256") == state["hashes"][state_name],
                f"receipt input binding mismatch: {pin_name}")

    finite = receipt.get("finite_index3_census")
    require(isinstance(finite, dict), "finite_index3_census missing")
    global_group = finite.get("global_group", {})
    hom_c3 = finite.get("hom_X_C3", {})
    hom_s3 = finite.get("hom_X_S3", {})
    completeness = finite.get("completeness", {})
    component_filter = finite.get("component_projection_filter", {})
    cc_filter = finite.get("complex_conjugation_filter", {})
    expected_metrics = state["metrics"]
    require(global_group.get("order") == 972
            and global_group.get("inverse_map_count") == 972
            and global_group.get("right_transitions_are_permutations") is True,
            "producer global group summary mismatch")
    require(hom_c3.get("dimension_d") == expected_metrics["hom_x_c3_dimension"]
            and hom_c3.get("hom_count_including_zero") == expected_metrics["hom_x_c3_count"]
            and hom_c3.get("projective_nonzero_classes") == 1,
            "producer Hom(X,C3) census mismatch")
    require(hom_c3.get("semantic_canary_d1_means_324_impossible", {}).get("pass") is False,
            "producer did not reject the d=1 canary")
    require(hom_s3.get("surjective_hom_count") == expected_metrics["s3_surjection_count"]
            and hom_s3.get("image_order_histogram") == {"1": 1, "2": 9, "3": 2, "6": 24},
            "producer Hom(X,S3) census mismatch")
    require(completeness.get("normal_index3_subgroups") == 1
            and completeness.get("nonnormal_index3_subgroups") == 12
            and completeness.get("total_index3_subgroups") == 13,
            "producer complete index-three census mismatch")
    require(component_filter.get("K9_target_order") == 108
            and component_filter.get("NS4_target_order") == 54
            and component_filter.get("survivor_count") == 6,
            "producer component filter mismatch")
    require(cc_filter.get("correct_m") == 17
            and cc_filter.get("correct_f_word") == []
            and cc_filter.get("correct_row_index") == state["cc_index"]
            and cc_filter.get("wrong_m8_canary_rejected") is True
            and cc_filter.get("survivor_count_after_component_gate") == 2,
            "producer complex-conjugation filter mismatch")

    # Exact normal kernel rows.
    normal_receipt = hom_c3.get("unique_normal_index3_kernel", {})
    normal_rows = frozenset(normal_receipt.get("row_indices", []))
    require(normal_rows in state["normal_subgroups"] and len(normal_rows) == 324,
            "producer normal kernel row set mismatch")
    require(normal_receipt.get("excluded") is True
            and normal_receipt.get("chi_vir_surjective") is False,
            "producer failed to exclude the unique normal kernel")

    producer_candidates = finite.get("nonnormal_candidates")
    require(isinstance(producer_candidates, list) and len(producer_candidates) == 12,
            "producer nonnormal candidate roster mismatch")
    producer_sets: dict[frozenset[int], dict[str, Any]] = {}
    table = state["table"]
    inverses = state["inverses"]
    coords = state["coords"]
    keys = state["keys"]
    target_k9 = {(m % 9, keys[i][1]) for i, (m, _, _) in enumerate(coords)}
    target_ns4 = {(m % 2, p) for m, _, p in coords}
    require(len(target_k9) == 108 and len(target_ns4) == 54,
            "independent component target reconstruction failed")

    def generated_from(gens: Sequence[int]) -> set[int]:
        steps = list(dict.fromkeys(list(gens) + [inverses[g] for g in gens]))
        seen = {state["identity"]}
        queue: collections.deque[int] = collections.deque([state["identity"]])
        while queue:
            a = queue.popleft()
            for g in steps:
                z = table[a][g]
                if z not in seen:
                    seen.add(z)
                    queue.append(z)
        return seen

    producer_to_checker_id: dict[str, str] = {}
    full_producer_ids: list[str] = []
    cc_producer_ids: list[str] = []
    for candidate in producer_candidates:
        require(isinstance(candidate, dict), "malformed producer candidate")
        candidate_id = candidate.get("candidate_id")
        rows_set = frozenset(candidate.get("row_indices", []))
        require(isinstance(candidate_id, str) and len(rows_set) == 324,
                "malformed producer candidate id/rows")
        require(rows_set in state["nonnormal_subgroups"],
                f"producer candidate {candidate_id} absent from independent census")
        require(rows_set not in producer_sets, "duplicate producer candidate row set")
        producer_sets[rows_set] = candidate
        producer_to_checker_id[candidate_id] = subgroup_id(rows_set)
        require(candidate.get("normal") is False and candidate.get("order") == 324
                and candidate.get("index_in_X") == 3,
                f"producer candidate group metadata mismatch: {candidate_id}")
        require(candidate.get("inclusion_rows_checked") == 324
                and candidate.get("inverse_rows_checked") == 324,
                f"producer candidate finite witness count mismatch: {candidate_id}")
        require(all(inverses[i] in rows_set for i in rows_set),
                f"producer candidate inverse failure: {candidate_id}")
        require(all(table[a][b] in rows_set for a in rows_set for b in rows_set),
                f"producer candidate closure failure: {candidate_id}")
        gens = candidate.get("generators")
        require(isinstance(gens, list) and generated_from(gens) == set(rows_set),
                f"producer candidate generators fail: {candidate_id}")
        require(candidate.get("generator_keys") == [state["rows"][g][1] for g in gens],
                f"producer generator key mismatch: {candidate_id}")

        k9_image = {(coords[i][0] % 9, keys[i][1]) for i in rows_set}
        ns4_image = {(coords[i][0] % 2, coords[i][2]) for i in rows_set}
        both = k9_image == target_k9 and ns4_image == target_ns4
        component = candidate.get("component_projection", {})
        require(component.get("K9", {}).get("image_order") == len(k9_image)
                and component.get("NS4", {}).get("image_order") == len(ns4_image)
                and component.get("both_surjective") is both,
                f"producer component projection mismatch: {candidate_id}")

        fibre_pass = True
        for m in EXPECTED_M:
            fibre = [i for i in rows_set if coords[i][0] == m]
            if len(fibre) != 27 or {coords[i][1] for i in fibre} != set(range(9)) \
                    or {coords[i][2] for i in fibre} != state["pi_sets"][m]:
                fibre_pass = False
                break
            by_pi: collections.Counter[int] = collections.Counter()
            for p in state["pi_sets"][m]:
                residues = {coords[i][1] % 3 for i in fibre if coords[i][2] == p}
                if len(residues) != 1:
                    fibre_pass = False
                    break
                by_pi[next(iter(residues))] += 1
            if by_pi != collections.Counter({0: 3, 1: 3, 2: 3}):
                fibre_pass = False
                break
        require(candidate.get("fibre_shape", {}).get("all_m_pass") is fibre_pass,
                f"producer Goursat fibre flag mismatch: {candidate_id}")
        cc = state["cc_index"] in rows_set
        require(candidate.get("contains_complex_conjugation_m17_f1") is cc,
                f"producer complex-conjugation membership mismatch: {candidate_id}")

        canaries = candidate.get("canaries", {})
        c1 = canaries.get("C1_add_one_outside", {})
        outside = c1.get("outside_row")
        break_witness = c1.get("closure_break", {})
        left = break_witness.get("left")
        right = break_witness.get("right")
        product = break_witness.get("product_outside_325")
        require(all(isinstance(x, int) for x in (outside, left, right, product)),
                f"producer C1 witness malformed: {candidate_id}")
        augmented = set(rows_set) | {outside}
        require(outside not in rows_set and left in augmented and right in augmented
                and table[left][right] == product and product not in augmented
                and c1.get("generated_order") == 972 and c1.get("pass") is True,
                f"producer C1 witness fails: {candidate_id}")
        require(canaries.get("C2_chi_vir_all_12_m")
                is ({coords[i][0] for i in rows_set} == set(EXPECTED_M)),
                f"producer C2 mismatch: {candidate_id}")
        require(canaries.get("C3_theorem43_inherited_324") is True,
                f"producer C3 mismatch: {candidate_id}")
        require(canaries.get("C4_corrected_identity_and_m17_f1")
                is (state["identity"] in rows_set and cc),
                f"producer C4 mismatch: {candidate_id}")
        require(canaries.get("C5_every_m_27_full_projections")
                is (both and fibre_pass), f"producer C5 mismatch: {candidate_id}")
        if both and fibre_pass:
            full_producer_ids.append(candidate_id)
            if cc:
                cc_producer_ids.append(candidate_id)

    require(set(producer_sets) == state["nonnormal_subgroups"],
            "producer and checker nonnormal subgroup rosters differ")
    require(set(full_producer_ids) == set(component_filter.get("survivor_candidate_ids", []))
            and len(full_producer_ids) == 6,
            "producer component survivor ids mismatch")
    require(set(cc_producer_ids)
            == set(cc_filter.get("survivor_candidate_ids_after_component_gate", []))
            and len(cc_producer_ids) == 2,
            "producer complex-conjugation survivor ids mismatch")
    require({producer_to_checker_id[x] for x in cc_producer_ids}
            == {subgroup_id(group) for group in state["cc_candidates"]},
            "producer/checker final finite candidates differ")

    # Fixed semantic contract from Sol section 15.2.  Descriptive field names
    # carry the meanings; every missing component is explicitly graded.
    contract_raw = receipt.get("repair_payload_i_vi", {})
    require(set(contract_raw) == {
        "i_canonical_common_H", "ii_total_res1_res2",
        "iii_Gamma_table_presentation_generators", "iv_typed_galois_generator_rows",
        "v_324_rows_subgroup_and_bidirectional_rows", "vi_independent_PR_M_o_Ih_proof",
    }, "repair payload (i)-(vi) semantic roster mismatch")
    contract = extract_contract_items(receipt)
    require(contract["iv"].get("status") == "NOT_RUN"
            and contract["vi"].get("status") == "BLOCKED_UNKNOWN"
            and contract["v"].get("status") == "PASS_FOR_12_FINITE_CANDIDATES_ONLY",
            "repair payload did not preserve finite/arithmetic grade boundary")

    status = receipt.get("status")
    require(status == "BLOCKED_UNKNOWN_ARITHMETIC_SELECTION"
            and receipt.get("terminal")
            == "IDX3_ARITHMETIC_UNKNOWN_JOINT_MARKED_FROBENIUS_ROWS_MISSING",
            "receipt terminal/status mismatch")
    require(receipt.get("selected_A_cand") is None,
            "producer selected an arithmetic candidate without the missing bridge")

    arithmetic = receipt.get("arithmetic_identification", {})
    beta_comparison = arithmetic.get("beta_comparison", {})
    linkage = arithmetic.get("linkage_type_gate", {})
    require(beta_comparison.get("independent_datum_candidate") == "beta=2"
            and beta_comparison.get("frozen_adversarial_prediction", {}).get("candidate")
            == "Q(zeta9, ninth_root(3))",
            "receipt suppresses the frozen beta=2 versus beta=3 conflict")
    require(beta_comparison.get("authenticated_observed_joint_frobenius_rows") == []
            and beta_comparison.get("frobenius_match_status")
            == "NOT_RUN_MISSING_OBSERVED_MARKED_ROWS"
            and "not promoted" in str(beta_comparison.get("producer_judgment", "")),
            "beta was promoted without authenticated marked Frobenius rows")
    require(linkage.get("status") == "FAIL_AS_STATED_BASE_FIELD_TYPE_MISMATCH"
            and "cyclic cubic Galois extension of Q" in str(linkage.get("global_side", ""))
            and "relative over Q(zeta3)" in str(linkage.get("kummer_side", "")),
            "receipt does not reject the ill-typed linkage")

    bridge = receipt.get("arithmetic_bridge", {})
    require(bridge.get("status") == "NOT_EMITTED_BLOCKED_UNKNOWN"
            and bridge.get("galois_generators") == []
            and bridge.get("image_rows") == []
            and bridge.get("image_to_A_witness") == []
            and bridge.get("A_to_image_witness") == [],
            "receipt emitted unsupported arithmetic bridge data")
    first_missing = arithmetic.get("first_missing_datum", {})
    require(first_missing.get("code")
            == "IDX3-JOINT-MARKED-FROBENIUS-ROWS-AND-BASEFIELD-DIAGRAM-MISSING",
            "receipt first missing datum mismatch")

    require(manifest.get("schema") == "d972-idx3-arithmetic-execution-manifest/v2"
            and manifest.get("status") == "COMPLETED_BLOCKED_UNKNOWN_ARITHMETIC_SELECTION"
            and manifest.get("checker_or_checker_output_read") is False,
            "producer manifest independence/status mismatch")

    return {
        "receipt_path": str(receipt_path),
        "receipt_sha256": receipt_hash,
        "receipt_bytes": len(receipt_bytes),
        "manifest_path": str(manifest_path),
        "manifest_sha256": manifest_hash,
        "manifest_bytes": len(manifest_bytes),
        "status": status,
        "selected_candidate": None,
        "producer_to_checker_candidate_ids": producer_to_checker_id,
        "finite_survivor_producer_ids": sorted(cc_producer_ids),
        "finite_survivor_checker_ids": sorted(producer_to_checker_id[x]
                                               for x in cc_producer_ids),
        "beta": "2_supported_but_not_marked_or_promoted",
        "linkage_status": linkage.get("status"),
        "repair_payload_statuses": {
            label: contract[label].get("status")
            for label in ("i", "ii", "iii", "iv", "v", "vi")
        },
    }


def public_result(state: dict[str, Any], receipt_audit: dict[str, Any] | None,
                  failure: str | None) -> dict[str, Any]:
    return {
        "schema": "d972-idx3-arithmetic-crosscheck/v2",
        "checker_independence": {
            "imports_search_helpers": False,
            "imports_producer": False,
            "semantic_source_sha256": state.get("hashes", {}).get("semantic_source"),
            "frozen_artifact_sha256": state.get("hashes", {}).get("artifact"),
        },
        "finite_reconstruction": state.get("metrics"),
        "candidate_census": state.get("candidate_records"),
        "surviving_candidate_ids": sorted(
            subgroup_id(group) for group in state.get("cc_candidates", [])),
        "canary_c1": state.get("canary_c1"),
        "semantic_audit": {
            "datum_index3_kernel_equivalence": "FALSE_NONNORMAL_SUBGROUPS_OMITTED",
            "datum_d_equals_1_implies_324_contradiction": "FALSE",
            "datum_complex_conjugation_m8": "FALSE_CORRECT_IS_M17_EMPTY_WORD",
            "beta_conflict": {
                "disclosed_datum_candidate": "2",
                "frozen_P_K9U_1_candidate": "3",
                "status": "UNRESOLVED_WITHOUT_EXACT_MARKED_FIELD_CERTIFICATE",
            },
            "proposed_linkage": {
                "status": "REJECTED_BASE_FIELD_AND_CONJUGATION_MISMATCH",
                "reason": (
                    "global PGammaL(2,8)/PSL(2,8)=C3 gives a cyclic cubic over Q; "
                    "Q(zeta3,cuberoot(beta))/Q is S3 for rational noncube beta, "
                    "and complex conjugation acts by inversion on its Kummer C3"
                ),
                "frobenius_samples_can_repair_type_error": False,
            },
            "ruling_970_scope_required": True,
        },
        "receipt_audit": receipt_audit,
        "all_checks_pass": failure is None,
        "cross_checked_finite_census": failure is None and receipt_audit is not None,
        "cross_checked_arithmetic_payload": False,
        "verified": False,
        "terminal": (
            "CHECKER_READY_AWAITING_IMMUTABLE_RECEIPT_MANIFEST"
            if failure is None and receipt_audit is None else
            "FINITE_INDEX3_CENSUS_CROSS_CHECKED_ARITHMETIC_SELECTION_BLOCKED_UNKNOWN"
            if failure is None else "FAIL_CLOSED"
        ),
        "first_failure": failure,
    }


def write_report(path: Path, result: dict[str, Any]) -> None:
    metrics = result.get("finite_reconstruction") or {}
    lines = [
        "# D972 / IDX3 arithmetic v2 independent checker report",
        "",
        f"- terminal: `{result['terminal']}`",
        f"- all checker assertions pass: `{result['all_checks_pass']}`",
        f"- finite index-3 census cross-checked: `{result['cross_checked_finite_census']}`",
        f"- arithmetic payload cross-checked: `{result['cross_checked_arithmetic_payload']}`",
        f"- verified (Lean): `{result['verified']}`",
        "",
        "## Frozen finite reconstruction",
        "",
        f"- group order: {metrics.get('group_order')}",
        f"- multiplication pairs closed: {metrics.get('closure_pairs')}",
        f"- `dim Hom(X,C3)`: {metrics.get('hom_x_c3_dimension')}",
        f"- normal index-3 kernels: {metrics.get('normal_index3_count')}",
        f"- epimorphisms `X -> S3`: {metrics.get('s3_surjection_count')}",
        f"- distinct nonnormal index-3 subgroups: {metrics.get('nonnormal_index3_count')}",
        f"- full two-component projection candidates: {metrics.get('full_component_projection_count')}",
        f"- after exact m=17 complex conjugation: {metrics.get('full_projection_plus_cc_count')}",
        "",
        "## Fail-closed semantic findings",
        "",
        "1. Index-three subgroups are not exhausted by kernels `X -> C3`; that only covers normal subgroups.",
        "2. The datum's `d=1 => 324 impossible` canary is false: 12 nonnormal order-324 subgroups exist.",
        "3. Complex conjugation is the m=17 empty-word row, not m=8.",
        "4. Beta=2 conflicts with frozen P-K9U-1 beta=3 and needs an exact marked field certificate.",
        "5. The proposed global C3/Kummer linkage is rejected by base-field and conjugation type.",
        "",
    ]
    audit = result.get("receipt_audit")
    if isinstance(audit, dict):
        lines += [
            "## Immutable producer binding",
            "",
            f"- receipt SHA-256: `{audit.get('receipt_sha256')}` ({audit.get('receipt_bytes')} bytes)",
            f"- manifest SHA-256: `{audit.get('manifest_sha256')}` ({audit.get('manifest_bytes')} bytes)",
            f"- producer finite survivors: `{audit.get('finite_survivor_producer_ids')}`",
            f"- checker finite survivors: `{audit.get('finite_survivor_checker_ids')}`",
            f"- repair (i)-(vi): `{audit.get('repair_payload_statuses')}`",
            f"- linkage gate: `{audit.get('linkage_status')}`",
            "",
        ]
    if result.get("first_failure"):
        lines += ["## First failure", "", str(result["first_failure"]), ""]
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if (args.receipt is None) != (args.manifest is None):
        parser.error("--receipt and --manifest must be supplied together")

    state: dict[str, Any] = {}
    receipt_audit: dict[str, Any] | None = None
    failure: str | None = None
    try:
        state = reconstruct()
        if args.receipt is not None and args.manifest is not None:
            receipt_audit = check_receipt(
                state, args.receipt.resolve(), args.manifest.resolve())
    except (CheckFailure, OSError, ValueError, KeyError, TypeError) as exc:
        failure = f"{type(exc).__name__}: {exc}"

    result = public_result(state, receipt_audit, failure)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(canonical_json(result) + b"\n")
    if args.report is not None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        write_report(args.report, result)
    print(json.dumps({
        "terminal": result["terminal"],
        "all_checks_pass": result["all_checks_pass"],
        "output": str(args.output),
        "first_failure": result["first_failure"],
    }, sort_keys=True))
    return 0 if failure is None else 1


if __name__ == "__main__":
    sys.exit(main())

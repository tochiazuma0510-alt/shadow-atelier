#!/usr/bin/env python3
"""Independent checker for the finite p=3 separation receipt.

The producer quotient is built from the canonical current-rho presentation
of U (and its raw 161-generator index-32 Schreier presentation).  This
checker reconstructs that presentation, reconstructs all 140 raw A.18
coface relators from the frozen 28 seed rows, and evaluates both families in
the *original* run receipt's PC quotient.  The receipt is the immutable
``d972-b4-u-anupq-kernel/v2`` artifact; raw A.18 rows are deliberately
replayed here rather than trusted as producer metadata.  A nonidentity raw
A.18 row while every canonical RS relator is identity proves only the finite
noncontainment
L_A18 <= L_rho is false; no global B4 claim is made here.

The checker never imports or executes the GAP producer.  ``--selftest`` is a
small schema/negative-fixture test and does not build the presentation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
WORDS_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
RAW_RS_SHA = "29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e"
NORM_RS_SHA = "f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8"
A18_F6_SHA = "1f0cacaa20ab8474245f30568469de807b5877b2ca7dd0d6668c9b8956750722"
A18_RS_SHA = "69051cb81bbda5859e98b9f7fe63b785072c3bd0a01d5e042c310fb8e1b37685"
C9_FUNCTIONAL_SHA = "6550f0530b14a2abf95b5bd36ab69c1e21df22a9f44c04debbc971014c7c451f"

RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
GEN_BITS = (1, 2, 4, 8, 16, 31)
SEED_COUNT = 28
A18_COUNT = 140
RS_GENERATORS = 161
RS_RELATORS = 5056
NORM_COUNT = 972
EXPECTED_A18_BAD = 47
RUN_ID = 31956732848
ARTIFACT_ID = 9266157301
RUN_RECEIPT_SHA = "3f0b220c8dee87b6313bc7d3e4889d87610b0109e92b562db481fc2eba774d01"

A18_MAPS = (
    ("123", ((1,), (4,))),
    ("234", ((4,), (6,))),
    ("12,3,4", ((2, 4), (6,))),
    ("1,23,4", ((1, 2), (5, 6))),
    ("1,2,34", ((1,), (4, 5))),
)

FIRST_MAP = "12,3,4"
FIRST_MAP_INDEX = 3
FIRST_SEED_INDEX = 5
FIRST_ROW_INDEX = (FIRST_MAP_INDEX - 1) * SEED_COUNT + FIRST_SEED_INDEX
FIRST_RS = [
    37, 29, -161, -1, -101, -40, -29, -37, 40, 101, 1, -111,
    -97, -40, -29, -37, -101, -147, -157, -1, 40, 101, 1, -111,
    -97, -40, -29, -37, -101, -147, -157, -1,
]
FIRST_IMAGE = [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]


def cjson(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def free_reduce(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word: list[int] | tuple[int, ...]) -> list[int]:
    return [-letter for letter in reversed(word)]


def transversal() -> list[list[int]]:
    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def toggle(mask: int, bit: int) -> int:
    if bit == 31:
        return 31 - mask
    return mask - bit if mask // bit % 2 else mask + bit


def build_raw_rs(relators: list[list[int]]) -> tuple[list[list[int]], dict[tuple[int, int], int]]:
    reps = transversal()
    pair_id: dict[tuple[int, int], int] = {}
    next_id = 0
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            raw = reps[mask] + [gen] + inverse_word(reps[toggle(mask, bit)])
            if free_reduce(raw):
                next_id += 1
                pair_id[(mask, gen)] = next_id
            else:
                pair_id[(mask, gen)] = 0
    if next_id != RS_GENERATORS:
        raise ValueError("raw Schreier generator count drift")

    def rewrite(word: list[int], start: int) -> list[int]:
        mask = start
        result: list[int] = []
        for letter in word:
            gen = abs(letter)
            bit = GEN_BITS[gen - 1]
            if letter > 0:
                ident = pair_id[(mask, gen)]
                if ident:
                    result.append(ident)
                mask = toggle(mask, bit)
            else:
                mask = toggle(mask, bit)
                ident = pair_id[(mask, gen)]
                if ident:
                    result.append(-ident)
        if mask != start:
            raise ValueError("word does not close in C2^5")
        return free_reduce(result)

    result: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            result.append(rewrite(relator, start))
    result = [row for row in result if row]
    if len(result) != RS_RELATORS:
        raise ValueError("raw Schreier relator count drift")
    return result, pair_id


def rewrite_at_zero(word: list[int], pair_id: dict[tuple[int, int], int]) -> list[int]:
    mask = 0
    result: list[int] = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
            ident = pair_id[(mask, gen)]
            if ident:
                result.append(ident)
            mask = toggle(mask, bit)
        else:
            mask = toggle(mask, bit)
            ident = pair_id[(mask, gen)]
            if ident:
                result.append(-ident)
    if mask != 0:
        raise ValueError("A.18 word is not in the index-32 kernel")
    return free_reduce(result)


def rho_word(word: list[int]) -> list[int]:
    result: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        result.extend(image if letter > 0 else inverse_word(image))
    return free_reduce(result)


def exact_norm(word: list[int]) -> list[int]:
    jword: list[int] = []
    for letter in word:
        if abs(letter) == 1:
            jword.append(1 if letter > 0 else -1)
        elif abs(letter) == 2:
            jword.append(4 if letter > 0 else -4)
        else:
            raise ValueError("F2 norm alphabet drift")
    orbit: list[list[int]] = []
    current = free_reduce(jword)
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    result: list[int] = []
    for current in reversed(orbit):
        result = free_reduce(result + current)
    return result


def substitute_a18(seed: list[int], left: tuple[int, ...], right: tuple[int, ...]) -> list[int]:
    result: list[int] = []
    for letter in seed:
        if abs(letter) == 1:
            image = list(left)
        elif abs(letter) == 4:
            image = list(right)
        else:
            raise ValueError("A.18 seed alphabet drift")
        result.extend(image if letter > 0 else inverse_word(image))
    return free_reduce(result)


def load_and_replay(input_path: Path, words_path: Path) -> dict[str, Any]:
    input_bytes = input_path.read_bytes()
    if sha_bytes(input_bytes) != SOURCE_SHA:
        raise ValueError("canonical input SHA drift")
    source = json.loads(input_bytes.decode("utf-8"))
    if (source.get("schema") != "d972-b4-p2-magnus-input/v2" or
            len(source.get("all_relators", [])) != 158 or
            tuple(tuple(row) for row in source.get("rho_words", [])) != RHO or
            source.get("all_relators_sha256") != RELATOR_SHA):
        raise ValueError("canonical input contract drift")
    relators = [[int(x) for x in row] for row in source["all_relators"]]
    if sha(relators) != RELATOR_SHA:
        raise ValueError("canonical relator digest drift")

    word_bytes = words_path.read_bytes()
    if sha_bytes(word_bytes) != WORDS_SHA:
        raise ValueError("word artifact SHA drift")
    words = json.loads(word_bytes.decode("utf-8"))
    if (words.get("schema") != "d972-b4-word-key-artifact/v1" or
            words.get("count") != NORM_COUNT or
            words.get("canonical_bytes_sha256") != sha(words["rows"])):
        raise ValueError("word artifact contract drift")
    f2_rows: list[list[int]] = []
    for row in words["rows"]:
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word artifact row shape drift")
        f2_rows.append([int(x) for x in row[2]])
    norms = [exact_norm(row) for row in f2_rows]
    if sha(norms) != NORM_SHA:
        raise ValueError("norm digest drift")

    raw_rows, pair_id = build_raw_rs(relators)
    norm_rows = [rewrite_at_zero(norm, pair_id) for norm in norms]
    if sha(raw_rows) != RAW_RS_SHA or sha(norm_rows) != NORM_RS_SHA:
        raise ValueError("canonical raw RS digest drift")

    seeds = relators[18:46]
    if len(seeds) != SEED_COUNT:
        raise ValueError("A.18 seed count drift")
    a18_f6: list[list[int]] = []
    a18_meta: list[dict[str, Any]] = []
    for map_index, (name, (left, right)) in enumerate(A18_MAPS, 1):
        for seed_index, seed in enumerate(seeds, 1):
            word = substitute_a18(seed, left, right)
            rs_word = rewrite_at_zero(word, pair_id)
            a18_f6.append(word)
            a18_meta.append({
                "map_name": name,
                "map_index": map_index,
                "seed_index": seed_index,
                "row_index": (map_index - 1) * SEED_COUNT + seed_index,
                "f6_word": word,
                "rs_word": rs_word,
            })
    if len(a18_f6) != A18_COUNT or len(a18_meta) != A18_COUNT:
        raise ValueError("A.18 row count drift")
    if sha(a18_f6) != A18_F6_SHA or sha([row["rs_word"] for row in a18_meta]) != A18_RS_SHA:
        raise ValueError("A.18 replay digest drift")
    return {
        "relators": raw_rows,
        "norms": norm_rows,
        "pair_id": pair_id,
        "a18": a18_meta,
    }


def coords_to_word(coords: list[int]) -> list[int]:
    result: list[int] = []
    for index, exponent in enumerate(coords, 1):
        result.extend([index] * exponent)
    return result


def pc_contract(
    orders: list[int], power: Any, conjugates: Any,
) -> tuple[list[list[int]], dict[tuple[int, int], list[int]]]:
    dimension = len(orders)
    if not isinstance(power, list) or len(power) != dimension or not isinstance(conjugates, list):
        raise ValueError("PC relation shape drift")

    def vector(value: Any, label: str) -> list[int]:
        if (not isinstance(value, list) or len(value) != dimension or
                any(not isinstance(x, int) or x < 0 or x >= orders[i]
                    for i, x in enumerate(value))):
            raise ValueError(f"{label} coordinate drift")
        return [int(x) for x in value]

    power_rows = [vector(row, "power") for row in power]
    for index, row in enumerate(power_rows):
        if any(row[i] != 0 for i in range(index + 1)):
            raise ValueError("power tail drift")
    expected = {(i, j) for i in range(2, dimension + 1) for j in range(1, i)}
    conjugate_rows: dict[tuple[int, int], list[int]] = {}
    for row in conjugates:
        if (not isinstance(row, list) or len(row) != 3 or
                not isinstance(row[0], int) or not isinstance(row[1], int)):
            raise ValueError("conjugate relation shape drift")
        pair = (row[0], row[1])
        if pair in conjugate_rows or pair not in expected:
            raise ValueError("conjugate relation index drift")
        value = vector(row[2], "conjugate")
        if any(value[i] != 0 for i in range(pair[0] - 1)) or value[pair[0] - 1] != 1:
            raise ValueError("conjugate tail drift")
        conjugate_rows[pair] = value
    if set(conjugate_rows) != expected:
        raise ValueError("conjugate relation coverage drift")
    return power_rows, conjugate_rows


def pc_normalize(
    word: list[int], orders: list[int], power: list[list[int]],
    conjugates: dict[tuple[int, int], list[int]],
) -> list[int]:
    sequence = list(word)
    dimension = len(orders)
    if any(not isinstance(x, int) or not 1 <= x <= dimension for x in sequence):
        raise ValueError("PC word alphabet drift")
    for _ in range(1_000_000):
        changed = False
        for position in range(len(sequence) - 1):
            left, right = sequence[position:position + 2]
            if left > right:
                tail = coords_to_word(conjugates[(left, right)])
                sequence[position:position + 2] = [right] + tail
                changed = True
                break
        if changed:
            continue
        for position, generator in enumerate(sequence):
            index = generator - 1
            order = orders[index]
            run = 0
            while position + run < len(sequence) and sequence[position + run] == generator:
                run += 1
            if run >= order:
                sequence[position:position + order] = coords_to_word(power[index])
                changed = True
                break
        if not changed:
            result = [0] * dimension
            for generator in sequence:
                result[generator - 1] += 1
            if any(result[i] >= orders[i] for i in range(dimension)):
                raise ValueError("PC normal form order drift")
            return result
    raise ValueError("PC collection did not terminate")


def pc_inverse_generator(
    index: int, orders: list[int], power: list[list[int]], memo: dict[int, list[int]],
) -> list[int]:
    if index in memo:
        return memo[index]
    tail = coords_to_word(power[index])
    inverse_tail: list[int] = []
    for generator in reversed(tail):
        inverse_tail.extend(pc_inverse_generator(generator - 1, orders, power, memo))
    result = [index + 1] * (orders[index] - 1) + inverse_tail
    memo[index] = result
    return result


def pc_inverse_word(
    word: list[int], orders: list[int], power: list[list[int]], memo: dict[int, list[int]],
) -> list[int]:
    result: list[int] = []
    for generator in reversed(word):
        result.extend(pc_inverse_generator(generator - 1, orders, power, memo))
    return result


def pc_evaluate(
    word: list[int], images: list[list[int]], orders: list[int],
    power: list[list[int]], conjugates: dict[tuple[int, int], list[int]],
) -> list[int]:
    sequence: list[int] = []
    memo: dict[int, list[int]] = {}
    for letter in word:
        image = images[abs(letter) - 1]
        image_word = coords_to_word(image)
        if letter > 0:
            sequence.extend(image_word)
        else:
            sequence.extend(pc_inverse_word(image_word, orders, power, memo))
    return pc_normalize(sequence, orders, power, conjugates)


def derive_c9_functionals(
    images: list[list[int]], orders: list[int],
    power: list[list[int]], conjugates: dict[tuple[int, int], list[int]],
) -> list[list[int]] | None:
    """Derive K-generator -> C9^r coefficients from an abelian PCGS.

    A relative-order-9 PC generator is one C9 basis coordinate.  A pair of
    order-3 generators with g_i^3=g_j contributes g_i=e_k and g_j=3e_k.
    Any nonabelian PCGS returns None; the generic collector remains the
    verifier for that class.  This makes the class-2 C9^10 certificate a
    compact linear replay while retaining the authenticated PC relation gate.
    """
    dimension = len(orders)
    unit = lambda left: [1 if i == left else 0 for i in range(dimension)]
    if any(conjugates[pair] != unit(pair[0] - 1) for pair in conjugates):
        return None
    pc_to_c9: list[list[int]] = [[0] * 10 for _ in range(dimension)]
    used: set[int] = set()
    pairs: list[tuple[int, int]] = []
    for i, order in enumerate(orders):
        if i in used:
            continue
        if order == 9:
            pairs.append((i, -1))
            used.add(i)
            continue
        if order != 3:
            return None
        tail = [j for j, value in enumerate(power[i]) if value]
        if len(tail) == 1 and power[i][tail[0]] == 1 and tail[0] > i:
            j = tail[0]
            if orders[j] != 3 or j in used:
                return None
            pairs.append((i, j))
            used.add(i)
            used.add(j)
        else:
            return None
    if len(pairs) != 10 or len(used) != dimension:
        return None
    for coordinate, (i, j) in enumerate(pairs):
        pc_to_c9[i][coordinate] = 1
        if j >= 0:
            pc_to_c9[j][coordinate] = 3
    result = [[0] * 10 for _ in range(RS_GENERATORS)]
    for generator, image in enumerate(images):
        for pc_index, exponent in enumerate(image):
            for coordinate in range(10):
                result[generator][coordinate] = (
                    result[generator][coordinate] + exponent * pc_to_c9[pc_index][coordinate]
                ) % 9
    return result


def c9_evaluate(word: list[int], functionals: list[list[int]]) -> list[int]:
    result = [0] * len(functionals[0])
    for letter in word:
        row = functionals[abs(letter) - 1]
        sign = 1 if letter > 0 else -1
        for coordinate, value in enumerate(row):
            result[coordinate] = (result[coordinate] + sign * value) % 9
    return result


def validate_first(
    first: Any, defect: dict[str, Any], expected_image_length: int,
) -> None:
    if not isinstance(first, dict):
        raise ValueError("A.18 first-defect record absent")
    for key, value in {
        "map_name": defect["map_name"],
        "map_index": defect["map_index"],
        "seed_index": defect["seed_index"],
        "row_index": defect["row_index"],
        "rs_word": defect["rs_word"],
        "image": defect["image"],
    }.items():
        if first.get(key) != value:
            raise ValueError(f"A.18 first-defect {key} drift")
    if len(first["image"]) != expected_image_length or not any(first["image"]):
        raise ValueError("A.18 first image is not a nonidentity PC vector")


def verify(receipt_path: Path, input_path: Path, words_path: Path) -> dict[str, Any]:
    replay = load_and_replay(input_path, words_path)
    receipt_bytes = receipt_path.read_bytes()
    receipt = json.loads(receipt_bytes.decode("utf-8"))
    if sha_bytes(receipt_bytes) != RUN_RECEIPT_SHA:
        raise ValueError("run 31956732848 receipt SHA drift")
    if receipt.get("schema") != "d972-b4-u-anupq-kernel/v2":
        raise ValueError("ANUPQ receipt schema drift")
    if receipt.get("status") != "UNKNOWN_P3_BOUNDED":
        raise ValueError("ANUPQ receipt status drift")
    expected_top = {
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": WORDS_SHA,
        "norm_original_sha256": NORM_SHA,
        "raw_rs_relators_sha256": RAW_RS_SHA,
        "norm_rs_sha256": NORM_RS_SHA,
        "norm_count": NORM_COUNT,
        "quotient_prime": 3,
        "p_quotient_bound": 4096,
    }
    for key, value in expected_top.items():
        if receipt.get(key) != value:
            raise ValueError(f"receipt {key} drift")
    expected_basis = {
        "basis_id": "regular_c2^5_mask_transversal_v1",
        "coset_count": 32,
        "original_generator_count": 6,
        "rs_generator_count": RS_GENERATORS,
        "rs_relator_count": RS_RELATORS,
        "gen_bits": list(GEN_BITS),
        "transversal": transversal(),
    }
    if receipt.get("basis_contract") != expected_basis:
        raise ValueError("raw Schreier basis contract drift")

    classes = receipt.get("classes")
    if not isinstance(classes, list) or [row.get("class") for row in classes] != [2, 3]:
        raise ValueError("class 2/3 receipt coverage drift")
    if receipt.get("requested_classes") != [2, 3] or receipt.get("completed_classes") != [2, 3]:
        raise ValueError("class request/completion drift")

    defects: list[dict[str, Any]] = []
    for row in classes:
        if not isinstance(row, dict) or row.get("status") != "ALLPASS":
            raise ValueError("class status drift")
        orders = row.get("pcgs_relative_orders")
        images = row.get("quotient_generator_images")
        if not isinstance(orders, list) or not orders or not all(isinstance(x, int) and x > 0 for x in orders):
            raise ValueError("PCGS order drift")
        if not isinstance(images, list) or len(images) != RS_GENERATORS:
            raise ValueError("quotient generator image basis drift")
        if row.get("order") != math.prod(orders):
            raise ValueError("finite quotient order drift")
        for image in images:
            if (not isinstance(image, list) or len(image) != len(orders) or
                    any(not isinstance(x, int) or x < 0 or x >= orders[i]
                        for i, x in enumerate(image))):
                raise ValueError("quotient generator image coordinate drift")
        power, conjugates = pc_contract(
            orders, row.get("pcgs_power_relations"), row.get("pcgs_conjugate_relations"))
        zero = [0] * len(orders)
        c9_functionals = derive_c9_functionals(images, orders, power, conjugates)
        if row["class"] == 2 and c9_functionals is None:
            raise ValueError("class-2 receipt is not authenticated C9^10")
        if c9_functionals is not None:
            if sha(c9_functionals) != C9_FUNCTIONAL_SHA:
                raise ValueError("derived C9 functional digest drift")
            supplied = row.get("c9_functionals")
            if supplied is not None and supplied != c9_functionals:
                raise ValueError("derived C9 functional drift")
            evaluate = lambda word: c9_evaluate(word, c9_functionals)
            zero = [0] * 10
        else:
            evaluate = lambda word: pc_evaluate(word, images, orders, power, conjugates)

        canonical_bad = []
        for index, relator in enumerate(replay["relators"], 1):
            image = evaluate(relator)
            if image != zero:
                canonical_bad.append((index, image))
        if canonical_bad:
            raise ValueError(f"quotient map fails canonical RS relator {canonical_bad[0][0]}")
        if row.get("canonical_bad_count", 0) != 0:
            raise ValueError("canonical bad-count receipt drift")
        if row.get("bad_count") != 0 or row.get("first_defect") is not None:
            raise ValueError("canonical norm all-pass receipt drift")

        a18_bad: list[dict[str, Any]] = []
        for meta in replay["a18"]:
            image = evaluate(meta["rs_word"])
            if image != zero:
                a18_bad.append({
                    "map_name": meta["map_name"],
                    "map_index": meta["map_index"],
                    "seed_index": meta["seed_index"],
                    "row_index": meta["row_index"],
                    "rs_word": meta["rs_word"],
                    "image": image,
                })
        raw_a18 = row.get("raw_a18")
        if not a18_bad:
            raise ValueError("replayed quotient has no raw A.18 defect")
        if isinstance(raw_a18, dict):
            if raw_a18.get("count") != A18_COUNT or raw_a18.get("bad_count") != len(a18_bad):
                raise ValueError("optional raw A.18 receipt drift")
            validate_first(raw_a18.get("first_defect"), a18_bad[0], len(orders))
        elif raw_a18 is not None:
            raise ValueError("raw A.18 receipt shape drift")
        if c9_functionals is not None:
            expected_c9_first = [0, 4] + [0] * 8
            first_c9 = c9_evaluate(replay["a18"][FIRST_ROW_INDEX - 1]["rs_word"], c9_functionals)
            if first_c9 != expected_c9_first:
                raise ValueError("C9 first witness drift")
            if isinstance(raw_a18, dict) and raw_a18["first_defect"].get("c9_image") not in (None, first_c9):
                raise ValueError("receipt C9 first image drift")
        defects.append({
            "class": row["class"],
            "map_name": a18_bad[0]["map_name"],
            "seed_index": a18_bad[0]["seed_index"],
            "row_index": a18_bad[0]["row_index"],
            "rs_word": a18_bad[0]["rs_word"],
            "image": a18_bad[0]["image"],
            "bad_count": len(a18_bad),
            "a18_rows_replayed": A18_COUNT,
        })

    if len(defects) != 2:
        raise ValueError("class-2/class-3 raw A.18 coverage drift")
    if any(item["bad_count"] != EXPECTED_A18_BAD for item in defects):
        raise ValueError("run-specific raw A.18 bad count drift")
    if any(item["map_name"] != FIRST_MAP or item["seed_index"] != FIRST_SEED_INDEX or
           item["row_index"] != FIRST_ROW_INDEX or item["rs_word"] != FIRST_RS
           for item in defects):
        raise ValueError("run-specific first witness drift")
    return {
        "schema": "d972-b4-a18-pquotient-check/v1",
        "status": "A18_NORMAL_CLOSURE_NONCONTAINMENT_CROSSCHECKED",
        "interpretation": "finite quotient of canonical rho presentation separates raw A.18",
        "receipt_schema": receipt["schema"],
        "run_id": RUN_ID,
        "artifact_id": ARTIFACT_ID,
        "raw_rs_generators": RS_GENERATORS,
        "raw_rs_relators": RS_RELATORS,
        "a18_count": A18_COUNT,
        "classes": defects,
        "source_sha256": SOURCE_SHA,
        "a18_rs_sha256": A18_RS_SHA,
        "receipt_sha256": RUN_RECEIPT_SHA,
    }


def selftest() -> None:
    if len(FIRST_RS) != 32 or len(FIRST_IMAGE) != 20:
        raise AssertionError("fixture shape drift")
    if FIRST_ROW_INDEX != 61 or FIRST_MAP_INDEX != 3:
        raise AssertionError("fixture index drift")
    if A18_COUNT != len(A18_MAPS) * SEED_COUNT:
        raise AssertionError("A.18 count arithmetic drift")
    probe = {"map_name": FIRST_MAP, "map_index": 3, "seed_index": 5,
             "row_index": 61, "rs_word": FIRST_RS, "image": FIRST_IMAGE}
    validate_first(probe, probe, len(FIRST_IMAGE))
    forged = dict(probe, rs_word=list(reversed(FIRST_RS)))
    try:
        validate_first(forged, probe, len(FIRST_IMAGE))
    except ValueError:
        pass
    else:
        raise AssertionError("forged first witness accepted")
    print("D972_B4_A18_PQUOTIENT_V1_SELFTEST_PASS")
    print("D972_B4_A18_PQUOTIENT_V1_FINAL_MARKER")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--input", type=Path,
                        default=Path("search/certs/d972_b4_p2_magnus_input_v2_20260816.json"))
    parser.add_argument("--words", type=Path,
                        default=Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    if args.receipt is None:
        parser.error("--receipt is required unless --selftest is used")
    result = verify(args.receipt.resolve(), args.input.resolve(), args.words.resolve())
    encoded = json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.resolve().write_text(encoded, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Independent checker for ``d972_b4_rho_inner_audit_v1.py``.

No producer code is imported.  The checker reloads the pinned JSON, rebuilds
the exact six-generator rho-norms, evaluates the presentation and the
obstruction word in the explicit C2^5 quotient, and compares every receipt
field that carries the conclusion.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
RHO_SHA = "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
EPI = (1, 2, 4, 8, 16, 31)
RHO = (
    (-6, -5, -3),
    (3,),
    (5,),
    (-3, -2, -1),
    (-5, -4, -1),
    (1,),
)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def byte_digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def reduce_word(word: list[int]) -> list[int]:
    stack: list[int] = []
    for letter in word:
        if letter == 0 or abs(letter) > 6:
            raise ValueError("F6 alphabet drift")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def apply_rho(word: list[int]) -> list[int]:
    result: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        result.extend(image)
    return reduce_word(result)


def norm_from_seed(seed: list[int]) -> list[int]:
    base: list[int] = []
    for letter in seed:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("F2 seed alphabet drift")
        base.append(letter if abs(letter) == 1 else (4 if letter > 0 else -4))
    orbit: list[list[int]] = []
    current = reduce_word(base)
    for _ in range(5):
        orbit.append(current)
        current = apply_rho(current)
    result: list[int] = []
    for current in reversed(orbit):
        result = reduce_word(result + current)
    return result


def image(word: list[int]) -> int:
    value = 0
    for letter in word:
        if letter == 0 or abs(letter) > 6:
            raise ValueError("epi alphabet drift")
        value ^= EPI[abs(letter) - 1]
    return value


def seed_image(word: list[int]) -> int:
    value = 0
    for letter in word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("seed alphabet drift")
        value ^= EPI[0 if abs(letter) == 1 else 3]
    return value


def key_digest(keys: list[Any]) -> str:
    return hashlib.sha256(("\n".join(sorted(map(str, keys))) + "\n").encode()).hexdigest()


def fail(message: str) -> None:
    raise ValueError(message)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    source_path = args.input.resolve()
    raw = source_path.read_bytes()
    if byte_digest(raw) != SOURCE_SHA:
        fail("source SHA drift")
    source = json.loads(raw.decode("utf-8"))
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        fail("source schema drift")
    relators = source.get("all_relators")
    seeds = source.get("roof_words")
    rho = source.get("rho_words")
    if not isinstance(relators, list) or len(relators) != 158:
        fail("relator count drift")
    if not isinstance(seeds, list) or len(seeds) != 972:
        fail("seed count drift")
    if rho != [list(row) for row in RHO]:
        fail("rho word drift")
    if source.get("rho_words_source") != "universal_v2_canonical":
        fail("rho source drift")
    if digest(relators) != RELATOR_SHA or source.get("all_relators_sha256") != RELATOR_SHA:
        fail("relator digest drift")
    if digest(rho) != RHO_SHA:
        fail("rho digest drift")
    if digest(seeds) != ROOF_SHA or source.get("roof_words_sha256") != ROOF_SHA:
        fail("roof digest drift")
    if source.get("target_key_digest") != TARGET_SHA or key_digest(source.get("target_keys", [])) != TARGET_SHA:
        fail("target-key digest drift")

    relators = [reduce_word([int(x) for x in word]) for word in relators]
    seeds = [[int(x) for x in word] for word in seeds]
    norms = [norm_from_seed(seed) for seed in seeds]
    if digest(norms) != NORM_SHA:
        fail("norm digest drift")

    relator_images = [image(word) for word in relators]
    seed_images = [seed_image(word) for word in seeds]
    norm_images = [image(word) for word in norms]
    if any(relator_images) or any(seed_images) or any(norm_images):
        fail("C2^5 zero-image gate failed")

    rho_images = [image(list(word)) for word in RHO]
    deltas = [rho_images[i] ^ EPI[i] for i in range(6)]
    first = next((i for i, value in enumerate(deltas) if value), None)
    if first is None:
        fail("no inner obstruction")
    difference_word = list(RHO[first]) + [-(first + 1)]
    if image(difference_word) != deltas[first]:
        fail("obstruction word image drift")

    rho5 = []
    rho5_lengths = []
    for generator in range(1, 7):
        word = [generator]
        for _ in range(5):
            word = apply_rho(word)
        rho5.append(image(word))
        rho5_lengths.append(len(word))
    if rho5 != list(EPI):
        fail("rho^5 quotient gate failed")

    bad_orbit_relators = 0
    orbit = relators
    for _ in range(5):
        bad_orbit_relators += sum(image(word) != 0 for word in orbit)
        orbit = [apply_rho(word) for word in orbit]
    if bad_orbit_relators:
        fail("rho orbit relator gate failed")

    receipt_raw = args.receipt.resolve().read_bytes()
    receipt = json.loads(receipt_raw.decode("utf-8"))
    if receipt.get("schema") != "d972-b4-rho-inner-audit/v1":
        fail("receipt schema drift")
    expected = {
        "status": "FALSE_INNER_FINITE_QUOTIENT",
        "source_sha256": SOURCE_SHA,
        "relator_digest": RELATOR_SHA,
        "rho_digest": RHO_SHA,
        "roof_seed_digest": ROOF_SHA,
        "exact_norm_digest": NORM_SHA,
        "relator_count": 158,
        "roof_seed_count": 972,
        "exact_norm_count": 972,
        "epi": "C2^5_additive",
        "epi_generator_masks": list(EPI),
        "relator_epi_zero_count": 158,
        "roof_seed_epi_zero_count": 972,
        "exact_norm_epi_zero_count": 972,
        "rho_epi_images": rho_images,
        "rho_delta_masks": deltas,
        "rho5_epi_images": rho5,
        "rho5_word_lengths": rho5_lengths,
        "rho_orbit_relator_bad_count": bad_orbit_relators,
        "inner_obstruction_nonzero": True,
        "all_972_norms_zero_in_epi": True,
    }
    for key, value in expected.items():
        if receipt.get(key) != value:
            fail(f"receipt field drift: {key}")
    obstruction = receipt.get("first_inner_obstruction")
    expected_obstruction = {
        "generator_index": first + 1,
        "generator_word": [first + 1],
        "rho_word": list(RHO[first]),
        "difference_word_rho_g_times_g_inverse": difference_word,
        "generator_image_mask": EPI[first],
        "rho_image_mask": rho_images[first],
        "difference_image_mask": deltas[first],
    }
    if obstruction != expected_obstruction:
        fail("receipt obstruction drift")
    print(json.dumps({
        "status": "CROSSCHECK_PASS_FALSE_INNER",
        "generator": first + 1,
        "difference_image_mask": deltas[first],
        "exact_norm_digest": NORM_SHA,
        "relator_digest": RELATOR_SHA,
        "rho_digest": RHO_SHA,
        "all_972_norms_zero_in_epi": True,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

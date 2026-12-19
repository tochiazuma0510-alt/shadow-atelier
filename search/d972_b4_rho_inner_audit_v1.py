#!/usr/bin/env python3
"""Audit the proposed inner-realisation of the canonical order-five rho.

This is a deliberately small, proof-producing negative test.  It binds the
canonical six-generator presentation, the canonical rho, and the 972 frozen
roof seeds by their public digests.  The explicit epimorphism

    g_i |-> (1, 2, 4, 8, 16, 31)_i in C2^5

is checked on every presentation relator.  If rho were conjugation by an
element of U, its image in every abelian quotient would be the identity.
The receipt records the first exact word for which the pinned epimorphism
separates rho(g_i) from g_i.  Thus the proposed telescoping identity cannot
be used for these data.  The 972 exact rho-norms are independently rebuilt
and their digest is pinned as an audit binding; their C2^5 images are also
recorded.

The checker is intentionally a separate non-importing implementation:
``check_d972_b4_rho_inner_audit_v1.py``.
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
EPI_MASKS = (1, 2, 4, 8, 16, 31)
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


def sha_value(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def free_reduce(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if letter == 0 or abs(letter) > 6:
            raise ValueError("signed F6 word alphabet drift")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        out.extend(image)
    return free_reduce(out)


def exact_norm(seed: list[int]) -> list[int]:
    """Build rho^4(seed)...rho(seed)seed in the six-generator alphabet."""
    marked: list[int] = []
    for letter in seed:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof seed is not an F2 word")
        # The two F2 generators are k12=g1 and k23=g4 in the U display.
        marked.append(letter if abs(letter) == 1 else (4 if letter > 0 else -4))
    current = free_reduce(marked)
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    result: list[int] = []
    for current in reversed(orbit):
        result = free_reduce(result + current)
    return result


def epi_image(word: list[int]) -> int:
    image = 0
    for letter in word:
        if letter == 0 or abs(letter) > 6:
            raise ValueError("epi word alphabet drift")
        # Every element of C2^5 is its own inverse, so signs disappear.
        image ^= EPI_MASKS[abs(letter) - 1]
    return image


def seed_epi_image(seed: list[int]) -> int:
    image = 0
    for letter in seed:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof seed alphabet drift")
        image ^= EPI_MASKS[0 if abs(letter) == 1 else 3]
    return image


def target_digest(keys: list[Any]) -> str:
    return hashlib.sha256(("\n".join(sorted(map(str, keys))) + "\n").encode()).hexdigest()


def load_input(path: Path) -> tuple[dict[str, Any], list[list[int]], list[list[int]], list[list[int]]]:
    raw = path.read_bytes()
    if sha_bytes(raw) != SOURCE_SHA:
        raise ValueError("canonical P2 source SHA drift")
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("P2 schema drift")
    relators = obj.get("all_relators")
    seeds = obj.get("roof_words")
    rho = obj.get("rho_words")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    if not isinstance(seeds, list) or len(seeds) != 972:
        raise ValueError("roof count drift")
    if rho != [list(row) for row in RHO]:
        raise ValueError("canonical rho drift")
    if obj.get("rho_words_source") != "universal_v2_canonical":
        raise ValueError("rho source drift")
    if obj.get("relator_count") != 158 or obj.get("roof_count") != 972:
        raise ValueError("count metadata drift")
    if sha_value(relators) != RELATOR_SHA or obj.get("all_relators_sha256") != RELATOR_SHA:
        raise ValueError("relator digest drift")
    if sha_value(rho) != RHO_SHA:
        raise ValueError("rho digest drift")
    if sha_value(seeds) != ROOF_SHA or obj.get("roof_words_sha256") != ROOF_SHA:
        raise ValueError("roof seed digest drift")
    if obj.get("target_key_digest") != TARGET_SHA or target_digest(obj.get("target_keys", [])) != TARGET_SHA:
        raise ValueError("target-key digest drift")
    checked_relators = [free_reduce([int(x) for x in word]) for word in relators]
    checked_seeds = [[int(x) for x in word] for word in seeds]
    return obj, checked_relators, checked_seeds, [list(row) for row in rho]


def build_receipt(input_path: Path) -> dict[str, Any]:
    obj, relators, seeds, _ = load_input(input_path)
    norms = [exact_norm(seed) for seed in seeds]
    if sha_value(norms) != NORM_SHA:
        raise ValueError("exact norm digest drift")

    relator_images = [epi_image(word) for word in relators]
    seed_images = [seed_epi_image(word) for word in seeds]
    norm_images = [epi_image(word) for word in norms]
    if any(relator_images) or any(seed_images) or any(norm_images):
        raise ValueError("pinned C2^5 evaluation is not all zero")

    rho_images = [epi_image(list(word)) for word in RHO]
    delta_masks = [rho_images[i] ^ EPI_MASKS[i] for i in range(6)]
    first = next((i for i, delta in enumerate(delta_masks) if delta), None)
    if first is None:
        raise ValueError("inner obstruction unexpectedly vanished")
    difference_word = list(RHO[first]) + [-(first + 1)]
    if epi_image(difference_word) != delta_masks[first]:
        raise ValueError("difference-word evaluation drift")

    # rho^5 is checked as an exact free-word substitution, then evaluated in Q.
    rho5_images: list[int] = []
    rho5_lengths: list[int] = []
    for generator in range(1, 7):
        word = [generator]
        for _ in range(5):
            word = rho_word(word)
        rho5_lengths.append(len(word))
        rho5_images.append(epi_image(word))
    if rho5_images != list(EPI_MASKS):
        raise ValueError("rho^5 does not close in the pinned quotient")

    # This also records that the relator kernel remains stable under the five
    # displayed rho substitutions after projection to the finite quotient.
    orbit_relator_bad: list[int] = []
    current_relators = relators
    for orbit_step in range(5):
        for index, word in enumerate(current_relators):
            if epi_image(word) != 0:
                orbit_relator_bad.append((orbit_step * 158) + index + 1)
        current_relators = [rho_word(word) for word in current_relators]
    if orbit_relator_bad:
        raise ValueError("rho orbit does not preserve the finite-quotient relator test")

    first_record = {
        "generator_index": first + 1,
        "generator_word": [first + 1],
        "rho_word": list(RHO[first]),
        "difference_word_rho_g_times_g_inverse": difference_word,
        "generator_image_mask": EPI_MASKS[first],
        "rho_image_mask": rho_images[first],
        "difference_image_mask": delta_masks[first],
    }
    return {
        "schema": "d972-b4-rho-inner-audit/v1",
        "status": "FALSE_INNER_FINITE_QUOTIENT",
        "conclusion": "canonical rho is not conjugation by any t in U",
        "proof_level": "CANDIDATE_CROSSCHECKED_BY_INDEPENDENT_CHECKER",
        "source_sha256": sha_bytes(input_path.read_bytes()),
        "relator_digest": RELATOR_SHA,
        "rho_digest": RHO_SHA,
        "roof_seed_digest": ROOF_SHA,
        "exact_norm_digest": NORM_SHA,
        "relator_count": len(relators),
        "roof_seed_count": len(seeds),
        "exact_norm_count": len(norms),
        "epi": "C2^5_additive",
        "epi_generator_masks": list(EPI_MASKS),
        "relator_epi_zero_count": sum(x == 0 for x in relator_images),
        "roof_seed_epi_zero_count": sum(x == 0 for x in seed_images),
        "exact_norm_epi_zero_count": sum(x == 0 for x in norm_images),
        "rho_epi_images": rho_images,
        "rho_delta_masks": delta_masks,
        "rho5_epi_images": rho5_images,
        "rho5_word_lengths": rho5_lengths,
        "rho_orbit_relator_bad_count": len(orbit_relator_bad),
        "first_inner_obstruction": first_record,
        "inner_obstruction_nonzero": True,
        "all_972_norms_zero_in_epi": all(x == 0 for x in norm_images),
        "note": (
            "An inner automorphism induces the identity on every abelian quotient. "
            "The displayed difference word has nonzero C2^5 image, so the "
            "(jt)^5 t^-5 telescoping route is unavailable; zero norm images in "
            "this quotient do not prove the norms trivial in U."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    receipt = build_receipt(args.input.resolve())
    args.output.resolve().write_bytes(cjson(receipt) + b"\n")
    print(json.dumps({
        "status": receipt["status"],
        "generator": receipt["first_inner_obstruction"]["generator_index"],
        "difference_image_mask": receipt["first_inner_obstruction"]["difference_image_mask"],
        "exact_norm_digest": receipt["exact_norm_digest"],
        "relator_digest": receipt["relator_digest"],
        "rho_digest": receipt["rho_digest"],
        "roof_zero_count": receipt["exact_norm_epi_zero_count"],
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

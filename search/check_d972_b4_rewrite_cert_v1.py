#!/usr/bin/env python3
"""Replay exact B4-B van Kampen/rewrite certificates.

This checker is deliberately independent of GAP, KBMAG, and the producer
``d972_b4_kbmag_v2.py``.  It reconstructs the 972 six-generator pentagon
norm words, validates the 158 original U-relators, and then replays a supplied
certificate one elementary move at a time.

The certificate format is intentionally proof-producing rather than a list of
opaque normal forms.  A row has an ``index`` and ``steps``.  Each step contains
an operation and the complete resulting ``after`` word.  The checker derives
that word itself and rejects any mismatch.  The legal operations are:

``cancel``
    Delete an adjacent inverse pair.
``delete_relator``
    Delete a contiguous cyclic conjugate of a relator, or of its inverse.
``insert_relator``
    Insert such a word at a specified position.

Every move is followed by free reduction.  Thus a passing certificate is a
direct sequence of equalities in the presentation, and does not rely on
confluence or on the soundness of a derived KBMAG rule.  No certificate is
currently bundled; without one this command intentionally reports UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


TARGET_DIGEST = (
    "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
)
TUPLE_DIGEST = (
    "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
)
NORMALIZED_ROWS_DIGEST = (
    "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
)
RELATOR_DIGEST = (
    "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
)
NORM_DIGEST = (
    "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
)

# rho on the six free generators of K(0,5), as signed free words.
RHO = (
    (-6, -5, -3),
    (3,),
    (5,),
    (-3, -2, -1),
    (-5, -4, -1),
    (1,),
)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def check_word(word: Any, *, name: str) -> list[int]:
    if not isinstance(word, list):
        raise ValueError(f"{name} is not a list")
    result: list[int] = []
    for letter in word:
        if not is_int(letter) or letter == 0 or abs(letter) > 6:
            raise ValueError(f"{name} contains a non-F6 signed letter")
        result.append(letter)
    return result


def free_reduce(word: list[int]) -> list[int]:
    result: list[int] = []
    for letter in check_word(word, name="free word"):
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def rho_word(word: list[int]) -> list[int]:
    expanded: list[int] = []
    for letter in check_word(word, name="rho input"):
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-item for item in reversed(image)]
        expanded.extend(image)
    return free_reduce(expanded)


def exact_norm(f2_word: list[int]) -> list[int]:
    jword: list[int] = []
    for letter in f2_word:
        if not is_int(letter) or letter == 0 or abs(letter) > 2:
            raise ValueError("roof row is not a signed F2 word")
        if abs(letter) == 1:
            jword.append(1 if letter > 0 else -1)
        else:
            jword.append(4 if letter > 0 else -4)
    jword = free_reduce(jword)
    orbit: list[list[int]] = []
    current = jword
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    result: list[int] = []
    for current in reversed(orbit):
        result = free_reduce(result + current)
    return result


def load_word_rows(path: Path) -> tuple[list[list[Any]], list[int]]:
    with path.open(encoding="utf-8") as handle:
        artifact = json.load(handle)
    if not isinstance(artifact, dict):
        raise ValueError("word artifact root is not an object")
    if artifact.get("schema") != "d972-b4-word-key-artifact/v1":
        raise ValueError("word artifact schema drift")
    if artifact.get("count") != 972:
        raise ValueError("word artifact count drift")
    if artifact.get("source_target_key_digest") != TARGET_DIGEST:
        raise ValueError("word artifact target digest drift")
    if artifact.get("frozen_tuple_sha256") != TUPLE_DIGEST:
        raise ValueError("word artifact tuple digest drift")
    rows = artifact.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("word artifact row count drift")
    if artifact.get("canonical_bytes_sha256") != sha(rows):
        raise ValueError("word artifact raw-row digest drift")

    normalized: list[list[Any]] = []
    legacy: list[int] = []
    for index, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError(f"word row {index} shape drift")
        m, key, word = row
        if word == "":
            if index not in (0, 891):
                raise ValueError(f"unexpected legacy empty row {index}")
            legacy.append(index)
            word = []
        if not is_int(m) or not isinstance(key, list):
            raise ValueError(f"word row {index} metadata drift")
        normalized.append([m, key, check_word(word, name=f"word row {index}")])
    if sha(normalized) != NORMALIZED_ROWS_DIGEST:
        raise ValueError("corrected normalized-row digest drift")
    return normalized, legacy


def load_relators(path: Path) -> list[list[int]]:
    with path.open(encoding="utf-8") as handle:
        artifact = json.load(handle)
    if not isinstance(artifact, dict):
        raise ValueError("relator artifact root is not an object")
    if artifact.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator artifact schema drift")
    if artifact.get("count") != 158:
        raise ValueError("relator artifact count drift")
    relators = artifact.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count/list drift")
    checked = [check_word(word, name=f"relator {i + 1}")
               for i, word in enumerate(relators)]
    if sha(checked) != RELATOR_DIGEST:
        raise ValueError("relator digest drift")
    if artifact.get("canonical_bytes_sha256") != RELATOR_DIGEST:
        raise ValueError("relator artifact digest binding drift")
    return checked


def relator_variant(relator: list[int], rotation: Any,
                    inverse: Any) -> list[int]:
    if not is_int(rotation) or not 0 <= rotation < len(relator):
        raise ValueError("relator rotation is out of range")
    if not isinstance(inverse, bool):
        raise ValueError("relator inverse must be boolean")
    rotated = relator[rotation:] + relator[:rotation]
    if inverse:
        return [-item for item in reversed(rotated)]
    return rotated


def require_position(value: Any, length: int, *, name: str) -> int:
    if not is_int(value) or not 0 <= value <= length:
        raise ValueError(f"{name} is out of range")
    return value


def replay_step(current: list[int], step: Any,
                relators: list[list[int]], *, row_index: int,
                step_index: int) -> list[int]:
    if not isinstance(step, dict):
        raise ValueError(f"row {row_index} step {step_index} is not an object")
    kind = step.get("op")
    candidate = list(current)
    if kind == "cancel":
        position = require_position(step.get("position"), len(candidate) - 1,
                                    name="cancel position")
        if candidate[position + 1] != -candidate[position]:
            raise ValueError(
                f"row {row_index} step {step_index} is not an inverse pair"
            )
        del candidate[position:position + 2]
    elif kind in ("delete_relator", "insert_relator"):
        relator_index = step.get("relator")
        if (not is_int(relator_index) or
                not 1 <= relator_index <= len(relators)):
            raise ValueError(f"row {row_index} step {step_index} relator index")
        token = relator_variant(
            relators[relator_index - 1], step.get("rotation", 0),
            step.get("inverse", False)
        )
        position = require_position(step.get("position"), len(candidate),
                                    name="relator position")
        if kind == "delete_relator":
            end = position + len(token)
            if end > len(candidate) or candidate[position:end] != token:
                raise ValueError(
                    f"row {row_index} step {step_index} relator mismatch"
                )
            del candidate[position:end]
        else:
            candidate[position:position] = token
    else:
        raise ValueError(f"row {row_index} step {step_index} has unknown op")

    reduced = free_reduce(candidate)
    expected = check_word(step.get("after"),
                          name=f"row {row_index} step {step_index} after")
    if expected != reduced:
        raise ValueError(f"row {row_index} step {step_index} after mismatch")
    return reduced


def verify_certificate(path: Path, norms: list[list[int]],
                       relators: list[list[int]], *, legacy: list[int]) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        certificate = json.load(handle)
    if not isinstance(certificate, dict):
        raise ValueError("certificate root is not an object")
    if certificate.get("schema") != "d972-b4-b-van-kampen/v1":
        raise ValueError("certificate schema drift")
    if certificate.get("count") != 972:
        raise ValueError("certificate count drift")
    if certificate.get("normalized_rows_sha256") != NORMALIZED_ROWS_DIGEST:
        raise ValueError("certificate normalized-row digest drift")
    if certificate.get("roof_norm_words_sha256") != NORM_DIGEST:
        raise ValueError("certificate norm digest drift")
    if certificate.get("relator_digest") != RELATOR_DIGEST:
        raise ValueError("certificate relator digest drift")
    rows = certificate.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("certificate row count drift")

    by_index: dict[int, Any] = {}
    total_steps = 0
    for row in rows:
        if not isinstance(row, dict) or not is_int(row.get("index")):
            raise ValueError("certificate row index shape drift")
        index = row["index"]
        if not 0 <= index < 972 or index in by_index:
            raise ValueError("certificate row index set drift")
        steps = row.get("steps")
        if not isinstance(steps, list):
            raise ValueError(f"certificate row {index} steps is not a list")
        by_index[index] = steps
        total_steps += len(steps)
    if set(by_index) != set(range(972)):
        raise ValueError("certificate does not cover all 972 rows")

    for index in range(972):
        current = list(norms[index])
        for step_index, step in enumerate(by_index[index]):
            current = replay_step(current, step, relators,
                                  row_index=index, step_index=step_index)
        if current != []:
            raise ValueError(f"certificate row {index} does not end at identity")

    if legacy:
        status = "B4_B_SIDE_CROSSCHECKED_EXPLORATORY_CERTIFICATE"
        global_status = "UNKNOWN_FINAL_ARTIFACT_LEGACY_EMPTY_ROWS"
    else:
        status = "B4_B_SIDE_CROSSCHECKED_CERTIFICATE"
        global_status = "B4_B_PROVED_BY_REPLAY"
    return {
        "certificate_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "status": status,
        "global_b_status": global_status,
        "certificate_rows": 972,
        "total_steps": total_steps,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--word-artifact", type=Path, required=True)
    parser.add_argument("--relator-artifact", type=Path, required=True)
    parser.add_argument("--certificate", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)

    rows, legacy = load_word_rows(args.word_artifact.resolve())
    relators = load_relators(args.relator_artifact.resolve())
    norms = [exact_norm(row[2]) for row in rows]
    if sha(norms) != NORM_DIGEST:
        raise SystemExit("exact six-generator norm digest drift")
    result: dict[str, Any] = {
        "schema": "d972-b4-rewrite-cert-independent-check/v1",
        "status": "UNKNOWN_NO_REWRITE_CERTIFICATE",
        "global_b_status": "UNKNOWN",
        "row_count": len(rows),
        "relator_count": len(relators),
        "legacy_empty_row_indices": legacy,
        "normalized_rows_sha256": sha(rows),
        "roof_norm_words_sha256": sha(norms),
        "relator_digest": RELATOR_DIGEST,
        "certificate_schema": "d972-b4-b-van-kampen/v1",
        "proof_model": (
            "free cancellation plus insertion/deletion of cyclic conjugates "
            "of the 158 original relators"
        ),
    }
    if args.certificate:
        result["certificate"] = verify_certificate(
            args.certificate.resolve(), norms, relators, legacy=legacy
        )
        result["status"] = result["certificate"]["status"]
        result["global_b_status"] = result["certificate"]["global_b_status"]
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

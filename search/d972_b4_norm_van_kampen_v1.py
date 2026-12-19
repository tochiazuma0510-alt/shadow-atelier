#!/usr/bin/env python3
"""Produce direct van Kampen traces for exact six-generator norm words.

The reducer is a deterministic Dehn-style search.  Every replacement of a
long cyclic-relator segment is encoded as one legal insertion of a cyclic
conjugate (followed by the checker’s mandatory free reduction).  No GAP or
KBMAG normal form is used.  If a row does not reduce to the empty word, it is
left out of the terminal certificate and the result remains UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RELATORS = ROOT / "ci" / "out" / "d972_b4_u_relators_v1.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word: list[int]) -> list[int]:
    return [-x for x in reversed(word)]


def relator_variant(relator: list[int], rotation: int, inverse: bool) -> list[int]:
    rotated = relator[rotation:] + relator[:rotation]
    return inverse_word(rotated) if inverse else rotated


def exact_norm(f2_word: list[int]) -> list[int]:
    current = reduce_word([(1 if x > 0 else -1) if abs(x) == 1 else
                           (4 if x > 0 else -4) for x in f2_word])
    rho = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        expanded: list[int] = []
        for letter in current:
            image = list(rho[abs(letter) - 1])
            if letter < 0:
                image = inverse_word(image)
            expanded.extend(image)
        current = reduce_word(expanded)
    out: list[int] = []
    for item in reversed(orbit):
        out = reduce_word(out + item)
    return out


def load_relators(path: Path) -> list[list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1" or obj.get("count") != 158:
        raise ValueError("relator schema/count drift")
    relators = [[int(x) for x in word] for word in obj["relators"]]
    if digest(relators) != RELATOR_SHA or obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("relator digest drift")
    return relators


def load_norms(path: Path) -> tuple[list[list[Any]], list[list[int]], str]:
    raw = path.read_bytes()
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-word-key-artifact/v1" or obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if obj.get("source_target_key_digest") != TARGET_SHA or obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word artifact pin drift")
    rows = obj.get("rows")
    normalized: list[list[Any]] = []
    for row in rows:
        m, key, word = row
        normalized.append([m, key, [] if word == "" else [int(x) for x in word]])
    if len(normalized) != 972 or digest(normalized) != ROWS_SHA:
        raise ValueError("normalized rows digest drift")
    norms = [exact_norm(row[2]) for row in normalized]
    if digest(norms) != NORM_SHA:
        raise ValueError("norm digest drift")
    return normalized, norms, hashlib.sha256(raw).hexdigest()


def variant_table(relators: list[list[int]]) -> list[tuple[int, int, bool, list[int]]]:
    out: list[tuple[int, int, bool, list[int]]] = []
    for ri, relator in enumerate(relators):
        for rotation in range(len(relator)):
            for inverse in (False, True):
                out.append((ri, rotation, inverse, relator_variant(relator, rotation, inverse)))
    return out


def dehn_step(word: list[int], variants: list[tuple[int, int, bool, list[int]]]) -> tuple[list[int], dict[str, Any]] | None:
    best: tuple[tuple[int, int, int, int, int], list[int], tuple[int, int, bool, list[int]], int] | None = None
    for position in range(len(word)):
        for ri, rotation, inverse, variant in variants:
            threshold = len(variant) // 2 + 1
            max_len = min(len(variant), len(word) - position)
            for length in range(max_len, threshold - 1, -1):
                if word[position:position + length] == variant[:length]:
                    key = (-length, ri, rotation, int(inverse), position)
                    if best is None or key < best[0]:
                        best = (key, list(word[position:position + length]),
                                (ri, rotation, inverse, variant), position)
                    break
    if best is None:
        return None
    _key, token, entry, position = best
    ri, rotation, inverse, variant = entry
    rest = variant[len(token):]
    replacement = inverse_word(rest)
    new_word = reduce_word(word[:position] + replacement + word[position + len(token):])
    if not rest:
        step = {"op": "delete_relator", "relator": ri + 1,
                "rotation": rotation, "inverse": inverse, "position": position}
    else:
        # Insert inverse(variant) immediately before token; free reduction
        # cancels inverse(token) against the existing token.
        step = {"op": "insert_relator", "relator": ri + 1,
                "rotation": rotation, "inverse": not inverse, "position": position}
    step["after"] = new_word
    return new_word, step


def reduce_with_trace(word: list[int], variants: list[tuple[int, int, bool, list[int]]], limit: int) -> list[dict[str, Any]] | None:
    current = list(word)
    steps: list[dict[str, Any]] = []
    for _ in range(limit):
        if not current:
            return steps
        result = dehn_step(current, variants)
        if result is None:
            return None
        current, step = result
        steps.append(step)
    return steps if not current else None


def one_insertion_then_dehn(word: list[int], variants: list[tuple[int, int, bool, list[int]]],
                             limit: int) -> list[dict[str, Any]] | None:
    """Try one relator insertion whose boundary cancellation shortens word."""
    for position in range(len(word) + 1):
        for ri, rotation, inverse, variant in variants:
            candidate = reduce_word(word[:position] + variant + word[position:])
            if len(candidate) >= len(word):
                continue
            tail = reduce_with_trace(candidate, variants, limit)
            if tail is not None:
                return [{"op": "insert_relator", "relator": ri + 1,
                         "rotation": rotation, "inverse": inverse,
                         "position": position, "after": candidate}] + tail
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--step-limit", type=int, default=1000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators = load_relators(args.relators.resolve())
    rows, norms, raw_sha = load_norms(args.word_artifact.resolve())
    variants = variant_table(relators)
    traces: list[list[dict[str, Any]] | None] = []
    for index, word in enumerate(norms):
        trace = reduce_with_trace(word, variants, args.step_limit)
        traces.append(trace)
        if index % 50 == 0:
            print("B4_B_DEHN_ROW", index, "pass=" + str(trace is not None), flush=True)
    passed = [i for i, trace in enumerate(traces) if trace is not None]
    unique = {tuple(word) for word in norms}
    unique_passed = {tuple(norms[i]) for i in passed}
    cert_rows = [{"index": i, "steps": traces[i]} for i in passed]
    result = {
        "schema": "d972-b4-norm-van-kampen/v1",
        "status": "B4_B_SIDE_DIRECT_REPLAY_CANDIDATE" if len(unique_passed) >= 486 else "UNKNOWN_DEHN_INCOMPLETE",
        "relator_sha256": RELATOR_SHA,
        "word_artifact_raw_sha256": raw_sha,
        "normalized_rows_sha256": ROWS_SHA,
        "roof_norm_words_sha256": NORM_SHA,
        "target_key_digest": TARGET_SHA,
        "frozen_tuple_sha256": TUPLE_SHA,
        "relator_count": len(relators), "norm_count": len(norms),
        "unique_norm_count": len(unique), "passed_row_count": len(passed),
        "passed_unique_norm_count": len(unique_passed),
        "shortest_norm_length": min((len(x) for x in norms if x), default=0),
        "shortest_passed_rows": [i for i in passed if norms[i] and len(norms[i]) == min(len(x) for x in norms if x)],
        "certificate_rows": cert_rows,
        "proof_model": "free cancellation plus insertion/deletion of cyclic conjugates of original relators",
        "proof_level": "DIRECT_VAN_KAMPEN_REPLAY_REQUIRED",
    }
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("status", "passed_row_count", "passed_unique_norm_count", "shortest_passed_rows")}, sort_keys=True))
    return 0 if result["passed_unique_norm_count"] >= 486 else 2


if __name__ == "__main__":
    raise SystemExit(main())

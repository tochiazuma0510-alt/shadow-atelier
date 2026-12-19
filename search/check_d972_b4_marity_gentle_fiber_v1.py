#!/usr/bin/env python3
"""Fail-closed boundary for the 972 B3-gentle reduction fibers.

This checker deliberately has no import from a GAP producer or from the
word-key producer.  It independently pins the archived 972 source rows and
the structured target keys.  It then requires the *typed* missing input for a
fiber computation: a B3 quotient extension (images of sigma_1,sigma_2) and a
lossless embedding/evaluator for every target.  A PB3-only action is not
silently treated as a B3 action.

The current direct-v3 artifact supplies PB3 -> GM^20 on 720 points.  It does
not supply those two extension maps, so the normal command must terminate
with BLOCKED_MISSING_TYPED_B3_EXTENSION, never ALLPASS or ZERO_FIBER.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"

SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
WORDS_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ROW_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"

KEY_RE = re.compile(r"^\((-?\d+);(-?\d+(?:,-?\d+){5});(\d+(?:,\d+){8})\)$")


class MissingTypedExtension(RuntimeError):
    pass


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha_bytes(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha_json(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def parse_key(text: str) -> list[Any]:
    match = KEY_RE.fullmatch(text)
    if match is None:
        raise ValueError(f"malformed frozen target key: {text!r}")
    m = int(match.group(1))
    middle = [int(x) for x in match.group(2).split(",")]
    perm = [int(x) for x in match.group(3).split(",")]
    if sorted(perm) != list(range(1, 10)):
        raise ValueError("target key permutation is not S9")
    return [m, [[middle[0], middle[1]], [middle[2], middle[3]],
                [middle[4], middle[5]]], perm]


def row_parts(row: Any) -> tuple[int, list[Any], list[int]]:
    if not isinstance(row, list) or len(row) != 3:
        raise ValueError("word artifact row shape")
    m, key, word = row
    if type(m) is not int or not isinstance(key, list) or not isinstance(word, list):
        raise ValueError("word artifact row types")
    if any(type(x) is not int or x == 0 or abs(x) > 2 for x in word):
        raise ValueError("word artifact is not a signed F2 word")
    return m, key, word


def load_frozen_rows() -> dict[str, Any]:
    if sha_bytes(SOURCE) != SOURCE_SHA:
        raise ValueError("p2 source byte digest drift")
    if sha_bytes(WORDS) != WORDS_SHA:
        raise ValueError("word artifact byte digest drift")
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    words = json.loads(WORDS.read_text(encoding="utf-8"))
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("p2 source schema")
    if source.get("roof_count") != 972 or len(source.get("roof_words", [])) != 972:
        raise ValueError("source roof count")
    if len(source.get("target_keys", [])) != 972:
        raise ValueError("source target count")
    if source.get("roof_words_sha256") != ROOF_SHA:
        raise ValueError("declared roof digest")
    if sha_json(source["roof_words"]) != ROOF_SHA:
        raise ValueError("computed roof digest")
    # The source stores printable keys; the archived word artifact stores the
    # lossless structured equivalent.  This is the exact bridge we can check
    # without assuming any N3 or B3 action.
    parsed_keys = [parse_key(x) for x in source["target_keys"]]
    if words.get("schema") != "d972-b4-word-key-artifact/v1" or words.get("count") != 972:
        raise ValueError("word artifact schema/count")
    if words.get("source_target_key_digest") != TARGET_SHA:
        raise ValueError("declared target digest")
    rows = words.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("word artifact rows")
    if words.get("canonical_bytes_sha256") != ROW_SHA or sha_json(rows) != ROW_SHA:
        raise ValueError("word artifact rows digest")
    structured_keys: list[list[Any]] = []
    artifact_words: list[list[int]] = []
    for i, row in enumerate(rows):
        m, key, word = row_parts(row)
        if key != parsed_keys[i] or m != parsed_keys[i][0]:
            raise ValueError(f"target key/structured row mismatch at {i}")
        if word != source["roof_words"][i]:
            raise ValueError(f"roof word mismatch at {i}")
        structured_keys.append(key)
        artifact_words.append(word)
    if sha_json(structured_keys) != TUPLE_SHA:
        raise ValueError("structured target tuple digest")
    return {
        "source": source,
        "words": words,
        "target_keys": parsed_keys,
        "roof_words": artifact_words,
        "count": 972,
        "source_sha256": SOURCE_SHA,
        "word_artifact_sha256": WORDS_SHA,
        "roof_words_sha256": ROOF_SHA,
        "target_key_sha256": TARGET_SHA,
        "tuple_sha256": TUPLE_SHA,
        "rows_sha256": ROW_SHA,
    }


def permutation(values: Any, degree: int, label: str) -> None:
    if (not isinstance(values, list) or len(values) != degree or
            any(type(x) is not int for x in values) or
            sorted(values) != list(range(1, degree + 1))):
        raise ValueError(f"{label} is not a lossless degree-{degree} permutation")


def load_n3(path: Path) -> dict[str, Any]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-marity-phaseb1-direct/v3":
        raise ValueError("N3 artifact schema")
    if obj.get("status") != "DIRECT_20_BLOCK_TYPED" or obj.get("degree") != 720:
        raise ValueError("N3 artifact is not the direct degree-720 PB3 object")
    if obj.get("source_marking") != ["x12", "x13", "x23"]:
        raise ValueError("N3 source marking")
    if obj.get("target_marking") != ["X", "X^-1Y^-1", "Y"]:
        raise ValueError("N3 target marking")
    if obj.get("typing_boundary", {}).get("M_B4_stable") is True:
        raise ValueError("forged M.B4_stable assertion")
    arrays = obj.get("generator_arrays")
    if not isinstance(arrays, list) or len(arrays) != 3:
        raise ValueError("N3 generator array count")
    for i, values in enumerate(arrays, 1):
        permutation(values, 720, f"N3 generator {i}")
    return obj


def require_typed_extension(n3: dict[str, Any], count: int) -> None:
    extension = n3.get("b3_extension")
    if not isinstance(extension, dict):
        raise MissingTypedExtension(
            "missing b3_extension: require sigma_images, PB3 relator replay, "
            "and target evaluators before equations (2.18)/(2.19)")
    sigma = extension.get("sigma_images")
    if not isinstance(sigma, list) or len(sigma) != 2:
        raise MissingTypedExtension("b3_extension.sigma_images must contain sigma_1,sigma_2")
    for i, values in enumerate(sigma, 1):
        permutation(values, 720, f"sigma_{i}")
    targets = extension.get("target_rows")
    if not isinstance(targets, list) or len(targets) != count:
        raise MissingTypedExtension("b3_extension.target_rows must cover all 972 targets")
    required = {"index", "m", "f_image_720", "hexagon_218", "hexagon_219",
                "charming", "onto", "settled", "derived_representative"}
    for i, row in enumerate(targets):
        if not isinstance(row, dict) or not required.issubset(row):
            raise MissingTypedExtension(f"target row {i} lacks full typed fiber fields")
        permutation(row["f_image_720"], 720, f"target row {i} f_image_720")
    if extension.get("status") != "FULL_TYPED_B3_EXTENSION":
        raise MissingTypedExtension("b3_extension status is not FULL_TYPED_B3_EXTENSION")


def check(path: Path) -> dict[str, Any]:
    frozen = load_frozen_rows()
    n3 = load_n3(path)
    try:
        require_typed_extension(n3, frozen["count"])
    except MissingTypedExtension as exc:
        result = {
            "status": "BLOCKED_MISSING_TYPED_B3_EXTENSION",
            "count": frozen["count"],
            "reason": str(exc),
            "source_target_key_sha256": frozen["target_key_sha256"],
            "roof_words_sha256": frozen["roof_words_sha256"],
            "required": [
                "B3 quotient sigma_1,sigma_2 permutation images",
                "full PB3/B3 relator replay and N3 B3-normality gate",
                "lossless target f embedding into the B3 quotient",
                "per-row (2.18),(2.19), charming, onto, settled, derived fields",
            ],
        }
        print(json.dumps(result, sort_keys=True))
        raise SystemExit(2)
    # A future extension is still not accepted merely for shape.  Its
    # independent checker must provide explicit Boolean/equation results.
    raise ValueError("typed extension present but independent equation replay is not implemented in v1")


def selftest() -> None:
    frozen = load_frozen_rows()
    if frozen["count"] != 972 or not frozen["roof_words"]:
        raise AssertionError("frozen 972 inventory selftest")
    try:
        require_typed_extension({"schema": "x"}, 972)
    except MissingTypedExtension:
        print("D972_B4_MARITY_GENTLE_FIBER_V1_SELFTEST_PASS")
        return
    raise AssertionError("missing-extension gate did not fail closed")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--n3-artifact", type=Path)
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    if args.n3_artifact is None:
        parser.error("--n3-artifact is required unless --selftest is used")
    check(args.n3_artifact)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"D972_B4_MARITY_GENTLE_FIBER_V1_FAIL_CLOSED: {exc}", file=sys.stderr)
        raise SystemExit(2)

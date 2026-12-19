#!/usr/bin/env python3
"""Regenerate the pinned P2 input with the authoritative universal rho.

The original v1 JSON is retained unchanged.  Its ``rho_words`` field used
componentwise negatives in forward order for inverse products; the universal
presentation requires the reversed signed inverse.  Relator, roof, and
target-key rows are copied byte-for-byte semantically and their public
digests must remain unchanged.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

OLD_SOURCE_SHA = "caef3c6735678e1b87bc427791d4c96474d6a4c566d4078a8fafd89742c7d2c8"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
LEGACY_RHO = [[-3, -5, -6], [3], [5], [-1, -2, -3], [-1, -4, -5], [1]]
CANONICAL_RHO = [[-6, -5, -3], [3], [5], [-3, -2, -1], [-5, -4, -1], [1]]


def compact(value: object) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode()


def sha(value: object) -> str:
    return hashlib.sha256(compact(value)).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    source = args.input.resolve()
    source_bytes = source.read_bytes()
    obj = json.loads(source_bytes.decode("utf-8"))
    if obj.get("schema") != "d972-b4-p2-magnus-input/v1":
        raise ValueError("legacy P2 schema drift")
    source_sha = hashlib.sha256(source_bytes).hexdigest()
    if source_sha != OLD_SOURCE_SHA:
        raise ValueError(f"legacy P2 source SHA drift: {source_sha}")
    if obj.get("rho_words") != LEGACY_RHO:
        raise ValueError("legacy P2 rho field is not the known stale spelling")
    if obj.get("relator_count") != 158 or len(obj.get("all_relators", [])) != 158:
        raise ValueError("relator count drift")
    if obj.get("roof_count") != 972 or len(obj.get("roof_words", [])) != 972:
        raise ValueError("roof count drift")
    if len(obj.get("target_keys", [])) != 972:
        raise ValueError("target-key count drift")
    if obj.get("all_relators_sha256") != RELATOR_SHA or sha(obj["all_relators"]) != RELATOR_SHA:
        raise ValueError("relator digest drift")
    if obj.get("roof_words_sha256") != ROOF_SHA or sha(obj["roof_words"]) != ROOF_SHA:
        raise ValueError("roof digest drift")
    if obj.get("target_key_digest") != TARGET_SHA:
        raise ValueError("target digest metadata drift")
    if hashlib.sha256(("\n".join(sorted(map(str, obj["target_keys"]))) + "\n").encode()).hexdigest() != TARGET_SHA:
        raise ValueError("target digest rows drift")

    # Preserve the frozen source bytes outside the edited metadata block.  The
    # mixed newline spelling here is intentional: it reproduces the canonical
    # repository v2 artifact byte-for-byte, including its audited SHA.
    rho_at = source_bytes.index(b'  "rho_words": [')
    roof_words_at = source_bytes.index(b'  "roof_words": [', rho_at)
    old_block = source_bytes[rho_at:roof_words_at]
    new_block = (
        b'  "rho_words": [\n'
        b'    [\n      -6,\n      -5,\n      -3\n    ],\r\n'
        b'    [\r\n      3\r\n    ],\r\n'
        b'    [\r\n      5\r\n    ],\n'
        b'    [\n      -3,\n      -2,\n      -1\n    ],\n'
        b'    [\n      -5,\n      -4,\n      -1\n    ],\r\n'
        b'    [\r\n      1\r\n    ]\n'
        b'  ],\n  "rho_words_source": "universal_v2_canonical",\n'
        b'  "roof_count": 972,\n'
    )
    raw = source_bytes.replace(
        b'"schema": "d972-b4-p2-magnus-input/v1"',
        b'"schema": "d972-b4-p2-magnus-input/v2"', 1
    ).replace(old_block, new_block, 1)
    raw = raw.replace(
        b'  "schema": "d972-b4-p2-magnus-input/v2",\r\n',
        b'  "schema": "d972-b4-p2-magnus-input/v2",\n', 1
    )
    if old_block == b"" or old_block == new_block:
        raise ValueError("rho block replacement failed")
    args.output.resolve().write_bytes(raw)
    corrected = json.loads(raw.decode("utf-8"))
    print(json.dumps({
        "status": "CORRECTED_P2_RHO_INPUT_WRITTEN",
        "schema": corrected["schema"],
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "legacy_source_sha256": source_sha,
        "rho_words_sha256": sha(CANONICAL_RHO),
        "relator_sha256": RELATOR_SHA,
        "roof_sha256": ROOF_SHA,
        "target_key_sha256": TARGET_SHA,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

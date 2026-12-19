#!/usr/bin/env python3
"""Independent checker for a finite S3 image of the B4 universal quotient.

The producer is GAP, but this file deliberately uses only permutation tuples,
signed words, and JSON.  A receipt must contain ``h_images`` (the six U_M
generators), ``rho_words`` (the six-generator free rho substitution),
``all_relators`` (the 18 K05 plus 140 rho-orbit relators), and either
``roof_words`` (the full 972 rows) or ``witness_word``.  Permutations use
one-line images [1..3], and signed words use GAP's generator numbering.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Iterable, Sequence

Perm = tuple[int, ...]


def compose(p: Perm, q: Perm) -> Perm:
    """GAP product convention: i^(p*q) == (i^p)^q."""
    return tuple(q[p[i] - 1] for i in range(len(p)))


def inv(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, x in enumerate(p, 1):
        out[x - 1] = i
    return tuple(out)


def normalize_perm(value: Sequence[int]) -> Perm:
    p = tuple(int(x) for x in value)
    if sorted(p) != list(range(1, len(p) + 1)):
        raise ValueError(f"not a permutation: {value!r}")
    return p


def eval_word(word: Iterable[int], images: Sequence[Perm]) -> Perm:
    degree = len(images[0])
    out: Perm = tuple(range(1, degree + 1))
    for raw in word:
        n = int(raw)
        if n == 0 or abs(n) > len(images):
            raise ValueError(f"word generator out of range: {n}")
        g = images[abs(n) - 1]
        if n < 0:
            g = inv(g)
        out = compose(out, g)
    return out


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def selftest() -> None:
    """Small convention tests, kept independent of any receipt."""
    swap = (2, 1, 3)
    identity = (1, 2, 3)
    require(eval_word([-1], [swap]) == swap, "negative-letter convention")
    require(eval_word([1, -1], [swap]) == identity, "inverse cancellation")
    rho = [[2], [3], [4], [5], [1], [6]]  # a genuine 5-cycle plus a fixed gen
    h = [swap, identity, identity, identity, identity, swap]
    hpow = [h]
    for _ in range(4):
        hpow.append([eval_word(w, hpow[-1]) for w in rho])
    nxt = [eval_word(w, hpow[-1]) for w in rho]
    require(nxt == h, "rho-order selftest")


def main() -> int:
    selftest()
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    receipt = json.loads(args.input.read_text(encoding="utf-8"))
    require(receipt.get("schema") == "d972-b4-s3-witness/v1", "schema drift")

    try:
        h = [normalize_perm(x) for x in receipt["h_images"]]
        require(len(h) == 6, "six U_M generator images required")
        rho_words = [[int(x) for x in w] for w in receipt["rho_words"]]
        require(len(rho_words) == 6, "six rho substitution words required")
        relators = [[int(x) for x in w] for w in receipt["all_relators"]]
        require(len(relators) == 158, "expected 18+140 relators")

        # q composed with rho^t, computed independently from the free rho
        # substitution.  No U_M endomorphism or GAP word problem is used.
        hpow: list[list[Perm]] = [h]
        for _ in range(4):
            hpow.append([eval_word(w, hpow[-1]) for w in rho_words])
        next_h = [eval_word(w, hpow[-1]) for w in rho_words]
        require(next_h == hpow[0], "rho^5 image gate failed")

        identity: Perm = tuple(range(1, 4))
        bad_relators = [i for i, w in enumerate(relators) if eval_word(w, h) != identity]
        require(not bad_relators, f"relator images nontrivial: {bad_relators[:8]}")

        result: dict[str, object] = {
            "schema": "d972-b4-s3-independent-check/v1",
            "producer_receipt_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
            "relator_count": len(relators),
            "rho5": True,
            "h_images": [list(x) for x in h],
            "hpow": [[[*x] for x in row] for row in hpow],
            "bad_relators": [],
        }

        rows = receipt.get("roof_words")
        if rows is not None:
            require(isinstance(rows, list) and len(rows) == 972, "full 972 roof words required")
            bits: list[bool] = []
            first_fail = None
            for i, word in enumerate(rows, 1):
                factors = [eval_word(word, row) for row in hpow]
                defect = identity
                for factor in reversed(factors):
                    defect = compose(defect, factor)
                passed = defect == identity
                bits.append(passed)
                if not passed and first_fail is None:
                    first_fail = {"index": i, "word": word, "defect": list(defect)}
            fails = len(bits) - sum(bits)
            result.update({
                "roof_count": 972,
                "pass_count": sum(bits),
                "fail_count": fails,
                "first_fail": first_fail,
                "status": "B4_A_SIDE_CROSSCHECKED" if fails else "ALLPASS_CONTINUE",
            })
        else:
            word = [int(x) for x in receipt["witness_word"]]
            factors = [eval_word(word, row) for row in hpow]
            defect = identity
            for factor in reversed(factors):
                defect = compose(defect, factor)
            require(defect != identity, "claimed witness defect is trivial")
            expected = receipt.get("expected_defect")
            if expected is not None:
                require(list(defect) == [int(x) for x in expected], "defect mismatch")
            result.update({
                "witness_word": word,
                "defect": list(defect),
                "status": "S3_WITNESS_CROSSCHECKED",
            })
    except (KeyError, TypeError, ValueError) as exc:
        result = {
            "schema": "d972-b4-s3-independent-check/v1",
            "status": "REJECTED",
            "reason": str(exc),
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, sort_keys=True))
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_CROSSCHECKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())

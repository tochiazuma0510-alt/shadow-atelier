#!/usr/bin/env python3
"""Proof-producing Reidemeister--Schreier/Tietze lane for ``U_M``.

The explicit epimorphism U_M -> C2^5 supplies a 32-coset transversal.  This
program independently constructs the Reidemeister--Schreier presentation of
its kernel from the 158 original relators, then performs only elementary
Tietze eliminations: a generator occurring exactly once in a relator is
solved for and substituted everywhere.  Every event is replayable from the
canonical input; no GAP ``Size``/``Isomorphism`` result is used.

If every Schreier generator is eliminated, the certificate proves the kernel
is trivial.  Together with the explicit surjection (checked here and by the
independent checker), this gives U_M ~= C2^5 and is terminal for B4-B.
Otherwise the result is explicitly UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
GEN_BITS = (1, 2, 4, 8, 16, 31)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def free_reduce(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def canonical_words(words: list[list[int]]) -> list[list[int]]:
    return sorted(free_reduce(list(word)) for word in words if word)


def load_relators(path: Path) -> list[list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    relators = [[int(x) for x in word] for word in relators]
    if digest(relators) != RELATOR_SHA:
        raise ValueError("relator digest drift")
    if obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("artifact digest binding drift")
    if any(any(x == 0 or abs(x) > 6 for x in word) for word in relators):
        raise ValueError("signed relator alphabet drift")
    return relators


def transversal() -> list[list[int]]:
    """One deterministic word for every F2^5 vertex, indexed by its mask."""

    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def build_rs(relators: list[list[int]]) -> tuple[list[list[int]], dict[str, Any]]:
    reps = transversal()
    # (coset mask, positive original generator) -> Schreier generator id;
    # None means the free Schreier word cancels identically.
    pair_id: dict[tuple[int, int], int | None] = {}
    pair_words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            raw = reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])]
            word = free_reduce(raw)
            if not word:
                pair_id[(mask, gen)] = None
            else:
                pair_id[(mask, gen)] = len(pair_words) + 1
                pair_words.append(word)

    def emit(mask: int, gen: int, sign: int) -> list[int]:
        ident = pair_id[(mask, gen)]
        if ident is None:
            return []
        return [sign * ident]

    rs_rels: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            mask = start
            rewritten: list[int] = []
            for letter in relator:
                gen = abs(letter)
                bit = GEN_BITS[gen - 1]
                if letter > 0:
                    rewritten.extend(emit(mask, gen, 1))
                    mask ^= bit
                else:
                    mask ^= bit
                    rewritten.extend(emit(mask, gen, -1))
            if mask != start:
                raise ValueError("relator does not close in C2^5 quotient")
            reduced = free_reduce(rewritten)
            if reduced:
                rs_rels.append(reduced)

    metadata = {
        "transversal": reps,
        "generator_count": len(pair_words),
        "pair_words": pair_words,
        "relator_count": len(rs_rels),
        "relator_lengths": [len(x) for x in rs_rels],
    }
    return rs_rels, metadata


def substitute(words: list[list[int]], pivot_letter: int, replacement: list[int]) -> list[list[int]]:
    """Apply x -> replacement and x^-1 -> replacement^-1 to all relators.

    ``pivot_letter`` is the signed occurrence in the defining relator.  If
    the defining relator is ``A pivot B = 1``, the solved expression is
    pivot = (A B)^-1, so replacement is ``A B`` and this routine replaces the
    signed pivot by its inverse exactly as Tietze elimination does.
    """

    p = abs(pivot_letter)
    out: list[list[int]] = []
    inv_replacement = [-x for x in reversed(replacement)]
    for word in words:
        expanded: list[int] = []
        for letter in word:
            if letter == pivot_letter:
                expanded.extend(inv_replacement)
            elif letter == -pivot_letter:
                expanded.extend(replacement)
            else:
                expanded.append(letter)
        reduced = free_reduce(expanded)
        if reduced:
            out.append(reduced)
    return out


def choose_event(words: list[list[int]], active: set[int]) -> tuple[int, list[int], int] | None:
    """Choose a one-occurrence relator and return (signed pivot, relator, p)."""

    best: tuple[int, list[int], int] | None = None
    best_key: tuple[int, int, int] | None = None
    for word in words:
        counts = Counter(abs(x) for x in word)
        for pos, letter in enumerate(word):
            p = abs(letter)
            if p not in active or counts[p] != 1:
                continue
            # Smaller defining relators tend to keep the replay certificate
            # compact; tie-break by generator number and position.
            key = (len(word), p, pos)
            if best is None or best_key is None or key < best_key:
                best = (letter, list(word), p)
                best_key = key
    return best


def run(rs_rels: list[list[int]], generator_count: int, max_steps: int) -> dict[str, Any]:
    words = [free_reduce(list(word)) for word in rs_rels if word]
    active = set(range(1, generator_count + 1))
    initial_canonical = canonical_words(words)
    events: list[dict[str, Any]] = []
    for step in range(1, max_steps + 1):
        if not active:
            return {
                "status": "COMPLETE_KERNEL_TRIVIAL",
                "events": events,
                "final_relators": canonical_words(words),
                "active_generators": [],
                "initial_presentation_sha256": digest(initial_canonical),
            }
        selected = choose_event(words, active)
        if selected is None:
            return {
                "status": "UNKNOWN_NO_ONE_OCCURRENCE_ELIMINATION",
                "events": events,
                "final_relators": canonical_words(words),
                "active_generators": sorted(active),
                "initial_presentation_sha256": digest(initial_canonical),
            }
        pivot_letter, defining, pivot = selected
        pos = defining.index(pivot_letter)
        replacement = defining[pos + 1 :] + defining[:pos]
        before_digest = digest(canonical_words(words))
        before_count = len(canonical_words(words))
        words = substitute(words, pivot_letter, replacement)
        active.remove(pivot)
        after_canonical = canonical_words(words)
        after_digest = digest(after_canonical)
        events.append(
            {
                "step": step,
                "pivot_letter": pivot_letter,
                "pivot": pivot,
                "defining_relator": defining,
                "replacement": replacement,
                "before_relator_count": before_count,
                "before_digest": before_digest,
                "after_digest": after_digest,
                "after_relator_count": len(after_canonical),
                "remaining_generators": sorted(active),
            }
        )
    return {
        "status": "UNKNOWN_STAGE_LIMIT",
        "events": events,
        "final_relators": canonical_words(words),
        "active_generators": sorted(active),
        "initial_presentation_sha256": digest(initial_canonical),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--relators", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-steps", type=int, default=1000)
    args = parser.parse_args()
    relators = load_relators(args.relators.resolve())
    rs_rels, rs_meta = build_rs(relators)
    result = run(rs_rels, rs_meta["generator_count"], args.max_steps)
    result.update(
        {
            "schema": "d972-b4-rs-tietze/v1",
            "source_sha256": SOURCE_SHA,
            "relator_sha256": RELATOR_SHA,
            "original_relator_count": len(relators),
            "rs": rs_meta,
            "rs_relators": rs_rels,
            "rs_relators_sha256": digest(rs_rels),
            "proof_level": "ELEMENTARY_TZ_REPLAY_REQUIRED",
        }
    )
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("status", "original_relator_count", "rs_relator_count") if k in result}, sort_keys=True))
    print(json.dumps({"status": result["status"], "rs_generators": rs_meta["generator_count"], "rs_relators": rs_meta["relator_count"], "steps": len(result["events"]), "active": result["active_generators"]}, sort_keys=True))
    return 0 if result["status"] == "COMPLETE_KERNEL_TRIVIAL" else 2


if __name__ == "__main__":
    raise SystemExit(main())

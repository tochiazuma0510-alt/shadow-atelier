#!/usr/bin/env python3
"""Trace elementary Tietze consequences for the exact B4-B norm words.

The 32-coset RS presentation is rebuilt from the pinned six-generator
presentation.  A deterministic one-occurrence Tietze elimination is then
replayed while the 972 exact norm words are carried along as test words.  A
norm whose RS word freely vanishes after the recorded substitutions is a
normal-closure consequence of the original relators.  The receipt is small:
it contains the elementary trace and digests, not the very large terminal
relator list.  The companion checker reconstructs every intermediate state.

This lane is deliberately structural.  A nonempty active presentation is
reported UNKNOWN; only the explicitly listed norm consequences are claimed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RELATORS = ROOT / "ci" / "out" / "d972_b4_u_relators_v1.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"

SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
GEN_BITS = (1, 2, 4, 8, 16, 31)
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
WIDTH = 161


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


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        out.extend(image)
    return free_reduce(out)


def exact_norm(f2_word: list[int]) -> list[int]:
    current = free_reduce([
        (1 if letter > 0 else -1) if abs(letter) == 1
        else (4 if letter > 0 else -4)
        for letter in f2_word
    ])
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out: list[int] = []
    for item in reversed(orbit):
        out = free_reduce(out + item)
    return out


def load_relators(path: Path) -> list[list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    relators = [[int(x) for x in word] for word in relators]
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
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("word row count drift")
    normalized: list[list[Any]] = []
    for index, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        m, key, word = row
        if word == "":
            word = []
        if not isinstance(m, int) or not isinstance(key, list) or not isinstance(word, list):
            raise ValueError("word row type drift")
        normalized.append([m, key, [int(x) for x in word]])
    if digest(normalized) != ROWS_SHA or obj.get("canonical_bytes_sha256") != ROWS_SHA:
        raise ValueError("word row digest drift")
    norms = [exact_norm(row[2]) for row in normalized]
    if digest(norms) != NORM_SHA:
        raise ValueError("exact norm digest drift")
    return normalized, norms, hashlib.sha256(raw).hexdigest()


def transversal() -> list[list[int]]:
    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def build_rs(relators: list[list[int]]) -> tuple[list[list[int]], dict[tuple[int, int], int | None], list[list[int]]]:
    reps = transversal()
    pair_id: dict[tuple[int, int], int | None] = {}
    pair_words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = free_reduce(reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])])
            if word:
                pair_id[(mask, gen)] = len(pair_words) + 1
                pair_words.append(word)
            else:
                pair_id[(mask, gen)] = None

    rs_rels: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            mask = start
            rewritten: list[int] = []
            for letter in relator:
                gen = abs(letter)
                bit = GEN_BITS[gen - 1]
                if letter > 0:
                    ident = pair_id[(mask, gen)]
                    if ident is not None:
                        rewritten.append(ident)
                    mask ^= bit
                else:
                    mask ^= bit
                    ident = pair_id[(mask, gen)]
                    if ident is not None:
                        rewritten.append(-ident)
            if mask != start:
                raise ValueError("relator endpoint drift")
            rewritten = free_reduce(rewritten)
            if rewritten:
                rs_rels.append(rewritten)
    if len(pair_words) != WIDTH or len(rs_rels) != 5056:
        raise ValueError("RS size drift")
    return rs_rels, pair_id, pair_words


def rewrite_rs(word: list[int], pair_id: dict[tuple[int, int], int | None], start: int = 0) -> tuple[list[int], int]:
    mask = start
    out: list[int] = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
            ident = pair_id[(mask, gen)]
            if ident is not None:
                out.append(ident)
            mask ^= bit
        else:
            mask ^= bit
            ident = pair_id[(mask, gen)]
            if ident is not None:
                out.append(-ident)
    return free_reduce(out), mask


def canonical_words(words: list[list[int]]) -> list[list[int]]:
    return sorted(free_reduce(list(word)) for word in words if word)


def substitute(words: list[list[int]], pivot_letter: int, replacement: list[int]) -> list[list[int]]:
    inv_replacement = [-x for x in reversed(replacement)]
    out: list[list[int]] = []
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


def substitute_preserve(words: list[list[int]], pivot_letter: int,
                        replacement: list[int]) -> list[list[int]]:
    """Substitute in tracked test words without dropping empty rows."""
    inv_replacement = [-x for x in reversed(replacement)]
    out: list[list[int]] = []
    for word in words:
        expanded: list[int] = []
        for letter in word:
            if letter == pivot_letter:
                expanded.extend(inv_replacement)
            elif letter == -pivot_letter:
                expanded.extend(replacement)
            else:
                expanded.append(letter)
        out.append(free_reduce(expanded))
    return out


def choose_event(words: list[list[int]], active: set[int]) -> tuple[int, list[int], int] | None:
    best: tuple[int, list[int], int] | None = None
    best_key: tuple[int, int, int] | None = None
    for word in words:
        counts = Counter(abs(x) for x in word)
        for pos, letter in enumerate(word):
            pivot = abs(letter)
            if pivot not in active or counts[pivot] != 1:
                continue
            key = (len(word), pivot, pos)
            if best is None or best_key is None or key < best_key:
                best = (letter, list(word), pivot)
                best_key = key
    return best


def run(rs_rels: list[list[int]], norm_rs: list[list[int]], max_steps: int) -> dict[str, Any]:
    words = [free_reduce(list(word)) for word in rs_rels if word]
    targets = [free_reduce(list(word)) for word in norm_rs]
    active = set(range(1, WIDTH + 1))
    initial = canonical_words(words)
    events: list[dict[str, Any]] = []
    trivialized_step: list[int | None] = [0 if not word else None for word in targets]
    for step in range(1, max_steps + 1):
        if not active:
            status = "COMPLETE_KERNEL_TRIVIAL"
            break
        selected = choose_event(words, active)
        if selected is None:
            status = "UNKNOWN_NO_ONE_OCCURRENCE_ELIMINATION"
            break
        pivot_letter, defining, pivot = selected
        pos = defining.index(pivot_letter)
        replacement = defining[pos + 1:] + defining[:pos]
        before_digest = digest(canonical_words(words))
        before_count = len(canonical_words(words))
        words = substitute(words, pivot_letter, replacement)
        targets = substitute_preserve(targets, pivot_letter, replacement)
        after_digest = digest(canonical_words(words))
        after_count = len(canonical_words(words))
        events.append({
            "step": step,
            "pivot_letter": pivot_letter,
            "pivot": pivot,
            "defining_relator": defining,
            "replacement": replacement,
            "before_relator_count": before_count,
            "before_digest": before_digest,
            "after_digest": after_digest,
            "after_relator_count": after_count,
            "remaining_generators": sorted(active - {pivot}),
        })
        active.remove(pivot)
        for index, word in enumerate(targets):
            if not word and trivialized_step[index] is None:
                trivialized_step[index] = step
    else:
        status = "UNKNOWN_STAGE_LIMIT"
    if not active and status != "COMPLETE_KERNEL_TRIVIAL":
        status = "COMPLETE_KERNEL_TRIVIAL"
    trivialized_rows = [i for i, step in enumerate(trivialized_step) if step is not None]
    unique = {tuple(word) for word in norm_rs}
    unique_trivialized = {tuple(norm_rs[i]) for i in trivialized_rows}
    nonempty_unique = {word for word in unique if word}
    return {
        "status": status,
        "events": events,
        "active_generators": sorted(active),
        "initial_presentation_sha256": digest(initial),
        "final_relator_count": len(words),
        "trivialized_row_indices": trivialized_rows,
        "trivialized_row_count": len(trivialized_rows),
        "unique_norm_count": len(unique),
        "unique_nonempty_norm_count": len(nonempty_unique),
        "trivialized_unique_norm_count": len(unique_trivialized),
        "trivialized_unique_nonempty_norm_count": len({word for word in unique_trivialized if word}),
        "shortest_norm_length": min((len(word) for word in norm_rs if word), default=0),
        "shortest_norm_rows": [i for i, word in enumerate(norm_rs) if word and len(word) == min(len(x) for x in norm_rs if x)],
        "shortest_trivialized_rows": [i for i in trivialized_rows if norm_rs[i] and len(norm_rs[i]) == min(len(x) for x in norm_rs if x)],
        "norm_rs_words_sha256": digest(norm_rs),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--max-steps", type=int, default=1000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators = load_relators(args.relators.resolve())
    rows, norms, raw_words_sha = load_norms(args.word_artifact.resolve())
    rs_rels, pair_id, pair_words = build_rs(relators)
    norm_rs: list[list[int]] = []
    for norm in norms:
        row, end = rewrite_rs(norm, pair_id)
        if end != 0:
            raise ValueError("norm endpoint drift")
        norm_rs.append(row)
    result = run(rs_rels, norm_rs, args.max_steps)
    result.update({
        "schema": "d972-b4-norm-tietze-trace/v1",
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_raw_sha256": raw_words_sha,
        "normalized_rows_sha256": ROWS_SHA,
        "roof_norm_words_sha256": NORM_SHA,
        "rs_generator_count": len(pair_words),
        "rs_relator_count": len(rs_rels),
        "rs_pair_words_sha256": digest(pair_words),
        "rs_relators_sha256": digest(rs_rels),
        "original_relator_count": len(relators),
        "norm_count": len(norms),
        "norm_rs_words_sha256": digest(norm_rs),
        "max_steps": args.max_steps,
        "proof_level": "ELEMENTARY_TZ_NORM_MEMBERSHIP_REPLAY_REQUIRED",
        "finite_quotient_claim": "NONE_UNLESS_COMPLETE_KERNEL_TRIVIAL",
    })
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in (
        "status", "rs_generator_count", "rs_relator_count", "trivialized_row_count",
        "trivialized_unique_norm_count", "shortest_trivialized_rows", "final_relator_count")}, sort_keys=True))
    return 0 if result["trivialized_unique_norm_count"] >= 486 else 2


if __name__ == "__main__":
    raise SystemExit(main())

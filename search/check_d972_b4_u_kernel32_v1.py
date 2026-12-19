#!/usr/bin/env python3
"""Independent checker/certificate builder for the canonical index-32 kernel.

This checker does not call GAP.  It validates the finite regular C2^5 coset
table in the GAP receipt, reconstructs a prefix-closed Schreier transversal,
and builds the ordinary Reidemeister--Schreier presentation directly from
the 158 canonical relators.  It then applies only replayable Tietze
eliminations (a relator containing one generator exactly once).  A complete
elimination is a terminal proof that the kernel is trivial; a partial run is
UNKNOWN and is never promoted to a group-order claim.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import Counter, deque
from pathlib import Path

CANONICAL_INPUT = Path("search/certs/d972_b4_p2_magnus_input_v2_20260816.json")
CANONICAL_INPUT_SHA256 = (
    "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
)
CANONICAL_RELATOR_SHA256 = (
    "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
)
RHO_WORDS = [[-6, -5, -3], [3], [5], [-3, -2, -1], [-5, -4, -1], [1]]


def canonical_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def reduce_word(word: list[int]) -> list[int]:
    """Free-reduce a signed generator word."""
    stack: list[int] = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def inverse_word(word: list[int]) -> list[int]:
    return [-x for x in reversed(word)]


def image_xor(word: list[int], images: list[tuple[int, ...]]) -> tuple[int, ...]:
    out = [0] * 5
    for letter in word:
        bit = images[abs(letter) - 1]
        for j, value in enumerate(bit):
            out[j] ^= value
    return tuple(out)


def validate_receipt(receipt: dict, source: dict) -> tuple[list[list[int]], list[list[int]]]:
    if receipt.get("schema") != "d972-b4-u-kernel32/v1":
        raise AssertionError("kernel32 receipt schema drift")
    if receipt.get("source_sha256") != CANONICAL_INPUT_SHA256:
        raise AssertionError("kernel32 receipt source pin drift")
    if receipt.get("relator_sha256") != CANONICAL_RELATOR_SHA256:
        raise AssertionError("kernel32 receipt relator pin drift")
    if receipt.get("target_type") != "C2^5" or receipt.get("target_order") != 32:
        raise AssertionError("kernel32 target pin drift")
    if receipt.get("image_size") != 32 or receipt.get("kernel_index") != 32:
        raise AssertionError("kernel32 image/index claim drift")
    if receipt.get("coset_count") != 32:
        raise AssertionError("kernel32 coset count drift")
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise AssertionError("canonical input schema drift")
    if source.get("rho_words") != RHO_WORDS:
        raise AssertionError("canonical rho drift")
    relators = source.get("all_relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise AssertionError("canonical relator count drift")
    if source.get("all_relators_sha256") != CANONICAL_RELATOR_SHA256:
        raise AssertionError("canonical relator digest drift")

    expected_images = [
        (1, 0, 0, 0, 0),
        (0, 1, 0, 0, 0),
        (0, 0, 1, 0, 0),
        (0, 0, 0, 1, 0),
        (0, 0, 0, 0, 1),
        (1, 1, 1, 1, 1),
    ]
    if receipt.get("generator_image_bits") != [list(x) for x in expected_images]:
        raise AssertionError("kernel32 image bits drift")
    table = receipt.get("coset_table")
    if not isinstance(table, list) or len(table) != 12 or any(
        not isinstance(row, list) or len(row) != 32 for row in table
    ):
        raise AssertionError("kernel32 table shape drift")
    table_sha = sha256_bytes(canonical_json(table).encode("utf-8"))
    if table_sha != receipt.get("coset_table_sha256"):
        raise AssertionError("kernel32 table digest mismatch")
    for row in table:
        if sorted(row) != list(range(1, 33)):
            raise AssertionError("kernel32 table row is not a permutation")
    for i in range(6):
        plus, minus = table[2 * i], table[2 * i + 1]
        for c in range(32):
            if plus[minus[c] - 1] != c + 1 or minus[plus[c] - 1] != c + 1:
                raise AssertionError(f"kernel32 inverse rows fail for generator {i + 1}")

    # Check all original relators in the table and in the independently
    # specified C2^5 target map.
    for row_number, word in enumerate(relators):
        if image_xor(word, expected_images) != (0, 0, 0, 0, 0):
            raise AssertionError(f"relator {row_number} survives target map")
        for start in range(32):
            c = start
            for letter in word:
                i = abs(letter) - 1
                c = table[2 * i if letter > 0 else 2 * i + 1][c - 1]
            if c != start + 1:
                raise AssertionError(f"relator {row_number} fails table at coset {start + 1}")

    # The table must be the regular action of the specified target, not merely
    # an arbitrary 32-point action satisfying the relators.
    labels: list[tuple[int, ...] | None] = [None] * 32
    labels[0] = (0, 0, 0, 0, 0)
    pending = deque([0])
    while pending:
        c = pending.popleft()
        assert labels[c] is not None
        for i, image in enumerate(expected_images):
            d = table[2 * i][c] - 1
            expected = tuple(a ^ b for a, b in zip(labels[c], image))
            if labels[d] is None:
                labels[d] = expected
                pending.append(d)
            elif labels[d] != expected:
                raise AssertionError("table is not the prescribed C2^5 regular action")
    if any(label is None for label in labels) or len(set(labels)) != 32:
        raise AssertionError("table action is not transitive and regular")
    return table, expected_images


def build_schreier_presentation(
    table: list[list[int]], relators: list[list[int]]
) -> tuple[int, list[list[int]], list[list[int]], int]:
    """Build ordinary RS relators using a prefix-closed positive transversal.

    The first return value is the number of non-tree Schreier generators.
    The second is the exact representative word for each coset (0-based).
    The third is the free-reduced RS relator list.  The final value is the
    number of tree edges, which is checked to be 31.
    """
    reps: list[list[int] | None] = [None] * 32
    reps[0] = []
    pending = deque([0])
    while pending:
        c = pending.popleft()
        assert reps[c] is not None
        for i in range(6):
            d = table[2 * i][c] - 1
            if reps[d] is None:
                reps[d] = reps[c] + [i + 1]
                pending.append(d)
    if any(rep is None for rep in reps):
        raise AssertionError("positive Schreier transversal does not reach all cosets")
    representatives = [rep for rep in reps if rep is not None]

    tree_edges: set[tuple[int, int]] = set()
    for c in range(32):
        for i in range(6):
            d = table[2 * i][c] - 1
            if representatives[d] == representatives[c] + [i + 1]:
                tree_edges.add((c, i))
    if len(tree_edges) != 31:
        raise AssertionError(f"unexpected Schreier tree size {len(tree_edges)}")

    edge_ids: dict[tuple[int, int], int] = {}
    next_id = 1
    for c in range(32):
        for i in range(6):
            if (c, i) not in tree_edges:
                edge_ids[(c, i)] = next_id
                next_id += 1

    def rewrite(start: int, word: list[int]) -> list[int]:
        c = start
        out: list[int] = []
        for letter in word:
            i = abs(letter) - 1
            if letter > 0:
                d = table[2 * i][c] - 1
                edge = edge_ids.get((c, i))
                if edge is not None:
                    out.append(edge)
                c = d
            else:
                d = table[2 * i + 1][c] - 1
                edge = edge_ids.get((d, i))
                if edge is not None:
                    out.append(-edge)
                c = d
        if c != start:
            raise AssertionError("RS rewrite received a non-loop relator")
        return reduce_word(out)

    rs_relators: list[list[int]] = []
    for word in relators:
        for start in range(32):
            rewritten = rewrite(start, word)
            if rewritten:
                rs_relators.append(rewritten)
    return next_id - 1, representatives, rs_relators, len(tree_edges)


def eliminate_once(
    relators: list[list[int]], active: set[int]
) -> tuple[list[list[int]], dict] | None:
    """Perform one deterministic, replayable Tietze elimination."""
    for relator_index, word in enumerate(relators):
        counts = Counter(abs(x) for x in word)
        candidates = sorted(x for x in active if counts[x] == 1)
        if not candidates:
            continue
        pivot = candidates[0]
        position = next(i for i, x in enumerate(word) if abs(x) == pivot)
        signed = word[position]
        before = word[:position]
        after = word[position + 1 :]
        # before * x^s * after = 1.  For s=+1, x=(after*before)^-1;
        # for s=-1, x=after*before.
        expression = (
            inverse_word(after + before) if signed > 0 else after + before
        )
        expression = reduce_word(expression)
        if pivot in {abs(x) for x in expression}:
            raise AssertionError("Tietze pivot leaked into its defining expression")

        def substitute(source: list[int]) -> list[int]:
            expanded: list[int] = []
            for letter in source:
                if abs(letter) != pivot:
                    expanded.append(letter)
                elif letter > 0:
                    expanded.extend(expression)
                else:
                    expanded.extend(inverse_word(expression))
            return reduce_word(expanded)

        new_relators: list[list[int]] = []
        for index, other in enumerate(relators):
            if index != relator_index:
                replaced = substitute(other)
                if replaced:
                    new_relators.append(replaced)
        step = {
            "pivot": pivot,
            "relator_index": relator_index,
            "position": position,
            "signed_pivot": signed,
            "expression": expression,
        }
        return new_relators, step
    return None


def replay_steps(
    initial_relators: list[list[int]], initial_generators: int, steps: list[dict]
) -> tuple[list[list[int]], set[int]]:
    """Replay a certificate without trusting the elimination run's state."""
    relators = [reduce_word(list(word)) for word in initial_relators if word]
    active = set(range(1, initial_generators + 1))
    for step in steps:
        pivot = int(step["pivot"])
        index = int(step["relator_index"])
        position = int(step["position"])
        if pivot not in active or not (0 <= index < len(relators)):
            raise AssertionError("invalid certificate pivot/index")
        word = relators[index]
        if not (0 <= position < len(word)) or abs(word[position]) != pivot:
            raise AssertionError("invalid certificate pivot position")
        if sum(abs(x) == pivot for x in word) != 1:
            raise AssertionError("certificate pivot is not unique in relator")
        signed = word[position]
        before, after = word[:position], word[position + 1 :]
        expression = reduce_word(
            inverse_word(after + before) if signed > 0 else after + before
        )
        if expression != list(step["expression"]):
            raise AssertionError("certificate expression mismatch")
        if pivot in {abs(x) for x in expression}:
            raise AssertionError("certificate expression contains pivot")
        inverse_expression = inverse_word(expression)
        replaced_relators: list[list[int]] = []
        for j, other in enumerate(relators):
            if j == index:
                continue
            expanded: list[int] = []
            for letter in other:
                if abs(letter) != pivot:
                    expanded.append(letter)
                elif letter > 0:
                    expanded.extend(expression)
                else:
                    expanded.extend(inverse_expression)
            replaced = reduce_word(expanded)
            if replaced:
                replaced_relators.append(replaced)
        relators = replaced_relators
        active.remove(pivot)
    return relators, active


def run(receipt_path: Path, output_path: Path) -> dict:
    input_bytes = CANONICAL_INPUT.read_bytes()
    if sha256_bytes(input_bytes) != CANONICAL_INPUT_SHA256:
        raise AssertionError("canonical input SHA drift")
    source = json.loads(input_bytes.decode("utf-8"))
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    table, _images = validate_receipt(receipt, source)

    relators = source["all_relators"]
    rs_generators, representatives, rs_relators, tree_edges = build_schreier_presentation(
        table, relators
    )
    rs_sha = sha256_bytes(canonical_json(rs_relators).encode("utf-8"))
    active = set(range(1, rs_generators + 1))
    current = [list(word) for word in rs_relators]
    steps: list[dict] = []
    max_relator_length = max((len(word) for word in current), default=0)
    while active:
        result = eliminate_once(current, active)
        if result is None:
            break
        current, step = result
        steps.append(step)
        active.remove(step["pivot"])
        max_relator_length = max(max_relator_length, *(map(len, current)), default=max_relator_length)

    replay_current, replay_active = replay_steps(rs_relators, rs_generators, steps)
    if replay_current != current or replay_active != active:
        raise AssertionError("internal certificate replay mismatch")
    terminal = not active and not current
    status = "TERMINAL_U_IS_C2^5" if terminal else "UNKNOWN_RRS_TRIANGULAR_INCOMPLETE"
    result = {
        "schema": "d972-b4-u-kernel32-check/v1",
        "status": status,
        "proof_level": "REPLAYABLE_SCHREIER_TIETZE" if terminal else "BOUNDED_DIAGNOSTIC",
        "source_sha256": CANONICAL_INPUT_SHA256,
        "relator_sha256": CANONICAL_RELATOR_SHA256,
        "input_receipt_sha256": sha256_bytes(receipt_path.read_bytes()),
        "coset_table_sha256": receipt["coset_table_sha256"],
        "coset_count": 32,
        "schreier_tree_edges": tree_edges,
        "schreier_generator_count": rs_generators,
        "schreier_relator_count": len(rs_relators),
        "schreier_relator_words_sha256": rs_sha,
        "elimination_step_count": len(steps),
        "remaining_generator_count": len(active),
        "remaining_relator_count": len(current),
        "max_relator_length_seen": max_relator_length,
        "certificate_replay_ok": True,
        "certificate_steps": steps,
    }
    output_path.write_text(canonical_json(result) + "\n", encoding="utf-8")
    print(
        "B4_U_KERNEL32_CHECK",
        f"status={status}",
        f"schreier_generators={rs_generators}",
        f"schreier_relators={len(rs_relators)}",
        f"steps={len(steps)}",
        f"remaining_generators={len(active)}",
        f"remaining_relators={len(current)}",
        f"output={output_path}",
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt", type=Path)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(os.environ.get("TEMP", ".")) / "d972_b4_u_kernel32_check_v1.json",
    )
    args = parser.parse_args()
    try:
        run(args.receipt, args.output)
    except (AssertionError, KeyError, OSError, ValueError) as exc:
        print(f"B4_U_KERNEL32_CHECK_ERROR {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

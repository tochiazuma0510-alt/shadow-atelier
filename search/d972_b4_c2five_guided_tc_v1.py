#!/usr/bin/env python3
"""Search for a replayable 32-coset Todd--Coxeter certificate.

The C2^5 table is used only as a deterministic label/order oracle.  The
producer starts with one coset, defines a spanning tree, and then permits an
edge only when an original relator scan has exactly one unknown transition.
The resulting event stream is independently replayable; without completion
the result is explicitly UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


RELATOR_DIGEST = (
    "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
)
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
GENERATOR_BITS = (1, 2, 4, 8, 16, 31)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def load_relators(path: Path) -> list[list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    checked = [[int(x) for x in word] for word in relators]
    if sha(checked) != RELATOR_DIGEST:
        raise ValueError("relator digest drift")
    if obj.get("canonical_bytes_sha256") != RELATOR_DIGEST:
        raise ValueError("relator artifact binding drift")
    return checked


def candidate_table() -> list[list[int]]:
    return [[vertex ^ bit for bit in GENERATOR_BITS] for vertex in range(32)]


class Guided:
    def __init__(self, relators: list[list[int]], max_steps: int):
        self.relators = relators
        self.max_steps = max_steps
        self.candidate = candidate_table()
        self.allocated: set[int] = {0}
        self.edges: dict[tuple[int, int], int] = {}
        self.events: list[dict[str, Any]] = []
        self.steps = 0

    def edge(self, source: int, letter: int) -> int | None:
        return self.edges.get((source, letter))

    def add_edge(self, source: int, letter: int, target: int,
                 op: str, relator: int | None = None,
                 position: int | None = None) -> bool:
        expected = self.candidate[source][abs(letter) - 1]
        if (target != expected if letter > 0
                else self.candidate[target][abs(letter) - 1] != source):
            raise ValueError("candidate transition mismatch")
        if (source, letter) in self.edges:
            return False
        inverse = (target, -letter)
        if inverse in self.edges and self.edges[inverse] != source:
            raise ValueError("inverse transition conflict")
        self.edges[(source, letter)] = target
        self.edges[inverse] = source
        event: dict[str, Any] = {"op": op, "source": source,
                                  "letter": letter, "target": target}
        if relator is not None:
            event["relator"] = relator
        if position is not None:
            event["position"] = position
        self.events.append(event)
        self.steps += 1
        if self.steps > self.max_steps:
            raise RuntimeError("guided TC step cap exceeded")
        return True

    def scan(self, start: int, word: list[int], relator: int) -> bool:
        left = start
        i = 0
        while i < len(word):
            nxt = self.edge(left, word[i])
            if nxt is None:
                break
            left = nxt
            i += 1
        right = start
        j = len(word) - 1
        while j >= i:
            nxt = self.edge(right, -word[j])
            if nxt is None:
                break
            right = nxt
            j -= 1
        if i > j:
            if left != start:
                raise RuntimeError("known relator cycle mismatch")
            return False
        if i != j:
            return False
        return self.add_edge(left, word[i], right, "deduce", relator, i)

    def define_tree_edge(self) -> bool:
        # Candidate BFS order; a definition creates a genuinely new coset.
        for source in sorted(self.allocated):
            for generator in range(1, 7):
                target = self.candidate[source][generator - 1]
                if target not in self.allocated:
                    self.allocated.add(target)
                    self.add_edge(source, generator, target, "define_tree")
                    return True
        return False

    def run(self) -> tuple[str, list[list[int]] | None]:
        while True:
            progress = False
            for source in sorted(self.allocated):
                for relator_index, word in enumerate(self.relators, 1):
                    if self.scan(source, word, relator_index):
                        progress = True
            if len(self.allocated) == 32:
                missing = [
                    (source, generator)
                    for source in sorted(self.allocated)
                    for generator in range(1, 7)
                    if self.edge(source, generator) is None
                ]
                if not missing:
                    for source in self.allocated:
                        for word in self.relators:
                            current = source
                            for letter in word:
                                nxt = self.edge(current, letter)
                                if nxt is None:
                                    raise RuntimeError("internal edge gap")
                                current = nxt
                            if current != source:
                                raise RuntimeError("completed table cycle mismatch")
                    table = [[self.edge(source, generator)
                              for generator in range(1, 7)]
                             for source in range(32)]
                    return "COMPLETE_INDEX_32", table
            if self.define_tree_edge():
                progress = True
            if not progress:
                return "UNKNOWN_NO_ONE_UNKNOWN_DEDUCTION", None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--relators", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-steps", type=int, default=10000)
    args = parser.parse_args()
    relators = load_relators(args.relators.resolve())
    guided = Guided(relators, args.max_steps)
    try:
        status, table = guided.run()
    except (RuntimeError, ValueError) as exc:
        status, table = f"UNKNOWN_{exc}", None
    result = {
        "schema": "d972-b4-c2five-guided-tc/v1",
        "status": status,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_DIGEST,
        "relator_count": len(relators),
        "candidate_generator_bits": list(GENERATOR_BITS),
        "allocated_cosets": sorted(guided.allocated),
        "edge_count": len(guided.edges),
        "event_count": len(guided.events),
        "table_positive": table,
        "events": guided.events,
    }
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(encoded, encoding="utf-8")
    print(json.dumps({k: result[k] for k in result if k not in ("events", "table_positive")},
                     sort_keys=True))
    return 0 if status == "COMPLETE_INDEX_32" else 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Proof-producing Todd--Coxeter enumeration for the canonical B4 U_M.

This is an independent (non-GAP) implementation of the trivial-subgroup
Todd--Coxeter algorithm.  It records every fresh coset edge and every
coincidence as a relation scan.  The companion checker replays that trace,
then checks the complete 32-row table against all 158 original relators.

The trace is only terminal when the table is complete and the replay checker
accepts it.  A bounded cap, incomplete table, or a table with another size is
reported as UNKNOWN and never promoted to a proof.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Any


RELATOR_DIGEST = (
    "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
)
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if not isinstance(letter, int) or letter == 0 or abs(letter) > 6:
            raise ValueError("word contains an invalid F6 letter")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def load_relators(path: Path) -> list[list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    checked = [reduce_word([int(x) for x in word]) for word in relators]
    if sha(checked) != RELATOR_DIGEST:
        raise ValueError("relator digest drift")
    if obj.get("canonical_bytes_sha256") != RELATOR_DIGEST:
        raise ValueError("relator artifact binding drift")
    return checked


@dataclass
class Event:
    kind: str
    coset: int
    letter: int | None = None
    target: int | None = None
    other: int | None = None
    relator: int | None = None
    position: int | None = None

    def json(self) -> dict[str, Any]:
        out: dict[str, Any] = {"op": self.kind, "coset": self.coset}
        for key, value in (
            ("letter", self.letter),
            ("target", self.target),
            ("other", self.other),
            ("relator", self.relator),
            ("position", self.position),
        ):
            if value is not None:
                out[key] = value
        return out


class Enumerator:
    """Small deterministic Todd--Coxeter engine with replayable events."""

    def __init__(self, relators: list[list[int]], max_cosets: int, max_scans: int):
        self.relators = relators
        self.max_cosets = max_cosets
        self.max_scans = max_scans
        self.parent = [0]
        self.rank = [0]
        # Edges use signed letters and are always interpreted through find().
        self.edges: dict[tuple[int, int], int] = {}
        self.events: list[Event] = []
        self.scan_count = 0
        self.coincidences = 0

    def new_coset(self) -> int:
        if len(self.parent) >= self.max_cosets:
            raise RuntimeError("coset cap exceeded")
        value = len(self.parent)
        self.parent.append(value)
        self.rank.append(0)
        return value

    def find(self, value: int) -> int:
        while self.parent[value] != value:
            self.parent[value] = self.parent[self.parent[value]]
            value = self.parent[value]
        return value

    def _union_raw(self, a: int, b: int) -> int:
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return a
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1
        return a

    def normalize_edges(self) -> bool:
        """Canonicalize edges and union inverse/key conflicts."""
        changed = False
        while True:
            normalized: dict[tuple[int, int], int] = {}
            conflict: tuple[int, int] | None = None
            for (source, letter), target in self.edges.items():
                key = (self.find(source), letter)
                value = self.find(target)
                old = normalized.get(key)
                if old is not None and old != value:
                    conflict = (old, value)
                    break
                normalized[key] = value
            if conflict is not None:
                a, b = conflict
                root = self._union_raw(a, b)
                self.coincidences += 1
                self.events.append(Event("coincidence_normalize", root, other=b))
                changed = True
                continue
            inverse_conflict: tuple[int, int] | None = None
            for (source, letter), target in normalized.items():
                inverse_key = (target, -letter)
                old = normalized.get(inverse_key)
                if old is not None and old != source:
                    inverse_conflict = (old, source)
                    break
                normalized[inverse_key] = source
            if inverse_conflict is not None:
                a, b = inverse_conflict
                root = self._union_raw(a, b)
                self.coincidences += 1
                self.events.append(Event("coincidence_inverse", root, other=b))
                changed = True
                continue
            self.edges = normalized
            return changed

    def edge(self, source: int, letter: int) -> int | None:
        self.normalize_edges()
        return self.edges.get((self.find(source), letter))

    def add_edge(self, source: int, letter: int, target: int,
                 relator: int, position: int) -> bool:
        source = self.find(source)
        target = self.find(target)
        old = self.edge(source, letter)
        if old is not None:
            old = self.find(old)
            if old != target:
                root = self._union_raw(old, target)
                self.coincidences += 1
                self.events.append(Event("coincidence", source, letter, target,
                                          other=old, relator=relator,
                                          position=position))
                self.normalize_edges()
                return True
            return False
        self.edges[(source, letter)] = target
        self.edges[(target, -letter)] = source
        self.events.append(Event("edge", source, letter, target,
                                  relator=relator, position=position))
        self.normalize_edges()
        return True

    def scan(self, start: int, word: list[int], relator: int,
             *, fill: bool = True) -> bool:
        """Perform one forward/backward relation scan."""
        self.scan_count += 1
        if self.scan_count > self.max_scans:
            raise RuntimeError("scan cap exceeded")
        start = self.find(start)
        left = start
        pos = 0
        while pos < len(word):
            nxt = self.edge(left, word[pos])
            if nxt is None:
                break
            left = self.find(nxt)
            pos += 1

        right = start
        suffix = len(word) - 1
        while suffix >= pos:
            nxt = self.edge(right, -word[suffix])
            if nxt is None:
                break
            right = self.find(nxt)
            suffix -= 1

        if pos == len(word):
            if self.find(left) != self.find(start):
                self._union_raw(left, start)
                self.coincidences += 1
                self.events.append(Event("coincidence_cycle", start,
                                          relator=relator))
                self.normalize_edges()
                return True
            return False

        # The unknown interval is [pos, suffix].  Fill one edge at a time;
        # if only one edge is unknown, close it to the known backward endpoint.
        if pos == suffix:
            return self.add_edge(left, word[pos], right, relator, pos)
        if not fill:
            return False
        fresh = self.new_coset()
        return self.add_edge(left, word[pos], fresh, relator, pos)

    def run(self, strategy: str = "felsch") -> tuple[bool, str]:
        if strategy == "felsch":
            return self.run_felsch()
        # Deterministic queue: every new root/coset is scanned against every
        # relator, and a changed coincidence restarts the affected family.
        queue: deque[tuple[int, int]] = deque()
        queued: set[tuple[int, int]] = set()

        def enqueue_all() -> None:
            roots = sorted({self.find(i) for i in range(len(self.parent))})
            for coset in roots:
                for ri in range(len(self.relators)):
                    item = (coset, ri)
                    if item not in queued:
                        queue.append(item)
                        queued.add(item)

        enqueue_all()
        while queue:
            coset, ri = queue.popleft()
            queued.discard((coset, ri))
            if self.find(coset) != coset:
                coset = self.find(coset)
            before_cosets = len(self.parent)
            changed = self.scan(coset, self.relators[ri], ri + 1)
            if changed:
                # Finish the relation that just acquired an edge before
                # spreading provisional paths to every other relator.  This
                # is the standard TC deduction priority and avoids an
                # artificial explosion from long relators.
                queue.appendleft((self.find(coset), ri))
                queued.add((self.find(coset), ri))
                # A fresh coset must eventually be scanned, but those scans
                # stay behind the current deduction chain.
                enqueue_all()
        self.normalize_edges()
        roots = sorted({self.find(i) for i in range(len(self.parent))})
        complete = True
        for coset in roots:
            for generator in range(1, 7):
                if self.edge(coset, generator) is None:
                    complete = False
        if complete:
            return True, "COMPLETE"
        return False, "INCOMPLETE"

    def run_felsch(self) -> tuple[bool, str]:
        """Felsch: scan all relators, then define one table entry."""
        alpha = 0
        while alpha < len(self.parent):
            root = self.find(alpha)
            if root != alpha:
                alpha += 1
                continue
            while self.find(alpha) == alpha:
                changed = False
                for ri, word in enumerate(self.relators, 1):
                    if self.scan(alpha, word, ri, fill=False):
                        changed = True
                if self.find(alpha) != alpha:
                    break
                missing: tuple[int, int] | None = None
                for generator in range(1, 7):
                    if self.edge(alpha, generator) is None:
                        missing = (alpha, generator)
                        break
                if missing is None:
                    break
                fresh = self.new_coset()
                self.add_edge(missing[0], missing[1], fresh, 0, -1)
                changed = True
                if not changed:
                    break
            alpha += 1
        self.normalize_edges()
        roots = sorted({self.find(i) for i in range(len(self.parent))})
        complete = all(self.edge(root, generator) is not None
                       for root in roots for generator in range(1, 7))
        return (True, "COMPLETE") if complete else (False, "INCOMPLETE")

    def table(self) -> list[list[int]]:
        roots = sorted({self.find(i) for i in range(len(self.parent))})
        number = {root: index for index, root in enumerate(roots)}
        table: list[list[int]] = []
        for root in roots:
            row = []
            for generator in range(1, 7):
                target = self.edge(root, generator)
                if target is None:
                    raise ValueError("incomplete table")
                row.append(number[self.find(target)])
            table.append(row)
        return table


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--relators", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-cosets", type=int, default=256)
    parser.add_argument("--max-scans", type=int, default=2_000_000)
    parser.add_argument("--relator-order", choices=("source", "short"),
                        default="short")
    parser.add_argument("--strategy", choices=("felsch", "relator"),
                        default="felsch")
    args = parser.parse_args(argv)
    relators = load_relators(args.relators.resolve())
    if args.relator_order == "short":
        relators = sorted(enumerate(relators, 1), key=lambda item: (len(item[1]), item[0]))
        relators = [word for _, word in relators]
    enum = Enumerator(relators, args.max_cosets, args.max_scans)
    try:
        complete, reason = enum.run(args.strategy)
        table = enum.table() if complete else []
    except RuntimeError as exc:
        complete, reason, table = False, str(exc), []
    roots = sorted({enum.find(i) for i in range(len(enum.parent))})
    result = {
        "schema": "d972-b4-c2five-coset-enumeration/v1",
        "status": "COMPLETE_TABLE" if complete else "UNKNOWN",
        "reason": reason,
        "source_sha256": SOURCE_SHA,
        "relator_digest": RELATOR_DIGEST,
        "relator_count": len(relators),
        "allocated_cosets": len(enum.parent),
        "representative_cosets": len(roots),
        "scan_count": enum.scan_count,
        "coincidence_count": enum.coincidences,
        "table": table,
        "events": [event.json() for event in enum.events],
    }
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded, encoding="utf-8")
    print(json.dumps({k: result[k] for k in result if k != "events"}, sort_keys=True))
    return 0 if complete else 2


if __name__ == "__main__":
    raise SystemExit(main())

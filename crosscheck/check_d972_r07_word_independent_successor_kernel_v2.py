#!/usr/bin/env python3
"""Independent v2 checker for the bounded R07 A4 successor kernel.

This file deliberately has its own sparse arithmetic, pivot order, boundary
oracle, word replay, and basis-change code.  It never imports the producer.
SELFTEST uses the same production-shaped owner interfaces on a tiny synthetic
authority; production positive acceptance remains impossible until the real
task198 acceptance manifest is staged.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
import time
from pathlib import Path
from typing import Any, Sequence


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-word-independent-successor-kernel/v2"
SELFTEST_SCHEMA = SCHEMA + "/selftest-fixture/v2"
TASK198_SCHEMA = "d972-r07-seven-context-roof-presentation/v1"
TASK198_MANIFEST_SCHEMA = TASK198_SCHEMA + "/acceptance-manifest/v2"
TASK198_TERMINAL = "ROOF_BRIDGE_ISOMORPHISM"
TASK198_PRODUCER_LINE = (
    "R07_SEVEN_CONTEXT_ROOF_PRESENTATION_V1_PRODUCER_TERMINAL "
    "ROOF_BRIDGE_ISOMORPHISM\n")
TASK198_CHECKER_LINE = (
    "R07_SEVEN_CONTEXT_ROOF_PRESENTATION_V1_CHECKER_PASS "
    "terminal=ROOF_BRIDGE_ISOMORPHISM rows=6441\n")
ISO = "R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS"
SELFTEST_TERMINAL = "SELFTEST_COMPLETE"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
STATIC_BLOCKED = "STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED"
PRESENTATION_ROWS = 6441
CONTEXT_IDS = (21, 22, 23, 24, 25, 1, 27, 21, 26, 28)
CONTEXT_TYPES = ("E3", "E3", "E3", "E3", "E3",
                 "E4", "E4", "E4", "E4", "E4")
CONTEXT_TAGS = ("E3-C21", "E3-C22", "E3-C23", "E3-C24", "E3-C25",
                "E4-C1", "E4-C27", "E4-C21", "E4-C26", "E4-C28")
CONTEXT_SOURCES = (
    ("x", "y"), ("x", "z"), ("y", "z"), ("u", "x"), ("u", "y"),
    ("A23", "A34"), ("PP(A12,A13)", "PP(A24,A34)"),
    ("A12", "A23"), ("PP(A13,A23)", "A34"),
    ("A12", "PP(A23,A24)"),
)
EXPECTED_OCCURRENCE_LEDGER = [
    {"ordinal": 1, "block": "H1", "occurrence": "H1_fxy", "ten_index": 0,
     "type": "E3", "context_id": 21, "role": "hexagon_fxy", "factor_sign": 1,
     "orientation": "direct", "fox_prefix_occurrences": [3, 2]},
    {"ordinal": 2, "block": "H1", "occurrence": "H1_fxz", "ten_index": 1,
     "type": "E3", "context_id": 22, "role": "hexagon_fxz", "factor_sign": -1,
     "orientation": "inverse", "fox_prefix_occurrences": [3]},
    {"ordinal": 3, "block": "H1", "occurrence": "H1_fyz", "ten_index": 2,
     "type": "E3", "context_id": 23, "role": "hexagon_fyz", "factor_sign": 1,
     "orientation": "direct", "fox_prefix_occurrences": []},
    {"ordinal": 4, "block": "H2", "occurrence": "H2_fux", "ten_index": 3,
     "type": "E3", "context_id": 24, "role": "hexagon_fux", "factor_sign": -1,
     "orientation": "inverse", "fox_prefix_occurrences": [6, 5]},
    {"ordinal": 5, "block": "H2", "occurrence": "H2_fxy", "ten_index": 0,
     "type": "E3", "context_id": 21, "role": "hexagon_fxy", "factor_sign": -1,
     "orientation": "inverse", "fox_prefix_occurrences": [6]},
    {"ordinal": 6, "block": "H2", "occurrence": "H2_fuy", "ten_index": 4,
     "type": "E3", "context_id": 25, "role": "hexagon_fuy", "factor_sign": 1,
     "orientation": "direct", "fox_prefix_occurrences": []},
    {"ordinal": 7, "block": "P1", "occurrence": "P_b1", "ten_index": 5,
     "type": "E4", "context_id": 1, "role": "pentagon_b1", "factor_sign": 1,
     "orientation": "direct", "fox_prefix_occurrences": [11, 10, 9, 8]},
    {"ordinal": 8, "block": "P2", "occurrence": "P_b2", "ten_index": 6,
     "type": "E4", "context_id": 27, "role": "pentagon_b2", "factor_sign": 1,
     "orientation": "direct", "fox_prefix_occurrences": [11, 10, 9]},
    {"ordinal": 9, "block": "P3", "occurrence": "P_b3", "ten_index": 7,
     "type": "E4", "context_id": 21, "role": "pentagon_b3", "factor_sign": 1,
     "orientation": "direct", "fox_prefix_occurrences": [11, 10]},
    {"ordinal": 10, "block": "P5", "occurrence": "P_b5_inverse", "ten_index": 8,
     "type": "E4", "context_id": 26, "role": "pentagon_b5_inverse_slot",
     "factor_sign": -1, "orientation": "inverse", "fox_prefix_occurrences": [11]},
    {"ordinal": 11, "block": "P4", "occurrence": "P_b4_inverse", "ten_index": 9,
     "type": "E4", "context_id": 28, "role": "pentagon_b4_inverse_slot",
     "factor_sign": -1, "orientation": "inverse", "fox_prefix_occurrences": []},
]
MUTATION_ROSTER = (
    "per_layer_ordinal", "authority_binding", "canonical_input_bytes",
    "resolved_path_traversal", "normal_generation_proof",
    "bridge_typed_occurrence_ledger", "evaluator_abi_canary",
    "raw_boundary_coefficient", "live_echelon_inherited_scale",
    "producer_checker_basis_change", "conjugator_order",
    "source_word_basis_boundary_difference", "negative_dual",
    "action_matrix", "projected_h2_exponent",
    "k_z_inverse_scalar_powered_word", "live_resource_cap",
    "positive_status_terminal", "nonpositive_false_progress",
    "duplicate_markers",
)
TASK198_SOURCE_IDENTITIES = {
    "producer": {"path": "search/d972_r07_seven_context_roof_presentation_v1.py",
                  "bytes": 137169,
                  "sha256": "6b2645b80f97256a659af81e856c086cca724b36e2a22ae70335b29ffa95d44c"},
    "checker": {"path": "crosscheck/check_d972_r07_seven_context_roof_presentation_v1.py",
                 "bytes": 157253,
                 "sha256": "001277d44dbbc2acd7e03c6ecb6c6419df84996ae188cbb4be7b18f7cfb56ca1"},
    "driver": {"path": "search/d972_r07_seven_context_roof_presentation_gha_driver_v1.g",
                "bytes": 20541,
                "sha256": "6048174be12d5f6f48508f1b2e80c87b3e1cb9df9ed348b30b6d3e19420b5068"},
}
AUTHORITY_BASENAMES = {
    "receipt": "d972_r07_seven_context_roof_presentation_v1.json",
    "manifest": "d972_r07_seven_context_roof_presentation_v1.acceptance.json",
    "producer_attestation": "d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt",
    "checker_attestation": "d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt",
}

# The checker owns an invocation-wide meter as well.  These caps mirror the
# producer's bounded work classes; no checker loop is allowed to become an
# unaccounted second full-space computation.
RESOURCE_CAPS = {
    "wall_seconds": 14400,
    "rss_bytes": 8_000_000_000,
    "input_bytes": 500_000_000,
    "checkpoint_bytes": 100_000_000,
    "serialized_bytes": 2_000_000_000,
    "relator_evaluations": 70_000,
    "affine_oracle_rounds": 1_000_000,
    "boundary_records": 1_000_000,
    "boundary_support_entries": 10_000_000,
    "membership_queries": 200_000,
    "accepted_rank": 100_000,
    "queue_actions": 500_000,
    "ancestry_words": 2_000_000,
    "ancestry_nodes": 2_000_000,
    "decoded_word_length": 4_000_000,
    "dual_correlations": 10_000_000,
    "actor_applications": 40,
    "membership_reductions": 50_000_000,
    "echelon_insertions": 10_000_000,
    "checker_work": 100_000_000,
    "receipt_records": 100_000,
}


class CheckerResourceStop(RuntimeError):
    def __init__(self, phase: str, cap: str, observed: int | float,
                 limit: int | float, last_state: str) -> None:
        self.phase, self.cap = phase, cap
        self.observed, self.limit, self.last_state = observed, limit, last_state
        super().__init__(self.typed_reason())

    def typed_reason(self) -> str:
        return (f"phase={self.phase}:cap={self.cap}:value={self.observed}:"
                f"limit={self.limit}:last_replayable_state={self.last_state}")


def _rss_bytes() -> int:
    try:
        import resource
        value = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        return value if sys.platform == "darwin" else value * 1024
    except (ImportError, AttributeError):
        return 0


class CheckerResourceMeter:
    """Live accounting for independent replay, authentication, and sealing."""
    def __init__(self, caps: dict[str, int | float] | None = None) -> None:
        self.limits = dict(caps or RESOURCE_CAPS)
        self.counters: dict[str, int | float] = {
            key: 0 for key in self.limits if key not in ("wall_seconds", "rss_bytes")}
        self.counters["wall_seconds"] = 0.0
        self.counters["rss_bytes"] = 0
        self.started = time.monotonic()
        self.phase = "initial"
        self.last_replayable_state = "RANK_ZERO_RESTART"

    def state(self, value: str) -> None:
        self.last_replayable_state = str(value)

    def check(self, phase: str | None = None) -> None:
        if phase:
            self.phase = phase
        elapsed = time.monotonic() - self.started
        self.counters["wall_seconds"] = elapsed
        rss = _rss_bytes()
        self.counters["rss_bytes"] = max(int(self.counters["rss_bytes"]), rss)
        if elapsed > float(self.limits["wall_seconds"]):
            raise CheckerResourceStop(self.phase, "wall_seconds", int(elapsed),
                                      self.limits["wall_seconds"],
                                      self.last_replayable_state)
        if rss and rss > int(self.limits["rss_bytes"]):
            raise CheckerResourceStop(self.phase, "rss_bytes", rss,
                                      self.limits["rss_bytes"],
                                      self.last_replayable_state)

    def bump(self, name: str, amount: int = 1, phase: str = "") -> None:
        self.phase = phase or self.phase
        self.counters[name] = self.counters.get(name, 0) + int(amount)
        if name != "checker_work":
            self.counters["checker_work"] = self.counters.get("checker_work", 0) + int(amount)
        self.check(self.phase)
        limit = self.limits.get(name)
        if limit is not None and self.counters[name] > limit:
            raise CheckerResourceStop(self.phase, name, self.counters[name], limit,
                                      self.last_replayable_state)
        work_limit = self.limits.get("checker_work")
        if work_limit is not None and self.counters["checker_work"] > work_limit:
            raise CheckerResourceStop(self.phase, "checker_work",
                                      self.counters["checker_work"], work_limit,
                                      self.last_replayable_state)

    def public(self) -> dict[str, Any]:
        self.check(self.phase)
        return {"phase": self.phase, "limits": dict(self.limits),
                "counters": dict(self.counters), "single_process": True,
                "last_replayable_state": self.last_replayable_state}


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha_obj(value: Any) -> str:
    return sha_bytes(canonical(value))


def _hex(value: Any, width: int, label: str) -> None:
    require(type(value) is str and len(value) == width and
            all(char in "0123456789abcdef" for char in value), label)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def mod3_row(row: dict[str, int]) -> dict[str, int]:
    return {str(key): int(value) % 3 for key, value in row.items() if int(value) % 3}


def add_row(left: dict[str, int], right: dict[str, int], scale: int = 1) -> dict[str, int]:
    out = dict(left)
    for key, value in right.items():
        z = (out.get(key, 0) + int(scale) * int(value)) % 3
        if z:
            out[key] = z
        else:
            out.pop(key, None)
    return out


def scale_row(row: dict[str, int], scale: int) -> dict[str, int]:
    return mod3_row({key: int(scale) * int(value) for key, value in row.items()})


def pairing(functional: dict[str, int], row: dict[str, int]) -> int:
    return sum(int(value) * int(row.get(key, 0))
               for key, value in functional.items()) % 3


def split_key(key: str) -> tuple[int, int, bytes]:
    first, second, third = key.split(":", 2)
    return int(first), int(second), bytes.fromhex(third)


def key(coordinate: int, component: int, blob: bytes) -> str:
    return f"{coordinate}:{component}:{blob.hex()}"


def word_reduce(word: Sequence[int]) -> list[int]:
    out: list[int] = []
    for raw in word:
        letter = int(raw)
        require(letter in (-2, -1, 1, 2), "checker signed word")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def word_inverse(word: Sequence[int]) -> list[int]:
    return [-x for x in reversed(list(word))]


def word_product(*words: Sequence[int]) -> list[int]:
    result: list[int] = []
    for word in words:
        result = word_reduce(result + list(word))
    return result


def paper_product(left: Sequence[int], right: Sequence[int]) -> list[int]:
    return context_word_product(right, left)


def context_word_reduce(word: Sequence[int]) -> list[int]:
    """Reduce signed PB3/PB4 pure-generator labels (1..6)."""
    out: list[int] = []
    for raw in word:
        letter = int(raw)
        require(letter != 0 and abs(letter) <= 6, "checker PB3/PB4 word")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def context_word_inverse(word: Sequence[int]) -> list[int]:
    return [-x for x in reversed(list(word))]


def context_word_product(*words: Sequence[int]) -> list[int]:
    result: list[int] = []
    for word in words:
        result = context_word_reduce(result + list(word))
    return result


def h2_mul(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, r = left
    ap, bp, rp = right
    return ((a + ap) % 9, (b + bp) % 9, (r + rp - b * ap) % 9)


def h2_inv(value: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, r = value
    return ((-a) % 9, (-b) % 9, (-r - a * b) % 9)


def h2_word(word: Sequence[int]) -> tuple[int, int, int]:
    value = (0, 0, 0)
    generators = {1: (1, 0, 0), 2: (0, 1, 0)}
    for letter in word:
        base = generators[abs(int(letter))]
        value = h2_mul(value, base if letter > 0 else h2_inv(base))
    return value


class IndependentEchelon:
    """A separate max-pivot, coefficient-carrying F3 implementation."""
    def __init__(self, meter: CheckerResourceMeter | None = None,
                 phase: str = "checker_echelon") -> None:
        self.rows: dict[str, dict[str, int]] = {}
        self.ancestry: dict[str, dict[str, int]] = {}
        self.raw_rows: dict[str, dict[str, int]] = {}
        self.pivots: list[str] = []
        self.meter, self.phase = meter, phase
        self.reductions = 0
        self.insertions = 0
        self.rank_raises = 0

    @staticmethod
    def combine(target: dict[str, int], source: dict[str, int], scale: int) -> None:
        for label, value in source.items():
            z = (target.get(label, 0) + int(scale) * int(value)) % 3
            if z:
                target[label] = z
            else:
                target.pop(label, None)

    def reduce(self, source: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        row = mod3_row(source)
        coefficients: dict[str, int] = {}
        for pivot in self.pivots:
            if self.meter:
                self.meter.check(self.phase + ":reduce")
            coefficient = row.get(pivot, 0)
            if coefficient:
                row = add_row(row, self.rows[pivot], -coefficient)
                self.combine(coefficients, self.ancestry[pivot], coefficient)
                self.reductions += 1
                if self.meter:
                    self.meter.bump("membership_reductions", 1,
                                    self.phase + ":reduce")
        return row, coefficients

    def add_reduced(self, source: dict[str, int], label: str,
                    ancestry: dict[str, int], raw_row: dict[str, int]) -> str:
        row = mod3_row(source)
        require(row, "checker zero insertion")
        pivot = max(row)
        coefficient = row[pivot]
        scale = 1 if coefficient == 1 else 2
        self.rows[pivot] = scale_row(row, scale)
        self.ancestry[pivot] = {label0: int(scale) * int(value) % 3
                                for label0, value in ancestry.items()
                                if int(scale) * int(value) % 3}
        self.raw_rows[label] = mod3_row(raw_row)
        self.pivots.append(pivot)
        self.pivots.sort(reverse=True)
        self.insertions += 1
        self.rank_raises += 1
        if self.meter:
            self.meter.bump("echelon_insertions", 1, self.phase + ":insert")
            self.meter.bump("accepted_rank", 1, self.phase + ":rank_raise")
        return pivot

    def insert(self, source: dict[str, int], label: str,
               raw_row: dict[str, int] | None = None) -> bool:
        source = mod3_row(source)
        self.raw_rows[label] = mod3_row(raw_row if raw_row is not None else source)
        remainder, old = self.reduce(source)
        if not remainder:
            return False
        pivot = max(remainder)
        scale = 1 if remainder[pivot] == 1 else 2
        ancestry = {label: scale}
        self.combine(ancestry, old, -scale)
        self.add_reduced(scale_row(remainder, scale), label, ancestry,
                         raw_row if raw_row is not None else source)
        return True

    def replay_raw(self, coefficients: dict[str, int]) -> dict[str, int]:
        result: dict[str, int] = {}
        for label, coefficient in coefficients.items():
            require(label in self.raw_rows and label.startswith(("B:", "K:")),
                    "checker raw coefficient label")
            result = add_row(result, self.raw_rows[label], coefficient)
        return result

    def dual(self, target: dict[str, int]) -> dict[str, int]:
        remainder, _ = self.reduce(target)
        require(remainder, "checker dual member")
        free = max(remainder)
        functional = {free: 1}
        for pivot in self.pivots:
            value = (-sum(int(coefficient) * functional.get(label, 0)
                          for label, coefficient in self.rows[pivot].items()
                          if label != pivot)) % 3
            if value:
                functional[pivot] = value
            else:
                functional.pop(pivot, None)
        for row in self.rows.values():
            if self.meter:
                self.meter.bump("dual_correlations", 1, self.phase + ":dual")
            require(pairing(functional, row) == 0, "checker dual annihilation")
        require(pairing(functional, target) != 0, "checker dual pairing")
        return functional


class CheckerOracle:
    def __init__(self, runtime: "IndependentRuntime",
                 meter: CheckerResourceMeter | None = None) -> None:
        self.runtime = runtime
        self.meter = meter
        self.total = IndependentEchelon(meter, "checker_total_echelon")
        self.boundary = IndependentEchelon(meter, "checker_boundary_echelon")
        self.boundary_records: list[dict[str, Any]] = []
        self.kernel_labels: list[str] = []

    @staticmethod
    def split(coefficients: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        return ({label: value for label, value in coefficients.items()
                 if label.startswith("B:")},
                {label: value for label, value in coefficients.items()
                 if label.startswith("K:")})

    @staticmethod
    def expand(echelon: IndependentEchelon,
               coefficients: dict[str, int]) -> dict[str, int]:
        answer: dict[str, int] = {}
        for pivot, coefficient in coefficients.items():
            require(pivot in echelon.ancestry, "checker boundary pivot ancestry")
            answer = add_row(answer, echelon.ancestry[pivot], coefficient)
        return answer

    def boundary_source(self, dual: dict[str, int], candidate: dict[str, int],
                        query_id: str) -> dict[str, Any] | None:
        boundary = IndependentRuntime.boundary_key()
        if (boundary in candidate and
                (not self.boundary_records or boundary in dual)):
            return {"row": {boundary: 1}, "coordinate": 0,
                    "provenance": {"source": "independent_complete_boundary",
                                    "query": query_id, "dual": sha_obj(dual)}}
        return None

    def add_boundary(self, value: dict[str, int], query_id: str) -> None:
        index = len(self.boundary_records)
        label = f"B:{index}"
        total_remainder, total_coefficients = self.total.reduce(value)
        boundary_remainder, boundary_coefficients = self.boundary.reduce(value)
        left = self.total.insert(value, label, value)
        right = self.boundary.insert(value, label, value)
        require(right, "checker duplicate active boundary")
        total_ancestry = (self.total.ancestry[max(total_remainder)] if left else
                          self.expand(self.total, total_coefficients))
        boundary_ancestry = (self.boundary.ancestry[max(boundary_remainder)] if right else
                             self.expand(self.boundary, boundary_coefficients))
        require(self.total.replay_raw(total_ancestry) == mod3_row(value) and
                self.boundary.replay_raw(boundary_ancestry) == mod3_row(value),
                "checker boundary coefficient replay")
        if self.meter:
            self.meter.bump("boundary_records", 1, "checker_boundary_insert")
            self.meter.bump("boundary_support_entries", len(value),
                            "checker_boundary_insert")
        self.boundary_records.append({"record_index": index, "raw_label": label,
                                      "query": query_id, "coordinate": 0,
                                      "row": mod3_row(value), "inserted": right,
                                      "total_inserted": left,
                                      "provenance": {"source": "independent_complete_boundary"},
                                      "total_ancestry": total_ancestry,
                                      "boundary_ancestry": boundary_ancestry})

    def add_kernel(self, candidate: dict[str, int], label: str,
                   normalized: dict[str, int], ancestry: dict[str, int]) -> None:
        self.total.raw_rows[label] = mod3_row(candidate)
        require(self.total.replay_raw(ancestry) == mod3_row(normalized),
                "checker kernel coefficient replay")
        self.total.add_reduced(normalized, label, ancestry, candidate)
        self.kernel_labels.append(label)

    def query(self, candidate: dict[str, int], query_id: str) -> dict[str, Any]:
        while True:
            if self.meter:
                self.meter.state("query=" + query_id)
                self.meter.bump("affine_oracle_rounds", 1,
                                "checker_membership")
                self.meter.bump("membership_queries", 1, "checker_membership")
            remainder, coefficients = self.total.reduce(candidate)
            if not remainder:
                require(self.total.replay_raw(coefficients) == mod3_row(candidate),
                        "checker positive coefficient replay")
                boundary, kernel = self.split(coefficients)
                return {"member": True, "reduction_coefficients": coefficients,
                        "boundary_coefficients": boundary, "k_coefficients": kernel,
                        "boundary_complete": True, "replay": True}
            dual = self.total.dual(candidate)
            active = self.boundary_source(dual, candidate, query_id)
            if active is not None:
                self.add_boundary(active["row"], query_id)
                continue
            pairing_value = pairing(dual, candidate)
            require(pairing_value != 0, "checker negative target pairing")
            reduced_part = add_row(candidate, remainder, -1)
            require(self.total.replay_raw(coefficients) == reduced_part,
                    "checker reduced coefficient replay")
            pivot = max(remainder)
            scale = 1 if remainder[pivot] == 1 else 2
            normalized = scale_row(remainder, scale)
            normalized_ancestry = {label: (-scale * value) % 3
                                  for label, value in coefficients.items()
                                  if -scale * value % 3}
            return {"member": False, "dual": dual, "pairing": pairing_value,
                    "remainder": remainder, "normalized": normalized,
                    "normalization_scale": scale,
                    "reduction_coefficients": coefficients,
                    "normalized_ancestry_without_new_label": normalized_ancestry,
                    "boundary_coefficients": {k: v for k, v in normalized_ancestry.items()
                                               if k.startswith("B:")},
                    "k_coefficients": {k: v for k, v in normalized_ancestry.items()
                                       if k.startswith("K:")},
                    "full_zero_correlation": True, "replay": True}

    def boundary_membership(self, candidate: dict[str, int]) -> dict[str, Any]:
        if self.meter:
            self.meter.bump("membership_queries", 1, "checker_boundary_membership")
        remainder, coefficients = self.boundary.reduce(candidate)
        require(not remainder and self.boundary.replay_raw(coefficients) ==
                mod3_row(candidate), "checker source boundary replay")
        return {"member": True, "boundary_coefficients": coefficients,
                "k_coefficients": {}, "boundary_complete": True, "replay": True}


class IndependentRuntime:
    synthetic = True

    def __init__(self, contexts: list[dict[str, Any]],
                 meter: CheckerResourceMeter | None = None) -> None:
        self.contexts = contexts
        self.meter = meter
        self.rows: dict[tuple[int, ...], dict[str, int]] = {}
        self.actors = {(coordinate, letter): bytes(40 if coordinate < 5 else 154)
                       for coordinate in range(10) for letter in (1, -1, 2, -2)}
        if self.meter:
            for _actor in self.actors.values():
                self.meter.bump("actor_applications", 1, "checker_actor_cache")

    @staticmethod
    def e0() -> str:
        return key(0, 1, b"\x01")

    @staticmethod
    def e1() -> str:
        return key(1, 1, b"\x01")

    @staticmethod
    def boundary_key() -> str:
        return key(0, 2, b"\x02")

    def put(self, word: Sequence[int], row: dict[str, int]) -> None:
        self.rows[tuple(word_reduce(word))] = mod3_row(row)

    def defect(self, word: Sequence[int]) -> dict[str, int]:
        clean = tuple(word_reduce(word))
        require(clean in self.rows, "checker evaluator source word")
        if self.meter:
            self.meter.bump("relator_evaluations", 1, "checker_defect")
        return dict(self.rows[clean])

    def evaluate(self, word: Sequence[int]) -> tuple[dict[str, int], list[dict[str, Any]]]:
        clean = word_reduce(word)
        defect = self.defect(clean)
        values = []
        for context in self.contexts:
            chain = {label: value for label, value in defect.items()
                     if int(label.split(":", 1)[0]) == context["index"]}
            values.append({"context": context["index"], "type": context["type"],
                           "context_id": context["context_id"], "source_word": list(clean),
                           "substituted_word": list(clean), "roof_identity": True,
                           "base_blob": self.actors[(context["index"], 1)].hex(),
                           "chain": chain})
        return defect, values

    def action(self, row: dict[str, int], letter: int) -> dict[str, int]:
        result: dict[str, int] = {}
        if self.meter:
            self.meter.bump("checker_work", 1, "checker_action")
        # The independent implementation sorts keys and uses a reverse
        # traversal, unlike the producer's insertion-order buckets.
        for label in sorted(row, reverse=True):
            coordinate, component, blob = split_key(label)
            coefficient = int(row[label])
            if component != 1 or blob != b"\x01":
                moved = label
                result[moved] = (result.get(moved, 0) + coefficient) % 3
            elif letter in (1, -1) and coordinate in (0, 1):
                moved = key(1 - coordinate, component, blob)
                result[moved] = (result.get(moved, 0) + coefficient) % 3
            elif letter == 2 and coordinate == 1:
                result[self.e1()] = (result.get(self.e1(), 0) + coefficient) % 3
                result[self.e0()] = (result.get(self.e0(), 0) + coefficient) % 3
            elif letter == -2 and coordinate == 1:
                result[self.e1()] = (result.get(self.e1(), 0) + coefficient) % 3
                result[self.e0()] = (result.get(self.e0(), 0) + 2 * coefficient) % 3
            else:
                result[label] = (result.get(label, 0) + coefficient) % 3
        return mod3_row(result)

    @staticmethod
    def group_product(*words: Sequence[int]) -> list[int]:
        return word_product(*words)

    @staticmethod
    def group_identity(word: Sequence[int]) -> bool:
        return h2_word(word) == (0, 0, 0)


def contexts() -> list[dict[str, Any]]:
    x, y = [1], [3]
    z = context_word_inverse(paper_product(x, y))
    u = context_word_inverse(paper_product(y, x))
    pairs = [(x, y), (x, z), (y, z), (u, x), (u, y),
             ([4], [6]), (paper_product([1], [2]), paper_product([5], [6])),
             ([1], [4]), (paper_product([2], [4]), [6]),
             ([1], paper_product([4], [5]))]
    return [{"index": index, "type": CONTEXT_TYPES[index],
             "context_id": CONTEXT_IDS[index], "tag": CONTEXT_TAGS[index],
             "source_substitution": list(CONTEXT_SOURCES[index]),
             "left": list(left), "right": list(right),
             "block": 1 if index < 5 else 3}
            for index, (left, right) in enumerate(pairs)]


def toy_spec() -> tuple[list[list[int]], list[dict[str, int]]]:
    w0 = [-1, -2, 1, 2] * 6
    w1 = [1, -1]
    words = [w0, w1, [1, 2, -1, -2], [2, -1, -2, 1],
             [1, 2, -1, -2, 1], [2, -2, 1, -1]]
    e0, e1, boundary = IndependentRuntime.e0(), IndependentRuntime.e1(), IndependentRuntime.boundary_key()
    return words, [{boundary: 1, e0: 1}, {e1: 1}, {e0: 1},
                   {e0: 1, e1: 1}, {boundary: 1}, {}]


def make_runtime(meter: CheckerResourceMeter | None = None) -> IndependentRuntime:
    runtime = IndependentRuntime(contexts(), meter)
    words, rows = toy_spec()
    for word, row in zip(words, rows):
        runtime.put(word, row)
    for base_word, base_row in list(runtime.rows.items()):
        current, current_row = base_word, base_row
        for _depth in range(2):
            for letter in (1, -1, 2, -2):
                current = tuple(word_reduce([letter] + list(current) + [-letter]))
                current_row = runtime.action(current_row, letter)
                runtime.put(current, current_row)
    w0 = words[0]
    runtime.put(word_reduce(w0 * 2), add_row(runtime.rows[tuple(w0)], runtime.rows[tuple(w0)]))
    return runtime


def depth_two_canary(runtime: IndependentRuntime) -> dict[str, Any]:
    base = {IndependentRuntime.e0(): 1}
    def apply_outer_first(outer_first: Sequence[int]) -> dict[str, int]:
        value = dict(base)
        for letter in reversed(list(outer_first)):
            value = runtime.action(value, int(letter))
        return value
    ba, ab = apply_outer_first([2, 1]), apply_outer_first([1, 2])
    require(ba != ab, "checker depth-two noncommuting action")
    literal = word_reduce([2, 1] + [1, 2] * 2 + [-1, -2])
    return {"conjugator": [2, 1], "composition": "outer_first_apply_reversed",
            "conjugated_word": literal, "ba_value": ba, "ab_value": ab,
            "noncommuting": True}


class DAGReplay:
    def __init__(self, nodes: Sequence[dict[str, Any]], runtime: IndependentRuntime) -> None:
        self.nodes = list(nodes)
        self.runtime = runtime
        self.meter = runtime.meter

    def evaluate(self, index: int) -> dict[str, int]:
        if self.meter:
            self.meter.check("checker_ancestry_evaluate")
        item = self.nodes[index]
        if item["op"] == "source":
            return self.runtime.defect(item["word"])
        if item["op"] in ("action", "conjugate"):
            return self.runtime.action(self.evaluate(int(item["child"])),
                                       int(item["letter"]))
        result: dict[str, int] = {}
        for term in item["terms"]:
            result = add_row(result, self.evaluate(int(term["node"])),
                             int(term["coefficient"]))
        return result

    def materialize(self, index: int, cap: int = 4_000_000) -> list[int]:
        require(0 <= index < len(self.nodes), "checker word DAG node")
        # Decode with an explicit work stack.  A child expression is never
        # flattened into a parent list, and every emitted letter is checked
        # against the cap before a potentially long inherited word can grow.
        output: list[int] = []
        stack: list[tuple[str, Any]] = [("node", (index, 1))]
        while stack:
            if self.meter:
                self.meter.check("checker_ancestry_materialize")
            kind, payload = stack.pop()
            if kind == "letter":
                output.append(int(payload))
            else:
                current, coefficient = payload
                item = self.nodes[int(current)]
                op = item["op"]
                coefficient = int(coefficient) % 3
                if op == "source":
                    for _ in range(coefficient):
                        for letter in reversed(item["word"]):
                            stack.append(("letter", int(letter)))
                elif op == "conjugate":
                    require(coefficient == 1, "checker weighted conjugator")
                    letter = int(item["letter"])
                    stack.append(("letter", -letter))
                    stack.append(("node", (int(item["child"]), 1)))
                    stack.append(("letter", letter))
                else:
                    raise RuntimeError("checker linear/action literal word node")
            require(len(output) <= cap, "checker decoded word cap")
            if self.meter and kind == "letter":
                self.meter.bump("decoded_word_length", 1,
                                "checker_ancestry_materialize")
        if self.meter:
            self.meter.bump("ancestry_words", len(output),
                            "checker_ancestry_materialize")
        return word_reduce(output)


def build_checker_kernel(runtime: IndependentRuntime,
                         words: Sequence[Sequence[int]],
                         meter: CheckerResourceMeter | None = None) -> dict[str, Any]:
    meter = meter or runtime.meter
    oracle = CheckerOracle(runtime, meter)
    basis: list[dict[str, Any]] = []
    queue: list[int] = []
    initials: list[dict[str, Any]] = []
    for ordinal, word0 in enumerate(words, 1):
        if meter:
            meter.state(f"checker_presentation_ordinal={ordinal}")
        word = word_reduce(word0)
        defect, values = runtime.evaluate(word)
        query = oracle.query(defect, f"R:{ordinal}")
        initials.append({"ordinal": ordinal, "source_word": word,
                         "source_word_sha256": sha_obj(word), "defect": defect,
                         "values": values, "membership": query})
        if query["member"]:
            continue
        index, label = len(basis), f"K:{len(basis)}"
        scale, normalized = int(query["normalization_scale"]), query["normalized"]
        old = query["reduction_coefficients"]
        ancestry = {label: scale}
        for source, coefficient in old.items():
            ancestry[source] = (ancestry.get(source, 0) - scale * int(coefficient)) % 3
        ancestry = {source: coefficient for source, coefficient in ancestry.items() if coefficient % 3}
        oracle.add_kernel(defect, label, normalized, ancestry)
        difference = add_row(defect, normalized, -1)
        boundary = oracle.boundary_membership(difference)
        basis.append({"index": index, "source_id": label, "row": normalized,
                      "raw_defect": defect, "source_word": word,
                      "membership": query, "boundary_difference": difference,
                      "boundary_receipt": boundary, "values": values})
        queue.append(index)
        if meter:
            meter.bump("receipt_records", 1, "checker_initial_receipt")
            meter.bump("queue_actions", 1, "checker_kernel_enqueue")
    cursor = 0
    while cursor < len(queue):
        basis_index = queue[cursor]
        cursor += 1
        if meter:
            meter.state(f"checker_queue={cursor}/{len(queue)}:basis={basis_index}")
        parent = basis[basis_index]
        for letter in (-2, -1, 1, 2):
            moved = runtime.action(parent["row"], letter)
            query = oracle.query(moved, f"T:{basis_index}:{letter}")
            if query["member"]:
                continue
            # This branch is part of the independent implementation, even
            # though the bounded fixture has no extra rank raises.
            index, label = len(basis), f"K:{len(basis)}"
            scale, normalized = int(query["normalization_scale"]), query["normalized"]
            old = query["reduction_coefficients"]
            ancestry = {label: scale}
            for source, coefficient in old.items():
                ancestry[source] = (ancestry.get(source, 0) - scale * int(coefficient)) % 3
            ancestry = {source: coefficient for source, coefficient in ancestry.items() if coefficient % 3}
            source_word = word_reduce([letter] + parent["source_word"] + [-letter])
            direct, values = runtime.evaluate(source_word)
            oracle.add_kernel(moved, label, normalized, ancestry)
            difference = add_row(direct, normalized, -1)
            boundary = oracle.boundary_membership(difference)
            basis.append({"index": index, "source_id": label, "row": normalized,
                          "raw_defect": moved, "source_word": source_word,
                          "membership": query, "boundary_difference": difference,
                          "boundary_receipt": boundary, "values": values})
            queue.append(index)
            if meter:
                meter.bump("receipt_records", 1, "checker_translate_receipt")
                meter.bump("queue_actions", 1, "checker_kernel_enqueue")
    require(cursor == len(queue) and len(basis) == len(queue),
            "checker queue exhaustion")
    initial_replay = []
    for relation in initials:
        if meter:
            meter.state(f"checker_replay_initial={relation['ordinal']}")
        replay = oracle.query(relation["defect"], f"replay:R:{relation['ordinal']}")
        require(replay["member"], "checker initial replay")
        initial_replay.append(replay)
    translate_replay = []
    matrices: dict[str, dict[str, dict[str, int]]] = {str(letter): {}
                                                      for letter in (1, -1, 2, -2)}
    for item in basis:
        for letter in (1, -1, 2, -2):
            if meter:
                meter.state(f"checker_replay_action={item['index']}:{letter}")
            moved = runtime.action(item["row"], letter)
            replay = oracle.query(moved, f"replay:T:{item['index']}:{letter}")
            require(replay["member"], "checker action replay")
            translate_replay.append({"basis": item["index"], "letter": letter,
                                     "row": moved, "membership": replay})
            matrices[str(letter)][str(item["index"])] = dict(replay["k_coefficients"])
    rank = len(basis)
    require(all(len(matrices[str(letter)]) == rank for letter in (1, -1, 2, -2)),
            "checker complete matrices")
    def compose(left: dict[str, dict[str, int]],
                right: dict[str, dict[str, int]]) -> dict[str, dict[str, int]]:
        answer: dict[str, dict[str, int]] = {}
        for source in range(rank):
            column: dict[str, int] = {}
            for middle, coefficient in right.get(str(source), {}).items():
                middle_index = middle[2:] if middle.startswith("K:") else middle
                for target, value in left.get(str(middle_index), {}).items():
                    column[target] = (column.get(target, 0) +
                                      int(coefficient) * int(value)) % 3
            answer[str(source)] = {k: v for k, v in column.items() if v % 3}
        return answer
    identity = {str(index): {f"K:{index}": 1} for index in range(rank)}
    inverse_products: dict[str, bool] = {}
    for positive, negative_letter in (("1", "-1"), ("2", "-2")):
        require(compose(matrices[positive], matrices[negative_letter]) == identity and
                compose(matrices[negative_letter], matrices[positive]) == identity,
                "checker action inverse equations")
        inverse_products[positive + negative_letter] = True
        inverse_products[negative_letter + positive] = True
    for item in basis:
        cube = runtime.group_product(item["source_word"], item["source_word"],
                                     item["source_word"])
        require(runtime.group_identity(cube), "checker source-word cube replay")
    for left, right in zip(basis, basis[1:]):
        commutator = runtime.group_product(
            left["source_word"], right["source_word"],
            word_inverse(left["source_word"]), word_inverse(right["source_word"]))
        require(runtime.group_identity(commutator),
                "checker source-word commutator replay")
    negative = oracle.query({"9:9:ff": 1}, "NEGATIVE_DUAL")
    require(not negative["member"] and negative["pairing"] != 0, "checker negative dual")
    if meter:
        meter.check("checker_kernel_complete")
    return {"oracle": oracle, "basis": basis, "initials": initials,
            "initial_replay": initial_replay, "translate_replay": translate_replay,
            "matrices": matrices, "inverse_products": inverse_products, "negative": negative,
            "rank": rank, "action_stats": {"reductions": oracle.total.reductions,
            "insertions": oracle.total.insertions, "rank_raises": oracle.total.rank_raises},
            "resource": None if meter is None else meter.public()}


def change_map(rows: Sequence[dict[str, int]], target: IndependentEchelon) -> list[dict[str, Any]]:
    result = []
    for index, row in enumerate(rows):
        remainder, coefficients = target.reduce(row)
        require(not remainder, "checker basis change span")
        require(target.replay_raw(coefficients) == mod3_row(row),
                "checker basis change replay")
        result.append({"source_index": index,
                       "target_coefficients": {k: v for k, v in coefficients.items()
                                                if k.startswith("K:")},
                       "boundary_coefficients": {k: v for k, v in coefficients.items()
                                                 if k.startswith("B:")},
                       "replay": True})
    return result


def validate_synthetic_fixture(fixture: dict[str, Any]) -> None:
    require(fixture.get("schema") == SELFTEST_SCHEMA and fixture.get("synthetic") is True,
            "checker fixture schema")
    require(fixture.get("mutation_count") == len(MUTATION_ROSTER),
            "checker fixture mutation count")
    authority = fixture.get("authority", {})
    require(authority.get("synthetic") is True and
            authority.get("schema") == TASK198_MANIFEST_SCHEMA and
            authority.get("accepted_receipt_basename") == "synthetic-task198.json",
            "checker synthetic authority")
    expected = fixture.get("expected", {})
    require(expected.get("contexts") == 10 and expected.get("min_rank") == 2 and
            expected.get("types") == list(CONTEXT_TYPES) and
            expected.get("context_ids") == list(CONTEXT_IDS) and
            expected.get("e3_c21_e4_c21_distinct") is True and
            expected.get("complete_toy_presentation_rows") == 6 and
            expected.get("queue_exhaustion") is True and
            expected.get("positive_depth_two_noncommuting") is True and
            expected.get("negative_dual") is True and
            expected.get("alternate_checker_basis") is True and
            expected.get("typed_resource_stop") is True and
            expected.get("order_formula") == "3^t" and
            expected.get("nilpotence_formula") == "2t+1" and
            fixture.get("production_forbidden") is True and
            fixture.get("forbidden_outputs") ==
            ["d1", "e1", "mu1", "pointed_multiplier", "endpoint", "lift",
             "fake", "Ihara_witness"],
            "checker fixture expected ownership")


def validate_nonpositive(receipt: dict[str, Any]) -> None:
    status, terminal = receipt.get("status"), receipt.get("terminal")
    require(type(status) is str and status == terminal and
            (status.startswith((UNKNOWN_INPUT, UNKNOWN_RESOURCE, "STATIC_BLOCKED"))),
            "checker nonpositive status/terminal")
    require(type(receipt.get("reason")) is str and receipt["reason"],
            "checker typed reason")
    require(receipt.get("A4_presentation_input") == 0 and
            receipt.get("A4_invariant_closure") == 0 and
            receipt.get("A4_word_bearing_K") == 0,
            "checker nonpositive milestone zero")
    flags = receipt.get("forbidden_downstream", {})
    require(type(flags) is dict and all(item is False for item in flags.values()),
            "checker nonpositive downstream flags")
    if status.startswith(UNKNOWN_RESOURCE):
        result = receipt.get("result", {})
        require(result.get("rank_zero_restart") is True and
                all(name in result for name in
                    ("cap", "observed", "limit", "phase", "last_replayable_state")),
                "checker resource witness")


def producer_certificate_valid(value: dict[str, Any]) -> None:
    require(value.get("status") == "PASS" and value.get("terminal") == SELFTEST_TERMINAL and
            value.get("marker_count") == 1, "checker producer selftest envelope")
    authority = value.get("authority", {})
    require(authority == {
        "synthetic": True, "schema": TASK198_MANIFEST_SCHEMA,
        "accepted_receipt_basename": "synthetic-task198.json",
        "ordinal_roster": [1, 2, 3], "canonical_bytes": True,
        "path": "ci/in/synthetic-task198.json"}, "checker authority owner")
    require(value.get("contexts") == contexts(), "checker producer typed contexts")
    bridge = value.get("bridge", {})
    require(bridge.get("normal_generation_exact") is True and
            bridge.get("eleven_occurrences") is True and
            bridge.get("ten_to_eleven") == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
            bridge.get("eleven_delete_duplicate") == [0, 1, 2, 3, 5, 6, 7, 8, 9, 10] and
            bridge.get("seven_blocks") == [[0, 1, 2], [3, 0, 4], [5], [6], [7], [8], [9]] and
            [item.get("ten_index") for item in bridge.get("occurrence_ledger", [])] ==
            [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
            [item.get("factor_sign") for item in bridge.get("occurrence_ledger", [])] ==
            [1, -1, 1, -1, -1, 1, 1, 1, 1, -1, -1] and
            bridge.get("marked_inverse_replay_count") == 4 and
            bridge.get("occurrence_ledger_sha256") == sha_obj(bridge.get("occurrence_ledger")),
            "checker bridge owner")
    evaluator = value.get("evaluator", {})
    require(evaluator.get("abi_complete") is True and
            evaluator.get("canary_digest") == sha_obj(
                {"x": [1], "y": [2], "x_inverse": [-1], "xy": [1, 2],
                 "depth_two": True}), "checker evaluator owner")
    kernel = value.get("kernel", {})
    rank = kernel.get("rank")
    require(type(rank) is int and rank >= 2 and kernel.get("order") == 3 ** rank and
            kernel.get("nilpotence_bound") == 2 * rank + 1 and
            kernel.get("complete") is True and
            kernel.get("queue_cursor") == kernel.get("queue_actions") and
            len(kernel.get("initial_defects", [])) == 6 and
            len(kernel.get("initial_replay", [])) == 6 and
            len(kernel.get("translate_replay", [])) == 4 * rank,
            "checker producer closure shape")
    require(kernel.get("basis_digest") == sha_obj([item["row"] for item in kernel["basis"]]) and
            kernel.get("boundary_records"), "checker producer basis digest")
    require(len(kernel.get("group_replay", [])) == rank and
            len(kernel.get("commutator_replay", [])) == max(0, rank - 1) and
            all(item.get("cube_identity") is True for item in kernel["group_replay"]) and
            all(item.get("identity") is True for item in kernel["commutator_replay"]),
            "checker producer direct group replay")
    stats = kernel.get("echelon_stats", {})
    require(all(type(stats.get(view, {}).get(field)) is int and
                stats[view][field] >= 0
                for view in ("total", "boundary", "alternate")
                for field in ("insertions", "reductions", "rank_raises")) and
            stats["total"]["rank_raises"] ==
            stats["boundary"]["rank_raises"] + rank and
            stats["total"]["insertions"] == stats["total"]["rank_raises"],
            "checker live echelon counts")
    require(kernel["boundary_records"][0].get("row") ==
            {IndependentRuntime.boundary_key(): 1} and
            kernel["basis"][0].get("normalized_ancestry") ==
            {"B:0": 2, "K:0": 1}, "checker raw/inherited coefficient owner")
    require(all(item.get("boundary_receipt", {}).get("replay") is True
                for item in kernel["basis"]), "checker source boundary owner")
    matrices = kernel.get("action_matrices", {})
    require(all(len(matrices.get(str(letter), {})) == rank
                for letter in (1, -1, 2, -2)) and
            all(kernel.get("inverse_products", {}).values()),
            "checker producer action matrices")
    changes = kernel.get("basis_change", {})
    require(all(item.get("replay") is True for item in
                changes.get("producer_to_alternate", [])) and
            all(item.get("replay") is True for item in
                changes.get("alternate_to_producer", [])),
            "checker producer basis changes")
    negative = kernel.get("negative_dual", {})
    require(negative.get("member") is False and negative.get("pairing", 0) != 0 and
            negative.get("full_zero_correlation") is True,
            "checker producer negative dual")
    anchor = kernel.get("projection_anchor", {})
    receipts = anchor.get("basis_receipts", [])
    require(len(receipts) == rank and any(anchor.get("basis_projections", [])) and
            anchor.get("basis_projections") == [
                (h2_word(item["source_word"])[2] // 3) % 3
                for item in kernel["basis"]],
            "checker producer projection")
    selected = anchor["selected_index"]
    scalar = anchor["inverse_scalar"]
    require(selected == next(i for i, item in enumerate(anchor["basis_projections"]) if item) and
            scalar in (1, 2) and anchor.get("word_exponent") == scalar and
            anchor.get("source_word") == word_reduce(receipts[selected]["source_word"] * scalar) and
            h2_word(anchor["source_word"]) == (0, 0, 3) and
            anchor.get("d1_z0") == [0, 0, 3] and
            anchor.get("delta0_identity") is True and
            anchor.get("delta1_k_membership") is True,
            "checker producer v247 anchor")
    stop = value.get("resource_stop", {})
    require(stop.get("terminal") == UNKNOWN_RESOURCE and
            stop.get("rank_zero_restart") is True and
            int(stop.get("observed", 0)) > int(stop.get("limit", 0)) and
            stop.get("last_replayable_state") == "RANK_ZERO_RESTART",
            "checker producer resource witness")
    require(all(flag is False for flag in value.get("forbidden_downstream", {}).values()),
            "checker producer downstream")


def mutate(name: str, value: dict[str, Any]) -> None:
    if name == "per_layer_ordinal": value["authority"]["ordinal_roster"][0] = 2
    elif name == "authority_binding": value["authority"]["accepted_receipt_basename"] = "wrong"
    elif name == "canonical_input_bytes": value["authority"]["canonical_bytes"] = False
    elif name == "resolved_path_traversal": value["authority"]["path"] = "ci/in/../out/escape"
    elif name == "normal_generation_proof": value["bridge"]["normal_generation_exact"] = False
    elif name == "bridge_typed_occurrence_ledger": value["bridge"]["occurrence_ledger"][4]["ten_index"] = 7
    elif name == "evaluator_abi_canary": value["evaluator"]["canary_digest"] = "bad"
    elif name == "raw_boundary_coefficient":
        value["kernel"]["boundary_records"][0]["row"][IndependentRuntime.boundary_key()] = 2
    elif name == "live_echelon_inherited_scale": value["kernel"]["basis"][0]["normalized_ancestry"]["K:0"] = 2
    elif name == "producer_checker_basis_change": value["kernel"]["basis_change"]["producer_to_alternate"][0]["replay"] = False
    elif name == "conjugator_order": value["depth_two_canary"]["composition"] = "left_to_right"
    elif name == "source_word_basis_boundary_difference": value["kernel"]["basis"][0]["boundary_receipt"]["replay"] = False
    elif name == "negative_dual": value["kernel"]["negative_dual"]["pairing"] = 0
    elif name == "action_matrix": value["kernel"]["action_matrices"]["1"] = {}
    elif name == "projected_h2_exponent": value["kernel"]["projection_anchor"]["basis_projections"][0] = 0
    elif name == "k_z_inverse_scalar_powered_word": value["kernel"]["projection_anchor"]["inverse_scalar"] = 0
    elif name == "live_resource_cap": value["resource_stop"]["observed"] = 0
    elif name == "positive_status_terminal": value["status"] = value["terminal"] = "COMPLETE"
    elif name == "nonpositive_false_progress": value["forbidden_downstream"]["fake"] = True
    elif name == "duplicate_markers": value["marker_count"] = 2
    else: raise RuntimeError("unknown mutation")


def check_mutations(receipt: dict[str, Any]) -> None:
    controls = receipt.get("mutation_controls", {})
    require(controls.get("attempted") == len(MUTATION_ROSTER) and
            controls.get("rejected") == len(MUTATION_ROSTER) and
            controls.get("names") == list(MUTATION_ROSTER) and
            controls.get("each_individual") is True,
            "checker mutation envelope")
    rejected = 0
    for name in MUTATION_ROSTER:
        mutant = copy.deepcopy(receipt)
        mutate(name, mutant)
        try:
            producer_certificate_valid(mutant)
        except (RuntimeError, KeyError, IndexError, StopIteration):
            rejected += 1
    require(rejected == len(MUTATION_ROSTER), "checker independent mutation rejection")


def replay_selftest(receipt: dict[str, Any], fixture: dict[str, Any]) -> None:
    validate_synthetic_fixture(fixture)
    meter = CheckerResourceMeter()
    body = dict(receipt)
    claimed = body.pop("self_digest_sha256", None)
    require(type(claimed) is str and claimed == sha_obj(body),
            "checker producer self digest")
    producer_certificate_valid(receipt)
    check_mutations(receipt)
    runtime = make_runtime(meter)
    words, _rows = toy_spec()
    independent = build_checker_kernel(runtime, words, meter)
    kernel = receipt["kernel"]
    canary = depth_two_canary(runtime)
    require(kernel.get("ancestry_convention") ==
            "conjugator list is outer-first; replay reverses list" and
            canary["composition"] == "outer_first_apply_reversed",
            "checker depth-two composition convention")
    require(canary["conjugated_word"] == receipt["depth_two_canary"]["conjugated_word"] and
            canary["ba_value"] == receipt["depth_two_canary"]["ba_value"] and
            canary["ab_value"] == receipt["depth_two_canary"]["ab_value"] and
            canary["noncommuting"] is True,
            "checker depth-two literal replay")
    require(independent["rank"] == kernel["rank"] and
            independent["rank"] >= fixture["expected"]["min_rank"],
            "checker independent rank")
    require(all(independent.get("inverse_products", {}).values()),
            "checker independent action closure")
    # Replay every producer initial source word, ten chain values, and defect.
    for producer_relation, checker_relation in zip(kernel["initial_defects"], independent["initials"]):
        meter.check("checker_source_replay")
        require(producer_relation.get("source_word") == checker_relation["source_word"] and
                producer_relation.get("source_word_sha256") == checker_relation["source_word_sha256"] and
                producer_relation.get("defect") == checker_relation["defect"] and
                producer_relation.get("values") == checker_relation["values"],
                "checker source/ten-chain replay")
        require(producer_relation.get("membership", {}).get("member") ==
                checker_relation.get("membership", {}).get("member"),
                "checker initial membership replay")
    # Replay all raw boundary rows and every exported raw coefficient map.  No
    # private pivot identifier is accepted as an ancestry label.
    producer_rows = {f"K:{item['index']}": item["raw_defect"]
                     for item in kernel["basis"]}
    producer_rows.update({item["raw_label"]: item["row"]
                          for item in kernel["boundary_records"]})
    def replay_membership(candidate: dict[str, int], membership: dict[str, Any]) -> None:
        coefficients = membership.get("reduction_coefficients", {})
        require(all(label in producer_rows for label in coefficients),
                "checker membership raw labels")
        replay: dict[str, int] = {}
        for label, coefficient in coefficients.items():
            replay = add_row(replay, producer_rows[label], coefficient)
        if membership.get("member") is True:
            require(replay == candidate, "checker membership coefficient replay")
    for relation in kernel["initial_defects"]:
        meter.check("checker_membership_replay")
        replay_membership(relation["defect"], relation["membership"])
    for relation in kernel["translated_records"]:
        meter.check("checker_membership_replay")
        replay_membership(relation["row"], relation["membership"])
    for relation in kernel["initial_replay"]:
        meter.check("checker_membership_replay")
        replay_membership(relation["defect"], relation["membership"])
    for relation in kernel["translate_replay"]:
        meter.check("checker_membership_replay")
        replay_membership(relation["row"], relation["membership"])
    for item in kernel["boundary_records"]:
        require(item["raw_label"].startswith("B:") and item["row"] and
                item["inserted"] is True, "checker raw boundary record")
        require(item.get("total_ancestry", {}).keys() <= producer_rows.keys() and
                item.get("boundary_ancestry", {}).keys() <= producer_rows.keys(),
                "checker boundary ancestry labels")
        for ancestry_name in ("total_ancestry", "boundary_ancestry"):
            coefficients = item.get(ancestry_name, {})
            replay: dict[str, int] = {}
            for label, coefficient in coefficients.items():
                replay = add_row(replay, producer_rows[label], coefficient)
            require(replay == item["row"] or not coefficients,
                    "checker boundary coefficient replay")
    require([item["row"] for item in kernel["boundary_records"]] ==
            [item["row"] for item in independent["oracle"].boundary_records],
            "checker independent boundary reconstruction")
    for item in kernel["basis"]:
        coefficients = item.get("normalized_ancestry", {})
        require(all(label.startswith(("B:", "K:")) for label in coefficients),
                "checker basis raw ancestry labels")
        replay: dict[str, int] = {}
        for label, coefficient in coefficients.items():
            require(label in producer_rows, "checker basis raw label")
            replay = add_row(replay, producer_rows[label], coefficient)
        require(replay == item["row"], "checker basis coefficient replay")
    negative = kernel["negative_dual"]
    functional = negative.get("dual", {})
    require(all(pairing(functional, item["row"]) == 0
                for item in kernel["basis"]) and
            all(pairing(functional, item["row"]) == 0
                for item in kernel["boundary_records"]) and
            pairing(functional, {"9:9:ff": 1}) != 0 and
            negative.get("full_zero_correlation") is True,
            "checker producer negative dual replay")
    for item, recorded in zip(kernel["basis"], kernel["group_replay"]):
        cube = word_product(item["source_word"], item["source_word"],
                            item["source_word"])
        require(h2_word(cube) == (0, 0, 0) and
                recorded.get("cube_word_sha256") == sha_obj(cube) and
                recorded.get("cube_identity") is True,
                "checker source-word cube replay")
    for recorded, left, right in zip(kernel["commutator_replay"],
                                    kernel["basis"], kernel["basis"][1:]):
        commutator = word_product(left["source_word"], right["source_word"],
                                  word_inverse(left["source_word"]),
                                  word_inverse(right["source_word"]))
        require(h2_word(commutator) == (0, 0, 0) and
                recorded.get("left") == left["index"] and
                recorded.get("right") == right["index"] and
                recorded.get("word_sha256") == sha_obj(commutator) and
                recorded.get("identity") is True,
                "checker source-word commutator replay")
    dag = DAGReplay(kernel["word_dag"], runtime)
    # Every basis word and ancestry node is decoded/replayed with a cap.
    for item in kernel["basis"]:
        literal = dag.materialize(int(item["source_word_node"]))
        require(literal == item["source_word"], "checker literal word DAG")
        ancestry_value = dag.evaluate(int(item["ancestry_node"]))
        difference = add_row(ancestry_value, item["row"], -1)
        checker_oracle: CheckerOracle = independent["oracle"]
        require(checker_oracle.boundary_membership(difference)["member"],
                "checker ancestry boundary binding")
        direct, values = runtime.evaluate(item["source_word"])
        require(direct == item["raw_defect"] and values == item["values"],
                "checker basis source replay")
        require(checker_oracle.boundary_membership(
            add_row(direct, item["row"], -1))["member"],
            "checker source/basis boundary difference")
    # Independently compare spans through explicit change-of-basis receipts;
    # producer and checker coordinate dictionaries are never equated.
    checker_oracle = independent["oracle"]
    producer_to_checker = change_map([item["row"] for item in kernel["basis"]],
                                     checker_oracle.total)
    producer_basis_target = IndependentEchelon(meter, "checker_basis_change")
    for item in kernel["boundary_records"]:
        producer_basis_target.insert(item["row"], item["raw_label"], item["row"])
    for item in kernel["basis"]:
        producer_basis_target.insert(item["row"], f"K:{item['index']}", item["row"])
    checker_to_producer = change_map(independent["basis"], producer_basis_target)
    require(len(producer_to_checker) == kernel["rank"] and
            len(checker_to_producer) == independent["rank"],
            "checker bidirectional basis change")
    # All four producer action matrices are reconstructed from the direct
    # translated rows and independently checked in the checker quotient.
    for translated in kernel["translate_replay"]:
        meter.check("checker_action_matrix_replay")
        basis_index, letter = int(translated["basis"]), int(translated["letter"])
        direct = runtime.action(kernel["basis"][basis_index]["row"], letter)
        require(direct == translated["row"], "checker producer action row")
        checked = checker_oracle.query(direct, f"producer-action:{basis_index}:{letter}")
        require(checked["member"], "checker producer action span")
        require(kernel["action_matrices"][str(letter)][str(basis_index)] ==
                translated["membership"].get("k_coefficients", {}),
                "checker producer action matrix entry")
        # Transport the producer matrix column through the explicit
        # producer-to-checker map.  Equality is tested only after replaying
        # the mapped sparse row modulo the independently rebuilt boundary.
        mapped: dict[str, int] = {}
        for source_label, coefficient in translated["membership"].get(
                "k_coefficients", {}).items():
            source_index = int(source_label[2:])
            for target_label, target_coefficient in producer_to_checker[
                    source_index]["target_coefficients"].items():
                mapped[target_label] = (mapped.get(target_label, 0) +
                                        int(coefficient) * int(target_coefficient)) % 3
        mapped_row: dict[str, int] = {}
        for target_label, coefficient in mapped.items():
            target_index = int(target_label[2:])
            mapped_row = add_row(mapped_row, independent["basis"][target_index]["row"],
                                 coefficient)
        require(checker_oracle.boundary_membership(
            add_row(direct, mapped_row, -1))["member"],
                "checker transported action matrix span")
    require(kernel.get("order_three") is True and
            kernel.get("pairwise_commutation") is True and
            kernel.get("order") == 3 ** kernel["rank"] and
            kernel.get("nilpotence_bound") == 2 * kernel["rank"] + 1,
            "checker group ledger")
    # Independently replay the v247 anchor, including the inverse scalar and
    # powered literal word, rather than trusting producer booleans.
    anchor = kernel["projection_anchor"]
    projections = []
    for item in kernel["basis"]:
        d1 = h2_word(item["source_word"])
        require(d1[:2] == (0, 0) and d1[2] in (0, 3, 6), "checker basis H2")
        projections.append((d1[2] // 3) % 3)
    require(anchor["basis_projections"] == projections, "checker H2 projection replay")
    selected = next(i for i, value in enumerate(projections) if value)
    scalar = 1 if projections[selected] == 1 else 2
    powered = word_reduce(kernel["basis"][selected]["source_word"] * scalar)
    require(anchor["selected_index"] == selected and anchor["inverse_scalar"] == scalar and
            anchor["word_exponent"] == scalar and anchor["source_word"] == powered and
            h2_word(powered) == (0, 0, 3) and anchor["d1_z0"] == [0, 0, 3],
            "checker powered v247 word")
    direct, values = runtime.evaluate(powered)
    require(values == anchor["roof_values"] and anchor["delta0_identity"] is True,
            "checker anchor ten-context replay")
    require(checker_oracle.query(direct, "checker:A4:K:z")["member"] and
            anchor["delta1_k_membership"] is True,
            "checker anchor K replay")
    meter.check("checker_selftest_complete")


def guarded_output(text: str) -> Path:
    path = Path(text)
    require(not path.is_absolute(), "checker absolute output")
    normalized = text.replace("\\", "/")
    parts = tuple(x for x in normalized.split("/") if x)
    require(len(parts) >= 3 and parts[:2] == ("ci", "out") and
            all(x not in (".", "..") for x in parts), "checker guarded output")
    root = (ROOT / "ci" / "out").resolve()
    resolved = (ROOT.joinpath(*parts)).resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise RuntimeError("checker resolved output containment") from exc
    return resolved


def guarded_authority(text: str, label: str, registered: str) -> Path:
    path = Path(text)
    require(not path.is_absolute(), label + ":absolute")
    normalized = text.replace("\\", "/")
    parts = tuple(x for x in normalized.split("/") if x)
    require(parts == ("ci", "in", registered) and all(x not in (".", "..") for x in parts),
            label + ":registered")
    root = (ROOT / "ci" / "in").resolve()
    resolved = (ROOT / "ci" / "in" / registered).resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise RuntimeError(label + ":containment") from exc
    return resolved


def authenticate_task198(args: argparse.Namespace,
                         meter: CheckerResourceMeter | None = None) -> None:
    # This independent gate is intentionally reached only for a positive
    # producer receipt.  It repeats the exact path and canonical/manifest
    # binding checks; it never delegates to the producer.
    paths = {
        name: guarded_authority(getattr(args, attr), name.upper(), AUTHORITY_BASENAMES[name])
        for name, attr in (("receipt", "task198_receipt"),
                           ("manifest", "task198_manifest"),
                           ("producer_attestation", "task198_producer_attestation"),
                           ("checker_attestation", "task198_checker_attestation"))}
    for path in paths.values():
        require(path.is_file() and path.stat().st_size > 0, "checker task198 missing authority")
    receipt_raw = paths["receipt"].read_bytes()
    manifest_raw = paths["manifest"].read_bytes()
    producer_attestation_raw = paths["producer_attestation"].read_bytes()
    checker_attestation_raw = paths["checker_attestation"].read_bytes()
    if meter:
        meter.bump("input_bytes", len(receipt_raw) + len(manifest_raw) +
                   len(producer_attestation_raw) + len(checker_attestation_raw),
                   "checker_task198_authentication")
        meter.bump("serialized_bytes", len(receipt_raw) + len(manifest_raw),
                   "checker_task198_canonical_seal")
    receipt = json.loads(receipt_raw.decode("ascii"))
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(receipt_raw == canonical(receipt) and receipt.get("schema") == TASK198_SCHEMA and
            receipt.get("status") == "COMPLETE" and
            receipt.get("terminal") == TASK198_TERMINAL,
            "checker task198 canonical envelope")
    require(producer_attestation_raw.decode("ascii") == TASK198_PRODUCER_LINE and
            checker_attestation_raw.decode("ascii") == TASK198_CHECKER_LINE,
            "checker task198 exact terminal attestations")
    body = dict(receipt)
    claimed = body.pop("self_digest_sha256", None)
    require(type(claimed) is str and claimed == sha_obj(body), "checker task198 self digest")
    delta0 = receipt.get("Delta0", {})
    presentation = delta0.get("presentation", {})
    require(delta0.get("order") == 357128352 and
            presentation.get("row_count") == PRESENTATION_ROWS and
            len(presentation.get("rows", [])) == PRESENTATION_ROWS and
            presentation.get("rows_sha256") == sha_obj(presentation["rows"]),
            "checker task198 complete rows")
    require(presentation.get("layer_counts") ==
            {"Gamma_Cayley": 6318, "action": 104, "Q0_lift": 19},
            "checker task198 layer counts")
    _hex(presentation.get("task172_legacy_rows_sha256"), 64,
         "checker task172 roster binding")
    expected_counts = (("Gamma_Cayley", 6318), ("action", 104), ("Q0_lift", 19))
    for layer, count in expected_counts:
        rows = [row for row in presentation["rows"] if row.get("layer") == layer]
        require([row.get("ordinal") for row in rows] == list(range(1, count + 1)),
                "checker layer-local ordinals")
        if meter:
            for row in rows:
                meter.state(f"checker_task198_{layer}:{row.get('ordinal')}")
                meter.bump("receipt_records", 1, "checker_task198_roster")
    proof = presentation.get("normal_generation_proof", {})
    q0_proof = proof.get("Q0_order_proof", {})
    require(proof.get("Gamma_Cayley_state_count") == 243 and
            proof.get("Gamma_Cayley_edge_count") == 6318 and
            proof.get("marked_action_loop_count") == 104 and
            proof.get("Q0_lift_count") == 19 and
            proof.get("Q0_defect_normal_closure_order") == 1469664 and
            proof.get("presentation_quotient_order_upper_bound") == 357128352 and
            proof.get("surjective_marked_image_order") == 357128352 and
            proof.get("upper_bound_equals_image_order") is True and
            proof.get("normal_closure_exact") is True and
            q0_proof.get("Q0_presentation_order_upper_bound") == 1469664 and
            q0_proof.get("Q0_marked_image_order") == 1469664 and
            presentation.get("normal_generation") is True and
            presentation.get("normal_closure_exact") is True,
            "checker normal generation proof")
    bridge = receipt.get("bridge", {})
    require(bridge.get("kernel_order") == 1 and bridge.get("image_order") == 357128352 and
            bridge.get("marked_inverse_count",
                       bridge.get("marked_inverse_replay_count")) == 4 and
            bridge.get("eleven_occurrences") is True,
            "checker complete bridge ledger")
    require(bridge.get("occurrence_ledger") == EXPECTED_OCCURRENCE_LEDGER and
            bridge.get("occurrence_ledger_sha256") == sha_obj(EXPECTED_OCCURRENCE_LEDGER) and
            bridge.get("ten_to_eleven") == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
            bridge.get("eleven_delete_duplicate") == [0, 1, 2, 3, 5, 6, 7, 8, 9, 10] and
            bridge.get("seven_blocks") == [[0, 1, 2], [3, 0, 4], [5], [6], [7], [8], [9]] and
            bridge.get("typed_coordinate_ledger_sha256") == sha_obj([
                {"construction": "d_E(C21)", "context_id": 21, "index": 0,
                 "role": "hexagon_fxy", "source": "(x,y)", "type": "E3"},
                {"construction": "d_E(C22)", "context_id": 22, "index": 1,
                 "role": "hexagon_fxz", "source": "(x,z)", "type": "E3"},
                {"construction": "d_E(C23)", "context_id": 23, "index": 2,
                 "role": "hexagon_fyz", "source": "(y,z)", "type": "E3"},
                {"construction": "d_E(C24)", "context_id": 24, "index": 3,
                 "role": "hexagon_fux", "source": "(u,x)", "type": "E3"},
                {"construction": "d_E(C25)", "context_id": 25, "index": 4,
                 "role": "hexagon_fuy", "source": "(u,y)", "type": "E3"},
                {"construction": "C1", "context_id": 1, "index": 5,
                 "role": "pentagon_b1", "source": "b1/phi234", "type": "E4"},
                {"construction": "C27", "context_id": 27, "index": 6,
                 "role": "pentagon_b2", "source": "b2/phi1_23_4", "type": "E4"},
                {"construction": "C21", "context_id": 21, "index": 7,
                 "role": "pentagon_b3", "source": "b3/phi123", "type": "E4"},
                {"construction": "C26", "context_id": 26, "index": 8,
                 "role": "pentagon_b5_inverse_slot", "source": "b5/phi12_3_4", "type": "E4"},
                {"construction": "C28", "context_id": 28, "index": 9,
                 "role": "pentagon_b4_inverse_slot", "source": "b4/phi1_2_34", "type": "E4"},
            ]),
            "checker bridge occurrence/typed ledger")
    marked_replay = bridge.get("marked_replay")
    require(type(marked_replay) is list and len(marked_replay) == 4 and
            all(item.get("left_inverse") is True and
                item.get("image_inverse") is True and
                item.get("regroup_inverse") is True for item in marked_replay),
            "checker marked inverse replay")
    relator_replay = bridge.get("relator_replay", {})
    require(type(relator_replay) is dict and
            relator_replay.get("count") == PRESENTATION_ROWS and
            relator_replay.get("all_left_and_right_inverses") is True,
            "checker bridge row replay")
    _hex(relator_replay.get("digest_sha256"), 64, "checker bridge replay digest")
    evaluator = receipt.get("evaluator", {})
    require(evaluator.get("coordinate_widths") == [40] * 5 + [154] * 5 and
            evaluator.get("relator_rows_sha256") == presentation["rows_sha256"] and
            len(evaluator.get("entry_points", {})) == 6 and
            len(evaluator.get("canaries", {})) >= 6,
            "checker evaluator ABI")
    manifest_body = dict(manifest)
    manifest_claimed = manifest_body.pop("manifest_self_digest_sha256", None)
    require(set(manifest) == {"schema", "synthetic", "accepted_receipt_basename",
                              "producer", "checker", "receipt",
                              "task198_source_identities",
                              "manifest_self_digest_sha256"} and
            manifest_raw == canonical(manifest) and
            manifest.get("schema") == TASK198_MANIFEST_SCHEMA and
            manifest.get("synthetic") is False and
            manifest.get("accepted_receipt_basename") == AUTHORITY_BASENAMES["receipt"] and
            manifest_claimed == sha_obj(manifest_body) and
            manifest.get("task198_source_identities") == TASK198_SOURCE_IDENTITIES and
            manifest.get("receipt", {}).get("bytes") == len(receipt_raw) and
            manifest.get("receipt", {}).get("sha256") == sha_bytes(receipt_raw) and
            manifest.get("receipt", {}).get("self_digest_sha256") == receipt.get("self_digest_sha256"),
            "checker exact acceptance manifest")
    for side, attestation in (("producer", producer_attestation_raw),
                              ("checker", checker_attestation_raw)):
        item = manifest[side]
        require(set(item) == {"run", "head", "artifact_id", "zip_sha256", "member",
                              "terminal_line_sha256"} and
                type(item["run"]) is str and item["run"] and
                type(item["artifact_id"]) is str and item["artifact_id"],
                "checker manifest " + side + " identity")
        _hex(item["head"], 40, "checker manifest head")
        _hex(item["zip_sha256"], 64, "checker manifest zip")
        member = item["member"]
        require(type(member) is dict and set(member) == {"basename", "bytes", "sha256"} and
                member["basename"] == AUTHORITY_BASENAMES["receipt"] and
                member["bytes"] == len(receipt_raw) and
                member["sha256"] == sha_bytes(receipt_raw),
                "checker manifest member binding")
        _hex(item["terminal_line_sha256"], 64, "checker terminal line digest")
        require(item["terminal_line_sha256"] == sha_bytes(attestation),
                "checker terminal line binding")


def check_production(args: argparse.Namespace) -> str:
    meter = CheckerResourceMeter()
    receipt_path = guarded_output(args.producer_receipt)
    receipt_raw = receipt_path.read_bytes()
    meter.bump("input_bytes", len(receipt_raw), "checker_output_authentication")
    value = json.loads(receipt_raw.decode("ascii"))
    meter.bump("serialized_bytes", len(receipt_raw), "checker_output_seal")
    body = dict(value)
    claimed = body.pop("self_digest_sha256", None)
    require(value.get("schema") == SCHEMA and claimed == sha_obj(body),
            "checker producer envelope")
    terminal = value.get("terminal")
    if terminal.startswith((UNKNOWN_INPUT, UNKNOWN_RESOURCE, "STATIC_BLOCKED")):
        validate_nonpositive(value)
        return terminal
    require(terminal == ISO and value.get("status") == "COMPLETE" and
            value.get("A4_presentation_input") == 1 and
            value.get("A4_invariant_closure") == 1 and
            value.get("A4_word_bearing_K") == 1,
            "checker positive terminal ABI")
    authenticate_task198(args, meter)
    meter.check("checker_positive_deferred")
    # Positive semantic replay is intentionally not run in this static-blocked
    # commission; the full branch is still an explicit owner for later audit.
    raise RuntimeError("checker positive runtime deferred to independent audit")


def load(path: str) -> dict[str, Any]:
    return json.loads(Path(path).read_bytes().decode("ascii"))


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    p.add_argument("--selftest", action="store_true")
    p.add_argument("--fixture")
    p.add_argument("--producer-receipt")
    p.add_argument("--task198-receipt", default="ci/in/" + AUTHORITY_BASENAMES["receipt"])
    p.add_argument("--task198-manifest", default="ci/in/" + AUTHORITY_BASENAMES["manifest"])
    p.add_argument("--task198-producer-attestation",
                   default="ci/in/" + AUTHORITY_BASENAMES["producer_attestation"])
    p.add_argument("--task198-checker-attestation",
                   default="ci/in/" + AUTHORITY_BASENAMES["checker_attestation"])
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest:
            require(args.fixture is not None and args.producer_receipt is not None,
                    "checker selftest inputs")
            receipt = load(str(guarded_output(args.producer_receipt)))
            fixture = load(args.fixture)
            replay_selftest(receipt, fixture)
            print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_PASS "
                  "terminal=SELFTEST_COMPLETE mutation_attempted=20 mutation_rejected=20")
            return 0
        require(args.producer_receipt is not None, "checker production receipt")
        terminal = check_production(args)
        print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_PASS terminal=" + terminal)
        return 0
    except (RuntimeError, OSError, ValueError, json.JSONDecodeError) as exc:
        print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_NONPOSITIVE reason=" + str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

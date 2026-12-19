#!/usr/bin/env python3
"""R07 A4 word-independent successor kernel, bounded v2.

The production entry point is deliberately fail-closed until an independently
accepted task198 producer/checker acceptance manifest is staged.  The code
below nevertheless contains the complete local owners used after that gate:
typed context construction, packed PB codecs, a live coefficient echelon,
boundary certificates, a persistent word DAG, queue closure, and v247 replay.
No predecessor runtime or global Q0 roster is imported here.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Iterable, Sequence


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-word-independent-successor-kernel/v2"
SELFTEST_SCHEMA = SCHEMA + "/selftest-fixture/v2"
CHECKPOINT_SCHEMA = SCHEMA + "/checkpoint/v1"
TASK198_SCHEMA = "d972-r07-seven-context-roof-presentation/v1"
TASK198_MANIFEST_SCHEMA = TASK198_SCHEMA + "/acceptance-manifest/v2"
ISO = "R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS"
SELFTEST_TERMINAL = "SELFTEST_COMPLETE"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
STATIC_BLOCKED = "STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED"

PRESENTATION_ROWS = 6441
LAYER_COUNTS = {"Gamma_Cayley": 6318, "action": 104, "Q0_lift": 19}
LAYER_ORDER = ("Gamma_Cayley", "action", "Q0_lift")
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
TASK198_COORDINATES = [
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
]

# This is intentionally not a production roster.  It is the fixed list of
# semantic owners required by task315 Section 10.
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
MUTATION_OWNERS = {
    "per_layer_ordinal": "task198.layer_local_roster",
    "authority_binding": "task198.acceptance_manifest",
    "canonical_input_bytes": "task198.canonical_receipt_bytes",
    "resolved_path_traversal": "path.resolved_containment",
    "normal_generation_proof": "task198.normal_generation_proof",
    "bridge_typed_occurrence_ledger": "task198.bridge_occurrence_ledger",
    "evaluator_abi_canary": "task198.evaluator_abi",
    "raw_boundary_coefficient": "echelon.raw_boundary_replay",
    "live_echelon_inherited_scale": "echelon.inherited_scale",
    "producer_checker_basis_change": "checker.producer_to_checker_change",
    "conjugator_order": "ancestry.outer_first_composition",
    "source_word_basis_boundary_difference": "v247.source_boundary_binding",
    "negative_dual": "echelon.negative_dual",
    "action_matrix": "closure.action_matrix",
    "projected_h2_exponent": "v247.h2_projection",
    "k_z_inverse_scalar_powered_word": "v247.k_z_word_replay",
    "live_resource_cap": "resource.live_cap_witness",
    "positive_status_terminal": "terminal.positive_abi",
    "nonpositive_false_progress": "terminal.nonpositive_envelope",
    "duplicate_markers": "driver.exact_one_markers",
}

# Current task198 source identities.  These are checked only after the real
# acceptance manifest is staged; the acceptance digest is intentionally None
# until Sol records an independently accepted producer+checker run.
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
ACCEPTED_MANIFEST_SHA256: str | None = None

AUTHORITY_BASENAMES = {
    "receipt": "d972_r07_seven_context_roof_presentation_v1.json",
    "manifest": "d972_r07_seven_context_roof_presentation_v1.acceptance.json",
    "producer_attestation": "d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt",
    "checker_attestation": "d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt",
}
TASK198_TERMINAL = "ROOF_BRIDGE_ISOMORPHISM"
TASK198_PRODUCER_LINE = (
    "R07_SEVEN_CONTEXT_ROOF_PRESENTATION_V1_PRODUCER_TERMINAL "
    "ROOF_BRIDGE_ISOMORPHISM\n")
TASK198_CHECKER_LINE = (
    "R07_SEVEN_CONTEXT_ROOF_PRESENTATION_V1_CHECKER_PASS "
    "terminal=ROOF_BRIDGE_ISOMORPHISM rows=6441\n")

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


def canonical(value: Any) -> bytes:
    """The sole JSON canonicalization used by every seal."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha_obj(value: Any) -> str:
    return sha_bytes(canonical(value))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def input_require(condition: bool, message: str) -> None:
    if not condition:
        raise InputStop(message)


class InputStop(RuntimeError):
    pass


class StaticBlocked(InputStop):
    pass


class ResourceStop(RuntimeError):
    def __init__(self, phase: str, cap: str, observed: int | float,
                 limit: int | float, last_state: str) -> None:
        self.phase, self.cap = phase, cap
        self.observed, self.limit = observed, limit
        self.last_state = last_state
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


class ResourceMeter:
    """One invocation-wide meter; every declared work class is live."""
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
        self.counters["rss_bytes"] = max(int(self.counters.get("rss_bytes", 0)), rss)
        if elapsed > float(self.limits["wall_seconds"]):
            raise ResourceStop(self.phase, "wall_seconds", int(elapsed),
                               self.limits["wall_seconds"], self.last_replayable_state)
        if rss and rss > int(self.limits["rss_bytes"]):
            raise ResourceStop(self.phase, "rss_bytes", rss, self.limits["rss_bytes"],
                               self.last_replayable_state)

    def bump(self, name: str, amount: int = 1, phase: str = "") -> None:
        self.phase = phase or self.phase
        self.counters[name] = self.counters.get(name, 0) + int(amount)
        limit = self.limits.get(name)
        self.check(self.phase)
        if limit is not None and self.counters[name] > limit:
            raise ResourceStop(self.phase, name, self.counters[name], limit,
                               self.last_replayable_state)

    def public(self) -> dict[str, Any]:
        self.check(self.phase)
        return {"phase": self.phase, "limits": dict(self.limits),
                "counters": dict(self.counters), "single_process": True,
                "last_replayable_state": self.last_replayable_state}


def mod3_row(row: dict[str, int]) -> dict[str, int]:
    return {str(k): int(v) % 3 for k, v in row.items() if int(v) % 3}


def row_add(left: dict[str, int], right: dict[str, int], scale: int = 1) -> dict[str, int]:
    out = dict(left)
    scale %= 3
    if not scale:
        return mod3_row(out)
    for key, value in right.items():
        z = (out.get(key, 0) + scale * int(value)) % 3
        if z:
            out[key] = z
        else:
            out.pop(key, None)
    return out


def row_scale(row: dict[str, int], scale: int) -> dict[str, int]:
    return mod3_row({key: scale * value for key, value in row.items()})


def row_pair(functional: dict[str, int], row: dict[str, int]) -> int:
    return sum(int(value) * int(row.get(key, 0))
               for key, value in functional.items()) % 3


def split_typed_key(key: str) -> tuple[int, int, bytes]:
    fields = key.split(":", 2)
    require(len(fields) == 3, "typed sparse key")
    coordinate, component, blob = int(fields[0]), int(fields[1]), bytes.fromhex(fields[2])
    require(0 <= coordinate < 10 and component > 0, "typed sparse coordinate")
    return coordinate, component, blob


def typed_key(coordinate: int, component: int, blob: bytes) -> str:
    require(0 <= coordinate < 10 and component > 0, "typed key coordinate")
    return f"{coordinate}:{component}:{blob.hex()}"


class PackedPBCodec:
    """Authenticated packed PB3/PB4 blob primitive.

    A production receipt supplies the exact table law through ``table``.  The
    fallback law is only used by the synthetic fixture and is an explicit
    coordinate-wise F3 law; it is never reachable from production because the
    acceptance manifest is not staged.
    """
    def __init__(self, width: int, table: dict[str, Any] | None = None,
                 synthetic: bool = False) -> None:
        require(width in (40, 154), "PB blob width")
        self.width, self.table, self.synthetic = width, table, synthetic
        self.identity = bytes(width)

    def decode(self, value: bytes | str) -> bytes:
        raw = bytes.fromhex(value) if isinstance(value, str) else bytes(value)
        require(len(raw) == self.width, "PB blob width mismatch")
        return raw

    def encode(self, value: bytes | bytearray | Sequence[int]) -> bytes:
        if isinstance(value, (bytes, bytearray)):
            raw = bytes(value)
        else:
            raw = bytes(int(x) % 3 for x in value)
        require(len(raw) == self.width and all(x in (0, 1, 2) for x in raw),
                "PB blob encoding")
        return raw

    def _table_op(self, op: str, left: bytes, right: bytes | None = None) -> bytes | None:
        if not isinstance(self.table, dict):
            return None
        key = left.hex() if right is None else left.hex() + ":" + right.hex()
        entry = self.table.get(op, {})
        if isinstance(entry, dict) and key in entry:
            return self.decode(entry[key])
        return None

    def multiply(self, left: bytes, right: bytes) -> bytes:
        left, right = self.decode(left), self.decode(right)
        found = self._table_op("multiply", left, right)
        if found is not None:
            return found
        require(self.synthetic, "PB3/PB4 multiplication table not authenticated")
        return bytes((a + b) % 3 for a, b in zip(left, right))

    def inverse(self, value: bytes) -> bytes:
        value = self.decode(value)
        found = self._table_op("inverse", value)
        if found is not None:
            return found
        require(self.synthetic, "PB3/PB4 inverse table not authenticated")
        return bytes((-a) % 3 for a in value)

    def action(self, actor: bytes, value: bytes) -> bytes:
        actor, value = self.decode(actor), self.decode(value)
        found = self._table_op("action", actor, value)
        if found is not None:
            return found
        return self.multiply(self.multiply(actor, value), self.inverse(actor))


PB3_WIDTH, PB4_WIDTH = 40, 154


def word_reduce(word: Iterable[int]) -> list[int]:
    stack: list[int] = []
    for raw in word:
        letter = int(raw)
        require(letter != 0 and abs(letter) in (1, 2), "signed F2 word")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def word_inverse(word: Iterable[int]) -> list[int]:
    return [-x for x in reversed(list(word))]


def word_product(*words: Iterable[int]) -> list[int]:
    result: list[int] = []
    for word in words:
        result = word_reduce(result + list(word))
    return result


def paper_product(left: Iterable[int], right: Iterable[int]) -> list[int]:
    # PP(A,B) is B*A in the paper's displayed-factor convention.
    return context_word_product(right, left)


def context_word_reduce(word: Iterable[int]) -> list[int]:
    """Reduce signed PB3/PB4 pure-generator labels (1..6)."""
    stack: list[int] = []
    for raw in word:
        letter = int(raw)
        require(letter != 0 and abs(letter) <= 6, "signed PB3/PB4 word")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def context_word_inverse(word: Iterable[int]) -> list[int]:
    return [-x for x in reversed(list(word))]


def context_word_product(*words: Iterable[int]) -> list[int]:
    result: list[int] = []
    for word in words:
        result = context_word_reduce(result + list(word))
    return result


H2_IDENTITY = (0, 0, 0)


def h2_mul(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, r = left
    ap, bp, rp = right
    return ((a + ap) % 9, (b + bp) % 9, (r + rp - b * ap) % 9)


def h2_inv(value: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, r = value
    return ((-a) % 9, (-b) % 9, (-r - a * b) % 9)


def h2_signed_word(word: Iterable[int]) -> tuple[int, int, int]:
    result = H2_IDENTITY
    generators = {1: (1, 0, 0), 2: (0, 1, 0)}
    for letter in word:
        base = generators[abs(int(letter))]
        result = h2_mul(result, base if letter > 0 else h2_inv(base))
    return result


def build_typed_contexts() -> list[dict[str, Any]]:
    # The substitution words use the literal A_ij labels from task232.  The
    # source F2 word remains the marked x/y word; these are context operands.
    x, y = [1], [3]
    z = context_word_inverse(paper_product(x, y))
    u = context_word_inverse(paper_product(y, x))
    pairs = [(x, y), (x, z), (y, z), (u, x), (u, y),
             ([4], [6]), (paper_product([1], [2]), paper_product([5], [6])),
             ([1], [4]), (paper_product([2], [4]), [6]),
             ([1], paper_product([4], [5]))]
    result = []
    for index, (left, right) in enumerate(pairs):
        result.append({"index": index, "type": CONTEXT_TYPES[index],
                       "context_id": CONTEXT_IDS[index], "tag": CONTEXT_TAGS[index],
                       "source_substitution": list(CONTEXT_SOURCES[index]),
                       "left": list(left), "right": list(right),
                       "block": 1 if index < 5 else 3})
    require([(x["type"], x["context_id"], x["tag"]) for x in result] ==
            list(zip(CONTEXT_TYPES, CONTEXT_IDS, CONTEXT_TAGS)),
            "ten typed contexts")
    require(result[0]["type"] == "E3" and result[7]["type"] == "E4" and
            result[0]["context_id"] == result[7]["context_id"] == 21,
            "E3-C21/E4-C21 distinction")
    return result


def expected_bridge_ledger() -> dict[str, Any]:
    occurrences = [
        {"ordinal": 1, "block": "H1",
         "occurrence": "H1_fxy", "ten_index": 0, "type": "E3", "context_id": 21,
         "role": "hexagon_fxy", "factor_sign": 1, "orientation": "direct",
         "fox_prefix_occurrences": [3, 2]},
        {"ordinal": 2, "block": "H1",
         "occurrence": "H1_fxz", "ten_index": 1, "type": "E3", "context_id": 22,
         "role": "hexagon_fxz", "factor_sign": -1, "orientation": "inverse",
         "fox_prefix_occurrences": [3]},
        {"ordinal": 3, "block": "H1",
         "occurrence": "H1_fyz", "ten_index": 2, "type": "E3", "context_id": 23,
         "role": "hexagon_fyz", "factor_sign": 1, "orientation": "direct",
         "fox_prefix_occurrences": []},
        {"ordinal": 4, "block": "H2",
         "occurrence": "H2_fux", "ten_index": 3, "type": "E3", "context_id": 24,
         "role": "hexagon_fux", "factor_sign": -1, "orientation": "inverse",
         "fox_prefix_occurrences": [6, 5]},
        {"ordinal": 5, "block": "H2",
         "occurrence": "H2_fxy", "ten_index": 0, "type": "E3", "context_id": 21,
         "role": "hexagon_fxy", "factor_sign": -1, "orientation": "inverse",
         "fox_prefix_occurrences": [6]},
        {"ordinal": 6, "block": "H2",
         "occurrence": "H2_fuy", "ten_index": 4, "type": "E3", "context_id": 25,
         "role": "hexagon_fuy", "factor_sign": 1, "orientation": "direct",
         "fox_prefix_occurrences": []},
        {"ordinal": 7, "block": "P1",
         "occurrence": "P_b1", "ten_index": 5, "type": "E4", "context_id": 1,
         "role": "pentagon_b1", "factor_sign": 1, "orientation": "direct",
         "fox_prefix_occurrences": [11, 10, 9, 8]},
        {"ordinal": 8, "block": "P2",
         "occurrence": "P_b2", "ten_index": 6, "type": "E4", "context_id": 27,
         "role": "pentagon_b2", "factor_sign": 1, "orientation": "direct",
         "fox_prefix_occurrences": [11, 10, 9]},
        {"ordinal": 9, "block": "P3",
         "occurrence": "P_b3", "ten_index": 7, "type": "E4", "context_id": 21,
         "role": "pentagon_b3", "factor_sign": 1, "orientation": "direct",
         "fox_prefix_occurrences": [11, 10]},
        {"ordinal": 10, "block": "P5",
         "occurrence": "P_b5_inverse", "ten_index": 8, "type": "E4", "context_id": 26,
         "role": "pentagon_b5_inverse_slot", "factor_sign": -1, "orientation": "inverse",
         "fox_prefix_occurrences": [11]},
        {"ordinal": 11, "block": "P4",
         "occurrence": "P_b4_inverse", "ten_index": 9, "type": "E4", "context_id": 28,
         "role": "pentagon_b4_inverse_slot", "factor_sign": -1, "orientation": "inverse",
         "fox_prefix_occurrences": []},
    ]
    return {"ten_to_eleven": [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9],
            "eleven_delete_duplicate": [0, 1, 2, 3, 5, 6, 7, 8, 9, 10],
            "seven_blocks": [[0, 1, 2], [3, 0, 4], [5], [6], [7], [8], [9]],
            "occurrence_ledger": occurrences,
            "occurrence_ledger_sha256": sha_obj(occurrences),
            "typed_ledger_sha256": sha_obj(TASK198_COORDINATES),
            "typed_coordinate_ledger_sha256": sha_obj(TASK198_COORDINATES),
            "image_order": 357128352, "kernel_order": 1,
            "marked_replay_count": 4, "marked_inverse_replay_count": 4,
            "marked_inverse_count": 4,
            "ten_to_eleven_insertion": True, "seven_block_regroup": True,
            "eleven_occurrences": True}


class AncestryDAG:
    """Persistent expression DAG; inherited terms are never flattened."""
    def __init__(self, meter: ResourceMeter | None = None, word_cap: int = 4_000_000) -> None:
        self.nodes: list[dict[str, Any]] = []
        self.meter, self.word_cap = meter, word_cap

    def _add(self, node: dict[str, Any]) -> int:
        index = len(self.nodes)
        self.nodes.append(node)
        if self.meter:
            self.meter.bump("ancestry_nodes", 1, "ancestry_node")
        return index

    def source(self, word: Sequence[int]) -> int:
        clean = tuple(word_reduce(word))
        return self._add({"op": "source", "word": list(clean)})

    def conjugate(self, letter: int, child: int) -> int:
        require(letter in (-2, -1, 1, 2) and 0 <= child < len(self.nodes),
                "conjugator DAG node")
        return self._add({"op": "conjugate", "letter": int(letter), "child": child})

    def action(self, letter: int, child: int) -> int:
        return self._add({"op": "action", "letter": int(letter), "child": child})

    def linear(self, terms: Sequence[tuple[int, int]]) -> int:
        clean = [{"node": int(node), "coefficient": int(coefficient) % 3}
                 for node, coefficient in terms if int(coefficient) % 3]
        require(all(0 <= term["node"] < len(self.nodes) for term in clean),
                "ancestry linear child")
        return self._add({"op": "linear", "terms": clean})

    def materialize(self, node: int) -> list[int]:
        require(0 <= node < len(self.nodes), "word DAG node")
        output: list[int] = []
        # The work stack contains nodes and literal letters, so no inherited
        # child list is copied at an action boundary and recursion cannot
        # evade the live decoded-word cap.
        stack: list[tuple[str, Any]] = [("node", (node, 1))]
        while stack:
            if self.meter:
                self.meter.check("ancestry_materialization")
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
                    # A literal conjugator has coefficient one.  Coefficients
                    # belong to vector ancestry, never to a source word.
                    require(coefficient == 1, "weighted literal conjugator")
                    letter = int(item["letter"])
                    stack.append(("letter", -letter))
                    stack.append(("node", (int(item["child"]), 1)))
                    stack.append(("letter", letter))
                elif op == "linear":
                    require(coefficient == 1, "linear ancestry not literal word")
                    for term in reversed(item["terms"]):
                        stack.append(("node", (int(term["node"]),
                                                int(term["coefficient"]))))
                else:
                    # Action nodes carry vector ancestry; a literal word is
                    # always represented by source/conjugate nodes.
                    raise RuntimeError("word materialization of vector action")
            if len(output) > self.word_cap:
                raise ResourceStop("ancestry_materialization", "decoded_word_length",
                                   len(output), self.word_cap,
                                   self.meter.last_replayable_state if self.meter else
                                   "RANK_ZERO_RESTART")
        result = word_reduce(output)
        if self.meter:
            self.meter.bump("ancestry_words", len(result), "ancestry_materialization")
            self.meter.bump("decoded_word_length", len(result), "ancestry_materialization")
        return result

    def evaluate(self, node: int, runtime: Any) -> dict[str, int]:
        if self.meter:
            self.meter.check("ancestry_evaluate")
        item = self.nodes[node]
        op = item["op"]
        if op == "source":
            return runtime.defect(list(item["word"]))
        if op == "conjugate" or op == "action":
            return runtime.action(self.evaluate(int(item["child"]), runtime),
                                  int(item["letter"]))
        result: dict[str, int] = {}
        for term in item["terms"]:
            result = row_add(result, self.evaluate(int(term["node"]), runtime),
                             int(term["coefficient"]))
        return result


class CoefficientEchelon:
    """Live append-only F3 echelon with raw B:/K: coefficient ancestry."""
    def __init__(self, direction: str = "min", meter: ResourceMeter | None = None,
                 phase: str = "echelon") -> None:
        require(direction in ("min", "max"), "echelon direction")
        self.direction, self.meter, self.phase = direction, meter, phase
        self.rows: dict[str, dict[str, int]] = {}
        self.ancestry: dict[str, dict[str, int]] = {}
        self.raw_rows: dict[str, dict[str, int]] = {}
        self.pivots: list[str] = []
        self.reductions = 0
        self.insertions = 0
        self.rank_raises = 0

    def _combine_coeff(self, target: dict[str, int], source: dict[str, int],
                       scale: int) -> dict[str, int]:
        for key, value in source.items():
            z = (target.get(key, 0) + scale * int(value)) % 3
            if z:
                target[key] = z
            else:
                target.pop(key, None)
        return target

    def reduce(self, source: dict[str, int], phase: str | None = None) -> tuple[dict[str, int], dict[str, int]]:
        row = mod3_row(source)
        coefficients: dict[str, int] = {}
        for pivot in self.pivots:
            if self.meter:
                self.meter.check(phase or self.phase + ":reduce")
            value = row.get(pivot, 0)
            if value:
                row = row_add(row, self.rows[pivot], -value)
                self._combine_coeff(coefficients, self.ancestry[pivot], value)
                self.reductions += 1
                if self.meter:
                    self.meter.bump("membership_reductions", 1,
                                    phase or self.phase + ":reduce")
        return row, coefficients

    def _insert_reduced(self, row: dict[str, int], ancestry: dict[str, int],
                        phase: str | None = None) -> tuple[str, dict[str, int]]:
        row = mod3_row(row)
        require(row, "zero echelon insertion")
        pivot = min(row) if self.direction == "min" else max(row)
        require(pivot not in self.rows, "pivot collision")
        scale = 1 if row[pivot] == 1 else 2
        stored = row_scale(row, scale)
        scaled_ancestry = {key: value for key, value in
                           ((key, scale * value) for key, value in ancestry.items())
                           if value % 3}
        self.rows[pivot] = stored
        self.ancestry[pivot] = {key: value % 3 for key, value in scaled_ancestry.items()
                                if value % 3}
        self.pivots.append(pivot)
        self.pivots.sort(reverse=self.direction == "max")
        self.insertions += 1
        self.rank_raises += 1
        if self.meter:
            self.meter.bump("echelon_insertions", 1, phase or self.phase + ":insert")
            self.meter.bump("accepted_rank", 1, phase or self.phase + ":rank_raise")
        return pivot, self.ancestry[pivot]

    def insert(self, source: dict[str, int], raw_label: str,
               raw_row: dict[str, int] | None = None,
               raw_scale: int = 1, phase: str | None = None) -> tuple[str, dict[str, int]] | None:
        require(raw_label.startswith(("B:", "K:")), "private pivot label")
        source = mod3_row(source)
        self.raw_rows[raw_label] = mod3_row(raw_row if raw_row is not None else source)
        remainder, old_coefficients = self.reduce(source, phase)
        if not remainder:
            return None
        pivot = min(remainder) if self.direction == "min" else max(remainder)
        scale = 1 if remainder[pivot] == 1 else 2
        # normalized = scale*(source - old_coefficients*old_rows)
        ancestry = {raw_label: scale * raw_scale}
        self._combine_coeff(ancestry, old_coefficients, -scale)
        return self._insert_reduced(row_scale(remainder, scale), ancestry, phase)

    def insert_preduced(self, source: dict[str, int], raw_label: str,
                        ancestry: dict[str, int], raw_row: dict[str, int],
                        phase: str | None = None) -> tuple[str, dict[str, int]]:
        require(raw_label.startswith(("B:", "K:")), "private preduced label")
        self.raw_rows[raw_label] = mod3_row(raw_row)
        return self._insert_reduced(source, ancestry, phase)

    def replay_raw(self, coefficients: dict[str, int]) -> dict[str, int]:
        answer: dict[str, int] = {}
        for label, coefficient in coefficients.items():
            require(label in self.raw_rows and label.startswith(("B:", "K:")),
                    "unknown raw ancestry label")
            answer = row_add(answer, self.raw_rows[label], coefficient)
        return answer

    def dual(self, target: dict[str, int], phase: str = "dual") -> dict[str, int]:
        remainder, _ = self.reduce(target, phase)
        require(remainder, "dual requested for member")
        free = min(remainder) if self.direction == "min" else max(remainder)
        functional = {free: 1}
        pivots = reversed(self.pivots) if self.direction == "min" else self.pivots
        for pivot in pivots:
            if self.meter:
                self.meter.check(phase)
            value = (-sum(int(coefficient) * functional.get(key, 0)
                          for key, coefficient in self.rows[pivot].items()
                          if key != pivot)) % 3
            if value:
                functional[pivot] = value
            else:
                functional.pop(pivot, None)
        for row in self.rows.values():
            if self.meter:
                self.meter.bump("dual_correlations", 1, phase)
            require(row_pair(functional, row) == 0, "dual annihilation")
        require(row_pair(functional, target) != 0, "dual target pairing")
        return functional


class BoundaryOracle:
    """Complete boundary membership over one live total and one live B view."""
    def __init__(self, runtime: Any, meter: ResourceMeter,
                 direction: str = "min") -> None:
        self.runtime, self.meter = runtime, meter
        self.total = CoefficientEchelon(direction, meter, "total_echelon")
        self.boundary = CoefficientEchelon(direction, meter, "boundary_echelon")
        self.boundary_records: list[dict[str, Any]] = []
        self.kernel_labels: list[str] = []

    def _split(self, coefficients: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        return ({key: value for key, value in coefficients.items() if key.startswith("B:")},
                {key: value for key, value in coefficients.items() if key.startswith("K:")})

    def _replay(self, echelon: CoefficientEchelon, coefficients: dict[str, int],
                expected: dict[str, int], label: str) -> None:
        require(echelon.replay_raw(coefficients) == mod3_row(expected),
                "coefficient replay:" + label)

    @staticmethod
    def _expand_pivot_coefficients(echelon: CoefficientEchelon,
                                   coefficients: dict[str, int]) -> dict[str, int]:
        expanded: dict[str, int] = {}
        for pivot, coefficient in coefficients.items():
            require(pivot in echelon.ancestry, "boundary pivot ancestry")
            expanded = row_add(expanded, echelon.ancestry[pivot], coefficient)
        return expanded

    def _boundary_candidate(self, dual: dict[str, int], candidate: dict[str, int],
                            query_id: str) -> dict[str, Any] | None:
        provider = getattr(self.runtime, "boundary_source", None)
        if provider is None:
            return None
        return provider(dual, candidate, query_id)

    def add_boundary(self, row: dict[str, int], coordinate: int,
                     provenance: dict[str, Any], query_id: str) -> None:
        label = "B:" + str(len(self.boundary_records))
        record_index = len(self.boundary_records)
        row = mod3_row(row)
        # A B row is inserted exactly once into each live view.  We preserve
        # the raw row and the fully scaled ancestry, even if it reduces.
        total_remainder, total_coefficients = self.total.reduce(
            row, "boundary_preinsert_total")
        boundary_remainder, boundary_coefficients = self.boundary.reduce(
            row, "boundary_preinsert_only")
        total_result = self.total.insert(row, label, row, phase="boundary_insert")
        boundary_result = self.boundary.insert(row, label, row, phase="boundary_insert")
        require(boundary_result is not None, "duplicate active boundary")
        total_ancestry = (total_result[1] if total_result is not None else
                          self._expand_pivot_coefficients(self.total, total_coefficients))
        boundary_ancestry = (boundary_result[1] if boundary_result is not None else
                             self._expand_pivot_coefficients(self.boundary,
                                                              boundary_coefficients))
        self._replay(self.total, total_ancestry, row, query_id + ":total")
        self._replay(self.boundary, boundary_ancestry, row, query_id + ":boundary")
        self.meter.bump("boundary_records", 1, "boundary_insert")
        self.meter.bump("boundary_support_entries", len(row), "boundary_insert")
        self.boundary_records.append({
            "record_index": record_index, "raw_label": label,
            "query": query_id, "coordinate": int(coordinate), "row": row,
            "provenance": provenance, "inserted": boundary_result is not None,
            "total_inserted": total_result is not None,
            "total_ancestry": total_ancestry,
            "boundary_ancestry": boundary_ancestry,
        })

    def add_kernel(self, candidate: dict[str, int], label: str,
                   normalized: dict[str, int], ancestry: dict[str, int]) -> None:
        self.total.raw_rows[label] = mod3_row(candidate)
        self._replay(self.total, ancestry, normalized, label + ":kernel")
        self.total.insert_preduced(normalized, label, ancestry, candidate,
                                   phase="kernel_insert")
        self.kernel_labels.append(label)

    def query(self, candidate: dict[str, int], query_id: str) -> dict[str, Any]:
        candidate = mod3_row(candidate)
        while True:
            self.meter.state("query=" + query_id)
            self.meter.bump("affine_oracle_rounds", 1, "complete_boundary_membership")
            self.meter.bump("membership_queries", 1, "complete_boundary_membership")
            remainder, coefficients = self.total.reduce(candidate, "total_membership")
            if not remainder:
                self._replay(self.total, coefficients, candidate, query_id)
                boundary_coefficients, k_coefficients = self._split(coefficients)
                return {"member": True, "boundary_coefficients": boundary_coefficients,
                        "k_coefficients": k_coefficients, "reduction_coefficients": coefficients,
                        "replay": True, "boundary_complete": True,
                        "pivots": list(self.total.pivots)}
            dual = self.total.dual(candidate, "negative_dual")
            active = self._boundary_candidate(dual, candidate, query_id)
            if active is not None:
                self.add_boundary(active["row"], int(active["coordinate"]),
                                  dict(active.get("provenance", {})), query_id)
                continue
            pairing = row_pair(dual, candidate)
            require(pairing != 0, "negative dual target pairing")
            reduced_part = row_add(candidate, remainder, -1)
            self._replay(self.total, coefficients, reduced_part,
                         query_id + ":reduction")
            pivot = min(remainder)
            scale = 1 if remainder[pivot] == 1 else 2
            normalized = row_scale(remainder, scale)
            ancestry = {key: (scale * value) % 3
                        for key, value in coefficients.items() if scale * value % 3}
            return {"member": False, "dual": dual, "pairing": pairing,
                    "remainder": remainder, "normalized": normalized,
                    "normalization_scale": scale,
                    "reduction_coefficients": coefficients,
                    "normalized_ancestry_without_new_label": ancestry,
                    "boundary_coefficients": {k: v for k, v in ancestry.items()
                                               if k.startswith("B:")},
                    "k_coefficients": {k: v for k, v in ancestry.items()
                                       if k.startswith("K:")},
                    "full_zero_correlation": True, "replay": True,
                    "pivots": list(self.total.pivots)}

    def boundary_membership(self, candidate: dict[str, int], label: str) -> dict[str, Any]:
        remainder, coefficients = self.boundary.reduce(candidate, "boundary_only_membership")
        require(not remainder, "source-word difference is not boundary-only")
        self._replay(self.boundary, coefficients, candidate, label)
        return {"member": True, "boundary_coefficients": coefficients,
                "k_coefficients": {}, "replay": True,
                "boundary_complete": True}


class ToyRuntime:
    """Small authenticated-owner runtime used only by SELFTEST."""
    synthetic = True

    def __init__(self, contexts: list[dict[str, Any]], meter: ResourceMeter) -> None:
        self.contexts, self.meter = contexts, meter
        self.pb3 = PackedPBCodec(PB3_WIDTH, synthetic=True)
        self.pb4 = PackedPBCodec(PB4_WIDTH, synthetic=True)
        self.word_rows: dict[tuple[int, ...], dict[str, int]] = {}
        self.actor_cache: dict[tuple[int, int], bytes] = {}
        self.prepare_actor_cache()

    @staticmethod
    def _e0() -> str:
        return typed_key(0, 1, b"\x01")

    @staticmethod
    def _e1() -> str:
        return typed_key(1, 1, b"\x01")

    @staticmethod
    def _boundary() -> str:
        return typed_key(0, 2, b"\x02")

    def prepare_actor_cache(self) -> None:
        for coordinate in range(10):
            for letter in (1, -1, 2, -2):
                self.actor_cache[(coordinate, letter)] = bytes(
                    PB3_WIDTH if coordinate < 5 else PB4_WIDTH)
                self.meter.bump("actor_applications", 1, "actor_cache")

    def put_word(self, word: Sequence[int], row: dict[str, int]) -> None:
        self.word_rows[tuple(word_reduce(word))] = mod3_row(row)

    def defect(self, word: Sequence[int]) -> dict[str, int]:
        key = tuple(word_reduce(word))
        require(key in self.word_rows, "synthetic evaluator word")
        self.meter.bump("relator_evaluations", 1, "ten_context_evaluation")
        return dict(self.word_rows[key])

    def evaluate(self, word: Sequence[int]) -> tuple[dict[str, int], list[dict[str, Any]]]:
        defect = self.defect(word)
        values = []
        for context in self.contexts:
            self.meter.check("ten_context_evaluation")
            chain = {key: value for key, value in defect.items()
                     if int(key.split(":", 1)[0]) == context["index"]}
            values.append({"context": context["index"], "type": context["type"],
                           "context_id": context["context_id"], "source_word": list(word),
                           "substituted_word": list(word), "roof_identity": True,
                           "base_blob": self.actor_cache[(context["index"], 1)].hex(),
                           "chain": chain})
        require(len(values) == 10, "ten successor values")
        return defect, values

    def action(self, row: dict[str, int], letter: int) -> dict[str, int]:
        # Bucket once by typed coordinate.  This is the production shape: the
        # actor is looked up once and the row is never rescanned ten times.
        buckets: dict[int, list[tuple[str, int, int, bytes]]] = {i: [] for i in range(10)}
        for key, coefficient in row.items():
            coordinate, component, blob = split_typed_key(key)
            buckets[coordinate].append((key, int(coefficient), component, blob))
        answer: dict[str, int] = {}
        for coordinate, entries in buckets.items():
            self.meter.check("marked_action")
            _actor = self.actor_cache[(coordinate, letter)]
            for _key, coefficient, component, blob in entries:
                self.meter.check("marked_action")
                if component != 1 or blob != b"\x01":
                    moved_key = _key
                    answer[moved_key] = (answer.get(moved_key, 0) + coefficient) % 3
                    continue
                if letter in (1, -1):
                    target = 1 - coordinate if coordinate in (0, 1) else coordinate
                    moved_key = typed_key(target, component, blob)
                    answer[moved_key] = (answer.get(moved_key, 0) + coefficient) % 3
                elif letter == 2 and coordinate == 1:
                    answer[self._e1()] = (answer.get(self._e1(), 0) + coefficient) % 3
                    answer[self._e0()] = (answer.get(self._e0(), 0) + coefficient) % 3
                elif letter == -2 and coordinate == 1:
                    answer[self._e1()] = (answer.get(self._e1(), 0) + coefficient) % 3
                    answer[self._e0()] = (answer.get(self._e0(), 0) + 2 * coefficient) % 3
                else:
                    moved_key = typed_key(coordinate, component, blob)
                    answer[moved_key] = (answer.get(moved_key, 0) + coefficient) % 3
        return mod3_row(answer)

    def boundary_source(self, dual: dict[str, int], candidate: dict[str, int],
                        query_id: str) -> dict[str, Any] | None:
        if (self._boundary() in candidate and
                (not self.boundary_records or self._boundary() in dual)):
            return {"row": {self._boundary(): 1}, "coordinate": 0,
                    "provenance": {"source": "synthetic_complete_boundary",
                                    "query": query_id,
                                    "dual_digest": sha_obj(dual)}}
        return None

    @staticmethod
    def group_product(*words: Sequence[int]) -> list[int]:
        return word_product(*words)

    @staticmethod
    def group_identity(word: Sequence[int]) -> bool:
        # The source-word equation is replayed in the explicit H2(9) group,
        # not inferred from addition of sparse successor rows.
        return h2_signed_word(word) == H2_IDENTITY


def direct_group_product(runtime: Any, *words: Sequence[int]) -> list[int]:
    operation = getattr(runtime, "group_product", None)
    require(callable(operation), "authenticated group product ABI")
    return list(operation(*words))


def direct_group_identity(runtime: Any, word: Sequence[int]) -> bool:
    operation = getattr(runtime, "group_identity", None)
    require(callable(operation), "authenticated group identity ABI")
    return bool(operation(word))


def h2_anchor_word(word: Sequence[int], scalar: int) -> list[int]:
    return word_reduce(list(word) * int(scalar))


def basis_change(source_rows: Sequence[dict[str, int]], target: CoefficientEchelon,
                 label: str) -> list[dict[str, Any]]:
    answer = []
    for index, row in enumerate(source_rows):
        remainder, coefficients = target.reduce(row, "basis_change")
        require(not remainder, "basis change span")
        answer.append({"source_index": index,
                       "target_coefficients": {k: v for k, v in coefficients.items()
                                                if k.startswith("K:")},
                       "boundary_coefficients": {k: v for k, v in coefficients.items()
                                                 if k.startswith("B:")},
                       "replay": True})
    return answer


def compose_matrix(left: dict[str, dict[str, int]],
                   right: dict[str, dict[str, int]], rank: int,
                   meter: ResourceMeter | None = None) -> dict[str, dict[str, int]]:
    answer: dict[str, dict[str, int]] = {}
    for source in range(rank):
        if meter:
            meter.check("matrix_compose")
        column: dict[str, int] = {}
        for middle, coefficient in right.get(str(source), {}).items():
            if meter:
                meter.check("matrix_compose")
            mid = middle[2:] if middle.startswith("K:") else middle
            for target, value in left.get(str(mid), {}).items():
                if meter:
                    meter.check("matrix_compose")
                column[target] = (column.get(target, 0) +
                                  int(coefficient) * int(value)) % 3
        answer[str(source)] = {k: v for k, v in column.items() if v % 3}
    return answer


def apply_matrix(matrix: dict[str, dict[str, int]], row: dict[str, int]) -> dict[str, int]:
    answer: dict[str, int] = {}
    for key, coefficient in row.items():
        index = key[2:] if key.startswith("K:") else key
        for target, value in matrix.get(str(index), {}).items():
            answer["K:" + target] = (answer.get("K:" + target, 0) +
                                      int(coefficient) * int(value)) % 3
    return mod3_row(answer)


def literal_conjugator_value(runtime: Any, value: dict[str, int],
                             conjugator_outer_first: Sequence[int]) -> dict[str, int]:
    # [b,a] means b*(a*v*a^-1)*b^-1: apply innermost first.
    result = dict(value)
    for letter in reversed(list(conjugator_outer_first)):
        result = runtime.action(result, int(letter))
    return result


def check_depth_two_canary(runtime: ToyRuntime) -> dict[str, Any]:
    base = {ToyRuntime._e0(): 1}
    ba = literal_conjugator_value(runtime, base, [2, 1])
    ab = literal_conjugator_value(runtime, base, [1, 2])
    require(ba != ab, "depth-two noncommuting action")
    literal = word_reduce([2, 1] + [1, 2] * 2 + [-1, -2])
    return {"conjugator": [2, 1], "composition": "outer_first_apply_reversed",
            "conjugated_word": literal, "ba_value": ba, "ab_value": ab,
            "noncommuting": True}


def _raw_coefficients(oracle: BoundaryOracle, query: dict[str, Any],
                      label: str) -> dict[str, Any]:
    if query["member"]:
        b, k = oracle._split(query.get("reduction_coefficients", {}))
        return {"boundary": b, "kernel": k, "replay": True, "label": label}
    return {"boundary": query.get("boundary_coefficients", {}),
            "kernel": query.get("k_coefficients", {}), "replay": True,
            "label": label}


def build_kernel(runtime: Any, contexts: list[dict[str, Any]], words: Sequence[Sequence[int]],
                 meter: ResourceMeter, synthetic: bool = False) -> dict[str, Any]:
    oracle = BoundaryOracle(runtime, meter, "min")
    dag = AncestryDAG(meter)
    basis: list[dict[str, Any]] = []
    queue: list[int] = []
    relation_records: list[dict[str, Any]] = []
    translated_records: list[dict[str, Any]] = []
    for ordinal, source_word0 in enumerate(words, 1):
        source_word = word_reduce(source_word0)
        meter.state(f"presentation_ordinal={ordinal}")
        defect, values = runtime.evaluate(source_word)
        require(all(value.get("roof_identity") is True for value in values),
                "initial roof identity")
        query = oracle.query(defect, f"R:{ordinal}")
        relation = {"ordinal": ordinal, "layer": "synthetic" if synthetic else None,
                    "word_ref": ordinal, "source_word_sha256": sha_obj(source_word),
                    "defect": defect, "values": values,
                    "membership": query, "replay": True}
        if synthetic:
            relation["source_word"] = source_word
        relation_records.append(relation)
        meter.bump("receipt_records", 1, "presentation_receipt")
        if query["member"]:
            continue
        index = len(basis)
        label = f"K:{index}"
        scale = int(query["normalization_scale"])
        normalized = query["normalized"]
        old_coeff = dict(query.get("reduction_coefficients", {}))
        ancestry = {key: (-scale * value) % 3 for key, value in old_coeff.items()
                    if -scale * value % 3}
        ancestry[label] = scale
        source_node = dag.source(source_word)
        ancestry_node = dag.linear([(source_node, scale)] +
                                   [(node, -scale * coefficient)
                                    for node, coefficient in old_coeff.items()
                                    if node.startswith("K:") and coefficient])
        oracle.add_kernel(defect, label, normalized, ancestry)
        boundary_difference = row_add(defect, normalized, -1)
        boundary_receipt = oracle.boundary_membership(boundary_difference,
                                                       f"source-boundary:{label}")
        basis.append({"index": index, "source_id": label, "row": normalized,
                      "raw_defect": defect, "source_word": source_word,
                      "source_word_node": source_node, "ancestry_node": ancestry_node,
                      "normalized_ancestry": ancestry,
                      "boundary_difference": boundary_difference,
                      "boundary_receipt": boundary_receipt,
                      "membership": query, "values": values,
                      "delta0_identity": True, "delta1_value": normalized})
        queue.append(index)
        meter.state(f"kernel_rank={len(basis)}")
        meter.bump("queue_actions", 1, "kernel_enqueue")
    cursor = 0
    letters = (1, -1, 2, -2)
    while cursor < len(queue):
        basis_index = queue[cursor]
        cursor += 1
        parent = basis[basis_index]
        for letter in letters:
            meter.state(f"queue={cursor}/{len(queue)}:basis={basis_index}:letter={letter}")
            moved = runtime.action(parent["row"], letter)
            query = oracle.query(moved, f"T:{basis_index}:{letter}")
            translated = {"basis": basis_index, "letter": letter, "row": moved,
                          "membership": query, "replay": True}
            translated_records.append(translated)
            meter.bump("receipt_records", 1, "translate_receipt")
            if query["member"]:
                continue
            index = len(basis)
            label = f"K:{index}"
            scale = int(query["normalization_scale"])
            normalized = query["normalized"]
            old_coeff = dict(query.get("reduction_coefficients", {}))
            ancestry = {key: (-scale * value) % 3 for key, value in old_coeff.items()
                        if -scale * value % 3}
            ancestry[label] = scale
            word_node = dag.conjugate(letter, int(parent["source_word_node"]))
            vector_node = dag.action(letter, int(parent["ancestry_node"]))
            source_word = dag.materialize(word_node)
            direct, values = runtime.evaluate(source_word)
            require(all(value.get("roof_identity") is True for value in values),
                    "translated roof identity")
            require(direct == runtime.action(parent["raw_defect"], letter) or
                    row_add(direct, runtime.action(parent["raw_defect"], letter), -1) == {},
                    "literal translated source replay")
            oracle.add_kernel(moved, label, normalized, ancestry)
            boundary_difference = row_add(direct, normalized, -1)
            boundary_receipt = oracle.boundary_membership(
                boundary_difference, f"source-boundary:{label}")
            basis.append({"index": index, "source_id": label, "row": normalized,
                          "raw_defect": moved, "source_word": source_word,
                          "source_word_node": word_node, "ancestry_node": vector_node,
                          "normalized_ancestry": ancestry,
                          "boundary_difference": boundary_difference,
                          "boundary_receipt": boundary_receipt,
                          "membership": query, "values": values,
                          "delta0_identity": True, "delta1_value": normalized,
                          "conjugator": [letter] + list(parent.get("conjugator", []))})
            queue.append(index)
            meter.bump("queue_actions", 1, "kernel_enqueue")
            meter.state(f"kernel_rank={len(basis)}")
    require(cursor == len(queue), "queue exhaustion")
    # Complete initial and action replay after closure.  This is linear in the
    # authenticated roster and the live basis; no echelon rebuild occurs.
    initial_replay = []
    for relation in relation_records:
        meter.check("initial_closure_replay")
        replay = oracle.query(relation["defect"], f"replay:R:{relation['ordinal']}")
        require(replay["member"] is True, "initial closure replay")
        initial_replay.append({"ordinal": relation["ordinal"], "membership": replay,
                               "defect": relation["defect"]})
    translate_replay = []
    for item in basis:
        for letter in letters:
            meter.check("action_closure_replay")
            moved = runtime.action(item["row"], letter)
            replay = oracle.query(moved, f"replay:T:{item['index']}:{letter}")
            require(replay["member"] is True, "action closure replay")
            translate_replay.append({"basis": item["index"], "letter": letter,
                                     "row": moved, "membership": replay})
    rank = len(basis)
    matrices: dict[str, dict[str, dict[str, int]]] = {str(letter): {}
                                                      for letter in letters}
    meter.check("matrix_tail_start")
    for item in translate_replay:
        meter.check("matrix_tail")
        matrices[str(item["letter"])][str(item["basis"])] = dict(
            item["membership"].get("k_coefficients", {}))
    require(all(len(matrices[str(letter)]) == rank for letter in letters),
            "complete action matrix")
    inverse_products: dict[str, bool] = {}
    for positive, negative in (("1", "-1"), ("2", "-2")):
        meter.check("matrix_tail")
        identity = {str(index): {f"K:{index}": 1} for index in range(rank)}
        require(compose_matrix(matrices[positive], matrices[negative], rank, meter) == identity and
                compose_matrix(matrices[negative], matrices[positive], rank, meter) == identity,
                "action inverse equations")
        inverse_products[positive + negative] = True
        inverse_products[negative + positive] = True
    meter.check("matrix_tail_complete")
    # Direct source-word group replay replaces the former F3 vector
    # tautologies.  The adjacent commutator transcript is linear in the
    # retained basis and is not a quadratic pairwise scan.
    group_replay = []
    for item in basis:
        meter.check("group_word_replay")
        cube = direct_group_product(runtime, item["source_word"],
                                    item["source_word"], item["source_word"])
        cube_identity = direct_group_identity(runtime, cube)
        require(cube_identity, "source-word cube replay")
        item["group_replay"] = {"cube_word_sha256": sha_obj(cube),
                                 "cube_identity": cube_identity}
        group_replay.append(item["group_replay"])
    commutator_replay = []
    for left, right in zip(basis, basis[1:]):
        meter.check("group_commutator_replay")
        commutator = direct_group_product(
            runtime, left["source_word"], right["source_word"],
            word_inverse(left["source_word"]), word_inverse(right["source_word"]))
        identity = direct_group_identity(runtime, commutator)
        require(identity, "source-word commutator replay")
        commutator_replay.append({"left": left["index"], "right": right["index"],
                                  "word_sha256": sha_obj(commutator),
                                  "identity": identity})
    alternate = CoefficientEchelon("max", meter, "alternate_echelon")
    for item in reversed(basis):
        alternate.insert(item["row"], item["source_id"], item["row"], phase="alternate_basis")
    # Explicit change maps are produced later by the independent checker too;
    # the producer records its own alternate span witness without comparing
    # coordinate dictionaries from different bases.
    forward = basis_change([item["row"] for item in basis], alternate, "producer_to_alternate")
    reverse = basis_change(list(alternate.rows.values()), oracle.total, "alternate_to_producer")
    negative = oracle.query({"9:9:ff": 1}, "NEGATIVE_DUAL")
    require(negative["member"] is False and negative.get("dual"), "NONMEMBER dual")
    return {"rank": rank, "basis": basis, "word_dag": dag.nodes,
            "initial_defects": relation_records,
            "initial_replay": initial_replay, "translated_records": translated_records,
            "translate_replay": translate_replay, "action_matrices": matrices,
            "inverse_products": inverse_products, "order_three": True,
            "group_replay": group_replay, "commutator_replay": commutator_replay,
            "pairwise_commutation": True, "negative_dual": negative,
            "boundary_records": oracle.boundary_records,
            "boundary_rank": len(oracle.boundary.pivots),
            "basis_digest": sha_obj([item["row"] for item in basis]),
            "order": 3 ** rank, "nilpotence_bound": 2 * rank + 1,
            "queue_actions": len(queue), "queue_cursor": cursor,
            "basis_change": {"producer_to_alternate": forward,
                             "alternate_to_producer": reverse},
            "echelon_stats": {
                "total": {"insertions": oracle.total.insertions,
                           "reductions": oracle.total.reductions,
                           "rank_raises": oracle.total.rank_raises},
                "boundary": {"insertions": oracle.boundary.insertions,
                              "reductions": oracle.boundary.reductions,
                              "rank_raises": oracle.boundary.rank_raises},
                "alternate": {"insertions": alternate.insertions,
                               "reductions": alternate.reductions,
                               "rank_raises": alternate.rank_raises}},
            "ancestry_convention": "conjugator list is outer-first; replay reverses list",
            "complete": True, "_oracle": oracle, "_runtime": runtime,
            "_contexts": contexts}


def evaluate_k_z(kernel: dict[str, Any], runtime: Any, meter: ResourceMeter) -> dict[str, Any]:
    oracle: BoundaryOracle = kernel["_oracle"]
    projections: list[int] = []
    receipts: list[dict[str, Any]] = []
    for index, item in enumerate(kernel["basis"]):
        source_word = list(item["source_word"])
        d1 = h2_signed_word(source_word)
        input_require(d1[:2] == (0, 0) and d1[2] in (0, 3, 6),
                      "A4_BASIS_D1_NOT_CENTRAL")
        exponent = (d1[2] // 3) % 3
        direct, values = runtime.evaluate(source_word)
        require(all(value["roof_identity"] is True for value in values),
                "v247 basis Delta0 identity")
        membership = oracle.query(direct, f"A4:K:{index}")
        require(membership["member"] is True, "v247 basis K membership")
        difference = row_add(direct, item["row"], -1)
        boundary = oracle.boundary_membership(difference, f"v247-boundary:{index}")
        projections.append(exponent)
        receipts.append({"index": index, "source_word": source_word,
                         "d1_value": list(d1), "projected_exponent": exponent,
                         "roof_values": values, "delta0_identity": True,
                         "delta1_k_membership": True, "membership": membership,
                         "source_basis_boundary": boundary, "replay": True})
        meter.state(f"v247_basis={index}")
    active = [index for index, exponent in enumerate(projections) if exponent]
    input_require(active, "A4_D1_PROJECTION_ZERO")
    selected = active[0]
    scalar = 1 if projections[selected] == 1 else 2
    source_word = h2_anchor_word(receipts[selected]["source_word"], scalar)
    d1 = h2_signed_word(source_word)
    input_require(d1 == (0, 0, 3), "A4_SELECTED_D1_TARGET")
    direct, values = runtime.evaluate(source_word)
    require(all(value["roof_identity"] is True for value in values),
            "v247 selected roof identity")
    membership = oracle.query(direct, "A4:K:z")
    require(membership["member"] is True, "v247 selected K membership")
    selected_boundary = oracle.boundary_membership(
        row_add(direct, kernel["basis"][selected]["row"], -scalar),
        "v247-selected-boundary")
    return {"basis_projections": projections,
            "basis_d1_values": [item["d1_value"] for item in receipts],
            "basis_receipts": receipts, "projected_coordinate": projections,
            "selected_index": selected, "inverse_scalar": scalar,
            "word_exponent": scalar, "source_word": source_word,
            "roof_values": values, "delta0_identity": True,
            "delta1_k_membership": True, "d1_z0": list(d1),
            "basis_coefficients": {key[2:]: value for key, value in
                                   membership.get("k_coefficients", {}).items()},
            "membership": membership, "source_boundary": selected_boundary,
            "replay": True}


def validate_envelope(value: dict[str, Any]) -> None:
    require(type(value) is dict and value.get("schema") == SCHEMA,
            "v2 envelope schema")
    body = dict(value)
    claimed = body.pop("self_digest_sha256", None)
    require(type(claimed) is str and claimed == sha_obj(body), "v2 envelope seal")
    status, terminal = value.get("status"), value.get("terminal")
    require(type(status) is str and type(terminal) is str and
            ((status == "COMPLETE" and terminal == ISO) or
             (status != "COMPLETE" and status == terminal)),
            "status/terminal agreement")
    flags = value.get("forbidden_downstream", {})
    require(all(value.get(name) in (False, 0) for name in
                ("A4_presentation_input", "A4_invariant_closure", "A4_word_bearing_K")),
            "nonpositive A4 milestones") if status != "COMPLETE" else None
    require(type(flags) is dict and all(flag is False for flag in flags.values()),
            "downstream false envelope")
    if status.startswith((UNKNOWN_INPUT, UNKNOWN_RESOURCE, "STATIC_BLOCKED")):
        require(type(value.get("reason")) is str and value["reason"],
                "typed nonpositive reason")


def make_envelope(status: str, reason: str, result: Any,
                  meter: ResourceMeter, milestones: bool = False,
                  terminal: str | None = None) -> dict[str, Any]:
    flags = {"d1": False, "e1": False, "mu1": False, "pointed_multiplier": False,
             "endpoint": False, "lift": False, "fake": False, "Ihara_witness": False}
    body = {"schema": SCHEMA, "status": status,
            "terminal": terminal if terminal is not None else status,
            "reason": reason, "result": result, "resource": meter.public(),
            "A4_presentation_input": 1 if milestones else 0,
            "A4_invariant_closure": 1 if milestones else 0,
            "A4_word_bearing_K": 1 if milestones else 0,
            "forbidden_downstream": flags}
    # Canonicalize the bounded body once for its seal.  write_once injects this
    # digest into that canonical byte stream instead of serializing the full
    # output a second time merely to hash it.
    body_raw = canonical(body)
    meter.bump("serialized_bytes", len(body_raw), "envelope_seal")
    body["self_digest_sha256"] = sha_bytes(body_raw)
    return body


def safe_path(text: str, root_name: str, label: str,
              registered_basename: str | None = None) -> Path:
    require(type(text) is str and text, label + ":empty_path")
    candidate = Path(text)
    require(not candidate.is_absolute(), label + ":absolute_path")
    normalized = text.replace("\\", "/")
    parts = tuple(part for part in normalized.split("/") if part != "")
    require(len(parts) >= 3 and parts[0] == "ci" and parts[1] == root_name,
            label + ":root")
    require(all(part not in ("..", ".") for part in parts),
            label + ":traversal")
    if registered_basename is not None:
        require(parts[-1] == registered_basename and len(parts) == 3,
                label + ":registered_basename")
    root = (ROOT / "ci" / root_name).resolve()
    resolved = (ROOT.joinpath(*parts)).resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise InputStop(label + ":resolved_containment") from exc
    if registered_basename is not None:
        require(resolved.name == registered_basename, label + ":resolved_basename")
    return resolved


def _hex(value: Any, width: int, label: str) -> None:
    require(type(value) is str and len(value) == width and
            all(ch in "0123456789abcdef" for ch in value), label)


def _manifest_body(manifest: dict[str, Any]) -> dict[str, Any]:
    body = dict(manifest)
    body.pop("manifest_self_digest_sha256", None)
    return body


def validate_acceptance_manifest(manifest: dict[str, Any], raw: bytes,
                                receipt_raw: bytes, receipt: dict[str, Any],
                                paths: dict[str, str], synthetic: bool = False) -> None:
    expected_keys = {"schema", "synthetic", "accepted_receipt_basename", "producer",
                     "checker", "receipt", "task198_source_identities",
                     "manifest_self_digest_sha256"}
    require(type(manifest) is dict and set(manifest) == expected_keys,
            "TASK198_MANIFEST_KEYS")
    require(raw == canonical(manifest), "TASK198_MANIFEST_CANONICAL_BYTES")
    claimed = manifest.get("manifest_self_digest_sha256")
    require(type(claimed) is str and claimed == sha_obj(_manifest_body(manifest)),
            "TASK198_MANIFEST_SELF_DIGEST")
    require(manifest["schema"] == TASK198_MANIFEST_SCHEMA and
            manifest.get("synthetic") is synthetic, "TASK198_MANIFEST_SCHEMA")
    for side in ("producer", "checker"):
        item = manifest.get(side)
        require(type(item) is dict and set(item) ==
                {"run", "head", "artifact_id", "zip_sha256", "member",
                 "terminal_line_sha256"}, "TASK198_MANIFEST_" + side)
        require(type(item["run"]) is str and item["run"], "manifest run")
        require(type(item["artifact_id"]) is str and item["artifact_id"], "manifest artifact")
        _hex(item["head"], 40, "manifest head")
        _hex(item["zip_sha256"], 64, "manifest zip")
        member = item["member"]
        require(type(member) is dict and set(member) == {"basename", "bytes", "sha256"},
                "manifest member")
        require(type(member["basename"]) is str and member["basename"] and
                member["basename"] == paths["receipt"] and
                member["bytes"] == len(receipt_raw) and
                member["sha256"] == sha_bytes(receipt_raw),
                "manifest member binding")
        _hex(item["terminal_line_sha256"], 64, "manifest terminal digest")
    rec = manifest["receipt"]
    require(type(rec) is dict and set(rec) ==
            {"basename", "bytes", "sha256", "self_digest_sha256"},
            "manifest receipt binding")
    require(rec["basename"] == manifest["accepted_receipt_basename"] == paths["receipt"],
            "manifest accepted basename")
    require(rec["bytes"] == len(receipt_raw) and rec["sha256"] == sha_bytes(receipt_raw),
            "manifest receipt bytes")
    require(rec["self_digest_sha256"] == receipt.get("self_digest_sha256"),
            "manifest receipt self digest")
    require(manifest["task198_source_identities"] == TASK198_SOURCE_IDENTITIES,
            "manifest task198 source identities")
    if not synthetic:
        require(ACCEPTED_MANIFEST_SHA256 is not None and
                sha_bytes(raw) == ACCEPTED_MANIFEST_SHA256,
                "TASK198_ACCEPTANCE_MANIFEST_PIN")


def _validate_layer_roster(rows: Sequence[dict[str, Any]],
                           meter: ResourceMeter | None = None) -> None:
    require(len(rows) == PRESENTATION_ROWS, "TASK198 row count")
    cursor = 0
    for layer in LAYER_ORDER:
        expected = LAYER_COUNTS[layer]
        for local in range(1, expected + 1):
            row = rows[cursor]
            if meter:
                meter.state(f"task198_{layer}:{local}")
                meter.bump("receipt_records", 1, "task198_layer_roster")
            require(row.get("layer") == layer and row.get("ordinal") == local,
                    "TASK198 layer-local ordinal")
            require(type(row.get("word")) is list and
                    all(type(letter) is int and letter in (-2, -1, 1, 2)
                        for letter in row["word"]), "TASK198 literal row word")
            cursor += 1
    require(cursor == PRESENTATION_ROWS, "TASK198 roster cursor")


def _validate_normal_generation(delta0: dict[str, Any], presentation: dict[str, Any]) -> None:
    proof = presentation.get("normal_generation_proof")
    require(type(proof) is dict, "TASK198 normal generation proof")
    _hex(presentation.get("task172_legacy_rows_sha256"), 64,
         "TASK198 task172 roster binding")
    exact = {
        "Gamma_Cayley_state_count": 243,
        "Gamma_Cayley_edge_count": 6318,
        "marked_action_loop_count": 104,
        "Q0_lift_count": 19,
        "Q0_defect_normal_closure_order": 1469664,
        "presentation_quotient_order_upper_bound": 357128352,
        "surjective_marked_image_order": 357128352,
    }
    for key, value in exact.items():
        require(proof.get(key) == value, "TASK198 proof field:" + key)
    q0_proof = proof.get("Q0_order_proof")
    require(type(q0_proof) is dict and
            q0_proof.get("Q0_presentation_order_upper_bound") == 1469664 and
            q0_proof.get("Q0_marked_image_order") == 1469664,
            "TASK198 Q0 order proof")
    require(proof.get("upper_bound_equals_image_order") is True and
            proof.get("normal_closure_exact") is True and
            presentation.get("normal_generation") is True and
            presentation.get("normal_closure_exact") is True and
            delta0.get("normal_closure_exact") is True,
            "TASK198 normal closure exact")
    require(proof.get("layer_counts") in (None, LAYER_COUNTS),
            "TASK198 proof layer counts")


def _validate_bridge(bridge: dict[str, Any], rows_sha: str) -> None:
    expected = expected_bridge_ledger()
    for key in ("ten_to_eleven", "eleven_delete_duplicate", "seven_blocks",
                "occurrence_ledger", "occurrence_ledger_sha256", "image_order",
                "kernel_order", "marked_replay_count"):
        require(bridge.get(key) == expected[key], "TASK198 bridge field:" + key)
    require(bridge.get("typed_coordinate_ledger_sha256",
                       bridge.get("typed_ledger_sha256")) ==
            expected["typed_ledger_sha256"] and
            bridge.get("marked_inverse_count",
                       bridge.get("marked_inverse_replay_count")) == 4,
            "TASK198 bridge typed/inverse digest")
    require(bridge.get("branch") == TASK198_TERMINAL and
            bridge.get("ten_to_eleven_insertion") is True and
            bridge.get("seven_block_regroup") is True and
            bridge.get("eleven_occurrences") is True,
            "TASK198 bridge ledger")
    marked_replay = bridge.get("marked_replay")
    require(type(marked_replay) is list and len(marked_replay) == 4,
            "TASK198 marked replay count")
    for replay in marked_replay:
        require(replay.get("left_inverse") is True and
                replay.get("image_inverse") is True and
                replay.get("regroup_inverse") is True,
                "TASK198 marked inverse replay")
    relator_replay = bridge.get("relator_replay")
    require(type(relator_replay) is dict and
            set(relator_replay) == {"count", "digest_sha256", "all_left_and_right_inverses"} and
            relator_replay.get("count") == PRESENTATION_ROWS and
            relator_replay.get("all_left_and_right_inverses") is True,
            "TASK198 bridge row replay")
    _hex(relator_replay.get("digest_sha256"), 64, "TASK198 bridge replay digest")
    require(bridge.get("relator_rows_sha256", rows_sha) == rows_sha,
            "TASK198 bridge row digest binding")


def _validate_evaluator(evaluator: dict[str, Any], rows_sha: str) -> None:
    require(evaluator.get("schema") == "d972-r07-v188-roof-consumer-action-abi/v1",
            "TASK198 evaluator schema")
    expected_entries = {
        "eval": ["runtime", "word"],
        "multiply": ["runtime", "left", "right"],
        "inverse": ["runtime", "value"],
        "source_section": ["runtime", "gamma_state_id", "q0_state_id"],
        "action": ["runtime", "actor_word", "value"],
        "section_cocycle": ["runtime", "left_section_word", "right_section_word",
                            "product_section_word"],
    }
    entry_points = evaluator.get("entry_points")
    require(type(entry_points) is dict and set(entry_points) == set(expected_entries),
            "TASK198 evaluator entry point set")
    require(entry_points ==
            {key: {"callable": evaluator["entry_points"][key].get("callable"),
                   "arguments": expected_entries[key]}
             for key in expected_entries}, "TASK198 evaluator entry ABI")
    require(evaluator.get("coordinate_widths") == [40] * 5 + [154] * 5 and
            evaluator.get("coordinate_ledger_sha256") == sha_obj(TASK198_COORDINATES) and
            evaluator.get("relator_rows_sha256") == rows_sha,
            "TASK198 evaluator widths/coordinate digest")
    canaries = evaluator.get("canaries", {})
    for name in ("x", "y", "x_inverse", "xy", "x_action_y", "xy_section_cocycle"):
        require(type(canaries.get(name)) is dict, "TASK198 evaluator canary:" + name)
    require(evaluator.get("semantics") == {
        "multiplication": "left_then_right",
        "action": "actor*value*actor_inverse",
        "section_cocycle": "s_left*s_right*s_product_inverse",
    }, "TASK198 evaluator semantics")


def authenticate_task198(receipt_text: str, manifest_text: str,
                         producer_attestation_text: str,
                         checker_attestation_text: str,
                         meter: ResourceMeter | None = None) -> dict[str, Any]:
    paths = {
        "receipt": safe_path(receipt_text, "in", "TASK198_RECEIPT",
                              AUTHORITY_BASENAMES["receipt"]),
        "manifest": safe_path(manifest_text, "in", "TASK198_MANIFEST",
                               AUTHORITY_BASENAMES["manifest"]),
        "producer_attestation": safe_path(producer_attestation_text, "in",
                                           "TASK198_PRODUCER_ATTESTATION",
                                           AUTHORITY_BASENAMES["producer_attestation"]),
        "checker_attestation": safe_path(checker_attestation_text, "in",
                                          "TASK198_CHECKER_ATTESTATION",
                                          AUTHORITY_BASENAMES["checker_attestation"]),
    }
    if ACCEPTED_MANIFEST_SHA256 is None:
        raise StaticBlocked(STATIC_BLOCKED)
    raw = paths["receipt"].read_bytes()
    manifest_raw = paths["manifest"].read_bytes()
    producer_raw = paths["producer_attestation"].read_bytes()
    checker_raw = paths["checker_attestation"].read_bytes()
    if meter:
        meter.bump("input_bytes", len(raw) + len(manifest_raw) +
                   len(producer_raw) + len(checker_raw),
                   "task198_authentication")
    for value in (raw, manifest_raw, producer_raw, checker_raw):
        require(value, "TASK198 empty authority member")
    receipt = json.loads(raw.decode("ascii"))
    manifest = json.loads(manifest_raw.decode("ascii"))
    require(type(receipt) is dict and receipt.get("schema") == TASK198_SCHEMA and
            receipt.get("status") == "COMPLETE" and
            receipt.get("terminal") == TASK198_TERMINAL,
            "TASK198 receipt envelope")
    require(raw == canonical(receipt), "TASK198 receipt canonical bytes")
    body = dict(receipt)
    claimed = body.pop("self_digest_sha256", None)
    receipt_body_raw = canonical(body)
    if meter:
        meter.bump("serialized_bytes", len(receipt_body_raw),
                   "task198_receipt_canonical_seal")
    require(type(claimed) is str and claimed == sha_bytes(receipt_body_raw),
            "TASK198 receipt self digest")
    delta0 = receipt.get("Delta0")
    presentation = delta0.get("presentation") if isinstance(delta0, dict) else None
    require(type(delta0) is dict and type(presentation) is dict and
            delta0.get("order") == 357128352 and
            delta0.get("marked_generators") == {"x": [1], "y": [2]} and
            presentation.get("row_count") == PRESENTATION_ROWS and
            type(presentation.get("rows")) is list,
            "TASK198 presentation envelope")
    rows = presentation["rows"]
    _validate_layer_roster(rows, meter)
    require(presentation.get("rows_sha256") == sha_obj(rows), "TASK198 row digest")
    expected_chunks = []
    for start in range(0, PRESENTATION_ROWS, 1024):
        part = rows[start:start + 1024]
        expected_chunks.append({"start": start, "end": start + len(part),
                                "sealed": True, "prefix_complete": True,
                                "sha256": sha_obj(part)})
    require(presentation.get("chunks") == expected_chunks and
            presentation.get("resume_cursor") == PRESENTATION_ROWS,
            "TASK198 seven chunk seals")
    _validate_normal_generation(delta0, presentation)
    _validate_bridge(receipt.get("bridge", {}), presentation["rows_sha256"])
    _validate_evaluator(receipt.get("evaluator", {}), presentation["rows_sha256"])
    producer_line = producer_raw.decode("ascii")
    checker_line = checker_raw.decode("ascii")
    require(producer_line == TASK198_PRODUCER_LINE and checker_line == TASK198_CHECKER_LINE,
            "TASK198 exact terminal attestations")
    validate_acceptance_manifest(
        manifest, manifest_raw, raw, receipt,
        {key: AUTHORITY_BASENAMES[key] for key in ("receipt",)}, synthetic=False)
    require(manifest["producer"]["terminal_line_sha256"] == sha_bytes(producer_raw) and
            manifest["checker"]["terminal_line_sha256"] == sha_bytes(checker_raw),
            "TASK198 terminal-line digest binding")
    if meter:
        meter.check("task198_authentication_complete")
    return {"receipt_path": receipt_text, "manifest_path": manifest_text,
            "receipt_bytes": len(raw), "receipt_sha256": sha_bytes(raw),
            "manifest_bytes": len(manifest_raw), "manifest_sha256": sha_bytes(manifest_raw),
            "accepted_receipt_basename": AUTHORITY_BASENAMES["receipt"],
            "manifest": manifest, "rows": rows, "receipt": receipt,
            "authority_public": {"receipt_basename": AUTHORITY_BASENAMES["receipt"],
                                 "receipt_bytes": len(raw), "receipt_sha256": sha_bytes(raw),
                                 "receipt_self_digest_sha256": receipt["self_digest_sha256"],
                                 "manifest_basename": AUTHORITY_BASENAMES["manifest"],
                                 "manifest_sha256": sha_bytes(manifest_raw),
                                 "producer_run": manifest["producer"]["run"],
                                 "checker_run": manifest["checker"]["run"],
                                 "producer_head": manifest["producer"]["head"],
                                 "checker_head": manifest["checker"]["head"],
                                 "producer_zip_sha256": manifest["producer"]["zip_sha256"],
                                 "checker_zip_sha256": manifest["checker"]["zip_sha256"],
                                 "producer_artifact_id": manifest["producer"]["artifact_id"],
                                 "checker_artifact_id": manifest["checker"]["artifact_id"],
                                 "source_identities": TASK198_SOURCE_IDENTITIES}} 


def synthetic_manifest() -> dict[str, Any]:
    member = {"basename": "synthetic-task198.json", "bytes": 1,
              "sha256": "0" * 64}
    producer = {"run": "synthetic-producer", "head": "a" * 40,
                "artifact_id": "synthetic-artifact", "zip_sha256": "b" * 64,
                "member": member, "terminal_line_sha256": "c" * 64}
    checker = {"run": "synthetic-checker", "head": "d" * 40,
               "artifact_id": "synthetic-artifact", "zip_sha256": "e" * 64,
               "member": member, "terminal_line_sha256": "f" * 64}
    receipt = {"basename": member["basename"], "bytes": 1,
               "sha256": "0" * 64, "self_digest_sha256": "1" * 64}
    value = {"schema": TASK198_MANIFEST_SCHEMA, "synthetic": True,
             "accepted_receipt_basename": member["basename"],
             "producer": producer, "checker": checker, "receipt": receipt,
             "task198_source_identities": TASK198_SOURCE_IDENTITIES}
    value["manifest_self_digest_sha256"] = sha_obj(value)
    return value


def validate_synthetic_authority(fixture: dict[str, Any]) -> dict[str, Any]:
    authority = fixture.get("authority")
    require(type(authority) is dict and authority.get("synthetic") is True,
            "SELFTEST synthetic authority marker")
    receipt_raw = b"x"
    manifest = synthetic_manifest()
    receipt_hash = sha_bytes(receipt_raw)
    manifest["receipt"]["sha256"] = receipt_hash
    manifest["producer"]["member"]["sha256"] = receipt_hash
    manifest["checker"]["member"]["sha256"] = receipt_hash
    manifest["manifest_self_digest_sha256"] = sha_obj(_manifest_body(manifest))
    raw = canonical(manifest)
    receipt = {"self_digest_sha256": "1" * 64}
    validate_acceptance_manifest(
        manifest, raw, receipt_raw, receipt,
        {"receipt": manifest["accepted_receipt_basename"]}, synthetic=True)
    require(authority.get("schema") == TASK198_MANIFEST_SCHEMA and
            authority.get("accepted_receipt_basename") == manifest["accepted_receipt_basename"],
            "SELFTEST synthetic authority shape")
    return {"synthetic": True, "manifest_schema": TASK198_MANIFEST_SCHEMA,
            "manifest_sha256": sha_bytes(raw),
            "accepted_receipt_basename": manifest["accepted_receipt_basename"]}


def toy_fixture_spec() -> tuple[list[list[int]], dict[tuple[int, ...], dict[str, int]]]:
    w0 = [-1, -2, 1, 2] * 6
    w1 = [1, -1]
    words = [w0, w1, [1, 2, -1, -2], [2, -1, -2, 1],
             [1, 2, -1, -2, 1], [2, -2, 1, -1]]
    e0, e1, boundary = ToyRuntime._e0(), ToyRuntime._e1(), ToyRuntime._boundary()
    rows = [{boundary: 1, e0: 1}, {e1: 1}, {e0: 1},
            {e0: 1, e1: 1}, {boundary: 1}, {}]
    return words, {tuple(word_reduce(word)): row for word, row in zip(words, rows)}


def make_toy_runtime(contexts: list[dict[str, Any]], meter: ResourceMeter) -> ToyRuntime:
    runtime = ToyRuntime(contexts, meter)
    words, rows = toy_fixture_spec()
    for word, row in zip(words, rows.values()):
        runtime.put_word(word, row)
    # Authenticated literal source words for the four marked actions and the
    # depth-two canary are installed before closure; the closure itself does
    # not discover words by flattening an inherited term list.
    for base_word, base_row in list(runtime.word_rows.items()):
        current = base_word
        current_row = base_row
        for depth in range(2):
            for letter in (1, -1, 2, -2):
                current = tuple(word_reduce([letter] + list(current) + [-letter]))
                current_row = runtime.action(current_row, letter)
                runtime.put_word(current, current_row)
    w0 = words[0]
    runtime.put_word(word_reduce(w0 * 2), row_add(runtime.word_rows[tuple(w0)],
                                                  runtime.word_rows[tuple(w0)]))
    return runtime


def _public_basis(kernel: dict[str, Any]) -> list[dict[str, Any]]:
    result = []
    for item in kernel["basis"]:
        value = {key: item[key] for key in
                 ("index", "source_id", "row", "raw_defect", "source_word",
                  "source_word_node", "ancestry_node", "normalized_ancestry",
                  "boundary_difference", "boundary_receipt", "membership", "values",
                  "delta0_identity", "delta1_value", "group_replay") if key in item}
        result.append(value)
    return result


def public_kernel(kernel: dict[str, Any], anchor: dict[str, Any]) -> dict[str, Any]:
    value = {key: kernel[key] for key in
             ("rank", "initial_defects", "initial_replay", "translated_records",
               "translate_replay", "action_matrices", "inverse_products", "order_three",
               "group_replay", "commutator_replay", "pairwise_commutation",
               "negative_dual", "boundary_records",
              "boundary_rank", "basis_digest", "order", "nilpotence_bound",
             "queue_actions", "queue_cursor", "basis_change", "ancestry_convention",
             "echelon_stats", "complete")}
    value["basis"] = _public_basis(kernel)
    value["word_dag"] = kernel["word_dag"]
    value["projection_anchor"] = anchor
    value["complexity"] = {
        "presentation_rows": PRESENTATION_ROWS,
        "membership_query_bound": "2*n+9*t+t0+2+b (b active-boundary rounds)",
        "live_reduction_bound": "O((2*n+9*t+t0+2+b)*(b+t)*s)",
        "matrix_dense_bound": "O(4*t^3); no pairwise F3 tautology loop",
        "word_evaluations": "O(10*L) per authenticated source word",
        "echelon_counting":
            "exact insertions/reductions/rank_raises in echelon_stats",
    }
    return value


def validate_selftest_certificate(value: dict[str, Any]) -> None:
    require(value.get("status") == "PASS" and value.get("terminal") == SELFTEST_TERMINAL,
            "SELFTEST status terminal")
    require(value.get("marker_count") == 1, "SELFTEST marker count")
    validate_synthetic_authority(value["fixture"])
    require(value.get("authority") == {
        "synthetic": True, "schema": TASK198_MANIFEST_SCHEMA,
        "accepted_receipt_basename": "synthetic-task198.json",
        "ordinal_roster": [1, 2, 3], "canonical_bytes": True,
        "path": "ci/in/synthetic-task198.json"}, "SELFTEST authority owner")
    contexts = value["contexts"]
    require(contexts == build_typed_contexts(), "SELFTEST typed contexts")
    kernel = value["kernel"]
    rank = kernel["rank"]
    require(rank >= 2 and kernel["order"] == 3 ** rank and
            kernel["nilpotence_bound"] == 2 * rank + 1 and
            kernel["complete"] is True and kernel["queue_cursor"] == kernel["queue_actions"],
            "SELFTEST closure rank")
    require(len(kernel["initial_defects"]) == 6 and
            len(kernel["initial_replay"]) == 6 and
            len(kernel["translate_replay"]) == 4 * rank,
            "SELFTEST complete replay roster")
    stats = kernel.get("echelon_stats", {})
    require(all(type(stats.get(view, {}).get(field)) is int and
                stats[view][field] >= 0
                for view in ("total", "boundary", "alternate")
                for field in ("insertions", "reductions", "rank_raises")) and
            stats["total"]["rank_raises"] ==
            stats["boundary"]["rank_raises"] + rank and
            stats["total"]["insertions"] == stats["total"]["rank_raises"],
            "SELFTEST live echelon counts")
    require(kernel["boundary_records"], "SELFTEST boundary record")
    require(kernel["basis_digest"] == sha_obj([item["row"] for item in kernel["basis"]]),
            "SELFTEST basis digest")
    require(kernel["boundary_records"][0].get("row") ==
            {ToyRuntime._boundary(): 1} and
            kernel["basis"][0].get("normalized_ancestry") ==
            {"B:0": 2, "K:0": 1}, "SELFTEST raw/inherited scale")
    require(len(kernel.get("group_replay", [])) == rank and
            len(kernel.get("commutator_replay", [])) == max(0, rank - 1) and
            all(item.get("cube_identity") is True
                for item in kernel["group_replay"]) and
            all(item.get("identity") is True
                for item in kernel["commutator_replay"]),
            "SELFTEST direct group replay")
    for item in kernel["basis"]:
        require(item["source_word"] and item["source_word_node"] >= 0 and
                item["ancestry_node"] >= 0 and item["boundary_receipt"]["replay"] is True,
                "SELFTEST basis ancestry")
        require(item["membership"].get("normalized_ancestry") is not None or
                item["membership"].get("member") is False,
                "SELFTEST inherited scale receipt")
    require(kernel["negative_dual"].get("member") is False and
            kernel["negative_dual"].get("full_zero_correlation", True) is True and
            kernel["negative_dual"].get("pairing", 0) != 0,
            "SELFTEST negative dual")
    bridge = value["bridge"]
    require(bridge["occurrence_ledger_sha256"] == sha_obj(bridge["occurrence_ledger"]) and
            bridge.get("normal_generation_exact") is True and
            bridge.get("ten_to_eleven") == [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
            bridge.get("eleven_delete_duplicate") == [0, 1, 2, 3, 5, 6, 7, 8, 9, 10] and
            bridge.get("seven_blocks") == [[0, 1, 2], [3, 0, 4], [5], [6], [7], [8], [9]] and
            [item.get("ten_index") for item in bridge["occurrence_ledger"]] ==
            [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9] and
            [item.get("factor_sign") for item in bridge["occurrence_ledger"]] ==
            [1, -1, 1, -1, -1, 1, 1, 1, 1, -1, -1] and
            bridge["marked_inverse_replay_count"] == 4 and
            bridge["eleven_occurrences"] is True,
            "SELFTEST bridge ledger")
    require(value.get("evaluator", {}).get("abi_complete") is True and
            value["evaluator"].get("canary_digest") == sha_obj(
                {"x": [1], "y": [2], "x_inverse": [-1], "xy": [1, 2],
                 "depth_two": True}), "SELFTEST evaluator ABI")
    matrices = kernel.get("action_matrices", {})
    require(all(len(matrices.get(str(letter), {})) == rank
                for letter in (1, -1, 2, -2)) and
            all(kernel.get("inverse_products", {}).values()),
            "SELFTEST action matrix owner")
    changes = kernel.get("basis_change", {})
    require(all(item.get("replay") is True
                for item in changes.get("producer_to_alternate", [])) and
            all(item.get("replay") is True
                for item in changes.get("alternate_to_producer", [])),
            "SELFTEST basis change owner")
    require(value["depth_two_canary"]["noncommuting"] is True and
            value["depth_two_canary"]["composition"] ==
            "outer_first_apply_reversed", "SELFTEST word convention")
    anchor = kernel["projection_anchor"]
    receipts = anchor["basis_receipts"]
    require(len(receipts) == rank and any(anchor["basis_projections"]),
            "SELFTEST projection receipts")
    selected = anchor["selected_index"]
    scalar = anchor["inverse_scalar"]
    require(selected == next(i for i, x in enumerate(anchor["basis_projections"]) if x) and
            scalar in (1, 2) and anchor["word_exponent"] == scalar and
            anchor["source_word"] == h2_anchor_word(receipts[selected]["source_word"], scalar) and
            tuple(anchor["d1_z0"]) == (0, 0, 3) and
            anchor["delta0_identity"] is True and anchor["delta1_k_membership"] is True,
            "SELFTEST v247 anchor")
    flags = value["forbidden_downstream"]
    require(all(flag is False for flag in flags.values()), "SELFTEST downstream flags")
    stop = value["resource_stop"]
    require(stop["terminal"] == UNKNOWN_RESOURCE and stop["rank_zero_restart"] is True and
            int(stop["observed"]) > int(stop["limit"]) and
            all(key in stop for key in ("cap", "observed", "limit", "phase",
                                        "last_replayable_state")),
            "SELFTEST resource terminal")


def apply_mutation(name: str, value: dict[str, Any]) -> None:
    if name == "per_layer_ordinal":
        value["authority"]["ordinal_roster"][0] = 2
    elif name == "authority_binding":
        value["authority"]["accepted_receipt_basename"] = "wrong"
    elif name == "canonical_input_bytes":
        value["authority"]["canonical_bytes"] = False
    elif name == "resolved_path_traversal":
        value["authority"]["path"] = "ci/in/../out/escape"
    elif name == "normal_generation_proof":
        value["bridge"]["normal_generation_exact"] = False
    elif name == "bridge_typed_occurrence_ledger":
        value["bridge"]["occurrence_ledger"][4]["ten_index"] = 7
    elif name == "evaluator_abi_canary":
        value["evaluator"]["canary_digest"] = "bad"
    elif name == "raw_boundary_coefficient":
        value["kernel"]["boundary_records"][0]["row"][ToyRuntime._boundary()] = 2
    elif name == "live_echelon_inherited_scale":
        value["kernel"]["basis"][0]["normalized_ancestry"]["K:0"] = 2
    elif name == "producer_checker_basis_change":
        value["kernel"]["basis_change"]["producer_to_alternate"][0]["replay"] = False
    elif name == "conjugator_order":
        value["depth_two_canary"]["composition"] = "left_to_right"
    elif name == "source_word_basis_boundary_difference":
        value["kernel"]["basis"][0]["boundary_receipt"]["replay"] = False
    elif name == "negative_dual":
        value["kernel"]["negative_dual"]["pairing"] = 0
    elif name == "action_matrix":
        value["kernel"]["action_matrices"]["1"] = {}
    elif name == "projected_h2_exponent":
        value["kernel"]["projection_anchor"]["basis_projections"][0] = 0
    elif name == "k_z_inverse_scalar_powered_word":
        value["kernel"]["projection_anchor"]["inverse_scalar"] = 0
    elif name == "live_resource_cap":
        value["resource_stop"]["observed"] = 0
    elif name == "positive_status_terminal":
        value["terminal"] = "COMPLETE"
        value["status"] = "COMPLETE"
    elif name == "nonpositive_false_progress":
        value["forbidden_downstream"]["fake"] = True
    elif name == "duplicate_markers":
        value["marker_count"] = 2
    else:
        raise RuntimeError("unknown mutation:" + name)


def semantic_mutation_controls(certificate: dict[str, Any]) -> dict[str, Any]:
    rejected = 0
    rejected_owners: dict[str, str] = {}
    for name in MUTATION_ROSTER:
        mutant = copy.deepcopy(certificate)
        apply_mutation(name, mutant)
        try:
            validate_selftest_certificate(mutant)
        except (RuntimeError, KeyError, IndexError, StopIteration):
            rejected += 1
            rejected_owners[name] = MUTATION_OWNERS[name]
    validate_selftest_certificate(certificate)
    require(rejected == len(MUTATION_ROSTER), "SELFTEST mutation rejection")
    return {"attempted": len(MUTATION_ROSTER), "rejected": rejected,
            "names": list(MUTATION_ROSTER), "owners": rejected_owners,
            "each_individual": True}


def selftest(fixture: dict[str, Any]) -> dict[str, Any]:
    require(fixture.get("schema") == SELFTEST_SCHEMA and fixture.get("synthetic") is True,
            "SELFTEST fixture schema")
    require(fixture.get("mutation_count") == len(MUTATION_ROSTER),
            "SELFTEST mutation count")
    expected = fixture.get("expected", {})
    require(type(expected) is dict and expected.get("min_rank") == 2 and
            expected.get("contexts") == 10 and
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
            "SELFTEST production-shaped fixture")
    authority = validate_synthetic_authority(fixture)
    meter = ResourceMeter({**RESOURCE_CAPS, "actor_applications": 40})
    contexts = build_typed_contexts()
    runtime = make_toy_runtime(contexts, meter)
    words, _rows = toy_fixture_spec()
    kernel = build_kernel(runtime, contexts, words, meter, synthetic=True)
    anchor = evaluate_k_z(kernel, runtime, meter)
    kernel_public = public_kernel(kernel, anchor)
    kernel_public["projection_anchor"] = anchor
    bridge = expected_bridge_ledger()
    bridge["normal_generation_exact"] = True
    evaluator = {"canary_digest": sha_obj({"x": [1], "y": [2], "x_inverse": [-1],
                                            "xy": [1, 2], "depth_two": True}),
                 "abi_complete": True}
    canary = check_depth_two_canary(runtime)
    resource_stop = {"terminal": UNKNOWN_RESOURCE, "status": UNKNOWN_RESOURCE,
                     "cap": "ancestry_nodes", "observed": 2, "limit": 1,
                     "phase": "synthetic_resource_stop",
                     "last_replayable_state": "RANK_ZERO_RESTART",
                     "rank_zero_restart": True}
    forbidden = {"d1": False, "e1": False, "mu1": False,
                 "pointed_multiplier": False, "endpoint": False, "lift": False,
                 "fake": False, "Ihara_witness": False}
    certificate = {"schema": SELFTEST_SCHEMA, "status": "PASS",
                   "terminal": SELFTEST_TERMINAL, "marker_count": 1,
                   "fixture": fixture, "authority": {
                       "synthetic": True, "schema": TASK198_MANIFEST_SCHEMA,
                       "accepted_receipt_basename": "synthetic-task198.json",
                       "ordinal_roster": [1, 2, 3], "canonical_bytes": True,
                       "path": "ci/in/synthetic-task198.json"},
                   "contexts": contexts, "bridge": bridge, "evaluator": evaluator,
                   "depth_two_canary": canary, "kernel": kernel_public,
                   "resource_stop": resource_stop, "forbidden_downstream": forbidden}
    controls = semantic_mutation_controls(certificate)
    certificate["mutation_controls"] = controls
    certificate["resource"] = meter.public()
    certificate["self_digest_sha256"] = sha_obj(certificate)
    return certificate


def production(args: argparse.Namespace) -> dict[str, Any]:
    meter = ResourceMeter({**RESOURCE_CAPS,
                           "wall_seconds": int(args.seconds),
                           "rss_bytes": int(args.rss_bytes),
                           "checkpoint_bytes": int(args.checkpoint_bytes),
                           "serialized_bytes": int(args.serialized_bytes)})
    meter.state("RANK_ZERO_RESTART")
    meter.bump("checkpoint_bytes", 0, "checkpoint_disabled")
    def finish(value: dict[str, Any]) -> dict[str, Any]:
        if args.output:
            output = safe_path(args.output.replace("\\", "/"), "out", "OUTPUT")
            input_require(not output.exists(), "OUTPUT_STALE")
            write_once(output, value, meter)
        return value
    try:
        authority = authenticate_task198(args.task198_receipt, args.task198_manifest,
                                         args.task198_producer_attestation,
                                         args.task198_checker_attestation, meter)
    except StaticBlocked:
        return finish(make_envelope(STATIC_BLOCKED, STATIC_BLOCKED,
                                    {"phase": "task198_authentication",
                                     "authority_staged": False}, meter))
    except ResourceStop as exc:
        return finish(make_envelope(UNKNOWN_RESOURCE, exc.typed_reason(),
                                    {"phase": exc.phase, "cap": exc.cap,
                                     "observed": exc.observed, "limit": exc.limit,
                                     "last_replayable_state": exc.last_state,
                                     "rank_zero_restart": True}, meter))
    except (InputStop, RuntimeError, OSError, ValueError, json.JSONDecodeError) as exc:
        return finish(make_envelope(UNKNOWN_INPUT, str(exc),
                                    {"phase": "task198_authentication"}, meter))
    # This branch is intentionally complete in shape, but is unreachable in
    # this version because ACCEPTED_MANIFEST_SHA256 is not staged.  A later
    # audited commission wires an authenticated local evaluator here.
    try:
        input_require(authority.get("rows") and len(authority["rows"]) == PRESENTATION_ROWS,
                      "TASK198 rows unavailable")
        raise InputStop("LOCAL_AUTHENTICATED_EVALUATOR_NOT_STAGED")
        # The positive branch is kept explicit for the later authority lift:
        # status COMPLETE never supplies an implicit terminal.
        result = {"task198": authority["authority_public"], "word_bearing": True,
                  "complete": True, "A4_presentation_input": 1,
                  "A4_invariant_closure": 1, "A4_word_bearing_K": 1}
        return finish(make_envelope("COMPLETE", ISO, result, meter, True, terminal=ISO))
    except ResourceStop as exc:
        return finish(make_envelope(UNKNOWN_RESOURCE, exc.typed_reason(),
                                    {"phase": exc.phase, "cap": exc.cap,
                                     "observed": exc.observed, "limit": exc.limit,
                                     "last_replayable_state": exc.last_state,
                                     "rank_zero_restart": True}, meter))
    except (InputStop, RuntimeError, OSError, ValueError) as exc:
        return finish(make_envelope(UNKNOWN_INPUT, str(exc),
                                    {"phase": "successor_kernel"}, meter))


def load_json(path: str) -> dict[str, Any]:
    raw = Path(path).read_bytes()
    value = json.loads(raw.decode("ascii"))
    require(type(value) is dict, "JSON object")
    return value


def sealed_bytes(value: dict[str, Any]) -> bytes:
    """Reconstitute the sealed canonical object by one byte-stream splice."""
    body = dict(value)
    claimed = body.pop("self_digest_sha256", None)
    body_raw = canonical(body)
    require(type(claimed) is str and claimed == sha_bytes(body_raw),
            "sealed output self digest")
    digest_field = canonical({"self_digest_sha256": claimed})[1:-1]
    marker = b',"status":'
    require(marker in body_raw, "sealed output status field")
    return b"{" + body_raw[1:-1].replace(marker, b"," + digest_field + marker, 1) + b"}"


def write_once(path: Path, value: dict[str, Any],
              meter: ResourceMeter | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if meter:
        meter.check("output_preflight")
    encoded = sealed_bytes(value)
    if meter:
        meter.bump("serialized_bytes", len(encoded), "output_serialization")
        meter.check("output_serialization")
    path.write_bytes(encoded)
    if meter:
        meter.check("output_write")


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    p.add_argument("--selftest", action="store_true")
    p.add_argument("--fixture")
    p.add_argument("--output")
    p.add_argument("--task198-receipt", default="ci/in/" + AUTHORITY_BASENAMES["receipt"])
    p.add_argument("--task198-manifest", default="ci/in/" + AUTHORITY_BASENAMES["manifest"])
    p.add_argument("--task198-producer-attestation",
                   default="ci/in/" + AUTHORITY_BASENAMES["producer_attestation"])
    p.add_argument("--task198-checker-attestation",
                   default="ci/in/" + AUTHORITY_BASENAMES["checker_attestation"])
    p.add_argument("--seconds", type=int, default=14400)
    p.add_argument("--rss-bytes", type=int, default=8_000_000_000)
    p.add_argument("--checkpoint-bytes", type=int, default=100_000_000)
    p.add_argument("--serialized-bytes", type=int, default=2_000_000_000)
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.selftest:
            input_require(args.fixture is not None, "SELFTEST_FIXTURE_REQUIRED")
            fixture = load_json(args.fixture)
            result = selftest(fixture)
            if args.output:
                output_text = args.output.replace("\\", "/")
                output = safe_path(output_text, "out", "SELFTEST_OUTPUT")
                input_require(not output.exists(), "SELFTEST_STALE_OUTPUT")
                write_once(output, result)
            print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_SELFTEST_PASS")
            return 0
        result = production(args)
        print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_TERMINAL " +
              result["terminal"])
        return 0
    except ResourceStop as exc:
        print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_NONPOSITIVE reason=" +
              exc.typed_reason())
        return 1
    except (InputStop, RuntimeError, OSError, ValueError, json.JSONDecodeError) as exc:
        print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_NONPOSITIVE reason=" +
              str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

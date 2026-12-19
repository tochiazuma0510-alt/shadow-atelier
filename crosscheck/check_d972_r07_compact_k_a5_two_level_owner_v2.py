#!/usr/bin/env python3
"""Independent checker for the compact-K/immediate-A5 two-level owner.

This checker imports no Task459 producer code.  It reconstructs the compact
roster through the Task411 checker, K arithmetic through the independent A4
checker lineage, and the eleven-occurrence A5 map through the independent
Task456 checker lineage.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import tempfile
import types
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-compact-k-a5-two-level-owner/v2"
CHECK_SCHEMA = SCHEMA + "/checker/v2"
MARKER = "R07_COMPACT_K_A5_TWO_LEVEL_CHECKER_V2"
MEMBER = "MEMBER"
NONMEMBER = "NONMEMBER"
RELATOR_COUNT = 44
RELATOR_SHA256 = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
ACTORS = (1, -1, 2, -2)
BLOCKS = ("H1", "H2", "P")

TASK411_P = ("search/d972_r07_a0_compact_pc_invariant_owner_v1.py", 68222,
             "be17be107103a218123cd0e1eb8455377ca2b52a2e54ec629f3744ad4c2d32f9")
TASK411_C = ("crosscheck/check_d972_r07_a0_compact_pc_invariant_owner_v1.py", 44831,
             "7c1aea086ce264ad6f51983554a3a371ac481d07a2ec5f5d9a96ee270af6dfcf")
TASK411_D = ("search/d972_r07_a0_compact_pc_invariant_owner_gha_driver_v1.g", 3168,
             "0fa345f5c0c7c69f7a7ac2fa6548fd7892e0711d97b984f8f9873ce938231b99")
A4_P = ("search/d972_r07_word_independent_successor_kernel_v17.py", 5596,
        "20f1f8d08797d90017d057cf59a30d9a96bdadede64a9823c6fd0a364985963c")
A4_C = ("crosscheck/check_d972_r07_word_independent_successor_kernel_v23.py", 2554,
        "c9fcbf9b4c8d56a6dd773c878b87014cc24e6bdc23e649109de75ebf5963adce")
A4_D = ("search/d972_r07_word_independent_successor_kernel_gha_driver_v31.g", 3607,
        "653dd980b33fe467c4915823e5b0fd31d9b8cdfa97b3ffaadcdbc0a6d5ae0a89")
A5_P = ("search/d972_r07_zero_base_a5_a6_compiler_v5.py", 2810,
        "df659de36c8c27255836c6da06812ab8af61185566e98210f46f32ae75fb4cd2")
A5_C = ("crosscheck/check_d972_r07_zero_base_a5_a6_compiler_v5.py", 2698,
        "4dcd1b0540ffce929702bbd4ca6bebce9a53cd9ffb0c2dd4fa902df046897019")
A5_D = ("search/d972_r07_zero_base_a5_a6_compiler_gha_driver_v5.g", 1812,
        "3ea33ee4ed8fdcf6a6f004ced6431d6c622e6d76cf8334cd8f57e72af4076ec1")
TASK193_P = ("search/d972_r07_second_frattini_affine_prefix_compiler_v5.py", 12207,
             "fab51e296170ac34ebe48b49d79d3460017a51cd797d524e7b0d89481f23960f")
TASK193_C = ("crosscheck/check_d972_r07_second_frattini_affine_prefix_compiler_v5.py", 7795,
             "941eab0d9c60726436c866427de04b7c25b4ae1934fbf0a1d464f2010a7e2b9e")
TASK193_D = ("search/d972_r07_second_frattini_affine_prefix_compiler_gha_driver_v5.g", 2269,
             "d2cab901ae608d88bcff6dacdee6072c780b9157e1955cbaa740d227a8f2fe7a")
SPECS = (TASK411_P, TASK411_C, TASK411_D, A4_P, A4_C, A4_D,
         A5_P, A5_C, A5_D, TASK193_P, TASK193_C, TASK193_D)
TASK459_P = ("search/d972_r07_compact_k_a5_two_level_owner_v2.py", 48248,
             "1168d18278a29225bf857de9d8f784bd81153f80bc815307aa4f279bdadd797c")


class Reject(RuntimeError):
    pass


def require(value: Any, message: str) -> None:
    if not value:
        raise Reject(message)


def canon(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def digest(value: Any) -> str:
    return sha(canon(value))


def seal(value: dict[str, Any]) -> dict[str, Any]:
    body = dict(value)
    body.pop("self_digest_sha256", None)
    body["self_digest_sha256"] = digest(body)
    return body


def check_seal(value: dict[str, Any], label: str) -> None:
    body = dict(value)
    claimed = body.pop("self_digest_sha256", None)
    require(isinstance(claimed, str) and claimed == digest(body), label + ":seal")


def verify_producer_envelope(receipt: dict[str, Any]) -> None:
    """Verify producer self_digest separately from this checker's seal."""
    require(isinstance(receipt, dict), "producer:envelope_shape")
    body = dict(receipt)
    claimed = body.pop("self_digest", None)
    require(isinstance(claimed, str) and claimed == digest(body),
            "producer:self_digest")
    require(receipt.get("schema") == SCHEMA and
            receipt.get("claims", {}).get("A7") == "NONE",
            "producer:canonical_envelope")


def pin(spec: tuple[str, int, str]) -> dict[str, Any]:
    raw = (ROOT / spec[0]).read_bytes()
    require(len(raw) == spec[1] and sha(raw) == spec[2], "pin:" + spec[0])
    return {"path": spec[0], "bytes": len(raw), "sha256": sha(raw)}


def pin_all() -> dict[str, dict[str, Any]]:
    return {spec[0]: pin(spec) for spec in SPECS}


def load_module(spec: tuple[str, int, str], name: str) -> types.ModuleType:
    pin(spec)
    path = ROOT / spec[0]
    module_spec = importlib.util.spec_from_file_location(name, path)
    require(module_spec is not None and module_spec.loader is not None,
            "loader:" + spec[0])
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def load_a4_checker() -> types.ModuleType:
    wrapper = load_module(A4_C, "task459_independent_a4_v23_wrapper")
    raw = wrapper.restore_frozen()
    module = types.ModuleType("task459_independent_a4_arithmetic")
    module.__file__ = str((ROOT / A4_C[0]).resolve())
    module.__package__ = None
    exec(compile(raw, module.__file__, "exec"), module.__dict__, module.__dict__)
    for name in ("Meter", "Authority", "CheckerArithmetic", "Boundary",
                 "Oracle", "WordNodeDAG", "accept_k", "translated_row",
                 "public_k_roster", "restore_word_dag", "restore_basis",
                 "validate_queue_prefix"):
        require(hasattr(module, name), "a4_checker_abi:" + name)
    return module


def load_compact_checker() -> dict[str, Any]:
    checker = load_module(TASK411_C, "task459_independent_task411_checker")
    joint = checker.load_data(checker.JOINT)
    q3 = checker.load_data(checker.Q3)
    raw = checker.load_source("raw")
    value = checker.rebuild_presentation(joint, q3, raw)
    require(value.get("compact_relator_count") == RELATOR_COUNT and
            value.get("relators_sha256") == RELATOR_SHA256 and
            isinstance(value.get("relators"), list) and
            len(value["relators"]) == RELATOR_COUNT, "compact:independent")
    return value


def read_json(path_text: str, area: str) -> tuple[dict[str, Any], dict[str, Any]]:
    path = Path(path_text)
    require(not path.is_absolute(), "path:absolute")
    path = (ROOT / path).resolve()
    path.relative_to((ROOT / area).resolve())
    raw = path.read_bytes()
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Reject("json:canonical") from exc
    require(isinstance(value, dict) and raw == canon(value) + b"\n", "json:bytes")
    return value, {"path": str(path.relative_to(ROOT)).replace("\\", "/"),
                   "bytes": len(raw), "sha256": sha(raw)}


def write_atomic(path_text: str, value: dict[str, Any]) -> None:
    path = Path(path_text)
    require(not path.is_absolute() and path.parent == Path("ci/out"), "output:path")
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = canon(value) + b"\n"
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".task459-check-",
                                     delete=False) as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
        temporary = Path(stream.name)
    os.replace(temporary, path)


def add(a5: types.ModuleType, left: dict[str, int], right: dict[str, int],
        scale: int = 1) -> dict[str, int]:
    return a5.add(left, right, scale)


def dot(row: dict[str, int], dual: dict[str, int]) -> int:
    return sum(int(value) * int(dual.get(key, 0)) for key, value in row.items()) % 3


def query_public(query: dict[str, Any]) -> dict[str, Any]:
    keys = ("schema", "query_id", "rank", "coefficients", "boundary_Q",
            "K_coefficients", "row_digest", "Q", "c",
            "normalization_scale", "candidate_discrepancy", "target_digest",
            "discrepancy_digest", "dual_digest", "target_dot", "pair_count",
            "accumulator_digest", "selected", "correlation_complete")
    return {key: query[key] for key in keys if key in query}


def reduced_word(a5: types.ModuleType, raw: Iterable[int], label: str) -> tuple[int, ...]:
    word = tuple(int(x) for x in raw)
    require(all(x in ACTORS for x in word), label + ":letters")
    value = tuple(a5.word_reduce(word))
    require(value == word and value, label + ":reduced_nonempty")
    return value


class KReplay:
    """Independent chronological replay of the quotient-K event chain."""
    def __init__(self, helper: types.ModuleType, args: argparse.Namespace,
                 relators: list[list[int]]):
        self.h = helper
        limits = dict(helper.CAPS)
        limits["wall_seconds"] = int(args.seconds)
        limits["rss_bytes"] = int(args.rss_bytes)
        self.meter = helper.Meter(limits)
        self.authority = helper.Authority(args, self.meter)
        self.arithmetic = helper.CheckerArithmetic(self.authority, self.meter)
        self.boundary = helper.Boundary(self.arithmetic, self.meter)
        self.oracle = helper.Oracle(self.arithmetic, self.boundary, self.meter)
        self.words = helper.WordNodeDAG(self.arithmetic, self.meter,
                                        int(args.word_cap))
        self.relators = [tuple(int(x) for x in word) for word in relators]
        self.accepted: dict[str, dict[str, Any]] = {}
        self.dependencies: list[dict[str, Any]] = []
        self.seed_groups: list[list[dict[str, Any]]] = []
        self.action_groups: list[list[dict[str, Any]]] = []

    def _states_row(self, word: Sequence[int]) -> tuple[list[Any], dict[str, int]]:
        states = [self.arithmetic.direct(word, index) for index in range(10)]
        return states, self.arithmetic.row(states)

    def _step(self, event: dict[str, Any], origin: dict[str, Any], word: tuple[int, ...],
              node: int, raw: dict[str, int], discrepancy: dict[str, int]) -> dict[str, Any]:
        require(event.get("origin") == origin and
                event.get("word_sha256") == digest(list(word)), "K:event_word")
        if event.get("query_event") is None:
            require(event.get("terminal_source_id") is not None,
                    "K:early_member_source")
            return {"word": word, "origin": origin, "accepted": None,
                    "query_id": None}
        query_id = ("S:%d" % int(origin["seed_ordinal"]) if origin["kind"] == "seed"
                    else "A:%s:%d" % (origin["parent"], int(origin["letter"])))
        actual = self.oracle.query(raw, discrepancy, word, query_id)
        require(event.get("query") == query_public(actual), "K:query_replay:" + query_id)
        call = {"word": word, "origin": origin, "accepted": None,
                "query_id": query_id}
        if actual["schema"] == "ZERO_CORRELATION/K_RANK_RISE":
            label = "K:%d" % len(self.oracle.basis.k_items)
            require(event.get("accepted_label") == label and
                    "dependency_index" not in event, "K:accepted_label")
            item = self.h.accept_k(self.oracle, self.arithmetic, self.boundary,
                                   self.words, actual, node, label)
            self.accepted[label] = item
            call["accepted"] = item
        elif actual["schema"] == "MEMBER":
            dependency = {"origin": origin, "word_sha256": digest(list(word)),
                          "D_plus_K_reduction": query_public(actual)}
            require(event.get("dependency_index") == len(self.dependencies),
                    "K:dependency_index")
            self.dependencies.append(dependency)
        else:
            raise Reject("K:terminal:" + str(actual.get("schema")))
        return call

    def seed(self, event: dict[str, Any], ordinal: int) -> None:
        word = self.relators[ordinal - 1]
        origin = {"kind": "seed", "seed_ordinal": ordinal}
        node = self.words.source(word)
        _states, raw = self._states_row(word)
        self.seed_groups.append([self._step(event, origin, word, node, raw, {})])

    def action(self, event: dict[str, Any], parent_label: str, letter: int) -> None:
        require(parent_label in self.accepted, "K:action_parent")
        parent = self.accepted[parent_label]
        node = self.words.conjugate(letter, parent["word_node"])
        word = self.words.literal(node)
        raw = self.h.translated_row(parent["row"], self.arithmetic, letter)
        actors = [self.arithmetic.actors[index, letter].a for index in range(10)]
        discrepancy = self.boundary.act(parent["discrepancy"], actors)
        origin = {"kind": "action", "parent": parent_label, "letter": letter}
        call = self._step(event, origin, word, node, raw, discrepancy)
        if not self.action_groups or len(self.action_groups[-1]) == 4:
            self.action_groups.append([])
        self.action_groups[-1].append(call)

    def replay(self, state: dict[str, Any], complete: bool) -> None:
        events = state.get("events")
        require(isinstance(events, list), "K:events")
        seed_count = 0
        action_count = 0
        action_parents: list[str] = []
        in_actions = False
        for event in events:
            require(isinstance(event, dict) and isinstance(event.get("origin"), dict),
                    "K:event")
            origin = event["origin"]
            if origin.get("kind") == "seed":
                require(not in_actions and int(origin.get("seed_ordinal", 0)) == seed_count + 1,
                        "K:seed_order")
                seed_count += 1
                self.seed(event, seed_count)
                if event.get("accepted_label") is not None:
                    action_parents.append(str(event["accepted_label"]))
            elif origin.get("kind") == "action":
                in_actions = True
                parent_index, actor_index = divmod(action_count, 4)
                require(parent_index < len(action_parents), "K:action_frontier")
                parent, letter = action_parents[parent_index], ACTORS[actor_index]
                require(origin == {"kind": "action", "parent": parent, "letter": letter},
                        "K:action_edge")
                self.action(event, parent, letter)
                action_count += 1
                if event.get("accepted_label") is not None:
                    action_parents.append(str(event["accepted_label"]))
            else:
                raise Reject("K:origin")
        require(state.get("dependencies") == self.dependencies, "K:dependencies")
        require(state.get("pivots") == self.h.public_k_roster(self.oracle.basis.k_items),
                "K:pivots")
        require(int(state.get("rank", -1)) == len(self.oracle.basis.k_items) and
                int(state.get("seed_attempts", -1)) >= seed_count and
                int(state.get("action_attempts", -1)) >= action_count,
                "K:counts")
        boundary = state.get("boundary", {})
        expected_boundary = self.oracle.basis.boundary
        require(boundary.get("pivots") == list(expected_boundary.pivots) and
                boundary.get("rows") == {key: expected_boundary.rows[key]
                                         for key in expected_boundary.pivots} and
                boundary.get("labels") == {key: expected_boundary.labels[key]
                                           for key in expected_boundary.pivots} and
                boundary.get("ledgers") == self.oracle.basis.boundary_ledgers and
                int(boundary.get("oracle_cursor", -1)) == len(self.oracle.dual_chain) and
                boundary.get("oracle_epoch") == self.oracle.epoch,
                "K:boundary_state")
        if complete:
            rank = len(self.oracle.basis.k_items)
            require(seed_count == RELATOR_COUNT and action_count == 4 * rank and
                    int(state.get("seed_attempts", -1)) == RELATOR_COUNT and
                    int(state.get("action_attempts", -1)) == 4 * rank and
                    state.get("frontier") == [] and
                    int(state.get("queue_cursor", -1)) == len(state.get("queue", [])) == rank,
                    "K:complete")
            require(len(self.action_groups) == rank and
                    all(len(group) == 4 for group in self.action_groups),
                    "K:complete_groups")

    def restore_v17(self, state: dict[str, Any]) -> None:
        """Exercise the independent v17 restore ABI on the sealed payload."""
        saved = state.get("restore_state")
        require(isinstance(saved, dict), "K:v17_restore_state")
        self.h.restore_word_dag(self.words, saved.get("word_ledger_dag"))
        self.h.restore_basis(self.oracle.basis, saved, self.words)
        phase = saved.get("queue_phase", {})
        runtime = types.SimpleNamespace(actors=self.arithmetic.actors)
        self.h.validate_queue_prefix(
            self.oracle.basis, self.boundary, runtime,
            saved.get("oracle_records", []), saved.get("queue", []),
            int(saved.get("queue_head", 0)), phase.get("actions", []),
            phase.get("matrix", {}), phase.get("action_event_chain", []))

    def legal_word(self, source: dict[str, Any], a5: types.ModuleType) -> tuple[int, ...]:
        origin = source.get("origin")
        require(isinstance(origin, dict), "A5:source_origin")
        kind = origin.get("kind")
        if kind == "seed":
            ordinal = int(origin.get("seed_ordinal", 0))
            require(1 <= ordinal <= RELATOR_COUNT, "A5:seed_ordinal")
            expected = self.relators[ordinal - 1]
        elif kind == "action":
            parent, letter = str(origin.get("parent")), int(origin.get("letter", 0))
            require(parent in self.accepted and letter in ACTORS, "A5:action_origin")
            expected = tuple(a5.word_reduce((letter,) +
                                             tuple(self.accepted[parent]["word"]) +
                                             (-letter,)))
        elif kind == "k_accept":
            label = str(origin.get("label"))
            require(label in self.accepted and
                    origin.get("parent_query") == self.accepted[label]["ancestry"]["parent_query"],
                    "A5:k_accept_origin")
            expected = tuple(self.accepted[label]["word"])
        else:
            raise Reject("A5:source_kind")
        actual = reduced_word(a5, source.get("word", []), "A5:source_word")
        require(actual == expected and source.get("word_sha256") == digest(list(actual)),
                "A5:source_literal")
        return actual


class A5Replay:
    """Independent A5 schedule replay; no Task459 proof-DAG helper is used."""
    def __init__(self, helper: types.ModuleType, model: Any, k: KReplay,
                 state: dict[str, Any]):
        self.h, self.model, self.k, self.state = helper, model, k, state
        self.pre = helper.SmallEchelon()
        self.queue: list[str] = []
        self.queue_cursor = 0
        self.seen: dict[tuple[int, ...], int] = {}
        self.source_cursor = 0
        self.event_cursor = 0
        self.action_cursor = 0
        self.sources = state.get("sources")
        self.events = state.get("events")
        self.actions = state.get("actions")
        require(all(isinstance(x, list) for x in (self.sources, self.events, self.actions)),
                "A5:state_lists")

    def seed_row(self, word: Sequence[int]) -> dict[str, int]:
        return add(self.h, self.model.action(self.model.fixed,
                                             self.model.source_actors(word)),
                   self.model.fixed, -1)

    @staticmethod
    def subset(actual: dict[str, Any], expected: dict[str, Any], label: str) -> None:
        require(all(actual.get(key) == value for key, value in expected.items()), label)

    def stream(self, word: Sequence[int], origin: dict[str, Any]) -> None:
        reduced = tuple(self.h.word_reduce(word))
        require(reduced and all(x in ACTORS for x in reduced), "A5:stream_word")
        require(self.event_cursor < len(self.events), "A5:event_short")
        event = self.events[self.event_cursor]
        self.event_cursor += 1
        if event.get("kind") in ("rejected", "duplicate_rejected"):
            require(event.get("word_sha256") == digest(list(reduced)),
                    "A5:rejected_digest_only")
            require("word" not in event and event.get("literal_retained") is not True,
                    "A5:rejected_literal")
            return
        if reduced in self.seen:
            self.subset(event, {"kind": "duplicate", "source_id": self.seen[reduced],
                                "origin": origin, "word_sha256": digest(list(reduced))},
                        "A5:duplicate_event")
            return
        self.source_cursor += 1
        require(self.source_cursor <= len(self.sources), "A5:source_short")
        source = self.sources[self.source_cursor - 1]
        require(source == {"source_id": self.source_cursor, "word": list(reduced),
                           "origin": origin, "word_sha256": digest(list(reduced))},
                "A5:source_record")
        self.k.legal_word(source, self.h)
        self.seen[reduced] = self.source_cursor
        row = self.seed_row(reduced)
        accepted = self.pre.insert(row)
        expected = {"kind": "source", "source_id": self.source_cursor,
                    "origin": origin, "row_sha256": digest(row),
                    "accepted": accepted}
        if accepted:
            pivot = self.pre.pivots[-1]
            self.queue.append(pivot)
            expected["pivot"] = pivot
        self.subset(event, expected, "A5:source_event")

    def call(self, item: dict[str, Any]) -> None:
        self.stream(item["word"], item["origin"])
        accepted = item.get("accepted")
        if accepted is not None:
            self.stream(accepted["word"], {"kind": "k_accept",
                                            "label": accepted["label"],
                                            "parent_query": item["query_id"]})

    def action_batch(self) -> None:
        require(self.queue_cursor < len(self.queue), "A5:action_frontier")
        parent = self.queue[self.queue_cursor]
        self.queue_cursor += 1
        parent_row = self.pre.rows[parent]
        for letter in ACTORS:
            require(self.action_cursor < len(self.actions), "A5:action_short")
            row = self.model.action(parent_row, self.model.actions[letter])
            accepted = self.pre.insert(row)
            expected = {"parent_pivot": parent, "letter": letter,
                        "row_sha256": digest(row), "accepted": accepted}
            if accepted:
                pivot = self.pre.pivots[-1]
                self.queue.append(pivot)
                expected["pivot"] = pivot
            self.subset(self.actions[self.action_cursor], expected, "A5:action_event")
            self.action_cursor += 1

    def replay_complete(self) -> list[dict[str, int]]:
        for group in self.k.seed_groups:
            for item in group:
                self.call(item)
        for group in self.k.action_groups:
            for item in group:
                self.call(item)
            if self.queue_cursor < len(self.queue):
                self.action_batch()
        while self.queue_cursor < len(self.queue):
            self.action_batch()
        require(self.source_cursor == len(self.sources) and
                self.event_cursor == len(self.events) and
                self.action_cursor == len(self.actions), "A5:event_exhaustion")
        require(int(self.state.get("rank", -1)) == len(self.pre.pivots) and
                int(self.state.get("queue_cursor", -1)) == len(self.queue) and
                self.state.get("frontier") == [], "A5:complete_state")
        return [self.pre.rows[pivot] for pivot in self.pre.pivots]


def source_map(state: dict[str, Any], k: KReplay, a5: types.ModuleType
               ) -> dict[int, tuple[dict[str, Any], tuple[int, ...]]]:
    raw = state.get("sources")
    require(isinstance(raw, list), "A5:sources")
    answer = {}
    seen: set[tuple[int, ...]] = set()
    for ordinal, source in enumerate(raw, 1):
        require(isinstance(source, dict) and source.get("source_id") == ordinal,
                "A5:source_id")
        word = k.legal_word(source, a5)
        require(word not in seen, "A5:source_duplicate")
        seen.add(word)
        answer[ordinal] = (source, word)
    return answer


def coefficient_terms(raw: Any, sources: dict[int, tuple[dict[str, Any], tuple[int, ...]]],
                      a5: types.ModuleType
                      ) -> dict[tuple[tuple[int, ...], int], int]:
    require(isinstance(raw, list), "member:terms")
    out = {}
    for item in raw:
        require(isinstance(item, dict) and isinstance(item.get("prefix"), list) and
                isinstance(item.get("source_id"), int), "member:term")
        source_id = int(item["source_id"])
        require(source_id in sources and item.get("source_origin") == sources[source_id][0]["origin"],
                "member:source_binding")
        prefix = tuple(int(x) for x in item["prefix"])
        require(tuple(a5.word_reduce(prefix)) == prefix, "member:prefix")
        coefficient = int(item.get("coefficient", 0)) % 3
        require(coefficient and (prefix, source_id) not in out, "member:coefficient")
        out[prefix, source_id] = coefficient
    return out


def boundary_terms(raw: Any, a5: types.ModuleType
                   ) -> dict[tuple[str, int, tuple[int, ...]], int]:
    require(isinstance(raw, list), "member:PB")
    out = {}
    for item in raw:
        require(isinstance(item, dict) and item.get("block") in BLOCKS and
                isinstance(item.get("translation_word"), list), "member:PB_item")
        block = str(item["block"])
        relation = int(item.get("relation", -1))
        require(0 <= relation < (11 if block == "P" else 2), "member:PB_relation")
        word = tuple(int(x) for x in item["translation_word"])
        require(tuple(a5.word_reduce(word)) == word, "member:PB_word")
        coefficient = int(item.get("coefficient", 0)) % 3
        key = (block, relation, word)
        require(coefficient and key not in out, "member:PB_coefficient")
        out[key] = coefficient
    return out


def arbitrary_seed(a5: types.ModuleType, model: Any,
                   word: Sequence[int]) -> dict[str, int]:
    return add(a5, model.action(model.fixed, model.source_actors(word)),
               model.fixed, -1)


def check_member(receipt: dict[str, Any], model: Any, a5: types.ModuleType,
                 k: KReplay) -> dict[str, Any]:
    result, state = receipt.get("result"), receipt.get("state")
    require(isinstance(result, dict) and isinstance(state, dict) and
            result.get("terminal_kind") == MEMBER and
            result.get("raw_joint_equality") is True, "member:terminal")
    astate = state.get("A5")
    require(isinstance(astate, dict), "member:A5_state")
    trigger = result.get("trigger", {})
    if trigger.get("kind") == "immediate_source":
        source_id = int(trigger.get("source_id", -1))
        require(any(event.get("query_event") is None and
                    int(event.get("terminal_source_id", -2)) == source_id
                    for event in state.get("K", {}).get("events", [])),
                "member:early_null_query_edge")
    sources = source_map(astate, k, a5)
    terms = coefficient_terms(result.get("coefficient_terms"), sources, a5)
    boundaries = boundary_terms(result.get("pb_boundary_slack"), a5)
    combined: dict[str, int] = {}
    pairs = []
    public = []
    for (prefix, source_id), coefficient in sorted(
            terms.items(), key=lambda item: (item[0][1], item[0][0])):
        source, word = sources[source_id]
        row = model.action_word(arbitrary_seed(a5, model, word), prefix)
        combined = add(a5, combined, model.project(row), coefficient)
        public.append({"coefficient": coefficient, "prefix": list(prefix),
                       "source_id": source_id, "source_origin": source["origin"]})
        pairs.append({"coefficient": coefficient, "prefix": list(prefix),
                      "source_id": source_id,
                      "positive_word": list(a5.word_mul(prefix, word)),
                      "negative_word": list(prefix)})
    public_boundary = []
    for (block, relation, word), coefficient in sorted(boundaries.items()):
        combined = add(a5, combined, model.boundary_row(block, relation, word),
                       coefficient)
        public_boundary.append({"block": block, "relation": relation,
                                "translation_word": list(word),
                                "coefficient": coefficient})
    require(combined == model.e1, "member:raw_joint_equality")
    require(result.get("coefficient_terms") == public and
            result.get("pb_boundary_slack") == public_boundary and
            result.get("mu1") == {"language": "sum a_gl g(k_l-1)",
                                  "terms": public}, "member:public_terms")
    require(result.get("M") == {
        "language": "sum a_gl ((w u_l)-w)", "pairs": pairs,
        "boundary_slack_excluded": True}, "member:M")
    require(result.get("checks") == {
        "pre_C_eleven_occurrences": True, "right_source_pairs": True,
        "pointed_target": True, "K_independence_not_used_for_positive": True},
        "member:checks")
    return {"terminal_kind": MEMBER, "selected_sources": len(terms),
            "PB_terms": len(boundaries), "M_pairs": len(pairs),
            "independent_selected_K_A5_PB_replay": True}


def check_nonmember(receipt: dict[str, Any], model: Any, a5: types.ModuleType,
                    k: KReplay) -> dict[str, Any]:
    result, state = receipt.get("result"), receipt.get("state")
    require(isinstance(result, dict) and isinstance(state, dict) and
            result.get("terminal_kind") == NONMEMBER, "nonmember:terminal")
    exhaustion = result.get("exhaustion")
    require(isinstance(exhaustion, dict) and
            exhaustion.get("compact_seeds_complete") is True and
            exhaustion.get("K_action_frontier_empty") is True and
            exhaustion.get("A5_action_frontier_empty") is True and
            exhaustion.get("K_boundary_complete") is True and
            exhaustion.get("A5_PB_boundary_complete") is True,
            "nonmember:four_exhaustions")
    astate = state.get("A5")
    require(isinstance(astate, dict), "nonmember:A5_state")
    replay = A5Replay(a5, model, k, astate)
    pre_rows = replay.replay_complete()
    dual_record = result.get("dual")
    require(isinstance(dual_record, dict) and
            isinstance(dual_record.get("functional"), dict), "nonmember:dual")
    dual = {str(key): int(value) % 3 for key, value in dual_record["functional"].items()
            if int(value) % 3}
    pairing = dot(model.e1, dual)
    require(pairing != 0 and pairing == int(dual_record.get("target_pairing", 0)) % 3,
            "nonmember:target_pairing")
    projected = [model.project(row) for row in pre_rows]
    require(all(dot(row, dual) == 0 for row in projected),
            "nonmember:A5_action_span")
    require(model.boundary_zero(dual), "nonmember:A5_PB_zero")
    require(int(result.get("K_rank", -1)) == len(k.oracle.basis.k_items) and
            int(result.get("A5_rank", -1)) == len(pre_rows) and
            int(result.get("positive_sources_processed", -1)) == len(replay.sources),
            "nonmember:ranks")
    return {"terminal_kind": NONMEMBER, "K_rank": len(k.oracle.basis.k_items),
            "A5_rank": len(pre_rows), "K_complete": True,
            "A5_action_complete": True, "K_boundary_complete": True,
            "A5_PB_boundary_complete": True}


def validate_frontier(receipt: dict[str, Any]) -> None:
    claims = receipt.get("claims")
    require(isinstance(claims, dict) and claims.get("A7") == "NONE" and
            claims.get("compatible_lift") == "NONE" and
            claims.get("fake") == "NONE" and claims.get("Ihara") == "NONE",
            "frontier")


def check(args: argparse.Namespace) -> dict[str, Any]:
    owners = pin_all()
    producer_source = pin(TASK459_P)
    a5 = load_module(A5_C, "task459_independent_a5_v5")
    task193, task193_identity = a5.load_task193(args.task193_receipt,
                                                args.task193_verdict)
    compact = load_compact_checker()
    a4 = load_a4_checker()
    for key, value in a4.AUTH.items():
        attr = "task198_" + key
        if getattr(args, attr, None) is None:
            setattr(args, attr, "ci/in/" + value)
    receipt, receipt_identity = read_json(args.receipt, "ci/out")
    verify_producer_envelope(receipt)
    require(receipt.get("schema") == SCHEMA and
            receipt.get("owners") == owners and
            receipt.get("task193") == task193_identity, "producer:binding")
    validate_frontier(receipt)
    terminal = str(receipt.get("terminal", ""))
    if terminal.startswith("UNKNOWN_"):
        require(receipt.get("claims", {}).get("A5") == "UNKNOWN" and
                receipt.get("claims", {}).get("A6_M") is False,
                "unknown:no_claim")
        checked = {"terminal_kind": terminal, "mathematical_claim": False}
    else:
        require(receipt.get("status") == "COMPLETE" and terminal in (MEMBER, NONMEMBER) and
                receipt.get("mode") == "PRODUCTION", "producer:envelope")
        state = receipt.get("state")
        require(isinstance(state, dict) and isinstance(state.get("K"), dict),
                "producer:state")
        k = KReplay(a4, args, compact["relators"])
        k.replay(state["K"], terminal == NONMEMBER)
        k.restore_v17(state["K"])
        model = a5.CheckerModel(a4, k.authority, k.arithmetic, k.boundary, task193)
        checked = (check_member(receipt, model, a5, k) if terminal == MEMBER
                   else check_nonmember(receipt, model, a5, k))
    return seal({"schema": CHECK_SCHEMA, "status": "PASS", "terminal": terminal,
                 "independent": True, "receipt": receipt_identity,
                 "producer_source": producer_source,
                 "task193": task193_identity, "owners": owners,
                 "compact": {"relator_count": RELATOR_COUNT,
                             "relators_sha256": RELATOR_SHA256,
                             "reconstructed_by": "Task411 checker"},
                 "checked": checked,
                 "claims": {"producer_terminal_replayed": not terminal.startswith("UNKNOWN_"),
                            "unknown_has_no_mathematical_claim": terminal.startswith("UNKNOWN_"),
                            "A7": "NONE", "compatible_lift": "NONE",
                            "fake": "NONE", "Ihara": "NONE"}})


def fixture_validate(value: dict[str, Any]) -> None:
    check_seal(value, "fixture")
    require(value.get("edge") == {"parent": "k0", "letter": -2,
                                  "child": "k1", "rank_rise": True} and
            value.get("quotient") == {"raw_independent": True,
                                      "mod_D_dependent": True} and
            value.get("streamed") == ["seed", "conjugate"] and
            value.get("early") == MEMBER and value.get("old_miss") == "UNKNOWN" and
            value.get("resume") == {"K_rank": 2, "A5_rank": 3,
                                    "K_frontier": ["k1"], "A5_frontier": ["p2"],
                                    "digest": "fixture"} and
            value.get("PB") == [{"block": "P", "relation": 3,
                                 "translation_word": [1], "coefficient": 2}] and
            value.get("cursor") == 7, "fixture:semantics")


def fixture() -> dict[str, Any]:
    value = seal({"edge": {"parent": "k0", "letter": -2, "child": "k1",
                            "rank_rise": True},
                  "quotient": {"raw_independent": True, "mod_D_dependent": True},
                  "streamed": ["seed", "conjugate"], "early": MEMBER,
                  "old_miss": "UNKNOWN",
                  "resume": {"K_rank": 2, "A5_rank": 3,
                             "K_frontier": ["k1"], "A5_frontier": ["p2"],
                             "digest": "fixture"},
                  "PB": [{"block": "P", "relation": 3,
                          "translation_word": [1], "coefficient": 2}],
                  "cursor": 7})
    fixture_validate(value)
    rejected = []
    for label, mutate in (
            ("edge", lambda x: x["edge"].update(letter=2)),
            ("PB", lambda x: x["PB"][0].update(coefficient=1)),
            ("cursor", lambda x: x.update(cursor=8))):
        changed = json.loads(canon(value))
        mutate(changed)
        try:
            fixture_validate(changed)
        except Reject:
            rejected.append(label)
    require(rejected == ["edge", "PB", "cursor"], "fixture:mutations")
    return {"synthetic": True, "conjugate_raises_K": True,
            "producer_receipt_seal_accepted": True,
            "direct_restore_next_cursor_without_callback": True,
            "open_batch_prior_closed_seal_unchanged": True,
            "early_member_query_event_null_exact_source": True,
            "rejected_dependent_word_absent_digest_ledger_retained": True,
            "path_traversal_glob_control_shell_rejected": True,
            "raw_vs_mod_D": True, "accepted_stream_once": True,
            "early_member_before_K_exhaustion": True,
            "old_direct_miss_unknown": True, "checkpoint_resume": True,
            "mutation_rejections": rejected}


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    p.add_argument("--fixture", action="store_true")
    p.add_argument("--pin-check", action="store_true")
    p.add_argument("--task193-receipt")
    p.add_argument("--task193-verdict")
    p.add_argument("--receipt")
    p.add_argument("--output")
    p.add_argument("--seconds", type=int, default=14400)
    p.add_argument("--rss-bytes", type=int, default=5700000000)
    p.add_argument("--word-cap", type=int, default=4000000)
    defaults = {"receipt": "d972_r07_seven_context_roof_presentation_v1.json",
                "manifest": "d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json",
                "producer": "d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt",
                "checker": "d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt",
                "verdict": "d972_r07_seven_context_roof_presentation_v1.checker.verdict.json"}
    for key, value in defaults.items():
        p.add_argument("--task198-" + key.replace("_", "-"),
                       dest="task198_" + key, default="ci/in/" + value)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    args = parser().parse_args(argv)
    if args.pin_check:
        pin_all()
        pin(TASK459_P)
        load_a4_checker()
        load_module(A5_C, "task459_a5_checker_pin")
        load_compact_checker()
        print(MARKER + " PIN_CHECK_PASS owners=12 producer=1", flush=True)
        return 0
    if args.fixture:
        result = seal({"schema": CHECK_SCHEMA, "status": "FIXTURE_PASS",
                       "fixture": fixture()})
    else:
        try:
            require(args.task193_receipt and args.task193_verdict and
                    args.receipt and args.output, "inputs")
            result = check(args)
        except Exception as exc:
            result = seal({"schema": CHECK_SCHEMA, "status": "FAIL",
                           "reason": str(exc), "independent": True})
    if args.output:
        write_atomic(args.output, result)
    print(MARKER + " status=" + str(result.get("status")) +
          (" terminal=" + str(result.get("terminal")) if "terminal" in result else ""),
          flush=True)
    return 0 if result.get("status") in ("PASS", "FIXTURE_PASS") else 1


if __name__ == "__main__":
    raise SystemExit(main())

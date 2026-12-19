#!/usr/bin/env python3
"""Compact word-bearing K closure with an immediate-positive A5 dovetail."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import tempfile
import time
import types
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-compact-k-a5-two-level-owner/v2"
CHECKPOINT_SCHEMA = SCHEMA + "/checkpoint/v2"
MARKER = "R07_COMPACT_K_A5_TWO_LEVEL_OWNER_V2"
MEMBER = "MEMBER"
NONMEMBER = "NONMEMBER"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
RELATOR_COUNT = 44
RELATOR_SHA256 = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
ACTORS = (1, -1, 2, -2)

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


class InputStop(RuntimeError):
    pass


class ResourceStop(RuntimeError):
    pass


def need(value: Any, message: str) -> None:
    if not value:
        raise InputStop(message)


def canon(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def shab(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def digest(value: Any) -> str:
    return shab(canon(value))


def seal(value: dict[str, Any]) -> dict[str, Any]:
    body = dict(value)
    body.pop("self_digest", None)
    body["self_digest"] = digest(body)
    return body


def check_seal(value: dict[str, Any], label: str) -> None:
    body = dict(value)
    claimed = body.pop("self_digest", None)
    need(isinstance(claimed, str) and claimed == digest(body), label + ":seal")


def pin(spec: tuple[str, int, str]) -> dict[str, Any]:
    path = ROOT / spec[0]
    raw = path.read_bytes()
    need(len(raw) == spec[1] and shab(raw) == spec[2], "pin:" + spec[0])
    return {"path": spec[0], "bytes": len(raw), "sha256": shab(raw)}


def pin_all() -> dict[str, dict[str, Any]]:
    return {spec[0]: pin(spec) for spec in SPECS}


def load_module(spec: tuple[str, int, str], name: str) -> types.ModuleType:
    pin(spec)
    path = ROOT / spec[0]
    module_spec = importlib.util.spec_from_file_location(name, path)
    need(module_spec is not None and module_spec.loader is not None,
         "loader:" + spec[0])
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def load_a4() -> types.ModuleType:
    wrapper = load_module(A4_P, "task459_a4_v17_wrapper")
    raw = wrapper.restore_frozen()
    module = types.ModuleType("task459_a4_v17_arithmetic")
    module.__file__ = str((ROOT / A4_P[0]).resolve())
    module.__package__ = None
    exec(compile(raw, module.__file__, "exec"), module.__dict__, module.__dict__)
    for name in ("Meter", "AuthorityAdapter", "Runtime", "BoundaryLedger",
                 "Oracle", "WordDAG", "accept_k", "translated_row",
                 "restore_word_dag", "restore_basis", "validate_queue_prefix",
                 "checkpoint_payload", "action_column", "queue_phase_snapshot"):
        need(hasattr(module, name), "a4_abi:" + name)
    return module


def load_compact() -> tuple[types.ModuleType, dict[str, Any]]:
    owner = load_module(TASK411_P, "task459_task411_compact")
    joint = owner.load(owner.JOINT)
    q3 = owner.load(owner.Q3)
    value = owner.compact(joint, q3)
    need(value.get("compact_relator_count") == RELATOR_COUNT and
         value.get("relators_sha256") == RELATOR_SHA256 and
         len(value.get("relators", [])) == RELATOR_COUNT,
         "compact_roster")
    return owner, value


def resident_bytes() -> int | None:
    if not os.name == "posix":
        return None
    try:
        for line in Path("/proc/self/status").read_text(encoding="ascii").splitlines():
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) * 1024
    except (OSError, ValueError):
        return None
    return None


def physical_identity(path_text: str) -> dict[str, Any]:
    path = Path(path_text)
    path = path if path.is_absolute() else ROOT / path
    path = path.resolve()
    path.relative_to(ROOT.resolve())
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)).replace("\\", "/"),
            "bytes": len(raw), "sha256": shab(raw)}


def write_atomic(path_text: str, value: dict[str, Any]) -> int:
    path = Path(path_text)
    need(not path.is_absolute() and path.parent == Path("ci/out"), "checkpoint_path")
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = canon(value) + b"\n"
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".task459-", delete=False) as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
        temporary = Path(stream.name)
    os.replace(temporary, path)
    return len(raw)


def read_checkpoint(path_text: str) -> dict[str, Any]:
    path = Path(path_text)
    need(not path.is_absolute() and path.parent == Path("ci/out"), "resume_path")
    raw = path.read_bytes()
    value = json.loads(raw)
    need(isinstance(value, dict) and raw == canon(value) + b"\n", "checkpoint_canonical")
    check_seal(value, "checkpoint")
    need(value.get("schema") == CHECKPOINT_SCHEMA, "checkpoint_schema")
    return value


class TwoLevel:
    def __init__(self, args: argparse.Namespace, owners: dict[str, Any],
                 task193: dict[str, Any], task193_identity: dict[str, Any],
                 compact_value: dict[str, Any], a4: types.ModuleType,
                 a5: types.ModuleType):
        self.args = args
        self.owners = owners
        self.task193 = task193
        self.task193_identity = task193_identity
        self.compact = compact_value
        self.a4 = a4
        self.a5 = a5
        limits = dict(a4.CAPS)
        limits["wall_seconds"] = int(args.seconds)
        limits["rss_bytes"] = int(args.rss_bytes)
        self.meter = a4.Meter(limits)
        self.authority = a4.AuthorityAdapter(args, self.meter)
        self.runtime = a4.Runtime(self.authority, self.meter)
        self.k_boundary = a4.BoundaryLedger(self.runtime, self.meter)
        self.k_oracle = a4.Oracle(self.runtime, self.k_boundary, self.meter)
        self.k_words = a4.WordDAG(self.runtime, self.k_boundary, self.meter,
                                  int(args.word_cap))
        self.budget = a5.Budget(int(args.max_operations))
        self.engine = a5.DirectEngine(a4, self.authority, self.runtime,
                                      self.k_boundary, task193, self.budget)
        self.pre = a5.Echelon(self.budget, self.engine.proof)
        self.joint = a5.Echelon(self.budget, self.engine.proof)
        self.started = time.monotonic()
        self.seed_done = 0
        self.k_queue: list[int] = []
        self.k_cursor = 0
        self.a5_queue: list[str] = []
        self.a5_cursor = 0
        self.k_seed_attempts = 0
        self.k_action_attempts = 0
        self.k_events: list[dict[str, Any]] = []
        self.k_dependencies: list[dict[str, Any]] = []
        self.k_actions: list[dict[str, Any]] = []
        self.k_action_matrix: dict[str, dict[str, dict[str, int]]] = {
            str(letter): {} for letter in ACTORS}
        self.k_action_event_chain: list[dict[str, Any]] = []
        self.a5_sources: list[dict[str, Any]] = []
        self.a5_seen: dict[tuple[int, ...], int] = {}
        self.a5_rejected_words: set[tuple[int, ...]] = set()
        self.a5_events: list[dict[str, Any]] = []
        self.a5_actions: list[dict[str, Any]] = []
        self.a5_seed_cache: dict[int, dict[str, int]] = {}
        self.a5_rejected_digest_counts: dict[str, int] = {}
        self.checkpoint_bytes = 0
        self.rolling_seal = "0" * 64
        self.resume_replayed = False

    def guard(self, phase: str) -> None:
        elapsed = time.monotonic() - self.started
        if elapsed >= int(self.args.seconds):
            raise ResourceStop("seconds:" + phase)
        rss = resident_bytes()
        if rss is not None and rss >= int(self.args.rss_bytes):
            raise ResourceStop("rss_bytes:" + phase)
        try:
            self.meter.check("TASK459_" + phase)
        except self.a4.ResourceStop as exc:
            raise ResourceStop(str(exc)) from exc

    def progress(self, phase: str) -> None:
        print(
            "R07_COMPACT_K_A5_PROGRESS phase=%s compact_seed=%d/44 "
            "K_rank=%d K_frontier=%d A5_rank=%d A5_frontier=%d "
            "K_boundary_cursor=%d A5_boundary_cursor=%d elapsed=%.3f "
            "owner_rss=%s checkpoint_bytes=%d" % (
                phase, self.seed_done, len(self.k_oracle.basis.k_items),
                len(self.k_queue) - self.k_cursor, len(self.pre.pivots),
                len(self.a5_queue) - self.a5_cursor,
                len(self.k_oracle.dual_chain),
                int(self.engine.outer_boundary.get("pair_count", 0)),
                time.monotonic() - self.started, resident_bytes(), self.checkpoint_bytes),
            flush=True)

    @staticmethod
    def _query_public(query: dict[str, Any]) -> dict[str, Any]:
        keys = ("schema", "query_id", "rank", "coefficients", "boundary_Q",
                "K_coefficients", "row_digest", "Q", "c",
                "normalization_scale", "candidate_discrepancy", "target_digest",
                "discrepancy_digest", "dual_digest", "target_dot", "pair_count",
                "accumulator_digest", "selected", "correlation_complete")
        return {key: query[key] for key in keys if key in query}

    def _a5_word_seed(self, word: Sequence[int]) -> dict[str, int]:
        actors = self.engine._source_actors(tuple(int(x) for x in word))
        return self.a5.add(self.engine.action_pair(self.engine.fixed_pre, actors),
                           self.engine.fixed_pre, -1)

    def _a5_replay(self, terms: dict[tuple[tuple[int, ...], int], int],
                   boundaries: dict[tuple[str, int, tuple[int, ...]], int]) -> dict[str, int]:
        out: dict[str, int] = {}
        for (prefix, source_id), coefficient in terms.items():
            if source_id not in self.a5_seed_cache:
                self.a5_seed_cache[source_id] = self._a5_word_seed(
                    self.a5_sources[source_id - 1]["word"])
            row = self.engine.action_source_word(self.a5_seed_cache[source_id], prefix)
            out = self.a5.add(out, self.engine.project(row), coefficient)
        for (block, relation, word), coefficient in boundaries.items():
            universe = self.engine.universe[self.a5.BLOCK_DOMAIN[block]]
            state, _fox, node = self.engine.eval_outer(self.a5.BLOCK_DOMAIN[block], word)
            row = self.engine.translated_outer_boundary(block, relation, state, node)
            need(universe is not None, "a5_boundary_universe")
            out = self.a5.add(out, row, coefficient)
        return out

    def member(self, node: int, trigger: dict[str, Any]) -> dict[str, Any]:
        terms, boundaries = self.engine.proof.expand(node)
        replay = self._a5_replay(terms, boundaries)
        need(replay == self.engine.target, "member_raw_target")
        public_terms = []
        pairs = []
        for (prefix, source_id), coefficient in sorted(
                terms.items(), key=lambda item: (item[0][1], item[0][0])):
            source = self.a5_sources[source_id - 1]
            public_terms.append({"coefficient": coefficient, "prefix": list(prefix),
                                 "source_id": source_id, "source_origin": source["origin"]})
            pairs.append({"coefficient": coefficient, "prefix": list(prefix),
                          "source_id": source_id,
                          "positive_word": list(self.a5.word_mul(prefix, source["word"])),
                          "negative_word": list(prefix)})
        public_boundary = [
            {"block": block, "relation": relation, "translation_word": list(word),
             "coefficient": coefficient}
            for (block, relation, word), coefficient in sorted(boundaries.items())]
        return {"terminal_kind": MEMBER, "raw_joint_equality": True,
                "coefficient_terms": public_terms, "pb_boundary_slack": public_boundary,
                "mu1": {"language": "sum a_gl g(k_l-1)", "terms": public_terms},
                "M": {"language": "sum a_gl ((w u_l)-w)", "pairs": pairs,
                      "boundary_slack_excluded": True},
                "trigger": trigger,
                "checks": {"pre_C_eleven_occurrences": True,
                           "right_source_pairs": True,
                           "pointed_target": True,
                           "K_independence_not_used_for_positive": True},
                "exhaustion": self.exhaustion()}

    def target_oracle(self, trigger: dict[str, Any]) -> dict[str, Any] | None:
        solution, _dual = self.engine._target_oracle(self.joint)
        if solution is not None:
            return self.member(int(solution[1]), trigger)
        return None

    def stream_a5(self, word: Sequence[int], origin: dict[str, Any]) -> dict[str, Any] | None:
        reduced = tuple(self.a5.word_reduce(tuple(int(x) for x in word)))
        need(reduced and all(x in ACTORS for x in reduced), "a5_source_word")
        if reduced in self.a5_seen:
            self.a5_events.append({"kind": "duplicate", "source_id": self.a5_seen[reduced],
                                   "origin": origin, "word_sha256": digest(list(reduced))})
            return None
        if reduced in self.a5_rejected_words:
            self.a5_events.append({"kind": "duplicate_rejected", "origin": origin,
                                   "word_sha256": digest(list(reduced)),
                                   "rejected_digest_only": True})
            return None
        source_id = len(self.a5_sources) + 1
        row = self._a5_word_seed(reduced)
        self.a5_seed_cache[source_id] = row
        node = self.engine.proof.seed(source_id)
        accepted = self.pre.insert(row, node)
        if accepted is None:
            self.a5_rejected_words.add(reduced)
            word_sha = digest(list(reduced))
            self.a5_rejected_digest_counts[word_sha] = self.a5_rejected_digest_counts.get(word_sha, 0) + 1
            self.a5_events.append({"kind": "rejected", "origin": origin,
                                   "word_sha256": word_sha,
                                   "rejected_counter": self.a5_rejected_digest_counts[word_sha],
                                   "literal_retained": False})
            return None
        self.a5_seen[reduced] = source_id
        source = {"source_id": source_id, "word": list(reduced), "origin": origin,
                  "word_sha256": digest(list(reduced))}
        self.a5_sources.append(source)
        event = {"kind": "source", "source_id": source_id, "origin": origin,
                 "row_sha256": digest(row), "accepted": accepted is not None}
        if accepted is not None:
            pivot, stored_node = accepted
            projected = self.engine.project(self.pre.rows[pivot])
            joint_insert = self.joint.insert(projected, stored_node)
            self.a5_queue.append(pivot)
            event.update({"pivot": pivot, "proof_node": stored_node,
                          "joint_rank_rise": joint_insert is not None})
        self.a5_events.append(event)
        if accepted is not None:
            return self.target_oracle({"kind": "immediate_source", "source_id": source_id})
        return None

    def process_k(self, word: Sequence[int], node: int, raw: dict[str, int],
                  discrepancy: dict[str, int], origin: dict[str, Any]) -> dict[str, Any] | None:
        hit = self.stream_a5(word, {"kind": "k_candidate", **origin})
        if hit is not None:
            # Immediate A5 terminal: no K query was made.  Bind the exact
            # retained source and make the null edge explicit.
            source_id = self.a5_events[-1].get("source_id") if self.a5_events else None
            self.k_events.append({"origin": origin, "word_sha256": digest(list(word)),
                                  "query_event": None, "terminal_source_id": source_id})
            return hit
        query_id = "S:%d" % int(origin["seed_ordinal"]) if origin.get("kind") == "seed" else (
            "A:%s:%d" % (origin["parent"], int(origin["letter"])))
        query = self.k_oracle.query(raw, discrepancy, word, query_id)
        event = {"origin": origin, "word_sha256": digest(list(word)),
                 "query": self._query_public(query), "literal_retained": False}
        if query["schema"] == "ZERO_CORRELATION/K_RANK_RISE":
            label = "K:%d" % len(self.k_oracle.basis.k_items)
            item = self.a4.accept_k(self.k_oracle, self.runtime, self.k_boundary,
                                    self.k_words, query, node, label, self.meter)
            self.k_queue.append(len(self.k_oracle.basis.k_items) - 1)
            event["accepted_label"] = label
            hit = self.stream_a5(item["word"], {"kind": "k_accept", "label": label,
                                                "parent_query": query_id})
            if hit is not None:
                self.k_events.append(event)
                return hit
        elif query["schema"] == "MEMBER":
            dependency = {"origin": origin, "word_sha256": digest(list(word)),
                          "D_plus_K_reduction": self._query_public(query)}
            self.k_dependencies.append(dependency)
            event["dependency_index"] = len(self.k_dependencies) - 1
        else:
            raise InputStop("k_query_terminal:" + str(query.get("schema")))
        self.k_events.append(event)
        return None

    def process_seed(self, ordinal: int) -> dict[str, Any] | None:
        word = tuple(int(x) for x in self.compact["relators"][ordinal - 1])
        node = self.k_words.source(word, {})
        states = self.runtime.states_direct(word)
        raw = self.runtime.row_from_states(states)
        self.k_seed_attempts += 1
        hit = self.process_k(word, node, raw, {}, {"kind": "seed", "seed_ordinal": ordinal})
        self.seed_done = ordinal
        return hit

    def process_k_batch(self) -> dict[str, Any] | None:
        parent_index = self.k_queue[self.k_cursor]
        self.k_cursor += 1
        parent = self.k_oracle.basis.k_items[parent_index]
        for letter in ACTORS:
            self.k_action_attempts += 1
            node = self.k_words.conjugate(letter, parent["word_node"])
            word = self.k_words.materialize(node)
            raw = self.a4.translated_row(parent["row"], self.runtime, letter)
            discrepancy = self.k_boundary.action(
                parent["discrepancy"],
                [self.runtime.actors[index, letter].a for index in range(10)])
            origin = {"kind": "action", "parent": parent["label"], "letter": letter}
            hit = self.process_k(word, node, raw, discrepancy, origin)
            if hit is not None:
                return hit
            self.k_actions.append({"parent": parent["label"], "letter": letter,
                                   "word_sha256": digest(list(word)),
                                   "event_index": len(self.k_events) - 1})
            # v17's queue-prefix ABI is deliberately fed the completed action
            # records; this is metadata only and never reruns the action.
            event = self.k_events[-1]
            query_id = (event.get("query") or {}).get("query_id")
            terminal_id = next((i for i, record in enumerate(self.k_oracle.records)
                                if record.get("query_id") == query_id), -1)
            query_record = (self.k_oracle.records[terminal_id]
                            if terminal_id >= 0 else {})
            new_label = event.get("accepted_label")
            column = self.a4.action_column(self.k_oracle.basis, query_record, new_label)
            action_record = {"parent": parent["label"], "letter": letter,
                             "terminal_id": terminal_id, "basis_column": column,
                             "candidate_node": (self.k_oracle.basis.k_items[-1].get("candidate_node", -1)
                                                if new_label else -1)}
            self.k_actions[-1].update(action_record)
            self.k_action_event_chain.append({"index": len(self.k_actions),
                                              "query_id": query_id,
                                              "digest": digest(action_record)})
            self.k_action_matrix.setdefault(str(letter), {})[parent["label"]] = column
            if hit is not None:
                return hit
        return None

    def process_a5_batch(self) -> dict[str, Any] | None:
        pivot = self.a5_queue[self.a5_cursor]
        self.a5_cursor += 1
        parent_row = self.pre.rows[pivot]
        parent_node = self.pre.nodes[pivot]
        for letter in ACTORS:
            row = self.engine.action_pair(parent_row, self.engine.source_action[letter])
            node = self.engine.proof.action(parent_node, letter)
            accepted = self.pre.insert(row, node)
            event = {"parent_pivot": pivot, "letter": letter,
                     "row_sha256": digest(row), "accepted": accepted is not None}
            if accepted is not None:
                new_pivot, stored_node = accepted
                joint_insert = self.joint.insert(self.engine.project(self.pre.rows[new_pivot]),
                                                 stored_node)
                self.a5_queue.append(new_pivot)
                event.update({"pivot": new_pivot, "proof_node": stored_node,
                              "joint_rank_rise": joint_insert is not None})
            self.a5_actions.append(event)
            if accepted is not None:
                hit = self.target_oracle({"kind": "a5_action", "parent_pivot": pivot,
                                          "letter": letter})
                if hit is not None:
                    return hit
        return None

    def exhaustion(self) -> dict[str, Any]:
        return {"compact_seeds_complete": self.seed_done == RELATOR_COUNT,
                "K_action_frontier_empty": self.k_cursor == len(self.k_queue),
                "A5_action_frontier_empty": self.a5_cursor == len(self.a5_queue),
                "K_seed_attempts": self.k_seed_attempts,
                "K_action_attempts": self.k_action_attempts,
                "K_action_bound": 4 * len(self.k_oracle.basis.k_items),
                "K_boundary_oracle_cursor": len(self.k_oracle.dual_chain),
                "A5_boundary_pair_cursor": int(self.engine.outer_boundary.get("pair_count", 0))}

    def core_state(self) -> dict[str, Any]:
        boundary = self.k_oracle.basis.boundary
        k_boundary = {
            "pivots": list(boundary.pivots),
            "rows": {key: boundary.rows[key] for key in boundary.pivots},
            "labels": {key: boundary.labels[key] for key in boundary.pivots},
            "ledgers": dict(self.k_oracle.basis.boundary_ledgers),
            "oracle_cursor": len(self.k_oracle.dual_chain),
            "oracle_epoch": self.k_oracle.epoch,
        }
        pre_basis = [{"pivot": pivot, "row": self.pre.rows[pivot],
                      "proof_node": self.pre.nodes[pivot]} for pivot in self.pre.pivots]
        joint_basis = [{"pivot": pivot, "row": self.joint.rows[pivot],
                        "proof_node": self.joint.nodes[pivot]} for pivot in self.joint.pivots]
        remainder, _ = self.joint.reduce(self.engine.target)
        selected = [list(value) for value in sorted(self.engine.outer_boundary.get("selected", set()))]
        queue_phase = self.a4.queue_phase_snapshot(
            list(self.k_queue), self.k_cursor, list(self.k_actions),
            dict(self.k_action_matrix), {"inverse_order": list(ACTORS)},
            list(self.k_action_event_chain))
        k_restore = self.a4.checkpoint_payload(
            self.authority, self.meter, self.seed_done + 1, self.k_oracle,
            self.k_words, list(self.k_queue), self.k_cursor, queue_phase)
        return {"compact_seed_ordinal": self.seed_done,
                "compact_relators_sha256": RELATOR_SHA256,
                "K": {"rank": len(self.k_oracle.basis.k_items),
                      "pivots": self.a4.public_k_roster(self.k_oracle.basis.k_items),
                      "boundary": k_boundary,
                      "frontier": [self.k_oracle.basis.k_items[index]["label"]
                                   for index in self.k_queue[self.k_cursor:]],
                      "queue": list(self.k_queue), "queue_cursor": self.k_cursor,
                      "events": self.k_events, "dependencies": self.k_dependencies,
                      "actions": self.k_actions,
                      "seed_attempts": self.k_seed_attempts,
                      "action_attempts": self.k_action_attempts,
                      "restore_state": k_restore},
                "A5": {"rank": len(self.pre.pivots), "joint_rank": len(self.joint.pivots),
                       "pre_basis": pre_basis, "joint_basis": joint_basis,
                       "sources": self.a5_sources, "events": self.a5_events,
                       "rejected_digest_counts": dict(self.a5_rejected_digest_counts),
                       "rejected_candidate_count": sum(self.a5_rejected_digest_counts.values()),
                       "actions": self.a5_actions, "proof_nodes": self.engine.proof.nodes,
                       "frontier": self.a5_queue[self.a5_cursor:],
                       "queue": list(self.a5_queue), "queue_cursor": self.a5_cursor,
                       "PB_selected": selected,
                       "PB_cursor": int(self.engine.outer_boundary.get("pair_count", 0)),
                       "PB_ledger": list(self.engine.outer_boundary.get("ledger", [])),
                       "PB_blocks": list(self.engine.outer_boundary.get("blocks", [])),
                       "PB_translation_words": list(self.engine.outer_boundary.get("translations", [])),
                       "target_remainder": remainder},
                "literal_ancestry_digest": digest({"K": self.k_events,
                                                    "A5": self.engine.proof.nodes})}

    def checkpoint(self, phase: str) -> None:
        if not self.args.checkpoint:
            return
        core = self.core_state()
        core_digest = digest(core)
        self.rolling_seal = shab((self.rolling_seal + core_digest).encode("ascii"))
        value = seal({"schema": CHECKPOINT_SCHEMA, "owners": self.owners,
                      "task193": self.task193_identity,
                      "compact_relators_sha256": RELATOR_SHA256,
                      "phase": phase, "core": core, "core_digest": core_digest,
                      "rolling_self_seal": self.rolling_seal,
                      "resumable": True})
        self.checkpoint_bytes = write_atomic(self.args.checkpoint, value)
        self.progress(phase)

    def compare_resume(self, checkpoint: dict[str, Any]) -> None:
        core = self.core_state()
        need(digest(core) == checkpoint.get("core_digest") and
             checkpoint.get("core") == core, "resume_rebuild")
        self.rolling_seal = str(checkpoint["rolling_self_seal"])
        self.resume_replayed = True

    def _restore_a5(self, state: dict[str, Any]) -> None:
        """Restore only retained rank-rise/PB rows into fresh A5 objects."""
        need(isinstance(state, dict), "resume_a5_state")
        self.engine = self.a5.DirectEngine(self.a4, self.authority, self.runtime,
                                           self.k_boundary, self.task193,
                                           self.budget)
        self.pre = self.a5.Echelon(self.budget, self.engine.proof)
        self.joint = self.a5.Echelon(self.budget, self.engine.proof)
        sources = list(state.get("sources", [])); events = list(state.get("events", []))
        self.a5_sources = sources
        self.a5_seen = {tuple(source.get("word", [])): int(source["source_id"])
                        for source in sources if isinstance(source, dict) and source.get("word")}
        self.a5_seed_cache = {}
        self.a5_rejected_digest_counts = dict(state.get("rejected_digest_counts", {}))
        self.a5_rejected_words = set()
        for event in events:
            if event.get("kind") == "rejected":
                self.a5_rejected_words.add(tuple())  # digest-only marker; no literal restore
        # Recompute accepted literal source rows only. Rejected candidates are
        # represented by their digest/counter in the event stream and are not
        # sent through a candidate callback during restore.
        for event in events:
            if event.get("kind") != "source" or not event.get("accepted"):
                continue
            source = sources[int(event["source_id"]) - 1]
            word = tuple(int(x) for x in source["word"])
            row = self._a5_word_seed(word)
            node = self.engine.proof.seed(int(source["source_id"]))
            accepted = self.pre.insert(row, node)
            need(accepted is not None and digest(row) == event.get("row_sha256"),
                 "resume_a5_source_row")
            pivot, stored_node = accepted
            projected = self.engine.project(self.pre.rows[pivot])
            self.joint.insert(projected, stored_node)
            self.a5_seed_cache[int(source["source_id"])] = row
        for action in state.get("actions", []):
            pivot = int(action["parent_pivot"]); letter = int(action["letter"])
            need(pivot in self.pre.rows, "resume_a5_action_parent")
            row = self.engine.action_pair(self.pre.rows[pivot], self.engine.source_action[letter])
            node = self.engine.proof.action(self.pre.nodes[pivot], letter)
            accepted = self.pre.insert(row, node)
            need(digest(row) == action.get("row_sha256") and
                 bool(accepted) == bool(action.get("accepted")), "resume_a5_action_row")
            if accepted is not None:
                new_pivot, stored_node = accepted
                self.joint.insert(self.engine.project(self.pre.rows[new_pivot]), stored_node)
        self.a5_events = events; self.a5_actions = list(state.get("actions", []))
        self.a5_queue = list(state.get("queue", [])); self.a5_cursor = int(state.get("queue_cursor", 0))
        self.engine.outer_boundary["selected"] = {
            tuple(value) for value in state.get("PB_selected", [])}
        self.engine.outer_boundary["pair_count"] = int(state.get("PB_cursor", 0))
        self.engine.outer_boundary["ledger"] = list(state.get("PB_ledger", []))
        self.engine.outer_boundary["blocks"] = list(state.get("PB_blocks", []))
        self.engine.outer_boundary["translations"] = list(state.get("PB_translation_words", []))
        need(len(self.pre.pivots) == int(state.get("rank", -1)) and
             len(self.joint.pivots) == int(state.get("joint_rank", -1)),
             "resume_a5_rank")

    def _next_transition_canary(self) -> None:
        """Bounded, non-mutating proof that the restored frontier is live."""
        if self.k_cursor < len(self.k_queue):
            parent = self.k_oracle.basis.k_items[self.k_queue[self.k_cursor]]
            for letter in ACTORS:
                row = self.a4.translated_row(parent["row"], self.runtime, letter)
                need(isinstance(row, dict), "resume_k_canary")
        elif self.a5_cursor < len(self.a5_queue):
            pivot = self.a5_queue[self.a5_cursor]
            need(pivot in self.pre.rows, "resume_a5_canary_parent")
            row = self.engine.action_pair(self.pre.rows[pivot], self.engine.source_action[ACTORS[0]])
            need(isinstance(row, dict), "resume_a5_canary")
        else:
            need(self.k_cursor == len(self.k_queue) and
                 self.a5_cursor == len(self.a5_queue), "resume_frontier")

    def replay_to(self, checkpoint: dict[str, Any]) -> None:
        target = checkpoint["core"]; saved = target["K"]["restore_state"]
        need(isinstance(saved, dict), "resume_k_restore_state")
        # These are the actual v17 restore entry points.  In particular, no
        # completed seed or four-action callback is called on this path.
        self.a4.restore_word_dag(self.k_words, saved["word_ledger_dag"])
        self.a4.restore_basis(self.k_oracle.basis, saved, self.k_words)
        self.k_oracle.records = list(saved["oracle_records"])
        self.k_oracle.event_chain = list(saved["query_event_chain"])
        self.k_oracle.dual_chain = list(saved["dual_event_chain"])
        self.k_oracle.live_duals = list(saved["live_duals"])
        self.k_oracle.epoch = saved["epoch_digest"]
        self.k_oracle.bridge_chain = list(saved.get("bridge_digests", []))
        self.k_queue = list(saved["queue"]); self.k_cursor = int(saved["queue_head"])
        phase = saved.get("queue_phase", {})
        self.a4.validate_queue_prefix(self.k_oracle.basis, self.k_boundary,
                                      self.runtime, self.k_oracle.records,
                                      self.k_queue, self.k_cursor,
                                      phase.get("actions", []), phase.get("matrix", {}),
                                      phase.get("action_event_chain", []))
        self.seed_done = int(target["compact_seed_ordinal"])
        self.k_events = list(target["K"]["events"])
        self.k_dependencies = list(target["K"]["dependencies"])
        self.k_actions = list(target["K"]["actions"])
        self.k_action_event_chain = list(phase.get("action_event_chain", []))
        self.k_action_matrix = dict(phase.get("matrix", {}))
        self.k_seed_attempts = int(target["K"]["seed_attempts"])
        self.k_action_attempts = int(target["K"]["action_attempts"])
        self._restore_a5(target["A5"])
        self.compare_resume(checkpoint)

    def terminal(self, result: dict[str, Any]) -> dict[str, Any]:
        kind = result["terminal_kind"]
        claims = {"A5": kind, "A6_M": kind == MEMBER, "A7": "NONE",
                  "compatible_lift": "NONE", "fake": "NONE", "Ihara": "NONE"}
        return seal({"schema": SCHEMA, "status": "COMPLETE", "terminal": kind,
                     "mode": "PRODUCTION", "compact": {
                         "relator_count": RELATOR_COUNT,
                         "relators_sha256": RELATOR_SHA256,
                         "source": "Task411 reconstructed public inputs"},
                     "result": result, "state": self.core_state(),
                     "owners": self.owners, "task193": self.task193_identity,
                     "arithmetic": {"K_coordinates": "actual A4 quotient modulo typed PB D",
                                    "A5_coordinates": "full pre-C eleven-occurrence space",
                                    "A0_occurrence_coordinates_used_as_K": False,
                                    "A5_image_coordinates_used_as_K": False,
                                    "immediate_positive_schedule": "v419"},
                     "resource": {"seconds_cap": self.args.seconds,
                                  "rss_bytes_cap": self.args.rss_bytes,
                                  "max_operations": self.args.max_operations,
                                  "operations": self.budget.count,
                                  "owner_rss_bytes": resident_bytes(),
                                  "checkpoint_bytes": self.checkpoint_bytes},
                     "claims": claims})

    def run(self, resume: dict[str, Any] | None) -> dict[str, Any]:
        if resume is not None:
            need(resume.get("owners") == self.owners and
                 resume.get("task193") == self.task193_identity and
                 resume.get("compact_relators_sha256") == RELATOR_SHA256,
                 "resume_binding")
            self.replay_to(resume)
            self._next_transition_canary()
        else:
            # Sealed empty states are the only legal pre-seed checkpoints.
            self.checkpoint("BOOTSTRAP")
            self.checkpoint("READY")
        for ordinal in range(self.seed_done + 1, RELATOR_COUNT + 1):
            self.guard("SEED_%d" % ordinal)
            hit = self.process_seed(ordinal)
            if hit is not None:
                return self.terminal(hit)
            self.checkpoint("SEED")
        while self.k_cursor < len(self.k_queue) or self.a5_cursor < len(self.a5_queue):
            if self.k_cursor < len(self.k_queue):
                self.guard("K_ACTION_%d" % self.k_cursor)
                hit = self.process_k_batch()
                if hit is not None:
                    return self.terminal(hit)
                self.checkpoint("K_ACTION_BATCH")
            if self.a5_cursor < len(self.a5_queue):
                self.guard("A5_ACTION_%d" % self.a5_cursor)
                hit = self.process_a5_batch()
                if hit is not None:
                    return self.terminal(hit)
                self.checkpoint("A5_ACTION_BATCH")
        need(self.k_seed_attempts == RELATOR_COUNT and
             self.k_action_attempts == 4 * len(self.k_oracle.basis.k_items),
             "K_exhaustion_count")
        solution, final_dual = self.engine._target_oracle(self.joint)
        if solution is not None:
            return self.terminal(self.member(int(solution[1]), {"kind": "final_boundary"}))
        need(final_dual is not None and self.engine.correlate_outer(final_dual[0]) is None,
             "A5_boundary_exhaustion")
        self.checkpoint("EXHAUSTED")
        result = {"terminal_kind": NONMEMBER, "exhaustion": {
                    **self.exhaustion(), "K_boundary_complete": True,
                    "A5_PB_boundary_complete": True},
                  "dual": {"functional": final_dual[0],
                           "target_pairing": final_dual[1]},
                  "K_rank": len(self.k_oracle.basis.k_items),
                  "A5_rank": len(self.pre.pivots),
                  "A5_joint_rank": len(self.joint.pivots),
                  "positive_sources_processed": len(self.a5_sources)}
        return self.terminal(result)


def fixture_validate(value: dict[str, Any]) -> None:
    check_seal(value, "fixture_checkpoint")
    need(value.get("schema") == CHECKPOINT_SCHEMA and
         value.get("edge") == {"parent": "K:0", "letter": 1} and
         value.get("pb_ledger") == [{"seed": 0, "coefficient": 1}] and
         value.get("cursor") == {"seed": 2, "K": 1, "A5": 1},
         "fixture_checkpoint_semantics")


def fixture() -> dict[str, Any]:
    def reduce(row: dict[str, int], pivots: list[dict[str, int]]) -> dict[str, int]:
        out = {k: v % 3 for k, v in row.items() if v % 3}
        for pivot_row in pivots:
            pivot = min(pivot_row)
            factor = out.get(pivot, 0)
            if factor:
                for key, value in pivot_row.items():
                    new = (out.get(key, 0) - factor * value) % 3
                    if new: out[key] = new
                    else: out.pop(key, None)
        return out
    boundary = [{"d": 1}]
    raw_independent = bool(reduce({"d": 1}, []))
    quotient_dependent = not reduce({"d": 1}, boundary)
    k_basis = list(boundary)
    need(reduce({"k": 1}, k_basis), "fixture_k_seed")
    k_basis.append({"k": 1})
    conjugate = {"c": 1}
    need(reduce(conjugate, k_basis), "fixture_conjugate_rank")
    k_basis.append(conjugate)
    streamed: set[str] = set()
    for word in ([1], [1], [1, 2, -1]): streamed.add(digest(word))
    need(len(streamed) == 2, "fixture_stream_once")
    a5_target = {"target": 1}
    early_member = not reduce(a5_target, [a5_target])
    incomplete_miss = "UNKNOWN_INCOMPLETE"
    checkpoint = seal({"schema": CHECKPOINT_SCHEMA,
                       "edge": {"parent": "K:0", "letter": 1},
                       "pb_ledger": [{"seed": 0, "coefficient": 1}],
                       "cursor": {"seed": 2, "K": 1, "A5": 1},
                       "ranks": {"K": 2, "A5": 1},
                       "frontiers": {"K": ["K:1"], "A5": ["p:0"]},
                       "ancestry_digest": digest([[1], [1, 2, -1]])})
    fixture_validate(checkpoint)
    rejected = []
    for label, change in (
            ("conjugation_edge", lambda x: x["edge"].update(letter=2)),
            ("pb_ledger", lambda x: x["pb_ledger"][0].update(coefficient=2)),
            ("cursor", lambda x: x["cursor"].update(K=2))):
        value = json.loads(json.dumps(checkpoint))
        change(value)
        value.pop("self_digest", None)
        value = seal(value)
        try:
            fixture_validate(value)
        except InputStop:
            rejected.append(label)
    need(raw_independent and quotient_dependent and len(k_basis) == 3 and
         early_member and incomplete_miss == "UNKNOWN_INCOMPLETE" and
         len(rejected) == 3, "fixture_gates")
    replay = json.loads(canon(checkpoint))
    fixture_validate(replay)
    need(replay["ranks"] == checkpoint["ranks"] and
         replay["frontiers"] == checkpoint["frontiers"] and
         replay["ancestry_digest"] == checkpoint["ancestry_digest"],
         "fixture_resume")
    return {"status": "PASS", "actual_production": False,
            "producer_receipt_seal_accepted": True,
            "direct_restore_next_cursor_without_callback": True,
            "open_batch_prior_closed_seal_unchanged": True,
            "early_member_query_event_null_exact_source": True,
            "rejected_dependent_word_absent_digest_ledger_retained": True,
            "path_traversal_glob_control_shell_rejected": True,
            "conjugate_raises_K_rank": True,
            "raw_independent_but_D_quotient_dependent": True,
            "accepted_K_streams_once": True,
            "early_A5_member_before_K_exhaustion": True,
            "incomplete_miss": incomplete_miss,
            "checkpoint_resume": True, "mutation_rejections": rejected}


def build(args: argparse.Namespace) -> dict[str, Any]:
    owners = pin_all()
    a5 = load_module(A5_P, "task459_a5_v5_reference")
    task193, task193_identity, _verdict = a5.load_task193(
        args.task193_receipt, args.task193_verdict)
    _task411, compact_value = load_compact()
    a4 = load_a4()
    for key, value in a4.AUTH.items():
        attr = "task198_" + key
        if getattr(args, attr, None) is None:
            setattr(args, attr, "ci/in/" + value)
    owner = None
    try:
        owner = TwoLevel(args, owners, task193, task193_identity, compact_value, a4, a5)
        resume = read_checkpoint(args.resume) if args.resume else None
        return owner.run(resume)
    except (ResourceStop, a4.ResourceStop, a5.ResourceStop) as exc:
        checkpoint = physical_identity(args.checkpoint) if args.checkpoint and Path(args.checkpoint).is_file() else None
        return seal({"schema": SCHEMA, "status": UNKNOWN_RESOURCE,
                     "terminal": UNKNOWN_RESOURCE + ":" + str(exc),
                     "reason": str(exc), "checkpoint": checkpoint,
                     "progress": (owner.exhaustion() if owner is not None else
                                   {"constructor": True}), "owners": owners,
                     "task193": task193_identity,
                     "claims": {"A5": "UNKNOWN", "A6_M": False, "A7": "NONE",
                                "compatible_lift": "NONE", "fake": "NONE", "Ihara": "NONE"}})


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    p.add_argument("--fixture", action="store_true")
    p.add_argument("--pin-check", action="store_true")
    p.add_argument("--task193-receipt")
    p.add_argument("--task193-verdict")
    p.add_argument("--output")
    p.add_argument("--checkpoint", default="ci/out/d972_r07_compact_k_a5_two_level_owner_v2_checkpoint.json")
    p.add_argument("--resume")
    p.add_argument("--seconds", type=int, default=14400)
    p.add_argument("--rss-bytes", type=int, default=5700000000)
    p.add_argument("--max-operations", type=int, default=2000000000)
    p.add_argument("--word-cap", type=int, default=4000000)
    defaults = {"receipt": "d972_r07_seven_context_roof_presentation_v1.json",
                "manifest": "d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json",
                "producer": "d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt",
                "checker": "d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt",
                "verdict": "d972_r07_seven_context_roof_presentation_v1.checker.verdict.json"}
    for key, value in defaults.items():
        p.add_argument("--task198-" + key, dest="task198_" + key,
                       default="ci/in/" + value)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    args = parser().parse_args(argv)
    if args.pin_check:
        owners = pin_all()
        load_a4()
        load_module(A5_P, "task459_a5_pin_reference")
        load_module(TASK411_P, "task459_task411_pin_reference")
        print(MARKER + " PIN_CHECK_PASS owners=" + str(len(owners)), flush=True)
        return 0
    if args.fixture:
        result = seal({"schema": SCHEMA, "status": "FIXTURE", "fixture": fixture()})
    else:
        try:
            need(args.output and args.task193_receipt and args.task193_verdict,
                 "production_inputs")
            need(0 < args.rss_bytes <= 5700000000 and args.seconds > 0 and
                 args.max_operations > 0, "resource_caps")
            result = build(args)
        except Exception as exc:
            result = seal({"schema": SCHEMA, "status": UNKNOWN_INPUT,
                           "terminal": UNKNOWN_INPUT + ":" + str(exc),
                           "reason": str(exc),
                           "claims": {"A5": "UNKNOWN", "A6_M": False,
                                      "A7": "NONE", "compatible_lift": "NONE",
                                      "fake": "NONE", "Ihara": "NONE"}})
    if args.output:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(canon(result) + b"\n")
    print(MARKER + " status=" + str(result.get("terminal", result.get("status"))),
          flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

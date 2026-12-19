#!/usr/bin/env python3
"""Independent p=3 fixed-row36 outcome checker.

The only producer-stage inputs are the immutable v11 receipt and manifest.  The
checker binds both before JSON parsing and uses the previously frozen independent
Jennings/row36 engines.  Producer source, helpers, preregistration, Q3/Q4 worker
outputs, reports, logs, and unrelated checker artifacts are outside the input
surface.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import pathlib
import sys
import time
from collections import Counter, deque

import numpy as np


ROOT = pathlib.Path(__file__).resolve().parents[1]
RECEIPT_PATH = ROOT / "ci" / "row36_p3_outcome_artifacts_32675485659" / "d972_row36_pent_bridge_p3_receipt_v11_20260824.json"
RECEIPT_BYTES = 101_121_155
RECEIPT_SHA256 = "138f6cc8915fd82acb9348b0149133f676ebd403c446f3387ec3de4f9fb52310"
MANIFEST_PATH = ROOT / "ci" / "row36_p3_outcome_artifacts_32675485659" / "d972_row36_pent_bridge_p3_manifest_v11_20260824.json"
MANIFEST_BYTES = 7_783
MANIFEST_SHA256 = "a66062c5e96fdcc6f0853cc4b21f355a125defabb3b8b94d57960ab776332820"
RUN_ID = 32675485659

CONTRACT_V1_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v1.py"
CONTRACT_V1_BYTES = 30_290
CONTRACT_V1_SHA256 = "ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b"
CONTRACT_V2_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v2.py"
CONTRACT_V2_BYTES = 14_787
CONTRACT_V2_SHA256 = "e23d78a6d359b6608bcaff563408164976d3f8b45296378e17415c049c0be196"
BASELINE_V2_PATH = ROOT / "crosscheck" / "d972_row36_bridge_baseline_v2_20260824.json"
BASELINE_V2_BYTES = 17_339
BASELINE_V2_SHA256 = "9d0ad21560b046fd5cd1c9687c8db0904b87683f066c0c15e19ec24d0bfb4051"
BASELINE_V2_SELF_SHA256 = "3c941bd7c7e13114cb95320bc3f6e54b7045f36adbfbd45b35c105b9124d95ba"
ENGINE_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
ENGINE_BYTES = 50_135
ENGINE_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"

PRINTED_A18 = (
    ((4,), (5,), (6,)),
    ((2, 4), (3, 5), (6,)),
    ((1, 2), (3,), (5, 6)),
    ((1,), (2, 3), (4, 5)),
    ((1,), (2,), (4,)),
)
COFACE_NAMES = ("phi234", "phi12_3_4", "phi1_23_4", "phi1_2_34", "phi123")
ENGINE_COFACE_NAMES = ("phi_234", "phi_12_3_4", "phi_1_23_4", "phi_1_2_34", "phi_123")
PAPER_FACTORS = ("phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123")
NATIVE_LITERAL = ("phi123", "phi1_23_4", "phi234", "phi1_2_34^-1", "phi12_3_4^-1")
THETA_NATIVE = ((2,), (1,))
TAU_NATIVE = ((2,), (-1, -2))
TAU2_NATIVE = ((-1, -2), (1,))
PSL_ID = [1, 2, 3, 4, 5, 6, 7, 8, 9]
EXPECTED_REASONS = {"charming_fail": 34884, "hexagon_310_fail": 72, "hexagon_311_fail": 30, "pass": 6}
EXPECTED_SEQUENTIAL = {
    "raw_count": 34992,
    "unit_pass": 34992,
    "charming_pass": 108,
    "hexagon_310_pass": 36,
    "hexagon_311_pass": 6,
    "onto_pass": 6,
}


def canonical_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    actual_bytes = path.stat().st_size
    actual_sha = sha256_file(path)
    if actual_bytes != expected_bytes:
        raise RuntimeError(f"BIND_BYTES_MISMATCH:{path}:{actual_bytes}!={expected_bytes}")
    if actual_sha != expected_sha256:
        raise RuntimeError(f"BIND_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256}")
    return path.read_bytes()


def load_module(path: pathlib.Path, expected_bytes: int, expected_sha256: str, name: str):
    bind_file(path, expected_bytes, expected_sha256)
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"MODULE_LOAD_FAILED:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def limited_append(target: list[object], value: object, limit: int = 24) -> None:
    if len(target) < limit:
        target.append(value)


def inv_word(word: tuple[int, ...] | list[int]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(word))


def free_reduce(word: tuple[int, ...] | list[int]) -> tuple[int, ...]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def substitute_word(word: tuple[int, ...], images: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[int, ...]:
    out: list[int] = []
    for letter in word:
        image = images[abs(letter) - 1]
        out.extend(image if letter > 0 else inv_word(image))
    return tuple(out)


def exponent_sums(word: tuple[int, ...]) -> list[int]:
    return [sum(1 if x == g else -1 if x == -g else 0 for x in word) for g in (1, 2)]


def nested_triple(value) -> list[list[int]]:
    return [[int(a), int(e)] for a, e in value]


def matrix_permutation(contract, matrix) -> list[int]:
    points = [None] + list(range(8))

    def action(z):
        a, b = matrix[0]
        c, d = matrix[1]
        if z is None:
            return None if c == 0 else contract.gf8_mul(a, contract.gf8_inv(c))
        numerator = contract.gf8_mul(a, z) ^ b
        denominator = contract.gf8_mul(c, z) ^ d
        return None if denominator == 0 else contract.gf8_mul(numerator, contract.gf8_inv(denominator))

    return [points.index(action(point)) + 1 for point in points]


class FiniteMarkedModel:
    def __init__(self, elements, one, generators, mul, inv):
        self.elements = sorted(elements)
        self.index = {value: index for index, value in enumerate(self.elements)}
        self.one = self.index[one]
        self._mul_raw = mul
        self._inv_raw = inv
        self.generators = tuple(self.index[g] for g in generators)
        cases = ((1, generators[0]), (2, generators[1]), (-1, inv(generators[0])), (-2, inv(generators[1])))
        self.right = {
            letter: [self.index[mul(value, step)] for value in self.elements]
            for letter, step in cases
        }
        self.left = {
            letter: [self.index[mul(step, value)] for value in self.elements]
            for letter, step in cases
        }
        self.inverses = [self.index[inv(value)] for value in self.elements]

    def evaluate(self, word: tuple[int, ...], *, left: bool = False, start: int | None = None) -> int:
        state = self.one if start is None else start
        tables = self.left if left else self.right
        for letter in word:
            state = tables[letter][state]
        return state

    def mul(self, left: int, right: int) -> int:
        return self.index[self._mul_raw(self.elements[left], self.elements[right])]

    def inv(self, value: int) -> int:
        return self.inverses[value]

    def power(self, value: int, exponent: int) -> int:
        if exponent < 0:
            return self.power(self.inv(value), -exponent)
        result = self.one
        base = value
        n = exponent
        while n:
            if n & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            n >>= 1
        return result

    def subgroup_order(self, generators: tuple[int, ...]) -> int:
        steps = tuple(dict.fromkeys(generators + tuple(self.inv(g) for g in generators)))
        seen = {self.one}
        queue = deque([self.one])
        while queue:
            current = queue.popleft()
            for generator in steps:
                nxt = self.mul(current, generator)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return len(seen)


class Q3TransitionModel:
    def __init__(self, engine, record: dict[str, object]):
        self.engine = engine
        self.alg = engine.TruncatedGroupAlgebra(3, 2, ())
        self.states = [tuple(row) for row in record["state_roster"]]
        self.index = {row: i for i, row in enumerate(self.states)}
        right_pos = record["native_right_positive_zero_based"]
        right_inv = record["native_right_inverse_zero_based"]
        left_pos = record["paper_left_positive_zero_based"]
        left_inv = record["paper_left_inverse_zero_based"]
        self.right = {
            1: right_pos["x"], 2: right_pos["y"],
            -1: right_inv["x_inverse"], -2: right_inv["y_inverse"],
        }
        self.left = {
            1: left_pos["x"], 2: left_pos["y"],
            -1: left_inv["x_inverse"], -2: left_inv["y_inverse"],
        }
        self.one = self.index[(0,) * 7]
        self.semantic: list[tuple[int, ...] | None] = [None] * len(self.states)
        self.bfs_words: list[tuple[int, ...] | None] = [None] * len(self.states)
        self.semantic[self.one] = self.alg.one
        self.bfs_words[self.one] = ()
        queue = deque([self.one])
        edge_mismatches: list[object] = []
        generator_values = {
            1: self.alg.generators[0], 2: self.alg.generators[1],
            -1: self.alg.inv(self.alg.generators[0]), -2: self.alg.inv(self.alg.generators[1]),
        }
        while queue:
            current = queue.popleft()
            assert self.semantic[current] is not None and self.bfs_words[current] is not None
            for letter in (1, -1, 2, -2):
                nxt = self.right[letter][current]
                expected = self.alg.mul(self.semantic[current], generator_values[letter])
                if self.semantic[nxt] is None:
                    self.semantic[nxt] = expected
                    self.bfs_words[nxt] = self.bfs_words[current] + (letter,)
                    queue.append(nxt)
                elif self.semantic[nxt] != expected:
                    limited_append(edge_mismatches, [current, letter, nxt])
        if any(value is None for value in self.semantic):
            raise RuntimeError("Q3_NATIVE_RIGHT_TABLE_NOT_CONNECTED")
        semantic_values = [value for value in self.semantic if value is not None]
        self.semantic_index = {value: i for i, value in enumerate(semantic_values)}
        left_mismatches: list[object] = []
        inverse_mismatches: list[object] = []
        for i, value in enumerate(semantic_values):
            for letter in (1, -1, 2, -2):
                expected = self.semantic_index[self.alg.mul(generator_values[letter], value)]
                if self.left[letter][i] != expected:
                    limited_append(left_mismatches, [i, letter, self.left[letter][i], expected])
            if self.right[-1][self.right[1][i]] != i or self.right[1][self.right[-1][i]] != i:
                limited_append(inverse_mismatches, [i, "x"])
            if self.right[-2][self.right[2][i]] != i or self.right[2][self.right[-2][i]] != i:
                limited_append(inverse_mismatches, [i, "y"])
        self.bridge_summary = {
            "state_count": len(self.states),
            "semantic_unique": len(set(semantic_values)),
            "native_edge_mismatches": edge_mismatches,
            "paper_left_edge_mismatches": left_mismatches,
            "inverse_mismatches": inverse_mismatches,
            "bfs_max_word_length": max(len(word) for word in self.bfs_words if word is not None),
        }

    def evaluate(self, word: tuple[int, ...], *, left: bool = False, start: int | None = None) -> int:
        state = self.one if start is None else start
        tables = self.left if left else self.right
        for letter in word:
            state = tables[letter][state]
        return state

    def mul(self, left: int, right: int) -> int:
        word = self.bfs_words[right]
        assert word is not None
        return self.evaluate(word, start=left)

    def inv(self, value: int) -> int:
        semantic = self.semantic[value]
        assert semantic is not None
        return self.semantic_index[self.alg.inv(semantic)]

    def power(self, value: int, exponent: int) -> int:
        if exponent < 0:
            return self.power(self.inv(value), -exponent)
        result = self.one
        base = value
        n = exponent
        while n:
            if n & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            n >>= 1
        return result

    def subgroup_order(self, generators: tuple[int, ...]) -> int:
        steps = tuple(dict.fromkeys(generators + tuple(self.inv(g) for g in generators)))
        seen = {self.one}
        queue = deque([self.one])
        while queue:
            current = queue.popleft()
            for generator in steps:
                nxt = self.mul(current, generator)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return len(seen)


class Q4BatchJennings:
    def __init__(self, engine, words: list[tuple[int, ...]]):
        self.engine = engine
        self.alg = engine.TruncatedGroupAlgebra(3, 6, engine.PB4_RELATORS)
        self.d = len(self.alg.free_columns)
        self.one = np.array(self.alg.coords(self.alg.one), dtype=np.uint8)
        self.degrees = np.array([len(self.alg.monomials[col]) for col in self.alg.free_columns], dtype=np.int8)
        self.degree_indices = {degree: np.nonzero(self.degrees == degree)[0] for degree in range(4)}
        self.words = words
        self.parents, self.letters, self.depths, self.terminals, self.groups = self._build_trie(words)
        self.t11 = self._cross_tensor(self.degree_indices[1], self.degree_indices[1])
        self.t12 = self._cross_tensor(self.degree_indices[1], self.degree_indices[2])
        self.t21 = self._cross_tensor(self.degree_indices[2], self.degree_indices[1])

    def _basis(self, index: int) -> tuple[int, ...]:
        value = [0] * self.alg.n
        value[self.alg.free_columns[index]] = 1
        return tuple(value)

    def _cross_tensor(self, left_indices: np.ndarray, right_indices: np.ndarray) -> np.ndarray:
        tensor = np.zeros((len(left_indices), len(right_indices), self.d), dtype=np.int16)
        for i0, i in enumerate(left_indices):
            left = self._basis(int(i))
            for j0, j in enumerate(right_indices):
                tensor[i0, j0] = np.array(
                    self.alg.coords(self.alg.mul(left, self._basis(int(j)))), dtype=np.int16
                )
        return tensor

    @staticmethod
    def _build_trie(words: list[tuple[int, ...]]):
        order = sorted(range(len(words)), key=words.__getitem__)
        parents = [-1]
        letters = [0]
        depths = [0]
        terminals: list[int | None] = [None] * len(words)
        stack = [0]
        previous: tuple[int, ...] = ()
        for word_index in order:
            word = words[word_index]
            lcp = 0
            while lcp < min(len(previous), len(word)) and previous[lcp] == word[lcp]:
                lcp += 1
            stack = stack[: lcp + 1]
            for letter in word[lcp:]:
                parents.append(stack[-1])
                letters.append(letter)
                depths.append(len(stack))
                stack.append(len(parents) - 1)
            terminals[word_index] = stack[-1]
            previous = word
        parent_array = np.array(parents, dtype=np.int32)
        letter_array = np.array(letters, dtype=np.int8)
        depth_array = np.array(depths, dtype=np.int16)
        terminal_array = np.array([int(x) for x in terminals], dtype=np.int32)
        groups: dict[tuple[int, int], np.ndarray] = {}
        for depth in range(1, int(depth_array.max()) + 1):
            depth_mask = depth_array == depth
            for letter in (1, -1, 2, -2):
                indices = np.nonzero(depth_mask & (letter_array == letter))[0]
                if len(indices):
                    groups[(depth, letter)] = indices
        return parent_array, letter_array, depth_array, terminal_array, groups

    def _action_matrix(self, image: tuple[int, ...]) -> np.ndarray:
        matrix = np.zeros((self.d, self.d), dtype=np.int16)
        for index in range(self.d):
            matrix[index] = np.array(
                self.alg.coords(self.alg.mul(self._basis(index), image)), dtype=np.int16
            )
        return matrix % 3

    @staticmethod
    def _apply_sparse(parent_values: np.ndarray, matrix: np.ndarray) -> np.ndarray:
        out = np.zeros(parent_values.shape, dtype=np.int16)
        for target in range(matrix.shape[1]):
            sources = np.nonzero(matrix[:, target])[0]
            if len(sources) == 1:
                out[:, target] = parent_values[:, sources[0]] * matrix[sources[0], target]
            elif len(sources):
                out[:, target] = (parent_values[:, sources] * matrix[sources, target]).sum(axis=1)
        return (out % 3).astype(np.uint8)

    def evaluate_context(self, name: str) -> np.ndarray:
        images = tuple(self.alg.eval_word(image) for image in self.engine.COFACES[name])
        matrices = {
            1: self._action_matrix(images[0]),
            -1: self._action_matrix(self.alg.inv(images[0])),
            2: self._action_matrix(images[1]),
            -2: self._action_matrix(self.alg.inv(images[1])),
        }
        states = np.zeros((len(self.parents), self.d), dtype=np.uint8)
        states[0] = self.one
        for depth in range(1, int(self.depths.max()) + 1):
            for letter in (1, -1, 2, -2):
                indices = self.groups.get((depth, letter))
                if indices is not None:
                    parents = states[self.parents[indices]].astype(np.int16)
                    states[indices] = self._apply_sparse(parents, matrices[letter])
        return states[self.terminals].copy()

    def cross(self, left: np.ndarray, right: np.ndarray) -> np.ndarray:
        out = np.zeros(left.shape, dtype=np.int16)
        d1 = self.degree_indices[1]
        d2 = self.degree_indices[2]
        out += np.einsum("bi,bj,ijk->bk", left[:, d1], right[:, d1], self.t11, optimize=True)
        out += np.einsum("bi,bj,ijk->bk", left[:, d1], right[:, d2], self.t12, optimize=True)
        out += np.einsum("bi,bj,ijk->bk", left[:, d2], right[:, d1], self.t21, optimize=True)
        return (out % 3).astype(np.uint8)

    def mul(self, left: np.ndarray, right: np.ndarray) -> np.ndarray:
        u = (left.astype(np.int16) - self.one.astype(np.int16)) % 3
        v = (right.astype(np.int16) - self.one.astype(np.int16)) % 3
        return ((left.astype(np.int16) + right.astype(np.int16) - self.one + self.cross(u.astype(np.uint8), v.astype(np.uint8))) % 3).astype(np.uint8)

    def inv(self, value: np.ndarray) -> np.ndarray:
        u = ((value.astype(np.int16) - self.one.astype(np.int16)) % 3).astype(np.uint8)
        u2 = self.cross(u, u)
        u3 = self.cross(u2, u)
        return ((self.one.astype(np.int16) - u.astype(np.int16) + u2.astype(np.int16) - u3.astype(np.int16)) % 3).astype(np.uint8)

    def product(self, values: list[np.ndarray]) -> np.ndarray:
        out = np.tile(self.one, (len(values[0]), 1))
        for value in values:
            out = self.mul(out, value)
        return out

    def direct_coords(self, value: np.ndarray) -> tuple[int, ...]:
        return tuple(int(x) for x in value)


def relation_audit(engine, alg4) -> dict[str, object]:
    literal_rows = []
    reversed_rows = []
    for slot, images in enumerate(PRINTED_A18):
        direct_images = tuple(alg4.eval_word(image) for image in images)
        old_images = tuple(alg4.eval_word(tuple(reversed(image))) for image in images)
        for relator_index, relator in enumerate(engine.PB3_RELATORS):
            direct = alg4.eval_word(relator, direct_images)
            old = alg4.eval_word(relator, old_images)
            literal_rows.append([slot, relator_index, direct == alg4.one, digest(list(alg4.coords(direct)))])
            reversed_rows.append([slot, relator_index, old == alg4.one, digest(list(alg4.coords(old)))])
    return {
        "literal_rows": literal_rows,
        "literal_flags": [row[2] for row in literal_rows],
        "old_reversal_rows": reversed_rows,
        "old_reversal_flags": [row[2] for row in reversed_rows],
    }


def bridge_partition(semantic: np.ndarray, external: list[list[int]]) -> dict[str, object]:
    semantic_to_external: dict[bytes, tuple[int, ...]] = {}
    external_to_semantic: dict[tuple[int, ...], bytes] = {}
    mismatches: list[object] = []
    for index, (semantic_row, external_row) in enumerate(zip(semantic, external)):
        semantic_key = semantic_row.tobytes()
        external_key = tuple(external_row)
        if semantic_key in semantic_to_external and semantic_to_external[semantic_key] != external_key:
            limited_append(mismatches, [index, "semantic_split"])
        if external_key in external_to_semantic and external_to_semantic[external_key] != semantic_key:
            limited_append(mismatches, [index, "external_collision"])
        semantic_to_external[semantic_key] = external_key
        external_to_semantic[external_key] = semantic_key
    return {
        "rows": len(external),
        "semantic_classes": len(semantic_to_external),
        "external_classes": len(external_to_semantic),
        "mismatches": mismatches,
        "bijection_on_observed_classes": not mismatches and len(semantic_to_external) == len(external_to_semantic),
    }


def replay(engine, contract, baseline: dict[str, object], receipt: dict[str, object]) -> dict[str, object]:
    groups = contract.reconstruct_groups()
    prime_contract, expected_kernel, _expected_rows = contract.reconstruct_prime(engine, groups, 3)
    rows = receipt["predicate_ledger"]["complete_rows"]
    roster = receipt["marked_joint_kernel"]["full_roster"]
    transition = receipt["Q3_transition_prerequisite"]
    q3 = Q3TransitionModel(engine, transition)
    g36 = FiniteMarkedModel(
        contract.triple_subgroup(36), contract.TRIPLE_ONE, (contract.X36, contract.Y36),
        lambda a, b: contract.tmul(a, b, 36), lambda a: contract.tinv(a, 36),
    )
    psl = FiniteMarkedModel(
        contract.matrix_subgroup(), contract.MATRIX_ONE, (contract.X_PSL, contract.Y_PSL),
        contract.mmul, contract.minv,
    )

    transition_digest_checks = {
        "state_roster": digest(transition["state_roster"]) == transition["state_roster_sha256"],
        "native_right_positive": digest(list(transition["native_right_positive_zero_based"].values())) == transition["native_right_positive_sha256"],
        "native_right_inverse": digest(list(transition["native_right_inverse_zero_based"].values())) == transition["native_right_inverse_sha256"],
        "paper_left_positive": digest(list(transition["paper_left_positive_zero_based"].values())) == transition["paper_left_positive_sha256"],
        "paper_left_inverse": digest(list(transition["paper_left_inverse_zero_based"].values())) == transition["paper_left_inverse_sha256"],
    }
    expected_state_roster = [list(row) for row in itertools.product(range(3), repeat=7)]
    transition_shape_ok = (
        transition["state_count"] == 2187
        and transition["state_roster"] == expected_state_roster
        and all(sorted(table) == list(range(2187)) for table in q3.right.values())
        and all(sorted(table) == list(range(2187)) for table in q3.left.values())
    )

    vector_order = contract.hall_vectors(3)
    semantic_hall = {
        vector: q3.alg.eval_word(contract.hall_word(vector)) for vector in vector_order
    }
    base_q_semantic = q3.alg.eval_word(tuple(contract.ROW36[2]))
    base_g = contract.triple_eval(tuple(contract.ROW36[2]), 36)
    roster_mismatches: list[object] = []
    word_mismatches: list[object] = []
    predicate_mismatches: list[object] = []
    q_external_seen: set[tuple[int, ...]] = set()
    final_external_seen: set[tuple[int, ...]] = set()

    for index, (producer, expected) in enumerate(zip(roster, expected_kernel)):
        _l_code_int, l_flat, hall_list = expected
        l_nested = [[l_flat[i], l_flat[i + 1]] for i in range(0, 6, 2)]
        l_value = tuple(tuple(pair) for pair in l_nested)
        hall = tuple(hall_list)
        expected_q_semantic = semantic_hall[hall]
        expected_final_q = q3.alg.mul(base_q_semantic, expected_q_semantic)
        expected_final_g = contract.tmul(base_g, l_value, 36)
        expected_fields = {
            "z_index_zero_based": index,
            "L_index_zero_based": index // 2187,
            "L_code": l_flat,
            "L_g36": l_nested,
            "hall_index_zero_based": index % 2187,
            "hall_vector_abedh": hall_list,
            "common_quotient_compatible": True,
            "target_row_index_zero_based": 36,
            "reduction_key": contract.ROW36[1],
            "reduction_key_sha256": contract.KEY_DIGEST,
            "word_id": f"W{index + 1:05d}",
        }
        for field, value in expected_fields.items():
            if producer.get(field) != value:
                limited_append(roster_mismatches, [index, field, producer.get(field), value])
        if producer["z_joint_coords"]["g36"] != l_nested or producer["z_joint_coords"]["psl_one_line"] != PSL_ID:
            limited_append(roster_mismatches, [index, "z_joint_non_q"])
        if producer["jstar_z_joint_coords"]["g36"] != nested_triple(expected_final_g) or producer["jstar_z_joint_coords"]["psl_one_line"] != PSL_ID:
            limited_append(roster_mismatches, [index, "jstar_joint_non_q"])
        q_external = tuple(producer["z_joint_coords"]["Qp_coords"])
        final_external = tuple(producer["jstar_z_joint_coords"]["Qp_coords"])
        if q_external not in q3.index or q3.semantic[q3.index[q_external]] != expected_q_semantic:
            limited_append(roster_mismatches, [index, "z_q3_bridge"])
        if final_external not in q3.index or q3.semantic[q3.index[final_external]] != expected_final_q:
            limited_append(roster_mismatches, [index, "jstar_q3_bridge"])
        q_external_seen.add(q_external)
        final_external_seen.add(final_external)
        if producer.get("q_coords") != producer["z_joint_coords"]["Qp_coords"]:
            limited_append(roster_mismatches, [index, "q_coords_alias"])

    g_onto_cache: dict[tuple[int, int], int] = {}
    psl_onto_cache: dict[tuple[int, int], int] = {}
    q_onto_cache: dict[tuple[int, int], int] = {}
    reasons: Counter[str] = Counter()
    sequential: Counter[str] = Counter()
    survivor_indices: list[int] = []
    unique_joint_coordinates: set[tuple[int, int, int, int]] = set()
    typed_h1_hash_matches = 0
    typed_h2_hash_matches = 0
    reversed_word_discriminator_index = None

    for index, row in enumerate(rows):
        expected_m = 0 if index < 17496 else 18
        expected_z = index % 17496
        kernel = roster[expected_z]
        word = tuple(row["canonical_signed_source_word"])
        m = row["m"]
        u = 2 * m + 1
        q_state = q3.evaluate(word)
        g_state = g36.evaluate(word)
        p_state = psl.evaluate(word)
        expected_q_state = q3.index[tuple(kernel["jstar_z_joint_coords"]["Qp_coords"])]
        expected_g_state = g36.index[tuple(tuple(pair) for pair in kernel["jstar_z_joint_coords"]["g36"])]
        expected_fields = {
            "row_id": f"P3R{index + 1:05d}",
            "m": expected_m,
            "z_index_zero_based": expected_z,
            "L_index_zero_based": kernel["L_index_zero_based"],
            "L_code": kernel["L_code"],
            "L_g36": kernel["L_g36"],
            "hall_index_zero_based": kernel["hall_index_zero_based"],
            "hall_vector_abedh": kernel["hall_vector_abedh"],
            "word_id": kernel["word_id"],
            "target_row_index_zero_based": 36,
        }
        for field, value in expected_fields.items():
            if row.get(field) != value:
                limited_append(word_mismatches, [index, field, row.get(field), value])
        word_digest = digest(list(word))
        if row.get("word_sha256") != word_digest or row.get("Dpap_same_word_sha256") != word_digest or kernel.get("word_sha256") != word_digest:
            limited_append(word_mismatches, [index, "word_digest_bundle", word_digest])
        if row.get("canonical_word_length") != len(word):
            limited_append(word_mismatches, [index, "canonical_word_length"])
        if free_reduce(word) != word or any(letter == 0 or abs(letter) not in (1, 2) for letter in word):
            limited_append(word_mismatches, [index, "signed_word_not_freely_reduced"])
        if q_state != expected_q_state or g_state != expected_g_state or p_state != psl.one:
            limited_append(word_mismatches, [index, "word_joint_image", q_state, expected_q_state, g_state, expected_g_state, p_state])
        sums = exponent_sums(word)
        if row.get("exponent_sums_xy") != sums:
            limited_append(word_mismatches, [index, "exponent_sums_xy", row.get("exponent_sums_xy"), sums])
        if row.get("q_coords") != row["z_joint_coords"]["Qp_coords"] or row["jstar_z_joint_coords"] != kernel["jstar_z_joint_coords"]:
            limited_append(word_mismatches, [index, "coordinate_alias"])
        unique_joint_coordinates.add((m, g_state, p_state, q_state))
        if reversed_word_discriminator_index is None and (
            q3.evaluate(tuple(reversed(word))) != q_state or g36.evaluate(tuple(reversed(word))) != g_state
        ):
            reversed_word_discriminator_index = index

        unit = math.gcd(u, 36) == 1
        charming = sums[0] % 36 == 0 and sums[1] % 36 == 0
        h1_word = free_reduce(substitute_word(word, THETA_NATIVE) + word)
        g_word = word + (2,) * m
        h2_word = free_reduce(
            g_word + substitute_word(g_word, TAU_NATIVE) + substitute_word(g_word, TAU2_NATIVE)
        )
        typed_h1_hash_matches += int(row.get("hexagon_310_word_sha256") == digest(list(h1_word)))
        typed_h2_hash_matches += int(row.get("hexagon_311_word_sha256") == digest(list(h2_word)))
        h1 = g36.evaluate(h1_word) == g36.one and psl.evaluate(h1_word) == psl.one and q3.evaluate(h1_word) == q3.one
        h2 = g36.evaluate(h2_word) == g36.one and psl.evaluate(h2_word) == psl.one and q3.evaluate(h2_word) == q3.one

        image_x = g36.power(g36.generators[0], u)
        image_y = g36.mul(g36.mul(g_state, g36.power(g36.generators[1], u)), g36.inv(g_state))
        g_key = (image_x, image_y)
        if g_key not in g_onto_cache:
            g_onto_cache[g_key] = g36.subgroup_order((image_x, image_y))
        image_x = psl.power(psl.generators[0], u)
        image_y = psl.mul(psl.mul(p_state, psl.power(psl.generators[1], u)), psl.inv(p_state))
        p_key = (image_x, image_y)
        if p_key not in psl_onto_cache:
            psl_onto_cache[p_key] = psl.subgroup_order((image_x, image_y))
        image_x = q3.power(q3.index[tuple(receipt["marked_joint_image"]["marked_x"]["Qp_coords"])], u)
        image_y = q3.mul(q3.mul(q_state, q3.power(q3.index[tuple(receipt["marked_joint_image"]["marked_y"]["Qp_coords"])], u)), q3.inv(q_state))
        q_key = (image_x, image_y)
        if q_key not in q_onto_cache:
            q_onto_cache[q_key] = q3.subgroup_order((image_x, image_y))
        component_orders = {"G36": g_onto_cache[g_key], "PSL2_8": psl_onto_cache[p_key], "Qp": q_onto_cache[q_key]}
        onto = component_orders == {"G36": 23328, "PSL2_8": 504, "Qp": 2187}
        g_value = g36.elements[g_state]
        reduction = (
            m % 18 == 0
            and tuple((a % 9, e) for a, e in g_value) == contract.triple_eval(tuple(contract.ROW36[2]), 9)
            and p_state == psl.one
        )
        passed = unit and charming and h1 and h2 and onto and reduction
        if not reduction:
            reason = "reduction_contract_fail"
        elif not unit:
            reason = "unit_fail"
        elif not charming:
            reason = "charming_fail"
        elif not h1:
            reason = "hexagon_310_fail"
        elif not h2:
            reason = "hexagon_311_fail"
        elif not onto:
            reason = "onto_fail"
        else:
            reason = "pass"
        reasons[reason] += 1
        sequential["raw_count"] += 1
        sequential["unit_pass"] += int(unit)
        sequential["charming_pass"] += int(unit and charming)
        sequential["hexagon_310_pass"] += int(unit and charming and h1)
        sequential["hexagon_311_pass"] += int(unit and charming and h1 and h2)
        sequential["onto_pass"] += int(unit and charming and h1 and h2 and onto)
        if passed:
            survivor_indices.append(index)
        expected_predicates = {
            "u_2m_plus_1": u,
            "unit_mod_36": unit,
            "charming": charming,
            "derived_abelianization_modulus": 36,
            "literal_gentle_hexagon_310": h1,
            "literal_gentle_hexagon_311": h2,
            "onto": onto,
            "onto_full_joint_quotient": onto,
            "onto_component_generated_orders": component_orders,
            "onto_evaluated_despite_earlier_gate_failure": True,
            "exact_row36_reduction": reduction,
            "reduction_key": contract.ROW36[1],
            "reduction_key_sha256": contract.KEY_DIGEST,
            "same_word_joint_replay": True,
            "passed": passed,
            "rejection_reason": reason,
        }
        for field, value in expected_predicates.items():
            if row.get(field) != value:
                limited_append(predicate_mismatches, [index, field, row.get(field), value])

    # The 17,496 canonical words are shared by the two central m-lifts.
    unique_words = [tuple(rows[i]["canonical_signed_source_word"]) for i in range(17496)]
    q4 = Q4BatchJennings(engine, unique_words)
    relation = relation_audit(engine, q4.alg)
    raw_factors = {name: q4.evaluate_context(name) for name in ENGINE_COFACE_NAMES}
    sample_indices = (0, 1, 2186, 2187, 8748, 17495)
    q4_direct_sample_mismatches: list[object] = []
    for name in ENGINE_COFACE_NAMES:
        for index in sample_indices:
            direct = q4.alg.coords(q4.alg.eval_word(engine.coface_word(name, unique_words[index])))
            if tuple(int(x) for x in raw_factors[name][index]) != direct:
                limited_append(q4_direct_sample_mismatches, [name, index])
    factor_values = [
        q4.inv(raw_factors["phi_12_3_4"]),
        q4.inv(raw_factors["phi_1_2_34"]),
        raw_factors["phi_234"],
        raw_factors["phi_1_23_4"],
        raw_factors["phi_123"],
    ]
    literal = q4.product(list(reversed(factor_values)))
    mutant = q4.product(factor_values)
    q4_algebra_sample_mismatches: list[object] = []
    for index in sample_indices:
        word = unique_words[index]
        # The frozen v1 engine names the paper-order word `mutant=False` and
        # the literal native opposite-order word `mutant=True`; the row36
        # contract names those objects old-mutant and literal respectively.
        direct_literal = engine.q4_defect(q4.alg, word, mutant=True)
        direct_mutant = engine.q4_defect(q4.alg, word, mutant=False)
        if tuple(int(x) for x in literal[index]) != q4.alg.coords(direct_literal):
            limited_append(q4_algebra_sample_mismatches, [index, "literal"])
        if tuple(int(x) for x in mutant[index]) != q4.alg.coords(direct_mutant):
            limited_append(q4_algebra_sample_mismatches, [index, "mutant"])

    q4_row_mismatches: list[object] = []
    external_literal = [rows[i]["literal_Dpap_coords"] for i in range(17496)]
    external_mutant = [rows[i]["old_section_9_1_mutant_coords"] for i in range(17496)]
    external_factors = [[rows[i]["coface_factor_coords"][slot] for i in range(17496)] for slot in range(5)]
    factor_bridges = [bridge_partition(factor_values[slot], external_factors[slot]) for slot in range(5)]
    literal_bridge = bridge_partition(literal, external_literal)
    mutant_bridge = bridge_partition(mutant, external_mutant)
    one_key = q4.one.tobytes()
    for index in range(17496):
        row = rows[index]
        duplicate = rows[index + 17496]
        literal_identity = literal[index].tobytes() == one_key
        external_identity = row["literal_Dpap_coords"] == [0] * 26
        if row.get("literal_Dpap_identity") != literal_identity or external_identity != literal_identity:
            limited_append(q4_row_mismatches, [index, "literal_Dpap_identity", row.get("literal_Dpap_identity"), literal_identity])
        if row.get("literal_Dpap_sha256") != digest(row["literal_Dpap_coords"]):
            limited_append(q4_row_mismatches, [index, "literal_Dpap_sha256"])
        if row.get("old_section_9_1_mutant_sha256") != digest(row["old_section_9_1_mutant_coords"]):
            limited_append(q4_row_mismatches, [index, "mutant_sha256"])
        if row.get("coface_factor_roster_sha256") != digest(row["coface_factor_coords"]):
            limited_append(q4_row_mismatches, [index, "factor_sha256"])
        for field in (
            "word_id", "word_sha256", "Dpap_same_word_sha256", "canonical_signed_source_word",
            "coface_factor_coords", "coface_factor_roster_sha256", "literal_Dpap_coords",
            "literal_Dpap_identity", "literal_Dpap_sha256", "old_section_9_1_mutant_coords",
            "old_section_9_1_mutant_sha256",
        ):
            if duplicate.get(field) != row.get(field):
                limited_append(q4_row_mismatches, [index + 17496, "central_lift_Q4_field", field])

    semantic_literal_counter = Counter(row.tobytes() for row in literal)
    semantic_mutant_counter = Counter(row.tobytes() for row in mutant)
    literal_identity_unique = semantic_literal_counter[one_key]
    survivor_identity_count = sum(literal[index % 17496].tobytes() == one_key for index in survivor_indices)
    literal_mutant_distinct = sum(literal[i].tobytes() != mutant[i].tobytes() for i in range(17496))

    return {
        "prime_contract": prime_contract,
        "group_reconstruction": {
            "G36_order": len(g36.elements),
            "PSL2_8_order": len(psl.elements),
            "Q3_order": len(q3.states),
            "G36_abelianization_order": groups["G36_abelianization_order"],
            "Q3_derived_order_from_exponent_kernel": sum(
                all(sum(1 if x == g else -1 if x == -g else 0 for x in word) % 9 == 0 for g in (1, 2))
                for word in q3.bfs_words if word is not None
            ),
        },
        "q3_transition": {
            **q3.bridge_summary,
            "shape_ok": transition_shape_ok,
            "digest_checks": transition_digest_checks,
            "state2_orientation_canary": receipt["Q3_exhaustive_orientation_certificate"]["state2_four_way_discriminator"],
        },
        "relation_audit": relation,
        "kernel_roster": {
            "receipt_count": len(roster),
            "expected_count": len(expected_kernel),
            "mismatches": roster_mismatches,
            "external_q_unique": len(q_external_seen),
            "external_final_q_unique": len(final_external_seen),
            "receipt_digest": digest(roster),
        },
        "words": {
            "row_count": len(rows),
            "unique_signed_words": len({tuple(row["canonical_signed_source_word"]) for row in rows}),
            "unique_joint_coordinates": len(unique_joint_coordinates),
            "mismatches": word_mismatches,
            "typed_h1_hash_matches": typed_h1_hash_matches,
            "typed_h2_hash_matches": typed_h2_hash_matches,
            "reversed_word_discriminator_index_zero_based": reversed_word_discriminator_index,
            "explicit_finite_section_rows": len(roster),
            "explicit_word_roster_sha256": digest([row["word_sha256"] for row in roster]),
        },
        "predicates": {
            "mismatches": predicate_mismatches,
            "reason_counts": dict(sorted(reasons.items())),
            "sequential_counts": dict(sequential),
            "survivor_indices_zero_based": survivor_indices,
            "survivor_count": len(survivor_indices),
            "onto_cache_distinct_pairs": {"G36": len(g_onto_cache), "PSL2_8": len(psl_onto_cache), "Qp": len(q_onto_cache)},
        },
        "q4": {
            "algebra_filtration_dimensions": q4.alg.filtration_dimensions(),
            "group_coordinate_width_expected": 26,
            "trie_nodes": len(q4.parents),
            "direct_context_sample_mismatches": q4_direct_sample_mismatches,
            "batch_algebra_sample_mismatches": q4_algebra_sample_mismatches,
            "row_mismatches": q4_row_mismatches,
            "factor_partition_bridges": factor_bridges,
            "literal_partition_bridge": literal_bridge,
            "mutant_partition_bridge": mutant_bridge,
            "semantic_literal_class_count": len(semantic_literal_counter),
            "semantic_literal_class_multiplicity_histogram": dict(sorted(Counter(semantic_literal_counter.values()).items())),
            "semantic_mutant_class_count": len(semantic_mutant_counter),
            "semantic_identity_unique_word_count": literal_identity_unique,
            "semantic_identity_all_row_count": 2 * literal_identity_unique,
            "semantic_identity_survivor_count": survivor_identity_count,
            "literal_mutant_distinct_unique_word_count": literal_mutant_distinct,
            "semantic_literal_binary_sha256": hashlib.sha256(literal.tobytes()).hexdigest(),
            "semantic_mutant_binary_sha256": hashlib.sha256(mutant.tobytes()).hexdigest(),
        },
    }


def validate(receipt: dict[str, object], manifest: dict[str, object], baseline: dict[str, object], replayed: dict[str, object]) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    failures: list[str] = []
    add_check(checks, failures, "RECEIPT_SCHEMA_STATUS", receipt.get("schema") == "d972-row36-pent-bridge-p3-receipt/v11" and receipt.get("status") == "CANDIDATE_P3_FIXED_ROW36_FULL_OUTCOME__CHECKER_REQUIRED" and receipt.get("prime") == 3, {"schema": receipt.get("schema"), "status": receipt.get("status"), "prime": receipt.get("prime")})
    add_check(checks, failures, "MANIFEST_SCHEMA_PRIME", manifest.get("schema") == "d972-row36-pent-bridge-p3-manifest/v11" and manifest.get("prime") == 3, {"schema": manifest.get("schema"), "prime": manifest.get("prime")})
    manifest_receipt = manifest.get("producer_receipt", {})
    add_check(checks, failures, "IMMUTABLE_HANDOFF_BOUND", manifest_receipt.get("bytes") == RECEIPT_BYTES and manifest_receipt.get("sha256") == RECEIPT_SHA256 and manifest.get("checker_handoff_allowlist") == ["ci/out/d972_row36_pent_bridge_p3_receipt_v11_20260824.json", "ci/out/d972_row36_pent_bridge_p3_manifest_v11_20260824.json"], {"run_id": RUN_ID, "receipt": manifest_receipt, "manifest_bytes": MANIFEST_BYTES, "manifest_sha256": MANIFEST_SHA256})
    add_check(checks, failures, "BASELINE_V2_BOUND", baseline.get("schema") == "d972-row36-pent-bridge-independent-contract/v2" and baseline.get("self_digest_sha256") == BASELINE_V2_SELF_SHA256 and digest({k: v for k, v in baseline.items() if k != "self_digest_sha256"}) == BASELINE_V2_SELF_SHA256, {"schema": baseline.get("schema"), "self_digest": baseline.get("self_digest_sha256")})
    firewall = receipt.get("firewall", {})
    forbidden_expected = ["producer source", "producer helpers", "producer report", "producer logs", "GAP worker/result", "transition tables", "other checker artifacts"]
    add_check(checks, failures, "PRODUCER_FIREWALL", firewall.get("checker_source_opened_or_imported") is False and firewall.get("checker_report_opened") is False and firewall.get("quotient_canary_rerun") is False and manifest.get("checker_handoff_forbidden") == forbidden_expected, {"receipt": firewall, "manifest_forbidden": manifest.get("checker_handoff_forbidden")})
    promotion = receipt.get("promotion_boundary", {})
    add_check(checks, failures, "PROMOTION_GUARDS", promotion == {"K2_name": None, "all_prime_promotion": False, "independent_row_checker_pending": True, "mode_token": None, "row_gate_crosschecked": False} and manifest.get("promotion_boundary") == {"K2_name": None, "all_prime_inference": False, "independent_checker_required": True, "mode_token": None}, {"receipt": promotion, "manifest": manifest.get("promotion_boundary")})

    target = receipt.get("frozen_target", {})
    target_ok = target.get("row_index_zero_based") == 36 and target.get("full_row") == baseline["row36"]["row"] and target.get("target_key") == baseline["row36"]["key"] and target.get("archived_word") == baseline["row36"]["archived_word"] and target.get("full_row_sha256") == baseline["row36"]["full_row_sha256"] and target.get("target_key_sha256") == baseline["row36"]["target_key_sha256"] and target.get("archived_word_sha256") == baseline["row36"]["word_sha256"] and target.get("central_m_lifts_in_order") == [0, 18]
    add_check(checks, failures, "FROZEN_ROW36_EXACT", target_ok, target)
    isolation = receipt.get("isolation_binding", {})
    isolation_ok = all(isolation.get(key) is True for key in ("D4p_fully_invariant", "Hp_diamond_equals_Hp", "Hp_equals_K1_intersection_D4p", "K1_isolated")) and isolation.get("pins") == ["461c5e60e13c4034dcb7f2fcef87e42d8b7dfd5b1f6148a944a4d8bae7d42e26", "15e597396a63a5c92beec2e8b17abc3430cac6555f645ec1cb9b805d3a32ce23"]
    add_check(checks, failures, "ISOLATION_DIAMOND_SINGLETON", isolation_ok, isolation)

    q3 = replayed["q3_transition"]
    q3_ok = q3["state_count"] == q3["semantic_unique"] == 2187 and q3["shape_ok"] and all(q3["digest_checks"].values()) and not q3["native_edge_mismatches"] and not q3["paper_left_edge_mismatches"] and not q3["inverse_mismatches"]
    add_check(checks, failures, "Q3_TYPED_TRANSITION_BRIDGE", q3_ok, q3)
    relation = replayed["relation_audit"]
    gate = receipt["collector_and_map_gates"]["literal_A18_source_relator_gate"]
    old_flags = [True, True, False, True, True, False, False, False, True, True]
    add_check(checks, failures, "LITERAL_A18_TEN_RELATORS", relation["literal_flags"] == [True] * 10 and gate.get("literal_all_relators_preserved") is True and gate.get("literal_relator_gate_row_count") == 10 and gate.get("a18_paper_to_native_rule") == "identity: consume each displayed group product in literal written order", {"independent": relation["literal_flags"], "receipt_rows": gate.get("literal_relator_gate_row_count")})
    add_check(checks, failures, "OLD_A18_REVERSAL_REJECTED", relation["old_reversal_flags"] == old_flags and gate.get("old_reversal_mutant_accepted_as_coface") is False and gate.get("reversal_mutant_accepted_as_coface") is False, {"independent": relation["old_reversal_flags"], "expected": old_flags})
    semantics = receipt["predicate_ledger"]["semantics"]
    convention_ok = semantics == {"charming": "f lies in the full joint derived subgroup", "gentle_310": "theta(f)*f=1, theta(x)=y, theta(y)=x", "gentle_311": "g*tau(g)*tau^2(g)=1, g=f*y^m, tau(x)=y, tau(y)=x^-1*y^-1", "literal_Dpap_native": "F*E*C*B^-1*A^-1", "native_word_serialization": True, "old_section_9_1_mutant_native": "A^-1*B^-1*C*E*F", "onto_generators_native": ["x^(2m+1)", "f*y^(2m+1)*f^-1"]} and gate.get("Dpap_outer_factor_bridge_separate") is True
    add_check(checks, failures, "TYPED_PAPER_NATIVE_PREDICATE_CONVENTION", convention_ok, {"paper_factors": PAPER_FACTORS, "native_literal": NATIVE_LITERAL, "receipt": semantics})

    image = receipt.get("marked_joint_image", {})
    common = image.get("common_quotient", {})
    group = replayed["group_reconstruction"]
    joint_ok = image.get("K1_factor_order") == 11757312 and image.get("Qp_order") == 2187 and image.get("actual_index") == image.get("joint_order") == 25713241344 and group["G36_order"] == 23328 and group["PSL2_8_order"] == 504 and group["Q3_order"] == 2187 and group["Q3_derived_order_from_exponent_kernel"] == 27
    add_check(checks, failures, "MARKED_JOINT_DIRECT_PRODUCT", joint_ok, {"receipt": {k: image.get(k) for k in ("K1_factor_order", "Qp_order", "actual_index", "joint_order")}, "independent": group})
    common_ok = common.get("order") == 1 and common.get("maximal_common_quotient") is True and common.get("G36_abelianization_order") == 16 and replayed["prime_contract"]["common_quotient_order"] == 1
    add_check(checks, failures, "MAXIMAL_COMMON_QUOTIENT_TRIVIAL", common_ok, {"receipt": common, "independent": replayed["prime_contract"]["common_quotient_reason"]})

    kernel = receipt["marked_joint_kernel"]
    kernel_replay = replayed["kernel_roster"]
    kernel_ok = kernel.get("order") == kernel_replay["receipt_count"] == kernel_replay["expected_count"] == 17496 and kernel.get("roster_sha256") == kernel_replay["receipt_digest"] and not kernel_replay["mismatches"] and kernel_replay["external_q_unique"] == kernel_replay["external_final_q_unique"] == 2187
    add_check(checks, failures, "COMPLETE_ORDERED_JOINT_KERNEL", kernel_ok, kernel_replay)
    baseline_prime = baseline["prime_contracts"]["3"]
    baseline_roster_ok = replayed["prime_contract"]["raw_row_count"] == 34992 and replayed["prime_contract"]["raw_coordinate_roster_sha256"] == baseline_prime["raw_coordinate_roster_sha256"] and baseline_prime["raw_row_count"] == 34992
    add_check(checks, failures, "BASELINE_34992_COORDINATE_ROSTER", baseline_roster_ok, {"independent": replayed["prime_contract"]["raw_coordinate_roster_sha256"], "baseline": baseline_prime["raw_coordinate_roster_sha256"]})

    words = replayed["words"]
    words_ok = words["row_count"] == 34992 and words["unique_signed_words"] == words["explicit_finite_section_rows"] == 17496 and words["unique_joint_coordinates"] == 34992 and not words["mismatches"] and words["typed_h1_hash_matches"] == words["typed_h2_hash_matches"] == 34992 and words["reversed_word_discriminator_index_zero_based"] is not None
    add_check(checks, failures, "EXPLICIT_FINITE_SECTION_AND_CANONICAL_WORD_REPLAY", words_ok, words)

    predicates = replayed["predicates"]
    expected_onto_cache = {"G36": 1, "PSL2_8": 1, "Qp": 9}
    receipt_onto_cache = {
        component: accounting.get("distinct_generator_pairs")
        for component, accounting in receipt.get("onto_cache_accounting", {}).items()
    }
    predicate_ok = (
        not predicates["mismatches"]
        and predicates["reason_counts"] == EXPECTED_REASONS
        and predicates["sequential_counts"] == EXPECTED_SEQUENTIAL
        and predicates["survivor_count"] == 6
        and predicates["onto_cache_distinct_pairs"] == expected_onto_cache
        and receipt_onto_cache == expected_onto_cache
    )
    add_check(checks, failures, "FULL_SAME_WORD_JOINT_PREDICATE_REPLAY", predicate_ok, predicates)

    q4 = replayed["q4"]
    q4_ok = q4["algebra_filtration_dimensions"] == (1, 6, 25, 90) and not q4["direct_context_sample_mismatches"] and not q4["batch_algebra_sample_mismatches"] and not q4["row_mismatches"] and all(item["bijection_on_observed_classes"] for item in q4["factor_partition_bridges"]) and q4["literal_partition_bridge"]["bijection_on_observed_classes"] and q4["mutant_partition_bridge"]["bijection_on_observed_classes"] and q4["semantic_identity_all_row_count"] == 144 and q4["semantic_identity_survivor_count"] == 6 and q4["literal_mutant_distinct_unique_word_count"] > 0
    add_check(checks, failures, "FULL_34992_SAME_WORD_DPAP_REPLAY", q4_ok, q4)

    ledger = receipt["predicate_ledger"]
    complete_rows = ledger["complete_rows"]
    survivor_rows = ledger["actual_survivor_roster"]
    aggregate_payload = receipt["aggregate_payload"]
    aggregate_digests = {
        "complete_rows": digest(complete_rows),
        "survivors": digest(survivor_rows),
        "aggregate": digest(aggregate_payload),
    }
    aggregate_ok = ledger["complete_rows_sha256"] == aggregate_digests["complete_rows"] == aggregate_payload["row_ledger_sha256"] and ledger["actual_survivor_roster_sha256"] == aggregate_digests["survivors"] == aggregate_payload["actual_survivor_roster_sha256"] and receipt["aggregate_sha256"] == aggregate_digests["aggregate"] and ledger["rejection_reason_counts"] == predicates["reason_counts"] and ledger["sequential_counts"] == predicates["sequential_counts"] and ledger["actual_survivor_count"] == predicates["survivor_count"] and ledger["nonidentity_defect_row_count"] == 34848 and ledger["onto_evaluated_for_every_materialized_row"] is True
    add_check(checks, failures, "AGGREGATES_AND_OUTCOME_LEDGER", aggregate_ok, {"digests": aggregate_digests, "reasons": ledger["rejection_reason_counts"], "sequential": ledger["sequential_counts"], "survivors": ledger["actual_survivor_count"]})

    claim = receipt["claim_cover_pent_canary_2"]
    claim_ok = claim.get("token") == "CLAIM-COVER-PENT-CANARY-2" and claim.get("raw_count") == claim.get("evaluated_count") == claim.get("expected_count") == 34992 and claim.get("raw_equals_evaluated_equals_expected") is True and claim.get("no_omission") is True and claim.get("no_duplicate") is True and claim.get("all_rows_reduce_to_frozen_key") is True and claim.get("evaluated_row_ledger_sha256") == ledger["complete_rows_sha256"] and len({(row["m"], row["L_index_zero_based"], row["hall_index_zero_based"]) for row in complete_rows}) == 34992
    add_check(checks, failures, "CLAIM_COVER_PENT_CANARY_2", claim_ok, claim)

    declared_controls = receipt.get("destructive_controls", [])
    independent_controls = {
        "omission": len(complete_rows[:-1]) != 34992,
        "duplication": len({(row["m"], row["L_index_zero_based"], row["hall_index_zero_based"]) for row in complete_rows[:-1] + [complete_rows[-2]]}) != 34992,
        "wrong_p2_common_quotient": baseline["prime_contracts"]["2"]["common_quotient_order"] != baseline_prime["common_quotient_order"],
        "hall_mutation": digest([[0, 0, 0, 0, 1]] + [row["hall_vector_abedh"] for row in kernel["full_roster"][1:]]) != digest([row["hall_vector_abedh"] for row in kernel["full_roster"]]),
        "row_shift": digest(baseline["row36"]["row"]) == baseline["row36"]["full_row_sha256"],
        "central_lifts": all(row["m"] in (0, 18) for row in complete_rows),
        "isolation": isolation_ok,
        "charming_without_onto": all(not row["passed"] or (row["charming"] and row["onto"]) for row in complete_rows),
        "both_hexagons": all("literal_gentle_hexagon_310" in row and "literal_gentle_hexagon_311" in row for row in complete_rows),
        "same_word_Dpap": all(row["word_sha256"] == row["Dpap_same_word_sha256"] for row in complete_rows),
        "word_order": words["reversed_word_discriminator_index_zero_based"] is not None,
        "A18_reversal": relation["old_reversal_flags"] != [True] * 10,
        "Dpap_order": q4["literal_mutant_distinct_unique_word_count"] > 0,
        "target_key": all(row["reduction_key_sha256"] == baseline["row36"]["target_key_sha256"] for row in complete_rows),
        "single_representative": len(complete_rows) == 34992,
        "early_stop_negative": claim.get("evaluated_count") == 34992,
        "aggregate_mutation": digest({**aggregate_payload, "sequential_counts": {}}) != receipt["aggregate_sha256"],
        "prime_scope": receipt.get("prime") == 3 and promotion.get("all_prime_promotion") is False,
        "no_mode_or_K2": promotion.get("mode_token") is None and promotion.get("K2_name") is None,
        "quotient_not_row_cover": baseline["scope"]["p3_row_claim_cover_crosschecked"] is False,
    }
    controls_ok = len(declared_controls) == 11 and all(item.get("rejected") is True for item in declared_controls) and all(independent_controls.values())
    add_check(checks, failures, "DESTRUCTIVE_CONTROLS_AND_PROMOTION_GUARDS", controls_ok, {"declared_count": len(declared_controls), "declared_all_rejected": all(item.get("rejected") is True for item in declared_controls), "independent": independent_controls})

    first = None
    if failures:
        first_id = failures[0]
        first_check = next(item for item in checks if item["id"] == first_id)
        first = {"check_id": first_id, "detail": first_check["detail"]}
    status = "PASS" if not failures else "STOP"
    verdict = {
        "schema": "d972-row36-pent-bridge-p3-outcome-independent-crosscheck/v1",
        "date": "2026-08-24",
        "author_role": "independent Luna p3 fixed-row36 checker",
        "crosscheck_status": status,
        "terminal_token": "PENT159O_ROW36_P3_CROSSCHECK_PASS__CLAIM_COVER_CLOSED__SCOPED" if status == "PASS" else "PENT159O_ROW36_P3_CROSSCHECK_STOP__FIRST_MISMATCH",
        "first_mismatch": first,
        "failures": failures,
        "handoff": {
            "run_id": RUN_ID,
            "receipt": {"path": str(RECEIPT_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": RECEIPT_BYTES, "sha256": RECEIPT_SHA256},
            "manifest": {"path": str(MANIFEST_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": MANIFEST_BYTES, "sha256": MANIFEST_SHA256},
        },
        "bound_lineage": {
            "contract_v1": {"path": str(CONTRACT_V1_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": CONTRACT_V1_BYTES, "sha256": CONTRACT_V1_SHA256},
            "contract_v2": {"path": str(CONTRACT_V2_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": CONTRACT_V2_BYTES, "sha256": CONTRACT_V2_SHA256},
            "baseline_v2": {"path": str(BASELINE_V2_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": BASELINE_V2_BYTES, "sha256": BASELINE_V2_SHA256, "self_digest_sha256": BASELINE_V2_SELF_SHA256},
            "Jennings_engine": {"path": str(ENGINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": ENGINE_BYTES, "sha256": ENGINE_SHA256},
        },
        "firewall": {
            "receipt_and_manifest_bound_before_parse": True,
            "producer_source_helper_prereg_Q3_transition_Q4_worker_report_log_opened_or_imported": False,
            "other_prime_or_cross_lane_outcome_opened_or_imported": False,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
        },
        "semantic_replay": replayed,
        "checks": checks,
        "scoped_result": {
            "prime": 3,
            "row36_coordinate_universe": "34,992/34,992 complete, unique, exact reduction",
            "actual_survivors": predicates["survivor_count"],
            "survivor_indices_zero_based": predicates["survivor_indices_zero_based"],
            "survivor_Dpap_identity_count": q4["semantic_identity_survivor_count"],
            "claim_cover_crosschecked": status == "PASS",
            "K2_or_mode_inference": False,
            "all_prime_inference": False,
            "verified": False,
        },
        "scope": {
            "p3_row_claim_cover_crosschecked": status == "PASS",
            "p2_claim_replayed_or_inferred": False,
            "K2_named": False,
            "mode_token_emitted": False,
            "all_prime_inference": False,
            "verified": False,
        },
    }
    verdict["self_digest_sha256"] = digest(verdict)
    return verdict


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=pathlib.Path, default=RECEIPT_PATH)
    parser.add_argument("--manifest", type=pathlib.Path, default=MANIFEST_PATH)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    receipt_bytes = bind_file(args.receipt, RECEIPT_BYTES, RECEIPT_SHA256)
    manifest_bytes = bind_file(args.manifest, MANIFEST_BYTES, MANIFEST_SHA256)
    contract = load_module(CONTRACT_V1_PATH, CONTRACT_V1_BYTES, CONTRACT_V1_SHA256, "row36_contract_v1_for_p3_outcome")
    load_module(CONTRACT_V2_PATH, CONTRACT_V2_BYTES, CONTRACT_V2_SHA256, "row36_contract_v2_bound_for_p3_outcome")
    engine = load_module(ENGINE_PATH, ENGINE_BYTES, ENGINE_SHA256, "Jennings_engine_for_p3_outcome")
    baseline_bytes = bind_file(BASELINE_V2_PATH, BASELINE_V2_BYTES, BASELINE_V2_SHA256)
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    baseline = json.loads(baseline_bytes)
    replayed = replay(engine, contract, baseline, receipt)
    verdict = validate(receipt, manifest, baseline, replayed)
    elapsed = time.perf_counter() - started
    payload = canonical_bytes(verdict) + b"\n"
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    args.verdict_out.write_bytes(payload)
    print(json.dumps({
        "status": verdict["crosscheck_status"],
        "terminal_token": verdict["terminal_token"],
        "first_mismatch": verdict["first_mismatch"],
        "survivors": verdict["scoped_result"]["actual_survivors"],
        "verdict_path": str(args.verdict_out),
        "verdict_bytes": len(payload),
        "verdict_sha256": hashlib.sha256(payload).hexdigest(),
        "self_digest_sha256": verdict["self_digest_sha256"],
        "runtime_seconds": round(elapsed, 6),
    }, sort_keys=True))
    return 0 if verdict["crosscheck_status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Independent replay checker for the bounded solvable B4 quotient.

This checker does not import the GAP producer.  It authenticates the pinned
canonical input, rebuilds the exact 158 original relators and 972 roof norms,
and interprets the receipt's 25-generator PC table as an explicit
``C2^5``-by-``C9^10`` affine group.  An all-pass finite image remains UNKNOWN:
the receipt is not an upper bound on the presented group.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
TRANSPORT_SHA = "535d033019140e76cb9d3d7452b3e551c156f50ce74728b76bf6238d81806323"
WORD_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
REL_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
SIMPLE_REL_SHA = "6d614c32365753d62477cad8803420ffa58bcca0b5d18b0e5eadaaf6bf81b35a"
SIMPLE_NORM_SHA = "127f029a2bafc7f8adf249b8c5f37cda594b105d3e1b567ba00400771cdca63e"
MAP_SHA = "a6fac0773fcd9e44e6de57c1c967f912836c4fb89059b1e356da9aec9f3e0da7"
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))


def digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def free_reduce(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        if not isinstance(x, int) or isinstance(x, bool) or x == 0 or abs(x) > 6:
            raise ValueError("F6 signed-letter drift")
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def rho_image(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        image = list(RHO[abs(x) - 1])
        if x < 0:
            image = [-y for y in reversed(image)]
        out.extend(image)
    return free_reduce(out)


def exact_norm(word: list[int]) -> list[int]:
    current = free_reduce([(1 if x > 0 else -1) if abs(x) == 1 else
                           (4 if x > 0 else -4) for x in word])
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        current = rho_image(current)
    out: list[int] = []
    for row in reversed(orbit):
        out = free_reduce(out + row)
    return out


def require_words(value: Any, count: int, width: int, name: str) -> list[list[int]]:
    if not isinstance(value, list) or len(value) != count:
        raise ValueError(name + " count drift")
    out: list[list[int]] = []
    for row in value:
        if (not isinstance(row, list) or
                any(not isinstance(x, int) or isinstance(x, bool) or x == 0 or abs(x) > width
                    for x in row)):
            raise ValueError(name + " signed-word drift")
        out.append(list(row))
    return out


def substitute(word: list[int], images: list[list[int]], width: int) -> list[int]:
    out: list[int] = []
    for x in word:
        if not isinstance(x, int) or isinstance(x, bool) or x == 0 or abs(x) > width:
            raise ValueError("substitution letter drift")
        image = list(images[abs(x) - 1])
        if x < 0:
            image = [-y for y in reversed(image)]
        out = free_reduce(out + image)
    return out


def load_canonical(source_path: Path, words_path: Path) -> tuple[dict[str, Any], list[list[int]]]:
    source_raw = source_path.read_bytes()
    if hashlib.sha256(source_raw).hexdigest() != SOURCE_SHA:
        raise ValueError("canonical source SHA drift")
    source = json.loads(source_raw.decode("utf-8"))
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("canonical source schema drift")
    rels = require_words(source.get("all_relators"), 158, 6, "original relators")
    roofs = require_words(source.get("roof_words"), 972, 2, "roof words")
    if source.get("rho_words") != [list(x) for x in RHO] or source.get("all_relators_sha256") != REL_SHA:
        raise ValueError("canonical relator/rho pin drift")
    if digest(rels) != REL_SHA:
        raise ValueError("canonical relator digest drift")
    words_raw = words_path.read_bytes()
    if hashlib.sha256(words_raw).hexdigest() != WORD_SHA:
        raise ValueError("word artifact SHA drift")
    words = json.loads(words_raw.decode("utf-8"))
    if words.get("schema") != "d972-b4-word-key-artifact/v1" or words.get("count") != 972:
        raise ValueError("word artifact schema drift")
    rows = words.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("word artifact row count drift")
    normalized: list[list[Any]] = []
    for i, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word artifact row shape drift")
        m, key, word = row
        if word == "":
            if i not in (0, 891):
                raise ValueError("unexpected legacy empty word")
            word = []
        if not isinstance(word, list):
            raise ValueError("word artifact word type drift")
        normalized.append([m, key, [int(x) for x in word]])
    if digest(normalized) != words.get("canonical_bytes_sha256"):
        raise ValueError("word artifact canonical digest drift")
    norms = [exact_norm(row[2]) for row in normalized]
    if digest(norms) != NORM_SHA:
        raise ValueError("canonical norm digest drift")
    source["all_relators"] = rels
    source["roof_words"] = roofs
    source["_norms"] = norms
    return source, norms


def load_transport(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TRANSPORT_SHA:
        raise ValueError("transport receipt SHA drift")
    obj = json.loads(raw.decode("utf-8"))
    pins = {
        "schema": "d972-b4-u-simplified-transport/v1",
        "source_sha256": SOURCE_SHA,
        "relator_sha256": REL_SHA,
        "word_artifact_sha256": WORD_SHA,
        "roof_norm_sha256": NORM_SHA,
        "simple_relators_sha256": SIMPLE_REL_SHA,
        "simple_norms_sha256": SIMPLE_NORM_SHA,
        "transport_maps_sha256": MAP_SHA,
    }
    for key, value in pins.items():
        if obj.get(key) != value:
            raise ValueError("transport pin drift: " + key)
    if obj.get("simple_generator_count") != 5 or obj.get("simple_relator_count") != 141:
        raise ValueError("transport shape drift")
    rels = require_words(obj.get("simple_relators"), 141, 5, "simple relators")
    norms = require_words(obj.get("simple_norm_words"), 972, 5, "simple norms")
    if digest(rels) != SIMPLE_REL_SHA or digest(norms) != SIMPLE_NORM_SHA:
        raise ValueError("transport word digest drift")
    m_u_s = require_words(obj.get("original_to_simple_words"), 6, 5, "U-to-simple map")
    m_s_u = require_words(obj.get("simple_to_original_words"), 5, 6, "simple-to-U map")
    if digest([m_u_s, m_s_u]) != MAP_SHA:
        raise ValueError("transport map digest drift")
    obj["simple_relators"] = rels
    obj["simple_norm_words"] = norms
    obj["original_to_simple_words"] = m_u_s
    return obj


class AffinePC:
    """Replay the receipt's PCGS as C2^5 acting diagonally on C9^10."""

    def __init__(self, target: dict[str, Any]):
        self.orders = target.get("pcgs_relative_orders")
        self.powers = target.get("pcgs_power_relations")
        rows = target.get("pcgs_conjugate_relations")
        self.images = target.get("generator_images")
        if self.orders != [2] * 5 + [3] * 20 or not isinstance(self.powers, list) or len(self.powers) != 25:
            raise ValueError("PCGS relative-order shape drift")
        if not isinstance(rows, list) or len(rows) != 300:
            raise ValueError("PCGS conjugate-row count drift")
        if not isinstance(self.images, list) or len(self.images) != 5:
            raise ValueError("generator-image count drift")
        for row in self.powers:
            if not isinstance(row, list) or len(row) != 25:
                raise ValueError("PCGS power-row shape drift")
            if any(not isinstance(x, int) or isinstance(x, bool) or x < 0 or x >= self.orders[i]
                   for i, x in enumerate(row)):
                raise ValueError("PCGS power exponent drift")
        self.conj: dict[tuple[int, int], list[int]] = {}
        for row in rows:
            if not isinstance(row, list) or len(row) != 3:
                raise ValueError("PCGS conjugate-row shape drift")
            i, j, vec = row
            if not isinstance(i, int) or not isinstance(j, int) or not (2 <= i <= 25 and 1 <= j < i):
                raise ValueError("PCGS conjugate indices drift")
            if (i - 1, j - 1) in self.conj or not isinstance(vec, list) or len(vec) != 25:
                raise ValueError("PCGS conjugate vector drift")
            if any(not isinstance(x, int) or isinstance(x, bool) or x < 0 or x >= self.orders[k]
                   for k, x in enumerate(vec)):
                raise ValueError("PCGS conjugate exponent drift")
            self.conj[(i - 1, j - 1)] = vec
        self.pairs: list[tuple[int, int, int]] = []
        used: set[int] = set()
        for i in range(5, 15):
            nz = [(k, x) for k, x in enumerate(self.powers[i]) if x]
            if len(nz) != 1 or nz[0][0] < 15 or nz[0][1] not in (1, 2):
                raise ValueError("C9 pair presentation drift")
            self.pairs.append((i, nz[0][0], nz[0][1]))
            used.add(nz[0][0])
        if len(used) != 10:
            raise ValueError("C9 pair coverage drift")
        self.coord = {i: k for k, (i, _, _) in enumerate(self.pairs)}
        self.signs = [[0] * 5 for _ in range(10)]
        for i, q, c in self.pairs:
            k = self.coord[i]
            for j in range(5):
                z = self._v_to_z(self.conj[(i, j)])
                if any(z[t] for t in range(10) if t != k) or z[k] not in (1, 8):
                    raise ValueError("diagonal C2 action drift")
                self.signs[k][j] = 1 if z[k] == 1 else -1
                qz = self._v_to_z(self.conj[(q, j)])
                qbase = 3 if c == 1 else 6
                if qz[k] != self.signs[k][j] * qbase % 9:
                    raise ValueError("C9 action compatibility drift")
        self._check_rows()

    @staticmethod
    def _qbase(c: int) -> int:
        return 3 if c == 1 else 6

    def _v_to_z(self, vec: list[int]) -> list[int]:
        if len(vec) != 25 or any(vec[i] for i in range(5)):
            raise ValueError("V-vector has C2 component")
        z = [0] * 10
        for p, q, c in self.pairs:
            z[self.coord[p]] = (vec[p] + self._qbase(c) * vec[q]) % 9
        return z

    def _check_rows(self) -> None:
        for i, j in self.conj:
            vec = self.conj[(i, j)]
            expected = [0] * 25
            if i < 5 or j >= 5:
                expected[i] = 1
                if vec != expected:
                    raise ValueError("identity conjugate row drift")
        for i, vec in enumerate(self.powers):
            if i < 5 or i >= 15:
                if any(vec):
                    raise ValueError("zero power row drift")
            elif self._v_to_z(vec)[self.coord[i]] != 3 or sum(self._v_to_z(vec)) != 3:
                raise ValueError("C9 power row drift")
        if math.prod(self.orders) != 111577100832:
            raise ValueError("PCGS order drift")

    def element_from_vector(self, vec: list[int]) -> tuple[tuple[int, ...], tuple[int, ...]]:
        if not isinstance(vec, list) or len(vec) != 25:
            raise ValueError("element-vector shape drift")
        if any(not isinstance(x, int) or isinstance(x, bool) or x < 0 or x >= self.orders[i]
               for i, x in enumerate(vec)):
            raise ValueError("element-vector exponent drift")
        vv = list(vec)
        b = tuple(vv[:5])
        vv[:5] = [0] * 5
        return b, tuple(self._v_to_z(vv))

    def act(self, b: tuple[int, ...], z: tuple[int, ...]) -> tuple[int, ...]:
        out = []
        for k, x in enumerate(z):
            sign = 1
            for j in range(5):
                if b[j]:
                    sign *= self.signs[k][j]
            out.append(sign * x % 9)
        return tuple(out)

    def mul(self, x: tuple[tuple[int, ...], tuple[int, ...]],
            y: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[tuple[int, ...], tuple[int, ...]]:
        b1, z1 = x
        b2, z2 = y
        return tuple((a + c) % 2 for a, c in zip(b1, b2)), tuple((a + c) % 9 for a, c in zip(self.act(b2, z1), z2))

    def inv(self, x: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[tuple[int, ...], tuple[int, ...]]:
        b, z = x
        return b, tuple(-a % 9 for a in self.act(b, z))

    def evaluate(self, word: list[int], images: list[tuple[tuple[int, ...], tuple[int, ...]]]) -> tuple[tuple[int, ...], tuple[int, ...]]:
        one = ((0,) * 5, (0,) * 10)
        out = one
        inverses = [self.inv(x) for x in images]
        for x in word:
            if not isinstance(x, int) or isinstance(x, bool) or x == 0 or abs(x) > len(images):
                raise ValueError("evaluation word drift")
            out = self.mul(out, images[x - 1] if x > 0 else inverses[-x - 1])
        return out


def verify(receipt: dict[str, Any], transport: dict[str, Any], source: dict[str, Any]) -> dict[str, Any]:
    targets = receipt.get("targets")
    if receipt.get("schema") != "d972-b4-simplified-solvable/v1" or not isinstance(targets, list) or len(targets) != 1:
        raise ValueError("solvable receipt schema/target drift")
    if receipt.get("transport_receipt_sha256") != TRANSPORT_SHA or receipt.get("source_sha256") != SOURCE_SHA:
        raise ValueError("solvable receipt canonical pin drift")
    if receipt.get("simple_relators_sha256") != SIMPLE_REL_SHA or receipt.get("simple_norms_sha256") != SIMPLE_NORM_SHA:
        raise ValueError("solvable receipt word pin drift")
    target = targets[0]
    if target.get("target") != [3] or target.get("status") != "UNKNOWN_ALLPASS":
        raise ValueError("expected prime-3 all-pass target missing")
    if target.get("order") != 111577100832 or target.get("prime_divisors") != [2, 3] or target.get("derived_length") != 2:
        raise ValueError("solvable quotient metadata drift")
    if target.get("bad_count") != 0 or target.get("first_defect") is not None:
        raise ValueError("receipt is not all-pass")
    if target.get("bad_indices") not in ([], ""):
        raise ValueError("unexpected receipt defect indices")
    pc = AffinePC(target)
    images = [pc.element_from_vector(v) for v in target.get("generator_images", [])]
    if len(images) != 5:
        raise ValueError("generator image replay count drift")
    simple_rels = transport["simple_relators"]
    simple_norms = transport["simple_norm_words"]
    one = ((0,) * 5, (0,) * 10)
    simple_rel_bad = [i + 1 for i, w in enumerate(simple_rels) if pc.evaluate(w, images) != one]
    if simple_rel_bad:
        raise ValueError("simple relator defect at " + str(simple_rel_bad[0]))
    simple_norm_bad = [i + 1 for i, w in enumerate(simple_norms) if pc.evaluate(w, images) != one]
    if simple_norm_bad:
        raise ValueError("simple norm defect at " + str(simple_norm_bad[0]))
    map_u_s = transport["original_to_simple_words"]
    original_images = [pc.evaluate(w, images) for w in map_u_s]
    original_rel_bad = [i + 1 for i, w in enumerate(source["all_relators"])
                        if pc.evaluate(w, original_images) != one]
    if original_rel_bad:
        raise ValueError("original relator defect at " + str(original_rel_bad[0]))
    transported_norms = [substitute(w, map_u_s, 6) for w in source["_norms"]]
    if transported_norms != simple_norms:
        raise ValueError("canonical 972 norm transport drift")
    return {
        "schema": "d972-b4-simplified-solvable-independent-check/v1",
        "status": "UNKNOWN_FINITE_SOLVABLE_IMAGE_ALLPASS",
        "target": [3], "quotient_order": 111577100832,
        "pcgs_table_replayed": True, "transport_replayed": True,
        "original_relators_replayed": 158, "simple_relators_replayed": 141,
        "norms_replayed": 972, "terminal_claim": False,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--transport", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--words", type=Path, default=DEFAULT_WORDS)
    args = parser.parse_args(argv)
    source, _ = load_canonical(args.source.resolve(), args.words.resolve())
    transport = load_transport(args.transport.resolve())
    receipt_raw = args.receipt.resolve().read_bytes()
    result = verify(json.loads(receipt_raw.decode("utf-8")), transport, source)
    result["producer_receipt_sha256"] = hashlib.sha256(receipt_raw).hexdigest()
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

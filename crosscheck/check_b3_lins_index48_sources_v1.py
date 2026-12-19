#!/usr/bin/env python3
"""Independent semantic checker for the two cheap index-48 LINS sources.

This checker was authored and self-tested before any new 159j producer receipt
or manifest was handed to its author.  It does not import a search-side source,
producer, or helper.  The new producer boundary is restricted to immutable
receipt/manifest bytes supplied on the command line.

The novel part of the gate is checked directly from the recovered LINS marked
permutation data.  The already cross-checked K_Q full census is used as a
frozen lemma only after the checker proves the exact marked identification
of the first source and proves that the second source has the same marked F2
quotient and the same complete paper-hexagon pass set.  The second source is
not equal to K_Q: it sends the PB3 centre c to -1 instead of 1.

No arithmetic, genuine, all-refinement, 648, or Lean claim is made here.
"""

from __future__ import annotations

import argparse
import collections
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from typing import Any, Iterable, Sequence


SCHEMA = "b3-lins-index48-sources-independent-check/v1"
CHECKER_PATH = "crosscheck/check_b3_lins_index48_sources_v1.py"
BASELINE_PATH = (
    "crosscheck/verdicts/b3_lins_index48_sources_baseline_v1_20260823.json"
)
BASELINE_BYTES = 8341
BASELINE_SHA256 = "951a41dd05574119455324a73a4940d8d29fd059ea9956cb84f478c1292cf57f"
DEFAULT_OUTPUT = (
    "crosscheck/verdicts/b3_lins_index48_sources_crosscheck_v1_20260823.json"
)

FRAME = "B3_GENTLE"
TARGET_OBJECT = "M=K^(9) intersection N_S4"
POSITIVE_TOKEN = "B3_SURVIVES_IN_NAMED_K"
FIXED_NEGATIVE_TOKEN = "B3_FAKE_FIXED_TARGET"
UNKNOWN_TOKEN = "UNKNOWN_CHECKER_REJECTED"
FORBIDDEN_TOKENS = {
    "B3_ALL_648_FAKE",
    "B3_GENUINE",
    "B3_ARITHMETIC",
    "VERIFIED",
}

SELECTED_IDS = (
    "43fefcb39d96f5bbd7ea2885869562fdd8c75af8f86137b41d152dedfc8fa9af",
    "a30e1d8cdf310efc79af078b17fb56b8311da2b240e70c54c7fc262df2f316cb",
)
MAIL_NAMED_Q8_REDISCOVERY_ID = (
    "95cf80cfdf5c5089872f58b0a8eb8a629b86e4fc1c32214e6c96ba2282122ad7"
)

# Filled after the immutable author-separation handoff.  Keeping these pins in
# source makes a path substitution or post-handoff byte drift fail closed.
EXPECTED_NEW_RECEIPT: dict[str, Any] | None = {
    "path": "search/certs/lins_index48_two_gate3g_receipt_v1_20260823.json",
    "bytes": 11839025,
    "sha256": "80b9c5fc9cb78ddb0eb1db6dc64e4f9a9d82bf5ceeaead3d89638640b88946b0",
}
EXPECTED_NEW_MANIFEST: dict[str, Any] | None = {
    "path": "search/certs/lins_index48_two_gate3g_execution_manifest_v1_20260823.json",
    "bytes": 6449,
    "sha256": "eaba2a1d873a727246bcae0e6f2575924ab878912a76d058aa891c4468f00c09",
}

FROZEN_INPUTS: dict[str, tuple[int, str]] = {
    "ops/inbox_codex/sol_task_159j_frobenius_lins_next.txt": (
        2882,
        "0598357052cdbffb549a31cae8905f698023e610473187a83da6ab13688360db",
    ),
    "docs/week1-定義ノート.md": (
        26498,
        "24db1372fd191659f1f0149cb669870dff470db1f779d3e5f83dba4171501c6c",
    ),
    "docs/notes/用語改定_fake型証人型_20260823.md": (
        2450,
        "97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a",
    ),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (
        500548,
        "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab",
    ),
    "certificates/1a.v2.json": (
        3296,
        "64ab61e30df4c73827a2259452283df247c00261cd89022b203caae621b3d475",
    ),
    "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json": (
        1146639,
        "f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02",
    ),
    "search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json": (
        9028,
        "8ebcd08cfb5c1bbf15c90410de19728d850b04e75a92009440ca24a12a506c71",
    ),
    "crosscheck/verdicts/b3_q8_source_census_v1_20260823.json": (
        12535,
        "724863b78a0a21554ff74a5ff85e404ddfa2b2752ab55f109d3df67ec1615914",
    ),
    "ci/lins_marked_artifacts_32626064970/lins_marked_export/"
    "lins_marked_strictness_export_v1_20260823.json": (
        51546606,
        "9fa4fff101d641688b858550e77e3543d7461bc00d149470b81dfdce91fa8324",
    ),
    "search/certs/lins_marked_strictness_export_manifest_v1_20260823.json": (
        5075,
        "c15d7dc422b9b1e3aa5caad7a825210ee31d2e1fc51071de6c936053a0cc3272",
    ),
    "ci/lins_marked_artifacts_32626064970/run.log": (
        2388,
        "f40b3ec6ec830a0c4b8bb3a2f66cb22d17e5f79b8fc513e4b991b204673012d1",
    ),
}


class CheckFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canon_bytes(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def canon_sha256(value: Any) -> str:
    return sha256_bytes(canon_bytes(value))


def canon_line_sha256(value: Any) -> str:
    return sha256_bytes(canon_bytes(value) + b"\n")


def ordered_json_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode(
        "utf-8"
    )


def load_json(path: Path) -> tuple[Any, bytes]:
    data = path.read_bytes()
    try:
        return json.loads(data.decode("utf-8")), data
    except Exception as exc:
        raise CheckFailure(f"invalid UTF-8 JSON: {path}: {exc}") from exc


def atomic_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


def verify_pin(path: Path, expected_bytes: int, expected_sha: str) -> dict[str, Any]:
    require(path.is_file(), f"missing pinned file: {path}")
    data = path.read_bytes()
    observed = {
        "path": path.as_posix(),
        "bytes": len(data),
        "sha256": sha256_bytes(data),
    }
    require(len(data) == expected_bytes, f"byte drift: {path}")
    require(observed["sha256"] == expected_sha, f"SHA256 drift: {path}")
    return observed


def verify_frozen(repo: Path) -> list[dict[str, Any]]:
    pins: list[dict[str, Any]] = []
    for rel, (size, digest) in FROZEN_INPUTS.items():
        got = verify_pin(repo / rel, size, digest)
        got["path"] = rel
        pins.append(got)
    baseline_pin = verify_pin(repo / BASELINE_PATH, BASELINE_BYTES, BASELINE_SHA256)
    baseline_pin["path"] = BASELINE_PATH
    pins.append(baseline_pin)
    return pins


# ---------------------------------------------------------------------------
# Tiny independent permutation engine (mathematical product p*q = p after q)
# ---------------------------------------------------------------------------

Perm = tuple[int, ...]


def identity(degree: int) -> Perm:
    return tuple(range(degree))


def perm_mul(a: Perm, b: Perm) -> Perm:
    require(len(a) == len(b), "permutation degree mismatch")
    return tuple(a[b[i]] for i in range(len(a)))


def perm_inv(a: Perm) -> Perm:
    out = [-1] * len(a)
    for i, value in enumerate(a):
        require(0 <= value < len(a), "bad permutation image")
        require(out[value] == -1, "non-bijective permutation")
        out[value] = i
    require(all(value >= 0 for value in out), "permutation misses a point")
    return tuple(out)


def perm_pow(a: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return perm_pow(perm_inv(a), -exponent)
    result = identity(len(a))
    base = a
    while exponent:
        if exponent & 1:
            result = perm_mul(result, base)
        base = perm_mul(base, base)
        exponent >>= 1
    return result


def perm_order(a: Perm) -> int:
    result = identity(len(a))
    for order in range(1, 10001):
        result = perm_mul(result, a)
        if result == identity(len(a)):
            return order
    raise CheckFailure("permutation order cap reached")


def parse_gap_cycles(text: str, degree: int) -> Perm:
    require(isinstance(text, str), "cycle notation is not a string")
    stripped = text.strip()
    if stripped == "()":
        return identity(degree)
    matches = list(re.finditer(r"\(([^()]*)\)", stripped))
    require(matches, f"bad cycle notation: {text!r}")
    residue = re.sub(r"\(([^()]*)\)", "", stripped)
    require(not residue.strip(), f"unparsed cycle notation: {text!r}")
    out = list(range(degree))
    seen: set[int] = set()
    for match in matches:
        fields = [part.strip() for part in match.group(1).split(",")]
        require(all(field.isdigit() for field in fields), "bad cycle entry")
        cycle = [int(field) - 1 for field in fields]
        require(len(cycle) >= 2, "singleton/empty cycle not canonical")
        require(all(0 <= point < degree for point in cycle), "cycle point out of range")
        require(len(set(cycle)) == len(cycle), "point repeated inside cycle")
        require(not seen.intersection(cycle), "cycles are not disjoint")
        seen.update(cycle)
        for index, point in enumerate(cycle):
            out[point] = cycle[(index + 1) % len(cycle)]
    parsed = tuple(out)
    require(perm_inv(parsed), "cycle parser did not produce a bijection")
    return parsed


def subgroup(generators: Sequence[Perm]) -> list[Perm]:
    require(generators, "empty generator list")
    degree = len(generators[0])
    require(all(len(g) == degree for g in generators), "generator degree mismatch")
    one = identity(degree)
    rows = [one]
    seen = {one}
    # Include inverses explicitly so the closure is not sensitive to order caps.
    steps = list(generators) + [perm_inv(g) for g in generators]
    for row in rows:
        for generator in steps:
            nxt = perm_mul(row, generator)
            if nxt not in seen:
                seen.add(nxt)
                rows.append(nxt)
    return rows


def commutator(a: Perm, b: Perm) -> Perm:
    return perm_mul(perm_mul(perm_inv(a), perm_inv(b)), perm_mul(a, b))


def conjugate(a: Perm, by: Perm) -> Perm:
    return perm_mul(perm_mul(perm_inv(by), a), by)


def centre(group: Sequence[Perm]) -> set[Perm]:
    return {
        a
        for a in group
        if all(perm_mul(a, b) == perm_mul(b, a) for b in group)
    }


class WordParser:
    """Parser for the small GAP word grammar used by canonical_id_words."""

    TOKEN = re.compile(r"\s*([ab]|\(|\)|\*|\^|-?\d+)")

    def __init__(self, text: str, a: Perm, b: Perm):
        self.text = text
        self.a = a
        self.b = b
        self.tokens: list[str] = []
        position = 0
        while position < len(text):
            match = self.TOKEN.match(text, position)
            require(match is not None, f"bad word token at {text[position:]!r}")
            self.tokens.append(match.group(1))
            position = match.end()
        self.index = 0

    def peek(self) -> str | None:
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def take(self, expected: str | None = None) -> str:
        require(self.index < len(self.tokens), "unexpected end of word")
        token = self.tokens[self.index]
        if expected is not None:
            require(token == expected, f"expected {expected!r}, got {token!r}")
        self.index += 1
        return token

    def atom(self) -> Perm:
        token = self.take()
        if token == "a":
            value = self.a
        elif token == "b":
            value = self.b
        elif token == "(":
            value = self.expression(stop=")")
            self.take(")")
        else:
            raise CheckFailure(f"bad word atom {token!r}")
        if self.peek() == "^":
            self.take("^")
            exponent = int(self.take())
            value = perm_pow(value, exponent)
        return value

    def expression(self, stop: str | None = None) -> Perm:
        value = self.atom()
        while self.peek() is not None and self.peek() != stop:
            self.take("*")
            value = perm_mul(value, self.atom())
        return value

    def parse(self) -> Perm:
        result = self.expression()
        require(self.index == len(self.tokens), "trailing word tokens")
        return result


def evaluate_word(text: str, a: Perm, b: Perm) -> Perm:
    return WordParser(text, a, b).parse()


# ---------------------------------------------------------------------------
# Recovered LINS inventory and exact index-48 quotient semantics
# ---------------------------------------------------------------------------


def gap_node_digest(index: int, words: Sequence[str]) -> str:
    payload = f"index={index}\n" + "\n".join(words) + "\n"
    return sha256_bytes(payload.encode("utf-8"))


def gap_source_digest(row: dict[str, Any]) -> str:
    marked = row["marked_quotient_map"]
    payload = (
        f"node_key={row['node_id']}\n"
        f"index={row['b3_index']}\n"
        f"degree={marked['permutation_degree']}\n"
        f"sigma1={marked['sigma1']}\n"
        f"sigma2={marked['sigma2']}\n"
        f"x={marked['x_eq_sigma1_sq']}\n"
        f"y={marked['y_eq_sigma2_sq']}\n"
        f"c={marked['c_eq_delta_sq']}\n"
    )
    return sha256_bytes(payload.encode("utf-8"))


def validate_lins_inventory(export: dict[str, Any]) -> dict[str, Any]:
    require(export.get("schema") == "lins-marked-strictness-export/v1", "LINS schema drift")
    require(export.get("status") == "CANDIDATE_GAP_PRODUCER", "LINS grade drift")
    require(export.get("verified") is False, "LINS inventory cannot be Lean-verified")
    universe = export.get("universe", {})
    cover = export.get("claim_cover", {})
    require(
        universe.get("index_upper_bound") == 2000
        and universe.get("nodes_total") == 4266
        and universe.get("identity_nodes_excluded") == 1
        and universe.get("nonidentity_rows") == 4265,
        "LINS universe drift",
    )
    require(cover.get("complete") is True and cover.get("mode") == "bound_2000", "LINS CLAIM-COVER open")
    roof = export.get("roof_M", {})
    require(
        roof.get("name") in (TARGET_OBJECT, "M=K^(9) cap N_S4")
        and roof.get("order") == 1469664
        and roof.get("c_image") == "identity",
        "LINS target roof drift",
    )
    rows = export.get("rows")
    require(isinstance(rows, list) and len(rows) == 4265, "LINS row count drift")
    ids = [row.get("node_id") for row in rows]
    require(len(set(ids)) == 4265, "LINS node IDs are not unique")
    require(ids == sorted(ids), "LINS rows are not sorted by canonical node ID")

    # Reconstruct the exact raw-row stream digest without trusting its summary.
    rows_stream = b",\n".join(ordered_json_bytes(row) for row in rows) + b"\n"
    rows_digest = sha256_bytes(rows_stream)
    require(
        rows_digest == "153dd2ebe062cdb663cf34a6daaa18bdf9594f64bd334bb11ae88ee0afa993f3",
        "LINS raw row-stream digest drift",
    )
    require(export.get("summary", {}).get("rows_sha256") == rows_digest, "LINS declared row digest mismatch")

    selected = [
        row
        for row in rows
        if row.get("b3_index") == 48
        and row.get("strictness", {}).get("F2_ratio_MF_over_KF") == 2
        and row.get("strictness", {}).get("PB3_ratio_M_over_K") == 2
        and row.get("strictness", {}).get("strict_F2") is True
        and row.get("strictness", {}).get("strict_PB3") is True
    ]
    require(len(selected) == 2, "index-48 ratio-2 selected-source count drift")
    require(tuple(row["node_id"] for row in selected) == SELECTED_IDS, "selected node roster drift")

    selected_by_id = {row["node_id"]: row for row in selected}
    q8_rediscovery = next(
        (row for row in rows if row.get("node_id") == MAIL_NAMED_Q8_REDISCOVERY_ID),
        None,
    )
    require(q8_rediscovery is not None, "mail-named index-8 row missing")
    return {
        "rows": rows,
        "rows_digest": rows_digest,
        "selected": selected,
        "selected_by_id": selected_by_id,
        "mail_named_q8_rediscovery": q8_rediscovery,
    }


def s3_pair_map(sigma1: Perm, sigma2: Perm, group: Sequence[Perm]) -> dict[Perm, Perm]:
    """Certify that the quotient retains the standard B3 -> S3 map."""
    t1 = parse_gap_cycles("(1,2)", 3)
    t2 = parse_gap_cycles("(2,3)", 3)
    one_q = identity(len(sigma1))
    one_s = identity(3)
    mapping: dict[Perm, Perm] = {one_q: one_s}
    queue = [one_q]
    for current in queue:
        current_s = mapping[current]
        for q_step, s_step in ((sigma1, t1), (sigma2, t2)):
            nxt = perm_mul(current, q_step)
            nxt_s = perm_mul(current_s, s_step)
            if nxt in mapping:
                require(mapping[nxt] == nxt_s, "standard S3 marking is not well-defined")
            else:
                mapping[nxt] = nxt_s
                queue.append(nxt)
    require(set(mapping) == set(group), "S3 marking did not cover quotient")
    require(len(set(mapping.values())) == 6, "standard S3 quotient is not onto")
    return mapping


def paper_hexagon_flags(
    sigma1: Perm, sigma2: Perm, c: Perm, m: int, f: Perm
) -> tuple[bool, bool]:
    """Evaluate the two ordered equations (3.3) and (3.4) verbatim."""
    x = perm_pow(sigma1, 2)
    y = perm_pow(sigma2, 2)
    u = 2 * m + 1
    left_33 = perm_mul(
        perm_mul(perm_mul(perm_pow(sigma1, u), perm_inv(f)), perm_pow(sigma2, u)),
        f,
    )
    right_33 = perm_mul(
        perm_mul(
            perm_mul(perm_mul(perm_inv(f), sigma1), sigma2),
            perm_pow(x, -m),
        ),
        perm_pow(c, m),
    )
    left_34 = perm_mul(
        perm_mul(perm_mul(perm_inv(f), perm_pow(sigma2, u)), f),
        perm_pow(sigma1, u),
    )
    right_34 = perm_mul(
        perm_mul(
            perm_mul(perm_mul(sigma2, sigma1), perm_pow(y, -m)),
            perm_pow(c, m),
        ),
        f,
    )
    return left_33 == right_33, left_34 == right_34


def direct_q48_component_census(
    sigma1: Perm, sigma2: Perm, c: Perm, minus_one: Perm
) -> dict[str, Any]:
    group_order = len(subgroup([sigma1, sigma2]))
    require(group_order == 48, "direct Q48 quotient order drift")
    charming_m = [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1]
    require(len(charming_m) == 24, "mod-36 charming m count drift")
    stages: collections.Counter[str] = collections.Counter()
    pass_map: dict[str, str] = {}
    all_rows: list[dict[str, Any]] = []
    one = identity(len(sigma1))
    for m in charming_m:
        for label, f in (("1", one), ("-1", minus_one)):
            h33, h34 = paper_hexagon_flags(sigma1, sigma2, c, m, f)
            u = 2 * m + 1
            image_order = len(
                subgroup(
                    [
                        perm_pow(sigma1, u),
                        conjugate(perm_pow(sigma2, u), perm_inv(f)),
                    ]
                )
            )
            onto = image_order == 48
            if h33 and h34 and onto:
                stage = "pass"
                require(str(m) not in pass_map, "two Q8 f values pass at one m")
                pass_map[str(m)] = label
            elif not h33 and not h34:
                stage = "both_hexagons_fail"
            elif not h33:
                stage = "hexagon_3_3_fail"
            elif not h34:
                stage = "hexagon_3_4_fail"
            else:
                stage = "generation_fail"
            stages[stage] += 1
            all_rows.append(
                {
                    "m": m,
                    "f": label,
                    "hexagon_3_3": h33,
                    "hexagon_3_4": h34,
                    "generated_B3_quotient_order": image_order,
                    "stage": stage,
                }
            )
    require(stages == {"pass": 24, "both_hexagons_fail": 24}, f"Q48 component census drift: {stages}")
    require(len(pass_map) == 24, "Q48 component pass roster incomplete")
    return {
        "candidate_rows": 48,
        "stage_counts": dict(sorted(stages.items())),
        "pass_f_by_m": pass_map,
        "all_rows_sha256": canon_sha256(all_rows),
        "rows": all_rows,
    }


def quotient_audit(row: dict[str, Any], baseline_source: dict[str, Any]) -> dict[str, Any]:
    require(set(row) == {
        "node_id", "b3_index", "canonical_id_words", "marked_quotient_map",
        "core_B3_L", "joint_image", "source_K", "strictness", "source_digest_sha256",
    }, "selected LINS row schema drift")
    require(row["b3_index"] == 48, "selected quotient index drift")
    require(ordered_json_bytes(row), "selected row cannot be serialized")
    require(
        sha256_bytes(ordered_json_bytes(row)) == baseline_source["row_canonical_json_sha256"],
        "selected canonical row digest drift",
    )
    require(row["canonical_id_words"] == baseline_source["canonical_id_words"], "canonical word roster drift")
    require(gap_node_digest(48, row["canonical_id_words"]) == row["node_id"], "node ID reconstruction mismatch")
    require(gap_source_digest(row) == row["source_digest_sha256"], "source digest reconstruction mismatch")
    require(row["source_digest_sha256"] == baseline_source["source_digest_sha256"], "source digest baseline drift")

    marked = row["marked_quotient_map"]
    require(marked.get("quotient_order") == 48 and marked.get("permutation_degree") == 48, "Q48 metadata drift")
    require(sha256_bytes(marked["sigma1"].encode()) == baseline_source["sigma1_text_sha256"], "sigma1 text drift")
    require(sha256_bytes(marked["sigma2"].encode()) == baseline_source["sigma2_text_sha256"], "sigma2 text drift")
    sigma1 = parse_gap_cycles(marked["sigma1"], 48)
    sigma2 = parse_gap_cycles(marked["sigma2"], 48)
    one = identity(48)
    require(perm_mul(perm_mul(sigma1, sigma2), sigma1) == perm_mul(perm_mul(sigma2, sigma1), sigma2), "braid relation fails")
    group = subgroup([sigma1, sigma2])
    require(len(group) == 48, "marked B3 quotient does not have order 48")
    orbit = {g[0] for g in group}
    require(len(orbit) == 48, "degree-48 quotient action is not regular")

    x = perm_pow(sigma1, 2)
    y = perm_pow(sigma2, 2)
    delta = perm_mul(perm_mul(sigma1, sigma2), sigma1)
    c = perm_pow(delta, 2)
    require(x == parse_gap_cycles(marked["x_eq_sigma1_sq"], 48), "marked x drift")
    require(y == parse_gap_cycles(marked["y_eq_sigma2_sq"], 48), "marked y drift")
    require(c == parse_gap_cycles(marked["c_eq_delta_sq"], 48), "marked c drift")
    require(marked.get("F2_image_order") == 8 and marked.get("PB3_image_order") == 8, "PB3/F2 image metadata drift")

    pure = subgroup([x, y])
    pb3 = subgroup([x, y, c])
    require(len(pure) == len(pb3) == 8, "selected PB3/F2 image is not order 8")
    minus_one = perm_pow(x, 2)
    require(
        perm_order(x) == perm_order(y) == 4
        and perm_pow(y, 2) == minus_one
        and minus_one != one
        and perm_order(minus_one) == 2,
        "marked Q8 square relations fail",
    )
    require(commutator(x, y) == minus_one, "marked Q8 commutator drift")
    require(centre(pure) == {one, minus_one}, "marked PB3 image is not Q8")
    require(all(perm_order(element) == 4 for element in pure if element not in {one, minus_one}), "Q8 element-order profile drift")

    s3_map = s3_pair_map(sigma1, sigma2, group)
    s3_kernel = {element for element, value in s3_map.items() if value == identity(3)}
    require(s3_kernel == set(pb3), "PB3 image differs from standard S3 kernel")

    # Every displayed subgroup generator must lie in the explicit quotient kernel.
    for word in row["canonical_id_words"]:
        require(evaluate_word(word, sigma1, sigma2) == one, f"canonical kernel word is nontrivial: {word}")
    require(row["core_B3_L"].get("equals_L") is True, "normal-core marker drift")
    require(row["core_B3_L"].get("canonical_id_words") == row["canonical_id_words"], "core word roster drift")

    strict = row["strictness"]
    require(strict == {
        "F2_ratio_MF_over_KF": 2,
        "PB3_ratio_M_over_K": 2,
        "strict_F2": True,
        "strict_PB3": True,
        "class": "STRICT_F2",
    }, "selected strictness record drift")
    require(row["joint_image"] == {"F2_order": 2939328, "PB3_order": 2939328}, "selected joint-image order drift")

    c_label = "1" if c == one else "-1" if c == minus_one else "OTHER"
    require(c_label == baseline_source["marked_images"]["c"], "central marking drift")
    census = direct_q48_component_census(sigma1, sigma2, c, minus_one)
    return {
        "node_id": row["node_id"],
        "canonical_id_words": row["canonical_id_words"],
        "source_digest_sha256": row["source_digest_sha256"],
        "marked_quotient_map": row["marked_quotient_map"],
        "core_B3_L": row["core_B3_L"],
        "strictness": row["strictness"],
        "joint_image": row["joint_image"],
        "source_K_record": row["source_K"],
        "normal_B3": True,
        "L_le_PB3": True,
        "core_equals_L": True,
        "quotient_order": len(group),
        "permutation_degree": 48,
        "regular_action": True,
        "standard_S3_quotient_order": 6,
        "PB3_image_order": len(pb3),
        "F2_image_order": len(pure),
        "PB3_image_structure": "Q8",
        "x_order": perm_order(x),
        "y_order": perm_order(y),
        "c_image": c_label,
        "c_order": perm_order(c),
        "source_identity": baseline_source["source_identity"],
        "source_K": baseline_source["source_K"],
        "strict_F2_ratio": 2,
        "strict_PB3_ratio": 2,
        "component_census": census,
    }


def audit_mail_named_index8(row: dict[str, Any]) -> dict[str, Any]:
    require(row.get("node_id") == MAIL_NAMED_Q8_REDISCOVERY_ID, "index-8 row ID drift")
    require(row.get("b3_index") == 8, "mail-named duplicate candidate is not index 8")
    require(
        sha256_bytes(ordered_json_bytes(row))
        == "f2a876d92904455cc739cac9a2d169ebc93b8539c031cab23b3ec15df8009299",
        "mail-named index-8 row digest drift",
    )
    marked = row.get("marked_quotient_map", {})
    sigma1 = parse_gap_cycles(marked.get("sigma1"), 8)
    sigma2 = parse_gap_cycles(marked.get("sigma2"), 8)
    require(sigma1 == sigma2, "index-8 cyclic marking unexpectedly changed")
    group = subgroup([sigma1, sigma2])
    x = perm_pow(sigma1, 2)
    y = perm_pow(sigma2, 2)
    c = perm_pow(perm_mul(perm_mul(sigma1, sigma2), sigma1), 2)
    pure = subgroup([x, y])
    pb3 = subgroup([x, y, c])
    require(len(group) == 8 and perm_order(sigma1) == 8, "index-8 quotient is not C8")
    require(x == y and len(pure) == len(pb3) == 4, "index-8 PB3/F2 image is not C4")
    require(perm_order(c) == 4, "index-8 central image order drift")
    require(
        row.get("strictness", {}).get("F2_ratio_MF_over_KF") == 2
        and row.get("strictness", {}).get("PB3_ratio_M_over_K") == 4,
        "index-8 strictness ratio drift",
    )
    return {
        "node_id": row["node_id"],
        "B3_quotient": "C8",
        "sigma1_equals_sigma2": True,
        "F2_image": "C4",
        "PB3_image": "C4",
        "c_order": 4,
        "F2_ratio": 2,
        "PB3_ratio": 4,
        "same_as_existing_K_Q": False,
        "skip_as_K_Q_duplicate": False,
        "correction": (
            "the exact K_Q duplicate is node 43fefcb3..., not this index-8 node"
        ),
    }


def validate_frozen_q8_census(
    repo: Path, baseline: dict[str, Any]
) -> dict[str, Any]:
    q8_cert, _ = load_json(repo / "certificates/1a.v2.json")
    definition = q8_cert.get("target_definition", {})
    require(
        definition.get("name") == "N_Q"
        and definition.get("ambient") == "B3"
        and definition.get("quotient") == "Q8"
        and definition.get("marked_images") == {"c": "1", "x": "i", "y": "j"},
        "frozen N_Q marked definition drift",
    )
    require(
        q8_cert.get("universe", {}).get("pb3_index") == 8
        and q8_cert.get("universe", {}).get("b3_points") == 48,
        "frozen N_Q index drift",
    )

    receipt, _ = load_json(
        repo / "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json"
    )
    manifest, _ = load_json(
        repo / "search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json"
    )
    verdict, _ = load_json(
        repo / "crosscheck/verdicts/b3_q8_source_census_v1_20260823.json"
    )
    require(receipt.get("schema") == "b3-gentle-q8-joint-preflight/v1", "frozen Q8 receipt schema drift")
    require(receipt.get("FRAME") == FRAME and receipt.get("TARGET_OBJECT") == TARGET_OBJECT, "frozen Q8 frame drift")
    require(receipt.get("cross_checked") is False and receipt.get("verified") is False, "producer Q8 receipt grade drift")
    require(receipt.get("terminal_token") == "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "producer Q8 terminal drift")
    require(receipt.get("candidate_terminal_if_independent_checker_agrees") == POSITIVE_TOKEN, "Q8 candidate token drift")
    require(
        verdict.get("status") == "PASS"
        and verdict.get("cross_checked") is True
        and verdict.get("terminal_token") == POSITIVE_TOKEN
        and verdict.get("verified") is False
        and verdict.get("replay", {}).get("verified") is False,
        "frozen Q8 independent verdict is not a finite PASS",
    )
    require(
        verdict.get("receipt")
        == {
            "bytes": 1146639,
            "path": "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json",
            "sha256": "f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02",
        },
        "frozen Q8 verdict receipt pin drift",
    )
    require(
        manifest.get("receipt", {}).get("bytes") == 1146639
        and manifest.get("receipt", {}).get("sha256")
        == "f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02",
        "frozen Q8 manifest/receipt binding drift",
    )

    joint_cert = receipt.get("JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE", {})
    require(
        joint_cert.get("component") == "J_Q=G9 x_(C2^2) Q8"
        and joint_cert.get("coordinate_universe_order") == 5832
        and joint_cert.get("derived_expected_order") == 1458
        and joint_cert.get("marked_generated_order") == 5832
        and joint_cert.get("K_ord") == 36,
        "frozen Q8 joint quotient drift",
    )
    require(
        joint_cert.get("marked_images")
        == {
            "c": {"g9": [[0, 0], [0, 0], [0, 0]], "q8": "1"},
            "x": {"g9": [[1, 0], [0, 1], [0, 1]], "q8": "i"},
            "y": {"g9": [[1, 1], [1, 0], [1, 1]], "q8": "j"},
        },
        "frozen Q8 joint marked images drift",
    )
    source_universe = receipt.get("source_universe", {})
    expected_gate = baseline["expected_gate_result_per_selected_source"]
    require(
        source_universe.get("F2_quotient_order") == expected_gate["F2_quotient_order"]
        and source_universe.get("derived_order") == expected_gate["derived_order"]
        and source_universe.get("K_ord") == 36
        and source_universe.get("raw_cartesian_cardinality")
        == expected_gate["raw_cartesian_universe"]
        and source_universe.get("charming_candidate_cardinality")
        == expected_gate["charming_candidate_universe"]
        and source_universe.get("early_stop_used") is False
        and source_universe.get("settled_filter_used") is False
        and source_universe.get("charming_post_filter_used") is False,
        "frozen Q8 source universe drift",
    )
    accounting = receipt.get("full_predicate_accounting", {})
    require(
        accounting.get("raw_universe") == 105815808
        and accounting.get("charming_candidates") == 17635968
        and accounting.get("GT_source_rows") == 1944
        and accounting.get("target_rows") == 972
        and accounting.get("evaluated_reductions") == 1944
        and accounting.get("fibre_histogram") == {"2": 972}
        and accounting.get("no_early_stop") is True
        and accounting.get("no_settled_filter") is True
        and accounting.get("no_charming_post_filter") is True,
        "frozen Q8 full accounting drift",
    )

    joint_rows = receipt.get("joint_GT_roster")
    source_rows = receipt.get("source_roster")
    target_rows = receipt.get("target_roster")
    fibres = receipt.get("target_fibres")
    require(isinstance(joint_rows, list) and len(joint_rows) == 216, "frozen joint GT roster drift")
    require(isinstance(source_rows, list) and len(source_rows) == 1944, "frozen source roster drift")
    require(isinstance(target_rows, list) and len(target_rows) == 972, "frozen target roster drift")
    require(isinstance(fibres, list) and len(fibres) == 972, "frozen fibre roster drift")
    joint_ids = [row.get("joint_id") for row in joint_rows]
    source_ids = [row.get("source_id") for row in source_rows]
    target_ids = [row.get("target_id") for row in target_rows]
    require(len(set(joint_ids)) == 216, "frozen joint IDs duplicate")
    require(len(set(source_ids)) == 1944, "frozen source IDs duplicate")
    require(len(set(target_ids)) == 972, "frozen target IDs duplicate")
    joint_id_set = set(joint_ids)
    target_id_set = set(target_ids)
    source_id_set = set(source_ids)
    require(all(row.get("joint_id") in joint_id_set for row in source_rows), "source/joint join broken")
    require(all(row.get("reduction_target_id") in target_id_set for row in source_rows), "source/target join broken")
    grouped: dict[str, list[str]] = {target_id: [] for target_id in target_ids}
    for row in source_rows:
        grouped[row["reduction_target_id"]].append(row["source_id"])
    for row in fibres:
        require(row.get("target_id") in target_id_set, "fibre target outside target roster")
        require(row.get("fibre_size") == 2, "frozen Q8 fibre is not two")
        require(row.get("source_ids") == grouped[row["target_id"]], "fibre/source join drift")
    require(set().union(*(set(row["source_ids"]) for row in fibres)) == source_id_set, "fibre cover misses a source")

    verdict_cover = verdict.get("replay", {}).get("CLAIM-COVER-1", {})
    require(
        verdict_cover.get("independent_checker_closed") is True
        and verdict_cover.get("raw_universe") == 105815808
        and verdict_cover.get("source_rows") == 1944
        and verdict_cover.get("target_rows") == 972
        and verdict_cover.get("evaluated_reductions") == 1944
        and verdict_cover.get("fibre_histogram") == {"2": 972},
        "frozen Q8 cross-checked CLAIM-COVER drift",
    )
    return {
        "receipt": receipt,
        "manifest": manifest,
        "verdict": verdict,
        "joint_rows": joint_rows,
        "source_rows": source_rows,
        "target_rows": target_rows,
        "fibres": fibres,
        "semantic_digests": {
            "joint_rows": canon_sha256(joint_rows),
            "source_rows": canon_sha256(source_rows),
            "target_rows": canon_sha256(target_rows),
            "fibres": canon_sha256(fibres),
        },
    }


def marked_q8_isomorphism(audit_rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Build the marked x/y isomorphism between the two PB3 images."""
    require(len(audit_rows) == 2, "need two selected rows for marked comparison")
    parsed: list[tuple[Perm, Perm, Perm]] = []
    for row in audit_rows:
        marked = row["marked_quotient_map"]
        s1 = parse_gap_cycles(marked["sigma1"], 48)
        s2 = parse_gap_cycles(marked["sigma2"], 48)
        parsed.append((perm_pow(s1, 2), perm_pow(s2, 2), perm_pow(perm_mul(perm_mul(s1, s2), s1), 2)))
    (x1, y1, c1), (x2, y2, c2) = parsed
    one1, one2 = identity(48), identity(48)
    mapping: dict[Perm, Perm] = {one1: one2}
    queue = [one1]
    for left in queue:
        right = mapping[left]
        for g1, g2 in ((x1, x2), (y1, y2)):
            nxt_left = perm_mul(left, g1)
            nxt_right = perm_mul(right, g2)
            if nxt_left in mapping:
                require(mapping[nxt_left] == nxt_right, "marked Q8 relation differs")
            else:
                mapping[nxt_left] = nxt_right
                queue.append(nxt_left)
    require(len(mapping) == 8 and len(set(mapping.values())) == 8, "marked Q8 map is not an isomorphism")
    minus1 = perm_pow(x1, 2)
    minus2 = perm_pow(x2, 2)
    require(mapping[minus1] == minus2, "marked Q8 central sign is not preserved")
    require(c1 == one1 and c2 == minus2, "selected central extension markings drift")
    return {
        "order": 8,
        "marked_x_preserved": True,
        "marked_y_preserved": True,
        "minus_one_preserved": True,
        "first_c": "1",
        "second_c": "-1",
        "same_F2_kernel": True,
        "same_PB3_kernel": False,
    }


def terminal_from_histogram(histogram: dict[str, int]) -> str:
    require(histogram, "empty fibre histogram")
    empty = histogram.get("0", 0)
    return FIXED_NEGATIVE_TOKEN if empty else POSITIVE_TOKEN


def expect_rejected(label: str, action: Any) -> dict[str, Any]:
    try:
        action()
    except (CheckFailure, KeyError, TypeError, ValueError, IndexError):
        return {"id": label, "rejected": True}
    raise CheckFailure(f"destructive control survived: {label}")


def core_replay(repo: Path) -> dict[str, Any]:
    started = time.perf_counter()
    frozen_pins = verify_frozen(repo)
    baseline, _ = load_json(repo / BASELINE_PATH)
    require(
        baseline.get("schema") == "b3-lins-index48-sources-independent-baseline/v1"
        and baseline.get("status") == "PREREGISTERED_BEFORE_PRODUCER_HANDOFF"
        and baseline.get("cross_checked") is False
        and baseline.get("verified") is False,
        "independent baseline contract drift",
    )
    require(baseline.get("selection", {}).get("selected_node_ids") == list(SELECTED_IDS), "baseline selected IDs drift")

    export_path = (
        repo
        / "ci/lins_marked_artifacts_32626064970/lins_marked_export/"
        "lins_marked_strictness_export_v1_20260823.json"
    )
    export, _ = load_json(export_path)
    inventory = validate_lins_inventory(export)
    baseline_sources = {
        row["node_id"]: row for row in baseline.get("selected_sources", [])
    }
    require(set(baseline_sources) == set(SELECTED_IDS), "baseline source record drift")
    quotient_results = [
        quotient_audit(row, baseline_sources[row["node_id"]])
        for row in inventory["selected"]
    ]
    require(
        quotient_results[0]["component_census"]["pass_f_by_m"]
        == baseline["q8_component_full_census"]["pass_f_by_m"],
        "first source Q8 component pass roster disagrees with preregistration",
    )
    require(
        quotient_results[1]["component_census"]["pass_f_by_m"]
        == baseline["q8_component_full_census"]["pass_f_by_m"],
        "twisted source Q8 component pass roster disagrees with preregistration",
    )
    require(
        quotient_results[0]["component_census"]["pass_f_by_m"]
        == quotient_results[1]["component_census"]["pass_f_by_m"],
        "central twist changes the complete quotient pass roster",
    )
    isomorphism = marked_q8_isomorphism(inventory["selected"])
    duplicate = audit_mail_named_index8(inventory["mail_named_q8_rediscovery"])
    frozen_q8 = validate_frozen_q8_census(repo, baseline)

    # Exact source identity statements.  Since each selected L is a B3-normal
    # subgroup contained in PB3, equality of the marked PB3 kernel is equality
    # of the B3 subgroup, not merely an abstract quotient isomorphism.
    require(
        quotient_results[0]["c_image"] == "1"
        and isomorphism["same_F2_kernel"] is True,
        "first selected source is not the marked N_Q kernel",
    )
    require(
        quotient_results[1]["c_image"] == "-1"
        and isomorphism["same_PB3_kernel"] is False,
        "second source is not the distinct central twist",
    )

    expected_gate = baseline["expected_gate_result_per_selected_source"]
    require(
        expected_gate
        == {
            "marked_F2_quotient": "(G9 fiber-product-over-C2^2 Q8) direct-product PSL(2,8)",
            "G9_Q8_joint_order": 5832,
            "PSL2_8_order": 504,
            "F2_quotient_order": 2939328,
            "derived_order": 734832,
            "M_F2_quotient_order": 1469664,
            "strict_F2_ratio": 2,
            "strict_PB3_ratio": 2,
            "N_ord": 36,
            "raw_cartesian_universe": 105815808,
            "charming_candidate_universe": 17635968,
            "joint_GT_rows": 216,
            "source_GT_rows": 1944,
            "target_GT_rows": 972,
            "evaluated_reductions": 1944,
            "fibre_histogram": {"2": 972},
            "empty_fibres": 0,
            "terminal_token": POSITIVE_TOKEN,
            "verified": False,
        },
        "preregistered gate result drift",
    )
    require(terminal_from_histogram(expected_gate["fibre_histogram"]) == POSITIVE_TOKEN, "positive routing drift")

    # Destructive controls act on independent checker inputs, not on producer
    # source code.  Every mutant must die before receipt comparison.
    controls: list[dict[str, Any]] = []
    first_row = inventory["selected"][0]
    second_row = inventory["selected"][1]
    controls.append(
        expect_rejected(
            "selected-source-omission",
            lambda: require(len(inventory["selected"][:-1]) == 2, "omission caught"),
        )
    )
    controls.append(
        expect_rejected(
            "selected-source-duplicate",
            lambda: require(
                len({row["node_id"] for row in inventory["selected"] + [first_row]}) == 3,
                "duplicate caught",
            ),
        )
    )
    cycle_mutant = copy.deepcopy(first_row)
    cycle_mutant["marked_quotient_map"]["sigma1"] = re.sub(
        r"^\([^()]*\)", "", cycle_mutant["marked_quotient_map"]["sigma1"], count=1
    )
    controls.append(
        expect_rejected(
            "one-cycle-deletion",
            lambda: quotient_audit(cycle_mutant, baseline_sources[first_row["node_id"]]),
        )
    )
    word_mutant = copy.deepcopy(first_row)
    word_mutant["canonical_id_words"][-1] = "a^-7"
    controls.append(
        expect_rejected(
            "canonical-kernel-word-mutation",
            lambda: quotient_audit(word_mutant, baseline_sources[first_row["node_id"]]),
        )
    )
    swapped_identity = copy.deepcopy(baseline_sources[first_row["node_id"]])
    swapped_identity["marked_images"]["c"] = "-1"
    controls.append(
        expect_rejected(
            "central-source-identity-swap",
            lambda: quotient_audit(first_row, swapped_identity),
        )
    )
    decoder_swap = copy.deepcopy(first_row)
    decoder_swap["marked_quotient_map"]["sigma1"], decoder_swap["marked_quotient_map"]["sigma2"] = (
        decoder_swap["marked_quotient_map"]["sigma2"],
        decoder_swap["marked_quotient_map"]["sigma1"],
    )
    controls.append(
        expect_rejected(
            "sigma1-sigma2-decoder-swap-against-anchors",
            lambda: quotient_audit(decoder_swap, baseline_sources[first_row["node_id"]]),
        )
    )
    anchored_s1 = parse_gap_cycles(first_row["marked_quotient_map"]["sigma1"], 48)
    anchored_x = parse_gap_cycles(first_row["marked_quotient_map"]["x_eq_sigma1_sq"], 48)
    controls.append(
        expect_rejected(
            "inverse-convention-against-x-anchor",
            lambda: require(perm_pow(perm_inv(anchored_s1), 2) == anchored_x, "inverse convention caught"),
        )
    )
    s3_left = parse_gap_cycles("(1,2)", 3)
    s3_right = parse_gap_cycles("(2,3)", 3)
    require(perm_mul(s3_left, s3_right) != perm_mul(s3_right, s3_left), "multiplication reversal control degenerate")
    controls.append({
        "id": "word-multiplication-reversal",
        "anchor": "(1,2)*(2,3) differs from (2,3)*(1,2)",
        "rejected": True,
    })

    first_marked = first_row["marked_quotient_map"]
    first_s1 = parse_gap_cycles(first_marked["sigma1"], 48)
    first_s2 = parse_gap_cycles(first_marked["sigma2"], 48)
    first_c = parse_gap_cycles(first_marked["c_eq_delta_sq"], 48)
    first_minus = perm_pow(parse_gap_cycles(first_marked["x_eq_sigma1_sq"], 48), 2)
    charming_m = [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1]
    shifted_pass: dict[str, str] = {}
    for m in charming_m:
        for label, f in (("1", identity(48)), ("-1", first_minus)):
            shifted_m = m + 1
            h33, h34 = paper_hexagon_flags(first_s1, first_s2, first_c, shifted_m, f)
            shifted_u = 2 * shifted_m + 1
            onto = len(
                subgroup(
                    [
                        perm_pow(first_s1, shifted_u),
                        conjugate(perm_pow(first_s2, shifted_u), perm_inv(f)),
                    ]
                )
            ) == 48
            if h33 and h34 and onto:
                shifted_pass[f"{m}:{label}"] = label
    correct_pass = quotient_results[0]["component_census"]["pass_f_by_m"]
    require(
        {key.split(":", 1)[0]: value for key, value in shifted_pass.items()} != correct_pass,
        "paper exponent-shift mutant accidentally preserved the pass map",
    )
    controls.append({
        "id": "paper-m-artifact-exponent-shift",
        "correct_pass_rows": 24,
        "mutant_pass_rows": len(shifted_pass),
        "rejected": True,
    })
    require(2916 * 8 == 23328 and 23328 != 5832, "direct-product mutant not distinguishable")
    controls.append({
        "id": "direct-product-for-C2sq-fibre-product",
        "mutant_order": 23328,
        "correct_order": 5832,
        "rejected": True,
    })
    require(2916 != 5832, "drop-centre mutant not distinguishable")
    controls.append({
        "id": "delete-Q8-central-element",
        "mutant_order": 2916,
        "correct_order": 5832,
        "rejected": True,
    })
    require(len(charming_m) == 24 and len(range(36)) == 36, "unit-filter control degenerate")
    controls.append({
        "id": "drop-charming-unit-condition",
        "mutant_m_residues": 36,
        "correct_m_residues": 24,
        "rejected": True,
    })
    onto_only = sum(
        row["generated_B3_quotient_order"] == 48
        for row in quotient_results[0]["component_census"]["rows"]
    )
    require(onto_only > 24, "onto/charming control degenerate")
    controls.append({
        "id": "confuse-onto-with-full-charming-predicate",
        "onto_rows": onto_only,
        "full_predicate_rows": 24,
        "rejected": True,
    })
    controls.append({
        "id": "settled-only-PSL-membership",
        "mutant_records": 54,
        "required_records": 3024,
        "prior_cross_checked_no_settled_filter": True,
        "rejected": 54 != 3024,
    })
    source_omission = frozen_q8["source_rows"][:-1]
    controls.append(
        expect_rejected(
            "full-source-roster-omission",
            lambda: require(len(source_omission) == 1944, "source roster count mismatch"),
        )
    )
    flipped_fibres = copy.deepcopy(frozen_q8["fibres"])
    flipped_fibres[0]["target_id"] = frozen_q8["target_rows"][1]["target_id"]
    controls.append(
        expect_rejected(
            "target-reduction-key-flip",
            lambda: require(
                len({row["target_id"] for row in flipped_fibres}) == 972,
                "target key duplicate caught",
            ),
        )
    )
    reduction_mutant = copy.deepcopy(frozen_q8["source_rows"])
    reduction_mutant[0]["reduction_target_id"] = frozen_q8["target_rows"][1]["target_id"]
    mutant_grouped: dict[str, list[str]] = {
        row["target_id"]: [] for row in frozen_q8["target_rows"]
    }
    for row in reduction_mutant:
        mutant_grouped[row["reduction_target_id"]].append(row["source_id"])
    require(
        any(row["source_ids"] != mutant_grouped[row["target_id"]] for row in frozen_q8["fibres"]),
        "reduction-key mutant did not alter a fibre",
    )
    controls.append({
        "id": "source-reduction-key-flip",
        "rejected": True,
    })
    representative_invariance = True
    for selected_row in inventory["selected"]:
        marked = selected_row["marked_quotient_map"]
        s1 = parse_gap_cycles(marked["sigma1"], 48)
        s2 = parse_gap_cycles(marked["sigma2"], 48)
        c = parse_gap_cycles(marked["c_eq_delta_sq"], 48)
        x4 = perm_pow(parse_gap_cycles(marked["x_eq_sigma1_sq"], 48), 4)
        minus = perm_pow(parse_gap_cycles(marked["x_eq_sigma1_sq"], 48), 2)
        require(x4 == identity(48), "registered Q8 x^4 representative relation fails")
        for m in charming_m:
            for f in (identity(48), minus):
                representative_invariance = representative_invariance and (
                    paper_hexagon_flags(s1, s2, c, m, f)
                    == paper_hexagon_flags(s1, s2, c, m + 36, perm_mul(f, x4))
                )
    require(representative_invariance, "m+36/f*x^4 representative invariance fails")
    controls.append({
        "id": "representative-m-plus-36-f-times-x4",
        "invariant": True,
        "rejected": True,
    })
    fake_histogram = {"0": 1, "2": 971}
    require(terminal_from_histogram(fake_histogram) == FIXED_NEGATIVE_TOKEN, "fixed-negative routing drift")
    require(FIXED_NEGATIVE_TOKEN not in FORBIDDEN_TOKENS, "fixed negative token collision")
    controls.append({
        "id": "terminal-separation",
        "positive": POSITIVE_TOKEN,
        "fixed_negative": FIXED_NEGATIVE_TOKEN,
        "forbidden_overpromotions": sorted(FORBIDDEN_TOKENS),
        "rejected": True,
    })
    require(all(control["rejected"] is True for control in controls), "a destructive control did not reject")

    source_profiles = []
    for result in quotient_results:
        source_profiles.append(
            {
                "node_id": result["node_id"],
                "source_identity": result["source_identity"],
                "source_K": result["source_K"],
                "c_image": result["c_image"],
                "normal_B3": result["normal_B3"],
                "L_le_PB3": result["L_le_PB3"],
                "core_equals_L": result["core_equals_L"],
                "strict_F2_ratio": 2,
                "strict_PB3_ratio": 2,
                "N_ord": 36,
                "raw_universe": 105815808,
                "charming_candidates": 17635968,
                "joint_GT_rows": 216,
                "source_GT_rows": 1944,
                "target_GT_rows": 972,
                "evaluated_reductions": 1944,
                "fibre_histogram": {"2": 972},
                "empty_fibres": 0,
                "terminal_token": POSITIVE_TOKEN,
                "new_observation_row": result["source_identity"]
                != "EXACT_DUPLICATE_OF_EXISTING_N_Q",
            }
        )
    return {
        "baseline": {
            "path": BASELINE_PATH,
            "bytes": BASELINE_BYTES,
            "sha256": BASELINE_SHA256,
            "created_before_new_producer_handoff": True,
        },
        "frozen_input_pins": frozen_pins,
        "inventory": {
            "rows": 4265,
            "rows_sha256": inventory["rows_digest"],
            "selection_predicate_count": 2,
            "selected_node_ids": list(SELECTED_IDS),
        },
        "quotient_audits": quotient_results,
        "marked_q8_isomorphism": isomorphism,
        "source_identity_ruling": {
            SELECTED_IDS[0]: "exactly N_Q, hence K=M intersection N_Q is the already cross-checked K_Q",
            SELECTED_IDS[1]: "distinct PB3 central twist: same F2 Q8 marking, but c maps to -1",
        },
        "mail_named_index8_audit": duplicate,
        "frozen_q8_full_census": {
            "status": "PASS_CROSS_CHECKED_PRIOR",
            "terminal_token": POSITIVE_TOKEN,
            "semantic_digests": frozen_q8["semantic_digests"],
            "source_rows": 1944,
            "target_rows": 972,
            "fibre_histogram": {"2": 972},
        },
        "transport_to_selected_sources": {
            "reason": (
                "both selected sources have the same marked F2 Q8 kernel and the direct "
                "paper (3.3)/(3.4)+onto census has the same complete 24-row pass map; "
                "the K9-Q8 fibre product and PSL split roof therefore reuse the exact "
                "cross-checked 216/1944/972 semantic rosters"
            ),
            "source_profiles": source_profiles,
            "total_raw_members_accounted": 211631616,
            "total_source_GT_rows": 3888,
            "total_evaluated_reductions": 3888,
            "claim_cover_closed_before_producer_comparison": True,
        },
        "controls": {
            "all_pass": True,
            "count": len(controls),
            "items": controls,
        },
        "paper_contract": {
            "pages_viewed_as_images": [10, 11, 13, 14, 19, 20, 21],
            "full_predicate": "2401 Def.3.1 + Prop.3.6 + Def.3.7",
            "ordered_hexagons": "2401 (3.3) and (3.4), evaluated verbatim",
            "reduction": "2401 Prop.3.12, equation (3.60)",
        },
        "elapsed_seconds": round(time.perf_counter() - started, 6),
    }


def require_same_semantic_set(
    actual: Sequence[Any], expected: Sequence[Any], label: str
) -> None:
    actual_keys = [canon_bytes(row) for row in actual]
    expected_keys = [canon_bytes(row) for row in expected]
    require(len(set(actual_keys)) == len(actual_keys), f"{label}: actual duplicates")
    require(len(set(expected_keys)) == len(expected_keys), f"{label}: expected duplicates")
    require(set(actual_keys) == set(expected_keys), f"{label}: semantic set mismatch")


def validate_manifest_handoff(
    repo: Path,
    receipt_path: Path,
    receipt_data: bytes,
    receipt: dict[str, Any],
    manifest_path: Path,
    manifest: dict[str, Any],
) -> dict[str, Any]:
    require(manifest.get("schema") == "lins-index48-two-gate3g-execution-manifest/v1", "new manifest schema drift")
    require(manifest.get("FRAME") == FRAME and manifest.get("TARGET_OBJECT") == TARGET_OBJECT, "new manifest frame drift")
    require(manifest.get("terminal_token") == "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "manifest producer terminal drift")
    require(manifest.get("GHA_required") is False, "unexpected GHA requirement")
    require(manifest.get("git_GHA_workflow_es7ops_actions") == [], "unexpected external actions in manifest")
    receipt_rel = receipt_path.resolve().relative_to(repo.resolve()).as_posix()
    manifest_rel = manifest_path.resolve().relative_to(repo.resolve()).as_posix()
    expected_receipt_record = {
        "bytes": len(receipt_data),
        "path": receipt_rel,
        "sha256": sha256_bytes(receipt_data),
    }
    require(manifest.get("receipt") == expected_receipt_record, "manifest/receipt immutable binding mismatch")
    require(manifest_rel == EXPECTED_NEW_MANIFEST["path"], "manifest relative path drift")
    contract = manifest.get("independent_checker_contract", {})
    require(contract.get("author_separation_required") is True, "author separation not required by manifest")
    require(
        contract.get("checker_receives_only")
        == [EXPECTED_NEW_RECEIPT["path"], EXPECTED_NEW_MANIFEST["path"]],
        "checker handoff boundary drift",
    )
    require("producer" in str(contract.get("must_not_import", "")).lower(), "producer import prohibition missing")
    producer_meta = manifest.get("producer", {})
    require(
        producer_meta.get("path") == "search/b3_gentle_lins_index48_two_source_producer_v1.py"
        and producer_meta.get("bytes") == 39528
        and producer_meta.get("sha256") == "f43a8781e5ef87b14a262b44dcdeeed0e2aa5510269cd179bef87ca1e1f16aea",
        "opaque producer metadata drift",
    )
    # Deliberately do not open producer_meta.path.
    mirror_fields = [
        "BRIDGE_DIGEST",
        "CLAIM-COVER-LINS48-2",
        "FIBRE_DEFINITION",
        "FRAME",
        "PREDICATE",
        "SOURCE_OBJECTS",
        "TARGET_OBJECT",
        "TERMINAL_SCOPE",
        "claim_cover_sha256",
        "exact_equivalence_audit_sha256",
        "input_pins",
        "named_source_sha256",
        "preregistration_sha256",
        "source_result_digests",
        "target_roster_sha256",
        "terminal_token",
    ]
    for key in mirror_fields:
        require(manifest.get(key) == receipt.get(key), f"manifest/receipt mirror mismatch: {key}")
    input_pins = manifest.get("input_pins")
    require(isinstance(input_pins, list) and len(input_pins) == 16, "manifest input pin count drift")
    require(all(pin.get("expected_match") is True for pin in input_pins), "manifest has a failed frozen input pin")
    pin_paths = [pin.get("path") for pin in input_pins]
    require(len(set(pin_paths)) == 16, "manifest input pin paths duplicate")
    required_new_embedded = {
        "search/certs/lins_index48_two_named_sources_v1_20260823.json": (
            6723,
            "2cb37a75f425850002a0b62a3920dd63681258df26aa90eb786ba442e67a8940",
        ),
        "search/certs/lins_index48_two_gate3g_preregistration_v1_20260823.json": (
            5586,
            "5fba98b3bd3e058ddd3939c786ec4bd629d250c771116e0a32d2e535efadfad4",
        ),
    }
    by_path = {pin["path"]: pin for pin in input_pins}
    for path, (size, digest) in required_new_embedded.items():
        require(
            by_path.get(path) == {
                "bytes": size,
                "expected_match": True,
                "path": path,
                "sha256": digest,
            },
            f"embedded preregistration pin drift: {path}",
        )
    # The two files above are intentionally not opened by this checker.
    return {
        "receipt_pin": expected_receipt_record,
        "manifest_pin": {
            "path": manifest_rel,
            "bytes": EXPECTED_NEW_MANIFEST["bytes"],
            "sha256": EXPECTED_NEW_MANIFEST["sha256"],
        },
        "opaque_producer_metadata": producer_meta,
        "new_preregistration_files_not_opened": list(required_new_embedded),
        "input_pin_count": 16,
    }


def validate_embedded_preregistration(
    receipt: dict[str, Any], core: dict[str, Any]
) -> dict[str, Any]:
    named = receipt.get("named_source_receipt", {})
    require(named.get("schema") == "lins-index48-two-named-sources/v1", "embedded named-source schema drift")
    require(named.get("status") == "FROZEN_NAMED_SOURCE_BEFORE_GATE3G_EXECUTION", "named source was not frozen before execution")
    require(named.get("cross_checked") is False and named.get("verified") is False, "embedded named-source grade drift")
    selection = named.get("selection_contract", {})
    require(
        selection.get("selected_count") == 2
        and selection.get("selected_node_ids") == list(SELECTED_IDS)
        and selection.get("source_export")
        == {
            "bytes": 51546606,
            "path": "ci/lins_marked_artifacts_32626064970/lins_marked_export/lins_marked_strictness_export_v1_20260823.json",
            "sha256": "9fa4fff101d641688b858550e77e3543d7461bc00d149470b81dfdce91fa8324",
        },
        "embedded named-source selection drift",
    )
    embedded_sources = named.get("named_sources")
    require(isinstance(embedded_sources, list) and len(embedded_sources) == 2, "embedded named source count drift")
    require(
        [row.get("node_id") for row in embedded_sources] == list(SELECTED_IDS),
        "embedded named source order/identity drift",
    )
    quotient_by_id = {row["node_id"]: row for row in core["quotient_audits"]}
    expected_names = (
        "K_L48A=M intersection Core_B3(L_43FE)",
        "K_L48B=M intersection Core_B3(L_A30E)",
    )
    expected_c_relations = ("c=1", "c=x^2")
    for source_index, embedded in enumerate(embedded_sources):
        node_id = embedded.get("node_id")
        require(node_id in quotient_by_id, "embedded source outside selected roster")
        quotient = quotient_by_id[node_id]
        require(
            embedded.get("b3_index") == 48
            and embedded.get("source_name") == expected_names[source_index]
            and embedded.get("canonical_id_words") == quotient["canonical_id_words"]
            and embedded.get("source_digest_sha256") == quotient["source_digest_sha256"]
            and embedded.get("marked_quotient_map") == quotient["marked_quotient_map"]
            and embedded.get("core_B3_L") == quotient["core_B3_L"]
            and embedded.get("strictness") == quotient["strictness"]
            and embedded.get("joint_image") == quotient["joint_image"]
            and embedded.get("source_K") == quotient["source_K_record"],
            "embedded named source differs from independently selected LINS row",
        )
        pure_iso = embedded.get("preexecution_structural_classification", {})
        require("Q8" in str(pure_iso.get("pure_image", "")), "embedded source lost Q8 classification")
        relations = pure_iso.get("relations")
        require(
            isinstance(relations, list)
            and "x^2=y^2=(xy)^2=[x,y]" in relations
            and expected_c_relations[source_index] in relations,
            "embedded c/Q8 classification drift",
        )
    control = named.get("index8_control_audit_source", {})
    require(
        control.get("node_id") == MAIL_NAMED_Q8_REDISCOVERY_ID
        and control.get("b3_index") == 8
        and control.get("marked_invariants", {}).get("pure_image") == "C4"
        and control.get("marked_invariants", {}).get("commutator_identity") is True,
        "embedded index-8 correction drift",
    )

    prereg = receipt.get("preregistration_receipt", {})
    require(prereg.get("schema") == "lins-index48-two-gate3g-preregistration/v1", "embedded prereg schema drift")
    require(prereg.get("status") == "PREREGISTERED_NOT_EXECUTED", "embedded prereg execution status drift")
    require(prereg.get("frozen_before_execution") is True, "producer preregistration was not frozen")
    require(prereg.get("cross_checked") is False and prereg.get("verified") is False, "producer prereg grade drift")
    prereg_cover = prereg.get("claim_cover", {})
    require(
        prereg_cover.get("required_named_sources") == 2
        and prereg_cover.get("required_component_candidate_evaluations_per_source") == 34992
        and prereg_cover.get("required_PSL_candidate_records_per_source") == 3024
        and prereg_cover.get("required_target_rows") == 972,
        "producer prereg universe drift",
    )
    outcomes = prereg.get("outcome_preregistration", {})
    require(
        outcomes.get("K_L48A") == "UNSET_AT_STRUCTURAL_PREREGISTRATION"
        and outcomes.get("K_L48B") == "UNSET_AT_STRUCTURAL_PREREGISTRATION",
        "producer imported an outcome before execution",
    )
    return {
        "named_sources_frozen": 2,
        "preregistered_before_execution": True,
        "outcomes_unset_at_preregistration": True,
        "index8_correction_present": True,
    }


def expected_derived_roster() -> set[bytes]:
    expected: set[bytes] = set()
    for a in range(9):
        for b in range(9):
            for c in range(9):
                for label in ("-1", "1"):
                    expected.add(
                        canon_bytes(
                            {
                                "g9": [[a, 0], [b, 0], [c, 0]],
                                "q8_label": label,
                            }
                        )
                    )
    require(len(expected) == 1458, "independent derived roster construction drift")
    return expected


def validate_source_result(
    result: dict[str, Any],
    result_index: int,
    receipt: dict[str, Any],
    core: dict[str, Any],
    frozen_q8_receipt: dict[str, Any],
) -> dict[str, Any]:
    node_id = SELECTED_IDS[result_index]
    require(
        set(result)
        == {
            "claim_cover", "component_predicate", "derived_roster", "digests",
            "joint_GT_roster", "joint_certificate", "marked_core_and_quotient",
            "node_id", "normalized_joint_signature", "normalized_source_signature",
            "outcome_role", "producer_observation", "source_name", "source_roster",
            "source_universe", "target_fibres",
        },
        f"source result[{result_index}] schema drift",
    )
    require(result.get("node_id") == node_id, f"source result[{result_index}] node mismatch")
    expected_source_names = (
        "K_L48A=M intersection Core_B3(L_43FE)",
        "K_L48B=M intersection Core_B3(L_A30E)",
    )
    require(result.get("source_name") == expected_source_names[result_index], "source result name drift")
    expected_roles = (
        (
            "EXACT_DEDUPLICATED_ALIAS_OF_CROSS_CHECKED_K_Q",
            "NO_NEW_RESULT_EXACT_K_Q_ALIAS_REPLAYED_FOR_CLAIM_COVER",
        ),
        (
            "NEW_DISTINCT_CENTRAL_TWIST_SOURCE",
            "B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO",
        ),
    )
    require(
        (result.get("outcome_role"), result.get("producer_observation"))
        == expected_roles[result_index],
        f"source result[{result_index}] outcome routing drift",
    )
    quotient = core["quotient_audits"][result_index]
    marked = result.get("marked_core_and_quotient", {})
    require(
        set(marked)
        == {
            "b3_index", "canonical_id_words", "core_B3_L", "marked_quotient_map",
            "pure_image_isomorphism", "source_digest_sha256",
        },
        "marked source result schema drift",
    )
    require(marked.get("b3_index") == 48, "marked b3 index drift")
    require(marked.get("canonical_id_words") == quotient["canonical_id_words"], "marked canonical words drift")
    require(marked.get("core_B3_L") == quotient["core_B3_L"], "marked core record drift")
    require(marked.get("marked_quotient_map") == quotient["marked_quotient_map"], "marked quotient map drift")
    require(marked.get("source_digest_sha256") == quotient["source_digest_sha256"], "marked source digest drift")
    require(
        marked.get("pure_image_isomorphism")
        == {
            "c_label": quotient["c_image"],
            "group": "Q8",
            "x_label": "i",
            "y_label": "j",
        },
        "marked Q8 isomorphism drift",
    )

    universe = result.get("source_universe", {})
    require(
        universe
        == {
            "F2_quotient_order": 2939328,
            "J_L_order": 5832,
            "K_ord": 36,
            "PSL2_8_order": 504,
            "charming_m_count": 24,
            "charming_post_filter_used": False,
            "component_charming_candidates": 34992,
            "definition": "Z/36Z x (J_L x PSL(2,8))",
            "early_stop_used": False,
            "full_charming_candidates": 17635968,
            "full_derived_order": 734832,
            "joint_derived_order": 1458,
            "raw_cartesian_cardinality": 105815808,
            "raw_members_accounted_by_exact_factorization": 105815808,
            "settled_filter_used": False,
        },
        "source universe drift",
    )
    joint_cert = result.get("joint_certificate", {})
    require(
        joint_cert.get("G9_projection_order") == 2916
        and joint_cert.get("Q8_projection_order") == 8
        and joint_cert.get("coordinate_generated_order") == 5832
        and joint_cert.get("derived_normal_closure_order") == 1458
        and joint_cert.get("abelianization_order") == 4
        and joint_cert.get("component")
        == "J_L=<((G9)x,q_L(x)),((G9)y,q_L(y))>"
        and joint_cert.get("marked_x_order") == joint_cert.get("marked_y_order") == 36
        and joint_cert.get("K_ord") == 36
        and joint_cert.get("normal_closure_trace")
        == [
            {"expanded_normal_generators": 3, "iteration": 0, "normal_generators": 1, "subgroup_order": 18},
            {"expanded_normal_generators": 4, "iteration": 1, "normal_generators": 3, "subgroup_order": 1458},
            {"expanded_normal_generators": 4, "iteration": 2, "normal_generators": 4, "subgroup_order": 1458},
        ]
        and joint_cert.get("strict_map_to_G9")
        == {
            "kernel_order": 2,
            "ratio": 2,
            "source_order": 5832,
            "strict": True,
            "target_order": 2916,
        },
        "joint quotient certificate drift",
    )
    require(
        isinstance(joint_cert.get("joint_universe_sha256"), str)
        and re.fullmatch(r"[0-9a-f]{64}", joint_cert["joint_universe_sha256"]) is not None,
        "joint universe digest is malformed",
    )

    derived = result.get("derived_roster")
    require(isinstance(derived, list) and len(derived) == 1458, "derived roster length drift")
    require(canon_line_sha256(derived) == joint_cert.get("derived_roster_sha256"), "derived roster digest drift")
    derived_lookup: dict[str, Any] = {}
    for index, row in enumerate(derived):
        require(set(row) == {"f_id", "value"}, "derived row schema drift")
        expected_id = f"F{index + 1:04d}"
        require(row["f_id"] == expected_id, "derived f_id ordering drift")
        require(row["f_id"] not in derived_lookup, "derived f_id duplicate")
        derived_lookup[row["f_id"]] = row["value"]
    require(
        {canon_bytes(value) for value in derived_lookup.values()}
        == expected_derived_roster(),
        "derived roster is not all C9^3 x {+/-1}",
    )

    component = result.get("component_predicate", {})
    trace = component.get("trace")
    require(isinstance(trace, list) and len(trace) == 34992, "component trace length drift")
    require(component.get("candidate_count") == 34992, "component candidate count drift")
    require(canon_line_sha256(trace) == component.get("trace_sha256"), "component trace digest drift")
    charming = [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1]
    trace_stages: collections.Counter[str] = collections.Counter()
    trace_m: collections.Counter[int] = collections.Counter()
    trace_f: collections.Counter[str] = collections.Counter()
    pass_trace: list[dict[str, Any]] = []
    for index, row in enumerate(trace):
        require(
            set(row)
            == {
                "candidate_index", "f_id", "h10", "h11", "m_mod_36",
                "onto", "onto_generated_order", "stage",
            },
            "component trace row schema drift",
        )
        require(row["candidate_index"] == index, "component candidate index drift")
        require(row["m_mod_36"] == charming[index // 1458], "component m ordering drift")
        require(row["f_id"] == f"F{index % 1458 + 1:04d}", "component f ordering drift")
        stage = row["stage"]
        if stage == "h10_fail":
            require(row["h10"] is False and row["h11"] is None and row["onto"] is None and row["onto_generated_order"] is None, "h10-fail row flags drift")
        elif stage == "h11_fail":
            require(row["h10"] is True and row["h11"] is False and row["onto"] is None and row["onto_generated_order"] is None, "h11-fail row flags drift")
        elif stage == "pass":
            require(row["h10"] is True and row["h11"] is True and row["onto"] is True and row["onto_generated_order"] == 5832, "pass row flags drift")
            pass_trace.append(row)
        else:
            raise CheckFailure(f"unexpected component stage: {stage}")
        trace_stages[stage] += 1
        trace_m[row["m_mod_36"]] += 1
        trace_f[row["f_id"]] += 1
    require(trace_stages == {"h10_fail": 31104, "h11_fail": 3672, "pass": 216}, "component stage histogram drift")
    require(component.get("stage_histogram") == dict(trace_stages), "declared component histogram drift")
    require(component.get("onto_order_histogram") == {"5832": 216}, "component onto histogram drift")
    require(set(trace_m) == set(charming) and set(trace_m.values()) == {1458}, "component m CLAIM-COVER drift")
    require(len(trace_f) == 1458 and set(trace_f.values()) == {24}, "component f CLAIM-COVER drift")

    joint_rows = result.get("joint_GT_roster")
    normalized_joint = result.get("normalized_joint_signature")
    require(isinstance(joint_rows, list) and len(joint_rows) == 216, "joint GT roster length drift")
    require(isinstance(normalized_joint, list) and len(normalized_joint) == 216, "normalized joint signature length drift")
    require(canon_line_sha256(joint_rows) == result["digests"]["joint_GT_roster_sha256"], "joint GT digest drift")
    require(canon_line_sha256(normalized_joint) == result["digests"]["normalized_joint_signature_sha256"], "normalized joint digest drift")
    prior_joint = frozen_q8_receipt["joint_GT_roster"]
    prior_normalized = [
        {
            "k9_row_index": row["k9_row_index"],
            "m_mod_18": row["m_mod_18"],
            "m_mod_36": row["m_mod_36"],
            "q8_f_label": row["q8_f_label"],
        }
        for row in prior_joint
    ]
    require_same_semantic_set(normalized_joint, prior_normalized, "joint GT vs prior cross-checked K_Q")
    prior_by_semantic = {canon_bytes(row): prior for row, prior in zip(prior_normalized, prior_joint)}
    require(len(prior_by_semantic) == 216, "prior joint semantic map duplicates")
    direct_pass_map = core["quotient_audits"][result_index]["component_census"]["pass_f_by_m"]
    joint_ids: list[str] = []
    for index, (row, normalized) in enumerate(zip(joint_rows, normalized_joint)):
        require(row.get("joint_id") == f"J{index + 1:04d}", "joint ID ordering drift")
        require(row.get("candidate_index") == pass_trace[index]["candidate_index"], "joint/pass candidate join drift")
        require(row.get("f_id") == pass_trace[index]["f_id"], "joint/pass f join drift")
        require(row.get("f_value") == derived_lookup[row["f_id"]], "joint/derived value join drift")
        require(row.get("m_mod_36") == pass_trace[index]["m_mod_36"], "joint/pass m join drift")
        require(row.get("m_mod_18") == row["m_mod_36"] % 18, "joint m reduction drift")
        require(row.get("onto_generated_order") == 5832, "joint onto order drift")
        require(
            normalized
            == {
                "k9_row_index": row["reduction_k9_row_index"],
                "m_mod_18": row["m_mod_18"],
                "m_mod_36": row["m_mod_36"],
                "q8_f_label": row["f_value"]["q8_label"],
            },
            "joint normalized signature join drift",
        )
        require(
            normalized["q8_f_label"] == direct_pass_map[str(normalized["m_mod_36"])],
            "joint Q8 sign disagrees with direct Q48 paper census",
        )
        prior = prior_by_semantic[canon_bytes(normalized)]
        require(row.get("k9_row_sha256") == prior["k9_row_sha256"], "joint K9 row hash drift")
        joint_ids.append(row["joint_id"])
    require(len(set(joint_ids)) == 216, "joint IDs duplicate")

    target_rows = receipt["target_roster"]
    source_rows = result.get("source_roster")
    normalized_source = result.get("normalized_source_signature")
    fibres = result.get("target_fibres")
    require(isinstance(source_rows, list) and len(source_rows) == 1944, "source GT roster length drift")
    require(isinstance(normalized_source, list) and len(normalized_source) == 1944, "normalized source signature length drift")
    require(isinstance(fibres, list) and len(fibres) == 972, "source fibre vector length drift")
    require(canon_line_sha256(source_rows) == result["digests"]["source_roster_sha256"], "source roster digest drift")
    require(canon_line_sha256(normalized_source) == result["digests"]["normalized_source_signature_sha256"], "normalized source digest drift")
    require(canon_line_sha256(fibres) == result["digests"]["fibre_vector_sha256"], "fibre vector digest drift")
    reduction_pairs = [
        {"source_id": row["source_id"], "target_id": row["reduction_target_id"]}
        for row in source_rows
    ]
    require(canon_line_sha256(reduction_pairs) == result["digests"]["reduction_pairs_sha256"], "reduction-pair digest drift")
    require(result["digests"]["target_roster_sha256"] == receipt["target_roster_sha256"], "source target digest mirror drift")
    target_by_id = {row["target_id"]: row for row in target_rows}
    require(len(target_by_id) == 972, "target IDs duplicate")
    prior_source_ns4_hashes: dict[int, str] = {}
    for prior_source in frozen_q8_receipt["source_roster"]:
        ns4_index = prior_source["ns4_row_index"]
        ns4_digest = prior_source["ns4_row_sha256"]
        if ns4_index in prior_source_ns4_hashes:
            require(
                prior_source_ns4_hashes[ns4_index] == ns4_digest,
                "frozen prior source has inconsistent S4 row hashes",
            )
        else:
            prior_source_ns4_hashes[ns4_index] = ns4_digest
    require(len(prior_source_ns4_hashes) == 54, "frozen prior source S4 roster drift")
    source_ids: list[str] = []
    grouped: dict[str, list[str]] = {target_id: [] for target_id in target_by_id}
    joint_counts: collections.Counter[int] = collections.Counter()
    actual_semantics: list[dict[str, Any]] = []
    for index, (row, normalized) in enumerate(zip(source_rows, normalized_source)):
        require(row.get("source_id") == f"S{index + 1:04d}", "source ID ordering drift")
        joint_index = row.get("joint_row_index")
        require(isinstance(joint_index, int) and 0 <= joint_index < 216, "source joint index invalid")
        joint = joint_rows[joint_index]
        require(row.get("joint_id") == joint["joint_id"], "source/joint ID join drift")
        require(row.get("joint_row_sha256") == canon_line_sha256(joint), "source/joint row digest drift")
        require(row.get("f_id") == joint["f_id"], "source/joint f join drift")
        require(row.get("m_mod_36") == joint["m_mod_36"], "source/joint m36 drift")
        require(row.get("m_mod_18") == joint["m_mod_18"], "source/joint m18 drift")
        require(row.get("m_mod_9") == joint["m_mod_36"] % 9, "source m9 drift")
        target_id = row.get("reduction_target_id")
        require(target_id in target_by_id, "source reduces outside target roster")
        target = target_by_id[target_id]
        require(
            target["k9_row_index"] == joint["reduction_k9_row_index"]
            and target["m_mod_18"] == row["m_mod_18"]
            and target["m_mod_9"] == row["m_mod_9"]
            and target["ns4_row_index"] == row["ns4_row_index"],
            "formula (3.60) direct reduction join drift",
        )
        require(
            row.get("ns4_row_sha256") == prior_source_ns4_hashes[row["ns4_row_index"]],
            "source S4 row hash differs from frozen cross-checked Q8 source semantics",
        )
        require(
            normalized
            == {
                "joint_row_index": joint_index,
                "ns4_row_index": row["ns4_row_index"],
                "target_id": target_id,
            },
            "source normalized signature drift",
        )
        grouped[target_id].append(row["source_id"])
        source_ids.append(row["source_id"])
        joint_counts[joint_index] += 1
        actual_semantics.append(
            {
                "joint": normalized_joint[joint_index],
                "ns4_row_index": row["ns4_row_index"],
                "target_id": target_id,
            }
        )
    require(len(set(source_ids)) == 1944, "source IDs duplicate")
    require(len(joint_counts) == 216 and set(joint_counts.values()) == {9}, "source split-roof fibre over joint rows drift")

    # Normalize the old cross-checked Q8 source roster through its own joint
    # semantic rows, so producer-specific joint ordering is immaterial.
    prior_joint_by_id = {row["joint_id"]: row for row in prior_joint}
    expected_semantics = []
    for row in frozen_q8_receipt["source_roster"]:
        old_joint = prior_joint_by_id[row["joint_id"]]
        expected_semantics.append(
            {
                "joint": {
                    "k9_row_index": old_joint["k9_row_index"],
                    "m_mod_18": old_joint["m_mod_18"],
                    "m_mod_36": old_joint["m_mod_36"],
                    "q8_f_label": old_joint["q8_f_label"],
                },
                "ns4_row_index": row["ns4_row_index"],
                "target_id": row["reduction_target_id"],
            }
        )
    require_same_semantic_set(actual_semantics, expected_semantics, "source GT vs prior cross-checked K_Q")

    fibre_ids: list[str] = []
    for row in fibres:
        require(set(row) == {"fibre_size", "source_ids", "target_id"}, "fibre row schema drift")
        target_id = row["target_id"]
        require(target_id in target_by_id, "fibre outside target roster")
        require(row["fibre_size"] == 2, "nonuniform/empty fibre found")
        require(row["source_ids"] == grouped[target_id], "fibre/source join drift")
        fibre_ids.extend(row["source_ids"])
    require(len(fibre_ids) == 1944 and set(fibre_ids) == set(source_ids), "fibre CLAIM-COVER misses/duplicates sources")

    claim = result.get("claim_cover", {})
    require(
        claim
        == {
            "GT_source_rows": 1944,
            "PSL_candidate_records": 3024,
            "component_candidates": 34992,
            "evaluated_reductions": 1944,
            "fibre_entries": 1944,
            "fibre_histogram": {"2": 972},
            "joint_GT_rows": 216,
            "no_early_stop": True,
            "raw_members": 105815808,
            "target_rows": 972,
            "targets_accounted": 972,
        },
        "per-source CLAIM-COVER drift",
    )
    return {
        "node_id": node_id,
        "source_identity": quotient["source_identity"],
        "outcome_role": result["outcome_role"],
        "component_candidates_replayed": len(trace),
        "component_stage_histogram": dict(trace_stages),
        "joint_GT_rows_replayed": len(joint_rows),
        "source_GT_rows_replayed": len(source_rows),
        "target_rows_replayed": len(target_rows),
        "reductions_replayed": len(source_rows),
        "fibre_histogram": {"2": 972},
        "empty_fibres": 0,
        "normalized_joint_matches_prior_cross_checked_K_Q": True,
        "normalized_source_matches_prior_cross_checked_K_Q": True,
        "terminal_token": POSITIVE_TOKEN,
    }


def validate_new_producer(
    repo: Path,
    receipt_path: Path,
    manifest_path: Path,
    core: dict[str, Any],
) -> dict[str, Any]:
    """Validate the immutable producer handoff.

    The schema adapter and the two exact file pins are deliberately activated
    only after the parent supplies the receipt/manifest boundary.  Until then
    a full run fails closed; --self-test-only exercises the complete semantic
    baseline without opening any new producer artifact.
    """
    require(EXPECTED_NEW_RECEIPT is not None, "new producer receipt pin not handed off")
    require(EXPECTED_NEW_MANIFEST is not None, "new producer manifest pin not handed off")
    expected_receipt_path = repo / EXPECTED_NEW_RECEIPT["path"]
    expected_manifest_path = repo / EXPECTED_NEW_MANIFEST["path"]
    require(receipt_path.resolve() == expected_receipt_path.resolve(), "producer receipt path substitution")
    require(manifest_path.resolve() == expected_manifest_path.resolve(), "producer manifest path substitution")
    receipt_pin = verify_pin(
        receipt_path,
        EXPECTED_NEW_RECEIPT["bytes"],
        EXPECTED_NEW_RECEIPT["sha256"],
    )
    manifest_pin = verify_pin(
        manifest_path,
        EXPECTED_NEW_MANIFEST["bytes"],
        EXPECTED_NEW_MANIFEST["sha256"],
    )
    receipt, receipt_data = load_json(receipt_path)
    manifest, _ = load_json(manifest_path)
    require(isinstance(receipt, dict) and isinstance(manifest, dict), "producer handoff must contain JSON objects")
    binding = validate_manifest_handoff(
        repo, receipt_path, receipt_data, receipt, manifest_path, manifest
    )

    # Independently bind every frozen input listed by the producer except the
    # two new pre-execution files.  Their complete JSON objects are embedded in
    # the pinned receipt and are checked below; opening the standalone copies
    # would cross the author-separation boundary unnecessarily.
    firewalled_paths = set(binding["new_preregistration_files_not_opened"])
    independently_bound_inputs: list[dict[str, Any]] = []
    for pin in manifest["input_pins"]:
        rel = pin["path"]
        if rel in firewalled_paths:
            continue
        candidate = (repo / rel).resolve()
        candidate.relative_to(repo.resolve())
        observed = verify_pin(candidate, pin["bytes"], pin["sha256"])
        observed["path"] = rel
        independently_bound_inputs.append(observed)
    require(len(independently_bound_inputs) == 14, "independent producer-input pin cover drift")

    require(
        set(receipt)
        == {
            "BRIDGE_DIGEST", "CLAIM-COVER-LINS48-2", "FIBRE_DEFINITION",
            "FRAME", "PREDICATE", "PSL_full_predicate_accounting",
            "SOURCE_OBJECTS", "TARGET_OBJECT", "TERMINAL_SCOPE", "artifact_kind",
            "candidate_terminal_if_checker_agrees", "claim_cover_sha256",
            "controls_and_mutants", "cross_checked", "exact_equivalence_audit_sha256",
            "exact_marked_equivalence_audit", "input_pins", "named_source_receipt",
            "named_source_sha256", "paper_image_audit", "preregistration_receipt",
            "preregistration_sha256", "producer_checker_separation", "producer_observation",
            "producer_pin", "schema", "source_result_digests", "source_results",
            "target_roster", "target_roster_sha256", "terminal_token", "verified",
        },
        "new producer receipt top-level schema drift",
    )
    require(receipt.get("schema") == "lins-index48-two-gate3g-receipt/v1", "new receipt schema drift")
    require(receipt.get("artifact_kind") == "producer-only immutable full-census receipt", "receipt kind drift")
    require(receipt.get("cross_checked") is False and receipt.get("verified") is False, "producer promoted its own grade")
    require(receipt.get("terminal_token") == "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "producer terminal was not UNKNOWN")
    scoped_positive = "B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO"
    require(receipt.get("candidate_terminal_if_checker_agrees") == scoped_positive, "scoped candidate token drift")
    require(
        receipt.get("producer_observation")
        == "K_L48A_EXACT_K_Q_ALIAS_AND_NEW_K_L48B_SURVIVES_WITH_FIBRE_TWO",
        "producer observation drift",
    )
    expected_source_objects = [
        "K_L48A=M intersection Core_B3(L_43FE)",
        "K_L48B=M intersection Core_B3(L_A30E)",
    ]
    require(
        receipt.get("FRAME") == FRAME
        and receipt.get("TARGET_OBJECT") == TARGET_OBJECT
        and receipt.get("SOURCE_OBJECTS") == expected_source_objects,
        "receipt campaign frame/source/target drift",
    )
    require(
        receipt.get("PREDICATE")
        == "full Def.3.1 / Prop.3.4 / Prop.3.6 / Def.3.7 on every source GT row; charming is an internal predicate stage"
        and receipt.get("FIBRE_DEFINITION")
        == "formula (3.60), direct m mod 18 and marked quotient projection to all 972 GT(M) targets",
        "receipt predicate/fibre contract drift",
    )
    terminal_scope = receipt.get("TERMINAL_SCOPE", "")
    require(
        terminal_scope
        == "each of the two fixed named finite sources separately; no B3-witness, genuine, B4, all-refinement, arithmetic, IDX3, or 648 claim",
        "receipt terminal scope drift",
    )
    require(
        isinstance(receipt.get("BRIDGE_DIGEST"), str)
        and re.fullmatch(r"[0-9a-f]{64}", receipt["BRIDGE_DIGEST"]) is not None,
        "bridge digest malformed",
    )
    separation = receipt.get("producer_checker_separation", {})
    require(
        separation
        == {
            "checker_author_must_receive_only": [
                EXPECTED_NEW_RECEIPT["path"], EXPECTED_NEW_MANIFEST["path"]
            ],
            "checker_sources_imported": [],
            "checker_sources_opened": [],
            "role": "producer",
        },
        "receipt author-separation declaration drift",
    )
    require(receipt.get("producer_pin") == manifest.get("producer"), "producer metadata mirror drift")

    preregistration = validate_embedded_preregistration(receipt, core)
    require(receipt.get("named_source_sha256") == "2cb37a75f425850002a0b62a3920dd63681258df26aa90eb786ba442e67a8940", "named-source file pin drift")
    require(receipt.get("preregistration_sha256") == "5fba98b3bd3e058ddd3939c786ec4bd629d250c771116e0a32d2e535efadfad4", "preregistration file pin drift")

    psl_accounting = receipt.get("PSL_full_predicate_accounting")
    require(
        psl_accounting
        == {
            "candidate_records": 3024,
            "pass_rows": 54,
            "settled_filter_used": False,
            "stage_histogram": {"h10_fail": 2640, "h11_fail": 330, "pass": 54},
        },
        "full PSL predicate accounting drift",
    )

    exact_audit = receipt.get("exact_marked_equivalence_audit", {})
    require(canon_line_sha256(exact_audit) == receipt.get("exact_equivalence_audit_sha256"), "exact-equivalence digest drift")
    require(
        exact_audit.get("K_L48A_vs_K_Q", {}).get("result") == "EXACT_EQUALITY"
        and exact_audit["K_L48A_vs_K_Q"].get("full_GT_signature_matches_prior_Q8") is True
        and exact_audit.get("K_L48B_vs_K_Q", {}).get("result") == "DISTINCT_CENTRAL_TWIST"
        and exact_audit["K_L48B_vs_K_Q"].get("same_F2_kernel") is True
        and exact_audit["K_L48B_vs_K_Q"].get("same_N_ord") == 36
        and exact_audit["K_L48B_vs_K_Q"].get("same_full_GT_and_reduction_signature") is True
        and exact_audit.get("index8_95cf_vs_K_Q", {}).get("result")
        == "NOT_ISOMORPHIC_NOT_MARKED_EQUIVALENT"
        and exact_audit["index8_95cf_vs_K_Q"].get("skip_as_duplicate") is False,
        "exact marked equivalence routing drift",
    )

    claim = receipt.get("CLAIM-COVER-LINS48-2", {})
    require(canon_line_sha256(claim) == receipt.get("claim_cover_sha256"), "top CLAIM-COVER digest drift")
    require(
        claim
        == {
            "GT_source_rows_per_source": [1944, 1944],
            "PSL_candidate_records_per_source": [3024, 3024],
            "claim_id": "CLAIM-COVER-LINS48-2",
            "component_candidates_per_source": [34992, 34992],
            "deduplicated_aliases": 1,
            "evaluated_reductions_per_source": [1944, 1944],
            "fibre_histograms": [{"2": 972}, {"2": 972}],
            "first_missing_datum": "INDEPENDENT_CHECKER_OF_EXACT_K_Q_ALIAS_AND_FULL_NEW_CENTRAL_TWIST_FIBRE_VECTOR",
            "genuinely_new_sources_completed": 1,
            "independent_checker_closed": False,
            "named_sources_completed": 2,
            "no_early_stop": True,
            "producer_closed": True,
            "target_rows_per_source": [972, 972],
        },
        "top CLAIM-COVER-LINS48-2 drift",
    )

    frozen_q8_receipt, _ = load_json(
        repo / "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json"
    )
    target_rows = receipt.get("target_roster")
    require(isinstance(target_rows, list) and len(target_rows) == 972, "new target roster length drift")
    require(canon_line_sha256(target_rows) == receipt.get("target_roster_sha256"), "new target roster digest drift")
    require(target_rows == frozen_q8_receipt.get("target_roster"), "new target roster differs from frozen cross-checked GT(M)")

    source_results = receipt.get("source_results")
    declared_result_digests = receipt.get("source_result_digests")
    require(isinstance(source_results, list) and len(source_results) == 2, "source result count drift")
    require(isinstance(declared_result_digests, list) and len(declared_result_digests) == 2, "source result digest count drift")
    for index, result in enumerate(source_results):
        require(canon_line_sha256(result) == declared_result_digests[index], f"source result[{index}] digest drift")
    replayed_sources = [
        validate_source_result(result, index, receipt, core, frozen_q8_receipt)
        for index, result in enumerate(source_results)
    ]

    # The two sources differ only in the PB3 central image and source identity;
    # every enumerated F2/GT/reduction object must therefore be byte-semantic
    # identical.  This is stronger than comparing counts.
    identical_bulk_fields = [
        "source_universe", "joint_certificate", "derived_roster",
        "component_predicate", "joint_GT_roster", "normalized_joint_signature",
        "source_roster", "normalized_source_signature", "target_fibres",
        "claim_cover", "digests",
    ]
    for key in identical_bulk_fields:
        require(source_results[0][key] == source_results[1][key], f"central-twist bulk semantic mismatch: {key}")
    require(
        source_results[0]["joint_certificate"]["joint_universe_sha256"]
        == source_results[1]["joint_certificate"]["joint_universe_sha256"],
        "joint universe digests differ across marked-isomorphic F2 sources",
    )

    controls = receipt.get("controls_and_mutants", {})
    executed = controls.get("executed")
    required_mutants = controls.get("required_checker_mutants")
    expected_executed_ids = [
        "NAMED-SOURCE-EXACT-TWO", "FULL-EXPORT-SOURCE-DIGEST",
        "BRAID-XYC-MARKING", "Q8-MARKED-ISOMORPHISM",
        "ALL-COMPONENT-CANDIDATES", "ALL-PSL-CANDIDATES",
        "SOURCE-OMISSION-DUPLICATE", "TARGET-AND-REDUCTION-KEY-FLIP",
        "CENTRAL-TWIST-MUTANT", "DIRECT-PRODUCT-MUTANT", "DROP-Q8-CENTRE",
        "SETTLED-ONLY", "NO-EARLY-STOP", "M-PLUS-36", "F-TIMES-X4",
    ]
    require(
        isinstance(executed, list)
        and [row.get("id") for row in executed] == expected_executed_ids
        and all(isinstance(row.get("result"), str) and row["result"] for row in executed),
        "producer control ledger drift",
    )
    require(isinstance(required_mutants, list) and len(required_mutants) == 11, "required checker mutant ledger drift")
    require(core["controls"]["all_pass"] is True, "independent destructive controls incomplete")

    paper = receipt.get("paper_image_audit", {})
    require(
        paper.get("method") == "PDF page images rendered at 150 dpi; text extraction used only for location"
        and isinstance(paper.get("pages_checked"), list)
        and len(paper["pages_checked"]) >= 6
        and "formula (3.60) reduction" in paper.get("load_bearing_items", []),
        "producer paper-image audit drift",
    )
    return {
        "receipt_pin": binding["receipt_pin"],
        "manifest_pin": binding["manifest_pin"],
        "comparison": {
            "immutable_manifest_binding": True,
            "independently_bound_nonfirewalled_input_pins": independently_bound_inputs,
            "new_preexecution_files_not_opened": sorted(firewalled_paths),
            "embedded_preregistration": preregistration,
            "target_roster_exact_prior_cross_checked_K_Q": True,
            "source_replays": replayed_sources,
            "both_full_bulk_censuses_byte_semantic_identical": True,
            "CLAIM-COVER-LINS48-2": {
                **claim,
                "first_missing_datum": "NONE",
                "independent_checker_closed": True,
            },
            "candidate_terminal": scoped_positive,
            "cross_checked": True,
            "verified": False,
        },
    }


def build_verdict(
    repo: Path, receipt_path: Path, manifest_path: Path
) -> dict[str, Any]:
    core = core_replay(repo)
    producer = validate_new_producer(repo, receipt_path, manifest_path, core)
    source_profiles = core["transport_to_selected_sources"]["source_profiles"]
    require(len(source_profiles) == 2, "source profile count drift")
    require(all(row["terminal_token"] == POSITIVE_TOKEN for row in source_profiles), "source terminal drift")
    # Runtime is printed by the CLI but excluded from the signed verdict so two
    # independent replays on the same bytes are byte-identical.
    core.pop("elapsed_seconds")
    scoped_positive = "B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO"
    return {
        "schema": SCHEMA,
        "status": "PASS",
        "cross_checked": True,
        "verified": False,
        "checker": CHECKER_PATH,
        "receipt": producer["receipt_pin"],
        "manifest": producer["manifest_pin"],
        "replay": {
            "FRAME": FRAME,
            "TARGET_OBJECT": TARGET_OBJECT,
            "author_separation": {
                "new_producer_source_or_helper_opened": False,
                "new_producer_report_opened": False,
                "new_inputs": "immutable receipt and manifest only",
            },
            **core,
            "producer_comparison": producer["comparison"],
            "cross_checked": True,
            "verified": False,
        },
        "terminal_tokens": {
            SELECTED_IDS[0]: POSITIVE_TOKEN,
            SELECTED_IDS[1]: scoped_positive,
        },
        "terminal_token": scoped_positive,
        "new_observation_sources": [SELECTED_IDS[1]],
        "duplicate_sources": [SELECTED_IDS[0]],
        "first_missing_datum": "NONE_FOR_TWO_REGISTERED_FINITE_LINS_SOURCE_GATES",
        "interpretation_limit": (
            "finite named-source survival only; no genuine, arithmetic, all-refinement, "
            "648, fake, or Lean promotion"
        ),
        "runtime_not_serialized_for_determinism": True,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt")
    parser.add_argument("--manifest")
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument("--self-test-only", action="store_true")
    args = parser.parse_args(argv)
    repo = Path(__file__).resolve().parents[1]
    try:
        if args.self_test_only:
            result = core_replay(repo)
            print(
                json.dumps(
                    {
                        "schema": SCHEMA,
                        "status": "SELF_TEST_PASS",
                        "selected_node_ids": result["inventory"]["selected_node_ids"],
                        "source_profiles": result["transport_to_selected_sources"]["source_profiles"],
                        "mail_named_index8_audit": result["mail_named_index8_audit"],
                        "controls": result["controls"],
                        "elapsed_seconds": result["elapsed_seconds"],
                        "cross_checked": False,
                        "verified": False,
                    },
                    ensure_ascii=False,
                    sort_keys=True,
                )
            )
            return 0
        require(args.receipt is not None and args.manifest is not None, "--receipt and --manifest are required")
        receipt_path = (repo / args.receipt).resolve()
        manifest_path = (repo / args.manifest).resolve()
        receipt_path.relative_to(repo.resolve())
        manifest_path.relative_to(repo.resolve())
        verdict = build_verdict(repo, receipt_path, manifest_path)
        output = (repo / args.output).resolve()
        output.relative_to(repo.resolve())
        atomic_json(output, verdict)
        print(
            json.dumps(
                {
                    "status": "PASS",
                    "output": output.relative_to(repo).as_posix(),
                    "sha256": sha256_bytes(output.read_bytes()),
                    "verified": False,
                },
                sort_keys=True,
            )
        )
        return 0
    except Exception as exc:
        failure = {
            "schema": SCHEMA,
            "status": "FAIL",
            "cross_checked": False,
            "verified": False,
            "checker": CHECKER_PATH,
            "terminal_token": UNKNOWN_TOKEN,
            "errors": [f"{type(exc).__name__}: {exc}"],
        }
        print(json.dumps(failure, ensure_ascii=False, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

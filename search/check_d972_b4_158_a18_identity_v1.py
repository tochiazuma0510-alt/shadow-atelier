#!/usr/bin/env python3
"""Independent checker for the minimal A.18/K05 semantic receipt.

The producer performs the K05 group-word replay.  This checker does not share
its GAP evaluator: it reconstructs the current rho, canonical 158 rows,
literal A.18 substitutions, tail layout, and every receipt row.  It reports
only a local K05 result.  It never promotes a quotient replay to a B4,
cofinality, Ihara, or free-F6 van-Kampen theorem.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_STAGE2 = ROOT / "search" / "probe" / "hsp7_gap_v1" / "stage2_k05.g"
DEFAULT_RECEIPT = Path("d972_b4_158_a18_identity_v1.json")

SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
STAGE2_SHA = "b2522f7d701525dc81c408d2b37b9fe693f017a11eeafb9333131de8c361daf5"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"

LABELS = ("X12", "X13", "X14", "X23", "X24", "X34")
PAIRS = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
LEGACY_RHO = ((-3, -5, -6), (3,), (5,), (-1, -2, -3), (-1, -4, -5), (1,))
A18_MAPS = (
    ("123", [[1], [4]]),
    ("234", [[4], [6]]),
    ("12,3,4", [[2, 4], [6]]),
    ("1,23,4", [[1, 2], [5, 6]]),
    ("1,2,34", [[1], [4, 5]]),
)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reduce_word(word: Iterable[int]) -> list[int]:
    out: list[int] = []
    for raw in word:
        n = int(raw)
        require(n != 0, "zero in signed word")
        if out and out[-1] == -n:
            out.pop()
        else:
            out.append(n)
    return out


def inverse_word(word: Sequence[int]) -> list[int]:
    return [-int(x) for x in reversed(word)]


def rho_word(word: Sequence[int]) -> list[int]:
    out: list[int] = []
    for raw in word:
        n = int(raw)
        require(1 <= abs(n) <= 6, "rho alphabet drift")
        image = list(RHO[abs(n) - 1])
        out.extend(inverse_word(image) if n < 0 else image)
    return reduce_word(out)


def substitute_f2(word: Sequence[int], a: Sequence[int],
                  b: Sequence[int]) -> list[int]:
    out: list[int] = []
    for raw in word:
        n = int(raw)
        require(n and abs(n) in (1, 4), "F2 seed alphabet drift")
        image = list(a if abs(n) == 1 else b)
        out.extend(inverse_word(image) if n < 0 else image)
    return reduce_word(out)


def parse_stage2_rho(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    require(file_digest(path) == STAGE2_SHA, "stage2 source SHA drift")
    match = re.search(r"gensPB4\s*:=\s*\[([^]]+)\]", text)
    require(match is not None, "stage2 marked generator line missing")
    labels = tuple(x.strip() for x in match.group(1).split(","))
    require(labels == LABELS, "stage2 marked generator order drift")

    token_to_word = {name: [i + 1] for i, name in enumerate(LABELS)}
    token_to_word.update({"k" + name: [i + 1] for i, name in enumerate(LABELS)})
    sphere: dict[str, list[int]] = {}
    for name in ("x15", "x25", "x35", "x45"):
        match = re.search(rf"{name}\s*:=\s*\(([^)]*)\)\^\s*-1\s*;;", text)
        require(match is not None, f"stage2 sphere row missing: {name}")
        factors = [x.strip() for x in match.group(1).split("*") if x.strip()]
        require(factors and all(x in token_to_word for x in factors),
                f"stage2 sphere factors drift: {name}")
        sphere[name] = inverse_word([token_to_word[x][0] for x in factors])
    require(sphere["x15"] == [-3, -2, -1], "x15 sphere row drift")
    require(sphere["x25"] == [-5, -4, -1], "x25 sphere row drift")
    require(sphere["x45"] == [-6, -5, -3], "x45 sphere row drift")

    pair_to_word: dict[tuple[int, int], list[int]] = {
        pair: [i + 1] for i, pair in enumerate(PAIRS)
    }
    pair_to_word[(1, 5)] = sphere["x15"]
    pair_to_word[(2, 5)] = sphere["x25"]
    pair_to_word[(3, 5)] = sphere["x35"]
    pair_to_word[(4, 5)] = sphere["x45"]

    def shift(pair: tuple[int, int]) -> tuple[int, int]:
        values = tuple(((x - 1 + 3) % 5) + 1 for x in pair)
        return tuple(sorted(values))

    shifted = tuple(shift(pair) for pair in PAIRS)
    derived = tuple(tuple(pair_to_word[pair]) for pair in shifted)
    require(derived == RHO, "sphere/Hurwitz shift does not derive current rho")
    require(derived != LEGACY_RHO, "legacy rho was accepted")

    match = re.search(r"rhoImages\s*:=\s*\[([^]]+)\]", text)
    require(match is not None, "stage2 rhoImages line missing")
    source_tokens = tuple(x.strip() for x in match.group(1).split(","))
    token_words = {
        "x45": sphere["x45"], "kX14": [3], "kX24": [5],
        "x15": sphere["x15"], "x25": sphere["x25"], "kX12": [1],
    }
    require(tuple(tuple(token_words[x]) for x in source_tokens) == RHO,
            "stage2 rhoImages/source derivation drift")
    return {
        "generator_labels": list(labels),
        "generator_pairs": [list(x) for x in PAIRS],
        "shifted_pairs": [list(x) for x in shifted],
        "sphere_rows": {key: list(value) for key, value in sphere.items()},
        "source_rho_tokens": list(source_tokens),
        "derived_rho_words": [list(x) for x in derived],
        "legacy_rho_rejected": True,
    }


def load_canonical(input_path: Path, stage2_path: Path) -> dict[str, Any]:
    require(file_digest(input_path) == SOURCE_SHA, "canonical source SHA drift")
    source = json.loads(input_path.read_text(encoding="utf-8"))
    require(source.get("schema") == "d972-b4-p2-magnus-input/v2",
            "canonical schema drift")
    rels = [[int(x) for x in row] for row in source.get("all_relators", [])]
    require(source.get("relator_count") == 158 and len(rels) == 158,
            "canonical 158 count drift")
    for i, row in enumerate(rels):
        require(row and all(x and abs(x) <= 6 for x in row),
                f"canonical relator {i} alphabet drift")
    stage2 = parse_stage2_rho(stage2_path)
    require(source.get("rho_words") == stage2["derived_rho_words"],
            "canonical rho is not independently stage2-derived")
    require(source.get("rho_words") != [list(x) for x in LEGACY_RHO],
            "canonical legacy rho accepted")
    require(source.get("all_relators_sha256") == RELATOR_SHA and
            digest(rels) == RELATOR_SHA, "canonical relator digest drift")

    seeds = [list(row) for row in rels[18:46]]
    blocks: list[list[list[int]]] = []
    matches: list[bool] = []
    for power in range(5):
        actual = [list(row) for row in rels[18 + 28 * power:46 + 28 * power]]
        expected = [list(row) for row in seeds]
        for _ in range(power):
            expected = [rho_word(row) for row in expected]
        blocks.append(actual)
        matches.append(actual == expected)
    require(all(matches), "canonical 28x5 current-rho tail drift")
    return {
        "source": source,
        "relators": rels,
        "prefix": rels[:18],
        "seeds": seeds,
        "blocks": blocks,
        "tail_matches": matches,
        "stage2": stage2,
    }


def free_comparison(canonical: dict[str, Any]) -> list[dict[str, Any]]:
    answers: list[dict[str, Any]] = []
    seeds = canonical["seeds"]
    blocks = canonical["blocks"]
    for name, subst in A18_MAPS:
        rows = [substitute_f2(row, subst[0], subst[1]) for row in seeds]
        equal = [[rows[i] == blocks[p][i] for i in range(28)]
                 for p in range(5)]
        hits = [p for p, bits in enumerate(equal) if all(bits)]
        answers.append({
            "name": name,
            "f6_substitution": subst,
            "candidate_rows": rows,
            "free_equal_matrix": equal,
            "free_block_indices": hits,
            "first_mismatch": next(
                ((p, i) for p in range(5) for i in range(28)
                 if rows[i] != blocks[p][i]), None),
        })
    return answers


def validate_receipt(path: Path, canonical: dict[str, Any]) -> dict[str, Any]:
    receipt = json.loads(path.read_text(encoding="utf-8"))
    require(receipt.get("schema") == "d972-b4-158-a18-identity/v1",
            "receipt schema drift")
    require(receipt.get("terminal_claim") is False and
            receipt.get("scope") == "K05_quotient_only",
            "receipt scope/terminal gate failed")
    source = receipt.get("source")
    require(isinstance(source, dict), "receipt source missing")
    require(source.get("sha256") == SOURCE_SHA and
            source.get("relator_sha256") == RELATOR_SHA and
            source.get("relator_count") == 158,
            "receipt canonical source pin drift")
    require(source.get("labels") == list(LABELS), "receipt labels drift")
    require(source.get("current_rho") == [list(x) for x in RHO],
            "receipt current rho drift")
    require(source.get("legacy_rho_rejected") is True,
            "receipt legacy-rho rejection missing")
    require(source.get("prefix_rows") == canonical["prefix"],
            "receipt K05 prefix is not raw-bound")
    require(source.get("tail_blocks") == canonical["blocks"],
            "receipt tail blocks are not raw-bound")
    require(source.get("tail_block_match") == [True] * 5,
            "receipt tail layout is not complete")

    stage2 = receipt.get("stage2")
    require(isinstance(stage2, dict) and stage2.get("sha256") == STAGE2_SHA,
            "receipt stage2 source pin drift")
    require(stage2.get("marked_generator_order") == list(LABELS) and
            stage2.get("rho_source_replay") is True and
            stage2.get("rho5") is True and
            stage2.get("rho_nonidentity") is True,
            "receipt stage2 K05 rho gate incomplete")
    require(stage2.get("rho5_rows") and len(stage2["rho5_rows"]) == 6,
            "receipt rho5 rows missing")
    for i, row in enumerate(stage2["rho5_rows"], start=1):
        require(row.get("generator_index") == i and
                row.get("word_after_five") == [i] and
                row.get("identity_after_five") is True,
                f"receipt rho5 row {i} drift")

    k05 = receipt.get("k05")
    require(isinstance(k05, dict) and k05.get("prefix_rows") == canonical["prefix"] and
            k05.get("prefix_bad") == [] and
            k05.get("group_internal_replay") is True,
            "receipt K05 prefix replay incomplete")

    a18 = receipt.get("a18")
    require(isinstance(a18, dict) and a18.get("block_order") == [0, 1, 2, 3, 4],
            "receipt A18 block-order gate failed")
    maps = a18.get("maps")
    require(isinstance(maps, list) and len(maps) == len(A18_MAPS),
            "receipt A18 map count drift")
    expected = free_comparison(canonical)
    hits: list[int] = []
    exact = True
    for supplied, wanted in zip(maps, expected):
        require(supplied.get("name") == wanted["name"] and
                supplied.get("f6_substitution") == wanted["f6_substitution"],
                f"receipt A18 map identity drift: {wanted['name']}")
        require(supplied.get("candidate_rows") == wanted["candidate_rows"],
                f"receipt A18 raw rows drift: {wanted['name']}")
        matrix = supplied.get("equal_matrix")
        require(isinstance(matrix, list) and len(matrix) == 5 and
                all(isinstance(row, list) and len(row) == 28 for row in matrix),
                f"receipt A18 equality matrix shape drift: {wanted['name']}")
        require(all(type(bit) is bool for row in matrix for bit in row),
                f"receipt A18 equality matrix type drift: {wanted['name']}")
        block_indices = supplied.get("block_indices")
        require(isinstance(block_indices, list),
                f"receipt A18 block indices missing: {wanted['name']}")
        exact_hits = [p for p, row in enumerate(matrix) if all(row)]
        require(block_indices == exact_hits,
                f"receipt A18 block hits not recomputed: {wanted['name']}")
        require(supplied.get("raw_free_equal_block") ==
                [row == canonical["blocks"][p] for p in range(5)],
                f"receipt A18 free-word matrix drift: {wanted['name']}")
        row_flags = supplied.get("group_equal_rows")
        require(isinstance(row_flags, list) and len(row_flags) == 28,
                f"receipt A18 row replay shape drift: {wanted['name']}")
        if len(exact_hits) == 1:
            require(row_flags == [True] * 28,
                    f"receipt A18 group row flags incomplete: {wanted['name']}")
        else:
            require(row_flags == [False] * 28,
                    f"receipt A18 ambiguous A18 hit flags: {wanted['name']}")
        if len(exact_hits) != 1:
            exact = False
        else:
            hits.append(exact_hits[0])
    require(a18.get("block_indices") == [list(x.get("block_indices", [])) for x in maps],
            "receipt A18 block index summary drift")
    bijection = exact and sorted(hits) == [0, 1, 2, 3, 4]
    require(a18.get("block_bijection") is bijection and
            a18.get("exact_group_replay") is exact,
            "receipt A18 exact/bijection summary drift")

    normal = receipt.get("normal_closure")
    require(isinstance(normal, dict) and
            normal.get("mutual_inclusion_in_F6_certificate") == "MISSING",
            "receipt overstates free-F6 normal closure proof")
    expected_conclusion = ("EQUAL_IN_K05_BY_EXACT_GROUP_REPLAY"
                           if bijection else "UNKNOWN_UNTIL_EXACT_K05_REPLAY")
    require(normal.get("conclusion") == expected_conclusion,
            "receipt normal-closure conclusion drift")
    require(normal.get("quotient") == "F6_mod_normal_closure_of_K05_prefix",
            "receipt normal-closure quotient scope drift")
    core = receipt.get("b4_core")
    require(isinstance(core, dict) and core.get("status") == "NOT_ESTABLISHED",
            "receipt B4 core overclaim")

    status = receipt.get("status")
    require(status in ("LOCAL_K05_A18_GROUP_REPLAY_CROSSCHECKED",
                       "UNKNOWN_A18_K05_GROUP_REPLAY"),
            "receipt status overclaim")
    if status == "LOCAL_K05_A18_GROUP_REPLAY_CROSSCHECKED":
        require(bijection, "local status without exact K05 bijection")
    else:
        require(not bijection, "unknown status despite exact K05 bijection")
    return {
        "status": status,
        "free_comparison": expected,
        "group_block_indices": [list(x.get("block_indices", [])) for x in maps],
        "group_bijection": bijection,
        "normal_closure_scope": normal.get("conclusion"),
    }


def selftest(canonical: dict[str, Any]) -> dict[str, Any]:
    rows = free_comparison(canonical)
    by_name = {row["name"]: row for row in rows}
    require(by_name["123"]["free_block_indices"] == [0],
            "selftest 123 free block mismatch")
    require(by_name["234"]["free_block_indices"] == [2],
            "selftest 234 free block mismatch")
    require(by_name["12,3,4"]["free_block_indices"] == [],
            "selftest 12,3,4 unexpectedly equals a free block")
    require(by_name["1,23,4"]["free_block_indices"] == [],
            "selftest 1,23,4 unexpectedly equals a free block")
    require(by_name["1,2,34"]["free_block_indices"] == [],
            "selftest 1,2,34 unexpectedly equals a free block")
    require(by_name["12,3,4"]["candidate_rows"][1] ==
            [2, 4] * 18 and by_name["12,3,4"]["candidate_rows"][1] !=
            canonical["blocks"][2][1],
            "selftest first expected raw/current mismatch drift")
    return {
        "status": "SELFTEST_PASS",
        "free_block_indices": {
            key: value["free_block_indices"] for key, value in by_name.items()
        },
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--stage2", type=Path, default=DEFAULT_STAGE2)
    parser.add_argument("--receipt", type=Path, default=DEFAULT_RECEIPT)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    try:
        canonical = load_canonical(args.input, args.stage2)
        if args.selftest:
            print(json.dumps(selftest(canonical), sort_keys=True))
            return 0
        result = validate_receipt(args.receipt, canonical)
        print(json.dumps(result, sort_keys=True))
        return 0 if result["status"] == "LOCAL_K05_A18_GROUP_REPLAY_CROSSCHECKED" else 2
    except (OSError, ValueError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"A18_CHECK_UNKNOWN: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

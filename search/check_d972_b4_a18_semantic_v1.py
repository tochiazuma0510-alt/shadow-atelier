"""Independent checker for the minimal A.18 semantic-identification lane.

This checker intentionally does not import the GAP producer.  It reconstructs
the pinned rho orbit, the five literal A.18 maps, and all free-word checks from
the canonical JSON.  A producer receipt is never promoted to a global claim:
K05 group replay is checked structurally, while normal-closure inclusion is
explicitly required to remain NOT_RUN_BOUNDED in this lane.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


INPUT_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
STAGE2_SHA = "b2522f7d701525dc81c408d2b37b9fe693f017a11eeafb9333131de8c361daf5"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
RHO = [[-6, -5, -3], [3], [5], [-3, -2, -1], [-5, -4, -1], [1]]
MAPS = [
    {"name": "123", "substitution": [[1], [4]]},
    {"name": "234", "substitution": [[4], [6]]},
    {"name": "12,3,4", "substitution": [[2, 4], [6]]},
    {"name": "1,23,4", "substitution": [[1, 2], [5, 6]]},
    {"name": "1,2,34", "substitution": [[1], [4, 5]]},
]
SCHEMA = "d972-b4-a18-semantic/v1"
FINAL = "D972_B4_A18_SEMANTIC_V1_FINAL"


def fail(message: str) -> None:
    raise ValueError(message)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def canonical_json(value: Any) -> bytes:
    # GAP's producer uses compact JSON and emits ordinary integers/lists only
    # for this digest.  ensure_ascii matches the GAP string escaping policy.
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).encode()


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        require(isinstance(letter, int) and letter != 0, "signed word drift")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word: list[int]) -> list[int]:
    return [-letter for letter in reversed(word)]


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        require(isinstance(letter, int) and letter != 0 and abs(letter) <= 6,
                "rho alphabet drift")
        image = RHO[abs(letter) - 1]
        out.extend(inverse_word(image) if letter < 0 else image)
    return reduce_word(out)


def substitute_marked(word: list[int], first: list[int], second: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        require(isinstance(letter, int) and letter != 0 and abs(letter) in (1, 4),
                "marked F2 alphabet drift")
        image = first if abs(letter) == 1 else second
        out.extend(inverse_word(image) if letter < 0 else image)
    return reduce_word(out)


def load_input(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    require(sha_bytes(raw) == INPUT_SHA, "canonical input SHA drift")
    data = json.loads(raw)
    require(data.get("schema") == "d972-b4-p2-magnus-input/v2", "input schema drift")
    relators = data.get("all_relators")
    require(isinstance(relators, list) and len(relators) == 158,
            "relator count drift")
    require(data.get("relator_count") == 158, "relator_count drift")
    require(data.get("rho_words") == RHO, "rho words drift")
    require(data.get("rho_words_source") == "universal_v2_canonical",
            "rho source drift")
    require(data.get("all_relators_sha256") == RELATOR_SHA, "metadata digest drift")
    require(sha_bytes(canonical_json(relators)) == RELATOR_SHA,
            "relator digest drift")
    seeds = [list(row) for row in relators[18:46]]
    blocks = [
        [list(row) for row in relators[18 + 28 * p:46 + 28 * p]]
        for p in range(5)
    ]
    expected = []
    for power in range(5):
        rows = [list(row) for row in seeds]
        for _ in range(power):
            rows = [rho_word(row) for row in rows]
        expected.append(rows)
    require(blocks == expected, "rho block drift")
    return {
        "raw": raw,
        "relators": relators,
        "seeds": seeds,
        "blocks": blocks,
        "source_sha256": INPUT_SHA,
        "relator_sha256": RELATOR_SHA,
    }


def check_map_shape(receipt_map: dict[str, Any], canonical: dict[str, Any]) -> None:
    expected = next((item for item in MAPS if item["name"] == receipt_map.get("name")), None)
    require(expected is not None, "unknown A18 map")
    require(receipt_map.get("substitution") == expected["substitution"],
            "A18 substitution drift")
    candidates = [
        substitute_marked(row, expected["substitution"][0], expected["substitution"][1])
        for row in canonical["seeds"]
    ]
    require(receipt_map.get("candidate_rows") == candidates,
            f"candidate rows drift for {expected['name']}")
    comparisons = receipt_map.get("comparisons")
    require(isinstance(comparisons, list) and len(comparisons) == 5,
            f"comparison count drift for {expected['name']}")
    hits: list[int] = []
    for power, comparison in enumerate(comparisons):
        require(comparison.get("power") == power, "A18 power drift")
        expected_free_rows = [candidates[i] == canonical["blocks"][power][i]
                              for i in range(28)]
        require(comparison.get("free_equal_rows") == expected_free_rows,
                "free row comparison drift")
        require(comparison.get("free_equal") == all(expected_free_rows),
                "free comparison aggregate drift")
        # The producer's group comparison is not reproducible without GAP's
        # K05 presentation.  It is still schema-checked and must be marked as
        # having replayed the exact six-generator words.
        group_rows = comparison.get("group_equal_rows")
        require(isinstance(group_rows, list) and len(group_rows) == 28,
                "group row comparison shape drift")
        require(all(isinstance(x, bool) for x in group_rows),
                "group row comparison type drift")
        require(comparison.get("group_equal") == all(group_rows),
                "group comparison aggregate drift")
        require(comparison.get("group_replay") is True,
                "group replay gate missing")
        if comparison["group_equal"]:
            hits.append(power)
    require(receipt_map.get("matched_blocks") == hits, "matched block drift")
    require(receipt_map.get("raw_a18_replay") is True, "A18 replay gate missing")
    normal = receipt_map.get("normal_closure")
    require(isinstance(normal, dict), "normal-closure record missing")
    require(normal.get("status") == "NOT_RUN_BOUNDED",
            "normal-closure lane was not fail-closed")
    require(normal.get("mutual_inclusion") is None,
            "normal-closure claim unexpectedly present")


def check_receipt(receipt_path: Path, input_path: Path) -> dict[str, Any]:
    canonical = load_input(input_path)
    receipt = json.loads(receipt_path.read_bytes())
    require(receipt.get("schema") == SCHEMA, "receipt schema drift")
    require(receipt.get("final_marker") == FINAL, "final marker drift")
    require(receipt.get("terminal_claim") is False, "terminal claim must be false")
    require(receipt.get("input_sha256") == INPUT_SHA, "receipt input binding drift")
    require(receipt.get("relator_sha256") == RELATOR_SHA,
            "receipt relator binding drift")
    require(receipt.get("rho_words") == RHO, "receipt rho binding drift")
    require(receipt.get("normal_closure_status") == "NOT_RUN_BOUNDED",
            "receipt closure status drift")
    status = receipt.get("status")
    if status == "A18_SEMANTIC_SELFTEST_PASS":
        require(receipt.get("seed_count") == 28 and receipt.get("block_count") == 5,
                "selftest counts drift")
        require(receipt.get("k05_relator_count") == 18 and
                receipt.get("a18_map_count") == 5, "selftest map counts drift")
        return {"status": status, "maps": 5, "comparisons": 0}
    require(status == "A18_SEMANTIC_K05_ROW_REPLAY", "unexpected receipt status")
    require(receipt.get("stage2_sha256") == STAGE2_SHA, "stage2 binding drift")
    k05 = receipt.get("k05")
    require(isinstance(k05, dict) and k05.get("relator_count") == 18,
            "K05 count drift")
    require(k05.get("relator_rows") == canonical["relators"][:18],
            "K05 relator rows drift")
    replay = k05.get("rho_relator_replay")
    require(isinstance(replay, list) and len(replay) == 18,
            "K05 replay count drift")
    for index, item in enumerate(replay):
        require(item.get("relator") == canonical["relators"][index],
                "K05 relator replay row drift")
        require(item.get("power_count") == 5 and
                item.get("identity_at_all_powers") is True,
                "K05 relator replay gate drift")
        powers = item.get("powers")
        require(isinstance(powers, list) and len(powers) == 5,
                "K05 power ledger drift")
        require([x.get("power") for x in powers] == list(range(5)) and
                all(x.get("identity") is True for x in powers),
                "K05 power identity drift")
    require(k05.get("rho_relator_bad") == 0 and k05.get("group_replay") is True,
            "K05 replay aggregate drift")
    rho5 = k05.get("rho5_generator_replay")
    require(isinstance(rho5, list) and len(rho5) == 6 and k05.get("rho5") is True,
            "rho5 replay drift")
    for index, item in enumerate(rho5, 1):
        require(item.get("generator_index") == index and
                item.get("word_after_five") == [index] and
                item.get("identity_after_five") is True,
                "rho5 generator row drift")
    tail = receipt.get("tail")
    require(isinstance(tail, dict) and tail.get("seed_count") == 28 and
            tail.get("block_count") == 5 and tail.get("seed_rows") == canonical["seeds"] and
            tail.get("blocks") == canonical["blocks"] and
            tail.get("block_match") is True, "tail binding drift")
    a18 = receipt.get("a18")
    require(isinstance(a18, dict) and a18.get("map_count") == 5 and
            a18.get("rowwise_group_replay") is True and
            a18.get("normal_closure_status") == "NOT_RUN_BOUNDED",
            "A18 aggregate gate drift")
    maps = a18.get("maps")
    require(isinstance(maps, list) and len(maps) == 5, "A18 map count drift")
    for expected, item in zip(MAPS, maps, strict=True):
        require(item.get("name") == expected["name"], "A18 map ordering drift")
        check_map_shape(item, canonical)
    require(receipt.get("blockers") == ["NO_NORMAL_CLOSURE_REPLAY",
                                          "NO_B4_OR_GLOBAL_CLAIM",
                                          "USE_U_A18_FINITE_SEPARATOR_LANE_FOR_AGGREGATE_CLOSURE"],
            "A18 blocker ledger drift")
    return {"status": status, "maps": 5, "comparisons": 25}


def selftest(input_path: Path) -> None:
    canonical = load_input(input_path)
    require(rho_word([1]) == [-6, -5, -3], "rho selftest failed")
    require(rho_word([-1]) == [3, 5, 6], "inverse rho selftest failed")
    require(substitute_marked([1, -4], [1], [4]) == [1, -4],
            "substitution selftest failed")
    synthetic = {
        "name": "123",
        "substitution": [[1], [4]],
        "candidate_rows": [
            substitute_marked(row, [1], [4]) for row in canonical["seeds"]
        ],
        "comparisons": [],
        "matched_blocks": [],
        "raw_a18_replay": True,
        "normal_closure": {"status": "NOT_RUN_BOUNDED", "mutual_inclusion": None},
    }
    try:
        check_map_shape(synthetic, canonical)
    except ValueError:
        pass
    else:
        fail("negative A18 comparison fixture was accepted")
    print("D972_B4_A18_SEMANTIC_CHECKER_SELFTEST_PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path,
                        default=Path("search/certs/d972_b4_p2_magnus_input_v2_20260816.json"))
    parser.add_argument("--receipt", type=Path,
                        default=Path("ci/out/d972_b4_a18_semantic_v1.json"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        selftest(args.input)
        return 0
    summary = check_receipt(args.receipt, args.input)
    result = {
        "schema": "d972-b4-a18-semantic-crosscheck/v1",
        "status": "A18_SEMANTIC_CROSSCHECKED_NO_GLOBAL_CLAIM",
        "producer_receipt": str(args.receipt),
        "input_sha256": INPUT_SHA,
        "relator_sha256": RELATOR_SHA,
        "stage2_sha256": STAGE2_SHA if summary["status"] != "A18_SEMANTIC_SELFTEST_PASS" else None,
        "producer_status": summary["status"],
        "map_count": summary["maps"],
        "comparison_count": summary["comparisons"],
        "k05_group_replay_independent": False,
        "normal_closure_status": "NOT_RUN_BOUNDED",
        "terminal_claim": False,
    }
    output = json.dumps(result, ensure_ascii=True, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8", newline="\n")
    print(output, end="")
    print("D972_B4_A18_SEMANTIC_CHECKER_FINAL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

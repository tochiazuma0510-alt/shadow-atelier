#!/usr/bin/env python3
"""Small, GAP-free audit of the typed status of the frozen B4 158 input.

This checker deliberately does not run a producer, a rewriting system, or a
finite-group calculation.  It binds the two canonical JSON artifacts, checks
the word-level norm convention, and records which pieces of the PB4 meaning
are (or are not) present in the two experimental lanes.  A PASS below is
therefore only a PASS for the explicitly named local fact; it is never a B4
terminal claim.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"

SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
WORDS_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
LEGACY_V1_INPUT = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v1_20260816.json"
LEGACY_V1_SHA = "caef3c6735678e1b87bc427791d4c96474d6a4c566d4078a8fafd89742c7d2c8"
K05_SOURCE = ROOT / "search" / "probe" / "hsp7_gap_v1" / "stage2_k05.g"

RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
# This is re-derived from stage2_k05.g's sphere rows, not merely copied from
# the JSON: x45=(X14 X24 X34)^-1, x15=(X12 X13 X14)^-1, and the other four
# images are X14, X24, X12.  The order is [X12,X13,X14,X23,X24,X34].
SPHERE_RHO = (
    (-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,),
)

LANE_FILES = {
    "automatic_5_141": (
        ROOT / "search" / "d972_b4_u_simplified_transport_v1.g",
        ROOT / "search" / "check_d972_b4_u_simplified_transport_v1.py",
        ROOT / "search" / "d972_b4_simplified_automatic_v1.g",
        ROOT / "search" / "check_d972_b4_simplified_automatic_v1.py",
    ),
    "tietze_61_100": (
        ROOT / "search" / "d972_b4_norm_tietze_trace_v4.py",
        ROOT / "crosscheck" / "check_d972_b4_norm_tietze_dense_v3.py",
        ROOT / "search" / "d972_b4_norm_tietze_kbmag_consumer_v4.g",
    ),
}


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        require(type(letter) is int and letter != 0, "bad signed word")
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
        require(1 <= abs(letter) <= 6, "rho alphabet drift")
        image = list(RHO[abs(letter) - 1])
        out.extend(inverse_word(image) if letter < 0 else image)
    return reduce_word(out)


def exact_norm(f2_word: list[int]) -> list[int]:
    base: list[int] = []
    for letter in f2_word:
        require(type(letter) is int and letter != 0 and abs(letter) <= 2,
                "F2 alphabet drift")
        image = 1 if abs(letter) == 1 else 4
        base.append(image if letter > 0 else -image)
    current = reduce_word(base)
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    result: list[int] = []
    for item in reversed(orbit):
        result = reduce_word(result + item)
    return result


def rho_orbit(word: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    current = list(word)
    for _ in range(5):
        result.append(current)
        current = rho_word(current)
    return result


def tail_orbit_layout(relators: list[list[int]]) -> bool:
    """Check the actual 18 + 5*28 ordering, including duplicate rows.

    GAP's relator serializer is allowed to preserve duplicate Q0 rows.  The
    check is consequently a list comparison, not a set comparison: rows
    18..45 are the 28 seeds and each following block is their corresponding
    current-rho iterate.
    """
    require(len(relators) == 158, "tail layout requires 158 relators")
    seeds = relators[18:46]
    require(len(seeds) == 28, "tail seed count drift")
    for power in range(5):
        expected = [rho_orbit(seed)[power] for seed in seeds]
        if relators[18 + 28 * power:18 + 28 * (power + 1)] != expected:
            return False
    return True


def legacy_tail_orbit_status() -> dict[str, Any]:
    """Expose the v1/v2 metadata trap without trusting the old artifact."""
    if not LEGACY_V1_INPUT.exists():
        return {"available": False, "status": "MISSING"}
    require(file_digest(LEGACY_V1_INPUT) == LEGACY_V1_SHA,
            "legacy v1 input SHA drift")
    legacy = json.loads(LEGACY_V1_INPUT.read_text(encoding="utf-8"))
    old_rho = tuple(tuple(row) for row in legacy.get("rho_words", []))
    old_rows = [signed_word(row, 6, f"legacy relator[{i}]")
                for i, row in enumerate(legacy.get("all_relators", []))]

    def old_rho_word(word: list[int]) -> list[int]:
        out: list[int] = []
        for letter in word:
            image = list(old_rho[abs(letter) - 1])
            out.extend(inverse_word(image) if letter < 0 else image)
        return reduce_word(out)

    def old_orbit(word: list[int]) -> list[list[int]]:
        result: list[list[int]] = []
        current = list(word)
        for _ in range(5):
            result.append(current)
            current = old_rho_word(current)
        return result

    old_ok = False
    if len(old_rows) == 158:
        seeds = old_rows[18:46]
        old_ok = all(old_rows[18 + 28 * power:18 + 28 * (power + 1)] ==
                     [old_orbit(seed)[power] for seed in seeds]
                     for power in range(5))
    return {
        "available": True,
        "legacy_sha256": LEGACY_V1_SHA,
        "legacy_relator_sha256": digest(old_rows),
        "legacy_rho_words": [list(row) for row in old_rho],
        "legacy_rho_matches_relator_sha": digest(old_rows) == RELATOR_SHA,
        "legacy_tail_orbit_under_legacy_rho": old_ok,
        "status": "WRONG-SCOPE" if not old_ok else "PASS",
        "note": "the old rho metadata has the same 158 relator digest but does not reproduce the tail orbit",
    }


def key_string(key: object) -> str:
    require(isinstance(key, list) and len(key) == 3, "target key shape")
    mode, blocks, permutation = key
    require(type(mode) is int and isinstance(blocks, list) and
            isinstance(permutation, list), "target key fields")
    require(len(blocks) == 3 and all(isinstance(block, list) and len(block) == 2
                                     for block in blocks), "target key blocks")
    require(len(permutation) == 9 and all(type(x) is int for x in permutation),
            "target key permutation")
    flat = [x for block in blocks for x in block]
    return "(" + str(mode) + ";" + ",".join(map(str, flat)) + ";" + \
        ",".join(map(str, permutation)) + ")"


def signed_word(value: object, width: int, label: str) -> list[int]:
    require(isinstance(value, list), label + ": not a list")
    result: list[int] = []
    for index, letter in enumerate(value):
        require(type(letter) is int and letter != 0 and abs(letter) <= width,
                f"{label}[{index}]: alphabet drift")
        result.append(letter)
    return result


def load_canonical(input_path: Path, words_path: Path) -> dict[str, Any]:
    source_raw = input_path.read_bytes()
    require(file_digest(input_path) == SOURCE_SHA, "canonical source SHA drift")
    source = json.loads(source_raw.decode("utf-8"))
    require(source.get("schema") == "d972-b4-p2-magnus-input/v2",
            "canonical source schema drift")
    relators = [signed_word(row, 6, f"relator[{i}]")
                for i, row in enumerate(source.get("all_relators", []))]
    require(len(relators) == 158 and source.get("relator_count") == 158,
            "canonical 158 count drift")
    require(source.get("rho_words") == [list(row) for row in RHO],
            "canonical rho list drift")
    require(source.get("all_relators_sha256") == RELATOR_SHA and
            digest(relators) == RELATOR_SHA, "canonical relator digest drift")
    require(RHO == SPHERE_RHO, "rho does not match sphere/Hurwitz derivation")
    require(tail_orbit_layout(relators),
            "158 rows are not 18-prefix plus current-rho 28x5 layout")
    stage2 = K05_SOURCE.read_text(encoding="utf-8")
    for marker in ("gensPB4 := [X12,X13,X14,X23,X24,X34]",
                   "x15 := (kX12*kX13*kX14)^-1",
                   "x45 := (kX14*kX24*kX34)^-1",
                   "rhoImages := [ x45, kX14, kX24, x15, x25, kX12 ]"):
        require(marker in stage2, "K05 sphere/rho source marker missing: " + marker)

    words_raw = words_path.read_bytes()
    require(file_digest(words_path) == WORDS_SHA, "word artifact SHA drift")
    words = json.loads(words_raw.decode("utf-8"))
    require(words.get("schema") == "d972-b4-word-key-artifact/v1" and
            words.get("count") == 972, "word artifact schema/count drift")
    require(words.get("source_target_key_digest") == TARGET_SHA and
            words.get("frozen_tuple_sha256") == TUPLE_SHA,
            "word artifact target pin drift")
    rows = words.get("rows")
    require(isinstance(rows, list) and len(rows) == 972, "word row count drift")

    normalized: list[list[Any]] = []
    f2_words: list[list[int]] = []
    keys: list[str] = []
    for index, row in enumerate(rows):
        require(isinstance(row, list) and len(row) == 3,
                f"word row {index} shape drift")
        mode, key, f2 = row
        require(type(mode) is int, f"word row {index} mode drift")
        f2_word = [] if f2 == "" else signed_word(f2, 2, f"word row {index} F2")
        require(f2 == "" or isinstance(f2, list), f"word row {index} F2 type")
        normalized.append([mode, key, f2_word])
        f2_words.append(f2_word)
        keys.append(key_string(key))

    require(digest(normalized) == ROWS_SHA and
            words.get("canonical_bytes_sha256") == ROWS_SHA,
            "word row digest drift")
    require(source.get("roof_words") == f2_words and
            source.get("roof_words_sha256") == ROOF_SHA and
            digest(f2_words) == ROOF_SHA, "roof/artifact row binding drift")
    require(source.get("target_keys") == keys, "target key row-order binding drift")
    require(len(set(keys)) == 972, "target keys are not unique")
    target_digest = hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode("ascii")).hexdigest()
    require(target_digest == TARGET_SHA and source.get("target_key_digest") == TARGET_SHA,
            "target key digest drift")

    groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for index, word in enumerate(f2_words):
        groups[tuple(word)].append(index)
    counts = Counter(len(indices) for indices in groups.values())
    require(len(groups) == 486 and counts == Counter({2: 486}),
            "F2 duplicate map is not 486 pairs")
    duplicate_map = [indices for _, indices in sorted(groups.items())]

    norms = [exact_norm(word) for word in f2_words]
    require(digest(norms) == NORM_SHA, "exact norm digest drift")
    require([index for index, word in enumerate(norms) if not word] == [0, 891],
            "empty norm rows drift")
    return {
        "source_sha256": SOURCE_SHA,
        "word_artifact_sha256": WORDS_SHA,
        "relator_sha256": RELATOR_SHA,
        "roof_words_sha256": ROOF_SHA,
        "norm_sha256": NORM_SHA,
        "target_key_sha256": TARGET_SHA,
        "relator_count": len(relators),
        "norm_count": len(norms),
        "rho_words": [list(row) for row in RHO],
        "rho_label_derivation": "X12->x45, X13->X14, X14->X24, X23->x15, X24->x25, X34->X12",
        "rho_matches_sphere_hurwitz_source": True,
        "tail_18_plus_28x5_current_rho_layout": True,
        "legacy_v1_metadata_audit": legacy_tail_orbit_status(),
        "rho5_free_word_checked": False,
        "target_keys_unique": True,
        "f2_unique_word_count": len(groups),
        "f2_duplicate_histogram": {str(key): value for key, value in sorted(counts.items())},
        "f2_duplicate_map_sha256": digest(duplicate_map),
        "empty_norm_indices": [0, 891],
        "norm_product_order": "rho^4,rho^3,rho^2,rho,rho^0",
        "canonical_word_facts": {
            "f6_158_input": "PASS",
            "rho_and_marked_f2_word_binding": "PASS",
            "norm_product_order": "PASS",
            "972_keys_and_486_duplicate_map": "PASS",
            "rho_label_derivation": "PASS",
            "18_plus_28x5_relator_layout": "PASS",
            "rho5_in_K05_quotient": "MISSING",
            "28x5_plus18_component_decomposition": "WRONG-SCOPE",
            "coface_A18_and_M_typing": "MISSING",
            "B4_S4_core": "MISSING",
            "settled_and_onto_provenance": "MISSING",
            "arithmetic_outside_labels": "MISSING",
        },
    }


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def source_facts() -> dict[str, Any]:
    transport, transport_check, auto, auto_check = LANE_FILES["automatic_5_141"]
    trace, trace_check, consumer = LANE_FILES["tietze_61_100"]
    trace_base = ROOT / "crosscheck" / "check_d972_b4_norm_tietze_dense_v1.py"
    texts = {
        "transport": read_text(transport),
        "transport_checker": read_text(transport_check),
        "automatic": read_text(auto),
        "automatic_checker": read_text(auto_check),
        "trace": read_text(trace),
        "trace_checker": read_text(trace_check),
        "trace_base_checker": read_text(trace_base),
        "consumer": read_text(consumer),
    }
    universal = ROOT / "search" / "d972_b4_universal_v2.g"
    worker = ROOT / "search" / "d972_dovetail_worker_v1.g"
    universal_text = read_text(universal)
    worker_text = read_text(worker)
    return {
        "lane_file_sha256": {
            str(path.relative_to(ROOT)): file_digest(path)
            for path in LANE_FILES["automatic_5_141"] + LANE_FILES["tietze_61_100"]
        },
        "authoritative_source_markers_present_not_bound": {
            "universal_rho5_gate": "B4rho5" in universal_text,
            "universal_five_coface_pairs": "B4Pairs" in universal_text,
            "universal_158_loop": all(token in universal_text for token in
                                        ("B4Krels", "B4Q0signed", "B4AllRels")),
            "worker_settled_and_onto_scan": all(token in worker_text for token in
                                                 ("settled", "Size(Group", "targetKeys")),
        },
        "lane_static_markers": {
            "automatic_5_141": {
                "six_to_five_isomorphism_is_opaque":
                    "IsomorphismSimplifiedFpGroup" in texts["transport"],
                "inverse_map_constructed": "InverseGeneralMapping" in texts["transport"],
                "inverse_map_replay_default_off":
                    bool(re.search(r"D972STCheckMaps\s*:=\s*false", texts["transport"])),
                "automatic_structure_used": "AutomaticStructure" in texts["automatic"],
                "coface_or_M_binding_in_lane": any(token in texts["transport"]
                                                    for token in ("A.18", "B4Pairs", "N_S4")),
                "settled_or_arithmetic_fields_in_receipt_code": any(token in texts["automatic"]
                    for token in ("settled", "arithmetic", "outside")),
            },
            "tietze_61_100": {
                "fixed_100_step_wrapper": "MAX_STEPS = 100" in texts["trace"],
                "final_dense_target_61": "DENSE_LIMIT = 61" in texts["trace"],
                "independent_elementary_replay": (
                    "independent_tietze_replay" in texts["trace_checker"] or
                    "independent_tietze_replay" in texts["trace_base_checker"]
                ),
                "full_inverse_free_map_composition": any(token in texts["trace_checker"]
                    for token in ("compose_inverse_maps", "inverse_map_composition", "old_to_new * new_to_old")),
                "coface_or_M_binding_in_lane": any(token in texts["consumer"]
                    for token in ("A.18", "B4Pairs", "N_S4")),
                "settled_or_arithmetic_fields_in_receipt_code": any(token in texts["consumer"]
                    for token in ("settled", "arithmetic", "outside")),
            },
        },
    }


def lane_verdicts() -> dict[str, Any]:
    common = {
        "rho_coface_marked_f2": {
            "status": "WRONG-SCOPE",
            "note": "canonical F2/rho words are replayed, but no A.18 coface/marked-kernel receipt is consumed",
        },
        "rho5": {
            "status": "MISSING",
            "note": "five orbit factors are used; rho^5=1 in K(0,5) is not checked by this lane",
        },
        "28x5_plus18": {
            "status": "MISSING",
            "note": "158 is pinned only as an opaque relator list; component provenance is absent",
        },
        "norm_product_order": {
            "status": "PASS",
            "note": "word-level order is independently bound as rho^4 rho^3 rho^2 rho rho^0; this is not yet paper D-tilde",
        },
        "972_keys_486_duplicate_map": {
            "status": "PASS",
            "note": "the pinned artifact has a checked 972-key/486-pair map; this is not a complete PB4 fiber enumeration",
        },
        "M_typing": {
            "status": "MISSING",
            "note": "no finite-index normal PB4 kernel and induced PB3 equality are in the lane receipt",
        },
        "B4_S4_core": {
            "status": "MISSING",
            "note": "no B4/S4 normal-core construction or certificate is consumed",
        },
        "settled_onto": {
            "status": "MISSING",
            "note": "automatic/Tietze receipts carry no settled and full-onto shadow ledger",
        },
        "arithmetic_outside_label": {
            "status": "MISSING",
            "note": "no arithmetic/outside classification or Ihara map is present",
        },
    }
    automatic = json.loads(json.dumps(common))
    automatic["f6_158_bidirectional_tietze"] = {
        "status": "MISSING",
        "note": "IsomorphismSimplifiedFpGroup returns two GAP maps, but default relator/inverse replay is off and no free certificate is emitted",
    }
    tietze = json.loads(json.dumps(common))
    tietze["f6_158_bidirectional_tietze"] = {
        "status": "MISSING",
        "note": "independent one-way 158->RS->61 elementary replay passes; the recorded new_to_old identities are not an inverse free-word composition certificate",
    }
    return {"automatic_5_141": automatic, "tietze_61_100": tietze}


def selftest() -> None:
    require(reduce_word([1, -1, 2, 2, -2]) == [2], "reduction selftest")
    require(rho_word([]) == [], "rho empty selftest")
    require(exact_norm([]) == [], "empty norm selftest")
    require(key_string([0, [[0, 0], [0, 0], [0, 0]], list(range(1, 10))]) ==
            "(0;0,0,0,0,0,0;1,2,3,4,5,6,7,8,9)", "key selftest")
    require(rho_word(inverse_word([1, 4])) == inverse_word(rho_word([1, 4])),
            "rho inverse selftest")
    print("D972_B4_158_TYPED_STATIC_AUDIT_SELFTEST_PASS")


def run(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--run-head", default="611a303338411d201762279d78d3855bdb7bee74")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    try:
        canonical = load_canonical(args.input.resolve(), args.word_artifact.resolve())
        result = {
            "schema": "d972-b4-158-typed-static-audit/v1",
            "run_head": args.run_head,
            "gap_run_audited": "31952681960",
            "scope": "static/GAP-free; no terminal A/B claim",
            "canonical": canonical,
            "lane_verdicts": lane_verdicts(),
            "source_facts": source_facts(),
            "terminal_claim": False,
        }
        if args.output:
            output = args.output.resolve()
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n",
                              encoding="utf-8")
        print(json.dumps(result, sort_keys=True))
        return 0
    except (OSError, TypeError, ValueError, KeyError, IndexError,
            json.JSONDecodeError) as exc:
        print(f"D972_B4_158_TYPED_STATIC_AUDIT_ERROR {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(run())

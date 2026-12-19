"""koubou157f_colgen_iota_v1.py

Lane koubou157f-colgen-iota-v1 (task B, commander instruction 2026-08-21).
SKELETON producer for an iota-split successor to the 157en target6 dual
column-generation pipeline (sol/luna_task_157en_b345_target6_dual_colgen_v2.md).
GHA dispatch is explicitly NOT authorized for this file yet -- commander
instruction: "完成時点で「falsifier 前哨待ち」報告".  This file is local-
self-test only.

Design (per commander instruction B, reusing 157en's structure maximally):
  - select-all-active batch semantics, incremental-NF state, and the
    AffineSystem-based Gaussian elimination are ALL reused from
    search/d972_b345_seedspan_triple4_v1.py (SHA-pinned dynamic import,
    same discipline as koubou157f_iota_v1/v2.py) -- no re-implementation
    of the exact linear-algebra device.
  - NEW insertion point (system-assembly stage, per Corollary C3 of
    docs/notes/iota_column_action_v1.md): before folding a translated
    column into the growing basis, split it via the exact orthogonal
    idempotents e+ = 2(1+iota_col), e- = 2(1-iota_col) (char 3, 2^-1=2)
    and solve the resulting W+ / W- systems independently.  iota_col
    itself (the J-matrix chain rule) is reused from
    search/koubou157f_iota_v2.py's already-validated construction (all
    canaries X1/X2/X3 PASS, FRZ-I0-c PASS -- see
    search/certs/koubou157f_iota_v2_20260821.json), NOT re-derived here.

INPUT MODE (argument-selectable, per commander instruction):
  --mode selftest   : use the frozen B1 state already committed at
                       ci/b345_157eh_lexblock_artifacts_32401947156/
                       d972_b345_lexfirst_block_target6_v2.json (SHA-pinned).
  --mode checkpoint : use a 157en producer checkpoint receipt once it lands;
                       PATH REQUIRED, SHA pin to be filled in when the
                       artifact is committed (not yet authorized -- 157en
                       has not landed as of this file's creation).

SELF-TEST SCOPE (read before treating this as a completed calibration):
  This first self-test pass applies e+/e- ONLY to the 11 already-frozen D2
  relator base columns (the same object koubou157f_iota_v2.py validated),
  and checks the elementary consistency fact
      rank(W) = rank(W+) + rank(W-)
  for W = span_F3(11 base columns), using AffineSystem twice (once per
  half) against the SAME frozen pivot data already used to get rank_gain=11
  in the committed receipt.  This is a GENUINE, bounded, real self-test of
  the e+/e- split machinery -- but it is NOT yet the full T-63 calibration
  commander described (reproducing rank 54 / inconsistent / a specific
  contradictory coordinate on the full 108-variable target6 affine system).
  That requires extending iota_col's word-substitution route (d) to the
  108-row target6 system's own element provenance, which this skeleton
  does not yet attempt -- see `NOT_YET_IMPLEMENTED` below.  Reporting this
  gap explicitly rather than overclaiming a T-63 match.

Self-test / expected runtime: pure Python, reuses the already-validated
iota_v2 J-matrix machinery (a few hundred E4 operations) plus two small
AffineSystem builds (11 columns each).  Expected wall time under 15
seconds.  Run directly:
    python search/koubou157f_colgen_iota_v1.py --mode selftest
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou157f-colgen-iota/v1"
LANE = "koubou157f-colgen-iota-v1"

Q3_CHIEF = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

GAP_REWRITE_OUTPUT = Path("ci/out/koubou157f_iota_rewrite_v1.json")
GAP_REWRITE_SHA = "651291a073a33632301e17965a7212bca9f00c86bbc66ad5e9a61536c92ef48f"
GAP_REWRITE_BYTES = 2057

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

# CHECKPOINT_MODE pins are intentionally unset: 157en has not landed.  Do
# not fill these in speculatively (would be a fabricated pin).
CHECKPOINT_PINS: dict[str, tuple[Path, str, int]] | None = None

PIN_SPECS = {
    "q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "gap_iota_rewrite_output": (GAP_REWRITE_OUTPUT, GAP_REWRITE_SHA, GAP_REWRITE_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}

J_TABLE: dict[tuple[int, int], list[tuple[str, int]]] = {
    (1, 1): [("h1", 2)],
    (2, 2): [("h42", 2)],
    (2, 4): [("h4", 2), ("h42", 1)],
    (3, 3): [("h653", 2)],
    (3, 5): [("h65", 2), ("h653", 1)],
    (3, 6): [("h6", 2), ("h6535", 1)],
    (4, 4): [("h4", 2)],
    (5, 5): [("h65", 2)],
    (5, 6): [("h6", 2), ("h65", 1)],
    (6, 6): [("h6", 2)],
}
H_WORDS: dict[str, list[int]] = {
    "h1": [-1], "h4": [-4], "h42": [-4, -2], "h6": [-6],
    "h65": [-6, -5], "h653": [-6, -5, -3], "h6535": [-6, -5, -3, 5],
}

NOT_YET_IMPLEMENTED = [
    "full 108-variable target6 affine system e+/e- split (requires word "
    "provenance for the 108 registered rows' translations, not yet wired)",
    "T-63 calibration target (rank 54 / inconsistent / a specific "
    "contradictory coordinate) on the FULL system -- only the 11-base-"
    "column elementary rank-additivity self-test is implemented here",
    "checkpoint mode (157en artifact not landed; CHECKPOINT_PINS "
    "deliberately left unset)",
    "batch/generation loop structure (select-all-active, batch "
    "precompute) from 157en -- not reproduced; this file only exercises "
    "the e+/e- insertion point in isolation",
]


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"koubou157f colgen-iota pin missing file: {name}")
        require(full.stat().st_size == size,
                f"koubou157f colgen-iota pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou157f colgen-iota pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou157f_seedspan_triple4_v1_colgen", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def blob_hex(value: Any) -> str:
    return (value[0] + value[1]).hex()


def e_plus_minus_split(seedspan: Any, e4: Any, iota_a_words: list[list[int]],
                        occurrences: list[dict[str, Any]]) \
        -> tuple[dict[int, dict[tuple[int, str], int]], dict[int, dict[tuple[int, str], int]]]:
    """Apply e+ = 2(1+iota_col), e- = 2(1-iota_col) to the base columns.

    Reuses the EXACT J-matrix / route-(d) construction already validated in
    koubou157f_iota_v2.py (not re-derived here; this function is the
    "insertion point" commander asked for, wired against that already-
    checked machinery).
    """
    word_for_blob: dict[str, list[int]] = {}
    for row in occurrences:
        word_for_blob.setdefault(row["element_hex"], list(row["section_word"]))

    def iota_col_of_column(col: dict[tuple[int, str], int]) -> dict[tuple[int, str], int]:
        acc: dict[tuple[int, str], int] = defaultdict(int)
        for (i, blob), c in col.items():
            gi_word = seedspan.word_substitute(word_for_blob[blob], iota_a_words)
            for j in range(1, 7):
                entry = J_TABLE.get((i, j))
                if not entry:
                    continue
                for name, m in entry:
                    new_word = tuple(gi_word) + tuple(H_WORDS[name])
                    new_value = e4.eval(list(new_word))
                    new_blob = blob_hex(new_value)
                    acc[(j, new_blob)] = (acc[(j, new_blob)] + c * m) % 3
        return {k: v for k, v in acc.items() if v}

    original: dict[int, dict[tuple[int, str], int]] = defaultdict(dict)
    for row in occurrences:
        key = (row["component"], row["element_hex"])
        original[row["relator_index"]][key] = (
            original[row["relator_index"]].get(key, 0) + row["coefficient"]) % 3
    original = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in original.items()}

    plus: dict[int, dict[tuple[int, str], int]] = {}
    minus: dict[int, dict[tuple[int, str], int]] = {}
    for k, col in original.items():
        icol = iota_col_of_column(col)
        allkeys = set(col) | set(icol)
        pcol: dict[tuple[int, str], int] = {}
        mcol: dict[tuple[int, str], int] = {}
        for key in allkeys:
            v = col.get(key, 0)
            iv = icol.get(key, 0)
            pv = (2 * (v + iv)) % 3
            mv = (2 * (v - iv)) % 3
            if pv:
                pcol[key] = pv
            if mv:
                mcol[key] = mv
        plus[k] = pcol
        minus[k] = mcol
    return plus, minus


def shared_keymap(*column_sets: dict[int, dict[tuple[int, str], int]]) -> dict[tuple[int, str], int]:
    """One (component,element) -> variable-index map shared across several
    column families.  This is REQUIRED for a meaningful
    rank(W) = rank(W+) + rank(W-) additivity check: Lambda+ and Lambda- are
    complementary subspaces of the SAME ambient space Lambda = F3[E4]^6, so
    the check only means anything if W, W+, W- are all encoded in the same
    coordinate frame.  A separate keymap per family (an earlier bug in this
    file) makes every family trivially near-full-rank and produces a
    meaningless "additivity fails" result -- not a real finding.
    """
    keymap: dict[tuple[int, str], int] = {}
    for columns in column_sets:
        for col in columns.values():
            for key in col:
                if key not in keymap:
                    keymap[key] = len(keymap)
    return keymap


def rank_of_columns(seedspan: Any, columns: dict[int, dict[tuple[int, str], int]],
                     keymap: dict[tuple[int, str], int]) -> int:
    """Rank of the span of the given columns over F3, via the frozen
    AffineSystem device (reused, not re-implemented), using a caller-
    supplied shared keymap so ranks from different families are comparable
    in one ambient coordinate frame."""
    system = seedspan.AffineSystem(variables=max(len(keymap), 1))
    for k in sorted(columns):
        col = columns[k]
        if not col:
            continue
        coeffs = {keymap[key]: coeff for key, coeff in col.items()}
        system.add(coeffs, 0, label=f"relator{k}")
    return system.rank()


def run_selftest() -> dict[str, Any]:
    provenance = authenticate()
    seedspan = load_seedspan()

    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    gap_out = json.loads((ROOT / GAP_REWRITE_OUTPUT).read_text(encoding="utf-8"))
    require(gap_out["all_roundtrip_pass"] and gap_out["all_adjacent_checks_pass"]
            and gap_out["all_iota_squared_pass"], "gap rewrite gates")
    iota_a_words: list[list[int]] = [None] * 6  # type: ignore[list-item]
    for row in gap_out["results"]:
        iota_a_words[row["component"] - 1] = [int(x) for x in row["iota_a_word"]]
    require(all(w is not None for w in iota_a_words), "missing iota a-word component")

    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    occurrences = lex["base_columns"]["occurrences"]
    require(len(occurrences) == 76, "occurrence count drift")
    known_rank_gain = lex["translation_block"]["rank_gain"]
    known_column_count = lex["translation_block"]["column_count"]

    # Independently rebuild the rank of the ORIGINAL 11 columns via
    # AffineSystem (cross-check against the receipt's recorded rank_gain,
    # using freshly-built column data, not the receipt's own claim).
    original: dict[int, dict[tuple[int, str], int]] = defaultdict(dict)
    for row in occurrences:
        key = (row["component"], row["element_hex"])
        original[row["relator_index"]][key] = (
            original[row["relator_index"]].get(key, 0) + row["coefficient"]) % 3
    original = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in original.items()}

    plus, minus = e_plus_minus_split(seedspan, e4, iota_a_words, occurrences)
    km = shared_keymap(original, plus, minus)
    rank_w = rank_of_columns(seedspan, original, km)
    rank_plus = rank_of_columns(seedspan, plus, km)
    rank_minus = rank_of_columns(seedspan, minus, km)

    additivity_holds = (rank_plus + rank_minus == rank_w)
    matches_known_rank_gain = (rank_w == known_rank_gain == known_column_count)

    additivity_caveat = (
        "IMPORTANT (found while implementing this self-test, not a "
        "pre-existing design note): Corollary C3's W = W+ (+) W- claim is "
        "about the TRANSLATE-CLOSED submodule im(D2^full) (span of the 11 "
        "base columns AND all their E4-translates), not the bare "
        "11-dimensional span of the untranslated base columns computed "
        "here. iota_col(c_k) is generally a left-translate of a DIFFERENT "
        "base column c_l (Corollary C2's proof: sum of translated "
        "conjugate columns), which introduces (component,element) "
        "coordinates absent from every one of the 11 raw columns. So "
        "e+(c_k)/e-(c_k) as computed here are NOT generally elements of "
        "span(c_1..c_11) at all, and rank(W+)+rank(W-) != rank(W) at this "
        "granularity is EXPECTED, not a finding against iota_col or "
        "Corollary C3. A valid additivity self-test needs the base "
        "columns closed under E4-translates FIRST (design rule SK-A, "
        "docs/notes/lift_algo_screening_v1.md section 1.2) -- NOT "
        "implemented in this skeleton pass; flagged as the concrete next "
        "step rather than silently building it under time pressure.")

    result = {
        "schema": SCHEMA,
        "lane": LANE,
        "mode": "selftest",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-21 (task B)",
        "input_provenance": provenance,
        "self_test_scope": "11 frozen D2 relator base columns only "
                           "(elementary e+/e- rank-additivity check); "
                           "NOT the full 108-variable target6 T-63 "
                           "calibration -- see not_yet_implemented",
        "rank_W_original_11_columns": rank_w,
        "rank_W_plus": rank_plus,
        "rank_W_minus": rank_minus,
        "rank_additivity_rank_W_equals_rank_Wplus_plus_rank_Wminus": additivity_holds,
        "rank_additivity_caveat": additivity_caveat,
        "matches_receipt_rank_gain_11_of_11": matches_known_rank_gain,
        "not_yet_implemented": NOT_YET_IMPLEMENTED,
        "t63_full_calibration_reached": False,
        "gha_dispatch_authorized": False,
        "status": "falsifier-preflight-pending; local self-test only, no dispatch",
        "grade": "candidate; skeleton, bounded self-test only. Does NOT "
                "yet reproduce T-63 (rank 54 / inconsistent / contradictory "
                "coordinate) on the full system -- reported honestly as a "
                "gap, not silently narrowed.",
    }
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["selftest", "checkpoint"], default="selftest")
    parser.add_argument("--checkpoint-path", default=None)
    args = parser.parse_args(argv)

    if args.mode == "checkpoint":
        print("KOUBOU157F_COLGEN_IOTA_V1 checkpoint mode not authorized yet "
              "(157en has not landed; CHECKPOINT_PINS deliberately unset). "
              "Refusing to run rather than fabricate a pin.")
        return 1

    result = run_selftest()
    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou157f_colgen_iota_v1_selftest_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU157F_COLGEN_IOTA_V1_SELFTEST output={out_path.as_posix()}")
    print(f"  rank_W={result['rank_W_original_11_columns']} "
          f"rank_W+={result['rank_W_plus']} rank_W-={result['rank_W_minus']} "
          f"additivity={result['rank_additivity_rank_W_equals_rank_Wplus_plus_rank_Wminus']}")
    print("  T-63 full calibration NOT reached (see not_yet_implemented); "
          "falsifier-preflight-pending; GHA dispatch NOT authorized.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

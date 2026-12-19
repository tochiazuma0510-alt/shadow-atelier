#!/usr/bin/env python3
"""Fail-closed bridge from the checked dense trace to KBMAG input.

The frozen dense trace currently stops at 127 active generators.  KBMAG's
installed ``defs.h`` has a 127-symbol alphabet (one positive and one inverse
symbol per generator), so a GAP free group with 127 generators is rejected
before any rewriting starts.  The safe stock-package limit is therefore 63
generators.  This file does not run GAP or KBMAG: it binds the independent
raw-RS/Tietze replay receipt to that limit and emits an uploadable UNKNOWN
receipt instead of allowing the consumer to reach the package refusal.

The receipt is deliberately local.  It is not a finite quotient proof and it
does not promote an all-empty norm ledger to B4-B.  A separate consumer may
run only when ``status=KBMAG_INPUT_READY_UNDER_STOCK_MAXGEN``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


TRACE_SCHEMA = "d972-b4-norm-tietze-trace/v2"
CHECK_SCHEMA = "d972-b4-norm-tietze-dense-check/v1"
GATE_SCHEMA = "d972-b4-norm-tietze-kbmag-gate/v1"

SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
WORD_ARTIFACT_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
RAW_RS_SHA = "29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e"
NORM_RS_SHA = "f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8"

RAW_GENERATORS = 161
RAW_RELATORS = 5056
RELATOR_INPUT_COUNT = 158
NORM_COUNT = 972
TRACE_STEPS = 34
DENSE_TARGET = 127
# Installed KBMAG uses MAXGEN=MAXCHAR=127 for signed generator symbols.
STOCK_MAX_SYMBOLS = 127
STOCK_MAX_GENERATORS = STOCK_MAX_SYMBOLS // 2


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def reduced(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def canonical_rows(rows: list[list[int]]) -> list[list[int]]:
    return sorted(reduced(list(row)) for row in rows if row)


def signed_rows(value: object, width: int, label: str,
                *, expected_len: int | None = None) -> list[list[int]]:
    require(isinstance(value, list), f"{label}: not a list")
    if expected_len is not None:
        require(len(value) == expected_len,
                f"{label}: length {len(value)} != {expected_len}")
    rows: list[list[int]] = []
    for row_index, row in enumerate(value):
        require(isinstance(row, list), f"{label}[{row_index}]: not a list")
        checked: list[int] = []
        for letter_index, letter in enumerate(row):
            require(type(letter) is int and letter != 0,
                    f"{label}[{row_index}][{letter_index}]: bad letter")
            require(abs(letter) <= width,
                    f"{label}[{row_index}][{letter_index}]: alphabet drift")
            checked.append(letter)
        rows.append(checked)
    return rows


def _trace_gate(trace: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """Validate the lossless bridge fields already proven by the dense checker."""

    failures: list[str] = []

    def eq(field: str, expected: object) -> None:
        if trace.get(field) != expected:
            failures.append(f"trace.{field}")

    eq("schema", TRACE_SCHEMA)
    eq("source_sha256", SOURCE_SHA)
    eq("relator_sha256", RELATOR_SHA)
    eq("normalized_rows_sha256", ROWS_SHA)
    eq("roof_norm_words_sha256", NORM_SHA)
    eq("word_artifact_sha256", WORD_ARTIFACT_SHA)
    eq("rs_relators_sha256", RAW_RS_SHA)
    eq("norm_rs_words_sha256", NORM_RS_SHA)
    eq("original_relator_count", RELATOR_INPUT_COUNT)
    eq("rs_generator_count", RAW_GENERATORS)
    eq("rs_relator_count", RAW_RELATORS)
    eq("norm_count", NORM_COUNT)
    eq("max_steps", TRACE_STEPS)
    eq("dense_target_max_generators", DENSE_TARGET)
    eq("proof_level", "ELEMENTARY_TZ_NORM_AND_MAP_REPLAY_REQUIRED")
    eq("finite_quotient_claim", "NONE_UNLESS_ALL_NORMS_REPLAY_EMPTY")

    final_count = trace.get("final_generator_count")
    if type(final_count) is not int or final_count <= 0:
        failures.append("trace.final_generator_count")
        final_count = -1
    active = trace.get("final_active_generators")
    if not isinstance(active, list) or active != sorted(active) or \
            len(active) != final_count:
        failures.append("trace.final_active_generators")
    else:
        if any(type(x) is not int or x <= 0 or x > RAW_GENERATORS
               for x in active):
            failures.append("trace.final_active_generators.alphabet")

    try:
        relators = signed_rows(trace.get("final_relators"), final_count,
                               "trace.final_relators")
        norms = signed_rows(trace.get("final_norm_words"), final_count,
                            "trace.final_norm_words", expected_len=NORM_COUNT)
        if trace.get("final_relators_sha256") != digest(canonical_rows(relators)):
            failures.append("trace.final_relators_sha256")
        if trace.get("final_norm_words_sha256") != digest(norms):
            failures.append("trace.final_norm_words_sha256")
        if trace.get("final_norm_empty_count") != sum(not row for row in norms):
            failures.append("trace.final_norm_empty_count")
        if trace.get("all_norms_empty") != all(not row for row in norms):
            failures.append("trace.all_norms_empty")
    except (TypeError, ValueError):
        failures.append("trace.final_word_ledger")

    return {"final_generator_count": final_count}, failures


def _checker_gate(check: dict[str, Any], trace_sha: str,
                  trace_summary: dict[str, Any]) -> list[str]:
    failures: list[str] = []

    def eq(field: str, expected: object) -> None:
        if check.get(field) != expected:
            failures.append(f"checker.{field}")

    eq("schema", CHECK_SCHEMA)
    eq("producer_receipt_sha256", trace_sha)
    eq("source_sha256", SOURCE_SHA)
    eq("relator_sha256", RELATOR_SHA)
    eq("normalized_rows_sha256", ROWS_SHA)
    eq("roof_norm_words_sha256", NORM_SHA)
    eq("word_artifact_sha256", WORD_ARTIFACT_SHA)
    eq("raw_rs_relators_sha256", RAW_RS_SHA)
    eq("norm_rs_words_sha256", NORM_RS_SHA)
    eq("raw_rs_generator_count", RAW_GENERATORS)
    eq("raw_rs_relator_count", RAW_RELATORS)
    eq("norm_count", NORM_COUNT)
    eq("steps_replayed", TRACE_STEPS)
    eq("final_generator_count", trace_summary["final_generator_count"])
    eq("terminal_claim", "NONE; KBMAG/AutomaticStructure replay still required")
    for field in ("independent_raw_rs_replay", "independent_norm_replay",
                  "independent_tietze_replay", "independent_dense_map_replay"):
        eq(field, True)
    final_status = check.get("status")
    if final_status not in {
            "UNKNOWN_STAGE_LIMIT",
            "UNKNOWN_NO_ONE_OCCURRENCE_ELIMINATION",
            "B4_B_NORMS_CERTIFIED_PENDING_REPLAY",
            "COMPLETE_KERNEL_TRIVIAL",
    }:
        failures.append("checker.status")
    for field in ("final_relators_sha256", "final_norm_words_sha256",
                  "final_norm_empty_count", "all_norms_empty"):
        if field not in check:
            failures.append(f"checker.{field}")
    return failures


def classify(trace: dict[str, Any], check: dict[str, Any], trace_sha: str,
             check_sha: str) -> dict[str, Any]:
    """Return a receipt; every non-ready path is explicit UNKNOWN."""

    summary, failures = _trace_gate(trace)
    failures.extend(_checker_gate(check, trace_sha, summary))
    count = summary["final_generator_count"]
    if failures:
        status = "UNKNOWN_INPUT_OR_REPLAY_FAILURE"
        ready = False
    elif count > STOCK_MAX_GENERATORS:
        status = "UNKNOWN_KBMAG_TOO_MANY_GENERATORS"
        ready = False
    else:
        status = "KBMAG_INPUT_READY_UNDER_STOCK_MAXGEN"
        ready = True

    return {
        "schema": GATE_SCHEMA,
        "status": status,
        "proof_level": "DENSE_INPUT_GATE_ONLY",
        "artifact_upload": True,
        "gate_pass": not failures,
        "kbmag_started": False,
        "stock_kbmag_max_symbols": STOCK_MAX_SYMBOLS,
        "stock_kbmag_max_generators": STOCK_MAX_GENERATORS,
        "final_generator_count": count,
        "symbol_count_if_stock": (2 * count if count > 0 else None),
        "input_ready": ready,
        "trace_receipt_sha256": trace_sha,
        "checker_receipt_sha256": check_sha,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "original_relator_count": RELATOR_INPUT_COUNT,
        "raw_rs_generator_count": RAW_GENERATORS,
        "raw_rs_relator_count": RAW_RELATORS,
        "norm_count": NORM_COUNT,
        "checker_status": check.get("status"),
        "checker_final_norm_empty_count": check.get("final_norm_empty_count"),
        "checker_all_norms_empty": check.get("all_norms_empty"),
        "failures": sorted(set(failures)),
        "terminal_claim": "NONE; KBMAG/AutomaticStructure replay still required",
        "global_survival_status": "UNKNOWN",
    }


def failure_receipt(error_code: str, detail: str) -> dict[str, Any]:
    return {
        "schema": GATE_SCHEMA,
        "status": "UNKNOWN_INPUT_OR_REPLAY_FAILURE",
        "proof_level": "DENSE_INPUT_GATE_ONLY",
        "artifact_upload": True,
        "gate_pass": False,
        "kbmag_started": False,
        "input_ready": False,
        "error_code": error_code,
        "error_detail": detail[:500],
        "failures": [error_code],
        "terminal_claim": "NONE; KBMAG/AutomaticStructure replay still required",
        "global_survival_status": "UNKNOWN",
    }


def _synthetic(count: int) -> tuple[dict[str, Any], dict[str, Any]]:
    """Tiny receipt fixtures for selftest; never uses canonical artifacts."""
    rows = [[1], []]
    trace = {
        "schema": TRACE_SCHEMA,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "normalized_rows_sha256": ROWS_SHA,
        "roof_norm_words_sha256": NORM_SHA,
        "word_artifact_sha256": WORD_ARTIFACT_SHA,
        "rs_relators_sha256": RAW_RS_SHA,
        "norm_rs_words_sha256": NORM_RS_SHA,
        "original_relator_count": RELATOR_INPUT_COUNT,
        "rs_generator_count": RAW_GENERATORS,
        "rs_relator_count": RAW_RELATORS,
        "norm_count": NORM_COUNT,
        "max_steps": TRACE_STEPS,
        "dense_target_max_generators": DENSE_TARGET,
        "proof_level": "ELEMENTARY_TZ_NORM_AND_MAP_REPLAY_REQUIRED",
        "finite_quotient_claim": "NONE_UNLESS_ALL_NORMS_REPLAY_EMPTY",
        "final_generator_count": count,
        "final_active_generators": list(range(1, count + 1)),
        "final_relators": rows,
        "final_norm_words": [[] for _ in range(NORM_COUNT)],
        "final_relators_sha256": digest(canonical_rows(rows)),
        "final_norm_words_sha256": digest([[] for _ in range(NORM_COUNT)]),
        "final_norm_empty_count": NORM_COUNT,
        "all_norms_empty": True,
    }
    trace_sha = "synthetic-trace"
    check = {
        "schema": CHECK_SCHEMA,
        "producer_receipt_sha256": trace_sha,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "normalized_rows_sha256": ROWS_SHA,
        "roof_norm_words_sha256": NORM_SHA,
        "word_artifact_sha256": WORD_ARTIFACT_SHA,
        "raw_rs_relators_sha256": RAW_RS_SHA,
        "norm_rs_words_sha256": NORM_RS_SHA,
        "raw_rs_generator_count": RAW_GENERATORS,
        "raw_rs_relator_count": RAW_RELATORS,
        "norm_count": NORM_COUNT,
        "steps_replayed": TRACE_STEPS,
        "final_generator_count": count,
        "status": "UNKNOWN_STAGE_LIMIT",
        "terminal_claim": "NONE; KBMAG/AutomaticStructure replay still required",
        "independent_raw_rs_replay": True,
        "independent_norm_replay": True,
        "independent_tietze_replay": True,
        "independent_dense_map_replay": True,
        "final_relators_sha256": trace["final_relators_sha256"],
        "final_norm_words_sha256": trace["final_norm_words_sha256"],
        "final_norm_empty_count": NORM_COUNT,
        "all_norms_empty": True,
    }
    return trace, check


def selftest() -> None:
    trace, check = _synthetic(STOCK_MAX_GENERATORS + 1)
    receipt = classify(trace, check, "synthetic-trace", "synthetic-check")
    require(receipt["status"] == "UNKNOWN_KBMAG_TOO_MANY_GENERATORS",
            "127-generator stock-cap selftest")
    trace, check = _synthetic(STOCK_MAX_GENERATORS)
    receipt = classify(trace, check, "synthetic-trace", "synthetic-check")
    require(receipt["status"] == "KBMAG_INPUT_READY_UNDER_STOCK_MAXGEN" and
            receipt["input_ready"] is True, "63-generator readiness selftest")
    check["status"] = "BOGUS"
    receipt = classify(trace, check, "synthetic-trace", "synthetic-check")
    require(receipt["status"] == "UNKNOWN_INPUT_OR_REPLAY_FAILURE" and
            receipt["gate_pass"] is False, "semantic failure selftest")
    print("D972_B4_NORM_TIETZE_KBMAG_GATE_SELFTEST_PASS",
          "stock_symbols=127 stock_generators=63 unknown_127=PASS")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("trace", type=Path, nargs="?")
    parser.add_argument("checker", type=Path, nargs="?")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if args.trace is None or args.checker is None or args.output is None:
        parser.error("trace, checker, and --output are required unless --selftest is used")
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    try:
        trace_raw = args.trace.resolve().read_bytes()
        check_raw = args.checker.resolve().read_bytes()
        trace = json.loads(trace_raw.decode("utf-8"))
        check = json.loads(check_raw.decode("utf-8"))
        require(isinstance(trace, dict), "trace is not an object")
        require(isinstance(check, dict), "checker receipt is not an object")
        result = classify(trace, check,
                          hashlib.sha256(trace_raw).hexdigest(),
                          hashlib.sha256(check_raw).hexdigest())
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, TypeError,
            ValueError, KeyError) as exc:
        # This receipt is intentionally written even when an upstream stage
        # is missing or malformed, so GHA uploads the negative evidence.
        result = failure_receipt("TRACE_OR_CHECKER_UNREADABLE", str(exc))
    output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n",
                      encoding="utf-8")
    print("D972_B4_NORM_TIETZE_KBMAG_GATE",
          f"status={result['status']}",
          f"gate_pass={result.get('gate_pass')}",
          f"output={output}")
    # Semantic UNKNOWN is a successful artifact-producing job.  The receipt
    # checker, not this bridge's process code, decides whether a later stage
    # may proceed.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

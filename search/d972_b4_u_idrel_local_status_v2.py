#!/usr/bin/env python3
"""Normalize the bounded U6/158 IdRel result without making a B4 claim.

The historical GAP driver emits B4_B_DIRECT_LOGGED_TERMINAL when every row
in the fixed U presentation has an F6 logged proof.  That name is too strong:
it says nothing about the PB4 map, the five cofaces, M, or cofinal survival.
This wrapper keeps the historical receipt as an input-only provenance object
and emits a local schema whose only positive status is
LOCAL_972_NORMS_REPLAY_CERTIFIED.  The independent old checker is still run,
but its result is translated before it can leave this process.

This is a runner/postprocessor, not a replacement for the GAP producer.
Production invocation belongs on GHA.  --selftest is entirely synthetic.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "search/certs/d972_b4_p2_magnus_input_v2_20260816.json"
WORDS = ROOT / "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
CHECKER = ROOT / "search/check_d972_b4_u_idrel_direct_logged_v1.py"

LOCAL_SCHEMA = "d972-b4-u-idrel-local/v2"
LOCAL_CERTIFIED = "LOCAL_972_NORMS_REPLAY_CERTIFIED"
GLOBAL_UNKNOWN = "GLOBAL_SURVIVAL_UNKNOWN"
LEGACY_SCHEMA = "d972-b4-u-idrel-direct-logged/v1"
LEGACY_TERMINAL = "B4_B_DIRECT_LOGGED_TERMINAL"

# These pins are deliberately duplicated rather than imported from the
# producer/checker.  A source drift then stops the normalizer.
INPUT_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
WORDS_FILE_SHA = "564a921be8114bde963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
CHECKER_SHA = "df581edb42525d16280e885914ab988b2289b2423dcb1ae2f3a3126d27509e28"


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def gap_returncode(receipt: dict[str, Any]) -> int | None:
    runner = receipt.get("runner")
    if isinstance(runner, dict) and isinstance(runner.get("gap_returncode"), int):
        return runner["gap_returncode"]
    value = receipt.get("gap_returncode")
    return value if isinstance(value, int) else None


def bind_canonical(receipt: dict[str, Any], input_path: Path,
                   words_path: Path) -> dict[str, Any]:
    require(input_path.is_file(), "canonical input is missing")
    require(words_path.is_file(), "word artifact is missing")
    source_sha = file_sha(input_path)
    words_sha = file_sha(words_path)
    require(source_sha == INPUT_SHA, "canonical input SHA drift")
    require(words_sha == WORDS_FILE_SHA, "word artifact file SHA drift")
    require(receipt.get("source_sha256") == source_sha,
            "legacy receipt/source SHA mismatch")
    require(receipt.get("word_artifact_sha256") == words_sha,
            "legacy receipt/word artifact SHA mismatch")
    require(receipt.get("relator_sha256") == RELATOR_SHA,
            "legacy receipt relator digest drift")
    require(receipt.get("roof_word_sha256") == ROOF_SHA,
            "legacy receipt roof digest drift")
    require(receipt.get("target_key_sha256") == TARGET_SHA,
            "legacy receipt target digest drift")
    require(receipt.get("norm_sha256") == NORM_SHA,
            "legacy receipt norm digest drift")
    require(receipt.get("generator_count") == 6 and
            receipt.get("relator_count") == 158 and
            receipt.get("norm_count") == 972 and
            receipt.get("unique_norm_count") == 486,
            "legacy receipt presentation/count drift")
    return {
        "input_sha256": source_sha,
        "word_artifact_file_sha256": words_sha,
        "relator_sha256": RELATOR_SHA,
        "roof_word_sha256": ROOF_SHA,
        "target_key_sha256": TARGET_SHA,
        "norm_sha256": NORM_SHA,
    }


def classify(receipt: dict[str, Any], receipt_sha: str, binding: dict[str, Any],
             checker_path: Path, checker_rc: int | None,
             checker_log: str, checker_source_sha: str,
             checker_timeout: int | None = None) -> dict[str, Any]:
    """Translate one legacy result to the local-only schema."""
    legacy_status = receipt.get("status")
    gap_rc = gap_returncode(receipt)
    complete = (
        receipt.get("schema") == LEGACY_SCHEMA
        and legacy_status == LEGACY_TERMINAL
        and gap_rc == 0
        and checker_rc == 0
    )
    if complete:
        status = LOCAL_CERTIFIED
        proof_level = "LOCAL_FIXED_U_F6_FREE_GROUP_LOG_REPLAY"
        reason = (
            "The independent checker accepted all 486 unique rows and the "
            "972 duplicate map in the fixed six-generator U presentation."
        )
    elif checker_timeout is not None:
        status = "UNKNOWN_LOCAL_CHECKER_TIMEOUT"
        proof_level = "UNKNOWN"
        reason = "Independent checker exceeded its external timeout."
    elif receipt.get("schema") != LEGACY_SCHEMA:
        status = "UNKNOWN_LOCAL_LEGACY_SCHEMA"
        proof_level = "UNKNOWN"
        reason = "The supplied object is not the pinned legacy IdRel receipt."
    elif legacy_status != LEGACY_TERMINAL:
        status = "UNKNOWN_LOCAL_IDREL_INCOMPLETE"
        proof_level = "UNKNOWN"
        reason = "No complete fixed-U all-identity stage was accepted."
    elif gap_rc != 0:
        status = "UNKNOWN_LOCAL_GAP_NONZERO"
        proof_level = "UNKNOWN"
        reason = "A receipt cannot certify a nonzero GAP process."
    else:
        status = "UNKNOWN_LOCAL_CHECKER_REJECTED"
        proof_level = "UNKNOWN"
        reason = "The independent F6 checker did not accept the legacy receipt."

    return {
        "schema": LOCAL_SCHEMA,
        "status": status,
        "global_status": GLOBAL_UNKNOWN,
        "proof_level": proof_level,
        "scope": {
            "fixed_U_only": True,
            "pb4_semantic_map": False,
            "five_coface_binding": False,
            "M_binding": False,
            "kernel_core_isolatedization": False,
            "source_target_full_fiber": False,
            "actual_pentagon_Dtilde": False,
            "global_survival": False,
            "cofinal": False,
            "genuine": False,
            "Ihara": False,
        },
        "canonical_counts": {
            "generators": 6,
            "relators": 158,
            "norms": 972,
            "unique_norms": 486,
        },
        "canonical_binding": binding,
        "legacy_status": legacy_status,
        "legacy_receipt_sha256": receipt_sha,
        "legacy_gap_returncode": gap_rc,
        "independent_checker": {
            "path": str(checker_path),
            "sha256": checker_source_sha,
            "returncode": checker_rc,
            "timeout_seconds": checker_timeout,
            "log_tail": checker_log[-4000:],
        },
        "reason": reason,
        "safe_conclusion": (
            "No B4-B, B4-A, global genuine, cofinal, or Ihara conclusion "
            "is emitted by this lane."
        ),
    }


def normalize(receipt_path: Path, output: Path, input_path: Path,
              words_path: Path, checker_path: Path,
              timeout: int) -> tuple[dict[str, Any], int]:
    receipt_sha = file_sha(receipt_path)
    raw = json.loads(receipt_path.read_text(encoding="utf-8"))
    require(isinstance(raw, dict), "legacy receipt root is not an object")
    require(raw.get("schema") == LEGACY_SCHEMA, "legacy receipt schema drift")
    require(checker_path.is_file(), "independent checker is missing")
    checker_source_sha = file_sha(checker_path)
    require(checker_source_sha == CHECKER_SHA, "independent checker SHA drift")
    binding = bind_canonical(raw, input_path, words_path)
    try:
        run = subprocess.run(
            [sys.executable, str(checker_path), "--receipt", str(receipt_path),
             "--input", str(input_path), "--words", str(words_path)],
            cwd=ROOT, text=True, capture_output=True, encoding="utf-8",
            errors="replace", timeout=timeout,
        )
        checker_rc: int | None = run.returncode
        checker_log = run.stdout + run.stderr
        timeout_value = None
    except subprocess.TimeoutExpired as exc:
        checker_rc = None
        checker_log = str(exc.stdout or "") + str(exc.stderr or "")
        timeout_value = timeout
    result = classify(raw, receipt_sha, binding, checker_path, checker_rc,
                      checker_log, checker_source_sha, timeout_value)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n",
                      encoding="utf-8")
    return result, (0 if result["status"] == LOCAL_CERTIFIED else 2)


def selftest() -> None:
    base = {
        "schema": LEGACY_SCHEMA,
        "status": LEGACY_TERMINAL,
        "runner": {"gap_returncode": 0},
    }
    binding = {
        "input_sha256": INPUT_SHA,
        "word_artifact_file_sha256": WORDS_FILE_SHA,
        "relator_sha256": RELATOR_SHA,
        "roof_word_sha256": ROOF_SHA,
        "target_key_sha256": TARGET_SHA,
        "norm_sha256": NORM_SHA,
    }
    ok = classify(base, "0" * 64, binding, CHECKER, 0, "", CHECKER_SHA)
    require(ok["status"] == LOCAL_CERTIFIED, "terminal-to-local translation failed")
    require(ok["global_status"] == GLOBAL_UNKNOWN, "global status was promoted")
    require("B4_B" not in ok["status"], "legacy terminal leaked to status")
    bad = dict(base)
    bad["status"] = "B4_A_SIDE_CROSSCHECKED"
    reject = classify(bad, "0" * 64, binding, CHECKER, 2, "", CHECKER_SHA)
    require(reject["status"] == "UNKNOWN_LOCAL_IDREL_INCOMPLETE",
            "nonterminal receipt was promoted")
    bad2 = dict(base)
    bad2["runner"] = {"gap_returncode": 1}
    reject2 = classify(bad2, "0" * 64, binding, CHECKER, 0, "", CHECKER_SHA)
    require(reject2["status"] == "UNKNOWN_LOCAL_GAP_NONZERO",
            "nonzero GAP receipt was promoted")
    print(json.dumps({
        "status": "LOCAL_STATUS_SELFTEST_PASS",
        "checks": 5,
        "global_status": GLOBAL_UNKNOWN,
    }, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--input", type=Path, default=INPUT)
    parser.add_argument("--words", type=Path, default=WORDS)
    parser.add_argument("--checker", type=Path, default=CHECKER)
    parser.add_argument("--checker-timeout", type=int, default=120)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if args.receipt is None or args.output is None:
        parser.error("--receipt and --output are required unless --selftest is used")
    if args.checker_timeout <= 0:
        parser.error("--checker-timeout must be positive")
    try:
        result, rc = normalize(args.receipt.resolve(), args.output.resolve(),
                               args.input.resolve(), args.words.resolve(),
                               args.checker.resolve(), args.checker_timeout)
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        result = {
            "schema": LOCAL_SCHEMA,
            "status": "UNKNOWN_LOCAL_SCHEMA_REJECTED",
            "global_status": GLOBAL_UNKNOWN,
            "proof_level": "UNKNOWN",
            "scope": {"fixed_U_only": False, "global_survival": False,
                      "cofinal": False, "genuine": False, "Ihara": False},
            "reason": str(exc),
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n",
                               encoding="utf-8")
        rc = 2
    print(json.dumps({"status": result["status"],
                      "global_status": result["global_status"],
                      "output": str(args.output)}, sort_keys=True))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())

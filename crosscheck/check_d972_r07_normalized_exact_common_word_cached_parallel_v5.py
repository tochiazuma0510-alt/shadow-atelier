#!/usr/bin/env python3
"""Independent checker for the task321 static-blocked boundary.

This checker intentionally imports neither producer.  It authenticates the
source bundle and checks that a receipt stops for the one documented owner
ABI gap.  A digest-only or receipt-only correlation claim is never accepted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-normalized-exact-common-word-cached-parallel/v5"
SELF_SCHEMA = SCHEMA + "/selftest"
PRODUCTION_SCHEMA = SCHEMA + "/production"
FIXTURE_SCHEMA = SCHEMA + "/fixture/v5"
BLOCK_REASON = "BLOCKED:cached-v3-owner-missing-boundary_epoch_history"
PASS_MARKER = "R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_CHECKER_BLOCKED"
TERMINAL_PREFIX = "R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_CHECKER_TERMINAL"
CLAIMS = {
    "common_word": False,
    "separator": False,
    "finite_common_word": False,
    "cofinal_lift": False,
    "fake": False,
    "ihara_witness": False,
}

# The current producer and fixture rows are filled after the two files are
# closed.  They are deliberately not a self-pin for this checker; the GAP
# driver is the external checker pin.
CURRENT_PINS = {
    "v5_producer": (
        "search/d972_r07_normalized_exact_common_word_cached_parallel_v5.py",
        11294,
        "1c0a77388c7de20bd7909bcbdf1d191b9adbaa50b0a838998344d35850d66f09",
    ),
    "v5_fixture": (
        "search/certs/d972_r07_normalized_exact_common_word_cached_parallel_selftest_v2_20260828.json",
        1539,
        "b8270e6078c19a3437efc66a07aa2449eaa6a65178bbd5489eb27b0f05ca5165",
    ),
}
SOURCE_PINS = {
    "cached_v3_producer": (
        "search/d972_r07_normalized_exact_common_word_cached_v3.py",
        193704,
        "f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37",
    ),
    "cached_v3_checker": (
        "crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py",
        154009,
        "dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10",
    ),
    "cached_v3_driver": (
        "search/d972_r07_normalized_exact_common_word_cached_gha_driver_v3.g",
        11548,
        "2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d",
    ),
    "cached_v3_fixture": (
        "search/certs/d972_r07_normalized_exact_common_word_cached_selftest_v3_20260827.json",
        276,
        "c49f434ad3daf1cc661ba45563dbb9557d436f91dca78c8ee0f47ed70332da12",
    ),
    "task303_v5_producer": (
        "search/d972_r07_normalized_exact_common_word_parallel_v5.py",
        39234,
        "19a2970fcf072c25c606d0305fd999c8481353e0be20879de4be2aa26f6fb90c",
    ),
    "task303_v5_checker": (
        "crosscheck/check_d972_r07_normalized_exact_common_word_parallel_v5.py",
        32486,
        "530d67c854017a538fa2185b8bc5c48834a785f5bd6db38452db3551695cf1df",
    ),
    "task303_v5_driver": (
        "search/d972_r07_normalized_exact_common_word_parallel_gha_driver_v5.g",
        7971,
        "0ac1b26d1844fdc16cc2701c536f50fd5415a7ef2479e030ebde96af79af4902",
    ),
    "task303_v5_fixture": (
        "search/certs/d972_r07_normalized_exact_common_word_parallel_selftest_v5_20260828.json",
        1195,
        "4d481ba84e3c452c79f344e66a0eea5322ec8b64c15a81f1a290c22ce18e3fc9",
    ),
    "v254": (
        "sol/proof_r07_frozen_dual_boundary_mapreduce_v254.md",
        6195,
        "e9fc7a69525200e8e1c0e8152652229227877ba923378ade8afa199c4f4ee1a0",
    ),
    "v255": (
        "sol/proof_r07_boundary_adapter_state_and_local_provenance_v255.md",
        8814,
        "06c93c46b48b681e0316d302058b72bc0b76fe9d12888cde3f7e45dc3a93ffa0",
    ),
    "v256": (
        "sol/audit_r07_task192_cumulative_pairs_and_persistent_pool_v256.md",
        4790,
        "f5a0c6e625e5113e4213b62762267fc9a5437cafd9f9751e603b055c549c1251",
    ),
    "task298_driver": (
        "search/d972_r07_normalized_exact_common_word_cached_resume_gha_driver_v2.g",
        19682,
        "169da7aa149d68907abb435f380b9ec2994c2bc285c6a17f13431614a388f5ad",
    ),
    "checkpoint_zip": (
        "ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.zip",
        5001811,
        "f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566",
    ),
    "checkpoint_manifest": (
        "ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.manifest.json",
        1328,
        "6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302",
    ),
}
OWNER_PRESENT_FIELDS = (
    "current_dual",
    "current_dual_sha256",
    "progress.boundary",
    "columns[*].active_dual",
)
OWNER_REQUIRED_FIELDS = (
    "boundary_epoch_history",
    "boundary_epoch_history[*].epoch_identity",
    "boundary_epoch_history[*].descriptor_roster",
    "boundary_epoch_history[*].typed_support_roster",
    "boundary_epoch_history[*].expanded_interval_cover",
    "boundary_epoch_history[*].merged_accumulator",
    "boundary_epoch_history[*].winner_provenance",
    "boundary_epoch_history[*].direct_scalar",
)
MUTATION_NAMES = (
    "missing_boundary_epoch_history",
    "partial_dual_history",
    "forged_epoch_certificate",
    "unbound_checkpoint_sidecar",
    "incomplete_epoch_cover",
    "changed_winner_provenance",
    "changed_direct_scalar",
    "changed_counter_snapshot",
    "terminal_reseal",
    "claim_flip",
    "live_timeout",
    "worker_death",
    "partial_return",
    "cleanup_join",
    "failed_epoch_counter",
)


class CheckError(RuntimeError):
    pass


def insist(condition, message):
    if not condition:
        raise CheckError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def digest_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def digest_obj(value):
    return digest_bytes(canonical(value))


def safe_relative(path_value, prefixes):
    path = Path(path_value)
    insist(not path.is_absolute() and ".." not in path.parts,
           "unsafe relative path")
    insist(any(path.as_posix().startswith(prefix) for prefix in prefixes),
           "path outside registered tree")
    return path


def authenticate_pins():
    rows = dict(SOURCE_PINS)
    rows.update(CURRENT_PINS)
    observed = {}
    for name, (relative, size, expected) in rows.items():
        path = ROOT / relative
        insist(path.is_file(), "missing source:" + relative)
        raw = path.read_bytes()
        insist(size > 0 and len(raw) == size and digest_bytes(raw) == expected,
               "source pin drift:" + relative)
        observed[name] = {"path": relative, "bytes": size,
                          "sha256": expected}
    return observed


def read_fixture(path_value):
    path = safe_relative(path_value, ("search/certs/", "ci/in/"))
    raw = (ROOT / path).read_bytes()
    value = json.loads(raw.decode("ascii"))
    insist(value.get("schema") == FIXTURE_SCHEMA, "fixture schema")
    insist(value.get("production_input") is False, "fixture production input")
    insist(value.get("missing_owner_fields") == list(OWNER_REQUIRED_FIELDS),
           "fixture owner-gap contract")
    insist(value.get("claims") == CLAIMS, "fixture claims")
    return value, raw


def audit_seal(receipt):
    insist(isinstance(receipt, dict), "receipt object")
    claimed = receipt.get("self_digest_sha256")
    body = dict(receipt)
    body.pop("self_digest_sha256", None)
    insist(isinstance(claimed, str) and claimed == digest_obj(body),
           "receipt seal")
    input_claim = receipt.get("input_digest")
    input_body = dict(body)
    input_body.pop("input_digest", None)
    insist(isinstance(input_claim, str) and input_claim == digest_obj(input_body),
           "receipt input digest")


def audit_blocked(receipt, mode, fixture, fixture_raw, source_pins):
    audit_seal(receipt)
    receipt_source_pins = {
        name: source_pins[name] for name in SOURCE_PINS
    }
    expected_schema = SELF_SCHEMA if mode == "SELFTEST" else PRODUCTION_SCHEMA
    expected_keys = {
        "schema", "status", "terminal", "mode", "execution",
        "adapter_status", "parallel_boundary", "single_process",
        "fixture_digest", "fixture_schema", "source_pins", "owner_gap",
        "certificate", "transcript", "checkpoint_state", "counter_snapshot",
        "pid_snapshot", "rss_snapshot", "mutation_controls", "claims",
        "input_digest", "self_digest_sha256",
    }
    insist(set(receipt) == expected_keys, "blocked receipt shape")
    insist(receipt["schema"] == expected_schema and receipt["status"] == "BLOCKED" and
           receipt["terminal"] == BLOCK_REASON and receipt["mode"] == mode and
           receipt["execution"] == "UNEXECUTED" and
           receipt["adapter_status"] == "STATIC_BLOCKED", "blocked status")
    insist(receipt["parallel_boundary"] is False and
           receipt["single_process"] is False and
           receipt["fixture_digest"] == digest_bytes(fixture_raw) and
           receipt["fixture_schema"] == FIXTURE_SCHEMA and
           receipt["source_pins"] == receipt_source_pins and
           receipt["claims"] == CLAIMS, "blocked boundary")
    gap = receipt["owner_gap"]
    insist(isinstance(gap, dict) and gap.get("owner") ==
           "cached-v3 PositiveSearch/BoundaryDescriptorCache" and
           gap.get("missing_field") == "boundary_epoch_history" and
           gap.get("missing_fields") == list(OWNER_REQUIRED_FIELDS) and
           gap.get("present_but_insufficient") == list(OWNER_PRESENT_FIELDS),
           "owner gap")
    insist(gap.get("reason") == (
        "current_dual and per-column active_dual do not bind every "
        "fixed-dual epoch, including no-column or failed epochs, nor their "
        "full descriptor/support roster and result"), "owner gap reason")
    insist(receipt["certificate"] is None and receipt["transcript"] is None and
           receipt["checkpoint_state"] is None and receipt["counter_snapshot"] is None and
           receipt["pid_snapshot"] == [] and receipt["rss_snapshot"] is None,
           "blocked has no unverifiable sidecar")
    controls = receipt["mutation_controls"]
    insist(controls == {"names": list(MUTATION_NAMES), "attempted": 0,
                        "rejected": 0, "execution": "UNEXECUTED"},
           "blocked mutation status")
    insist(fixture.get("mutation_names") == list(MUTATION_NAMES),
           "fixture mutation roster")


def write_fresh(path_value, value):
    path = safe_relative(path_value, ("ci/out/",))
    target = ROOT / path
    insist(not target.exists(), "stale checker output")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(canonical(value) + b"\n")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("SELFTEST", "PRODUCTION"),
                        default="SELFTEST")
    parser.add_argument("--fixture", default=(
        "search/certs/"
        "d972_r07_normalized_exact_common_word_cached_parallel_selftest_v2_20260828.json"))
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    try:
        receipt_path = safe_relative(args.receipt, ("ci/out/",))
        receipt = json.loads((ROOT / receipt_path).read_text(encoding="ascii"))
        fixture, fixture_raw = read_fixture(args.fixture)
        source_pins = authenticate_pins()
        audit_blocked(receipt, args.mode, fixture, fixture_raw, source_pins)
        verdict = {
            "schema": SCHEMA + "/checker-" + args.mode.lower(),
            "status": "BLOCKED",
            "terminal": BLOCK_REASON,
            "producer_digest": digest_obj(receipt),
            "execution": "UNEXECUTED",
            "replay": "NOT_ATTEMPTED_OWNER_HISTORY_MISSING",
            "missing_owner_field": "boundary_epoch_history",
            "claims": dict(CLAIMS),
        }
        verdict["self_digest_sha256"] = digest_obj(verdict)
        if args.output:
            write_fresh(args.output, verdict)
        print(PASS_MARKER, flush=True)
        print(TERMINAL_PREFIX + " terminal=" + BLOCK_REASON, flush=True)
        return 0
    except (CheckError, KeyError, TypeError, ValueError, OSError,
            UnicodeError, json.JSONDecodeError) as error:
        print(TERMINAL_PREFIX,
              "UNKNOWN_INPUT:checker_reject:" + type(error).__name__, flush=True)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

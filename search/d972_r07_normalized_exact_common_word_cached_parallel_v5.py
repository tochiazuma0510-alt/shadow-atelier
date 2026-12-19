#!/usr/bin/env python3
"""Fail-closed v5 boundary-adapter commission.

The authenticated cached-v3 owner does not retain the epoch history required
by task321 Section 6.  Until that owner field is staged, this module emits a
typed STATIC_BLOCKED envelope and never installs a correlation hook, starts a
worker, or asserts a production result.  It is deliberately a stop artifact,
not a receipt-only substitute for the missing replay evidence.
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
TERMINAL_PREFIX = "R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_PRODUCER_TERMINAL"
SELFTEST_MARKER = "R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_SELFTEST_PASS"
CLAIMS = {
    "common_word": False,
    "separator": False,
    "finite_common_word": False,
    "cofinal_lift": False,
    "fake": False,
    "ihara_witness": False,
}

# These are source inputs, not a claim that any of them can supply the
# missing per-epoch owner state.  The driver is the external pin for this
# producer and checker, avoiding a recursive self-hash.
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


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def digest_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def digest_obj(value):
    return digest_bytes(canonical(value))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def safe_relative(path_value, prefixes):
    path = Path(path_value)
    require(not path.is_absolute() and ".." not in path.parts,
            "unsafe relative path")
    require(any(path.as_posix().startswith(prefix) for prefix in prefixes),
            "path outside registered tree")
    return path


def authenticate_source_pins():
    observed = {}
    for name, (relative, size, expected) in SOURCE_PINS.items():
        path = ROOT / relative
        require(path.is_file(), "missing source:" + relative)
        raw = path.read_bytes()
        require(len(raw) == size and digest_bytes(raw) == expected,
                "source pin drift:" + relative)
        observed[name] = {"path": relative, "bytes": size, "sha256": expected}
    return observed


def read_fixture(path_value):
    path = safe_relative(path_value, ("search/certs/", "ci/in/"))
    raw = (ROOT / path).read_bytes()
    value = json.loads(raw.decode("ascii"))
    require(value.get("schema") == FIXTURE_SCHEMA, "fixture schema")
    require(value.get("production_input") is False, "fixture production input")
    require(value.get("missing_owner_fields") == list(OWNER_REQUIRED_FIELDS),
            "fixture owner-gap contract")
    require(value.get("claims") == CLAIMS, "fixture claims")
    return value, raw


def semantic_body(receipt):
    body = dict(receipt)
    body.pop("input_digest", None)
    body.pop("self_digest_sha256", None)
    return body


def seal(receipt):
    receipt.pop("input_digest", None)
    receipt["input_digest"] = digest_obj(semantic_body(receipt))
    receipt.pop("self_digest_sha256", None)
    receipt["self_digest_sha256"] = digest_obj(receipt)
    return receipt


def blocked_receipt(mode, fixture, fixture_raw, source_pins):
    receipt = {
        "schema": SELF_SCHEMA if mode == "SELFTEST" else PRODUCTION_SCHEMA,
        "status": "BLOCKED",
        "terminal": BLOCK_REASON,
        "mode": mode,
        "execution": "UNEXECUTED",
        "adapter_status": "STATIC_BLOCKED",
        "parallel_boundary": False,
        "single_process": False,
        "fixture_digest": digest_bytes(fixture_raw),
        "fixture_schema": fixture.get("schema"),
        "source_pins": source_pins,
        "owner_gap": {
            "owner": "cached-v3 PositiveSearch/BoundaryDescriptorCache",
            "missing_field": "boundary_epoch_history",
            "missing_fields": list(OWNER_REQUIRED_FIELDS),
            "present_but_insufficient": list(OWNER_PRESENT_FIELDS),
            "reason": (
                "current_dual and per-column active_dual do not bind every "
                "fixed-dual epoch, including no-column or failed epochs, "
                "nor their full descriptor/support roster and result"
            ),
        },
        "certificate": None,
        "transcript": None,
        "checkpoint_state": None,
        "counter_snapshot": None,
        "pid_snapshot": [],
        "rss_snapshot": None,
        "mutation_controls": {
            "names": list(MUTATION_NAMES),
            "attempted": 0,
            "rejected": 0,
            "execution": "UNEXECUTED",
        },
        "claims": dict(CLAIMS),
    }
    return seal(receipt)


def write_fresh(path_value, value):
    path = safe_relative(path_value, ("ci/out/",))
    target = ROOT / path
    require(not target.exists(), "stale output")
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
    parser.add_argument("--resume", default="")
    parser.add_argument("--boundary-workers", type=int, default=2)
    parser.add_argument("--seconds", type=int, default=10800)
    parser.add_argument("--boundary-pairs", type=int, default=8000000)
    parser.add_argument("--fibre-scans", type=int, default=80000000)
    parser.add_argument("--candidate-words", type=int, default=2000000)
    parser.add_argument("--retained-columns", type=int, default=250000)
    parser.add_argument("--checkpoint-bytes", type=int, default=4000000000)
    parser.add_argument("--rss-bytes", type=int, default=5700000000)
    parser.add_argument("--oracle-rounds", type=int, default=1)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        require(args.boundary_workers in (2, 3, 4), "worker count")
        fixture, fixture_raw = read_fixture(args.fixture)
        source_pins = authenticate_source_pins()
        result = blocked_receipt(args.mode, fixture, fixture_raw, source_pins)
        write_fresh(args.output, result)
    except Exception as error:
        # A malformed launch is input failure, not evidence for a mathematical
        # terminal.  The driver accepts this line only as a fail-closed stop.
        result = {
            "schema": PRODUCTION_SCHEMA if args.mode == "PRODUCTION" else SELF_SCHEMA,
            "status": "UNKNOWN_INPUT",
            "terminal": "UNKNOWN_INPUT:" + type(error).__name__ + ":" + str(error),
            "execution": "UNEXECUTED",
            "claims": dict(CLAIMS),
        }
        try:
            write_fresh(args.output, result)
        except Exception:
            print(TERMINAL_PREFIX, "UNKNOWN_INPUT:stale_or_invalid_output",
                  flush=True)
            return 2
    print(TERMINAL_PREFIX, result["terminal"], flush=True)
    return 0 if result["status"] == "BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Versioned 35-step canonical norm/Tietze producer.

The v2 producer remains frozen.  This wrapper runs that exact producer with
one additional elementary one-occurrence elimination, then binds the result
to the v2 source digest and the observed 35-step/126-generator ledger.  It is
still only a transport receipt: the independent v2 checker and KBMAG consumer
must run before any mathematical claim.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
BASE_PATH = ROOT / "search" / "d972_b4_norm_tietze_trace_v2.py"
BASE_SHA256 = "5ec4602524ff470e4b62b7625177481c22f087ab058c85a5bd53276967fad67f"
SCHEMA = "d972-b4-norm-tietze-trace/v3"
BASE_SCHEMA = "d972-b4-norm-tietze-trace/v2"
MAX_STEPS = 35
DENSE_LIMIT = 126
EXPECTED_FINAL_RELATORS_SHA256 = (
    "06f46abd21c74c271c20a6e10cff685a22a6a3fd5f770e222b3f6857c0d1c5ca"
)
EXPECTED_FINAL_NORMS_SHA256 = (
    "810873e37e05d73df65294539d45ab352884efcaed28f7b35093897b188b2629"
)


def load_base() -> Any:
    raw = BASE_PATH.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BASE_SHA256:
        raise ValueError("frozen v2 producer SHA drift")
    spec = importlib.util.spec_from_file_location("d972_ntz_v2_base", BASE_PATH)
    if spec is None or spec.loader is None:
        raise ValueError("cannot load frozen v2 producer")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path)
    parser.add_argument("--word-artifact", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    base = load_base()
    if args.selftest:
        if base.main(["--selftest"]) != 0:
            raise AssertionError("frozen v2 producer selftest failed")
        print("D972_NORM_TZ_V3_PRODUCER_SELFTEST_PASS base_sha256=" + BASE_SHA256)
        return 0
    if args.output is None:
        parser.error("--output is required unless --selftest is supplied")
    if args.input is None or args.word_artifact is None:
        parser.error("--input and --word-artifact are required unless --selftest is supplied")
    output = args.output.resolve()
    temporary = output.with_name(output.name + ".v2base.tmp")
    try:
        rc = base.main([
            "--input", str(args.input.resolve()),
            "--word-artifact", str(args.word_artifact.resolve()),
            "--max-steps", str(MAX_STEPS),
            "--output", str(temporary),
        ])
        if rc != 0:
            raise RuntimeError("frozen v2 producer returned nonzero")
        receipt = json.loads(temporary.read_text(encoding="utf-8"))
        if receipt.get("schema") != BASE_SCHEMA:
            raise ValueError("base producer schema drift")
        if receipt.get("max_steps") != MAX_STEPS or len(receipt.get("events", [])) != MAX_STEPS:
            raise ValueError("35-step trace was not completed")
        if receipt.get("final_generator_count") != DENSE_LIMIT:
            raise ValueError("35-step final generator count drift")
        if receipt.get("final_relators_sha256") != EXPECTED_FINAL_RELATORS_SHA256:
            raise ValueError("35-step final relator digest drift")
        if receipt.get("final_norm_words_sha256") != EXPECTED_FINAL_NORMS_SHA256:
            raise ValueError("35-step final norm digest drift")
        receipt["schema"] = SCHEMA
        receipt["trace_base_schema"] = BASE_SCHEMA
        receipt["trace_base_sha256"] = BASE_SHA256
        receipt["max_steps"] = MAX_STEPS
        receipt["dense_target_max_generators"] = DENSE_LIMIT
        receipt["versioned_lane"] = "v3-step35-dense126"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n",
                          encoding="utf-8")
        print(json.dumps({
            "schema": SCHEMA,
            "status": receipt["status"],
            "steps": len(receipt["events"]),
            "final_generators": receipt["final_generator_count"],
            "norm_empty": receipt["final_norm_empty_count"],
            "final_relators_sha256": receipt["final_relators_sha256"],
            "final_norm_words_sha256": receipt["final_norm_words_sha256"],
        }, sort_keys=True))
        return 0
    finally:
        if temporary.exists():
            temporary.unlink()


if __name__ == "__main__":
    raise SystemExit(run(__import__("sys").argv[1:]))

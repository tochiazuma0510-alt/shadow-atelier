#!/usr/bin/env python3
"""Fail-closed v3 repair for the D972 independent calibration gate.

The v2 calibration attempted a Todd--Coxeter computation for
FQ/<q_relators>.  v3 deliberately does not run that computation.  Until an
independent, exact marked-presentation witness is supplied, a pending
calibration remains blocked and cannot unlock the A semidecision.

The campaign workflow is intentionally not modified by this file.  It is a
versioned checker/preflight artifact for a later workflow binding.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
BASE_MANIFEST = ROOT / "search" / "d972_dovetail_manifest_v2.json"
REPAIR_MANIFEST = ROOT / "search" / "d972_dovetail_manifest_v3.json"
WITNESS_SCHEMA = "d972-exact-marked-fp-binding/v1"
DEFERRED_SCHEMA = "d972-independent-calibration-deferred/v3"
DEFERRED_RECEIPT_NAME = "d972-independent-calibration-deferred-v3.json"


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def sha_value(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError("STATE_STOP " + message)


def load_manifest() -> dict[str, Any]:
    try:
        repair = json.loads(REPAIR_MANIFEST.read_text(encoding="utf-8"))
        base = json.loads(BASE_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"STATE_STOP v3 manifest unreadable: {exc}") from exc
    require(repair.get("base_manifest_sha256") == sha_file(BASE_MANIFEST),
            "v3 base manifest digest drift")
    require(repair.get("schema") == "d972-dovetail-orchestration/v3-calibration-repair",
            "v3 manifest schema drift")
    require(repair.get("base_search_input_set_sha256") ==
            base.get("search_input_set_sha256"),
            "v3 search-input binding drift")
    require(repair.get("base_dmtcp_contract_sha256") ==
            base.get("dmtcp_contract", {}).get("contract_sha256"),
            "v3 DMTCP contract binding drift")
    policy = repair.get("calibration_repair")
    require(isinstance(policy, dict) and
            policy.get("exactness_required_before_unlock") is True and
            policy.get("deferred_without_witness") is True and
            policy.get("giant_tc_forbidden") is True,
            "v3 deferred exactness policy drift")
    base["calibration_repair"] = policy
    base["v3_manifest_sha256"] = sha_file(REPAIR_MANIFEST)
    return base


def worker_q_relators(state: dict[str, Any]) -> Any:
    return (
        state.get("receipts", {})
        .get("producer_preflight", {})
        .get("worker", {})
        .get("q_relators")
    )


def validate_q_relators(value: Any) -> list[list[int]]:
    require(isinstance(value, list) and value, "producer q_relators absent")
    result: list[list[int]] = []
    for index, row in enumerate(value):
        require(isinstance(row, list) and row,
                f"producer q_relators[{index}] malformed")
        require(all(isinstance(letter, int) and letter != 0 for letter in row),
                f"producer q_relators[{index}] has zero/noninteger letter")
        result.append(list(row))
    return result


def validate_exact_witness(
    witness: dict[str, Any], q_relators: list[list[int]], manifest: dict[str, Any]
) -> None:
    """Validate the future witness envelope without doing group computation.

    The witness must be produced by an independent GAP lane.  A boolean claim
    without the two inverse maps and the producer-relator digest is rejected.
    """
    require(witness.get("schema") == WITNESS_SCHEMA,
            "exact marked-fp witness schema drift")
    require(witness.get("base_manifest_sha256") ==
            sha_file(BASE_MANIFEST), "exact witness base-manifest binding drift")
    require(witness.get("universe_id") == manifest.get("universe_id"),
            "exact witness universe binding drift")
    require(witness.get("q_relators_sha256") == sha_value(q_relators),
            "exact witness producer q_relators binding drift")
    require(witness.get("q_relator_count") == len(q_relators),
            "exact witness q_relator count drift")
    require(witness.get("bq_order") == 8_817_984 and
            witness.get("generator_count") == 2,
            "exact witness BQ order/generator binding drift")
    require(witness.get("marked_generators") == ["bs1", "bs2"],
            "exact witness marked-generator binding drift")
    require(witness.get("isomorphism_api") ==
            "IsomorphismFpGroupByGenerators(BQ,[bs1,bs2])",
            "exact witness API binding drift")
    require(witness.get("producer_relators_vanish_in_bq") is True and
            witness.get("canonical_fp_relators_vanish_in_producer") is True and
            witness.get("mutual_inverse_on_marked_generators") is True and
            witness.get("marked_bijection") is True,
            "exact witness missing two-way marked presentation proof")
    require(isinstance(witness.get("binding_sha256"), str) and
            len(witness["binding_sha256"]) == 64,
            "exact witness binding digest absent")


def deferred_receipt(
    state: dict[str, Any], manifest: dict[str, Any], *, witness: Path | None
) -> dict[str, Any]:
    q_relators = validate_q_relators(worker_q_relators(state))
    witness_status = "absent"
    witness_sha = None
    if witness is not None:
        require(witness.is_file(), "requested exact witness file absent")
        witness_sha = sha_file(witness)
        witness_body = json.loads(witness.read_text(encoding="utf-8"))
        validate_exact_witness(witness_body, q_relators, manifest)
        witness_status = "validated-envelope-only"
    body: dict[str, Any] = {
        "schema": DEFERRED_SCHEMA,
        "status": "BLOCKED",
        "search_unlock_authority": False,
        "reason": (
            "No exact marked fp-presentation witness is available. The v2 "
            "FQ/<q_relators> Todd-Coxeter calibration is forbidden in v3; "
            "IsomorphismFpGroupByGenerators must first be independently "
            "materialized and bound in both directions."
        ),
        "base_manifest_sha256": sha_file(BASE_MANIFEST),
        "v3_manifest_sha256": sha_file(REPAIR_MANIFEST),
        "q_relators_sha256": sha_value(q_relators),
        "q_relator_count": len(q_relators),
        "witness_status": witness_status,
        "witness_sha256": witness_sha,
        "terminal_A_allowed": False,
        "terminal_B_allowed": False,
        "gap_invocation": "forbidden",
        "producer_state_checkpoint_sha256":
            state.get("hash_chain", {}).get("checkpoint_sha256"),
    }
    body["receipt_sha256"] = sha_value(body)
    return body


def run_preflight(args: argparse.Namespace) -> int:
    require(args.state.is_file(), "state artifact absent")
    manifest = load_manifest()
    state = json.loads(args.state.read_text(encoding="utf-8"))
    require(state.get("status", {}).get("code") == "CALIBRATION_PENDING",
            "v3 preflight is only for CALIBRATION_PENDING")
    receipt = deferred_receipt(state, manifest, witness=args.witness)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / DEFERRED_RECEIPT_NAME
    out.write_text(json.dumps(receipt, ensure_ascii=True, sort_keys=True, indent=2) + "\n",
                   encoding="utf-8", newline="\n")
    print(json.dumps({
        "schema": DEFERRED_SCHEMA,
        "status": "BLOCKED",
        "receipt": out.as_posix(),
        "q_relators_sha256": receipt["q_relators_sha256"],
        "gap_invocation": "forbidden",
        "terminal_A_allowed": False,
    }, sort_keys=True))
    return 3


def self_test() -> int:
    manifest = load_manifest()
    require(manifest["calibration_repair"]["giant_tc_forbidden"] is True,
            "self-test repair policy")
    source = Path(__file__).read_text(encoding="utf-8")
    forbidden_size_call = "Size(" + "Q)"
    forbidden_limit_override = "CosetTableDefaultMax" + "Limit"
    require(forbidden_size_call not in source and
            forbidden_limit_override not in source,
            "self-test v3 source contains a forbidden calibration call")
    require(forbidden_limit_override not in REPAIR_MANIFEST.read_text(encoding="utf-8"),
            "self-test manifest embeds no Todd-Coxeter override")
    print(json.dumps({
        "schema": "d972-dovetail-checker-selftest/v3",
        "status": "PASS",
        "exactness_gate": "DEFERRED_UNTIL_MARKED_FP_WITNESS",
        "giant_todd_coxeter": "FORBIDDEN",
        "terminal_A_without_witness": False,
        "terminal_B": False,
    }, sort_keys=True))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--self-test"]:
        return self_test()
    parser = argparse.ArgumentParser()
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--witness", type=Path)
    known, unknown = parser.parse_known_args(args)
    require(not unknown, "v3 preflight unknown arguments")
    return run_preflight(known)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)

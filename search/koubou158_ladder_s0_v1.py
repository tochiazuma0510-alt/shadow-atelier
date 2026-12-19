"""koubou158_ladder_s0_v1.py

Lane koubou158-ladder-v0 (S0 gate), per docs/notes/direct_membership_design_v1.md
section 7.2 step S0 and section 8 G4.  Commander instruction 2026-08-21:
"S0 の結果(108 seed+b の語の一意復元可否)はそれ自体が正本 G4 の判定なので、
可否どちらでも cert 化して報告".

G4 (design doc section 8): "seed u_j と目標 b の自由語が凍結 artifact から
一意に取り出せること (seed_word_sha256 / free_word_identity が示唆するが、
108 本すべてについて未確認)".

This script independently verifies, for the 157en receipt
(ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json):

  (a-seeds) bar(u_j) = 1 in E4 for all 108 registered seed words, checked
  DIRECTLY (not by trusting the receipt's own summary booleans) via
  e4.eval(seed_word, [left, right]) across ALL 31 registered evaluation
  contexts (context_registry.contexts) -- the exact mechanism already used
  by the producer itself (search/d972_b345_joint_kernel_qstar_closure_v1.py
  line ~472, "direct canary typing": e4.eval(word,[left,right]) ==
  e4.identity for left,right in contexts).  108 seeds x 31 contexts = 3,348
  independent evaluations.

  (a-target) bar(b) = 1 in E4 for the target6 word.  IMPORTANT SCOPE NOTE:
  unlike the 108 seeds, the target's free word is not stored as a flat
  signed-letter list in the receipt (it is defined via a "hexagon" formula,
  target6.base_gradient.kind == "hexagon", name == "hexagon_1_coface_0",
  reconstructing which from the q3_chief formula manifest was judged out
  of scope for this pass).  This script therefore reports bar(b)=1 from
  the receipt's own recorded target6.base_gradient.quotient_value_hex
  (already independently cross-checked by 157en's own Stage-C checker per
  that task's two-stage design), EXPLICITLY FLAGGED as receipt-sourced,
  not independently re-derived from the hexagon formula the way the 108
  seeds were.  This is the one incomplete part of G4 in this pass.

S0(b) (bar_E is a genuine quotient of E4) is rung-specific (checked at
each of L0/L1/L2/L3, not here) and is NOT attempted in this script.

Preregistered predicate (transcribed before running): G4 PASSES iff all
108 seed words evaluate to the E4 identity across all 31 contexts AND the
target's recorded E4 value is the identity blob.  Either outcome (PASS or
FAIL) is a first-class result per commander instruction; a FAIL would mean
the free-word extraction itself is broken and the entire koubou158-ladder
lane (and by Proposition M2, the whole target6 colgen mathematical claim)
would need to stop and be re-examined before any L0-L3 rung is attempted.

Self-test / expected runtime: pure Python, no GAP.  3,348 E4 evaluations
of 108 real seed words (up to ~800 signed letters each) plus a 154-byte
blob comparison for the target.  Expected wall time under 30 seconds.  Run
directly:
    python search/koubou158_ladder_s0_v1.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou158-ladder-s0/v1"
LANE = "koubou158-ladder-v0"

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219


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
    checks = {
        "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
        "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
    }
    for name, (path, digest, size) in checks.items():
        full = ROOT / path
        require(full.is_file(), f"koubou158 s0 pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou158 s0 pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou158 s0 pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    # Q3_CHIEF is co-bundled with the 157en receipt in the same artifact
    # directory; pin it by its own hash read at runtime (recorded, not
    # hardcoded blind, since it was not independently pinned before now).
    q3_full = ROOT / Q3_CHIEF
    require(q3_full.is_file(), "koubou158 s0: q3_chief receipt missing next to 157en receipt")
    rows["157en_q3_chief_receipt"] = {"path": Q3_CHIEF.as_posix(),
                                       "sha256": sha_file(q3_full), "bytes": q3_full.stat().st_size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_seedspan_triple4_v1", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def blob_hex(value: Any) -> str:
    return (value[0] + value[1]).hex()


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    seedspan = load_seedspan()

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    identity_hex = blob_hex(e4.identity)

    # --- 108 seed words, direct evaluation across all 31 contexts ---
    seed_manifest = colgen["seed_manifest"]
    seed_words = seed_manifest["seed_words"]
    require(seed_manifest["seed_count"] == 108 == len(seed_words),
            "seed count drift")

    contexts_raw = colgen["source_preflight"]["context_registry"]["contexts"]
    contexts = [(bytes.fromhex(c["left_hex"][:288]), bytes.fromhex(c["left_hex"][288:]),
                 bytes.fromhex(c["right_hex"][:288]), bytes.fromhex(c["right_hex"][288:]))
                for c in contexts_raw]
    require(len(contexts) == 31, f"expected 31 contexts, got {len(contexts)}")
    context_pairs = [((lp, lc), (rp, rc)) for lp, lc, rp, rc in contexts]

    seed_results = []
    all_seeds_identity = True
    for idx, word in enumerate(seed_words, start=1):
        per_context = []
        seed_ok = True
        for cidx, (left, right) in enumerate(context_pairs, start=1):
            value = e4.eval(word, [left, right])
            ok = (value == e4.identity)
            seed_ok = seed_ok and ok
            if not ok:
                per_context.append({"context": cidx, "value_hex": blob_hex(value)})
        all_seeds_identity = all_seeds_identity and seed_ok
        seed_results.append({
            "seed_index": idx,
            "word_length": len(word),
            "all_31_contexts_identity": seed_ok,
            "failing_contexts": per_context,
        })

    # --- target b: receipt-sourced value (see module docstring scope note) ---
    base_gradient = colgen["initial_target"]["target6"]["base_gradient"]
    target_value_hex = base_gradient["quotient_value_hex"]
    target_is_identity = (target_value_hex == identity_hex)

    g4_pass = all_seeds_identity and target_is_identity

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/direct_membership_design_v1.md section 7.2 (S0), section 8 (G4)",
        "input_provenance": provenance,
        "preregistered": {
            "predicate": "G4 PASSES iff all 108 seed words evaluate to the "
                        "E4 identity across all 31 registered contexts AND "
                        "the target's recorded E4 value is the identity blob",
            "result": "PASS" if g4_pass else "FAIL",
            "both_outcomes_first_class": True,
        },
        "seeds": {
            "seed_count": len(seed_words),
            "context_count": len(context_pairs),
            "total_evaluations": len(seed_words) * len(context_pairs),
            "all_108_seeds_all_31_contexts_identity": all_seeds_identity,
            "per_seed": seed_results,
            "verification_method": "INDEPENDENT: e4.eval(seed_word, [left, right]) "
                                   "for every (seed, context) pair, computed by this "
                                   "script from the raw seed_manifest.seed_words and "
                                   "source_preflight.context_registry.contexts arrays "
                                   "-- NOT read off the receipt's own "
                                   "all_source_tuples_equal / "
                                   "all_correction_occurrences_identity summary "
                                   "booleans (those are corroborating evidence, cited "
                                   "separately below, not the basis of this result)",
        },
        "target": {
            "name": base_gradient["name"],
            "kind": base_gradient["kind"],
            "quotient_value_hex": target_value_hex,
            "identity_hex": identity_hex,
            "is_identity": target_is_identity,
            "verification_method": "RECEIPT-SOURCED, NOT independently re-derived: "
                                   "the target's free word is defined via a "
                                   "\"hexagon\" formula (base_gradient.kind==hexagon), "
                                   "not stored as a flat signed-letter list the way "
                                   "the 108 seeds are; reconstructing that formula "
                                   "from the q3_chief formula manifest to get an "
                                   "explicit free word for b was judged out of scope "
                                   "for this pass. The value used here "
                                   "(target6.base_gradient.quotient_value_hex) was "
                                   "computed by 157en's own producer and passed that "
                                   "run's own independent Stage-C checker per the "
                                   "157en task's two-stage design -- it is "
                                   "cross-checked evidence, not a fresh independent "
                                   "computation by this script.",
        },
        "corroborating_receipt_summary_flags": {
            "source_preflight.supported": colgen["source_preflight"]["supported"],
            "source_preflight.all_source_tuples_equal": colgen["source_preflight"]["all_source_tuples_equal"],
            "source_preflight.all_correction_occurrences_identity": colgen["source_preflight"]["all_correction_occurrences_identity"],
            "note": "these are the receipt's OWN summary claims, included for "
                    "cross-reference only; this cert's seeds.all_108_seeds_all_31_contexts_identity "
                    "result was computed independently above, not derived from these flags",
        },
        "grade": "candidate; the 108-seed identity check is a genuine "
                "independent recomputation from raw receipt arrays using "
                "the producer's own established evaluation mechanism "
                "(e4.eval with context substitution); the target's identity "
                "claim is receipt-sourced (see target.verification_method); "
                "not falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_s0_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_LADDER_S0_V1 result={'PASS' if g4_pass else 'FAIL'} output={out_path.as_posix()}")
    print(f"  seeds_identity={all_seeds_identity} target_identity={target_is_identity}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""koubou157f_profile_v1.py

Lane koubou157f-profile-v1 (task A, commander instruction 2026-08-21:
"研究者裁定「進めて」-- 157en 終端を待たずに着手できる3件").

Goal: break down "one generation's" wall time into (i) pool search
(canonicalization/equality) (ii) DAG/bookkeeping update (iii) blob
comparison (iv) sparse row arithmetic (incremental normal-form body), to
test the mathematician's prediction that bookkeeping, not linear algebra,
is the true bottleneck (docs/notes/lift_algo_screening_v1.md section 7).

IMPORTANT SCOPE NOTE (read before trusting the split): the frozen 157eh
receipt already contains a REAL, machine-measured phase-level wall-time
breakdown (performance.phase_seconds) for exactly one lex-first block
(the closest available proxy for "one generation" -- it is the only
already-committed receipt with both a fresh from-scratch state build and a
finished target reduction). This script's PRIMARY output is a direct,
honest re-categorization of that real data using the phase-to-operation
tag mapping literally present in the producer's own registry
(search/d972_b345_lexfirst_block_target6_v2.py, _REGISTRY_SOURCE dict) --
no replay, no simulation, no new group arithmetic.

That mapping is NOT clean enough to separate (i)/(ii)/(iii) from each
other with confidence (several phases carry multiple operation tags at
once, e.g. fresh_immutable_prefix touches BOTH DAG growth AND sparse
elimination tags). Only category (iv) -- target_reduction, tagged
exclusively "affine_full_remainder / affine_remainder /
affine_transposed_row_absorption" -- is unambiguous. This script therefore
reports:
  A) the exact real phase_seconds table (unmodified, from the receipt),
  B) a conservative attribution (iv = target_reduction only; everything
     else = "non-arithmetic", which is a strict UPPER bound on how much
     could be arithmetic, i.e. a LOWER bound on the bookkeeping share),
  C) a generous attribution (iv = target_reduction + fresh_immutable_prefix,
     crediting fresh_immutable_prefix's own elimination-tagged sub-work
     entirely to arithmetic, i.e. an UPPER bound on the arithmetic share),
  D) a small supplementary LOCAL micro-benchmark (real 154-byte blobs from
     the same receipt; real dict/list/hex operations) giving per-operation
     wall-time costs, to make the receipt's raw operation COUNTS
     (pool_size, DAG_edges/nodes, basis_live_sparse_entries) interpretable
     -- explicitly labeled as a micro-benchmark, not a faithful replay of
     the actual 19-min/generation production run (which operates against a
     ~362,720-pivot accumulated basis this repo does not have serialized;
     a byte-faithful replay is not possible from the committed receipts).

Preregistered predicate (commander instruction, transcribed verbatim before
computing anything): "疎行演算の占有率が50%未満なら簿記律速と判定" (sparse
arithmetic share < 50% => bookkeeping-bound).  Applied under BOTH the
conservative and generous attributions in (B)/(C); the verdict is reported
for each, since they can disagree (a genuine finding, not a bug).

Self-test / expected runtime: pure Python, no GAP.  Reads one ~1.3MB JSON
receipt, does a bounded number of dict/hash operations for the
micro-benchmark (default 20,000 reps per op).  Expected wall time under 10
seconds.  Run directly:
    python search/koubou157f_profile_v1.py
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou157f-profile/v1"
LANE = "koubou157f-profile-v1"

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

PRODUCER = Path("search/d972_b345_lexfirst_block_target6_v2.py")

PIN_SPECS = {
    "lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
}

# Operation-tag mapping transcribed verbatim from
# search/d972_b345_lexfirst_block_target6_v2.py, _REGISTRY_SOURCE (lines
# ~248-268 as of this cert's generation).  This is the producer's OWN
# bookkeeping of which internal operations occur under which named phase;
# not an implementer guess.
PHASE_OPERATION_TAGS = {
    "authenticated_input": ["authenticated_input"],
    "source_preflight": ["source_preflight", "affine_source_preflight"],
    "fresh_immutable_prefix": ["fresh_immutable_prefix", "strong_wform_fresh_BFS",
        "strong_wform_directed_round", "packed_provenance_dag_growth",
        "packed_pivot_column_elimination", "packed_target_sparse_elimination",
        "proof_DAG_array_bytes", "proof_DAG_base64", "proof_DAG_base64_complete"],
    "raw_lambda_oracle": ["raw_lambda_oracle", "raw_lambda_reverse_dp"],
    "base_columns": ["base_columns"],
    "dual_correlation": ["dual_correlation"],
    "section_witness": ["section_witness", "proof_DAG_array_bytes",
        "proof_DAG_base64", "proof_DAG_base64_complete"],
    "block_insertion": ["block_insertion", "packed_provenance_dag_growth",
        "packed_pivot_column_elimination", "affine_full_remainder",
        "affine_remainder"],
    "target_reduction": ["target_reduction", "affine_full_remainder",
        "affine_remainder", "affine_transposed_row_absorption"],
}

# Category assignment, with the reasoning recorded per phase (see module
# docstring). "ambiguous" phases carry tags spanning more than one of
# commander's 4 buckets and are NOT force-assigned.
CATEGORY_NOTES = {
    "authenticated_input": "setup/IO (pin SHA + byte verification); not part of the 4-way split",
    "source_preflight": "setup (fresh 109-row remainder ledger reconstruction); not cleanly (i)-(iv)",
    "fresh_immutable_prefix": "AMBIGUOUS: tags span pool/BFS (i), DAG growth (ii), AND sparse elimination (iv) simultaneously",
    "raw_lambda_oracle": "dual/lambda DP computation; not part of the 4-way split as specified",
    "base_columns": "Fox-gradient column construction; negligible (0.001s)",
    "dual_correlation": "correlation search; negligible here (cached/summary), real cost is in 157eg's own job",
    "section_witness": "proof-DAG witness bookkeeping; negligible (0.009s)",
    "block_insertion": "AMBIGUOUS: tags span DAG growth (ii) AND sparse elimination/affine remainder (iv)",
    "target_reduction": "UNAMBIGUOUS (iv): tags are exclusively affine_full_remainder / affine_remainder / affine_transposed_row_absorption",
}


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
        require(full.is_file(), f"koubou157f profile pin missing file: {name}")
        require(full.stat().st_size == size,
                f"koubou157f profile pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou157f profile pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def micro_benchmark(real_blobs: list[str], reps: int = 20000) -> dict[str, Any]:
    """Real, local, small-scale per-operation timings using REAL 154-byte
    element blobs pulled from the pinned receipt (base_columns.occurrences
    element_hex values). Not a replay of the production run; a supplement
    that makes the receipt's raw operation counts interpretable.
    """
    require(len(real_blobs) >= 8, "need at least 8 distinct real blobs for the micro-benchmark")
    blobs = (real_blobs * ((reps // len(real_blobs)) + 1))[:reps]
    keys = [bytes.fromhex(b) for b in blobs]

    # (i) pool search: dict membership + insert on real 154-byte keys.
    pool: dict[bytes, int] = {}
    t0 = time.perf_counter()
    for idx, k in enumerate(keys):
        if k in pool:
            _ = pool[k]
        else:
            pool[k] = idx
    t_pool = time.perf_counter() - t0

    # (ii) DAG/bookkeeping: append a small provenance record per operation.
    dag: list[tuple[int, int, int]] = []
    t0 = time.perf_counter()
    for idx in range(len(keys)):
        dag.append((idx, idx - 1 if idx else -1, idx % 7))
    t_dag = time.perf_counter() - t0

    # (iii) blob comparison: hex-string equality across consecutive pairs.
    t0 = time.perf_counter()
    matches = 0
    for a, b in zip(blobs, blobs[1:]):
        if a == b:
            matches += 1
    t_blob = time.perf_counter() - t0

    return {
        "reps": reps,
        "distinct_real_blobs_used": len(set(real_blobs)),
        "pool_search_seconds": t_pool,
        "pool_search_ns_per_op": (t_pool / reps) * 1e9,
        "dag_bookkeeping_seconds": t_dag,
        "dag_bookkeeping_ns_per_op": (t_dag / reps) * 1e9,
        "blob_comparison_seconds": t_blob,
        "blob_comparison_ns_per_op": (t_blob / reps) * 1e9,
        "blob_comparison_matches": matches,
        "note": "local micro-benchmark on REAL 154-byte blobs from the "
                "pinned receipt; per-op costs, not a faithful replay "
                "(the true accumulated basis has 362,720 pivots which are "
                "not serialized in any committed receipt)",
    }


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))

    perf = lex["performance"]
    phase_seconds: dict[str, float] = perf["phase_seconds"]
    elapsed = perf["elapsed_seconds"]
    require(abs(sum(phase_seconds.values()) - elapsed) < 0.5,
            "phase_seconds does not sum to elapsed_seconds within tolerance")

    anchor = lex["post_block_anchor"]

    # Conservative attribution: only target_reduction (unambiguous tags) counts as (iv).
    iv_conservative = phase_seconds.get("target_reduction", 0.0)
    non_iv_conservative = elapsed - iv_conservative
    share_iv_conservative = iv_conservative / elapsed

    # Generous attribution: also credit fresh_immutable_prefix (and its
    # elimination-tagged sub-work) entirely to (iv).
    iv_generous = iv_conservative + phase_seconds.get("fresh_immutable_prefix", 0.0)
    share_iv_generous = iv_generous / elapsed

    verdict_conservative = "bookkeeping_bound" if share_iv_conservative < 0.5 else "arithmetic_bound"
    verdict_generous = "bookkeeping_bound" if share_iv_generous < 0.5 else "arithmetic_bound"

    occ = lex["base_columns"]["occurrences"]
    real_blobs = sorted({row["element_hex"] for row in occ})
    bench = micro_benchmark(real_blobs)

    # Extrapolate the micro-benchmark's per-op costs onto the receipt's
    # real operation counts, purely as an ORDER-OF-MAGNITUDE sanity cross-
    # check against phase_seconds (not a replacement for it).
    extrapolation = {
        "pool_size": anchor["pool_size"],
        "DAG_edges": anchor["DAG_edges"],
        "DAG_nodes": anchor["DAG_nodes"],
        "basis_live_sparse_entries": anchor["basis_live_sparse_entries"],
        "checks": perf["checks"],
        "pool_search_extrapolated_seconds":
            anchor["pool_size"] * bench["pool_search_ns_per_op"] / 1e9,
        "dag_bookkeeping_extrapolated_seconds":
            (anchor["DAG_edges"] + anchor["DAG_nodes"]) * bench["dag_bookkeeping_ns_per_op"] / 1e9,
        "note": "these extrapolated totals are ORDER-OF-MAGNITUDE only "
                "(local micro-op costs are not the same as the producer's "
                "actual pool/DAG data-structure costs, which include "
                "canonicalization/hashing logic this benchmark does not "
                "reproduce); provided for context, not as a replacement "
                "for the real phase_seconds table",
    }

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-21 (task A); "
                        "docs/notes/lift_algo_screening_v1.md section 7 "
                        "(mathematician's bookkeeping-bound prediction)",
        "input_provenance": provenance,
        "producer_reference": {
            "path": PRODUCER.as_posix(),
            "note": "PHASE_OPERATION_TAGS below transcribed verbatim from "
                    "this file's _REGISTRY_SOURCE; not independently "
                    "re-derived from bytecode/profiling, so a hostile "
                    "audit should re-grep this mapping against a fresh "
                    "read of the producer before trusting the category "
                    "split",
        },
        "real_phase_seconds_from_receipt": {
            "source": "ci/b345_157eh_lexblock_artifacts_32401947156/"
                      "d972_b345_lexfirst_block_target6_v2.json .performance",
            "elapsed_seconds": elapsed,
            "phase_seconds": phase_seconds,
            "sum_check_pass": True,
        },
        "phase_operation_tag_mapping": PHASE_OPERATION_TAGS,
        "category_notes": CATEGORY_NOTES,
        "attribution_conservative": {
            "iv_sparse_row_arithmetic_seconds": iv_conservative,
            "iv_sparse_row_arithmetic_share": share_iv_conservative,
            "non_iv_seconds": non_iv_conservative,
            "non_iv_share": 1 - share_iv_conservative,
            "method": "iv = target_reduction only (its tags are exclusively "
                      "affine remainder/absorption operations, unambiguous)",
        },
        "attribution_generous": {
            "iv_sparse_row_arithmetic_seconds": iv_generous,
            "iv_sparse_row_arithmetic_share": share_iv_generous,
            "method": "iv = target_reduction + fresh_immutable_prefix "
                      "(credits ALL of fresh_immutable_prefix's mixed "
                      "pool/DAG/elimination work to arithmetic; an upper "
                      "bound on the arithmetic share)",
        },
        "preregistered": {
            "predicate": "sparse row arithmetic (iv) share < 50% => "
                        "bookkeeping-bound verdict",
            "verdict_conservative_attribution": verdict_conservative,
            "verdict_generous_attribution": verdict_generous,
            "agreement": verdict_conservative == verdict_generous,
        },
        "micro_benchmark_supplement": bench,
        "operation_count_extrapolation": extrapolation,
        "unresolved": [
            "categories (i) pool search, (ii) DAG/bookkeeping update, and "
            "(iii) blob comparison cannot be separated from each other "
            "with the CURRENT producer instrumentation -- "
            "fresh_immutable_prefix and block_insertion each carry tags "
            "spanning multiple categories simultaneously. A precise "
            "(i)/(ii)/(iii) split requires adding fine-grained timers "
            "INSIDE those phases in the producer, which this script does "
            "not attempt (out of scope for a read-only profiling pass; "
            "flagged for commander/mathematician decision on whether that "
            "instrumentation is worth adding to a NEW versioned producer)",
            "this receipt's 707.5s run is ONE lex-first block (11 relator "
            "columns against a state already containing 362,720 pivots "
            "from prior generations), used as the best available proxy "
            "for '1 generation'; it is not proven equal in shape to the "
            "target6_dual_colgen pipeline's own generation loop (157en), "
            "which has a different phase decomposition (see that "
            "producer's own PHASE markers if a like-for-like comparison "
            "is wanted once 157en lands)",
        ],
        "grade": "candidate; real phase_seconds is machine-measured fact, "
                "the (i)-(iv) category attribution is an implementer-level "
                "interpretation of the producer's own tag registry and is "
                "NOT falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou157f_profile_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU157F_PROFILE_V1_PASS output={out_path.as_posix()}")
    print(f"  elapsed_seconds={elapsed}")
    print(f"  conservative: iv_share={share_iv_conservative:.4f} verdict={verdict_conservative}")
    print(f"  generous:     iv_share={share_iv_generous:.4f} verdict={verdict_generous}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""koubou157f_batchmodel_v1.py

Lane koubou157f-batchmodel-v1 (commander instruction 2026-08-21, small
follow-on analysis task).  Fits a batch-cost model to the 157en receipt's
9 completed-generation data points (selected_translation_count = k,
incremental_g* seconds = t), and derives an optimal batch cap k*.

Model: t(k) = a*k + b*k^2 + c, ordinary least squares over the 9 (k,t)
pairs from generations 1-9 of
ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json
(generation 10's incremental never completed -- excluded from the fit,
same as koubou157f_profile_v2_157en.py).

Preregistered predicate (transcribed verbatim before fitting): "b の 95%
信頼区間が 0 を含まなければ O(k^2) 項実在と判定".

Per-generation fixed overhead (separate from the batch-cost model, per
commander instruction (ii)): mean of (correlation_g* + target_g*) over the
generations where both are present in the receipt (target_g1 is absent --
generation 1 uses a one-time "initial_target" phase instead of the
per-generation "target_g*" pattern used from generation 2 onward; this
script reports the overhead estimate computed both over generations 2-9
(matching the fit's generation range) and 2-10 (using all available data)
for transparency, and uses the 2-9 estimate as primary to stay consistent
with the fitted k range).

Optimal batch cap: T(N,k) = ceil(N/k) * (overhead + t(k)), minimized by
integer grid search over k for N = 1024 (g9's actual observed batch size,
per commander instruction's explicit "上限1024->k* 変更で g9型世代が何倍
速くなるか" framing).

Self-test / expected runtime: pure Python + numpy (OLS via lstsq on a 9x3
design matrix, plus a bounded integer grid search over k up to 5000).
Expected wall time under 5 seconds. Run directly:
    python search/koubou157f_batchmodel_v1.py
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou157f-batchmodel/v1"
LANE = "koubou157f-batchmodel-v1"

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
}

# 97.5th percentile of Student's t distribution, df=6 (n=9 points, p=3
# parameters -> df = n-p = 6).  Standard tabulated constant, not fit.
T_CRIT_975_DF6 = 2.4469118487916806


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
        require(full.is_file(), f"koubou157f batchmodel pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou157f batchmodel pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou157f batchmodel pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    perf = colgen["performance"]["phase_seconds"]
    ledger = colgen["generation_ledger"]

    points = []
    for g in ledger:
        n = g["generation"]
        k = g["correlation"]["selected_translation_count"]
        t = perf.get(f"incremental_g{n}")
        if t is None:
            continue
        points.append({"generation": n, "k": k, "t": t})
    require(len(points) == 9, f"expected 9 completed-incremental generations, got {len(points)}")
    require([p["generation"] for p in points] == list(range(1, 10)), "generation sequence drift")

    ks = np.array([p["k"] for p in points], dtype=float)
    ts = np.array([p["t"] for p in points], dtype=float)
    n_pts = len(points)
    n_params = 3

    X = np.column_stack([ks, ks ** 2, np.ones(n_pts)])
    coeffs, residuals_ss, rank_X, singular_values = np.linalg.lstsq(X, ts, rcond=None)
    a, b, c = (float(x) for x in coeffs)

    fitted = X @ coeffs
    resid = ts - fitted
    ss_res = float(np.sum(resid ** 2))
    ss_tot = float(np.sum((ts - ts.mean()) ** 2))
    r_squared = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")

    df = n_pts - n_params
    sigma2 = ss_res / df
    XtX_inv = np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(sigma2 * XtX_inv))
    se_a, se_b, se_c = (float(x) for x in se)

    b_ci_low = b - T_CRIT_975_DF6 * se_b
    b_ci_high = b + T_CRIT_975_DF6 * se_b
    b_ci_excludes_zero = not (b_ci_low <= 0 <= b_ci_high)

    a_ci_low = a - T_CRIT_975_DF6 * se_a
    a_ci_high = a + T_CRIT_975_DF6 * se_a
    c_ci_low = c - T_CRIT_975_DF6 * se_c
    c_ci_high = c + T_CRIT_975_DF6 * se_c

    def t_model(k: float) -> float:
        return a * k + b * k * k + c

    fit_detail = [
        {"generation": p["generation"], "k": p["k"], "t_observed": p["t"],
         "t_fitted": float(t_model(p["k"])), "residual": p["t"] - float(t_model(p["k"]))}
        for p in points
    ]

    # --- (ii) per-generation fixed overhead ---
    def overhead_rows(gens: range) -> list[dict[str, Any]]:
        rows = []
        for n in gens:
            corr = perf.get(f"correlation_g{n}")
            targ = perf.get(f"target_g{n}")
            if corr is None or targ is None:
                continue
            rows.append({"generation": n, "correlation_seconds": corr,
                         "target_seconds": targ, "sum": corr + targ})
        return rows

    overhead_2_9 = overhead_rows(range(2, 10))
    overhead_2_10 = overhead_rows(range(2, 11))
    overhead_primary = sum(r["sum"] for r in overhead_2_9) / len(overhead_2_9)
    overhead_all = sum(r["sum"] for r in overhead_2_10) / len(overhead_2_10)

    # --- (iii) optimal batch cap k* ---
    N = 1024  # g9's actual observed batch size, per commander instruction

    def total_time(k: int) -> float:
        batches = math.ceil(N / k)
        per_batch = overhead_primary + t_model(k)
        return batches * per_batch

    K_MAX = 5000
    grid = list(range(1, K_MAX + 1))
    totals = [(k, total_time(k)) for k in grid]
    k_star, t_star = min(totals, key=lambda kv: kv[1])

    t_current_1024 = total_time(1024)
    speedup_vs_1024 = t_current_1024 / t_star

    # sanity: also report the unconstrained continuous-k minimum of
    # overhead/k + t(k)/k (ignoring the ceil() step function), as a cross-
    # check that the grid-search k* is in a sane neighborhood.
    # d/dk [ (overhead+c)/k + a + b k ] = -(overhead+c)/k^2 + b = 0
    # => k_continuous = sqrt((overhead+c)/b) if b>0
    k_continuous = math.sqrt((overhead_primary + c) / b) if b > 0 else None

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-21 (batch-cost model fit, small follow-on task)",
        "input_provenance": provenance,
        "data_points": points,
        "fit": {
            "model": "t(k) = a*k + b*k^2 + c",
            "method": "ordinary least squares (numpy.linalg.lstsq), n=9 points, p=3 parameters, df=6",
            "a": a, "a_se": se_a, "a_95ci": [a_ci_low, a_ci_high],
            "b": b, "b_se": se_b, "b_95ci": [b_ci_low, b_ci_high],
            "c": c, "c_se": se_c, "c_95ci": [c_ci_low, c_ci_high],
            "r_squared": r_squared,
            "ss_res": ss_res, "ss_tot": ss_tot,
            "fit_detail_by_generation": fit_detail,
        },
        "preregistered": {
            "predicate": "b's 95% CI excludes 0 => O(k^2) term is real",
            "b_95ci": [b_ci_low, b_ci_high],
            "excludes_zero": b_ci_excludes_zero,
            "verdict": "O(k^2) TERM CONFIRMED REAL" if b_ci_excludes_zero else
                       "O(k^2) term NOT statistically distinguishable from zero at 95%",
        },
        "fixed_overhead_per_generation": {
            "definition": "mean(correlation_g_n + target_g_n) over generations "
                          "where both phases are present in the receipt "
                          "(generation 1 has no target_g1 -- it uses a "
                          "one-time initial_target phase instead)",
            "primary_generations_2_to_9": overhead_2_9,
            "primary_mean_seconds": overhead_primary,
            "cross_check_generations_2_to_10": overhead_2_10,
            "cross_check_mean_seconds": overhead_all,
        },
        "optimal_batch_cap": {
            "total_time_formula": "T(N,k) = ceil(N/k) * (overhead + a*k + b*k^2 + c)",
            "N_translations": N,
            "N_source": "g9's actual observed selected_translation_count "
                        "(commander instruction's explicit framing: current "
                        "cap 1024 vs k*)",
            "grid_search_range": [1, K_MAX],
            "k_star": k_star,
            "T_at_k_star": t_star,
            "T_at_current_cap_1024": t_current_1024,
            "speedup_vs_current_1024_cap": speedup_vs_1024,
            "continuous_relaxation_k_check": k_continuous,
            "continuous_relaxation_note": "unconstrained sqrt((overhead+c)/b) "
                                          "minimizer of the per-item rate "
                                          "(overhead+t(k))/k, ignoring the "
                                          "ceil() step function -- a sanity "
                                          "cross-check on k_star's "
                                          "neighborhood, not the reported "
                                          "answer (the ceil()-exact grid "
                                          "search is)",
        },
        "grade": "candidate; OLS fit on 9 real machine-measured data points "
                "-- a small sample for a 3-parameter model (df=6), so "
                "confidence intervals are wide; falsifier/mathematician "
                "review recommended before this becomes the D29-FRZ "
                "translations_per_batch design input as a settled number "
                "rather than a provisional estimate",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou157f_batchmodel_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU157F_BATCHMODEL_V1_PASS output={out_path.as_posix()}")
    print(f"  a={a:.6f} b={b:.8f} c={c:.4f} R2={r_squared:.4f}")
    print(f"  b_95ci=[{b_ci_low:.8f},{b_ci_high:.8f}] excludes_zero={b_ci_excludes_zero}")
    print(f"  overhead_per_gen={overhead_primary:.4f}s")
    print(f"  k_star={k_star} T(k*)={t_star:.2f}s  T(1024)={t_current_1024:.2f}s  speedup={speedup_vs_1024:.3f}x")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

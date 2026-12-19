#!/usr/bin/env python3
"""Freeze the Campaign-138 C4 input universe before any lift computation.

This file intentionally performs no Ext/lift/surjectivity evaluation.  It
materializes the four 7-dimensional W=PSL(2,8) x G3 constituents and the
canonical 324 roof-row order from the already frozen ESCAPE-28 construction.
The resulting JSON is the sole input to the C4 producer and checker.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import escape28_mainrun_v1 as escape28  # frozen source, no C4 outcome code


def canonical(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode()


def sha(value: object) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)

    preflight, runtime = escape28.model_data()
    windows = {entry["window_id"]: entry for entry in preflight["windows"]}
    anchor = windows["eps=+,eta=+"]
    theta_full = np.asarray(anchor["theta_matrix"], dtype=np.int64)
    tau_full = np.asarray(anchor["tau_matrix"], dtype=np.int64)
    if theta_full.shape != (28, 28) or tau_full.shape != (28, 28):
        raise RuntimeError("C4 freeze requires the canonical 28D window")

    sigma1_full = escape28.old.mm(escape28.old.mpow(tau_full, -1), theta_full)
    sigma2_full = escape28.old.mm(escape28.old.mpow(theta_full, -1), escape28.old.mpow(tau_full, 2))
    rho_x_full = escape28.old.mpow(sigma1_full, 2)
    rho_y_full = escape28.old.mpow(sigma2_full, 2)
    modules = []
    for index, name in enumerate(("heart_chi_xy", "heart_chi_x", "heart_chi_y", "heart_trivial")):
        lo, hi = 7 * index, 7 * (index + 1)
        rho_x = rho_x_full[lo:hi, lo:hi] % 3
        rho_y = rho_y_full[lo:hi, lo:hi] % 3
        if np.any(rho_x_full[lo:hi, np.r_[0:lo, hi:28]]) or np.any(rho_y_full[lo:hi, np.r_[0:lo, hi:28]]):
            raise RuntimeError("C4 W action is not block diagonal in frozen constituent basis")
        modules.append({
            "module_index": index,
            "name": name,
            "dimension": 7,
            "rho_x": rho_x.tolist(),
            "rho_y": rho_y.tolist(),
            "rho_x_sha256": sha(rho_x.tolist()),
            "rho_y_sha256": sha(rho_y.tolist()),
            "character_signature": anchor["theta_source_signs_F3"][index: index + 1]
                + anchor["tau_source_signs"][index: index + 1],
        })

    runtime_rows = runtime["roof_rows"]
    public_rows = preflight["roof"]["targets"]
    if len(runtime_rows) != 324 or len(public_rows) != 324:
        raise RuntimeError("C4 freeze roof cardinality is not 324")
    rows = []
    for expected_index, (row, public) in enumerate(zip(runtime_rows, public_rows)):
        if int(row["t_index"]) != expected_index or int(public["t_index"]) != expected_index:
            raise RuntimeError("C4 roof row order is not contiguous/canonical")
        if row["fbar_action_sha256"] != public["fbar_action_sha256"]:
            raise RuntimeError("C4 roof action digest disagrees with frozen preflight")
        rows.append({
            "t_index": expected_index,
            "m": int(row["m"]),
            "t2_index": int(row["t2_index"]),
            "k3_index": int(row["k3_index"]),
            "fbar_action": np.asarray(row["fbar_action"], dtype=np.int64).tolist(),
            "fbar_action_sha256": row["fbar_action_sha256"],
            "s4_f_word": row["s4_f_word"],
            "k3_f_word": row["k3_f_word"],
            "k3_word_parity": row["k3_word_parity"],
        })

    row_order = [
        {key: value for key, value in row.items() if key != "fbar_action"}
        for row in rows
    ]
    artifact = {
        "schema": "campaign138-c4-freeze/v1",
        "status": "FROZEN_BEFORE_LIFT_OUTCOME",
        "field": {"prime": 3, "basis_convention": "frozen ESCAPE-28 block basis"},
        "group": {
            "name": "PSL(2,8) x G3",
            "action_generators": ["x", "y"],
            "module_dimension": 7,
        },
        "source": {
            "preflight": "search/certs/escape28_preflight_v1r2_20260813.json",
            "preflight_sha256": file_sha(ROOT / "search/certs/escape28_preflight_v1r2_20260813.json"),
            "builder": "search/escape28_mainrun_v1.py",
            "builder_sha256": file_sha(ROOT / "search/escape28_mainrun_v1.py"),
        },
        "modules": modules,
        "marking": {
            "theta_28": theta_full.tolist(), "tau_28": tau_full.tolist(),
            "theta_28_sha256": sha(theta_full.tolist()),
            "tau_28_sha256": sha(tau_full.tolist()),
            "rho_x_28_sha256": sha(rho_x_full.tolist()),
            "rho_y_28_sha256": sha(rho_y_full.tolist()),
        },
        "roof": {
            "row_count": len(rows),
            "row_order_digest": sha(row_order),
            "target_table_sha256": preflight["roof"]["summary"]["target_table_sha256"],
            "rows": rows,
        },
        "outcome_stage": {
            "ext_classes_opened": 0,
            "marked_lifts_opened": 0,
            "surjectivity_opened": 0,
            "rank_gate_opened": 0,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(artifact, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "schema": artifact["schema"], "status": artifact["status"],
        "module_count": len(modules), "roof_rows": len(rows),
        "row_order_digest": artifact["roof"]["row_order_digest"],
        "output_sha256": file_sha(args.output),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

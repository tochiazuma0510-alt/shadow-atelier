#!/usr/bin/env python3
"""
drophunt_mutant_receipts_v5.py -- item 3.3: run the 4 v3 mutants (MU-2,
MU-3, MU-9, MU-8) through the receipt->checker path, confirming REJECT.

Base receipt: search/certs/drophunt_checker_v3_receipt_cheap3_fib3_row36_20260829.json
(a genuine PASSING, c_in_K=true receipt). Each mutant tampers ONE row's
verdict-chain fields to what the corresponding wrong computation (per
search/certs/drophunt_mutants_v3_20260829.json's GAP-level findings) would
have produced, then the independent checker (search/drophunt_checker_v3.py)
is run against the tampered receipt and must REJECT it (status != PASS).
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

BASE = "search/certs/drophunt_checker_v3_receipt_cheap3_fib3_row36_20260829.json"
OUT_DIR = Path("search/certs/drophunt_mutant_receipts_v5")
CHECKER = "search/drophunt_checker_v3.py"


def load_base():
    with open(BASE, encoding="utf-8") as f:
        return json.load(f)


def run_checker(path):
    proc = subprocess.run([sys.executable, "-B", CHECKER, str(path)], capture_output=True, text=True)
    try:
        return json.loads(proc.stdout)[0]
    except Exception:
        return {"status": "CHECKER_CRASHED", "errors": [proc.stdout, proc.stderr]}


def write(name, receipt):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{name}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2, ensure_ascii=False)
    return path


def find_pass_row(receipt):
    for r in receipt["rows"]:
        if r["verdict"] is True:
            return r
    return None


def mu2_rhs_dropped(base):
    """MU-2 (receipt form): flip a genuinely-passing row's hex311/verdict to
    what would result if the c^m RHS were (wrongly) dropped to Identity --
    i.e. simulate the producer having computed hex311=True when the
    independent checker's own c^m-aware recomputation would say False (or
    vice versa). Since we cannot re-run GAP here, we tamper the producer's
    claimed fields to a state INCONSISTENT with what the checker will
    independently recompute from the raw JX/JY/JC -- the checker must catch
    the resulting HEX311_MISMATCH / VERDICT_RECOMPUTE_MISMATCH."""
    r = copy.deepcopy(base)
    row = find_pass_row(r)
    if row is None:
        return None
    # Flip hex311 from its true recomputable value: since row is a genuine
    # PASS, hex311 is True; claim it is False here but leave verdict True
    # (an internally-inconsistent, MU-2-flavoured corruption: "we computed
    # the wrong RHS and got hex311=False, but still marked verdict=True").
    row["hex311"] = False
    row["stage"] = "hex311_fail"
    # verdict stays True (inconsistent with hex311=False) -- this row is
    # THE row we corrupt; leave verdict as-is to see if checker's own
    # recompute of hex311 (True, since it independently uses c^m correctly)
    # conflicts with the producer's now-False claim.
    return r


def mu3_naive_tau_wrong_hex311(base):
    r = copy.deepcopy(base)
    row = find_pass_row(r)
    if row is None:
        return None
    row["hex311"] = False
    row["onto"] = None
    row["verdict"] = False
    row["stage"] = "hex311_fail"
    return r


def mu9_theta_formula_swap_wrong_hex310(base):
    r = copy.deepcopy(base)
    row = find_pass_row(r)
    if row is None:
        return None
    row["hex310"] = False
    row["hex311"] = None
    row["onto"] = None
    row["verdict"] = False
    row["stage"] = "hex310_fail"
    return r


def mu8_seed_swap(base):
    """Swap in row71's seed_key while keeping row36's rows/window data --
    a receipt claiming to be row71 evaluated on M cap L but carrying rows
    whose reduction actually matches row36's pinned target (a mismatch the
    checker cannot directly re-verify without the OTHER seed's pin, but
    which corrupts the seed_key digest away from what the true word would
    produce)."""
    r = copy.deepcopy(base)
    r["seed_key"]["word"] = [-1, -1, 2, 2, -1, -2, -1, -1, 2, 1, -2, 1, 1, 2]  # row71's word, mislabeled
    r["seed_key"]["seed_name"] = "row36"  # but still claims row36
    r["seed_key"]["digest"] = "0000000000000000000000000000000000000000000000000000000000000000"  # stale/wrong digest
    return r


def main():
    base = load_base()
    mutants = {
        "MU2_receipt_form": mu2_rhs_dropped(base),
        "MU3_receipt_form": mu3_naive_tau_wrong_hex311(base),
        "MU9_receipt_form": mu9_theta_formula_swap_wrong_hex310(base),
        "MU8_receipt_form": mu8_seed_swap(base),
    }
    results = {}
    for name, receipt in mutants.items():
        if receipt is None:
            results[name] = {"status": "SKIPPED_NO_PASS_ROW_FOUND"}
            continue
        path = write(name, receipt)
        verdict = run_checker(path)
        rejected = verdict["status"] != "PASS"
        results[name] = {"status": "REJECTED" if rejected else "NOT_REJECTED_BUG",
                          "checker_status": verdict["status"],
                          "checker_errors": verdict.get("errors", [])[:5]}
    all_rejected = all(r["status"] == "REJECTED" for r in results.values())
    out = {"schema": "drophunt-mutant-receipts-v5/v1", "base_receipt": BASE,
           "all_rejected": all_rejected, "results": results}
    print(json.dumps(out, indent=2))
    with open("search/certs/drophunt_mutant_receipts_v5_20260829.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    return 0 if all_rejected else 1


if __name__ == "__main__":
    sys.exit(main())

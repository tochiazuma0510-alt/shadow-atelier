"""koubou158_L3_bulk162_v1.py

L3 bulk re-verdict over all 162 P5-sweep branches (commander instruction
2026-08-22, task 2, marked highest priority: "V_L3 と im D2bar は枝非依存
-- 変わるのは pi_*nabla_b' だけ"). Reuses search/koubou158_L3_core_v1_1.py
(the mathematician-confirmed, depth-receipted L3 machinery) to build
V + im(D2bar) mod I^4 lambda ONCE (branch-independent: Delta/K/Schreier/V
use only the fixed contexts X0/Y0/Z0, never a per-branch candidate word;
the 11 PB4 relator gradients don't depend on roof/correction either), then
for each of the 162 (roof, correction) branches recomputes ONLY
pi_*(nabla_b') -- the branch's own target6-analog gradient, built from
candidate_word = roof_word + correction_word exactly as the P5 sweep does
(same pin: ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json,
same roof_word()/correction_word() convention as search/koubou158_sweep_v2.py
and search/check_koubou158_sweep_p5_v1.py) -- and tests it against the
SHARED combined echelon (cloned per branch, never mutating the shared base).

j is fixed at 4 (the value that gave S5=NO for the base target6 in
koubou158_L3_radical_v1.py / v1_1 -- "同じ636次元商(j=4)に投げる").

Meaning: a branch verdict of NON-MEMBER here means that branch's L1-only
death (registered-108-seed-family, block[0:9]) UPGRADES to L3-full-legal-
correction-family death -- i.e. part of condition (i) (the 162-branch
死 census) discharges beyond the L1-limited claim boundary. A branch
verdict of MEMBER is recorded honestly too: that branch's death remains
L1-limited only (NOT a contradiction -- L1 and L3 test different, larger
correction families; L1's own registered-108-family membership test is
untouched by this result either way).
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
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402

SCHEMA = "koubou158-L3-bulk162/v1"

Q3_CHIEF = core.Q3_CHIEF
Q3_CHIEF_SHA = core.Q3_CHIEF_SHA
Q3_CHIEF_BYTES = core.Q3_CHIEF_BYTES

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")

X0, Y0, Z0 = core.X0, core.Y0, core.Z0
J_FIXED = 4
N_ROOFS = 6
N_CORRECTIONS = 27
N_BRANCHES = 162


def roof_word(q3: dict, roof_index: int) -> list[int]:
    return q3["canonical_roof_powers"]["rows"][roof_index]["word"]


def correction_word(q3: dict, correction_index: int) -> list[int]:
    return q3["correction_fibre"]["records"][correction_index]["word"]


def main() -> int:
    t_start = time.perf_counter()

    full = ROOT / Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    core.require(full.stat().st_size == Q3_CHIEF_BYTES, "q3_chief byte drift")
    got_sha = core.sha_file(full)
    core.require(got_sha == Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))
    core.require(len(q3["canonical_roof_powers"]["rows"]) == N_ROOFS, "roof row count")
    core.require(len(q3["correction_fibre"]["records"]) == N_CORRECTIONS, "correction record count")

    e4 = core.E4(q3)
    pc = e4.pc

    print(f"[{time.strftime('%H:%M:%S')}] E4 built. Building branch-independent "
          f"V + im(D2bar) at j={J_FIXED} (Delta/K/Schreier/V + 11 relator closures)...", flush=True)

    ech_shared, idx, sp, info = core.build_V_and_D2bar_from_q3(e4, q3, J_FIXED)
    core.require(info["depth_requirement_satisfied"],
                 f"BFS depth requirement (>= j-1={J_FIXED-1}) NOT satisfied for at least one relator: "
                 f"{info['per_relator_closure_receipts']}")

    print(f"[{time.strftime('%H:%M:%S')}] shared base built: |Delta|={info['n_Delta']} "
          f"n_schreier={info['n_schreier_generators']} dim(Lambda/I^{J_FIXED})={info['dim_Lambda_over_Ij']} "
          f"rank_V={info['rank_V']} rank_combined={info['rank_V_plus_D2bar_combined']} "
          f"depth_ok={info['depth_requirement_satisfied']} "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    per_branch = []
    n_non_member = 0
    n_member = 0
    for r in range(N_ROOFS):
        for c in range(N_CORRECTIONS):
            bid = f"r{r}_c{c}"
            rw = roof_word(q3, r)
            cw = correction_word(q3, c)
            candidate_word = core.reduce_word(list(rw) + list(cw))
            c_word = core.substitute2(candidate_word, Y0, Z0)
            b_word = core.substitute2(candidate_word, X0, Z0)
            a_word = core.substitute2(candidate_word, X0, Y0)
            h1_word = core.reduce_word(c_word + core.inv_word(b_word) + a_word)
            nabla_bp_E4 = core.fox_gradient(e4, h1_word)
            nabla_bp_pi = core.project_to_pi(nabla_bp_E4)

            target_proj = core.project_vec_to_Ij(nabla_bp_pi, J_FIXED)
            target_indexed = {idx[k]: co for k, co in target_proj.items() if k in idx}
            tv = sp.vec(target_indexed)

            ech_branch = ech_shared.clone()
            _, pivot = ech_branch.reduce(tv)
            non_member = pivot >= 0

            separator_info = None
            if non_member:
                sep = ech_branch.extract_separator(tv)
                core.require(sep is not None, f"branch {bid}: separator extraction failed unexpectedly")
                support = bin(sep[0] | sep[1]).count("1")
                phi_val = sp.dot(sep, tv)
                separator_info = {"support": support, "phi_nabla_bprime": phi_val}

            if non_member:
                n_non_member += 1
            else:
                n_member += 1
            per_branch.append({
                "branch_id": bid, "roof_index": r, "correction_index": c,
                "non_member_at_L3": non_member,
                "separator": separator_info,
            })

    elapsed = time.perf_counter() - t_start
    non_member_ids = sorted(b["branch_id"] for b in per_branch if b["non_member_at_L3"])
    member_ids = sorted(b["branch_id"] for b in per_branch if not b["non_member_at_L3"])

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22, task 2 (highest priority): "
                       "L3 bulk re-verdict over all 162 P5-sweep branches, reusing "
                       "V+im(D2bar) at j=4 (branch-independent, mathematician-confirmed) "
                       "and recomputing only pi_*(nabla_b') per branch",
        "input_provenance": {
            "q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"), "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES},
            "colgen_receipt_path": str(COLGEN_RECEIPT).replace("\\", "/"),
        },
        "j_fixed": J_FIXED,
        "shared_base_info": info,
        "n_branches_total": len(per_branch),
        "n_non_member_at_L3": n_non_member,
        "n_member_at_L3": n_member,
        "non_member_at_L3_branch_ids": non_member_ids,
        "member_at_L3_branch_ids": member_ids,
        "per_branch": per_branch,
        "meaning_note": (
            "a branch's non_member_at_L3=true UPGRADES that branch's death claim from "
            "L1-only (block[0:9], registered-108-seed-family) to L3-full-legal-correction-"
            "family (this branch's death is now independent of which correction in the "
            "K^(3)-over-approximated legal-correction span is chosen) -- part of condition "
            "(i)'s 162-branch census discharges beyond the L1-limited claim boundary for "
            "such branches. non_member_at_L3=false is recorded honestly and is NOT a "
            "contradiction of that branch's existing L1 death -- L1 and L3 test membership "
            "against different (L3 is larger) correction families."
        ),
        "k3_overapproximation_caveat": "same as koubou158_L3_radical_v1(_1).py: V uses the "
                                       "FULL kernel K, not the true exponent-sum-mod-3-"
                                       "filtered legal-correction span -- non_member_at_L3="
                                       "true is sound (and stronger than needed); "
                                       "non_member_at_L3=false does not by itself prove "
                                       "membership in the TRUE, smaller span",
        "wall_clock_seconds": elapsed,
        "grade": "candidate, single-system producer measurement (reuses "
                "search/koubou158_L3_core_v1_1.py); no independent second-system "
                "cross-check has been run for this bulk162 result yet",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_L3_bulk162_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    core.require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_L3_BULK162_V1 n_non_member={n_non_member}/{len(per_branch)} "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

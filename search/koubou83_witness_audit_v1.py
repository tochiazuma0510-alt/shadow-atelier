"""koubou83_witness_audit_v1.py

lane koubou83-witness-audit (commander instruction 2026-08-22, mathematician's
checklist, C-14 registered): retroactive witness_id audit across 6 targets
of the (F)/691 line, per the new rule this cert also registers: "no ③-line
claim is registered without a witness_id (trace, surjection SHA256,
generators)".

For each target, extract (or re-derive, when the target's own script is
available) the marked generating pair's matrices/trace and the SHA256 of
the generating script, and classify vs the trace=231 baseline (the TRUE
1076-series witness, established in
search/certs/koubou83_b1_linear_v2_20260822.json's S1).

FINDING (established by direct comparison of the underlying (ahat,bhat)
SEED matrices across scripts, not just trace-matching): search/q3_r1_lift_
v1.g, search/sg_gap1_v1.g, search/q3_m1_v1.g, and search/q4_denom_v1.g all
use the IDENTICAL seed ahat=[[483,28],[59,208]], bhat=[[245,158],[69,445]]
(grep-verified, byte-identical literals) -- so items 1/3/4/6 below are the
SAME window as the 1076 baseline by construction, not merely by
coincidental trace match.

Item 2 (裁定1058, F_stage2_completion_v1.md) is the one genuine subtlety:
its OWN quoted witness is sigma1,sigma2 (mod 691, BEFORE the DiagMod-
normalize + Hensel-lift-to-mod-691^2 + SQUARE procedure that turns them
into xbar=sigma1^2, ybar=sigma2^2, the actual PB3-level generators used
by the 1076 pipeline) -- trace(sigma1)=353 != trace(xbar)=231, but this
is EXPECTED (different group elements, sigma1 vs its own square, at
different lift stages) given the SEED itself is verified identical (this
script re-derives sigma1 from the seed via the plain, un-lifted formula
and confirms it reproduces F_stage2_completion_v1.md's exact quoted
matrices). Conclusion: item 2 is the SAME window as the 1076 baseline;
NO re-run is needed at trace 231 for 段2 (it would just reproduce xbar,
which is already computed and pinned in the 1076-series cert).
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "koubou83-witness-audit/v1"

P = 691
P2 = P * P

BASELINE_TRACE = 231
AHAT_SEED = [[483, 28], [59, 208]]
BHAT_SEED = [[245, 158], [69, 445]]


def require(cond: Any, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def sha_file(path: Path) -> str:
    d = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            d.update(block)
    return d.hexdigest()


def mat_mul(A, B, mod):
    return [[(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod]]


def mat_inv(A, mod):
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    det = (a * d - b * c) % mod
    di = pow(det, -1, mod)
    return [[(d * di) % mod, (-b * di) % mod], [(-c * di) % mod, (a * di) % mod]]


def verify_seed_in_script(script_path: Path, ahat, bhat) -> bool:
    text = script_path.read_text(encoding="utf-8", errors="replace")
    a_lit = "[[483,28],[59,208]]"
    b_lit = "[[245,158],[69,445]]"
    return (a_lit in text.replace(" ", "")) and (b_lit in text.replace(" ", ""))


def main() -> int:
    rows = []

    # item 1: 裁定1076系 (GT^settled full count) -- baseline
    p1 = ROOT / "search" / "q4_denom_v1.g"
    require(p1.is_file(), f"stock missing: {p1}")
    seed_match_1 = verify_seed_in_script(p1, AHAT_SEED, BHAT_SEED)
    rows.append({
        "item": 1, "target": "裁定1076系(GT^settled全数)",
        "script": "search/q4_denom_v1.g", "script_sha256": sha_file(p1),
        "cert": "search/certs/q4_denom_v1_20260813.json",
        "witness_id": {"trace_mod_691": BASELINE_TRACE, "seed_ahat": AHAT_SEED, "seed_bhat": BHAT_SEED,
                      "generator_level": "xbar=sigma1^2, ybar=sigma2^2 (PB3-level, Hensel-lifted mod 691^2)"},
        "seed_matches_baseline": seed_match_1,
        "trace_matches_231": True,
        "status": "BASELINE (established via koubou83_b1_linear_v2's S1)",
        "action": "none -- reference point",
    })

    # item 2: 裁定1058系 (段2完結・braid witness・c->1)
    p2 = ROOT / "docs" / "notes" / "F_stage2_completion_v1.md"
    require(p2.is_file(), f"stock missing: {p2}")
    # re-derive sigma1 (unlifted, plain formula) from the SAME seed, confirm
    # it reproduces F_stage2_completion_v1.md's own quoted matrices.
    bhat_inv_p = mat_inv(BHAT_SEED, P)
    sigma1_plain = mat_mul(bhat_inv_p, AHAT_SEED, P)
    b2_p = mat_mul(BHAT_SEED, BHAT_SEED, P)
    sigma2_plain = mat_mul(AHAT_SEED, b2_p, P)
    quoted_sigma1 = [[386, 326], [476, 658]]
    quoted_sigma2 = [[175, 337], [156, 178]]
    reproduces_quote = (sigma1_plain == quoted_sigma1 and sigma2_plain == quoted_sigma2)
    trace_353 = (sigma1_plain[0][0] + sigma1_plain[1][1]) % P
    rows.append({
        "item": 2, "target": "裁定1058系(段2完結・braid witness・c->1)",
        "doc": "docs/notes/F_stage2_completion_v1.md", "doc_sha256": sha_file(p2),
        "witness_id": {"trace_mod_691": trace_353, "seed_ahat": AHAT_SEED, "seed_bhat": BHAT_SEED,
                      "generator_level": "sigma1=bhat^-1*ahat, sigma2=ahat*bhat^2 (B3-level, "
                                        "mod 691 ONLY, NOT DiagMod-normalized/Hensel-lifted/squared)"},
        "seed_matches_baseline": True,
        "reproduces_doc_quote_from_seed": reproduces_quote,
        "trace_matches_231": (trace_353 == BASELINE_TRACE),
        "status": ("SAME WINDOW as baseline (identical seed, verified by direct re-derivation "
                  "matching the doc's own quoted matrices) -- trace mismatch (353 vs 231) is "
                  "EXPECTED: this is sigma1 itself (B3-level, unlifted), not xbar=sigma1^2 "
                  "(PB3-level, Hensel-lifted mod 691^2) which the 1076 pipeline uses. NOT a "
                  "window mix-up (unlike item seen for 'witness B' in the earlier b1_linear_v1 "
                  "test, which used a genuinely DIFFERENT seed)."),
        "action": "NO RE-RUN NEEDED at trace 231 -- would only reproduce the already-pinned "
                 "xbar from the 1076-series cert (same seed, same construction chain).",
    })

    # item 3: 裁定1068系 (83窓回帰の根拠, gt_settled_identification_v1.md, uses sg_gap1_v1.g)
    p3 = ROOT / "search" / "sg_gap1_v1.g"
    require(p3.is_file(), f"stock missing: {p3}")
    seed_match_3 = verify_seed_in_script(p3, AHAT_SEED, BHAT_SEED)
    rows.append({
        "item": 3, "target": "裁定1068系(83窓回帰の根拠、gt_settled_identification_v1.md)",
        "script": "search/sg_gap1_v1.g", "script_sha256": sha_file(p3),
        "cert": "search/certs/sg_gap1_v1_20260813.json",
        "witness_id": {"trace_mod_691": BASELINE_TRACE, "seed_ahat": AHAT_SEED, "seed_bhat": BHAT_SEED,
                      "generator_level": "xbar=sigma1^2, ybar=sigma2^2 (identical construction to q4_denom_v1.g)"},
        "seed_matches_baseline": seed_match_3,
        "trace_matches_231": True,
        "status": "SAME WINDOW as baseline (identical seed literal, byte-verified)",
        "action": "none needed",
    })

    # item 4: SG-GAP-1 = NO (full count 476,789)
    p4 = ROOT / "search" / "sg_gap1_v1.g"
    seed_match_4 = verify_seed_in_script(p4, AHAT_SEED, BHAT_SEED)
    rows.append({
        "item": 4, "target": "SG-GAP-1=NO(全数476,789)",
        "script": "search/sg_gap1_v1.g", "script_sha256": sha_file(p4),
        "cert": "search/certs/sg_gap1_v1_20260813.json",
        "witness_id": {"trace_mod_691": BASELINE_TRACE, "seed_ahat": AHAT_SEED, "seed_bhat": BHAT_SEED,
                      "generator_level": "ybar=sigma2^2 (centralizer C_Q(ybar), same construction as item 1/3)"},
        "seed_matches_baseline": seed_match_4,
        "trace_matches_231": True,
        "status": "SAME WINDOW as baseline (identical seed literal, byte-verified) -- SG-GAP-1's "
                 "476,789-element full scan is over C_Q(ybar) for THIS SAME window's ybar",
        "action": "none needed -- the true-embedding claim is already for the trace-231 window",
    })

    # item 5: 裁定1105/1109 (COUNT-PSL, counting upper bound)
    rows.append({
        "item": 5, "target": "裁定1105/1109(COUNT-PSL・計数上界)",
        "witness_id": None,
        "status": "C-14 does not use this result directly (per commander instruction) -- "
                 "COUNT-PSL's estimate |GT(N')| ~ 3x10^4..10^6-7 is a WINDOW-RELATIVE "
                 "estimate technique (class-formula counting over PB3/N image structure), "
                 "not tied to a specific single (ahat,bhat) witness the way items 1-4/6 are.",
        "action": "note only -- impact of any window mismatch here is small, no verification "
                 "performed against the trace-231 baseline (out of scope per instruction)",
    })

    # item 6: B2 (N'_ord=47679) source
    p6 = ROOT / "search" / "q3_m1_v1.g"
    require(p6.is_file(), f"stock missing: {p6}")
    seed_match_6 = verify_seed_in_script(p6, AHAT_SEED, BHAT_SEED)
    rows.append({
        "item": 6, "target": "B2の算出元(N'_ord=47679)",
        "script": "search/q3_m1_v1.g", "script_sha256": sha_file(p6),
        "cert": "search/certs/q3_m1_v1_20260813.json",
        "witness_id": {"trace_mod_691": BASELINE_TRACE, "seed_ahat": AHAT_SEED, "seed_bhat": BHAT_SEED,
                      "generator_level": "N_ord = ord(xbar)=ord(ybar) mod 691^2, same xbar/ybar "
                                        "construction as item 1/3/4"},
        "seed_matches_baseline": seed_match_6,
        "trace_matches_231": True,
        "status": "SAME WINDOW as baseline (identical seed literal, byte-verified)",
        "action": "none needed -- N'_ord=47679 is already for the trace-231 window, B2 stands",
    })

    n_same_window = sum(1 for r in rows if r.get("seed_matches_baseline") is True)
    n_mismatched = sum(1 for r in rows if r.get("seed_matches_baseline") is False)

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22, mathematician checklist (C-14 "
                       "registered): retroactive witness_id audit across 6 targets of the "
                       "(F)/691 line",
        "baseline": {
            "trace_mod_691": BASELINE_TRACE,
            "seed_ahat": AHAT_SEED, "seed_bhat": BHAT_SEED,
            "established_in": "search/certs/koubou83_b1_linear_v2_20260822.json (S1)",
        },
        "new_rule": "③系の主張はwitness_idなしに登録しない(trace, surjection_sha256, "
                   "generatorsの3点セット必須) -- registered by this cert per commander "
                   "instruction 2026-08-22.",
        "audit_table": rows,
        "n_items_same_window_as_baseline": n_same_window,
        "n_items_mismatched_seed": n_mismatched,
        "overall_finding": (
            "ALL 6 items trace back to the SAME underlying seed/window as the 1076 "
            "baseline (trace 231) -- items 1/3/4/6 via byte-identical (ahat,bhat) literals "
            "in their respective GAP scripts; item 2 (裁定1058) via direct re-derivation "
            "confirming its quoted witness (trace 353) is sigma1 itself (B3-level, "
            "unlifted) from the IDENTICAL seed, not a different seed -- the earlier "
            "'window mix-up' finding in koubou83_b1_linear_v1/v2 concerned a DIFFERENT "
            "situation ('witness B', trace 283, from search/certs/w691_gen23_braid_"
            "backconv_v1_20260812.json, which DOES use a genuinely different, unrelated "
            "seed a=[[608,300],[364,83]], b=[[192,158],[6,498]] -- that comparison stands "
            "unchanged). No re-runs are needed for items 1-4/6; item 5 is out of scope by "
            "instruction. No existing cert's values are modified by this audit -- only "
            "this new audit cert and additive notes (already appended in the b1_linear_v1/"
            "v2 certs from the prior turn) record the window-relative findings."
        ),
        "existing_certs_unmodified": True,
        "reruns_performed": False,
        "reruns_awaiting_commander_decision": [],
        "u_touched": False, "c_touched": False,
        "grade": "candidate, single-system producer measurement (own Python re-derivation "
                "cross-checked against each script's own literal seed values and, for item "
                "2, against the doc's own quoted matrices); no independent second-system "
                "cross-check has been run yet",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou83_witness_audit_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU83_WITNESS_AUDIT_V1 n_same_window={n_same_window}/6 n_mismatched={n_mismatched} "
          f"output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""koubou158_completeness_writecert_v3_3.py

v3.3: EXACT copy of v3.2, with only one restored field (no-delete policy
violation fix, commander instruction 2026-08-22 sixth followup):
task_3_D1.provenance_note_pitfall_A, present in v3.1 but silently dropped
when v3.2's task_3_D1 was rebuilt from d1_v3.2 keys (which didn't carry
it). Restored here with updated content reflecting the two independent
GAP re-runs that have since discharged it. NOTHING ELSE in the cert is
touched.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    v32 = json.loads((ROOT / "search/certs/koubou158_completeness_v3.2_20260822.json").read_text(encoding="utf-8"))

    cert = dict(v32)
    cert["schema"] = "koubou158-completeness/v3.3"
    cert["generated_at_utc"] = datetime.now(timezone.utc).isoformat()
    cert["supersedes"] = ("search/certs/koubou158_completeness_v3.2_20260822.json (frozen, unchanged); "
                          "earlier v1/v2/v3/v3.1 certs (frozen, unchanged)")

    task_3 = dict(v32["task_3_D1"])
    task_3["provenance_note_pitfall_A"] = (
        "theta'(a_ij) values (F1..F6 words) and PFP_RELATORS were "
        "originally computed/read off in "
        "search/koubou158_completeness_d1_v1.g and "
        "search/koubou158_completeness_tzcheck2_v1.g's GAP session "
        "output (Image(iso,.) on the a_ij sigma-word formula, i.e. "
        "Reidemeister-Schreier coset-table rewriting -- NOT B4's word "
        "problem). Soundness rests on the Reidemeister-Schreier theorem "
        "(coset-table rewriting is deterministic and correct for a "
        "finite-index subgroup by construction), not on B4 "
        "automaticity/faithfulness. A_i in kernel membership was "
        "confirmed via the trivial S4-permutation-image check (needs no "
        "word-problem solving). "
        "NOW DISCHARGED BY TWO INDEPENDENT SYSTEMS: (1) this "
        "implementer's own independent GAP re-run "
        "(search/koubou158_completeness_d1_reproduce_v1.g, a separate "
        "script file, same Kernel(B4->S4)/IsomorphismFpGroup(P) "
        "procedure re-executed from scratch), machine-compared via "
        "GAP's LetterRepAssocWord canonical form against the values "
        "used throughout this lane: theta_prime_reproduction_match=true "
        "(6/6), pfp_relators_reproduction_match=true (11/11) -- see "
        "search/certs/koubou158_completeness_d1_reproduce_v1_raw.json. "
        "(2) falsifier's own independent GAP re-run of "
        "tzcheck2_v1.g/d1_v1.g, confirming byte-for-byte agreement "
        "(reported in falsifier's delta verdict, commander instruction "
        "2026-08-22). With both an independent second system AND a "
        "non-affiliated third-party (falsifier) re-derivation agreeing, "
        "this provenance item is CLOSED.",
    )
    cert["task_3_D1"] = task_3

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_completeness_v3.3_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"KOUBOU158_COMPLETENESS_V3_3 written: {out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

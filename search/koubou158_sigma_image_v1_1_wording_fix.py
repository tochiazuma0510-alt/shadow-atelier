#!/usr/bin/env python3
"""koubou158_sigma_image_v1_1_wording_fix.py

Mathematician ruling (2026-08-22, verbatim): the over-approximation in
koubou158_sigma_image_v1's S1-S5 test is invalid on the YES side (only NO
is sound: V_true subseteq V_over means non-membership in V_over implies
non-membership in V_true, but membership in V_over says nothing about
V_true). The relaxation is DOUBLE, not single: (a) 31 contexts collapsed to
3 (xy,xz,yz only), AND (b) group E4 collapsed to the quotient Ebar_B -- an
illegal correction that dies in E4 can still survive projection to Ebar_B,
which is exactly why |Delta| measured so small (18 to 2916, tiny compared
to what a legal-correction subgroup of E4 itself would be). The v1 cert's
language ("失効"/"殺す力"/"DEAD->未決") overclaimed a conclusion the YES
result cannot support and is WITHDRAWN by this file -- the ORIGINAL v1 cert
is frozen and NOT edited in place (no-rename/no-delete policy); this file
is the v1.1 correction, carrying the SAME frozen numeric measurements
(re-read from v1, not recomputed) under corrected language.

No numbers are recomputed here -- this script only re-reads
search/certs/koubou158_sigma_image_v1_<date>.json (checked against its own
SHA at write time by that file's own checked-write, itself unmodified) and
re-labels the verdict fields.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CERT_DIR = REPO_ROOT / "search" / "certs"
V1_PATH = CERT_DIR / "koubou158_sigma_image_v1_20260822.json"


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def main():
    v1_bytes = V1_PATH.read_bytes()
    v1 = json.loads(v1_bytes)
    v1_sha = hashlib.sha256(v1_bytes).hexdigest()

    cert = {
        "schema": "shadow-atelier/koubou158-sigma-image/v1.1",
        "generated_by": "search/koubou158_sigma_image_v1_1_wording_fix.py",
        "generated_at_unix": time.time(),
        "field_status": "PRIMARY as of v1.1 -- supersedes v1's INTERPRETATION only, not its "
                         "measurements (numbers below are re-read verbatim from v1, not "
                         "recomputed).",
        "v1_source": {
            "path": str(V1_PATH.relative_to(REPO_ROOT)).replace("\\", "/"),
            "sha256": v1_sha,
            "status": "FROZEN, unmodified (no-rename/no-delete policy). v1's own numeric "
                      "measurements (|Delta|, dim_V, dim_V_plus_imD2, verdict per block) are "
                      "UNCHANGED and correct; only v1's natural-language INTERPRETATION is "
                      "corrected here.",
        },
        "mathematician_ruling_2026_08_22_verbatim": {
            "soundness_direction": "over-approximation is valid ONLY on the NON-membership (NO) "
                                    "side: V_true subseteq V_over, so NO at V_over (target not in "
                                    "V_over + im D2bar) implies NO at V_true. YES at V_over "
                                    "(target IS in V_over + im D2bar) implies NOTHING about "
                                    "V_true -- V_true could still exclude the target.",
            "relaxations_are_double_not_single": (
                "(1) contexts_31_to_3: Delta was built from only 3 of the 31 registered "
                "contexts (xy, xz, yz), not all 31. "
                "(2) group_E4_to_barE: Delta lives in Ebar_B (the L1-level quotient), not in E4 "
                "itself -- a correction word that is genuinely ILLEGAL in E4 can still survive "
                "the projection to Ebar_B and appear as a legitimate element of Delta. The "
                "measured |Delta| being tiny (18 to 2916, versus what a true legal-correction "
                "subgroup of E4 would need to be) is a direct symptom of this second relaxation."
            ),
        },
        "corrected_fields": {
            "over_approximated_seed_space": True,
            "relaxations": ["contexts_31_to_3", "group_E4_to_barE"],
            "membership_at_over_approximation_is_inconclusive": True,
            "membership_at_over_approximation_is_inconclusive_note": (
                "YES at V_over does NOT imply YES at V_true; this construction is sound ONLY "
                "for reporting NON-membership."
            ),
            "C11_unaffected": True,
            "branch_verdict_unchanged": "DEAD",
        },
        "verdict": "RESCUE_INCONCLUSIVE_OVERAPPROX",
        "per_block_measurements_reread_from_v1": {},
    }

    for start_str, block in v1["blocks"].items():
        cert["per_block_measurements_reread_from_v1"][start_str] = {
            "start": block["start"], "size_Ebar": block["size_Ebar"],
            "n_Delta": block["n_Delta"], "n_schreier_generators": block["n_schreier_generators"],
            "dim_V": block["dim_V"], "dim_V_plus_imD2": block["dim_V_plus_imD2"],
            "raw_v1_predicate (pi_*nabla_b in V_over+imD2bar)": block["MEMBER (pi_*nabla_b in V+imD2bar)"],
            "verdict_this_block": "RESCUE_INCONCLUSIVE_OVERAPPROX",
        }

    cert["withdrawn_v1_language"] = [
        "失効 (expired/lapsed-power framing)",
        "殺す力 (kill-power framing)",
        "DEAD->未決 (DEAD-to-undecided framing)",
    ]
    cert["claim_boundary_same_line_as_verdict"] = (
        "RESCUE_INCONCLUSIVE_OVERAPPROX: all 4 NM blocks measured pi_*(nabla_b) in "
        "V_over+im(D2bar_B) (YES) under a DOUBLY-relaxed construction (31->3 contexts AND "
        "E4->Ebar_B group collapse). Per the mathematician's soundness ruling, a YES result "
        "here proves NOTHING -- it is neither a rescue nor a further death, only "
        "INCONCLUSIVE. branch_verdict_unchanged=DEAD, C11_unaffected=true. See R1 "
        "(search/certs/koubou158_sigma_image_r1_v1_*.json) for the context-31 tightening that "
        "removes relaxation (1)."
    )

    out_path = CERT_DIR / f"koubou158_sigma_image_v1_1_{time.strftime('%Y%m%d')}.json"
    text = json.dumps(cert, indent=2, sort_keys=False) + "\n"
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"wrote {out_path}")
    print(f"v1 (frozen, unmodified) sha256: {v1_sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

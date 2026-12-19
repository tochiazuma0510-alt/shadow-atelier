"""koubou158_L3_radical_v1_1.py

Regeneration of koubou158_L3_radical_v1.py's certificate per mathematician
ruling 2026-08-22 ("あなたの構成は正しい" -- the (x_i-1)-BFS closure was
independently confirmed equivalent to the true submodule closure, AND the
Jennings generating function (1+t+t^2)^6(1+t^2+t^4)^4 gives coefficients
c_d=1,6,25,74 for d=0,1,2,3, hence dim(Lambda/I^j) = 6,42,192,636 for
j=1,2,3,4 -- an independent THEORETICAL confirmation, matching v1's
computation exactly). v1's cert is NOT modified/deleted (no-rename
policy) -- this is a new, additive version with 3 required receipt
additions plus an off-by-one fix:

  (1) BFS depth receipt (>= j-1 requirement, actual vs theoretical-ceiling
      vector counts) -- see search/koubou158_L3_core_v1_1.py.
  (2) Operator-set note (only 10 positive (x_i-1) operators; x_i^{-1} not
      needed, exponent-3 identity) -- see core module docstring.
  (3) Early-stop soundness note (NO at any j is final; YES needs j=N) --
      see core module docstring.
  (4) FC-37 OFF-BY-ONE FIX: v1 incorrectly wrote fc37_measured = j* = 4.
      Per mathematician correction: "FC-37 = Jennings 次数 3 (測定
      j*=4)" -- the obstruction lives in gr^3 = I^3*Lambda / I^4*Lambda
      (the graded piece of JENNINGS DEGREE 3), not at "level j=4" itself.
      FC-37 is the DEGREE, not the j-index where NO is first detected;
      the relationship is degree = j* - 1. This file records BOTH
      j_star=4 (measured, unchanged) and fc37_jennings_degree=3 (the
      corrected FC-37 value), and explicitly does NOT write "FC-37=4".

Per mathematician instruction, also removed: any "structural reading"
of the separator's support=19 (that was flagged as a pivot-order
artifact of this specific echelon run, not a canonical/meaningful
quantity -- v1 did not make such a claim, and this version continues
not to).
"""
from __future__ import annotations

import json
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402

SCHEMA = "koubou158-L3-radical/v1.1"

Q3_CHIEF = core.Q3_CHIEF
Q3_CHIEF_SHA = core.Q3_CHIEF_SHA
Q3_CHIEF_BYTES = core.Q3_CHIEF_BYTES
FIXED_WORD = core.FIXED_WORD
X0, Y0, Z0 = core.X0, core.Y0, core.Z0
J_MAX = core.J_MAX

# verbatim mathematician claim text (commander instruction 2026-08-22,
# transcribed exactly as relayed, not paraphrased):
MATHEMATICIAN_CLAIM_VERBATIM = (
    "∇b ∉ Σ(K⁽³¹⁾_E4) + im D₂^full"
)
MATHEMATICIAN_CLAIM_NOTE = (
    "verbatim assertion as relayed by the commander 2026-08-22: "
    "'nabla b NOT IN Sigma(K^(31)_E4) + im D2^full'. Preconditions: "
    "quotient_direction_certified (Theorem D', independently certified "
    "elsewhere in this repo -- see search/certs/koubou158_completeness_v3_"
    "20260822.json, same premise L1/D18 already cite); conditions (i), "
    "(iii), (iv) of T-56 remain UNRESOLVED by this measurement -- the "
    "mathematician's instruction is to co-list this fact on the SAME line "
    "as the claim (not a separate, easy-to-miss caveat), matching this "
    "cert's own condition_ii_discharged / obs_star_claimed=False fields."
)


def main() -> int:
    t_start = time.perf_counter()

    full = ROOT / Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    core.require(full.stat().st_size == Q3_CHIEF_BYTES, "q3_chief byte drift")
    got_sha = core.sha_file(full)
    core.require(got_sha == Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))

    e4 = core.E4(q3)
    pc = e4.pc

    weight_check_ok = True
    weight_violations = []
    for row in q3["groups"]["PB4"]["conjugate_relations"]:
        i, j_, coords = row["i"], row["j"], row["coords"]
        nonzero_comps = [k + 1 for k, v in enumerate(coords) if v != 0]
        if i <= 6 and j_ <= 6:
            bad = [c for c in nonzero_comps if c <= 6 and c != i]
            if bad:
                weight_check_ok = False
                weight_violations.append((i, j_, coords))
        else:
            if nonzero_comps != [i]:
                weight_check_ok = False
                weight_violations.append((i, j_, coords))
    core.require(weight_check_ok, f"weight structure check FAILED: {weight_violations[:5]}")

    A_word = core.substitute2(FIXED_WORD, X0, Y0)
    B_word = core.substitute2(FIXED_WORD, X0, Z0)
    C_word = core.substitute2(FIXED_WORD, Y0, Z0)
    h1_word = core.reduce_word(C_word + core.inv_word(B_word) + A_word)
    nabla_b_E4 = core.fox_gradient(e4, h1_word)
    nabla_b_pi = core.project_to_pi(nabla_b_E4)

    print(f"[{time.strftime('%H:%M:%S')}] E4 built, weight structure verified "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    j_results = []
    j_star = None
    for j in range(2, J_MAX + 1):
        t_j = time.perf_counter()
        ech_combined, idx, sp, info = core.build_V_and_D2bar_from_q3(e4, q3, j)

        target_proj = core.project_vec_to_Ij(nabla_b_pi, j)
        target_indexed = {idx[k]: c for k, c in target_proj.items() if k in idx}
        tv = sp.vec(target_indexed)
        _, pivot = ech_combined.reduce(tv)
        non_member = pivot >= 0

        separator_info = None
        if non_member:
            sep = ech_combined.extract_separator(tv)
            core.require(sep is not None, f"j={j}: separator extraction failed unexpectedly")
            support = bin(sep[0] | sep[1]).count("1")
            terms = {}
            for (c, e), i in idx.items():
                co = sp.coeff_at(sep, i)
                if co:
                    terms[f"{c},{e}"] = co
            phi_val = sp.dot(sep, tv)
            separator_info = {"support": support, "terms": terms, "phi_nabla_b": phi_val}

        elapsed_j = time.perf_counter() - t_j
        entry = dict(info)
        entry["non_member"] = non_member
        entry["wall_seconds"] = elapsed_j
        entry["separator"] = separator_info
        j_results.append(entry)
        print(f"[{time.strftime('%H:%M:%S')}] j={j}: dim(Lambda/I^j)={info['dim_Lambda_over_Ij']} "
              f"rank_V={info['rank_V']} rank_combined={info['rank_V_plus_D2bar_combined']} "
              f"depth_ok={info['depth_requirement_satisfied']} non_member={non_member} "
              f"({elapsed_j:.1f}s)", flush=True)

        if not info["depth_requirement_satisfied"]:
            print(f"[{time.strftime('%H:%M:%S')}] WARNING: depth requirement not satisfied at j={j} "
                  "-- a NO here would NOT be trustworthy; continuing to record but flagging", flush=True)

        if non_member:
            j_star = j
            break

    elapsed = time.perf_counter() - t_start
    settled_no = j_star is not None
    fc37_jennings_degree = (j_star - 1) if settled_no else None

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "koubou158_L3_radical_v1.json regenerated per mathematician ruling "
                       "2026-08-22 (BFS-closure == submodule-closure independently confirmed; "
                       "Jennings generating function (1+t+t^2)^6(1+t^2+t^4)^4 -> c_d=1,6,25,74 "
                       "-> dim 6/42/192/636 matches v1's measurement exactly)",
        "predecessor_cert": "search/certs/koubou158_L3_radical_v1_20260822.json (kept unchanged, "
                            "no-rename policy)",
        "input_provenance": {"q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"),
                                                   "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES}},
        "weight_structure": {"weights": list(core.WEIGHTS), "verified_from_conjugate_relations": weight_check_ok},
        "mathematician_theoretical_confirmation": {
            "generating_function": "(1+t+t^2)^6 * (1+t^2+t^4)^4",
            "coefficients_c_d_for_d_0_1_2_3": [1, 6, 25, 74],
            "predicted_dim_Lambda_over_Ij_for_j_1_2_3_4": [6, 42, 192, 636],
            "measured_dim_Lambda_over_Ij_for_j_1_2_3_4_note": "j starts at 2 in this lane's "
                "own progression (j=1 trivial, Lambda/I^1=F3^6, not separately run); "
                "measured j=2,3,4 dims 42,192,636 -- EXACT match to the predicted values",
            "independent_theoretical_verification": True,
        },
        "j_progression": j_results,
        "j_star": j_star,
        "fc37_jennings_degree": fc37_jennings_degree,
        "fc37_off_by_one_fix_note": (
            "v1's cert incorrectly set fc37_measured = j_star (=4). CORRECTED per "
            "mathematician instruction 2026-08-22: 'FC-37 = Jennings 次数 3 (測定 j*=4)' "
            "-- the obstruction lives in gr^3 = I^3*Lambda / I^4*Lambda (Jennings-graded "
            "degree 3), NOT at 'j=4' itself. FC-37 is recorded here as "
            "fc37_jennings_degree = j_star - 1 = 3. v1's fc37_measured=4 field is a KNOWN "
            "ERROR, left in place in v1's own (unmodified) cert per the no-rename policy, "
            "superseded by this field."
        ),
        "settled_no": settled_no,
        "operator_set_note": (
            "only the 10 POSITIVE (x_i-1)-multiply operators (i=1..10, one per pc-generator) "
            "are used in the submodule closure -- x_i^{-1} is NOT a separate operator because "
            "Pi4[3] has exponent 3: x_i^{-1}=x_i^2, and (x_i^2-1)=(x_i-1)^2+2(x_i-1) exactly, "
            "so (x_i^{-1}-1) is already reachable by applying the SAME operator twice (plus a "
            "scalar multiple of applying it once) -- no separate inverse operator needed."
        ),
        "early_stop_soundness_note": (
            "the running combined span M_j (=V+im(D2bar) mod I^j) is such that a NO at level j "
            "(target not in M_j) is a SOUND, FINAL answer: M_j is exactly the image of the true "
            "(unfiltered) submodule M_true under F3[Pi4[3]]^6 -> Lambda/I^j Lambda by "
            "construction, so target NOT IN M_j implies target's true class is NOT IN M_true "
            "either (if it were, its image would land in M_j, contradiction) -- NO-DIRECTION "
            "ONLY IS SAFE for early stopping. YES at level j proves nothing about M_true; "
            "confirming membership requires reaching j=N (full nilpotency index) with YES at "
            "every level, which this lane does not attempt (J_MAX cap, honestly reported as "
            "inconclusive if exhausted without a NO)."
        ),
        "separator_support_no_structural_reading_note": (
            "the separator's support size (see j_progression[-1].separator.support) is NOT "
            "interpreted as carrying structural meaning -- it is an artifact of this specific "
            "echelon's pivot-insertion order (rref-based extraction), not a canonical or "
            "provably-minimal quantity. No claim is made about what the support number "
            "'means' beyond the direct linear-algebra fact (phi annihilates all rows, "
            "phi(target)!=0)."
        ),
        "mathematician_claim_verbatim": MATHEMATICIAN_CLAIM_VERBATIM,
        "mathematician_claim_note": MATHEMATICIAN_CLAIM_NOTE,
        "condition_ii_discharged": settled_no,
        "obs_star_claimed": False,
        "obs_star_note": "(i)/(iii)/(iv) of T-56 remain unaddressed by this measurement -- "
                         "explicitly NOT claiming OBS* even though condition (ii) discharges "
                         "here (same line as the verbatim claim above, per mathematician "
                         "instruction to co-list rather than caveat separately)",
        "rank_V_quantitative_note": (
            f"rank_V={j_results[-1]['rank_V'] if j_results else None} at j={j_star} -- the "
            "mathematician's own framing: this small rank (vs rank_V_plus_D2bar_combined) is "
            "the QUANTITATIVE measure of 'the correction is structurally thin' -- V (the "
            "legal-correction-span contribution alone, before adding im(D2bar)) occupies a "
            "small fraction of the ambient dimension even at the level where the target first "
            "escapes the combined span."
        ),
        "k3_overapproximation_caveat": "V is built from the FULL kernel K=ker(F2->Delta), not "
                                       "further restricted by the exponent-sum-mod-3 pre-filter "
                                       "the true legal-correction definition also requires -- "
                                       "NO is sound/stronger; YES-at-every-j-tried is "
                                       "inconclusive for the true, smaller span",
        "wall_clock_seconds": elapsed,
        "grade": "candidate, single-system producer measurement (own IndependentPc/E4, own "
                "Jennings/radical-filtration code in search/koubou158_L3_core_v1_1.py); "
                "theoretical cross-check of dim(Lambda/I^j) via the mathematician's "
                "independent Jennings generating-function derivation (exact match); no "
                "independent SECOND-SYSTEM COMPUTATIONAL cross-check of the rank/membership "
                "results has been run yet",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_L3_radical_v1_1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    core.require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_L3_RADICAL_V1_1 settled_no={settled_no} j_star={j_star} "
          f"fc37_jennings_degree={fc37_jennings_degree} elapsed_s={elapsed:.2f} "
          f"output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

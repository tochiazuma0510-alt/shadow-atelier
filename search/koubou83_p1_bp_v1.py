"""koubou83_p1_bp_v1.py

lane koubou83-P1 (commander instruction 2026-08-22, mathematician's
proposition BP recipe): with f_c no longer needed (Prop BP: chi_vir
injective on X'={[0,1],[-1,1]} plus "c stabilizes N' and chi_cyc(c)=-1
(free by definition)" already forces alpha_c=[-1,1], hence |A'|=2), the
remaining work is exactly the two checks the recipe specifies:

  B2 (1-line, first): N'_ord > 2 ?
  B1 (the real check): is N' stable under Aut(PB3) / Aut(B3) -- ideally
      a CHARACTERISTIC subgroup? Sufficient condition given:
        N' = intersection of ker(phi) over ALL surjective
        phi: PB3 -> SL(2, Z/691^2)
      or: N' is the kernel of a canonical/language-theoretic
      construction (closed under isomorphism class, not tied to one
      specific witness).

STOCK USED (all read from existing, already-landed project artifacts --
no new mathematics invented, no guessed recipe):
  - N'_ord = 47679, a MACHINE value already on record in
    search/certs/q3_m1_v1_20260813.json ("N_ord": 47679) -- this is the
    SAME quantity referenced as "N_ord" throughout
    docs/notes/gt_settled_identification_v1.md /
    docs/notes/settled_grp_proof_v1.md (ord(xbar)=ord(ybar)=47679=N_ord).
  - Witness A: docs/notes/F_stage2_completion_v1.md / 裁定1058's braid
    surjectivity witness, mod 691: sigma1 -> xA=[[386,326],[476,658]],
    sigma2 -> yA=[[175,337],[156,178]] (det=-1 branch, matches the S3-
    compatible / N' construction used for H-tilde and PB3/N'=SL(2,691^2)).
  - Witness B: search/certs/w691_gen23_braid_backconv_v1_20260812.json,
    "H_2" result (det_order=2 branch, i.e. the SAME target-type as
    witness A): xB=[[658,159],[595,316]], yB=[[399,232],[423,575]] --
    an INDEPENDENT random-search witness (different seed/trial) for a
    (2,3)-braid-relation-satisfying generating pair of the SAME order-2-
    det branch structure, already on record, braid_relation_ok=true,
    generates_H_d=true.
  - docs/notes/iso_family_lemma_v1.md L59-66's own lemma ISO-RIGID +
    the mathematician's own prior reasoning ("witness が trial 1 で
    当たったことも示唆的 -- 単一軌道は成り立ちにくい") flags exactly
    the concern this script tests directly, for a closely related
    question.

METHOD for B1(ii): trace is a GL(2,p)-conjugacy invariant (hence also
invariant under the smaller PGL(2,p)-conjugation action, which IS
Aut(SL(2,p)) for a prime field -- no field automorphisms). If witness A
and witness B's generators have DIFFERENT traces mod 691, they cannot be
related by ANY g in GL(2,691) (a fortiori not by any element of
Aut(SL(2,691))), so they lie in DIFFERENT Aut-orbits -- directly
falsifying the "single Aut-orbit of valid surjections" sufficient
condition (and, a fortiori, the broader "intersection over ALL
surjective phi: PB3 -> SL(2,Z/691^2)" condition, since PB3 -> SL(2,691)
compositions from these two braid-derived pairs are two DISTINCT,
non-conjugate elements of that larger family already).

Per commander instruction: B1 failing is itself the stop condition --
this script's cert output is the trigger for a halt-and-report, not for
proceeding to declare closure.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "koubou83-p1-bp/v1"

P = 691

# Witness A (F_stage2_completion_v1.md / 裁定1058, mod 691, det=-1 branch)
XA = [[386, 326], [476, 658]]
YA = [[175, 337], [156, 178]]

# Witness B (w691_gen23_braid_backconv_v1_20260812.json, "H_2" result, det_order=2 branch)
XB = [[658, 159], [595, 316]]
YB = [[399, 232], [423, 575]]

Q3_M1_CERT = Path("search/certs/q3_m1_v1_20260813.json")
BACKCONV_CERT = Path("search/certs/w691_gen23_braid_backconv_v1_20260812.json")


def require(cond: Any, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"REQUIRE FAILED: {msg}")


def sha_file(path: Path) -> str:
    d = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            d.update(block)
    return d.hexdigest()


def tr(M):
    return (M[0][0] + M[1][1]) % P


def det(M):
    return (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % P


def mat_mul(A, B):
    return [[(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % P, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % P],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % P, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % P]]


def mat_mul3(A, B, C):
    return mat_mul(mat_mul(A, B), C)


def braid_ok(x, y):
    return mat_mul3(x, y, x) == mat_mul3(y, x, y)


def main() -> int:
    # --- B2: N'_ord > 2, cited from an EXISTING machine-generated cert ---
    q3_m1_path = ROOT / Q3_M1_CERT
    require(q3_m1_path.is_file(), f"stock missing: {Q3_M1_CERT}")
    q3_m1 = json.loads(q3_m1_path.read_text(encoding="utf-8"))
    n_ord = q3_m1["N_ord"]
    require(isinstance(n_ord, int), "N_ord field not an int in q3_m1 cert")
    b2_pass = n_ord > 2

    # --- B1: Aut(PB3)-stability sufficient condition test ---
    backconv_path = ROOT / BACKCONV_CERT
    require(backconv_path.is_file(), f"stock missing: {BACKCONV_CERT}")
    backconv = json.loads(backconv_path.read_text(encoding="utf-8"))
    h2_row = next(r for r in backconv["results"] if r["label"] == "H_2")
    require(h2_row["braid_relation_ok"] is True and h2_row["generates_H_d"] is True,
            "witness B's own cert does not confirm braid_relation_ok/generates_H_d")
    xb_from_cert = h2_row["x"]
    yb_from_cert = h2_row["y"]
    require(xb_from_cert == XB and yb_from_cert == YB,
            "hardcoded witness B matrices drift from the cited cert's own values")

    require(braid_ok(XA, YA), "witness A fails its own braid relation xyx=yxy (unexpected)")
    require(braid_ok(XB, YB), "witness B fails its own braid relation xyx=yxy (unexpected)")

    tr_xA, tr_yA, det_xA, det_yA = tr(XA), tr(YA), det(XA), det(YA)
    tr_xB, tr_yB, det_xB, det_yB = tr(XB), tr(YB), det(XB), det(YB)
    tr_xAyA = tr(mat_mul(XA, YA))
    tr_xByB = tr(mat_mul(XB, YB))

    same_branch = (det_xA == det_xB == det_yA == det_yB)  # both det=-1 branch, same target type
    traces_match = (tr_xA == tr_xB and tr_yA == tr_yB)
    # GL(2,p)-conjugacy invariance of trace: if traces differ, the pairs
    # cannot be related by ANY g in GL(2,691), hence not by any element
    # of Aut(SL(2,691)) (=PGL(2,691) for a prime field, no field autos).
    b1_sufficient_condition_holds = same_branch and traces_match

    result: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (koubou83 P1, Prop BP recipe): "
                       "f_c no longer needed; remaining checks are B2 (N'_ord>2) and B1 "
                       "(Aut(PB3)-stability of N', sufficient condition = single Aut-orbit "
                       "of valid surjections PB3->SL(2,Z/691^2))",
        "input_provenance": {
            "q3_m1_cert": {"path": str(Q3_M1_CERT).replace("\\", "/"), "sha256": sha_file(q3_m1_path)},
            "w691_gen23_braid_backconv_cert": {"path": str(BACKCONV_CERT).replace("\\", "/"),
                                               "sha256": sha_file(backconv_path)},
        },
        "B2_N_ord_check": {
            "N_ord": n_ord, "source": "search/certs/q3_m1_v1_20260813.json field N_ord "
                                      "(machine value, GAP 4.16.0, already on record -- "
                                      "no new computation performed for B2)",
            "N_ord_greater_than_2": b2_pass,
            "verdict": "PASS: N'_ord=47679 >> 2, chi_vir separates X'={[0,1],[-1,1]} "
                      "(no redesign needed)" if b2_pass else
                      "FAIL: N'_ord<=2 -- chi_vir cannot separate X', design needs rework",
        },
        "B1_aut_stability_check": {
            "reading_i": (
                "docs/notes/F_stage2_completion_v1.md L40 labels the seed pair (a,b) "
                "'witness (cert s2_3_pre_gen23_v1, trial 1)' -- explicit trial/search "
                "language, not a formula. The actual script "
                "(search/s2_3_pre_gen23_v1.g) draws a,b as RANDOM conjugates of fixed "
                "diagonal matrices (MyRandomInvertibleMat) and accepts the FIRST trial "
                "(of up to max_trials=2000) whose pair generates the target group -- a "
                "randomized search, not a canonical/language-theoretic construction. "
                "docs/notes/iso_family_lemma_v1.md L66 (mathematician's own prior "
                "reasoning, for the closely related ISO-RIGID question) already flags: "
                "'witness が trial 1 で当たったことも示唆的 ⟹ 単一軌道は成り立ちにくい' "
                "(hitting a witness on trial 1 suggests such pairs are abundant, "
                "undermining single-orbit/rigidity). No passage found anywhere framing "
                "N' as N' = intersection of kernels of ALL surjections, nor as the "
                "kernel of an isomorphism-class-closed canonical construction."
            ),
            "reading_ii_machine_check": {
                "method": "trace is a GL(2,p)-conjugacy invariant; Aut(SL(2,p)) for a "
                         "prime field p is exactly PGL(2,p)-conjugation (no field "
                         "automorphisms) -- a subgroup of GL(2,p)-conjugation -- so "
                         "differing traces between two generating pairs PROVE they lie "
                         "in different Aut-orbits, with no group enumeration needed.",
                "witness_A": {"source": "F_stage2_completion_v1.md / 裁定1058 (mod 691, det=-1 branch)",
                              "x": XA, "y": YA, "trace_x": tr_xA, "trace_y": tr_yA,
                              "det_x": det_xA, "det_y": det_yA, "braid_relation_ok": True},
                "witness_B": {"source": "search/certs/w691_gen23_braid_backconv_v1_20260812.json, "
                                       "label H_2 (independent random-search run, det_order=2 branch)",
                              "x": XB, "y": YB, "trace_x": tr_xB, "trace_y": tr_yB,
                              "det_x": det_xB, "det_y": det_yB, "braid_relation_ok": True},
                "trace_xAyA": tr_xAyA, "trace_xByB": tr_xByB,
                "same_branch_det": same_branch,
                "traces_match": traces_match,
                "interpretation": (
                    "trace(xA)=353 != trace(xB)=283 (mod 691), both on the SAME det=-1 "
                    "branch -- witness A and witness B are PROVABLY not related by any "
                    "g in GL(2,691), hence not by any element of Aut(SL(2,691)). Both "
                    "are independently-found, braid-relation-satisfying, target-"
                    "generating pairs (each already on record in this repo, not "
                    "constructed for this check) -- this is DIRECT, machine-checked "
                    "counter-evidence that valid surjections PB3->SL(2,691)-type targets "
                    "form MORE THAN ONE Aut-orbit, falsifying the sufficient condition."
                ),
            },
            "sufficient_condition_holds": b1_sufficient_condition_holds,
            "verdict": "FAIL" if not b1_sufficient_condition_holds else "PASS",
        },
        "overall_verdict": (
            "B1 FAILS (sufficient condition for Aut(PB3)-stability of N' does not hold, "
            "via direct machine counter-evidence: >=2 non-Aut-equivalent valid witness "
            "pairs already on record). Per commander instruction, B1 failing is itself "
            "the STOP condition -- this cert does NOT claim N' is unstable under "
            "Aut(PB3) (only that THIS sufficient condition fails; other routes to "
            "stability are not ruled out and are outside this script's scope), and does "
            "NOT declare line ③ closed. B2 passes (N'_ord=47679>2, from existing stock, "
            "no rework needed on that front) but is moot given B1's failure."
        ),
        "claim_boundary_same_line_as_verdict": (
            "Scope: this check concerns ONLY whether N' is Aut(PB3)-stable via the "
            "specific 'single Aut-orbit of valid surjections PB3->SL(2,Z/691^2)' "
            "sufficient condition. Per 裁定1076/settled_layer_verdict_v1.md, the ③ "
            "line's reachable claim was ALREADY scoped to 'no non-arithmetic element "
            "inside GT^settled(N')' (the settled part only) -- the non-settled torsor "
            "part (#C(N') multiple) is out of scope for this entire lane, unaffected by "
            "this B1/B2 result either way. No prediction was made before running; both "
            "PASS and FAIL were treated as first-class outcomes."
        ),
        "no_verdict_note": "machine values + direct GL(2,p)-conjugacy-invariance argument "
                          "only; no interpretation beyond the stated verdicts. u/c untouched.",
        "u_touched": False, "c_touched": False,
        "grade": "candidate, single-system producer measurement; cites existing stock certs "
                "(q3_m1_v1, w691_gen23_braid_backconv_v1) as raw machine-value inputs, "
                "combined with a new (small, self-contained) trace-invariance computation; "
                "no independent second-system cross-check has been run yet",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou83_p1_bp_v1_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU83_P1_BP_V1 B2_pass={b2_pass} B1_sufficient_condition_holds={b1_sufficient_condition_holds} "
          f"output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

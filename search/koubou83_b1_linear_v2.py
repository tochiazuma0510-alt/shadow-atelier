"""koubou83_b1_linear_v2.py

lane koubou83-B1-linear v2 (commander instruction 2026-08-22, mathematician
ruling via lemma IDENT): the v1 cert (koubou83_b1_linear_v1_20260822.json)
tested the WRONG witness matrices for "witness A" -- it used the SIMPLE,
non-Hensel-lifted quote from docs/notes/F_stage2_completion_v1.md
(sigma1,sigma2 themselves, mod 691, det=-1), not the actual xbar=sigma1^2,
ybar=sigma2^2 (mod 691^2, det=+1, Hensel-lifted) that the 1076-series
pipeline (search/q4_denom_v1.g / cert e41191d6 / settled_layer_verdict_v1.md)
actually used to establish |GT^settled(N')|=2 and GS-GAP-1 ([-1,1] IS a
genuine shadow).

lemma IDENT (mathematician, this turn): settled <=> T_{-1,1}-stable <=>
(under the now-pinned f_c=1) exactly the B1 mirror-innerness question this
script tests. Since [-1,1] is ALREADY independently established as a
genuine shadow for N' via the D-3 hexagon check in q4_denom_v1.g, lemma
IDENT PREDICTS this script must return PASS (invertible g exists) for the
TRUE 1076 witness -- v1's FAIL results for witness A/B (trace 353/283)
are reinterpreted (not retracted as wrong per se) as "[-1,1] is not
settled for THOSE two OTHER windows" (a window mix-up, not a computation
error -- v1's own claim-boundary language was accurate, only the identity
of "which witness this corresponds to in the ledger" was mismatched).

S1: extract the 1076-series witness's actual (xbar,ybar) and trace,
    confirm it is a THIRD, distinct value from 353/283 (window mix-up
    confirmed if so).
S2: rerun the SAME B1 linear test (does invertible g in GL(2,Z/691^2)
    exist with g*X=X^-1*g, g*Y=Y^-1*g) on this witness.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import random
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "koubou83-b1-linear/v2"

P = 691
P2 = P * P

Q4_DENOM_SCRIPT = Path("search/q4_denom_v1.g")
Q4_DENOM_CERT = Path("search/certs/q4_denom_v1_20260813.json")
GATE05_DOC = Path("docs/文献ゲート_05_complex_conjugation_fc.md")

# 1076-series seed (search/q4_denom_v1.g lines 25-26, identical to
# q3_r1_lift_v1.g/sg_gap1_v1.g -- the SAME seed used to establish
# |GT^settled(N')|=2 and GS-GAP-1=CLOSED)
AHAT_1076 = [[483, 28], [59, 208]]
BHAT_1076 = [[245, 158], [69, 445]]

# v1's (mis-identified) witnesses, kept for the three-way comparison table
XA_V1, YA_V1, TRACE_A_V1 = [[386, 326], [476, 658]], [[175, 337], [156, 178]], 353
XB_V1, YB_V1, TRACE_B_V1 = [[658, 159], [595, 316]], [[399, 232], [423, 575]], 283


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


def mat_pow(A, n, mod):
    result = [[1, 0], [0, 1]]
    base = [row[:] for row in A]
    while n > 0:
        if n & 1:
            result = mat_mul(result, base, mod)
        base = mat_mul(base, base, mod)
        n >>= 1
    return result


def mat_inv_mod_p2(A):
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    det_p = (a * d - b * c) % P
    require(det_p != 0, "matrix not invertible mod 691")
    det_p_inv = pow(det_p, -1, P)
    inv_p = [[(d * det_p_inv) % P, (-b * det_p_inv) % P], [(-c * det_p_inv) % P, (a * det_p_inv) % P]]
    I = [[1, 0], [0, 1]]
    X0 = inv_p
    AX0 = mat_mul(A, X0, P2)
    two_minus = [[(2 * I[i][j] - AX0[i][j]) % P2 for j in range(2)] for i in range(2)]
    X1 = mat_mul(X0, two_minus, P2)
    chk = mat_mul(A, X1, P2)
    require(chk == [[1, 0], [0, 1]], f"Hensel-lifted inverse verification failed: {chk}")
    return X1


def det2(M, mod):
    return (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % mod


def reconstruct_1076_witness(ahat, bhat):
    """Identical procedure to search/q4_denom_v1.g lines 27-38."""
    detA, detB = det2(ahat, P2), det2(bhat, P2)
    lamA = (-pow(detA, -1, P2)) % P2
    lamB = pow(detB, -1, P2)

    def diag(d1, d2):
        return [[d1, 0], [0, d2]]

    a0 = mat_mul(diag(lamA, 1), ahat, P2)
    b0 = mat_mul(diag(lamB, 1), bhat, P2)
    atilde = mat_pow(a0, P, P2)
    btilde = mat_pow(b0, P, P2)
    btilde_inv = mat_inv_mod_p2(btilde)
    sigma1 = mat_mul(btilde_inv, atilde, P2)
    btilde2 = mat_mul(btilde, btilde, P2)
    sigma2 = mat_mul(atilde, btilde2, P2)
    xbar = mat_mul(sigma1, sigma1, P2)
    ybar = mat_mul(sigma2, sigma2, P2)
    return xbar, ybar


def coeff_rows_full(M, Minv, mod):
    rows = []
    for i in range(2):
        for j in range(2):
            row = [0, 0, 0, 0]
            for k in range(2):
                row[i * 2 + k] = (row[i * 2 + k] + M[k][j]) % mod
            for k in range(2):
                row[k * 2 + j] = (row[k * 2 + j] - Minv[i][k]) % mod
            rows.append(row)
    return rows


def rank_over_field(rows, mod, ncols=4):
    M = [r[:] for r in rows]
    nrows = len(M)
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, nrows):
            if M[r][col] % mod != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col] % mod, -1, mod)
        M[rank] = [(x * inv) % mod for x in M[rank]]
        for r in range(nrows):
            if r != rank and M[r][col] % mod != 0:
                factor = M[r][col]
                M[r] = [(M[r][j] - factor * M[rank][j]) % mod for j in range(ncols)]
        rank += 1
    return rank


def solve_local_ring_nullspace(rows, ncols, mod, p):
    M = [row[:] for row in rows]
    nrows = len(M)

    def is_unit(x):
        return x % p != 0

    pivot_cols = []
    row_ptr = 0
    for col in range(ncols):
        piv = None
        for r in range(row_ptr, nrows):
            if is_unit(M[r][col] % mod):
                piv = r
                break
        if piv is None:
            continue
        M[row_ptr], M[piv] = M[piv], M[row_ptr]
        inv = pow(M[row_ptr][col] % mod, -1, mod)
        M[row_ptr] = [(x * inv) % mod for x in M[row_ptr]]
        for r in range(nrows):
            if r != row_ptr and M[r][col] % mod != 0:
                factor = M[r][col]
                M[r] = [(M[r][j] - factor * M[row_ptr][j]) % mod for j in range(ncols)]
        pivot_cols.append(col)
        row_ptr += 1
        if row_ptr == nrows:
            break

    free_cols = [c for c in range(ncols) if c not in pivot_cols]
    basis = []
    for fc in free_cols:
        v = [0] * ncols
        v[fc] = 1
        for i, pc in enumerate(pivot_cols):
            v[pc] = (-M[i][fc]) % mod
        basis.append(v)
    return basis, pivot_cols, free_cols


def run_witness(label: str, X, Y) -> dict:
    Xinv = mat_inv_mod_p2(X)
    Yinv = mat_inv_mod_p2(Y)

    rows_p2 = coeff_rows_full(X, Xinv, P2) + coeff_rows_full(Y, Yinv, P2)
    basis, pivots, free = solve_local_ring_nullspace(rows_p2, 4, P2, P)

    rows_p = [[v % P for v in row] for row in rows_p2]
    rank_mod_p = rank_over_field(rows_p, P)

    found_g = None
    if basis:
        for combo in itertools.product(list(range(5)) + [P2 - 1], repeat=len(basis)):
            if all(c == 0 for c in combo):
                continue
            v = [0, 0, 0, 0]
            for c, b in zip(combo, basis):
                v = [(v[k] + c * b[k]) % P2 for k in range(4)]
            g = [[v[0], v[1]], [v[2], v[3]]]
            if det2(g, P2) % P != 0:
                found_g = g
                break
        if found_g is None:
            rng = random.Random(1234)
            for _ in range(2000):
                combo = [rng.randrange(0, P2) for _ in basis]
                v = [0, 0, 0, 0]
                for c, b in zip(combo, basis):
                    v = [(v[k] + c * b[k]) % P2 for k in range(4)]
                g = [[v[0], v[1]], [v[2], v[3]]]
                if det2(g, P2) % P != 0:
                    found_g = g
                    break

    verify = None
    if found_g is not None:
        gX = mat_mul(found_g, X, P2)
        Xinv_g = mat_mul(Xinv, found_g, P2)
        gY = mat_mul(found_g, Y, P2)
        Yinv_g = mat_mul(Yinv, found_g, P2)
        verify = {"gX_eq_Xinv_g": gX == Xinv_g, "gY_eq_Yinv_g": gY == Yinv_g,
                  "det_g_unit_mod_p": det2(found_g, P2) % P != 0}

    return {
        "label": label, "X": X, "Y": Y,
        "trace_X_mod_p2": (X[0][0] + X[1][1]) % P2, "trace_X_mod_p": (X[0][0] + X[1][1]) % P,
        "det_X_mod_p2": det2(X, P2),
        "nullspace_free_dimension": len(basis),
        "rank_over_residue_field_mod_691": rank_mod_p,
        "rank_matches_nullspace_computation": (4 - rank_mod_p) == len(basis),
        "g_exists_invertible": found_g is not None,
        "g": found_g, "verify": verify,
    }


def main() -> int:
    require((ROOT / Q4_DENOM_SCRIPT).is_file(), f"stock missing: {Q4_DENOM_SCRIPT}")
    require((ROOT / Q4_DENOM_CERT).is_file(), f"stock missing: {Q4_DENOM_CERT}")
    require((ROOT / GATE05_DOC).is_file(), f"literature pin doc missing: {GATE05_DOC}")

    q4_denom_script_sha = sha_file(ROOT / Q4_DENOM_SCRIPT)
    q4_denom_cert_sha = sha_file(ROOT / Q4_DENOM_CERT)
    gate05_sha = sha_file(ROOT / GATE05_DOC)
    q4_denom_cert = json.loads((ROOT / Q4_DENOM_CERT).read_text(encoding="utf-8"))

    # --- S1: extract the true 1076-series witness, verify against the
    # script's own hardcoded xbarOk assertion (search/q4_denom_v1.g L40) ---
    xbar_1076, ybar_1076 = reconstruct_1076_witness(AHAT_1076, BHAT_1076)
    expected_xbar_from_script = [[9115, 57725], [391912, 442339]]
    require(xbar_1076 == expected_xbar_from_script,
            f"S1 reconstruction MISMATCH vs q4_denom_v1.g's own hardcoded assertion: {xbar_1076}")
    trace_1076_p2 = (xbar_1076[0][0] + xbar_1076[1][1]) % P2
    trace_1076_p = trace_1076_p2 % P
    trace_ybar_1076_p = (ybar_1076[0][0] + ybar_1076[1][1]) % P

    window_mixup_confirmed = trace_1076_p not in (TRACE_A_V1, TRACE_B_V1)

    # --- S2: rerun the B1 linear test on the TRUE 1076 witness ---
    result_1076 = run_witness("witness_1076_true", xbar_1076, ybar_1076)

    prediction = "PASS"  # mathematician's stated prediction this turn
    actual = "PASS" if result_1076["g_exists_invertible"] else "FAIL"
    prediction_matched = (actual == prediction)

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (lemma IDENT ruling): v1's "
                       "witness A/B were the WRONG matrices for the 1076-series claim -- "
                       "re-extract the TRUE witness and rerun the linear test on it",
        "predecessor_cert": "search/certs/koubou83_b1_linear_v1_20260822.json (kept "
                            "unchanged; its claim-boundary language was accurate, only the "
                            "witness identity was mismatched -- see lemma_IDENT_correction "
                            "below, which should also be appended to that cert)",
        "input_provenance": {
            "q4_denom_v1_script": {"path": str(Q4_DENOM_SCRIPT).replace("\\", "/"), "sha256": q4_denom_script_sha},
            "q4_denom_v1_cert": {"path": str(Q4_DENOM_CERT).replace("\\", "/"), "sha256": q4_denom_cert_sha,
                                 "D3_u_minus1_is_shadow": q4_denom_cert.get("D3_u_minus1", {}).get("is_shadow"),
                                 "D4_size_GT_settled_total": q4_denom_cert.get("D4_result", {}).get("size_GT_settled_total")},
            "gate05_literature_pin": {"path": str(GATE05_DOC).replace("\\", "/"), "sha256": gate05_sha},
        },
        "lemma_IDENT": "settled <=> T_{-1,1}-stable <=> (under f_c=1, pinned by gate05) "
                      "the B1 mirror-innerness question (exists invertible g with "
                      "g*X=X^-1*g, g*Y=Y^-1*g)",
        "lemma_IDENT_correction_for_v1": (
            "v1's FAIL results for witness A (trace 353) and witness B (trace 283) are "
            "NOT computation errors and v1's own claim_boundary language remains accurate "
            "-- but those two witnesses are NOT the 1076-series witness that established "
            "|GT^settled(N')|=2 and GS-GAP-1=CLOSED ([-1,1] is shadow). The correct reading "
            "of v1's FAIL results: '[-1,1] is not settled for THOSE two OTHER windows "
            "(trace 353 and trace 283), so it is not even an element of X' there' -- the "
            "'live non-arithmetic candidate' language in v1 is RETRACTED (superseded by "
            "this note, not deleted -- see v1's own cert, kept unchanged)."
        ),
        "S1_witness_identification": {
            "seed_ahat": AHAT_1076, "seed_bhat": BHAT_1076,
            "reconstruction_matches_script_assertion": True,
            "xbar_1076": xbar_1076, "ybar_1076": ybar_1076,
            "trace_xbar_mod_p2": trace_1076_p2, "trace_xbar_mod_p": trace_1076_p,
            "trace_ybar_mod_p": trace_ybar_1076_p,
            "det_xbar_mod_p2": det2(xbar_1076, P2),
            "three_way_trace_table": {
                "witness_A_v1_MISIDENTIFIED": TRACE_A_V1,
                "witness_B_v1_MISIDENTIFIED": TRACE_B_V1,
                "witness_1076_TRUE": trace_1076_p,
            },
            "window_mixup_confirmed": window_mixup_confirmed,
        },
        "S2_linear_test_on_true_witness": result_1076,
        "mathematician_prediction": prediction,
        "actual_result": actual,
        "prediction_matched": prediction_matched,
        "overall_reading": (
            (
                "S1 CONFIRMS window mix-up (i): the true 1076-series witness has "
                f"trace={trace_1076_p} mod 691, distinct from both v1's witness A (353) "
                "and witness B (283). S2: the linear test on the TRUE witness returns "
                f"{actual}, MATCHING the mathematician's prediction ({prediction}). "
                "B1 holds for this window (invertible g realizing the mirror map exists) "
                "=> combined with beta=f_c=1 (gate05, pinned) and B2=N'_ord=47679>2 "
                "(already established): Prop BP' fires => |A'|=2 for the TRUE N' window "
                "=> line 3 CLOSES for this window via 'no live non-arithmetic candidate "
                "exists' -- CONDITIONAL on the residual premise alpha "
                "(Aut(SL(2,Z/691^2))=PGL(2,Z/691^2)-conjugation exactly, i.e. the "
                "extension 1->sl2(F_691)->SL(2,Z/691^2)->SL(2,F_691)->1 is non-split in "
                "the relevant sense) being separately pinned by the commander/mathematician "
                "-- NOT re-derived in this cert."
                if prediction_matched else
                "S1 CONFIRMS window mix-up (i), BUT S2's linear test on the TRUE witness "
                f"returns {actual}, CONTRADICTING the mathematician's prediction "
                f"({prediction}) -- this is a genuine conflict between lemma IDENT and the "
                "1076 cert's own D-3 result (GS-GAP-1=CLOSED, [-1,1] IS a shadow). Per "
                "commander instruction, this triggers a STOP-and-report to CV-9 reading, "
                "not a closure claim."
            )
        ),
        "claim_boundary_same_line_as_verdict": (
            "Scope unchanged from v1/裁定1076: settled part of GT(N') only, non-settled "
            "torsor part (#C(N') multiple) out of scope regardless of this result. The "
            "'line 3 closes' language above is CONDITIONAL on premise alpha (Aut(SL(2,"
            "Z/691^2))=conjugation-only) being pinned separately -- this cert does NOT "
            "itself establish alpha."
        ),
        "u_touched": False, "c_touched": False,
        "grade": "candidate, single-system producer measurement (own Python mod-691^2 "
                "reconstruction + linear algebra, cross-checked internally via independent "
                "residue-field rank computation and via exact match to q4_denom_v1.g's own "
                "hardcoded xbarOk assertion); no independent second-system cross-check has "
                "been run yet",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou83_b1_linear_v2_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU83_B1_LINEAR_V2 window_mixup_confirmed={window_mixup_confirmed} "
          f"trace_1076={trace_1076_p} actual={actual} prediction_matched={prediction_matched} "
          f"output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

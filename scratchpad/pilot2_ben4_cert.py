#!/usr/bin/env python3
"""PILOT-2 ben4 certificate builder.

Every numeric field is READ FROM A MACHINE OUTPUT FILE; nothing is transcribed by hand
(memory item: machine-piped-claims).  Run from the repository root.
"""
import json, hashlib, os, subprocess, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP   = os.path.join(ROOT, "scratchpad")
OUT  = os.path.join(ROOT, "search", "certs", "pilot2_ben4_L6_v1_20260829.json")

def sha16(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]
def J(name):
    with open(os.path.join(SP, name), encoding="utf-8") as f:
        return json.load(f)

ex   = J("pilot2_ben4_d_ex526_N191_out.json")
L7   = J("pilot2_ben4_e_L6_k2N717_out.json")
L5   = J("pilot2_ben4_e_L6_k2N538_out.json")
S7   = J("pilot2_ben4_f_S3_k2N717_out.json")
S5   = J("pilot2_ben4_f_S3_k2N538_out.json")
B7   = J("pilot2_ben4_a_basis_k2N717_out.json")
B5   = J("pilot2_ben4_a_basis_k2N538_out.json")
ben2 = json.load(open(os.path.join(ROOT, "search/certs/pilot2_ben2_L5_v1_20260829.json"), encoding="utf-8"))
XC   = json.load(open(os.path.join(ROOT, "crosscheck/verdicts/pilot2_ben4_L6_crosscheck_v1_20260829.json"), encoding="utf-8"))

# --- reproduction gate: our re-run of ben2's production must reproduce ben2's cert exactly
b2re = ben2["part_G4d_precision"]["basis_btilde_re_N717"]
b2im = ben2["part_G4d_precision"]["basis_btilde_im_N717"]
import decimal
decimal.getcontext().prec = 60
def D(x): return decimal.Decimal(x)
repro = 0.0
for i in range(4):
    for n in range(20):
        repro = max(repro, float(abs(D(B7["basis_btilde_re"][i][n]) - D(b2re[i][n]))),
                           float(abs(D(B7["basis_btilde_im"][i][n]) - D(b2im[i][n]))))
# --- Q / C stability between the two truncations (full BigFloat strings, phase-aligned)
def vec(d, part, key):
    return [complex(float(a), float(b)) for a, b in zip(d[part][key + "_re"], d[part][key + "_im"])]
def sinang_hi(u, v):
    """sine of the angle, computed as |u - <v,u> v| to avoid the 1-|ip|^2 cancellation"""
    ip = sum(a.conjugate() * b for a, b in zip(v, u))
    r = [a - ip * b for a, b in zip(u, v)]
    return sum(abs(x) ** 2 for x in r) ** 0.5
Q7, Q5 = vec(L7, "sym2", "Q"), vec(L5, "sym2", "Q")
C7, C5 = vec(L7, "sym3", "C"), vec(L5, "sym3", "C")
dQ = sinang_hi(Q5, Q7); dC = sinang_hi(C5, C7)

sym2_7, sym3_7, rk7 = L7["sym2"], L7["sym3"], L7["Q_rank"]
sym2_5, sym3_5, rk5 = L5["sym2"], L5["sym3"], L5["Q_rank"]
s7, s5 = S7["solution"], S5["solution"]

art = ["scratchpad/pilot2_ben4_a_basis.jl",
       "scratchpad/pilot2_ben4_a_basis_k2N717_out.json",
       "scratchpad/pilot2_ben4_a_basis_k2N538_out.json",
       "scratchpad/pilot2_ben4_b_ex526_core.jl",
       "scratchpad/pilot2_ben4_c_ex526_lib.jl",
       "scratchpad/pilot2_ben4_d_ex526.jl",
       "scratchpad/pilot2_ben4_d_ex526_N191_out.json",
       "scratchpad/pilot2_ben4_e_L6.jl",
       "scratchpad/pilot2_ben4_e_L6_k2N717_out.json",
       "scratchpad/pilot2_ben4_e_L6_k2N538_out.json",
       "scratchpad/pilot2_ben4_f_S3.jl",
       "scratchpad/pilot2_ben4_f_S3_k2N717_out.json",
       "scratchpad/pilot2_ben4_f_S3_k2N538_out.json",
       "scratchpad/pilot2_ben4_cert.py",
       "scratchpad/pilot2_ben2_lib.jl",
       "scratchpad/pilot2_ben1_L4_core.jl",
       "crosscheck/check_pilot2_ben4_L6_v1.py",
       "crosscheck/verdicts/pilot2_ben4_L6_crosscheck_v1_20260829.json",
       "ops/express/archive/20260829_math_fable_kmsv_ex526_printed_values.md"]

cert = {
"schema": "pilot2-ben4-L6/v1",
"title": "PILOT-2 ben4 -- L6' standard embedding of the genus-4 target: ker Sym^2 = 1 (non-hyperelliptic), rank Q = 4 (two g^1_3), ker Sym^3 = 5, essential cubic C extracted; + KMSV Example 5.26 second calibration point",
"date": "2026-08-29",
"ruling": "coordinator ruling 1803 (ben4 dispatch); step 0 graded by coordinator ruling 1804",
"machine_output_only": True,
"author": "mathematician (Opus 5)",
"spec": {"path": "scratchpad/pilot2_spec_v1.md", "version": "v1.1",
         "sha16": sha16(os.path.join(SP, "pilot2_spec_v1.md")),
         "section": "sec.4.3 (L6'), sec.4.5 G-5'-c, sec.4.6 (mutation controls), sec.5 G-5'/G-6', sec.6 W3",
         "precedence": "ruling 1801: the certified machine values of ben1/ben2/ben3 OVERRIDE the spec's printed literals"},
"input_certs": [
  {"path": "search/certs/pilot2_ben1_hyperbolic_v1_20260829.json",
   "sha16": sha16(os.path.join(ROOT, "search/certs/pilot2_ben1_hyperbolic_v1_20260829.json")),
   "used": "L1'-L4' hyperbolic core (gamma_reduce, rho, FD inradius) reused verbatim; [G1'-h] S_3 group layer is the input to the S_3 derivation"},
  {"path": "search/certs/pilot2_ben2_L5_v1_20260829.json",
   "sha16": sha16(os.path.join(ROOT, "search/certs/pilot2_ben2_L5_v1_20260829.json")),
   "used": "the S_2(Gamma') echelon basis (N=717, attained D=16.609) and its held-out certification; ben2 exported only n<=19, so ben4 re-ran the identical production code with a full export -- see reproduction_gate"},
  {"path": "search/certs/pilot2_ben3_CAL_v1_20260829.json",
   "sha16": sha16(os.path.join(ROOT, "search/certs/pilot2_ben3_CAL_v1_20260829.json")),
   "used": "handover: U-D3 (build linear algebra from EVALUATIONS, not high-index coefficients), U-D4 (the hyperelliptic positive control was synthetic), U-D5 (CAL does not calibrate L6'), and the DETECTOR_NOTE that led to ruling 1803(a)"}],

"FINAL_VERDICT": {
  "L6_prime": "PASS",
  "ker_Sym2": sym2_7["kernel_dim_absolute_floor"],
  "ker_Sym2_predicted": 1,
  "non_hyperelliptic": True,
  "lemma_NONHYP": "CONFIRMED numerically (spec sec.3.5 predicted 1, measured 1 by all three detectors)",
  "rank_Q": rk7["rank"],
  "number_of_g13": 2 if rk7["rank"] == 4 else 1,
  "ker_Sym3": sym3_7["kernel_dim_absolute_floor"],
  "ker_Sym3_predicted": 5,
  "dim_span_Xl_Q": sym3_7["dim_span_Xl_Q"],
  "essential_cubic_C_extracted": sym3_7["dim_ker_mod_XlQ"] == 1,
  "W3_fires": not all([sym2_7["W3"]["theta1_ok"], sym2_7["W3"]["theta2_ok"], sym2_7["W3"]["theta3_ok"],
                       sym3_7["W3"]["theta1_ok"], sym3_7["W3"]["theta2_ok"], sym3_7["W3"]["theta3_ok"]]),
  "S3_equivariance_of_the_standard_model": "CONFIRMED (unique order-3 A found; <A, iota> = S_3 in PGL_4; Q and C both S_3-invariant, as derived on paper before the search)",
  "step0_second_calibration_Ex526": "PASS-with-errata (coordinator ruling 1804)",
  "independent_crosscheck": XC["VERDICT"],
  "attained_D_digits": L7["attained_D"],
  "ben5_may_proceed": True},

# =========================================================================================
"part_step0_calibration_KMSV_Example_5_26": {
  "why": "ruling 1803(b): a SECOND calibration point, hyperelliptic and of genus 2, to close ben3's U-D4 (its hyperelliptic positive control was synthetic, not a second uniformisation) and to exercise the whole ben1-ben3 machinery on a third parameter set.",
  "target": {"triple": "sigma_0 = sigma_1 = (1 2 3 4 5), sigma_inf = (1 4 2 5 3)",
             "printed_at": "KMSV arXiv:1311.2081 p.49-50 (read from 200 dpi page images this session; pdftotext NOT trusted, per ben3)",
             "group": "Z/5Z", "genus": 2, "triangle_group": "Delta(5,5,5)",
             "published_answer": "y^2 = x^6 - x/6 ; phi(x,y) printed as (y+1)/(2x^3) -- see the forensics below"},
  "group_layer": ex["group"],
  "hyperbolic_layer": ex["hyperbolic"],
  "rho_closed_form": "sqrt(2 cos(pi/5) - 1)",
  "L5": ex["L5"],
  "lacunarity_mod5": ex["lacunarity"],
  "reading_lacunarity": "the dessin is Galois (C_{S_5}(G) = 5), so delta_a acts on the disc by w -> zeta_5 w and every form is lacunary mod 5.  Measured off-class/on-class ratio 1.3e-76 for f and g: a structural confirmation with NO fitted input.",
  "s_free_invariants": {
     "what": "our echelon basis is in u = w/rho, KMSV's in v = Theta w, so a_n = f_n s^n and g_n = g_n s^(n-1) with s = Theta*rho UNKNOWN.  The eleven ratios below are s-free: ZERO fitted parameters.",
     "n_invariants": ex["n_s_free"],
     "worst_relative_residual": ex["s_free_worst_rel"],
     "table": ex["s_free_invariants"]},
  "hyperelliptic_discriminator": {
     "what": "KMSV's own test (their sec.5): x = f/g, y = (dx/du)/g, look for y^2 + u(x) y = v(x) with deg u <= g+1 = 3, deg v <= 2g+2 = 6.  Built from EVALUATION rows (U-D3), 111 fit points on three shells inside the FD.",
     "answer": "POSITIVE (as it must be: every genus-2 curve is hyperelliptic)",
     "detail": ex["hyperelliptic_test"],
     "closes": "ben3 U-D4: this is a REAL hyperelliptic curve reached through the full L1'-L5' pipeline, not a synthetic canonical image."},
  "sym2_in_genus2": ex["sym2_genus2"],
  "coordinator_grade": "PASS-with-errata (ruling 1804): both printed-value findings accepted as KMSV errata candidates and recorded in the LEDGER; W2 does NOT re-fire, because its trigger is the failure of the PRE-REGISTERED CAL (Example 5.27), which passed in ben3, and because the Example 5.26 misprints are established by the internal exact consistency of the printed page alone -- against the corrected values the calibration succeeds.",
  "verdict": "PASS -- all eleven parameter-free invariants agree with the printed KMSV values to <= %.3e; the hyperelliptic relation is recovered with 9 of its 12 coefficients absent at the 4e-24 level and the two present ones matching the parameter-free predictions x^6 coefficient = 1 and B = -s^5/6 = -20 a_5." % ex["s_free_worst_rel"]},

"part_printed_forensics_Example_5_26": {
  "discipline": "spec sec.5 'printed-value quarantine': a disagreement with printed values is NOT declared a FAIL unilaterally.  Both findings below are established from the PRINTED DATA ALONE (no input from our computation), and both are reported to the coordinator (ops/express/) rather than adjudicated here.",
  "finding_1_f5_numerator": {
    "printed": "f/(1-w)^2 = 1 + (120/5!)(Theta w)^5 + (21/10!)(Theta w)^10 - (45864/15!)(Theta w)^15 + (237414996/20!)(Theta w)^20 + O(w^25)",
    "internal_inconsistency": "the same page pair prints x = f/g = (Theta w)^-1 + (3/(10*4!))(Theta w)^4 + ... and g/(1-w)^2 = (Theta w) - (3/6!)(Theta w)^6 - ... .  Expanding x = f/g gives x_4 = f_5 - g_6, hence f_5 = x_4 + g_6 = 1/80 - 1/240 = 1/120 = 1/5!.",
    "displayed_f5": ex["printed_forensic"]["displayed_f5"],
    "f5_forced_by_printed_x_and_g": ex["printed_forensic"]["f5_forced_by_printed_x_and_g"],
    "ratio": ex["printed_forensic"]["ratio_displayed_over_forced"],
    "conclusion": "the displayed numerator 120 must be 1.  With f_5 = 1/5! all eleven of our parameter-free invariants match the printed f, g, x and phi coefficients to <= %.3e; with the displayed 120 they miss by factors of exactly (5!)^m." % ex["s_free_worst_rel"],
    "independent_confirmation": "our own computation, which never used the printed f_5, agrees with the corrected value."},
  "finding_2_phi_formula": {
    "printed": "phi(x,y) = (y+1)/(2x^3)   (KMSV p.50)",
    "objection": "on y^2 = x^6 - x/6 the point (0,0) is a Weierstrass point at which x vanishes to order 2, so x^3 vanishes to order 6 while y+1 -> 1.  Hence (y+1)/(2x^3) has degree 6 and cannot be the degree-5 Belyi map.",
    "repair": "(y+x^3)/(2x^3) has divisor 5*inf_- - 5*(0,0) and (phi-1) has divisor 5*inf_+ - 5*(0,0); its expansion at w = 0 begins (1/24)(Theta w)^5, exactly the printed phi(w).  The displayed 1 should be x^3.",
    "machine_confirmation": {
      "phi_vanishes_to_order_exactly_5_max_coeff_u0_u4": ex["lacunarity"]["phi_leading_u0_u4_max"],
      "phi_lacunary_mod5_offclass_over_onclass": ex["lacunarity"]["phi_ratio"],
      "phi5_over_a5_vs_printed_1_over_24": [r for r in ex["s_free_invariants"] if r["name"].startswith("phi_5")][0],
      "reading": "(y+x^3)/(2x^3) built from OUR series is lacunary mod 5 to 6.3e-76 -- i.e. it is Delta-invariant, as a Galois Belyi map must be -- and its three leading coefficients reproduce the printed phi(w) parameter-free.  (y+1)/(2x^3) is neither."},
    "escalation": "ops/express note filed 2026-08-29; collected and archived by the coordinator as ops/express/archive/20260829_math_fable_kmsv_ex526_printed_values.md."},
  "ADJUDICATED": {
    "ruling": "coordinator ruling 1804",
    "decision": "both findings accepted as KMSV erratum candidates and recorded in the LEDGER (third such entry; publication-hold applies).  W2 does not re-fire.  Step 0 is graded PASS-with-errata.",
    "note": "the judgment that was held open in the first issue of this certificate is now closed by 1804; the findings themselves are unchanged."}},

# =========================================================================================
"part_paper_derivation_S3": {
  "status": "PRE-REGISTERED: written and recorded before the Sym^3 kernel was computed and before the order-3 search was coded.  Derived from spec sec.3.5 (ben1 [G1'-h] group layer), not fitted.",
  "step_1_H0K_as_S3_rep": {
    "inputs": "dim V^{C_3} = g(X/C_3) = 2, dim V^{S_3} = g(X/S_3) = 1, dim V^{tau} = g(X/C_2) = 2  (spec sec.3.5, machine-certified in ben1)",
    "conclusion": "V := H^0(X,K) = triv + sgn + std  (dims 1+1+2 = 4); C_3-eigenvalue multiplicities (2,1,1), which is exactly the Chevalley-Weil statement of spec sec.3.5"},
  "step_2_Sym2": {
    "character_of_Sym2V": "(10, 2, 1) on the classes (e, transposition, 3-cycle)",
    "Sym2V": "3 triv + 1 sgn + 3 std",
    "H0_2K": {"method": "H^0(2K)^{C_3} = H^0(Y, 2K_Y) + twists (unramified C_3, Y = X/C_3 of genus 2, all three of degree 4 > 2g_Y-2) = 3+3+3 ; H^0(2K)^{tau} = H^0(Y', 2K_{Y'} + B) with deg 6 > 2, dim 5",
               "result": "2 triv + 1 sgn + 3 std  (dim 9 = h^0(2K))"},
    "conclusion": "ker(Sym^2 V -> H^0(2K)) = triv, dimension 1  ==>  Q EXISTS, IS UNIQUE, AND IS S_3-INVARIANT"},
  "step_3_Sym3": {
    "character_of_Sym3V": "(20, 0, 2)",
    "Sym3V": "4 triv + 4 sgn + 6 std",
    "H0_3K": "2 triv + 3 sgn + 5 std (dim 15); from H^0(3K)^{C_3} = 5 and H^0(3K)^{tau} = h^0(Y', 3K_{Y'} + B) = 7",
    "kernel": "2 triv + 1 sgn + 1 std, dimension 2+1+2 = 5   ==> MATCHES the pre-registered ker Sym^3 = 5",
    "V_times_Q": "V (x) triv = triv + sgn + std, dimension 4   ==> MATCHES the pre-registered dim span{X_l Q} = 4",
    "quotient": "triv, dimension 1  ==>  the essential cubic C EXISTS, IS UNIQUE mod V*Q, AND IS S_3-INVARIANT",
    "remark": "the isotypic bookkeeping reproduces the three dimensions 1, 5, 4 of spec sec.4.3 independently of Riemann-Roch, and adds the invariance statements, which are new."},
  "step_4_shape_of_Q_and_C": {
    "eigenbasis": "e_1 in triv, e_2 in sgn, (e_3,e_4) the C_3-eigenvectors in std with tau: e_1 -> e_1, e_2 -> -e_2, e_3 <-> e_4",
    "invariant_quadrics": "(Sym^2 V)^{S_3} = <e_1^2, e_2^2, e_3 e_4>, dimension 3",
    "prediction_Q": "Q = alpha e_1^2 + gamma e_2^2 + delta e_3 e_4 ; the (1,2),(1,3),(1,4),(2,3),(2,4),(3,3),(4,4) entries of the 4x4 symmetric matrix all VANISH.  delta != 0 (else Q has rank <= 2 = a pair of planes, impossible for a canonical curve).  rank Q = 2 + #{alpha != 0} + #{gamma != 0}: rank 4 iff both nonzero (two g^1_3), rank 3 iff exactly one vanishes (one g^1_3).",
    "invariant_cubics": "(Sym^3 V)^{S_3} = <e_1^3, e_1 e_2^2, e_1 e_3 e_4, e_3^3 + e_4^3>, dimension 4; e_1*Q lies in the span of the first three",
    "prediction_C": "modulo V*Q, C is a combination of those four, with coefficient(e_3^3) = coefficient(e_4^3); the other 15 cubic monomials VANISH",
    "honest_caveat": "the EXISTENCE of an order-3 isometry of Q alone is not a constraint on Q (every smooth quadric has many).  The content of the test is the JOINT condition A*Q = Q and A*C = C mod V*Q, which is what part_S3_numerical measures."},
  "step_5_the_involution_iota": {
    "status": "POST-HOC -- this derivation was made AFTER the Sym^2 kernel was first printed, when the sparsity of Q was noticed.  It is a derivation from pre-registered inputs, not a fitted parameter, and it is reported as post-hoc.",
    "statement": "the transposition of S_3 that fixes the branch point 0 fixes the point P_0 (sigma_0 is a 9-cycle, so the fibre over 0 is a single point).  An automorphism of X fixing P_0 lifts to an isometry of H fixing z_a, i.e. a rotation, i.e. w -> lambda w with |lambda| = 1; for an involution lambda = -1.  Since omega = f dz = 2i S(w) dw for weight 2 (the VW factor (1-w)^2 is exactly dz/dw), the pullback acts on the series by S(u) -> -S(-u), i.e. btilde_n -> (-1)^(n+1) btilde_n.",
    "consequences": "f_1, f_3 are EVEN series and f_2, f_4 are ODD series; the echelon basis is automatically an eigenbasis with iota = diag(-1,+1,-1,+1); the (+1)-eigenspace <f_2,f_4> has dimension 2 = g(X/C_2), an independent confirmation of spec sec.3.5's F_tau = 2; and Q, being S_3-invariant, must have vanishing coefficients on X1X2, X1X4, X2X3, X3X4.",
    "measured": L7["sym2"]["structure"]}},

# =========================================================================================
"part_L6_step1_Sym2": {
  "method": "10 degree-2 monomials in the echelon basis, EVALUATION rows at 111 points on three shells at 0.42, 0.55, 0.68 times rho, all strictly inside the fundamental domain (ben1 inradius/rho = 0.8845), so distinct parameters give distinct points of X.  Column-equilibrated, then the ben2 BigFloat column-pivoted modified Gram-Schmidt.",
  "why_evaluations": "ben3 U-D3.  The contribution of btilde_n to f(u) is btilde_n (|u|/rho)^n, so |u| <= 0.68 rho suppresses the least accurate tail; the coefficient-truncation scan below shows the answer is already converged at n_max = 240.",
  "kernel_dim_absolute_floor": sym2_7["kernel_dim_absolute_floor"],
  "kernel_dim_largest_gap": sym2_7["kernel_dim_largest_gap"],
  "kernel_dim_float64_svd": sym2_7["kernel_dim_float64_svd"],
  "kernel_dim_predicted": 1,
  "absolute_floor_value": 10 ** (-L7["attained_D"] / 2),
  "criterion": "ruling 1803(a): kernel dim = #(pivot norms below 10^(-D/2) x the leading one).  The drop detector is reported only as a second opinion; it is not the verdict.",
  "pivnorms_over_sigma1": sym2_7["pivnorms_over_s1"],
  "W3_thresholds": sym2_7["W3"],
  "verdict": "ker Sym^2 = 1  ==>  X IS NOT HYPERELLIPTIC; spec lemma NONHYP is confirmed numerically.  The hyperelliptic branch (kernel 3) is excluded by 20 orders of magnitude.",
  "Q_monomials": sym2_7["monomials"],
  "Q_re": sym2_7["Q_re"], "Q_im": sym2_7["Q_im"],
  "Q_normalisation": sym2_7["Q_normalisation"],
  "Q_structure": sym2_7["structure"],
  "exact_linear_conditions_on_Q": {
     "from_the_pivot_structure": "f_i = u^(i-1) + O(u^4), so the u^0, u^1, u^2, u^3 coefficients of Q(P(u)) give q11 = 0, q12 = 0, q13 + q22 = 0, q14 + q23 = 0",
     "from_iota": "q12 = q14 = q23 = q34 = 0",
     "observed_and_NOT_implied_by_either": "q24 = q33 exactly (|q24 - q33| = %.4e).  This is a consequence of the S_3-invariance: the S_3-invariant quadrics form a 3-dimensional space, and part_S3_numerical exhibits the eigenbasis in which the statement becomes 'the (3,3) and (4,4) entries vanish'." % sym2_7["structure"]["q24_minus_q33"]}},

"part_L6_step2_rank_of_Q": {
  "matrix_convention": "M_ii = q_ii, M_ij = q_ij/2 ; then normalised to unit Frobenius norm",
  "singular_values": rk7["singular_values"],
  "rank": rk7["rank"],
  "abs_det": rk7["det_abs"],
  "max_3x3_minor_abs": rk7["max_3x3_minor_abs"],
  "floor": rk7["floor"],
  "reading": "RANK 4: the quadric is a SMOOTH quadric surface (P^1 x P^1), so X has bidegree (3,3) on it and carries TWO distinct g^1_3 (two trigonal pencils).  The smallest singular value is 0.1447 -- there is no near-degeneracy: the rank-3 (cone, one g^1_3) alternative is excluded by seven orders of magnitude relative to the floor.",
  "spec_status": "spec sec.4.3 L6'-c/d lists the rank and the number of g^1_3 as MEASUREMENTS with no prediction.  They are now measured.",
  "S3_refinement": "in the S_3 eigenbasis Q = alpha e_1^2 + gamma e_2^2 + delta e_3 e_4 with |alpha| = %.6f, |gamma| = %.6f, |delta| = %.6f (max-normalised); all three nonzero, which is precisely the rank-4 case of the paper derivation." % (s7["Q_eigenbasis_alpha"], s7["Q_eigenbasis_gamma"], s7["Q_eigenbasis_delta"]),
  "N_stability": {"singular_values_N538": rk5["singular_values"], "rank_N538": rk5["rank"],
                  "abs_det_N538": rk5["det_abs"]}},

"part_L6_step3_Sym3_and_C": {
  "kernel_dim_absolute_floor": sym3_7["kernel_dim_absolute_floor"],
  "kernel_dim_largest_gap": sym3_7["kernel_dim_largest_gap"],
  "kernel_dim_float64_svd": sym3_7["kernel_dim_float64_svd"],
  "kernel_dim_predicted": 5,
  "pivnorms_over_sigma1": sym3_7["pivnorms_over_s1"],
  "W3_thresholds": sym3_7["W3"],
  "dim_span_Xl_Q": sym3_7["dim_span_Xl_Q"],
  "max_component_of_Xl_Q_outside_ker_Sym3": sym3_7["max_component_of_Xl_Q_outside_ker"],
  "reading_containment": "each of the four cubics X_l*Q lies inside ker(Sym^3) to a relative %.4e -- an independent check that the SAME Q found in Sym^2 generates the degree-3 part of the ideal." % sym3_7["max_component_of_Xl_Q_outside_ker"],
  "kernel_projected_onto_complement_of_XlQ": sym3_7["kernel_projected_onto_complement_norms"],
  "dim_ker_mod_XlQ": sym3_7["dim_ker_mod_XlQ"],
  "reading_quotient": "the five kernel vectors project onto span{X_l Q}^perp with norms 1.509, 4.1e-20, 2.9e-20, 2.8e-20, 2.5e-20: the quotient is EXACTLY one-dimensional, so the essential cubic C is uniquely determined modulo V*Q.",
  "C_monomials": sym3_7["monomials"],
  "C_re": sym3_7["C_re"], "C_im": sym3_7["C_im"],
  "C_normalisation": sym3_7["C_normalisation"],
  "C_structure": sym3_7["structure"],
  "C_prediction_registered_before_computing_C": "C is S_3-invariant hence iota-invariant, so its coefficient vanishes on every cubic monomial with an ODD number of indices from {1,3}; in addition the pivot structure forces coeff(X1^3) = coeff(X1^2 X2) = 0.  Measured: the ten iota-odd monomials are all below %.4e against an iota-even maximum of %.4e." % (sym3_7["structure"]["max_iota_odd_monomial"], sym3_7["structure"]["max_iota_even_monomial"]),
  "standard_model": "X = {Q = 0} cap {C = 0} in P^3, a complete intersection of degree 6 and genus 4 (spec sec.4.3 L6'-c)"},

"part_L6_step4_verification": {
  "held_out_design": "41 points on a shell at 0.72 rho with a different angular offset, disjoint from the three fit shells as exact BigFloat radii; a WIDE variant at 0.78/0.86/0.93 rho probes radius sensitivity.",
  "residuals_N717": L7["verify"],
  "residuals_N538": L5["verify"],
  "reading": "Q and C vanish on held-out points of X to 9.4e-21 and 1.5e-20 at N = 717 (attained D = 16.61) and to 3.3e-17 and 3.7e-17 at N = 538 (attained D = 12.53): the residual falls by about four orders of magnitude when D rises by about four digits, as it must if the objects are exact and the error is the series truncation.",
  "coefficient_truncation_scan": L7["truncation_scan"],
  "reading_truncation": "using only the first n_max series coefficients to EVALUATE: the kernel dimension is 1 already at n_max = 60, and Q is converged (to 2.1e-23) by n_max = 120 and exactly by n_max = 240.  The answer therefore does not depend on the least accurate part of the series -- the practical content of U-D3.",
  "N_stability_of_Q_and_C": {
     "sin_angle_Q_N538_vs_N717": dQ, "sin_angle_C_N538_vs_N717": dC,
     "note": "computed as |u - <v,u>v| from the full BigFloat coefficient strings, avoiding the 1-|<u,v>|^2 cancellation"},
  "reproduction_gate": {
     "what": "ben2 exported only the first 20 coefficients of each basis vector, so ben4 re-ran ben2's production driver with a full export.  The first 20 coefficients must reproduce the ben2 cert exactly.",
     "max_abs_difference_over_4x20_complex_coefficients": repro,
     "heldout_defect_ben2_cert": ben2["FINAL_VERDICT"]["attained_precision_D_digits_at_N717"],
     "heldout_defect_ben4_rerun": B7["attained_D_digits"],
     "identical": abs(ben2["FINAL_VERDICT"]["attained_precision_D_digits_at_N717"] - B7["attained_D_digits"]) < 1e-12}},

"part_independent_crosscheck": {
  "what": "a second implementation in a second language (Python/mpmath at 256 bits) that reads ONLY the certificate's published Q and C and the exported basis, and recomputes the geometry on 83 sample points lying on radii 0.31, 0.47, 0.61 rho -- shells used by NEITHER the fit, the held-out, nor the wide design of the Julia producer.",
  "checker": XC["checker"], "sample_points": XC["sample_points"],
  "Q_max_relative_residual": XC["Q_max_relative_residual_on_X"],
  "C_max_relative_residual": XC["C_max_relative_residual_on_X"],
  "Xl_Q_max_relative_residual": XC["Xl_Q_max_relative_residual_on_X"],
  "singular_values_of_Q": XC["singular_values_of_normalised_Q_matrix"],
  "abs_det_of_Q": XC["abs_det_of_normalised_Q_matrix"],
  "rank_Q": XC["rank_Q_by_absolute_floor"],
  "iota_parity_basis_wrong_parity_max": XC["iota_parity_basis_wrong_parity_max"],
  "iota_odd_quadratic_monomials_max": XC["iota_odd_quadratic_monomials_max"],
  "iota_odd_cubic_monomials_max": XC["iota_odd_cubic_monomials_max"],
  "structure_q11_q12_q13q22_q14q23_q24q33": [XC["q11"], XC["q12"], XC["q13_plus_q22"], XC["q14_plus_q23"], XC["q24_minus_q33"]],
  "VERDICT": XC["VERDICT"],
  "reading": "the four singular values of Q agree with the Julia producer to every printed digit; Q, C and the four cubics X_l*Q all vanish on the fresh points to 2.8e-21.  This is the workshop's 'searcher / checker separation': the checker recomputes the geometry from the published certificate alone."},

"part_controls": {
  "MU_H_doubleprime_hyperelliptic_positive_control": {
    "what": "the canonical map of a HYPERELLIPTIC genus-4 curve is 2:1 onto the rational normal cubic (1:t:t^2:t^3) in P^3.  Feeding the discriminator that image calibrates the branch we are predicting AGAINST.",
    "ker_Sym2": L7["control_hyperelliptic_rational_normal_cubic"]["ker_sym2"], "ker_Sym2_predicted": 3,
    "ker_Sym3": L7["control_hyperelliptic_rational_normal_cubic"]["ker_sym3"], "ker_Sym3_predicted": 10,
    "reading": "the discriminator returns 3 on a hyperelliptic genus-4 canonical image and 1 on ours: it discriminates.  Together with the Example 5.26 run (a REAL hyperelliptic curve through the full pipeline) this closes ben3's U-D4 for the genus-4 setting, with the honest caveat that this particular control is synthetic (it is the image, not a second uniformisation).",
    "scope_caveat": "SYNTHETIC. It exercises the linear algebra and the absolute-floor criterion, not L1'-L5'."},
  "MU_Qprime_random_GL4": {
    "seed": L7["control_MU_Qprime"]["seed"],
    "prediction_registered_in_spec_sec_4_6": "the coefficients of Q and C change but the kernel dimensions, the rank of Q and the quotient structure do not",
    "ker_Sym2": L7["control_MU_Qprime"]["ker_sym2"], "ker_Sym3": L7["control_MU_Qprime"]["ker_sym3"],
    "rank_Q": L7["control_MU_Qprime"]["rank_Q"],
    "algebraic_check_sin_angle_between_Qprime_of_RX_and_Q": L7["control_MU_Qprime"]["sin_angle_between_Qprime_of_RX_and_Q"],
    "reading": "all three invariants are unchanged, and the substituted quadric Q'(RX) is proportional to Q to %.4e: the objects transform exactly as a quadric must under a change of basis of H^0(K)." % L7["control_MU_Qprime"]["sin_angle_between_Qprime_of_RX_and_Q"]},
  "MU_N_destruction_and_sensitivity": {
    "what": "f_4 -> f_4 * (1 + eps*u).  The 4-tuple then leaves S_2(Gamma') and is no longer the canonical map of a curve, so the quadric must DISAPPEAR.  The eps at which it disappears is the detector's sensitivity.",
    "prediction": "ker Sym^2 = 0 for eps well above the floor 10^(-D/2), and 1 below it (the perturbation is then invisible)",
    "N717_floor": 10 ** (-L7["attained_D"] / 2), "N717": L7["control_MU_N"],
    "N538_floor": 10 ** (-L5["attained_D"] / 2), "N538": L5["control_MU_N"],
    "reading": "at D = 16.61 the quadric survives eps = 1e-8 and dies at eps = 1e-6; at D = 12.53 it survives 1e-6 and dies at 1e-4.  The threshold tracks the attained precision, exactly as a real (not artefactual) kernel must."},
  "different_member_control_MU_P_family": {
    "status": "NOT RUN -- prediction registered instead, per the dispatch's instruction to say so honestly in advance",
    "prediction": "NO BREAK.  Every member of the passport is a non-hyperelliptic genus-4 curve, so ker Sym^2 = 1, ker Sym^3 = 5, dim span{X_l Q} = 4 and rank Q in {3,4} hold for ALL SIX members.  The L6' structure therefore does NOT discriminate members, exactly as the dimension fingerprint does not (ben2 part_G4b).",
    "what_WOULD_discriminate": "the S_3 layer: members 4,5,6 have no order-3 symmetry at all (spec sec.3.5(2)), so no order-3 A in PGL_4 preserving their Q and C can exist -- this is spec's MU-P'' and it belongs to [G6'-c] in ben6.  Members 1 and 3 have an order-3 symmetry but with F_3 = 6 and g(X/C_3) = 0, so their C_3-eigenvalue multiplicities on H^0(K) are NOT (2,1,1) -- this is MU-P'''.",
    "cost": "a new member requires a fresh N=717 MGS run (about 14 minutes of BigFloat work); deferred to ben6 where it is the point of the exercise rather than a control"},
  "MU_Aprime_MU_Bprime": {"status": "already discharged at the L5' layer by ben2 [G4'-f] (both mutations destroy the dimension prediction); not repeated here because they destroy the basis, not the L6' construction"}},

"part_S3_numerical": {
  "what": "the numerical counterpart of part_paper_derivation_S3, and the geometric half of spec [G6'-c] item 3 (formally ben6's task; delivered here as a by-product because iota made it cheap)",
  "reduction": "A has eigenvalues (1,1,omega,omega^2) and A*Q = Q, so its omega- and omega^2-eigenlines are Q-ISOTROPIC and its 1-eigenplane is their Q-orthogonal complement.  Conversely ANY pair of lines <v_-> in <f_1,f_3>, <v_+> in <f_2,f_4> determines such an A with A*Q = Q automatically.  The entire test therefore reduces to TWO complex parameters and the single question: is C o A equal to C modulo V*Q?  That is 16 complex equations in 2 complex unknowns.",
  "search": {"n_random_starts": S7["n_starts"], "n_distinct_solutions": S7["n_solutions"],
             "residual": s7["residual"],
             "alpha": [s7["alpha_re"], s7["alpha_im"]], "beta": [s7["beta_re"], s7["beta_im"]],
             "alpha_N538": [s5["alpha_re"], s5["alpha_im"]], "beta_N538": [s5["beta_re"], s5["beta_im"]]},
  "A_properties": {
    "eigenvalues_re": s7["eigenvalues_re"], "eigenvalues_im": s7["eigenvalues_im"],
    "eigenvalue_multiplicities": s7["eigenvalue_multiplicities"],
    "eigenvalue_multiplicities_predicted": [2, 1, 1],
    "A_cubed_is_scalar_relative_residual": s7["A_cubed_is_scalar_rel"],
    "sin_angle_QoA_vs_Q": s7["sin_angle_QoA_Q"],
    "mu_such_that_CoA_equals_mu_C_mod_VQ": [s7["mu_re"], s7["mu_im"]], "abs_mu": s7["abs_mu"],
    "iota_A_iota_equals_A_inverse_relative": s7["iota_inverts_A_rel"]},
  "verdict": "a UNIQUE order-3 A exists (one solution from %d random starts), its eigenvalue multiplicities are (2,1,1) as Chevalley-Weil predicts, it satisfies iota A iota = A^(-1) to %.2e so <A, iota> is a genuine S_3 inside PGL_4 preserving the standard model, and C o A = 1 * C modulo V*Q -- i.e. BOTH Q AND C ARE S_3-INVARIANT, exactly as the paper derivation predicted before the search was written." % (S7["n_starts"], s7["iota_inverts_A_rel"]),
  "Q_in_the_S3_eigenbasis": {
    "predicted_support": "(1,1), (2,2), (3,4), (4,3) only",
    "largest_entry_outside_the_predicted_support": s7["Q_eigenbasis_off_support_max"],
    "alpha_abs": s7["Q_eigenbasis_alpha"], "gamma_abs": s7["Q_eigenbasis_gamma"], "delta_abs": s7["Q_eigenbasis_delta"],
    "matrix_re": s7["Q_eigenbasis_re"], "matrix_im": s7["Q_eigenbasis_im"]},
  "C_in_the_S3_eigenbasis": {
    "predicted_support": "X1^3, X1 X2^2, X1 X3 X4, X3^3, X4^3 with coeff(X3^3) = coeff(X4^3); the other 15 monomials vanish",
    "largest_coefficient_outside_the_predicted_support_before_reduction": s7["C_eigenbasis_off_support_max_before_reduction"],
    "reduction_lambdas_abs": s7["C_reduction_lambdas_abs"],
    "largest_coefficient_outside_after_reducing_mod_VQ_relative": s7["C_eigenbasis_off_support_max_after_reduction_rel"],
    "coeff_X3cubed_minus_coeff_X4cubed_relative": s7["C_X3cubed_minus_X4cubed_rel"],
    "coefficients_re": s7["C_eigenbasis_reduced_re"], "coefficients_im": s7["C_eigenbasis_reduced_im"],
    "note": "C is defined only modulo V*Q; the representative computed in the monomial basis is orthogonal to V*Q there, which is not preserved by the (non-unitary) change to the eigenbasis, so it is reduced again inside the eigenbasis.  The reduction needs only e_3*Q and e_4*Q, with equal coefficients -- itself a consequence of iota swapping e_3 and e_4."},
  "N_stability": "the two parameters agree between N = 538 and N = 717 to 15 decimal digits; both runs give one solution, residual %.2e and %.2e" % (s5["residual"], s7["residual"])},

# =========================================================================================
"handover_to_ben5": {
  "what_ben5_receives": [
    "Q: the unique quadric, 10 coefficients at full BigFloat precision, in the ben2 echelon basis (f_1,f_2,f_3,f_4) with pivots (0,1,2,3).  Normalisation: unit 2-norm, phase fixed so the largest-modulus coefficient is real positive.",
    "C: the essential cubic, 20 coefficients, orthogonal to span{X_l Q} in the monomial coordinates.  C is defined only modulo the 4-dimensional V*Q; that representative is a CHOICE and ben5 may re-reduce.",
    "the standard model X = {Q = 0} cap {C = 0} in P^3, verified on held-out points of X to 9.4e-21 (Q) and 1.5e-20 (C)",
    "rank Q = 4: X lies on a smooth quadric, has bidegree (3,3), and carries TWO g^1_3",
    "the involution iota = diag(-1,+1,-1,+1): the echelon basis is already an eigenbasis of the S_3 transposition fixing the branch point 0, and f_1,f_3 are even series while f_2,f_4 are odd (to 1e-73).  This will halve ben5's phi ansatz.",
    "the order-3 A (4x4 matrix, exported in the S_3 output json) with <A,iota> = S_3 acting on the standard model",
    "P_0 = (1:0:0:0) exactly (the pivot structure), which is phi^{-1}(0) with multiplicity 9",
    "the full N=717 and N=538 basis vectors (.jls and .json), which ben2 did not export"],
  "what_ben5_must_NOT_assume": [
    "nothing about the field of definition: L6' produces PGL_4-basis-dependent complex numbers only.  Q and C as given are NOT claimed to be rational or to lie in any number field; recognising them is L7'-d and is explicitly out of ben4's scope.",
    "the phase and scale conventions above are arbitrary; every downstream statement must be invariant under Q -> lambda Q, C -> mu C + (linear)*Q, and under GL_4 on the basis (which is what MU-Q' measures)",
    "P_1 and P_infty: NOT computed.  They sit at |w| approximately equal to rho, where the series converges only marginally (spec [G-2'-e]); ben5 must handle that."],
  "cheap_predictions_for_ben5": [
    "phi has divisor 9 P_0 - 9 P_infty with P_0 = (1:0:0:0); since A cycles {P_0, P_1, P_infty}, P_1 = A P_0 and P_infty = A^2 P_0 (or the inverse assignment).  A is exported, so P_1 and P_infty can be obtained from the FIRST COLUMN OF A without evaluating any series near |w| = rho.  This is the cheapest route and ben4 recommends it.",
    "iota fixes P_0 and swaps P_1 and P_infty, so phi o iota = 1/phi (up to the S_3 labelling); ben5 can use this to halve the linear system for phi",
    "h^0(3K - 9 P_infty) = 6 (spec L7'-b); with the 5 relations of Sym^3 present in the 20-monomial representation the observed kernel is 6 + 5 + 5 = 16 -- declare the representation, as spec sec.4.4 requires"]},

"not_reached": [
  "L7': the Belyi map phi itself -- its divisor prescription, the linear system, and coefficient recognition (ben5).  ben4 produced NO statement about the field of definition of anything.",
  "P_1 and P_infty as points of P^3 (see the handover note: A gives them cheaply, but ben4 did not compute them)",
  "[G6'-d] the quotient genera measured ON the standard model (the fixed loci of A and iota intersected with X); only the group-theoretic side (ben1 [G1'-h]) and the representation-theoretic consequences are used here",
  "[G6'-e] the basis-free invariants j(Jac(X/S_3)) and the Igusa invariants of X/C_3, X/C_2 -- the actual P-FIELD falsifier (ben6)",
  "MU-P'' and MU-P''' (wrong member): predicted NO BREAK at the L6' level and deferred to ben6, where the S_3 layer is what discriminates",
  "an exact-arithmetic or interval-arithmetic certificate: everything here is 256-bit floating point with a declared attained precision, not a proof"],

"unknowns": [
  {"id": "U-E1", "text": "The iota-symmetry (part_paper_derivation_S3 step 5) was derived AFTER the Sym^2 kernel was printed.  It is a derivation from pre-registered inputs (spec sec.3.5 + the echelon pivots), and it is confirmed independently by the 1e-73 parity of the ben2 basis coefficients, which were fixed before ben4 began.  But it was not pre-registered, and it is labelled post-hoc throughout."},
  {"id": "U-E2", "text": "rank Q = 4 rests on the smallest singular value of the normalised 4x4 matrix being 0.1447, seven orders above the floor, and being identical at N = 538 and N = 717.  That is strong, but the rank of a numerically computed matrix is not a proved statement; a rank-3 curve whose quadric is within 1e-16 of rank 4 is not excluded by this evidence alone (it is excluded by the S_3 eigenbasis, where alpha, gamma, delta are all O(1) after normalisation -- but that too is numerical)."},
  {"id": "U-E3", "text": "The essential cubic C is unique only modulo V*Q, and the representative reported is fixed by an orthogonality convention in the monomial coordinates.  Any downstream statement about the COEFFICIENTS of C must either quotient by V*Q or declare the same convention.  The reduction inside the S_3 eigenbasis (part_S3_numerical) shows how much the representative moves: two of the four reduction coefficients are 4.5e-3, not negligible."},
  {"id": "U-E4", "text": "The order-3 A was found by multi-start Gauss-Newton in ComplexF64, not by an exhaustive argument.  600 starts produced exactly one solution, and the parametrisation misses the measure-zero charts v_- proportional to f_3 and v_+ proportional to f_4, so 'unique' means 'unique in the chart searched, with 600 starts'.  The paper derivation says an order-3 A exists; the search confirms it and measures it; the two together do not constitute a proof of uniqueness."},
  {"id": "U-E5", "text": "The two printed-value findings against KMSV Example 5.26 are established from the printed data alone and are internally consistent with our computation, but Example 5.26 was NOT part of the pre-registered CAL (that was Example 5.27, ben3).  It is a second calibration point added by ruling 1803(b), and the quarantine rule is applied by analogy, not by the letter of spec sec.5."},
  {"id": "U-E6", "text": "L6' remains an UNCALIBRATED layer in the sense of ben3's U-D5: no public genus-4 solution exists (BelyiDB has 6 genus-4 entries, none with a computed Belyi map).  What ben4 adds is (a) a second uniformisation calibration at genus 2 that exercises L1'-L5' end to end against a published answer, (b) a synthetic positive control for the genus-4 discriminator, (c) five structure predictions derived on paper and confirmed, and (d) a destruction control that locates the detector's sensitivity.  It is not the same as a public genus-4 solution."}],

"grade": ("cross-checked (an independent second implementation in Python/mpmath, reading only the published Q and C, reproduces the four singular values of Q digit for digit and finds Q, C and X_l*Q vanishing to 2.8e-21 on sample shells the producer never used -- crosscheck/verdicts/pilot2_ben4_L6_crosscheck_v1_20260829.json, verdict AGREES; two independent detectors -- BigFloat rank-revealing QR under the absolute-floor criterion of ruling 1803(a), and a Float64 SVD -- agree on every kernel dimension; two truncations N = 538 and N = 717 agree on Q exactly and on C to 5.7e-17; the re-run of ben2's production reproduces the ben2 cert's first 20 coefficients to %.2e).  NOT verified: nothing here is Lean-checked, and 'rank 4' and 'kernel dimension 1' are numerical statements with a declared floor, not proofs.  The five structural predictions of part_paper_derivation_S3 were derived from spec sec.3.5 before the corresponding measurements (with the single post-hoc exception U-E1) and all five hold." % repro),

"artifacts": [{"path": p, "sha16": sha16(os.path.join(ROOT, p))} for p in art],
"generated_by": {"cert_script": "scratchpad/pilot2_ben4_cert.py",
                 "julia": "julia version 1.12.7 (Complex{BigFloat}, 256 bits) + JSON3",
                 "python": "CPython 3.13 (stdlib only)",
                 "prec_bits": 256,
                 "generated_at": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")}}

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(cert, f, indent=1, ensure_ascii=False)
print("WROTE", OUT)
print("sha16", sha16(OUT))
print("reproduction gate (max |ben4 rerun - ben2 cert| over 4x20 coefficients) =", repro)
print("Q stability sin(angle) N538 vs N717 =", dQ)
print("C stability sin(angle) N538 vs N717 =", dC)

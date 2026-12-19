## scratchpad/koubou83_m3_l2_check_v1.g
## M3(E[4] レーン)独立照合 -- 著者分離(数学者の成果物は scratchpad/c83_m3_e4_lane_v1.md の
## 言明のみを参照。数学者のスクリプト scratchpad/m3_l2_probe_v*.g / m3_e4_field_numcheck_v1.py
## は未読・不使用)。
##
## DIR: 判定の独立照合 / FRAME: B3-gentle 窓 x E[4]
##
## 系譜: scratchpad/koubou83_c3lift_check_v1_2.g (自分自身の過去の独立照合器・C3-LIFT の
## mod-2 版)の B3/window/CorrectedShadows machinery をそのまま流用(自己系譜は再利用可・
## 数学者系譜は不可、という指示に従う)。今回は P/Phi(P) ではなく P^ab=P/[P,P] を対象に、
## mod-4 の行列(GL2(Z/4) 上、独立に選んだ基底)を明示的に計算する。
##
## 照合する5項目(発注どおり):
##  1. P^ab の不変量 = [4,4] (単に位数16でなく型も)
##  2. x^3,y^3,z^3 in [P,P]
##  3. theta_t (t=ker(Theta|H0)の生成元) の P^ab 上の作用行列 -- -I か 1+2O型の別 involution か
##  4. Weil canary: det(T_{m,f}|P^ab) = 2m+1 (mod 4) を全48 shadow で検査
##  5. 補助: Ad(x-bar) の det/trace/order/free-action・|Aut(Pab)|・|C(Ad x)|・|N(<Ad x>)|・
##     複素共役候補の det=-1・非可換
##
## 規律: 判定語(genuine/verified等)は書かない。UNKNOWNは一級。cross-checkedであってverified
## ではない。GAP出力共通則(gap_output_prelude.g)を先頭で読み込む。

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

t0Global := GAPLIB_WallElapsedMs();;

INPUT_DATA_SHA256    := "75905c604b83058ff6406f5c115bfa3325fd4424c98125750e49c2b76bbd35ec";;
INPUT_WBC_SHA256     := "aadf1afa5e1a171d10d0aa1f9657e823cad669b960e08da7b9e7618f2ea4f998";;
INPUT_GAPLIB_SHA256  := "f80eeeae71c4e39f8b3d62d997d18635f5ea8fb339a6d0578e834300ea4d4911";;
INPUT_PRELUDE_SHA256 := "2e4da671ad9d018be1bc6f2f387f0e1d597e87c2c0e807eef40aeef3b92deece";;
SCRIPT_PATH := "scratchpad/koubou83_m3_l2_check_v1.g";;
SCRIPT_RAW := StringFile(SCRIPT_PATH);;
if SCRIPT_RAW = fail then Error("cannot read checker source for runtime SHA: ", SCRIPT_PATH); fi;
SCRIPT_SHA256 := HexSHA256(SCRIPT_RAW);;

## ================= B3 = <a,b | aba=bab> setup (same reconstruction pattern as
## search/iso_census83_deep15_v1.g / scratchpad/koubou83_c3lift_check_v1_2.g -- own lineage,
## re-typed independently; mathematician's scratchpad not read) =================
BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;   # global bind for EvalString(word) -- DEEP15 words use bare a,b

## Mandatory regulation W-1 semantic gate (fail-closed, positive + negative canary) on the
## noncommutative B3 fixture. Paper products are translated anti-multiplicatively to raw/GAP
## order. (Verbatim re-derivation of the same gate as koubou83_c3lift_check_v1_2.g -- own prior
## independent checker, permitted to reuse per instructions.)
W1SemanticGate := function()
  local sigma2, x, y, f1, formerRawOrderError, correctLhs, correctRhs,
        formerLhs, positivePass, formerRejected, noncentralPass;
  sigma2 := gb;;  x := ga^2;;  y := gb^2;;
  # paper f1=y*x^-1 -> raw/GAP x^-1*y
  f1 := x^-1 * y;;
  formerRawOrderError := y * x^-1;;
  # paper f1^-1*sigma2*f1 -> raw f1*sigma2*f1^-1
  correctLhs := f1 * sigma2 * f1^-1;;
  # paper x*sigma2*x^-1 -> raw x^-1*sigma2*x
  correctRhs := x^-1 * sigma2 * x;;
  formerLhs := formerRawOrderError * sigma2 * formerRawOrderError^-1;;
  positivePass := (correctLhs = correctRhs);;
  formerRejected := (formerLhs <> correctRhs);;
  noncentralPass := (correctRhs <> sigma2);;
  if not (positivePass and formerRejected and noncentralPass) then
    Error("W-1 semantic gate failed: positive=", positivePass,
          " former_rejected=", formerRejected, " noncentral=", noncentralPass);
  fi;
  return rec(gate_id := "W-1/noncommutative-B3/nu-1/v1",
             word_convention_id := "W-1/paper-product-to-raw-reversed/v1",
             positive_identity_pass := positivePass,
             former_error_rejected := formerRejected,
             noncentral_fixture_pass := noncentralPass,
             overall_pass := positivePass and formerRejected and noncentralPass);;
end;;

W1_GATE := W1SemanticGate();;
if not W1_GATE.overall_pass then Error("W1_GATE overall_pass=false, aborting fail-closed"); fi;

BuildWindowFromWords := function(indexExpected, words)
  local genElts, N, idxOk, isNormal, hm, Gimg, isoQ, s1, s2;
  genElts := List(words, w -> EvalString(w));;
  N := Subgroup(B3, genElts);;
  idxOk := (Index(B3, N) = indexExpected);;
  isNormal := IsNormal(B3, N);;
  if not (idxOk and isNormal) then
    Error("BuildWindowFromWords: index/normality mismatch, idx_ok=", idxOk, " is_normal=", isNormal);
  fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return rec(s1 := s1, s2 := s2);;
end;;

## ================= (F2) window record: x=s1^2, y=s2^2, Delta=s1 s2 s1, delta=s1 s2, c=Delta^2 ===
MakeWindow := function(s1, s2)
  local xx, yy, DD, dd, cc, zz;
  xx := s1^2;  yy := s2^2;
  DD := AbstractProd([s1, s2, s1]);  dd := AbstractProd([s1, s2]);
  cc := DD^2;  zz := AbstractProd([xx, yy])^-1;
  return rec(s1 := s1, s2 := s2, x := xx, y := yy, Dlt := DD, dlt := dd, c := cc, z := zz,
             Bq := Group(s1, s2), PN := Group(xx, yy),
             Nord := Lcm(Order(xx), Order(yy), Order(cc)));
end;;

TT := function(W, g) return AbstractProd([W.dlt, g, W.dlt^-1]); end;;
TH := function(W, g) return AbstractProd([W.Dlt, g, W.Dlt^-1]); end;;
RtOf := function(W, m, f)
  local Wd;
  Wd := AbstractProd([W.y^m, f]);
  return AbstractProd([TT(W, TT(W, Wd)), TT(W, Wd), Wd]);
end;;

CorrectedShadows := function(W, charmingSet)
  local out, f, m, u;
  out := [];
  for f in Elements(DerivedSubgroup(W.PN)) do
    if AbstractProd([f, TH(W, f)]) <> Identity(W.Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m + 1;
      if RtOf(W, m, f) <> W.c^m then continue; fi;
      if Size(Group(W.x^u, AbstractProd([f^-1, W.y^u, f]))) <> Size(W.PN) then continue; fi;
      Add(out, [m, f]);
    od;
  od;
  return Set(out);
end;;

## ================= extract the 3 DEEP15 records (154161 x1, 154163 x2) =================
Read("search/iso_census83_deep15_data.g");;   # defines DEEP15 (producer asset, unmodified)
if Length(DEEP15) <> 15 then Error("DEEP15 length != 15, got ", Length(DEEP15)); fi;

Rec154161 := First(DEEP15, r -> r.id = [1152, 154161]);;
Recs154163 := Filtered(DEEP15, r -> r.id = [1152, 154163]);;
if Rec154161 = fail then Error("record [1152,154161] not found in DEEP15"); fi;
if Length(Recs154163) <> 2 then Error("expected exactly 2 records for [1152,154163], got ", Length(Recs154163)); fi;

## ================= mod-4 matrix arithmetic over an independently chosen (Z/4)^2 basis ========
DetMod4 := function(M) return (M[1][1]*M[2][2] - M[1][2]*M[2][1]) mod 4; end;;

MatMulMod4 := function(M1, M2)
  return [[ (M1[1][1]*M2[1][1] + M1[1][2]*M2[2][1]) mod 4, (M1[1][1]*M2[1][2] + M1[1][2]*M2[2][2]) mod 4 ],
          [ (M1[2][1]*M2[1][1] + M1[2][2]*M2[2][1]) mod 4, (M1[2][1]*M2[1][2] + M1[2][2]*M2[2][2]) mod 4 ]];;
end;;

MatEqMod4 := function(M1, M2)
  return (M1[1][1] mod 4) = (M2[1][1] mod 4) and (M1[1][2] mod 4) = (M2[1][2] mod 4)
     and (M1[2][1] mod 4) = (M2[2][1] mod 4) and (M1[2][2] mod 4) = (M2[2][2] mod 4);;
end;;

NegMod4 := function(M)
  return [[ (4 - M[1][1]) mod 4, (4 - M[1][2]) mod 4 ],
          [ (4 - M[2][1]) mod 4, (4 - M[2][2]) mod 4 ]];;
end;;

IDMOD4 := [[1,0],[0,1]];;

MatOrderMod4 := function(M)
  local cur, ord;
  cur := M;;  ord := 1;;
  while not MatEqMod4(cur, IDMOD4) do
    cur := MatMulMod4(cur, M);;
    ord := ord + 1;;
    if ord > 200 then Error("MatOrderMod4: order exceeds bound (M not invertible mod 4?), M=", M); fi;
  od;
  return ord;;
end;;

BuildGL2Z4 := function()
  local out, a2, b2, c2, d2, M, det;
  out := [];;
  for a2 in [0..3] do for b2 in [0..3] do for c2 in [0..3] do for d2 in [0..3] do
    M := [[a2,b2],[c2,d2]];;
    det := DetMod4(M);;
    if det mod 2 = 1 then Add(out, M); fi;
  od; od; od; od;
  return out;;
end;;

AppendTo("scratchpad/diag_progress.log", "before BuildGL2Z4 t=", GAPLIB_WallElapsedMs(), "\n");
GL2Z4 := BuildGL2Z4();;
AppendTo("scratchpad/diag_progress.log", "after BuildGL2Z4 len=", Length(GL2Z4), " t=", GAPLIB_WallElapsedMs(), "\n");
if Length(GL2Z4) <> 96 then Error("BuildGL2Z4 size mismatch, expected 96 got ", Length(GL2Z4)); fi;

MatInverseMod4 := function(M)
  local X;
  for X in GL2Z4 do
    if MatEqMod4(MatMulMod4(M, X), IDMOD4) then return X; fi;
  od;
  Error("MatInverseMod4: no inverse found, M=", M);
end;;

## ================= P^ab construction (independent of Phi(P): quotient by [P,P]) ===============
FindBasisZ4Z4 := function(Pab)
  local elems, ord4, g1, g2;
  elems := Elements(Pab);;
  ord4 := Filtered(elems, e -> Order(e) = 4);;
  for g1 in ord4 do
    for g2 in ord4 do
      if Size(Subgroup(Pab, [g1, g2])) = 16 and
         Size(Intersection(Subgroup(Pab, [g1]), Subgroup(Pab, [g2]))) = 1 then
        return [g1, g2];;
      fi;
    od;
  od;
  Error("FindBasisZ4Z4: no independent (Z/4)^2 generator pair found -- Pab may not be (Z/4)^2");
end;;

ExponentsInBasis := function(elt, g1, g2)
  local a2, b2;
  for a2 in [0..3] do
    for b2 in [0..3] do
      if g1^a2 * g2^b2 = elt then return [a2, b2]; fi;
    od;
  od;
  Error("ExponentsInBasis: no representation found for elt=", elt);
end;;

## action of a P-endomorphism (given as GAP function P-elt -> P-elt, already checked to
## preserve P and descend to Pab) expressed as a 2x2 matrix mod 4 in the (g1,g2) basis.
## fromPabPc/toPabPc are the boundary conversions PabPc <-> P (see perf note below);
## g1,g2 live in PabPc so all comparisons (ExponentsInBasis) are cheap.
GetActionMatrix := function(fromPabPc, toPabPc, g1, g2, actionFn)
  local preim1, preim2, img1, img2, col1, col2;
  preim1 := fromPabPc(g1);;
  preim2 := fromPabPc(g2);;
  img1 := toPabPc(actionFn(preim1));;
  img2 := toPabPc(actionFn(preim2));;
  col1 := ExponentsInBasis(img1, g1, g2);;
  col2 := ExponentsInBasis(img2, g1, g2);;
  return [[col1[1], col2[1]], [col1[2], col2[2]]];;
end;;

## ================= per-window structural measurement (M1, M2, Ad(x-bar) matrix) ===============
StructMeasure := function(W, label)
  local G, P, PP, natMap, Pab, isoPabPc, PabPc, fromPabPc, toPabPc,
        invariants, basis, g1, g2, x3, y3, z3,
        x3inPP, y3inPP, z3inPP, nclX3Y3Z3, ncl_eq_PP, A, fixedNontrivial,
        v1, v2, fixedCount, Av, sizeP, sizePP, sizePab;
  G := W.PN;;
  P := DerivedSubgroup(G);;
  PP := DerivedSubgroup(P);;
  sizeP := Size(P);;  sizePP := Size(PP);;
  natMap := NaturalHomomorphismByNormalSubgroup(P, PP);;
  Pab := Image(natMap);;
  sizePab := Size(Pab);;
  # perf note: Pab inherits P's (large-degree, ~1152) permutation representation via natMap,
  # which makes raw Pab element comparisons/subgroup-ops extremely slow (measured: minutes for
  # what should be a sub-second computation -- see scratchpad/diag_m3_timing_v1.g). Re-encode
  # into a PcGroup (natural for a (Z/4)^2 2-group) and do ALL Pab-side arithmetic there; only
  # the two boundary conversions touch the expensive representation, once per matrix column.
  isoPabPc := IsomorphismPcGroup(Pab);;
  PabPc := Image(isoPabPc);;
  fromPabPc := function(q) return PreImagesRepresentative(natMap, PreImagesRepresentative(isoPabPc, q)); end;;
  toPabPc := function(p) return Image(isoPabPc, Image(natMap, p)); end;;
  invariants := AbelianInvariants(PabPc);;
  basis := FindBasisZ4Z4(PabPc);;
  g1 := basis[1];;  g2 := basis[2];;

  # M2: x^3,y^3,z^3 in [P,P]; normal closure (in G) of {x^3,y^3,z^3} = [P,P]
  x3 := W.x^3;;  y3 := W.y^3;;  z3 := W.z^3;;
  x3inPP := x3 in PP;;  y3inPP := y3 in PP;;  z3inPP := z3 in PP;;
  nclX3Y3Z3 := NormalClosure(G, Subgroup(G, [x3, y3, z3]));;
  ncl_eq_PP := (nclX3Y3Z3 = PP);;

  # Ad(x-bar) matrix on Pab (raw GAP conjugation p -> x*p*x^-1)
  A := GetActionMatrix(fromPabPc, toPabPc, g1, g2, p -> W.x * p * W.x^-1);;

  # fixed nontrivial points of A mod 4 (brute force over 16 vectors)
  fixedCount := 0;;
  for v1 in [0..3] do
    for v2 in [0..3] do
      if not (v1 = 0 and v2 = 0) then
        Av := [ (A[1][1]*v1 + A[1][2]*v2) mod 4, (A[2][1]*v1 + A[2][2]*v2) mod 4 ];;
        if Av[1] = v1 and Av[2] = v2 then fixedCount := fixedCount + 1; fi;
      fi;
    od;
  od;

  return rec(label := label, W := W, G := G, P := P, PP := PP, natMap := natMap, Pab := Pab,
             isoPabPc := isoPabPc, PabPc := PabPc, fromPabPc := fromPabPc, toPabPc := toPabPc,
             g_order := Size(G), p_size := sizeP, pp_size := sizePP, pab_size := sizePab,
             abelian_invariants := invariants,
             is_4_4 := (invariants = [4,4]),
             basis_g1 := g1, basis_g2 := g2,
             x3_in_PP := x3inPP, y3_in_PP := y3inPP, z3_in_PP := z3inPP,
             ncl_x3y3z3_size := Size(nclX3Y3Z3), ncl_eq_PP := ncl_eq_PP,
             A_matrix := A, A_det := DetMod4(A), A_trace := (A[1][1]+A[2][2]) mod 4,
             A_order := MatOrderMod4(A), A_fixed_nontrivial_count := fixedCount);;
end;;

## ================= full-48-shadow sweep: Weil canary + Psi(image/kernel) + Theta_ab(H0/t) =====
ShadowSweep := function(SM, label)
  local charmingSet, corr, m, f, u, psi, actionFn, M, det, weilOk, row, rows,
        distinctMats, seen, isNew, mm, kerChiRows, h0Rows, kerChiSize, h0Size,
        distinctH0, distinctKerChi, tCandidates, tRow, tMatrix, tOrder2Count,
        targetSet, kerChiMatchesTarget, allImageMats, kernelCount, weilPassCount,
        complexConjCandidates, cc;
  charmingSet := Filtered([0 .. SM.W.Nord - 1], mm2 -> Gcd(2*mm2 + 1, SM.W.Nord) = 1);;
  corr := CorrectedShadows(SM.W, charmingSet);;

  rows := [];;
  AppendTo("scratchpad/diag_progress.log", label, " corr computed, size=", Length(corr),
           " t=", GAPLIB_WallElapsedMs(), "\n");
  for row in corr do
    m := row[1];;  f := row[2];;  u := 2*m + 1;;
    psi := GroupHomomorphismByImages(SM.W.PN, SM.W.PN, [SM.W.x, SM.W.y],
             [SM.W.x^u, AbstractProd([f^-1, SM.W.y^u, f])]);;
    if psi = fail then
      Add(rows, rec(m := m, f_order := Order(f), well_defined := false));;
      AppendTo("scratchpad/diag_progress.log", "  row ", Length(rows), " psi=fail t=", GAPLIB_WallElapsedMs(), "\n");
      continue;;
    fi;
    if Image(psi, SM.P) <> SM.P then
      Add(rows, rec(m := m, f_order := Order(f), well_defined := true, preserves_P := false));;
      AppendTo("scratchpad/diag_progress.log", "  row ", Length(rows), " preserves_P=false t=", GAPLIB_WallElapsedMs(), "\n");
      continue;;
    fi;
    actionFn := function(p) return Image(psi, p); end;;
    M := GetActionMatrix(SM.fromPabPc, SM.toPabPc, SM.basis_g1, SM.basis_g2, actionFn);;
    det := DetMod4(M);;
    weilOk := (det = (2*m + 1) mod 4);;
    Add(rows, rec(m := m, f := f, f_order := Order(f), well_defined := true, preserves_P := true,
                   matrix := M, det := det, weil_ok := weilOk));;
    AppendTo("scratchpad/diag_progress.log", "  row ", Length(rows), " m=", m, " done t=", GAPLIB_WallElapsedMs(), "\n");
  od;

  # sanity: shadow_total should be 48
  if Length(corr) <> 48 then Error("ShadowSweep: expected 48 corrected shadows, got ", Length(corr)); fi;
  if ForAny(rows, r -> (not IsBound(r.well_defined)) or (not r.well_defined)
                     or (not IsBound(r.preserves_P)) or (not r.preserves_P)) then
    Error("ShadowSweep: some shadow failed well-defined/preserves-P check -- cannot compute matrix for all 48");
  fi;

  weilPassCount := Length(Filtered(rows, r -> r.weil_ok));;

  # Psi(GT(N)) image/kernel over all 48
  allImageMats := [];;
  for row in rows do
    isNew := true;;
    for M in allImageMats do
      if MatEqMod4(M, row.matrix) then isNew := false; break; fi;
    od;
    if isNew then Add(allImageMats, row.matrix); fi;
  od;
  kernelCount := Length(Filtered(rows, r -> MatEqMod4(r.matrix, IDMOD4)));;

  # ker(chi_vir): (2m+1) mod Nord = 1 mod Nord  (m-modulus vs u-modulus trap handled via literal
  # modular arithmetic, not assumed -- Nord even here so this is m=0 AND m=Nord/2, not m=0 only)
  kerChiRows := Filtered(rows, r -> (2*r.m + 1) mod SM.W.Nord = 1 mod SM.W.Nord);;
  kerChiSize := Length(kerChiRows);;
  h0Rows := Filtered(kerChiRows, r -> r.m = 0);;
  h0Size := Length(h0Rows);;

  # M4: distinct matrices within H0 (injectivity of Theta_ab|H0) and within full ker(chi_vir)
  distinctH0 := [];;
  for row in h0Rows do
    isNew := true;;
    for M in distinctH0 do if MatEqMod4(M, row.matrix) then isNew := false; break; fi; od;
    if isNew then Add(distinctH0, row.matrix); fi;
  od;
  distinctKerChi := [];;
  for row in kerChiRows do
    isNew := true;;
    for M in distinctKerChi do if MatEqMod4(M, row.matrix) then isNew := false; break; fi; od;
    if isNew then Add(distinctKerChi, row.matrix); fi;
  od;

  # theta_t: within H0 (m=0 slice), the unique matrix of order exactly 2 (matches order of t as
  # abstract H0-element, granted Theta_ab|H0 injective -- checked above via distinctH0 size)
  tCandidates := Filtered(distinctH0, M -> MatOrderMod4(M) = 2);;

  # target set {I, A, A^2, -I, -A, -A^2} for Theta_ab(ker chi_vir)
  targetSet := [ IDMOD4, SM.A_matrix, MatMulMod4(SM.A_matrix, SM.A_matrix),
                 NegMod4(IDMOD4), NegMod4(SM.A_matrix), NegMod4(MatMulMod4(SM.A_matrix, SM.A_matrix)) ];;
  kerChiMatchesTarget := ForAll(distinctKerChi, M -> ForAny(targetSet, T -> MatEqMod4(M, T)))
                     and ForAll(targetSet, T -> ForAny(distinctKerChi, M -> MatEqMod4(M, T)));;

  # complex-conjugation-type canary: any shadow (over all 48) with det = -1 (=3 mod 4) that does
  # NOT commute with A
  complexConjCandidates := [];;
  for row in rows do
    if row.det = 3 and not MatEqMod4(MatMulMod4(row.matrix, SM.A_matrix), MatMulMod4(SM.A_matrix, row.matrix)) then
      Add(complexConjCandidates, row);;
    fi;
  od;

  return rec(label := label, shadow_total := Length(corr),
             weil_pass_count := weilPassCount, weil_total := Length(rows),
             psi_image_size := Length(allImageMats), psi_kernel_size := kernelCount,
             ker_chi_vir_size := kerChiSize, h0_size := h0Size,
             distinct_h0_matrix_count := Length(distinctH0),
             distinct_ker_chi_matrix_count := Length(distinctKerChi),
             theta_ab_kerchi_matches_target6 := kerChiMatchesTarget,
             t_order2_candidate_count := Length(tCandidates),
             t_matrix := tCandidates, # should be exactly one element
             complex_conj_candidates := complexConjCandidates,
             rows := rows);;
end;;

## ================= GL2Z4 auxiliary group-theoretic quantities (M6) =============================
GL2Z4Aux := function(A)
  local centralizer, cyclicA, ord, cur, i, normalizer, X, Xinv, conj, inCyclic, T;
  centralizer := Filtered(GL2Z4, X -> MatEqMod4(MatMulMod4(X, A), MatMulMod4(A, X)));;
  ord := MatOrderMod4(A);;
  cyclicA := [ IDMOD4 ];;
  cur := A;;
  for i in [1 .. ord - 1] do Add(cyclicA, cur); cur := MatMulMod4(cur, A); od;
  normalizer := [];;
  for X in GL2Z4 do
    Xinv := MatInverseMod4(X);;
    conj := MatMulMod4(MatMulMod4(X, A), Xinv);;
    inCyclic := ForAny(cyclicA, T -> MatEqMod4(T, conj));;
    if inCyclic then Add(normalizer, X); fi;
  od;
  return rec(aut_pab_size := Length(GL2Z4), centralizer_size := Length(centralizer),
             cyclic_A_size := Length(cyclicA), normalizer_size := Length(normalizer));;
end;;

## ================= build the three window records and run the sweep ============================
Print("############################################################\n");
Print("# koubou83_m3_l2_check_v1.g -- M3(E[4]) independent cross-check of (M1)-(M6)\n");
Print("############################################################\n");

S154161 := BuildWindowFromWords(Rec154161.index, Rec154161.words);;
Wwin154161 := MakeWindow(S154161.s1, S154161.s2);;
S154163a := BuildWindowFromWords(Recs154163[1].index, Recs154163[1].words);;
Wwin154163a := MakeWindow(S154163a.s1, S154163a.s2);;
S154163b := BuildWindowFromWords(Recs154163[2].index, Recs154163[2].words);;
Wwin154163b := MakeWindow(S154163b.s1, S154163b.s2);;

## PIN assertions (fail-closed, §1.1 structural pins) -- generator-type pin before any downstream use
if Size(Wwin154161.PN) <> 192 then Error("PIN: |G| != 192 for 154161"); fi;
if Size(Wwin154163a.PN) <> 192 then Error("PIN: |G| != 192 for 154163a"); fi;
if Size(Wwin154163b.PN) <> 192 then Error("PIN: |G| != 192 for 154163b"); fi;
if Wwin154161.Nord <> 12 or Wwin154163a.Nord <> 12 or Wwin154163b.Nord <> 12 then
  Error("PIN: N_ord != 12");
fi;

AppendTo("scratchpad/diag_progress.log", "starting SM_154161 t=", GAPLIB_WallElapsedMs(), "\n");
SM_154161  := StructMeasure(Wwin154161,  "1152-154161");;
AppendTo("scratchpad/diag_progress.log", "done SM_154161 t=", GAPLIB_WallElapsedMs(), "\n");
SM_154163a := StructMeasure(Wwin154163a, "1152-154163a");;
AppendTo("scratchpad/diag_progress.log", "done SM_154163a t=", GAPLIB_WallElapsedMs(), "\n");
SM_154163b := StructMeasure(Wwin154163b, "1152-154163b");;
AppendTo("scratchpad/diag_progress.log", "done SM_154163b t=", GAPLIB_WallElapsedMs(), "\n");

## PIN: |P|=64, |[P,P]|=4, |P^ab|=16 and type [4,4]
if SM_154161.p_size <> 64 or SM_154163a.p_size <> 64 or SM_154163b.p_size <> 64 then
  Error("PIN: |P| != 64");
fi;
if SM_154161.pp_size <> 4 or SM_154163a.pp_size <> 4 or SM_154163b.pp_size <> 4 then
  Error("PIN: |[P,P]| != 4");
fi;
if not (SM_154161.is_4_4 and SM_154163a.is_4_4 and SM_154163b.is_4_4) then
  Error("PIN: P^ab abelian invariants != [4,4] in some record");
fi;

Print("\n=== (M1)/(M2) structural measurement ===\n");
for row in [SM_154161, SM_154163a, SM_154163b] do
  Print("  [", row.label, "] |G|=", row.g_order, " |P|=", row.p_size, " |[P,P]|=", row.pp_size,
        " |P^ab|=", row.pab_size, " invariants=", row.abelian_invariants,
        " x3,y3,z3 in [P,P]: ", [row.x3_in_PP, row.y3_in_PP, row.z3_in_PP],
        " <x3,y3,z3>^G = [P,P]: ", row.ncl_eq_PP,
        " Ad(x) matrix=", row.A_matrix, " det=", row.A_det, " trace=", row.A_trace,
        " order=", row.A_order, " fixed(nontrivial)=", row.A_fixed_nontrivial_count, "\n");
od;

SS_154161  := ShadowSweep(SM_154161,  "1152-154161");;
SS_154163a := ShadowSweep(SM_154163a, "1152-154163a");;
SS_154163b := ShadowSweep(SM_154163b, "1152-154163b");;

Print("\n=== full-48 shadow sweep ===\n");
for row in [SS_154161, SS_154163a, SS_154163b] do
  Print("  [", row.label, "] shadow_total=", row.shadow_total,
        " weil_pass=", row.weil_pass_count, "/", row.weil_total,
        " psi_image_size=", row.psi_image_size, " psi_kernel_size=", row.psi_kernel_size,
        " ker_chi_vir_size=", row.ker_chi_vir_size, " h0_size=", row.h0_size,
        " distinct_h0=", row.distinct_h0_matrix_count,
        " distinct_kerchi=", row.distinct_ker_chi_matrix_count,
        " kerchi_matches_target6=", row.theta_ab_kerchi_matches_target6,
        " t_candidates=", row.t_matrix, "\n");
od;

Aux_154161  := GL2Z4Aux(SM_154161.A_matrix);;
Aux_154163a := GL2Z4Aux(SM_154163a.A_matrix);;
Aux_154163b := GL2Z4Aux(SM_154163b.A_matrix);;

Print("\n=== GL2(Z/4) auxiliary quantities (M6) ===\n");
for row in [[Aux_154161,"1152-154161"],[Aux_154163a,"1152-154163a"],[Aux_154163b,"1152-154163b"]] do
  Print("  [", row[2], "] |Aut(Pab)|=", row[1].aut_pab_size,
        " |C(AdX)|=", row[1].centralizer_size, " |<AdX>|=", row[1].cyclic_A_size,
        " |N(<AdX>)|=", row[1].normalizer_size, "\n");
od;

## ================= JSON assembly =================
JMat := function(M) return Concatenation("[[", String(M[1][1]), ",", String(M[1][2]), "],[",
                                          String(M[2][1]), ",", String(M[2][2]), "]]"); end;;

JMatList := function(ms) return JArr(List(ms, JMat)); end;;

JStructRow := function(r)
  return Concatenation("{",
    "\"label\":", JStr(r.label), ",",
    "\"g_order\":", String(r.g_order), ",",
    "\"p_size\":", String(r.p_size), ",",
    "\"pp_size_[P,P]\":", String(r.pp_size), ",",
    "\"pab_size\":", String(r.pab_size), ",",
    "\"abelian_invariants\":", JArr(List(r.abelian_invariants, String)), ",",
    "\"is_4_4\":", JB(r.is_4_4), ",",
    "\"x3_in_PP\":", JB(r.x3_in_PP), ",",
    "\"y3_in_PP\":", JB(r.y3_in_PP), ",",
    "\"z3_in_PP\":", JB(r.z3_in_PP), ",",
    "\"ncl_x3y3z3_size\":", String(r.ncl_x3y3z3_size), ",",
    "\"ncl_eq_PP\":", JB(r.ncl_eq_PP), ",",
    "\"A_matrix_ad_xbar\":", JMat(r.A_matrix), ",",
    "\"A_det\":", String(r.A_det), ",",
    "\"A_trace\":", String(r.A_trace), ",",
    "\"A_order\":", String(r.A_order), ",",
    "\"A_fixed_nontrivial_count\":", String(r.A_fixed_nontrivial_count),
    "}");;
end;;

JComplexConjCandidate := function(row)
  return Concatenation("{",
    "\"m\":", String(row.m), ",",
    "\"f_order\":", String(row.f_order), ",",
    "\"matrix\":", JMat(row.matrix), ",",
    "\"det\":", String(row.det), "}");;
end;;

JShadowRow := function(r)
  return Concatenation("{",
    "\"label\":", JStr(r.label), ",",
    "\"shadow_total\":", String(r.shadow_total), ",",
    "\"weil_pass_count\":", String(r.weil_pass_count), ",",
    "\"weil_total\":", String(r.weil_total), ",",
    "\"weil_canary_all_pass\":", JB(r.weil_pass_count = r.weil_total and r.weil_total = 48), ",",
    "\"psi_image_size\":", String(r.psi_image_size), ",",
    "\"psi_kernel_size\":", String(r.psi_kernel_size), ",",
    "\"ker_chi_vir_size\":", String(r.ker_chi_vir_size), ",",
    "\"h0_size\":", String(r.h0_size), ",",
    "\"distinct_h0_matrix_count\":", String(r.distinct_h0_matrix_count), ",",
    "\"h0_injective\":", JB(r.distinct_h0_matrix_count = r.h0_size), ",",
    "\"distinct_ker_chi_matrix_count\":", String(r.distinct_ker_chi_matrix_count), ",",
    "\"theta_ab_kerchi_matches_target6\":", JB(r.theta_ab_kerchi_matches_target6), ",",
    "\"t_order2_candidate_count\":", String(r.t_order2_candidate_count), ",",
    "\"t_matrix_candidates\":", JMatList(r.t_matrix), ",",
    "\"t_is_minus_identity\":", JB(Length(r.t_matrix) = 1 and MatEqMod4(r.t_matrix[1], [[3,0],[0,3]])), ",",
    "\"complex_conj_candidates\":[", JoinC(List(r.complex_conj_candidates, JComplexConjCandidate), ","), "]",
    "}");;
end;;

JAuxRow := function(label, a2)
  return Concatenation("{",
    "\"label\":", JStr(label), ",",
    "\"aut_pab_size\":", String(a2.aut_pab_size), ",",
    "\"centralizer_ad_xbar_size\":", String(a2.centralizer_size), ",",
    "\"cyclic_ad_xbar_size\":", String(a2.cyclic_A_size), ",",
    "\"normalizer_cyclic_ad_xbar_size\":", String(a2.normalizer_size),
    "}");;
end;;

allRecordsAgree := function()
  local invs, x3s, y3s, z3s, adOrders, adDets, adTraces, adFixed, tIsMinusI, weilAllPass,
        h0Inj, kerChiMatch, kerChiSizes, h0Sizes, imgSizes, kerSizes;
  invs := [SM_154161.abelian_invariants, SM_154163a.abelian_invariants, SM_154163b.abelian_invariants];;
  x3s := [SM_154161.x3_in_PP, SM_154163a.x3_in_PP, SM_154163b.x3_in_PP];;
  y3s := [SM_154161.y3_in_PP, SM_154163a.y3_in_PP, SM_154163b.y3_in_PP];;
  z3s := [SM_154161.z3_in_PP, SM_154163a.z3_in_PP, SM_154163b.z3_in_PP];;
  adOrders := [SM_154161.A_order, SM_154163a.A_order, SM_154163b.A_order];;
  adDets := [SM_154161.A_det, SM_154163a.A_det, SM_154163b.A_det];;
  adTraces := [SM_154161.A_trace, SM_154163a.A_trace, SM_154163b.A_trace];;
  adFixed := [SM_154161.A_fixed_nontrivial_count, SM_154163a.A_fixed_nontrivial_count, SM_154163b.A_fixed_nontrivial_count];;
  tIsMinusI := [ Length(SS_154161.t_matrix)=1 and MatEqMod4(SS_154161.t_matrix[1],[[3,0],[0,3]]),
                 Length(SS_154163a.t_matrix)=1 and MatEqMod4(SS_154163a.t_matrix[1],[[3,0],[0,3]]),
                 Length(SS_154163b.t_matrix)=1 and MatEqMod4(SS_154163b.t_matrix[1],[[3,0],[0,3]]) ];;
  weilAllPass := [ SS_154161.weil_pass_count=48, SS_154163a.weil_pass_count=48, SS_154163b.weil_pass_count=48 ];;
  h0Inj := [ SS_154161.distinct_h0_matrix_count = SS_154161.h0_size,
             SS_154163a.distinct_h0_matrix_count = SS_154163a.h0_size,
             SS_154163b.distinct_h0_matrix_count = SS_154163b.h0_size ];;
  kerChiMatch := [ SS_154161.theta_ab_kerchi_matches_target6, SS_154163a.theta_ab_kerchi_matches_target6,
                    SS_154163b.theta_ab_kerchi_matches_target6 ];;
  kerChiSizes := [ SS_154161.ker_chi_vir_size, SS_154163a.ker_chi_vir_size, SS_154163b.ker_chi_vir_size ];;
  h0Sizes := [ SS_154161.h0_size, SS_154163a.h0_size, SS_154163b.h0_size ];;
  imgSizes := [ SS_154161.psi_image_size, SS_154163a.psi_image_size, SS_154163b.psi_image_size ];;
  kerSizes := [ SS_154161.psi_kernel_size, SS_154163a.psi_kernel_size, SS_154163b.psi_kernel_size ];;
  return rec(
    invariants_all_4_4 := ForAll(invs, v -> v = [4,4]),
    x3_all_true := ForAll(x3s, v -> v = true), y3_all_true := ForAll(y3s, v -> v = true),
    z3_all_true := ForAll(z3s, v -> v = true),
    ad_order_all_3 := ForAll(adOrders, v -> v = 3), ad_det_all_1 := ForAll(adDets, v -> v = 1),
    ad_trace_all_3 := ForAll(adTraces, v -> v = 3), ad_fixed_all_0 := ForAll(adFixed, v -> v = 0),
    t_is_minus_identity_all := ForAll(tIsMinusI, v -> v = true),
    weil_canary_all_48_all_records := ForAll(weilAllPass, v -> v = true),
    h0_injective_all := ForAll(h0Inj, v -> v = true),
    theta_ab_kerchi_matches_target6_all := ForAll(kerChiMatch, v -> v = true),
    ker_chi_vir_size_all_12 := ForAll(kerChiSizes, v -> v = 12),
    h0_size_all_6 := ForAll(h0Sizes, v -> v = 6),
    psi_image_size_values := imgSizes, psi_kernel_size_values := kerSizes);;
end;;

AGREE := allRecordsAgree();;

Print("\n=== 3-record agreement summary ===\n");
Print("  ", AGREE, "\n");

## ================= write cert JSON =================
out := Concatenation(
  "{",
  "\"schema\":\"shadow-atelier/koubou83_m3_l2_indepcheck_v1\",",
  "\"dir_frame_tag\":\"DIR: \\u5224\\u5b9a\\u306e\\u72ec\\u7acb\\u7167\\u5408 / FRAME: B\\u2083-gentle \\u7a93 \\u00d7 E[4]\",",
  "\"authority\":\"scratchpad/c83_m3_e4_lane_v1.md (\\u8a00\\u660e\\u306e\\u307f\\u53c2\\u7167\\u3002\\u6570\\u5b66\\u8005\\u306e\\u30b9\\u30af\\u30ea\\u30d7\\u30c8 scratchpad/m3_l2_probe_v*.g / m3_e4_field_numcheck_v1.py \\u306f\\u672a\\u8aad\\u30fb\\u4e0d\\u4f7f\\u7528 -- \\u8457\\u8005\\u5206\\u96e2)\",",
  "\"lineage_note\":\"scratchpad/koubou83_c3lift_check_v1_2.g (\\u81ea\\u5206\\u81ea\\u8eab\\u306e\\u904e\\u53bb\\u306e\\u72ec\\u7acb\\u7167\\u5408\\u5668) \\u306e window/CorrectedShadows machinery \\u3092\\u81ea\\u5df1\\u7cfb\\u8b5c\\u3068\\u3057\\u3066\\u6d41\\u7528\\u3057\\u3001P/Phi(P) \\u3067\\u306f\\u306a\\u304f P^ab=P/[P,P] \\u3092 GL2(Z/4) \\u306e\\u884c\\u5217\\u3067\\u72ec\\u7acb\\u306b\\u8868\\u73fe\\u3057\\u3066\\u518d\\u8a08\\u7b97\\u3057\\u305f\\u3002\",",
  "\"note\":\"raw measurement only. \\u5224\\u5b9a\\u8a9e\\u306f\\u4e00\\u5207\\u66f8\\u304b\\u306a\\u3044\\u3002UNKNOWN\\u306f\\u4e00\\u7d1a\\u306e\\u7d50\\u679c\\u3002cross-checked \\u3067\\u3042\\u3063\\u3066 verified \\u3067\\u306f\\u306a\\u3044\\u3002\",",
  "\"gap_version\":", JStr(GAPInfo.Version), ",",
  "\"provenance\":{",
    "\"input_data_file\":\"search/iso_census83_deep15_data.g\",",
    "\"input_data_sha256\":", JStr(INPUT_DATA_SHA256), ",",
    "\"input_week3_battery_common_sha256\":", JStr(INPUT_WBC_SHA256), ",",
    "\"input_gaplib_common_sha256\":", JStr(INPUT_GAPLIB_SHA256), ",",
    "\"input_prelude_sha256\":", JStr(INPUT_PRELUDE_SHA256), ",",
    "\"script_path\":", JStr(SCRIPT_PATH), ",",
    "\"script_sha256\":", JStr(SCRIPT_SHA256),
  "},",
  "\"w1_semantic_gate\":{",
    "\"gate_id\":", JStr(W1_GATE.gate_id), ",",
    "\"positive_identity_pass\":", JB(W1_GATE.positive_identity_pass), ",",
    "\"former_error_rejected\":", JB(W1_GATE.former_error_rejected), ",",
    "\"noncentral_fixture_pass\":", JB(W1_GATE.noncentral_fixture_pass), ",",
    "\"overall_pass\":", JB(W1_GATE.overall_pass),
  "},",
  "\"ad_convention\":{",
    "\"paper_ad_x(u)\":\"x*u*x^-1\",",
    "\"gap_power_convention\":\"u^x = x^-1*u*x\",",
    "\"implementation_A_matrix_definition\":\"raw GAP conjugation p -> x*p*x^-1 (= paper Ad(x)), expressed as a 2x2 matrix mod 4 in an independently chosen (Z/4)^2 basis (g1,g2) of P^ab via ExponentsInBasis\",",
    "\"basis_choice_is_arbitrary\":true,",
    "\"invariant_under_basis_choice\":\"det/trace/order/fixed-point-count and the boolean t_is_minus_identity are basis-independent; the literal matrix entries are basis-dependent\"",
  "},",
  "\"task1_struct_measurement\":[",
    JStructRow(SM_154161), ",", JStructRow(SM_154163a), ",", JStructRow(SM_154163b),
  "],",
  "\"task2_shadow_sweep\":[",
    JShadowRow(SS_154161), ",", JShadowRow(SS_154163a), ",", JShadowRow(SS_154163b),
  "],",
  "\"task3_gl2z4_aux\":[",
    JAuxRow("1152-154161", Aux_154161), ",", JAuxRow("1152-154163a", Aux_154163a), ",",
    JAuxRow("1152-154163b", Aux_154163b),
  "],",
  "\"three_record_agreement\":{",
    "\"invariants_all_4_4\":", JB(AGREE.invariants_all_4_4), ",",
    "\"x3_all_true\":", JB(AGREE.x3_all_true), ",",
    "\"y3_all_true\":", JB(AGREE.y3_all_true), ",",
    "\"z3_all_true\":", JB(AGREE.z3_all_true), ",",
    "\"ad_order_all_3\":", JB(AGREE.ad_order_all_3), ",",
    "\"ad_det_all_1\":", JB(AGREE.ad_det_all_1), ",",
    "\"ad_trace_all_3\":", JB(AGREE.ad_trace_all_3), ",",
    "\"ad_fixed_all_0\":", JB(AGREE.ad_fixed_all_0), ",",
    "\"t_is_minus_identity_all\":", JB(AGREE.t_is_minus_identity_all), ",",
    "\"weil_canary_all_48_all_records\":", JB(AGREE.weil_canary_all_48_all_records), ",",
    "\"h0_injective_all\":", JB(AGREE.h0_injective_all), ",",
    "\"theta_ab_kerchi_matches_target6_all\":", JB(AGREE.theta_ab_kerchi_matches_target6_all), ",",
    "\"ker_chi_vir_size_all_12\":", JB(AGREE.ker_chi_vir_size_all_12), ",",
    "\"h0_size_all_6\":", JB(AGREE.h0_size_all_6), ",",
    "\"psi_image_size_values\":", JArr(List(AGREE.psi_image_size_values, String)), ",",
    "\"psi_kernel_size_values\":", JArr(List(AGREE.psi_kernel_size_values, String)),
  "},",
  "\"elapsed_wall_ms\":", String(GAPLIB_WallElapsedMs() - t0Global),
  "}"
);;

WriteFile("search/certs/koubou83_m3_l2_indepcheck_v1_20260823.json", out);;
Print("\nWrote search/certs/koubou83_m3_l2_indepcheck_v1_20260823.json\n");
Print("KOUBOU83_M3_L2_INDEPCHECK_V1_DONE\n");
QUIT;

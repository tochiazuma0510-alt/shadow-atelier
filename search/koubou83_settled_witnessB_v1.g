# search/koubou83_settled_witnessB_v1.g -- rerun the [Q4-DENOM]-style GT^settled
# pipeline (search/q4_denom_v1.g) with witness B's seed pair substituted for
# witness A's, per commander instruction 2026-08-22 (koubou83 parallel-lines
# task, mathematician design): "trace-283 witness の核の窓で GT^settled を測る".
#
# Witness A (trace-353, existing N'): seed ahat=[[483,28],[59,208]],
#   bhat=[[245,158],[69,445]] -- used unchanged in search/q4_denom_v1.g.
# Witness B (trace-283, new window N''): seed from
#   search/certs/w691_gen23_witness_v1_20260812.json, label H_2:
#   a=[[608,300],[364,83]], b=[[192,158],[6,498]].
#
# Everything downstream (DiagMod normalization, Hensel lift to p^2, the
# lifted sigma1/sigma2/xbar/ybar, the D-1..D-4 settled-layer pipeline) is
# STRUCTURALLY IDENTICAL to q4_denom_v1.g -- only the seed (ahat,bhat) input
# differs. The hardcoded xbarOk assertion (which pinned witness A's specific
# reconstructed value) is REMOVED here since witness B necessarily gives a
# DIFFERENT xbar -- the new value is printed/recorded instead of asserted
# against the old one.

SizeScreen([4096, 0]);;
Read("search/gaplib_common.g");;
Read("search/probe/wac_v1/gap_output_prelude.g");;

PF := function(b) if b then return "PASS"; else return "FAIL"; fi; end;;

p := 691;;
p2 := p^2;;
Zp2 := Integers mod p2;;

# ---- witness B seed (search/certs/w691_gen23_witness_v1_20260812.json, label H_2) ----
ahat := [[608,300],[364,83]] * One(Zp2);;
bhat := [[192,158],[6,498]] * One(Zp2);;
DetMod := function(M) return M[1][1]*M[2][2] - M[1][2]*M[2][1];; end;;
detA := DetMod(ahat);;  detB := DetMod(bhat);;
lamA := -(detA^-1);;  lamB := detB^-1;;
DiagMod := function(d1, d2) return [[d1, Zero(Zp2)], [Zero(Zp2), d2]];; end;;
a0 := DiagMod(lamA, One(Zp2)) * ahat;;
b0 := DiagMod(lamB, One(Zp2)) * bhat;;
atilde := a0^p;;
btilde := b0^p;;
sigma1 := btilde^-1 * atilde;;
sigma2 := atilde * btilde^2;;
xbar := sigma1^2;;
ybar := sigma2^2;;
Print("xbar (witness B) = ", List(xbar, r -> List(r, Int)), "\n");
Print("ybar (witness B) = ", List(ybar, r -> List(r, Int)), "\n");

# trace/det invariants at mod-691 reduction, for the cert's
# surjection_witness_id field (same convention as the P1 BP trace check).
xbar_mod691 := List(xbar, r -> List(r, x -> Int(x) mod p));;
trace_xbar_mod691 := (xbar_mod691[1][1] + xbar_mod691[2][2]) mod p;;
Print("trace(xbar) mod 691 = ", trace_xbar_mod691, "\n");

# ---- [D-1] C := C_Q(xbar): diagonalize xbar, check split case ----
trX := xbar[1][1] + xbar[2][2];;
Print("trace(xbar) mod 691^2 = ", Int(trX), "\n");
discX := trX^2 - 4*One(Zp2);;
Zp := Integers mod p;;
discXmodP := Int(discX) * One(Zp);;
sqrtModP := fail;;
for cand in Elements(Zp) do
  if cand^2 = discXmodP then sqrtModP := cand; break;; fi;
od;
splitCase := (sqrtModP <> fail) and (discXmodP <> Zero(Zp));;
Print("[", PF(splitCase), "] disc(xbar) is nonzero square mod 691 (split case): ", splitCase, "\n");
if not splitCase then
  Print("STOP: witness B's xbar is NOT split semisimple -- the q4_denom_v1.g pipeline's ");
  Print("split-torus construction does not directly apply. Reporting structural finding, ");
  Print("not proceeding to D-2..D-4 with an invalid assumption.\n");
  outPath := "search/certs/koubou83_settled_N2_v1_20260822.json";;
  cert := Concatenation(
    "{\"schema\":\"koubou83-settled-N2/v1\"",
    ",\"surjection_witness_id\":{\"label\":\"witness_B\",\"trace_mod_691\":", String(trace_xbar_mod691),
    ",\"source\":\"search/certs/w691_gen23_witness_v1_20260812.json label H_2\"}",
    ",\"split_case\":false",
    ",\"status\":\"STOPPED_NOT_SPLIT_SEMISIMPLE\"",
    ",\"note\":\"witness B's xbar fails the split-semisimple precondition that q4_denom_v1.g's ",
    "centralizer construction relies on -- the settled-layer pipeline as designed for witness A ",
    "does not transfer mechanically; a redesigned (non-split-torus) construction would be needed.\"",
    ",\"u_touched\":false,\"c_touched\":false",
    "}"
  );;
  WriteFile(outPath, cert);;
  Print("wrote ", outPath, "\n");
  QUIT;
fi;

s0 := Int(sqrtModP) * One(Zp2);;
numerator := s0^2 - discX;;
denom := 2*s0;;
s1sqrt := s0 - numerator * denom^-1;;
sqrtCheck := (s1sqrt^2 = discX);;
Print("[", PF(sqrtCheck), "] Hensel-lifted sqrt(disc(xbar)) verified: ", sqrtCheck, "\n");
if not sqrtCheck then Error("koubou83_settled_witnessB_v1: Hensel lift failed"); fi;

half := (2*One(Zp2))^-1;;
eig1 := (trX + s1sqrt) * half;;
eig2 := (trX - s1sqrt) * half;;
Print("eigenvalues of xbar: ", Int(eig1), ", ", Int(eig2), "\n");

M1 := xbar - eig1*IdentityMat(2,Zp2);;
eigVec1 := fail;;
if M1[1][2] <> Zero(Zp2) then eigVec1 := [ -M1[1][2], M1[1][1] ];;
elif M1[1][1] <> Zero(Zp2) then eigVec1 := [ M1[2][2], -M1[2][1] ];;
else eigVec1 := [ One(Zp2), Zero(Zp2) ];; fi;
checkEigVec1 := (xbar * eigVec1 = eig1 * eigVec1);;

M2 := xbar - eig2*IdentityMat(2,Zp2);;
eigVec2 := fail;;
if M2[1][2] <> Zero(Zp2) then eigVec2 := [ -M2[1][2], M2[1][1] ];;
elif M2[1][1] <> Zero(Zp2) then eigVec2 := [ M2[2][2], -M2[2][1] ];;
else eigVec2 := [ One(Zp2), Zero(Zp2) ];; fi;
checkEigVec2 := (xbar * eigVec2 = eig2 * eigVec2);;

Pmat := TransposedMat([eigVec1, eigVec2]);;
detP := DetMod(Pmat);;
Pinvertible := (Gcd(Int(detP), p) = 1);;
Print("[", PF(checkEigVec1 and checkEigVec2 and Pinvertible), "] diagonalization of xbar verified: ",
      checkEigVec1 and checkEigVec2 and Pinvertible, "\n");
if not (checkEigVec1 and checkEigVec2 and Pinvertible) then
  Error("koubou83_settled_witnessB_v1: diagonalization failed");
fi;
Pinv := Pmat^-1;;

TorusElementX := function(t) return Pmat * DiagMod(t, t^-1) * Pinv;; end;;
sanityXbar := (TorusElementX(eig1) = xbar);;
Print("[", PF(sanityXbar), "] TorusElementX(eig1) == xbar: ", sanityXbar, "\n");
if not sanityXbar then Error("koubou83_settled_witnessB_v1: torus parametrization sanity check failed"); fi;

unitGroupOrder := p*(p-1);;
Print("|C_Q(xbar)| = ", unitGroupOrder, " (expected 476790, same as witness A's split torus)\n");
genUnit := PrimitiveRootMod(p2);;
genUnitMod := genUnit * One(Zp2);;

# ---- hexagon machinery (identical to q4_denom_v1.g/sg_gap1_v1.g) ----
DeltaMat := sigma1 * sigma2 * sigma1;;
deltaSmall := sigma2 * sigma1;;
Print("DeltaMat == atilde: ", DeltaMat = atilde, "\n");
Print("delta^3 == I: ", deltaSmall^3 = IdentityMat(2,Zp2), "\n");

ThetaFn := function(g) return DeltaMat * g * DeltaMat^-1;; end;;
TauFn := function(g) return deltaSmall * g * deltaSmall^-1;; end;;
IdQ := IdentityMat(2, Zp2);;

HexagonCheckGeneral := function(m, f)
  local hex310, ymf, tauYmf, tau2Ymf, hex311lhs, hex311;
  hex310 := (f * ThetaFn(f) = IdQ);;
  ymf := ybar^m * f;;
  tauYmf := TauFn(ymf);;
  tau2Ymf := TauFn(tauYmf);;
  hex311lhs := tau2Ymf * tauYmf * ymf;;
  hex311 := (hex311lhs = IdQ);;
  return rec(hex310 := hex310, hex311 := hex311, is_shadow := hex310 and hex311);;
end;;

checkTrivial := HexagonCheckGeneral(0, IdQ);;
Print("陽性対照 [0,1]: hex310=", checkTrivial.hex310, " hex311=", checkTrivial.hex311,
      " is_shadow=", checkTrivial.is_shadow, " (期待 true)\n");

# ====================================================================
# [D-2] full sweep over C = C_Q(xbar) (476790 elements), f_g := g^-1
# checkpoint: write partial progress every 100000 elements AND at the
# end regardless (per commander instruction, ">10min -> checkpoint").
# ====================================================================
Print("\n============================================================\n");
Print("# [D-2] C_Q(xbar) full sweep (witness B window N''): f_g=g^-1 shadow test\n");
Print("============================================================\n");
t0 := GAPLIB_WallElapsedMs();;
shadowCount := 0;;
shadowKs := [];;
for k in [0..unitGroupOrder-1] do
  g := TorusElementX(genUnitMod^k);;
  fg := g^-1;;
  res := HexagonCheckGeneral(0, fg);;
  if res.is_shadow then
    shadowCount := shadowCount + 1;;
    if Length(shadowKs) < 20 then Add(shadowKs, k);; fi;
  fi;
  if (k+1) mod 100000 = 0 then
    Print("  progress: ", k+1, "/", unitGroupOrder, " (", GAPLIB_WallElapsedMs()-t0, "ms) shadowCount so far=", shadowCount, "\n");
  fi;
od;
t1 := GAPLIB_WallElapsedMs();;
Print("D-2 完了: checked=", unitGroupOrder, " shadow_count(u=+1成分)=", shadowCount,
      " elapsed_ms=", t1-t0, "\n");

divisorCheckOk := (shadowCount > 0) and (unitGroupOrder mod shadowCount = 0);;
Print("[", PF(divisorCheckOk), "] shadow_count is nonzero divisor of ", unitGroupOrder, ": shadow_count=", shadowCount, "\n");

# ====================================================================
# [D-3] u=-1 component: is [-1,1] a shadow?
# ====================================================================
Print("\n============================================================\n");
Print("# [D-3] u=-1 component: is [-1,1] a shadow (=iota(N'')=N'')?\n");
Print("============================================================\n");
resMinus1 := HexagonCheckGeneral(-1, IdQ);;
Print("[-1,1]: hex310=", resMinus1.hex310, " hex311=", resMinus1.hex311,
      " is_shadow=", resMinus1.is_shadow, "\n");

# ====================================================================
# [D-4] final size determination + comparison to witness A's known result
# ====================================================================
sizePlus := shadowCount;;
sizeTotal := sizePlus;;
if resMinus1.is_shadow then sizeTotal := sizePlus * 2;; fi;
Print("\n|GT^settled,+(N'')| = ", sizePlus, "\n");
Print("u=-1 component nonempty (shadow): ", resMinus1.is_shadow, "\n");
Print("|GT^settled(N'')| = ", sizeTotal, "\n");

# witness A's known result (search/certs/q4_denom_v1_20260813.json): sizeTotal=2
sizeMatchesWitnessA := (sizeTotal = 2);;
Print("matches witness A's |GT^settled(N')|=2: ", sizeMatchesWitnessA, "\n");

# ==== cert ====
ComputeSha256File := function(relpath)
  local tmp, f, line;
  tmp := "search/.tmp_sha256_out_koubou83settledB.txt";;
  Exec(Concatenation("sha256sum \"", relpath, "\" > \"", tmp, "\""));;
  f := InputTextFile(tmp);;
  line := ReadLine(f);;
  CloseStream(f);;
  Exec(Concatenation("rm -f \"", tmp, "\""));;
  return line{[1..64]};
end;;

scriptSha256 := ComputeSha256File("search/koubou83_settled_witnessB_v1.g");;

cert := Concatenation(
  "{\"schema\":\"koubou83-settled-N2/v1\"",
  ",\"generated_by\":{\"tool\":\"GAP 4.16.0\",\"script\":\"search/koubou83_settled_witnessB_v1.g\",",
    "\"order\":\"commander instruction 2026-08-22 (koubou83 parallel-lines task)\"}",
  ",\"gap_version\":\"", GAPInfo.Version, "\"",
  ",\"surjection_witness_id\":{",
    "\"label\":\"witness_B\"",
    ",\"trace_mod_691\":", String(trace_xbar_mod691),
    ",\"source\":\"search/certs/w691_gen23_witness_v1_20260812.json label H_2\"",
    ",\"seed_ahat\":[[608,300],[364,83]]",
    ",\"seed_bhat\":[[192,158],[6,498]]",
  "}",
  ",\"split_case\":true",
  ",\"C_Q_xbar_order\":", String(unitGroupOrder),
  ",\"trivial_positive_control\":{\"is_shadow\":", JB(checkTrivial.is_shadow), "}",
  ",\"D2_full_sweep\":{",
    "\"checked_count\":", String(unitGroupOrder),
    ",\"shadow_count_u_plus1\":", String(shadowCount),
    ",\"elapsed_ms\":", String(t1-t0),
    ",\"sample_shadow_ks\":", JArr(List(shadowKs, String)),
  "}",
  ",\"D3_u_minus1\":{\"is_shadow\":", JB(resMinus1.is_shadow), "}",
  ",\"D4_result\":{",
    "\"size_GT_settled_plus\":", String(sizePlus),
    ",\"size_GT_settled_total\":", String(sizeTotal),
    ",\"divisor_check_ok\":", JB(divisorCheckOk),
    ",\"matches_witness_A_result_of_2\":", JB(sizeMatchesWitnessA),
  "}",
  ",\"comparison_to_witness_A\":{",
    "\"witness_A_trace_mod_691\":353",
    ",\"witness_A_size_GT_settled\":2",
    ",\"witness_A_cert\":\"search/certs/q4_denom_v1_20260813.json\"",
  "}",
  ",\"u_touched\":false,\"c_touched\":false,\"prereg_value_computed\":false",
  ",\"d_no_interpretation\":\"machine values only; verdict は司令塔\"",
  ",\"provenance\":{\"script_sha256\":\"", scriptSha256, "\"}",
  "}"
);;

outPath := "search/certs/koubou83_settled_N2_v1_20260822.json";;
WriteFile(outPath, cert);;
Print("\nwrote ", outPath, "\n");
Print("script sha256 = ", scriptSha256, "\n");
QUIT;

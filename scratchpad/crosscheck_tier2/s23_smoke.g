# search/s2_3_pre_gen23_v1.g -- [S2-3-PRE] SL^pm(2,691) の (2,3)-生成 witness 探索(裁定1055)
#
# 正本: docs/notes/w691_scan_gen23_spec_v1.md §3(発注 W691-GEN23)+
#   docs/notes/F_stage2_S3_precheck_v1.md(帰着の根拠)。
#
# 対象: H_2 = SL^pm(2,691) = {M in GL(2,691) : det M in {1,-1}}、位数 659,877,360。
# 手順:
#   a := g * diag(1,-1) * g^-1(g in GL(2,691) 乱択)⟹ a^2=I・det a=-1(構成保証)。
#   b := h * diag(omega,omega^-1) * h^-1(h in GL(2,691) 乱択、omega=GF(691)の原始3乗根)
#        ⟹ b^3=I・det b=1(構成保証、3|690なのでomega in GF(691)自身に存在)。
#   S := Size(Group(a,b)) を計算、S = 659,877,360 なら陽性(witness確定・証明終了)。
# 停止: 陽性1対で即終了・記録。2000対で打切りならUNKNOWN(打切りも一級)。
# 判定語なし: 生値(S=|H_2|か否か)のみ記録、解釈は司令塔。

SizeScreen([4096, 0]);;
Read("search/gaplib_common.g");;

q := 691;;
F := GF(q);;
slOrder := q*(q^2-1);;
h2Order := 2*slOrder;;
Print("q=", q, " |SL(2,691)|=", slOrder, " |H_2|=", h2Order, " (期待 329938680, 659877360)\n");

# 原始3乗根 omega in GF(691)(3|690 ゆえ存在)
omega := fail;;
for cand in Elements(F) do
  if cand <> Zero(F) and cand^3 = One(F) and cand <> One(F) then
    omega := cand;;
    break;;
  fi;
od;
if omega = fail then Error("s2_3_pre_gen23_v1: no primitive cube root found in GF(691) -- theory violated"); fi;
Print("omega (原始3乗根) = ", omega, " (omega^3=1, omega<>1 検算: ", omega^3=One(F), ")\n");

Dmat := [[One(F), Zero(F)], [Zero(F), -One(F)]];;      # diag(1,-1), det=-1
Bmat := [[omega, Zero(F)], [Zero(F), omega^-1]];;       # diag(omega,omega^-1), det=1, order 3

MyRandomInvertibleMat := function(F)
  local M, det;
  repeat
    M := RandomMat(2, 2, F);;
    det := DeterminantMat(M);;
  until det <> Zero(F);
  return M;;
end;;

seed := 20260812;;
RandomSource(IsGAPRandomSource);;
Reset(GlobalMersenneTwister, seed);;
Print("random seed = ", seed, " (GlobalMersenneTwister)\n");

MAX_TRIALS := 3;;
witness := fail;;
trialLog := [];;
t0 := GAPLIB_WallElapsedMs();;

for trial in [1..MAX_TRIALS] do
  g := MyRandomInvertibleMat(F);;
  h := MyRandomInvertibleMat(F);;
  a := g * Dmat * g^-1;;
  b := h * Bmat * h^-1;;
  # self-check: construction guarantees
  aOk := (a*a = IdentityMat(2,F)) and (DeterminantMat(a) = -One(F));;
  bOk := (b*b*b = IdentityMat(2,F)) and (DeterminantMat(b) = One(F));;
  if not (aOk and bOk) then
    Error("s2_3_pre_gen23_v1: construction guarantee violated at trial ", trial, " -- refusing to proceed");
  fi;
  Ggrp := Group(a, b);;
  S := Size(Ggrp);;
  if trial <= 5 or trial mod 100 = 0 then
    Print("trial ", trial, ": Size(<a,b>) = ", S, "\n");
  fi;
  if S = h2Order then
    witness := rec(trial := trial, a := a, b := b, size := S);;
    Print("\n★★★ 陽性 witness 発見: trial=", trial, " Size=", S, " ★★★\n");
    break;;
  fi;
od;

t1 := GAPLIB_WallElapsedMs();;
Print("\n総試行 = ", (witness=fail and MAX_TRIALS) or witness.trial, " / ", MAX_TRIALS,
      "  経過 = ", t1-t0, " ms\n");

status := "UNKNOWN_CAP_REACHED";;
if witness <> fail then status := "POSITIVE_WITNESS_FOUND"; fi;
Print("status = ", status, "\n");

# ==== cert ====
ComputeSha256File := function(relpath)
  local tmp, f, line;
  tmp := "search/.tmp_sha256_out_s23pre.txt";;
  Exec(Concatenation("sha256sum \"", relpath, "\" > \"", tmp, "\""));;
  f := InputTextFile(tmp);;
  line := ReadLine(f);;
  CloseStream(f);;
  Exec(Concatenation("rm -f \"", tmp, "\""));;
  return line{[1..64]};
end;;

MatJson := function(M)
  return Concatenation("[[", String(Int(M[1][1])), ",", String(Int(M[1][2])), "],[",
                        String(Int(M[2][1])), ",", String(Int(M[2][2])), "]]");
end;;

scriptSha256 := ComputeSha256File("search/s2_3_pre_gen23_v1.g");;

witnessJson := "null";;
if witness <> fail then
  witnessJson := Concatenation("{\"trial\":", String(witness.trial),
    ",\"a\":", MatJson(witness.a), ",\"b\":", MatJson(witness.b),
    ",\"size_verified\":", String(witness.size), "}");
fi;

cert := Concatenation(
  "{\"schema\":\"s2-3-pre-gen23/v1\"",
  ",\"generated_by\":{\"tool\":\"GAP 4.16.0\",\"script\":\"search/s2_3_pre_gen23_v1.g\",\"order\":\"裁定1055 [S2-3-PRE] / docs/notes/w691_scan_gen23_spec_v1.md 3\"}",
  ",\"gap_version\":\"", GAPInfo.Version, "\"",
  ",\"q\":691,\"target_group\":\"H_2=SL^pm(2,691)\",\"target_order\":", String(h2Order),
  ",\"sl_order\":", String(slOrder),
  ",\"random_seed\":", String(seed), ",\"random_source\":\"GlobalMersenneTwister\"",
  ",\"max_trials\":", String(MAX_TRIALS),
  ",\"status\":\"", status, "\"",
  ",\"witness\":", witnessJson,
  ",\"u_touched\":false,\"c_touched\":false,\"prereg_value_computed\":false",
  ",\"d_no_interpretation\":\"machine values only; verdict は司令塔\"",
  ",\"elapsed_ms\":", String(t1-t0),
  ",\"provenance\":{\"script_sha256\":\"", scriptSha256, "\"}",
  "}"
);;

outPath := "search/certs/s2_3_pre_gen23_v1_20260812.json";;
WriteFile(outPath, cert);;
Print("\nwrote ", outPath, "\n");
Print("script sha256 = ", scriptSha256, "\n");
QUIT;

# search/s2_3_pre_gen23_v1.g -- [S2-3-PRE] SL^pm(2,691) の (2,3)-生成 witness 探索(裁定1055)
#
# 正本: docs/notes/w691_scan_gen23_spec_v1.md §3(発注 W691-GEN23)。
# 司令塔緊急指導(GAP行列群の生のSize()は汎用経路で遅い): P^1(F_691)(692点)への作用で
#   置換群に変換してSize()をSchreier-Simsで瞬時に取る。核={±I}の分の補正を厳密に行う。
#
# 対象: H_2 = SL^pm(2,691) = {M in GL(2,691) : det M in {1,-1}}、位数 659,877,360。
# 手順:
#   a := g * diag(1,-1) * g^-1(g in GL(2,691) 乱択)⟹ a^2=I・det a=-1(構成保証)。
#   b := h * diag(omega,omega^-1) * h^-1(h in GL(2,691) 乱択、omega=GF(691)の原始3乗根)
#        ⟹ b^3=I・det b=1(構成保証)。
#   P^1(F_691) の692点への作用で permA, permB を構成 -> H := Group(permA,permB)(置換群、
#   Size() は瞬時)。核 = <a,b> cap {I,-I}(691 mod 4 = 3 ゆえ -1 は平方非剰余、スカラー行列
#   でH_2に属すものは +-I のみ)。-I in <a,b> の判定は GroupHomomorphismByImages で構成した
#   準同型のKernelから直接。
#   |<a,b>| = |H| * |kernel correction| で判定値 659,877,360 と突合。

SizeScreen([4096, 0]);;
Read("search/gaplib_common.g");;

q := 691;;
F := GF(q);;
slOrder := q*(q^2-1);;
h2Order := 2*slOrder;;
psl2Order := slOrder/Gcd(2,q-1);;   # |PSL(2,691)| = |SL|/2 (since gcd(2,690)=2)
Print("q=", q, " |SL(2,691)|=", slOrder, " |H_2|=", h2Order, " |PSL(2,691)|=", psl2Order,
      " (期待 329938680, 659877360, ", slOrder/2, ")\n");
Print("H_2/PSL ratio check: 2*psl2Order*2 = ", 2*psl2Order*2, " (=? h2Order): ",
      2*psl2Order*2 = h2Order, "\n");

# 原始3乗根 omega in GF(691)
omega := fail;;
for cand in Elements(F) do
  if cand <> Zero(F) and cand^3 = One(F) and cand <> One(F) then omega := cand; break;; fi;
od;
if omega = fail then Error("no primitive cube root -- theory violated"); fi;
Print("omega = ", omega, " (omega^3=1, omega<>1: ", omega^3=One(F), ")\n");

Dmat := [[One(F), Zero(F)], [Zero(F), -One(F)]];;
Bmat := [[omega, Zero(F)], [Zero(F), omega^-1]];;

MyRandomInvertibleMat := function(F)
  local M, det;
  repeat
    M := RandomMat(2, 2, F);;
    det := DeterminantMat(M);;
  until det <> Zero(F);
  return M;;
end;;

# ---- P^1(F_691) の692点 ----
BuildProjectiveLine := function(F)
  local pts, t;
  pts := [];;
  for t in Elements(F) do Add(pts, [t, One(F)]);; od;   # 691 affine points [t:1]
  Add(pts, [One(F), Zero(F)]);;                          # infinity [1:0]
  return pts;;
end;;

NormalizePoint := function(v, F)
  if v[2] <> Zero(F) then return [v[1]/v[2], One(F)];;
  else return [One(F), Zero(F)];; fi;;
end;;

points := BuildProjectiveLine(F);;
nPts := Length(points);;
Print("|P^1(F_691)| = ", nPts, " (期待 692)\n");
ptIndex := NewDictionary(points[1], true);;
for i in [1..nPts] do AddDictionary(ptIndex, points[i], i);; od;

MatToPerm := function(M, F)
  local images, i, v, w, wn, idx;
  images := [];;
  for i in [1..nPts] do
    v := points[i];;
    w := [M[1][1]*v[1] + M[1][2]*v[2], M[2][1]*v[1] + M[2][2]*v[2]];;
    wn := NormalizePoint(w, F);;
    idx := LookupDictionary(ptIndex, wn);;
    if idx = fail then Error("MatToPerm: normalized point not found in table -- bug"); fi;
    images[i] := idx;;
  od;
  return PermList(images);;
end;;

seed := 20260812;;
Reset(GlobalMersenneTwister, seed);;
Print("random seed = ", seed, " (GlobalMersenneTwister)\n");

MAX_TRIALS := 3;;
witness := fail;;
t0 := GAPLIB_WallElapsedMs();;

negI := -IdentityMat(2, F);;

for trial in [1..MAX_TRIALS] do
  g := MyRandomInvertibleMat(F);;
  h := MyRandomInvertibleMat(F);;
  a := g * Dmat * g^-1;;
  b := h * Bmat * h^-1;;
  aOk := (a*a = IdentityMat(2,F)) and (DeterminantMat(a) = -One(F));;
  bOk := (b*b*b = IdentityMat(2,F)) and (DeterminantMat(b) = One(F));;
  if not (aOk and bOk) then
    Error("construction guarantee violated at trial ", trial);
  fi;

  permA := MatToPerm(a, F);;
  permB := MatToPerm(b, F);;
  Himg := Group(permA, permB);;
  himgSize := Size(Himg);;

  # kernel correction: is -I in <a,b>? use GroupHomomorphismByImages matrix->perm hom,
  # Kernel() computed on the SMALL permutation-image side (fast), pulled back.
  matGrp := Group(a, b);;
  hom := GroupHomomorphismByImages(matGrp, Himg, [a, b], [permA, permB]);;
  negIInKernel := fail;;
  fullSize := fail;;
  if hom <> fail then
    imgNegI := Image(hom, negI);;
    negIInKernel := (imgNegI = ());;   # -I acts trivially on P^1 always (scalar) -- sanity
    # actual test: is negI itself REACHABLE as a group element of <a,b>, i.e. in matGrp.
    # Since negI commutes with everything and acts trivially on P^1, negI in matGrp iff
    # negI in Kernel(hom). Kernel(hom) subseteq {I,-I} by the mod-4 argument above.
    kerHom := Kernel(hom);;
    kerSize := Size(kerHom);;
    fullSize := himgSize * kerSize;;
  fi;

  if trial <= 5 or trial mod 50 = 0 then
    Print("trial ", trial, ": |image on P^1|=", himgSize, " |kernel|=", kerSize,
          " |<a,b>|=", fullSize, "\n");
  fi;

  if fullSize = h2Order then
    witness := rec(trial := trial, a := a, b := b, size := fullSize,
                    image_size := himgSize, kernel_size := kerSize);;
    Print("\n★★★ 陽性 witness 発見: trial=", trial, " |<a,b>|=", fullSize, " ★★★\n");
    break;;
  fi;
od;

t1 := GAPLIB_WallElapsedMs();;
Print("\n経過 = ", t1-t0, " ms\n");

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
    ",\"image_size_on_P1\":", String(witness.image_size),
    ",\"kernel_size\":", String(witness.kernel_size),
    ",\"size_verified\":", String(witness.size), "}");
fi;

cert := Concatenation(
  "{\"schema\":\"s2-3-pre-gen23/v1\"",
  ",\"generated_by\":{\"tool\":\"GAP 4.16.0\",\"script\":\"search/s2_3_pre_gen23_v1.g\",\"order\":\"裁定1055 [S2-3-PRE] / docs/notes/w691_scan_gen23_spec_v1.md 3(P^1作用への差替え=司令塔緊急指導)\"}",
  ",\"gap_version\":\"", GAPInfo.Version, "\"",
  ",\"q\":691,\"target_group\":\"H_2=SL^pm(2,691)\",\"target_order\":", String(h2Order),
  ",\"sl_order\":", String(slOrder), ",\"method\":\"action_on_P1_692points_plus_kernel_correction\"",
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

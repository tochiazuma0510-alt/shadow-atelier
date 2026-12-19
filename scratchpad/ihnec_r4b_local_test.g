## scratchpad/ihnec_r4b_local_test.g -- R4b feasibility probe (implementer, local試走)
## 目的: G9(PB3/K9), P(PB3/N_S4), 屋根 M=K9∩N_S4 の block-diagonal 群構成のコスト
## (時間・メモリ)を実測する。cert は書かない(スクラッチのみ)。
SizeScreen([4096, 0]);;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

t00 := Runtime();;

Print("== step1: G9 = MakeGn(9) ==\n");
t0 := Runtime();;
g9 := MakeGn(9);;
sz9 := Size(g9.G);;
t1 := Runtime();;
Print("  |G9|=", sz9, " (expect 2916)  time_ms=", t1-t0, "\n");
if sz9 <> 2916 then Error("G9 size mismatch"); fi;

Print("== step2: P = PSL(2,8) window (S4 conventions) ==\n");
t0 := Runtime();;
CheckGF8();;
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm := Sperm * Tperm^-1;;
Xperm := wPerm^2;;
Yperm := Sperm^-1 * Xperm * Sperm;;
Pgrp := Group(Xperm, Yperm);;
szP := Size(Pgrp);;
t1 := Runtime();;
Print("  |P|=", szP, " (expect 504)  degree=", NrMovedPoints(Pgrp),
      " time_ms=", t1-t0, "\n");
if szP <> 504 then Error("P size mismatch"); fi;

Print("== step3: block-diagonal embed on 27+9=36 points -> X_M,Y_M ==\n");
t0 := Runtime();;
ShiftPerm := function(p, offset, size)
  local l, j;
  l := [1 .. offset+size];
  for j in [1 .. size] do l[offset+j] := offset + (j^p); od;
  return PermList(l);
end;;
DirectSumPerm := function(p1, deg1, p2, deg2)
  return p1 * ShiftPerm(p2, deg1, deg2);
end;;
XM := DirectSumPerm(g9.x, 27, Xperm, 9);;
YM := DirectSumPerm(g9.y, 27, Yperm, 9);;
t1 := Runtime();;
Print("  built XM,YM  time_ms=", t1-t0, "\n");

Print("== step4: Size(Group(XM,YM)) -- P-IHN-2 machine check (Schreier-Sims, degree 36) ==\n");
t0 := Runtime();;
GM := Group(XM, YM);;
szM := Size(GM);;
t1 := Runtime();;
Print("  |G_M|=", szM, " (expect 1469664 = 2916*504)  time_ms=", t1-t0, "\n");

Print("== step5: Order(XM), Order(YM) -- P-IHN-3 machine check ==\n");
t0 := Runtime();;
oXM := Order(XM);; oYM := Order(YM);;
Mord := Lcm(oXM, oYM);;
t1 := Runtime();;
Print("  ord(XM)=", oXM, " ord(YM)=", oYM, " M_ord=Lcm=", Mord, " (expect 18)  time_ms=", t1-t0, "\n");

Print("== step6: DerivedSubgroup(G_M) size ==\n");
t0 := Runtime();;
DM := DerivedSubgroup(GM);;
szDM := Size(DM);;
t1 := Runtime();;
Print("  |[G_M,G_M]|=", szDM, " (expect 367416 = 729*504)  time_ms=", t1-t0, "\n");

Print("== step7: theta/tau homomorphism construction cost on G_M (order ", szM, ") ==\n");
t0 := Runtime();;
zEltM := AbstractProd([XM, YM])^-1;;
thetaHomM := GroupHomomorphismByImages(GM, GM, [XM, YM], [YM, XM]);;
t1 := Runtime();;
Print("  thetaHom built = ", thetaHomM <> fail, "  time_ms=", t1-t0, "\n");

t0 := Runtime();;
tauHomM := GroupHomomorphismByImages(GM, GM, [XM, YM], [YM, zEltM]);;
t1 := Runtime();;
Print("  tauHom built = ", tauHomM <> fail, "  time_ms=", t1-t0, "\n");

Print("== step8: iterate first 20000 elements of D via Iterator (no materialize), apply hex310 ==\n");
t0 := Runtime();;
iter := Iterator(DM);;
cnt := 0;; passCnt := 0;;
mm := 0;; uu := 2*mm+1;;   ## m=0 sample only, budget probe
while not IsDoneIterator(iter) and cnt < 20000 do
  f := NextIterator(iter);;
  thetaf := Image(thetaHomM, f);;
  hex310 := AbstractProd([f, thetaf]) = Identity(GM);;
  cnt := cnt + 1;;
  if hex310 then passCnt := passCnt + 1; fi;
od;
t1 := Runtime();;
Print("  processed ", cnt, " elements, hex310-pass=", passCnt, "  time_ms=", t1-t0,
      "  per-elt-ms=", Float((t1-t0))/cnt, "\n");

t11 := Runtime();;
Print("\n== TOTAL time_ms=", t11-t00, " ==\n");
Print("R4B_LOCAL_TEST_DONE\n");
QUIT;

## scratchpad/ihnec_r4b_local_test2.g -- R4b feasibility probe part 2:
## full hex310+hex311+generation cost per candidate (the real R4b inner loop),
## sampled over a few thousand D-elements at a fixed m, to extrapolate the
## 4,408,992-candidate budget (12 shards x 367,416).
SizeScreen([4096, 0]);;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

CheckGF8();;
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm := Sperm * Tperm^-1;;
Xperm := wPerm^2;;
Yperm := Sperm^-1 * Xperm * Sperm;;

g9 := MakeGn(9);;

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
GM := Group(XM, YM);;
DM := DerivedSubgroup(GM);;
zEltM := AbstractProd([XM, YM])^-1;;
thetaHomM := GroupHomomorphismByImages(GM, GM, [XM, YM], [YM, XM]);;
tauHomM := GroupHomomorphismByImages(GM, GM, [XM, YM], [YM, zEltM]);;

mm := 0;; uu := 2*mm+1;;
szM := Size(GM);;
Print("== full per-candidate pipeline (hex310+hex311+generation) at m=", mm, " ==\n");

iter := Iterator(DM);;
SAMPLE := 3000;;
cnt := 0;; h10f := 0;; h11f := 0;; genf := 0;; shad := 0;;
t0 := Runtime();;
while not IsDoneIterator(iter) and cnt < SAMPLE do
  f := NextIterator(iter);;
  cnt := cnt + 1;;
  thetaf := Image(thetaHomM, f);;
  hex310 := AbstractProd([f, thetaf]) = Identity(GM);;
  if not hex310 then h10f := h10f + 1; continue; fi;
  ymf := AbstractProd([YM^mm, f]);;
  tauymf := Image(tauHomM, ymf);;
  tau2ymf := Image(tauHomM, tauymf);;
  hex311 := AbstractProd([tau2ymf, tauymf, ymf]) = Identity(GM);;
  if not hex311 then h11f := h11f + 1; continue; fi;
  genA := XM^uu;;
  genB := AbstractProd([f^-1, YM^uu, f]);;
  surj := Size(Group(genA, genB)) = szM;;
  if not surj then genf := genf + 1; continue; fi;
  shad := shad + 1;;
od;
t1 := Runtime();;
Print("  processed=", cnt, " h10_fail=", h10f, " h11_fail=", h11f, " gen_fail=", genf,
      " shadows=", shad, " time_ms=", t1-t0, " per-elt-ms=", Float(t1-t0)/cnt, "\n");
Print("R4B_LOCAL_TEST2_DONE\n");
QUIT;

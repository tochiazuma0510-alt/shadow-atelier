Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

g9 := MakeGn(9);;
CheckGF8();;
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm := Sperm * Tperm^-1;;
Xperm := wPerm^2;;
Yperm := Sperm^-1 * Xperm * Sperm;;
Pgrp := Group(Xperm, Yperm);;

WordEval := function(fword, xg, yg)
  local items, pr, g;
  if Length(fword) = 0 then return xg^0; fi;
  items := [];
  for pr in fword do
    if pr[1] = "x" then g := xg; else g := yg; fi;
    Add(items, g^pr[2]);
  od;
  return AbstractProd(items);
end;;

BlockRestrict := function(perm, offset, size)
  local l, j;
  l := [];
  for j in [1 .. size] do l[j] := (j+offset)^perm - offset; od;
  return PermList(l);
end;;

rs9 := MakeDn(9);;
rGen := rs9[1];;  sGen := rs9[2];;
D9Table := [];;
for a9 in [0..8] do
  for eps9 in [0..1] do
    Add(D9Table, rec(a:=a9, eps:=eps9, perm:=rGen^a9 * sGen^eps9));
  od;
od;
D9Decompose := function(perm)
  local i, row;
  for i in [1..Length(D9Table)] do
    row := D9Table[i];
    if row.perm = perm then return [row.a, row.eps]; fi;
  od;
  Error("D9Decompose: no match for ", perm);
end;;
Can9OfPerm27 := function(perm27)
  local out, blk, i, p;
  out := [];
  for i in [1..3] do
    blk := BlockRestrict(perm27, (i-1)*9, 9);
    p := D9Decompose(blk);
    Add(out, p[1]); Add(out, p[2]);
  od;
  return out;
end;;

Read("scratchpad/k9_cert_shadows.g");;
Read("scratchpad/s4_cert_shadows.g");;

Print("  [debug] g9.x*g9.y = g9.y*g9.x ? ", (g9.x*g9.y = g9.y*g9.x), "\n");
Print("=== K9 cert f_triple check (108 entries) ===\n");
matchCount := 0;;
mismatches := [];;
FlattenTriple := function(t)
  local out, pr;
  out := [];
  for pr in t do Add(out, pr[1]); Add(out, pr[2]); od;
  return out;
end;;
for entry in K9CertShadows do
  f := WordEval(entry.fword, g9.x, g9.y);;
  myTriple := Can9OfPerm27(f);;
  if myTriple = FlattenTriple(entry.ftriple) then
    matchCount := matchCount + 1;
  else
    Add(mismatches, rec(m := entry.m, cert := entry.ftriple, mine := myTriple));
  fi;
od;
Print("  matches = ", matchCount, " / ", Length(K9CertShadows), "\n");
if Length(mismatches) > 0 then
  Print("  first few mismatches:\n");
  for i in [1 .. Minimum(5, Length(mismatches))] do
    Print("    m=", mismatches[i].m, " cert=", mismatches[i].cert, " mine=", mismatches[i].mine, "\n");
  od;
fi;

Print("\n=== S4 cert f_word membership check (54 entries) ===\n");
# just eval f, check surjectivity/hexagon under K9=... no, use S4 window itself.
thetaHomS := GroupHomomorphismByImages(Pgrp,Pgrp,[Xperm,Yperm],[Yperm,Xperm]);;
zS := AbstractProd([Xperm,Yperm])^-1;;
Print("  [debug] Xperm*Yperm = Yperm*Xperm ? ", (Xperm*Yperm = Yperm*Xperm), "\n");
tauHomS := GroupHomomorphismByImages(Pgrp,Pgrp,[Xperm,Yperm],[Yperm,zS]);;
S4Pass := 0;;  S4H10Fail := 0;;  S4H11Fail := 0;;  S4GenFail := 0;;
for entry in S4CertShadows do
  f := WordEval(entry.fword, Xperm, Yperm);;
  m := entry.m;;
  thetaf := Image(thetaHomS, f);;
  hex310 := (AbstractProd([f,thetaf]) = Identity(Pgrp));;
  if not hex310 then S4H10Fail := S4H10Fail + 1; continue; fi;
  ymf := AbstractProd([Yperm^m, f]);;
  tauymf := Image(tauHomS, ymf);;
  tau2ymf := Image(tauHomS, tauymf);;
  hex311 := (AbstractProd([tau2ymf,tauymf,ymf]) = Identity(Pgrp));;
  if not hex311 then S4H11Fail := S4H11Fail + 1; continue; fi;
  u := 2*m+1;;
  genA := Xperm^u;;
  genB := AbstractProd([f^-1, Yperm^u, f]);;
  surj := (Size(Group(genA,genB)) = Size(Pgrp));;
  if surj then S4Pass := S4Pass + 1; else S4GenFail := S4GenFail + 1; fi;
od;
Print("  S4 cert f_word entries that pass MY hexagon predicate (R4b AbstractProd convention) = ", S4Pass, " / ", Length(S4CertShadows),
      "  (h10_fail=", S4H10Fail, " h11_fail=", S4H11Fail, " gen_fail=", S4GenFail, ")\n");

Print("\nDIAG_DONE\n");
QUIT;

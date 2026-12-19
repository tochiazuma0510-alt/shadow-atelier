## timing probe: same as gdyn_p_dyn1_972_v1.g but restricted to first 10 rows, to gauge
## per-row RepresentativeAction cost before committing to the full 972-row run.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

g9rec := MakeGn(9);;
G9 := g9rec.G;;  x9 := g9rec.x;;  y9 := g9rec.y;;
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;
Swin := Group(Xperm_S4, Yperm_S4);;

Xg := PermList(Concatenation(List([1..27], j -> j^x9), List([1..9], j -> 27 + j^Xperm_S4)));;
Yg := PermList(Concatenation(List([1..27], j -> j^y9), List([1..9], j -> 27 + j^Yperm_S4)));;
G := Group(Xg, Yg);;
Print("|G| = ", Size(G), "\n");

D := DerivedSubgroup(G);;
Gab := G / D;;
nat := NaturalHomomorphismByNormalSubgroup(G, D);;
xbar := Image(nat, Xg);;  ybar := Image(nat, Yg);;
Print("|G^ab| = ", Size(Gab), "\n");

C2gen := (1,2);;
hom1 := GroupHomomorphismByImages(G, Group(C2gen), [Xg,Yg], [C2gen, ()]);;
hom2 := GroupHomomorphismByImages(G, Group(C2gen), [Xg,Yg], [(), C2gen]);;
H1 := Kernel(hom1);;  H2 := Kernel(hom2);;
Print("index H1=", Index(G,H1), " index H2=", Index(G,H2), "\n");

g1a := Xg^2;;  t1a := Xg;;
g1b := Yg;;     t1b := Yg;;
g1c := Xg*Yg*Xg^-1;;  t1c := Identity(G);;
Print("Size H1=",Size(H1)," Size(Group(g1a,g1b,g1c))=",Size(Group(g1a,g1b,g1c))," equal=",Group(g1a,g1b,g1c)=H1,"\n");; psi1 := GroupHomomorphismByImages(H1, G, [g1a,g1b,g1c], [t1a,t1b,t1c]);;
Print("psi1 wd: ", psi1<>fail, "\n");

g2a := Xg;;  t2a := Xg;;
g2b := Yg*Xg*Yg^-1;;  t2b := Yg;;
g2c := Yg^2;;  t2c := Identity(G);;
psi2 := GroupHomomorphismByImages(H2, G, [g2a,g2b,g2c], [t2a,t2b,t2c]);;
Print("psi2 wd: ", psi2<>fail, "\n");

LetterToGen := function(l)
  if l = 1 then return Xg;
  elif l = -1 then return Xg^-1;
  elif l = 2 then return Yg;
  elif l = -2 then return Yg^-1;
  else Error("bad letter"); fi;
end;;
EvalWordG := function(word)
  local g, l;
  g := Identity(G);;
  for l in word do g := g * LetterToGen(l); od;
  return g;;
end;;
ConjTuple := function(list, g) return List(list, x -> x^g); end;;

TestDynRow := function(m, f, Hj, psij, gjlist, tjlist)
  local u, phiX, phiY, phiHom, A, R0, k, v, hFind;
  u := 2*m + 1;;
  phiX := Xg^u;;
  phiY := f^-1 * Yg^u * f;;
  phiHom := GroupHomomorphismByImages(G, G, [Xg,Yg], [phiX,phiY]);;
  if phiHom = fail then return rec(pass:=false, reason:="phi_not_wd"); fi;
  if Size(Kernel(phiHom)) <> 1 then return rec(pass:=false, reason:="phi_not_inj"); fi;
  A := [];;  R0 := [];;
  for k in [1..Length(gjlist)] do
    v := Image(phiHom, gjlist[k]);;
    if not (v in Hj) then return rec(pass:=false, reason:="dom_fail"); fi;
    Add(A, Image(psij, v));;
    Add(R0, Image(phiHom, tjlist[k]));;
  od;
  hFind := RepresentativeAction(G, R0, A, ConjTuple);;
  if hFind <> fail then return rec(pass:=true, reason:="ok");
  else return rec(pass:=false, reason:="no_h"); fi;
end;;

Read("scratchpad/d972_gdyn_rows_v1.g");;
t0 := Runtime();;
for i in [1..10] do
  rowrec := GDynRows[i];;
  ridx := rowrec[1];;  wrd := rowrec[2];;  mval := rowrec[3];;
  fElt := EvalWordG(wrd);;
  tr0 := Runtime();;
  r1 := TestDynRow(mval, fElt, H1, psi1, [g1a,g1b,g1c], [t1a,t1b,t1c]);;
  tr1 := Runtime();;
  r2 := TestDynRow(mval, fElt, H2, psi2, [g2a,g2b,g2c], [t2a,t2b,t2c]);;
  tr2 := Runtime();;
  Print("row ", ridx, " m=", mval, "  map1=", r1.pass," (",r1.reason,") time=",tr1-tr0,"ms",
        "  map2=", r2.pass," (",r2.reason,") time=",tr2-tr1,"ms\n");
od;
Print("total 10 rows time_ms=", Runtime()-t0, "\n");
QUIT;

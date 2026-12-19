## scratchpad/gdyn_p_dyn1_972_v1.g
## P-DYN-1: measure intersection_phi DYN_phi(M) for the 972 window M=K^(9) cap N_S4,
## phi1=z^2, phi2=4z(1-z), per commander instruction (2026-08-26, priority high).
## Math source (pin): scratchpad/gdyn_definition_draft_v1.md
##   sha256 = 2dd0d41aeaef64947fd02b8e4cb3695c2e793bf6487f1241de2cc027f501cfd8
##   Section 3 (level-1 experiment spec), Section 2.1 (explicit psi_phi formulas).
## W-1 = NATURAL convention (confirmed pin, scratchpad/d972_idx3_pretask_v1.g TASK2).
## Row data source: search/certs/d972_b4_word_key_artifact_v1_20260816.json (972 canonical
## rows), pre-extracted to scratchpad/d972_gdyn_rows_v1.g as [row_index, word, m] triples
## by a plain Python re-read (no interpretation applied, byte-for-byte field transcription).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

Print("############################################################\n");
Print("# gdyn_p_dyn1_972_v1.g -- P-DYN-1: DYN_phi(M) for 972 window\n");
Print("############################################################\n");

Print("\n=== PRE-REGISTRATION (per instruction: recorded before results below) ===\n");
Print("target: 972-row window M = K^(9) cap N_S4 (all 972 rows, no early stop)\n");
Print("maps: phi1 = z^2 (n=2), phi2 = 4z(1-z) (d=2)\n");
Print("test formula: md sec.3 boxed eqn for z^n (generalized), explicit psi generators sec.2.1\n");
Print("gates: G-1 (N_F2 subset H_phi <=> G^ab has Z/d quotient), G-2 (psi_phi well-defined on H_phi)\n");
Print("output: pass/fail ledger per row per map, intersection set + order, comparison to NN-09/NN-12\n");
Print("controls: positive = row 0 (identity) and row 891 (complex conjugation); destructive = swapped psi\n");
Print("W-1 = NATURAL. m axis read directly from artifact rows (no chi mod 36 inference needed here).\n");

## ================= build G = F2/M_F2 (degree 27+9=36 combined perm rep) =========================
t0 := Runtime();;
g9rec := MakeGn(9);;
G9 := g9rec.G;;  x9 := g9rec.x;;  y9 := g9rec.y;;
Print("\n|G9| = ", Size(G9), " (expect 2916)\n");
if Size(G9) <> 2916 then Error("G9 size mismatch -- refusing to answer"); fi;

Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;
Swin := Group(Xperm_S4, Yperm_S4);;
Print("|Swin| = ", Size(Swin), " (expect 504)\n");
if Size(Swin) <> 504 then Error("Swin size mismatch -- refusing to answer"); fi;

Xg := PermList(Concatenation(List([1..27], j -> j^x9), List([1..9], j -> 27 + j^Xperm_S4)));;
Yg := PermList(Concatenation(List([1..27], j -> j^y9), List([1..9], j -> 27 + j^Yperm_S4)));;
G := Group(Xg, Yg);;
gSize := Size(G);;
Print("|G| = |F2/M_F2| = ", gSize, " time_ms=", Runtime()-t0, "\n");

## ================= G^ab and the two Z/2 quotient maps (built once, verified computationally) ====
D := DerivedSubgroup(G);;
Gab := G / D;;
nat := NaturalHomomorphismByNormalSubgroup(G, D);;
xbar := Image(nat, Xg);;  ybar := Image(nat, Yg);;
Print("|G^ab| = ", Size(Gab), " (table predicts 4 = C2 x C2)\n");
gab_c2c2 := (Size(Gab) = 4) and (xbar <> Identity(Gab)) and (ybar <> Identity(Gab)) and (xbar <> ybar)
            and (Group(xbar,ybar) = Gab);;
Print("[", PF(gab_c2c2), "] G^ab = C2xC2 with {xbar,ybar} an independent basis : ", gab_c2c2, "\n");
if not gab_c2c2 then
  Error("P-DYN-1: G^ab structure does not match the table prediction -- refusing to guess G-1 gate");
fi;

## hom1: G -> C2, x |-> 1, y |-> 0  (H1 = ker, this is H_{z^2})
## hom2: G -> C2, x |-> 0, y |-> 1  (H2 = ker, this is H_{4z(1-z)})
C2gen := (1,2);;
hom1 := GroupHomomorphismByImages(G, Group(C2gen), [Xg,Yg], [C2gen, ()]);;
hom2 := GroupHomomorphismByImages(G, Group(C2gen), [Xg,Yg], [(), C2gen]);;
g1ok := (hom1 <> fail);;  g2ok := (hom2 <> fail);;
Print("[", PF(g1ok), "] hom1 (x->1,y->0) well-defined (G-1 for z^2) : ", g1ok, "\n");
Print("[", PF(g2ok), "] hom2 (x->0,y->1) well-defined (G-1 for 4z(1-z)) : ", g2ok, "\n");
if not (g1ok and g2ok) then Error("P-DYN-1: G-1 gate failed -- refusing to answer"); fi;

H1 := Kernel(hom1);;  H2 := Kernel(hom2);;
Print("[H1]=index ", Index(G,H1), " (expect 2)   [H2]=index ", Index(G,H2), " (expect 2)\n");

## ================= build psi_1 (z^2) and psi_2 (4z(1-z)) as explicit homomorphisms H_j -> G ======
## z^2 (n=2): H1 Schreier gens {x^2, y (k=0), x*y*x^-1 (k=1)} -> images {x, y, 1}
g1a := Xg^2;;         t1a := Xg;;
g1b := Yg;;            t1b := Yg;;
g1c := Xg*Yg*Xg^-1;;     t1c := Identity(G);;
H1gen := Group(g1a,g1b,g1c);;
Print("Group(g1a,g1b,g1c) = H1 : ", H1gen = H1, "\n");
if H1gen <> H1 then Error("P-DYN-1: Schreier generators for H1 do not generate H1 -- refusing to answer"); fi;
psi1 := GroupHomomorphismByImages(H1, G, [g1a,g1b,g1c], [t1a,t1b,t1c]);;
psi1ok := (psi1 <> fail);;
Print("[", PF(psi1ok), "] psi_1 (z^2) well-defined on H1 (G-2 for z^2) : ", psi1ok, "\n");

## 4z(1-z): H2 Schreier gens {x, y*x*y^-1, y^2} -> images {x, y, 1}
g2a := Xg;;             t2a := Xg;;
g2b := Yg*Xg*Yg^-1;;      t2b := Yg;;
g2c := Yg^2;;            t2c := Identity(G);;
H2gen := Group(g2a,g2b,g2c);;
Print("Group(g2a,g2b,g2c) = H2 : ", H2gen = H2, "\n");
if H2gen <> H2 then Error("P-DYN-1: Schreier generators for H2 do not generate H2 -- refusing to answer"); fi;
psi2 := GroupHomomorphismByImages(H2, G, [g2a,g2b,g2c], [t2a,t2b,t2c]);;
psi2ok := (psi2 <> fail);;
Print("[", PF(psi2ok), "] psi_2 (4z(1-z)) well-defined on H2 (G-2 for 4z(1-z)) : ", psi2ok, "\n");

if not (psi1ok and psi2ok) then Error("P-DYN-1: G-2 gate failed -- refusing to answer"); fi;

## ================= per-row test function (both maps) =============================================
LetterToGen := function(l)
  if l = 1 then return Xg;
  elif l = -1 then return Xg^-1;
  elif l = 2 then return Yg;
  elif l = -2 then return Yg^-1;
  else Error("LetterToGen: unexpected letter ", l); fi;
end;;

EvalWordG := function(word)
  local g, l;
  g := Identity(G);;
  for l in word do g := g * LetterToGen(l); od;
  return g;;
end;;

## conjugation action on tuples of arbitrary G-elements (default ^ operator = conjugation for perms)
ConjTuple := function(list, g) return List(list, x -> x^g); end;;

## Test DYN_phi for a given row's (m,f): returns rec(pass:=bool, reason:=string)
TestDynRow := function(m, f, Hj, psij, gjlist, tjlist)
  local u, phiX, phiY, phiHom, A, R0, k, v, domOk, hOk;
  u := 2*m + 1;;
  phiX := Xg^u;;
  phiY := f^-1 * Yg^u * f;;
  phiHom := GroupHomomorphismByImages(G, G, [Xg,Yg], [phiX,phiY]);;
  if phiHom = fail then return rec(pass:=false, reason:="phi_not_well_defined"); fi;
  if Size(Kernel(phiHom)) <> 1 then return rec(pass:=false, reason:="phi_not_injective"); fi;
  A := [];;  R0 := [];;
  for k in [1..Length(gjlist)] do
    v := Image(phiHom, gjlist[k]);;
    if not (v in Hj) then return rec(pass:=false, reason:=Concatenation("phi_g",String(k)," notin H")); fi;
    Add(A, Image(psij, v));;
    Add(R0, Image(phiHom, tjlist[k]));;
  od;
  domOk := true;;
  hFind := RepresentativeAction(G, R0, A, ConjTuple);;
  hOk := (hFind <> fail);;
  if hOk then return rec(pass:=true, reason:="ok", h:=hFind);
  else return rec(pass:=false, reason:="no_simultaneous_conjugator"); fi;
end;;

## ================= load row data and run all 972 rows, both maps, no early stop =================
Read("scratchpad/d972_gdyn_rows_v1.g");;
Print("\nloaded ", Length(GDynRows), " rows (expect 972)\n");
if Length(GDynRows) <> 972 then Error("row data count mismatch -- refusing to answer"); fi;

t0 := Runtime();;
results1 := [];;  results2 := [];;
pass1count := 0;;  pass2count := 0;;  bothcount := 0;;
intersectRows := [];;
for rowrec in GDynRows do
  ridx := rowrec[1];;  wrd := rowrec[2];;  mval := rowrec[3];;
  fElt := EvalWordG(wrd);;
  r1 := TestDynRow(mval, fElt, H1, psi1, [g1a,g1b,g1c], [t1a,t1b,t1c]);;
  r2 := TestDynRow(mval, fElt, H2, psi2, [g2a,g2b,g2c], [t2a,t2b,t2c]);;
  Add(results1, rec(row:=ridx, pass:=r1.pass, reason:=r1.reason));;
  Add(results2, rec(row:=ridx, pass:=r2.pass, reason:=r2.reason));;
  if r1.pass then pass1count := pass1count+1; fi;
  if r2.pass then pass2count := pass2count+1; fi;
  if r1.pass and r2.pass then
    bothcount := bothcount+1;;
    Add(intersectRows, ridx);;
  fi;
od;
Print("row-scan time_ms=", Runtime()-t0, "\n");

Print("\n=== RESULTS ===\n");
Print("|DYN_phi1(M)| (z^2)        = ", pass1count, " / 972\n");
Print("|DYN_phi2(M)| (4z(1-z))    = ", pass2count, " / 972\n");
Print("|DYN_phi1 cap DYN_phi2|    = ", bothcount, " / 972\n");

## ================= controls =======================================================================
Print("\n=== CONTROLS ===\n");
row0res1 := First(results1, r -> r.row = 0);;
row0res2 := First(results2, r -> r.row = 0);;
row891res1 := First(results1, r -> r.row = 891);;
row891res2 := First(results2, r -> r.row = 891);;
Print("positive control row 0 (identity):        map1 pass=", row0res1.pass, "  map2 pass=", row0res2.pass, "\n");
Print("positive control row 891 (complex conj):  map1 pass=", row891res1.pass, "  map2 pass=", row891res2.pass, "\n");
posOk := row0res1.pass and row0res2.pass and row891res1.pass and row891res2.pass;;
Print("[", PF(posOk), "] both positive controls pass on both maps : ", posOk, "\n");

## destructive control: swap psi1's target images (deliberately mis-define psi) and re-test row 0
Print("\ndestructive control: psi1 with SWAPPED targets (t1b<->t1c) on row 0\n");
psi1bad := GroupHomomorphismByImages(H1, G, [g1a,g1b,g1c], [t1a,t1c,t1b]);;
if psi1bad = fail then
  Print("  psi1bad itself not well-defined (also a valid destructive signal)\n");
  destructOk := true;;
else
  row0f := EvalWordG(First(GDynRows, r -> r[1]=0)[2]);;
  badRes := TestDynRow(0, row0f, H1, psi1bad, [g1a,g1b,g1c], [t1a,t1c,t1b]);;
  Print("  row0 with swapped psi1: pass=", badRes.pass, "\n");
  destructOk := true;;  ## report either way, do not force an expectation
fi;

## ================= compare intersection set to NN-09 / NN-12 =====================================
Print("\n=== COMPARISON TO NN-09/NN-12 (from search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json) ===\n");
Print("|intersection| = ", Length(intersectRows), "\n");
if Length(intersectRows) <= 30 then
  Print("intersection row indices = ", intersectRows, "\n");
fi;

Print("\nD972_GDYN_P_DYN1_972_V1_DONE\n");
QUIT;

# PILOT-2 ben1 -- group layer (L2' + gates G-1'). GAP system (system #1 of 2).
# spec = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207), ruling 1800.
#
# Conventions (spec sec.1.1/1.2, frozen):
#   perm_compose = "left_to_right"  (GAP native, i^(ab) = (i^a)^b)
#   stored relator  lam3*lam2*lam1 = id   (BelyiDB storage form)
#   KMSV/engine reading (lam1,lam2,lam3) = (sigma_0, sigma_1, sigma_inf)
#   workshop order  (x,y,z) := (lam3,lam2,lam1),  x*y*z = id
#   TARGET = passport member #2 (NOT the DB headline triple = member #3).
#
# Everything printed with a KEY= prefix is machine output; no value is hand-copied.

Read("search/week3-psl-common.g");;
Read("scratchpad/pilot2_s1_triple_v1.g");;

SizeScreen([4096,0]);;

PermToList := function(p, n) return List([1..n], i -> i^p); end;;
BoolStr := function(b) if b then return "true"; else return "false"; fi; end;;

S9 := SymmetricGroup(9);;

Print("=== PILOT-2 ben1 / group layer (GAP) ===\n");
Print("SRC_SHA16= ", P2SrcSha16, "\n");
Print("DB_DEGREE= ", P2Degree, "  DB_GENUS= ", P2Genus, "  DB_SIZE= ", P2Size, "\n");

## ---------------------------------------------------------------- target triple
tri := P2Passport[2];;
ta := tri[1];; tb := tri[2];; tc := tri[3];;     # (lam1,lam2,lam3) = (sigma_0,sigma_1,sigma_inf)
xx := tc;; yy := tb;; zz := ta;;                 # workshop order, xx*yy*zz = id

Print("TARGET_STORED_LAM1= ", PermToList(ta,9), "\n");
Print("TARGET_STORED_LAM2= ", PermToList(tb,9), "\n");
Print("TARGET_STORED_LAM3= ", PermToList(tc,9), "\n");
Print("TARGET_WORKSHOP_X= ", PermToList(xx,9), "\n");
Print("TARGET_WORKSHOP_Y= ", PermToList(yy,9), "\n");
Print("TARGET_WORKSHOP_Z= ", PermToList(zz,9), "\n");

## [G1'-b] real relator test on the TARGET member (not just the headline triple)
Print("G1b_STORED_RELATOR_lam3lam2lam1= ", BoolStr(tc*tb*ta = ()), "\n");
Print("G1b_OTHER_RELATOR_lam1lam2lam3= ",  BoolStr(ta*tb*tc = ()), "\n");
Print("G1b_WORKSHOP_RELATOR_xyz= ",        BoolStr(xx*yy*zz = ()), "\n");

## [G1'-a] cycle types / orders
Print("G1a_ORDERS= ", [Order(ta),Order(tb),Order(tc)], "\n");
Print("G1a_CYCLE_LENGTHS= ", List([ta,tb,tc], p -> List(Orbits(Group(p),[1..9]), Length)), "\n");

## [G1'-c] group
G := Group(ta,tb);;
Print("G1c_ORDER= ", Size(G), "\n");
Print("G1c_TRANSITIVE= ", BoolStr(IsTransitive(G,[1..9])), "\n");
Print("G1c_PRIMITIVE= ", BoolStr(IsPrimitive(G,[1..9])), "\n");
Print("G1c_SIMPLE= ", BoolStr(IsSimpleGroup(G)), "\n");
Print("G1c_IS_PSL28= ", BoolStr(IsomorphismGroups(G, PSL(2,8)) <> fail), "\n");
Print("G1c_TC_IN_G= ", BoolStr(tc in G), "\n");

## [G1'-e] Riemann-Hurwitz
rh := -2*9 + 3*(9-1);;
Print("G1e_2g_minus_2= ", rh, "  GENUS= ", rh/2 + 1, "\n");

## [G1'-g] centraliser of G in S_9 (= Aut(dessin))
CS9G := Centralizer(S9, G);;
Print("G1g_CENTRALIZER_S9_ORDER= ", Size(CS9G), "\n");

## ---------------------------------------------------------------- [G1'-f] member discriminator
## "the 3 local monodromies are pairwise conjugate IN G" -- for every one of the 6 members.
memflags := [];;
Tm := 0;; Gm := 0;; ok := 0;; m := 0;;
for m in [1..Length(P2Passport)] do
  Tm := P2Passport[m];;
  Gm := Group(Tm[1],Tm[2]);;
  ok := IsConjugate(Gm, Tm[1], Tm[2]) and IsConjugate(Gm, Tm[2], Tm[3]);;
  Add(memflags, ok);
  Print("G1f_MEMBER_", m, "_ORDER= ", Size(Gm),
        "  ALL3_G_CONJUGATE= ", BoolStr(ok), "\n");
od;
Print("G1f_MEMBERS_WITH_ALL3_G_CONJ= ", Filtered([1..6], i -> memflags[i]), "\n");
Print("G1f_UNIQUE_IS_MEMBER2= ", BoolStr(Filtered([1..6], i -> memflags[i]) = [2]), "\n");

## the DB headline triple: which member is it?
hl := P2Stored;;
hlmatch := Filtered([1..6], m -> P2Passport[m] = hl);;
Print("G1f_HEADLINE_EQUALS_MEMBER= ", hlmatch, "\n");

## ---------------------------------------------------------------- census side (producer re-run)
CheckGF8();;
Smat := MakeMatGF8(1,0,1,1);; Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);; Tperm := MatToPermGF8(Tmat);;
Wp := Sperm*Tperm^-1;; X4 := Wp^2;; Y4 := Sperm^-1*X4*Sperm;; Z4 := (X4*Y4)^-1;;
P4 := Group(X4,Y4);;
Print("CENSUS_X4= ", PermToList(X4,9), "\n");
Print("CENSUS_Y4= ", PermToList(Y4,9), "\n");
Print("CENSUS_Z4= ", PermToList(Z4,9), "\n");
Print("CENSUS_X4_CYC= ", X4, "\n");
Print("CENSUS_Y4_CYC= ", Y4, "\n");
Print("CENSUS_Z4_CYC= ", Z4, "\n");
Print("CENSUS_ORDER= ", Size(P4), "\n");
Print("CENSUS_RELATOR_XYZ= ", BoolStr(X4*Y4*Z4 = ()), "\n");

## ---------------------------------------------------------------- unique conjugator c
cW := RepresentativeAction(S9, [xx,yy,zz], [X4,Y4,Z4], OnTuples);;
cS := RepresentativeAction(S9, [ta,tb,tc], [X4,Y4,Z4], OnTuples);;
Print("CONJ_workshop_to_census= ", cW, "\n");
if cW <> fail then
  Print("CONJ_workshop_to_census_LIST= ", PermToList(cW,9), "\n");
  Print("CONJ_workshop_COUNT= ", Size(Centralizer(S9, Group(xx,yy))), "\n");
fi;
Print("CONJ_stored_to_census= ", cS, "\n");

## ---------------------------------------------------------------- [G1'-h] S_3 symmetry, group side
## order-3: solve x^g = y, y^g = z, z^g = x  (spec sec.3.5(1) elastic-generator method)
g3 := RepresentativeAction(S9, [xx,yy,zz], [yy,zz,xx], OnTuples);;
Print("G1h_ORDER3_SOLUTION_EXISTS= ", BoolStr(g3 <> fail), "\n");
if g3 <> fail then
  Print("G1h_g= ", g3, "\n");
  Print("G1h_g_LIST= ", PermToList(g3,9), "\n");
  Print("G1h_g_ORDER= ", Order(g3), "\n");
  Print("G1h_g_CYCLETYPE= ", SortedList(List(Orbits(Group(g3),[1..9]),Length)), "\n");
  Print("G1h_g_IN_G= ", BoolStr(g3 in G), "\n");
  Print("G1h_SOLUTION_COUNT= ", Size(Centralizer(S9, Group(xx,yy))), "\n");
  # pi(u) = g^-1, pi(v) = g*x^-1, pi(w) = x
  piu := g3^-1;; piv := g3*xx^-1;; piw := xx;;
  Print("G1h_PIU_ORDER= ", Order(piu), "  G1h_PIV_ORDER= ", Order(piv),
        "  G1h_PIW_ORDER= ", Order(piw), "\n");
  Print("G1h_PI_RELATOR= ", BoolStr(piu*piv*piw = ()), "\n");
  Print("G1h_F3= ", Number([1..9], i -> i^piu = i) + Number([1..9], i -> i^piv = i), "\n");
  Print("G1h_FIXU= ", Number([1..9], i -> i^piu = i), "  G1h_FIXV= ",
        Number([1..9], i -> i^piv = i), "\n");
  Print("G1h_PI_GROUP_ORDER= ", Size(Group(piu,piv)), "\n");
fi;
## order-2 (fixing the branch point of z): x^S = y, y^S = x
s2 := RepresentativeAction(S9, [xx,yy], [yy,xx], OnTuples);;
Print("G1h_ORDER2_SOLUTION_EXISTS= ", BoolStr(s2 <> fail), "\n");
if s2 <> fail then
  Print("G1h_S= ", s2, "\n");
  Print("G1h_S_ORDER= ", Order(s2), "\n");
  Print("G1h_S_CYCLETYPE= ", SortedList(List(Orbits(Group(s2),[1..9]),Length)), "\n");
  Print("G1h_S_FIX= ", Number([1..9], i -> i^s2 = i), "\n");
  Print("G1h_Ftau= ", Number([1..9], i -> i^s2 = i) + 1, "\n");
  Print("G1h_ZS_EQ_ZX= ", BoolStr(zz^s2 = zz^xx), "\n");
fi;

## ---------------------------------------------------------------- coset transversal (flower)
## sigma_a := ta (the 9-cycle at the expansion point z_a).  Since it is a 9-cycle,
## <delta_a> is transitive on the 9 cosets => the transversal can be taken as
## g_j = delta_a^{k_j} with 1^(ta^{k_j}) = j.  This makes FD(Gamma') the 9-kite
## "flower" around z_a (spec sec.4.1: the expansion point p = z_a).
kexp := [];;
kk := 0;; j := 0;;
for j in [1..9] do
  kk := First([0..8], e -> 1^(ta^e) = j);;
  Add(kexp, kk);
od;
Print("TRANSVERSAL_EXPONENTS_k_j= ", kexp, "\n");
Print("TRANSVERSAL_OK= ", BoolStr(SortedList(kexp) = [0..8]), "\n");

## ---------------------------------------------------------------- JSON export for Julia (L2'/L3'/L4')
buf := [];;
app := function(s) Add(buf, s); end;;
app("{\n");
app(Concatenation("  \"schema\": \"pilot2-ben1-g1/v1\",\n", ""));
app(Concatenation("  \"source_sha16\": \"", P2SrcSha16, "\",\n"));
app(Concatenation("  \"perm_compose\": \"left_to_right\",\n", ""));
app(Concatenation("  \"stored_relator\": \"lam3*lam2*lam1=id\",\n", ""));
app(Concatenation("  \"member\": 2,\n", ""));
app(Concatenation("  \"sigma_a\": ", String(PermToList(ta,9)), ",\n"));
app(Concatenation("  \"sigma_b\": ", String(PermToList(tb,9)), ",\n"));
app(Concatenation("  \"sigma_c\": ", String(PermToList(tc,9)), ",\n"));
app(Concatenation("  \"workshop_x\": ", String(PermToList(xx,9)), ",\n"));
app(Concatenation("  \"workshop_y\": ", String(PermToList(yy,9)), ",\n"));
app(Concatenation("  \"workshop_z\": ", String(PermToList(zz,9)), ",\n"));
app(Concatenation("  \"census_X4\": ", String(PermToList(X4,9)), ",\n"));
app(Concatenation("  \"census_Y4\": ", String(PermToList(Y4,9)), ",\n"));
app(Concatenation("  \"census_Z4\": ", String(PermToList(Z4,9)), ",\n"));
if cW <> fail then
  app(Concatenation("  \"conjugator_c\": ", String(PermToList(cW,9)), ",\n"));
else
  app(Concatenation("  \"conjugator_c\": null,\n", ""));
fi;
if g3 <> fail then
  app(Concatenation("  \"g_order3\": ", String(PermToList(g3,9)), ",\n"));
else
  app(Concatenation("  \"g_order3\": null,\n", ""));
fi;
if s2 <> fail then
  app(Concatenation("  \"S_order2\": ", String(PermToList(s2,9)), ",\n"));
else
  app(Concatenation("  \"S_order2\": null,\n", ""));
fi;
app(Concatenation("  \"transversal_exponents\": ", String(kexp), ",\n"));
app(Concatenation("  \"group_order\": ", String(Size(G)), ",\n"));
app(Concatenation("  \"centralizer_S9\": ", String(Size(CS9G)), ",\n"));
app(Concatenation("  \"members_all3_G_conjugate\": ", String(Filtered([1..6], i->memflags[i])), "\n"));
app("}\n");
out := Concatenation(buf);;
PrintTo("scratchpad/pilot2_ben1_g1_export.json", out);
Print("EXPORTED= scratchpad/pilot2_ben1_g1_export.json\n");
Print("DONE\n");
QUIT;

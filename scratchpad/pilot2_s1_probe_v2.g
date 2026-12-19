#############################################################################
## pilot2_s1_probe_v2.g -- PILOT-2 spec S1/S2 exact computation (v2).
##
## v1 -> v2 fixes:
##  (a) the census triple's classes were computed inside G = <stored triple>,
##      but the census group P4 is a DIFFERENT (conjugate) copy of PSL(2,8)
##      in S9, so ClassOf returned 0. Now done intrinsically inside P4.
##  (b) v1's "Mirror" map (x,y,z) -> (x^-1,z^-1,y^-1) is inversion COMPOSED
##      with the (1,3)... relabelling. The complex-conjugation (mirror) map
##      that keeps 0,1,infinity in place is
##          (x,y,z) -> (x^-1, x y^-1 x^-1, (xy) z^-1 (xy)^-1),
##      which preserves the ordered class triple. Both are now reported.
##  (c) added: N_S9(G)-orbit partition vs power-map orbit partition on the
##      refined passports (the load-bearing step of the field-of-moduli
##      argument); the S3 relabelling action on the set of dessins; the
##      element of G realising the cyclic relabelling and its cycle type
##      (= freeness of the induced automorphism of X); the four candidate
##      census readings; and the same analysis for the PILOT-1 genus-0
##      calibration target, whose field of definition is KNOWN to be Q.
#############################################################################

Read("search/week3-psl-common.g");;

Analyse := function(name, triples, sel)
  local G, els, ords, gg, ccl, ClassOf, good, gen, RP, rps, rpset, cnt,
        NS, orbN, part1, part2, i, j, r, p, S3, act, dess, DessOf, tt, k,
        cyc, cyc3, m, e1, e2, e3, sig, n, nn, powpart, ok, orb, t, u, lst;
  Print("\n===== ", name, " =====\n");
  G := Group(sel[1], sel[2]);
  Print("G_ORDER ", Size(G), "\n");
  Print("G_TRANSITIVE ", IsTransitive(G,[1..9]), " G_PRIMITIVE ",
        IsPrimitive(G,[1..9]), "\n");
  Print("SELECTED_CYCLE_TYPES ", List(sel, p -> CycleLengths(p,[1..9])), "\n");
  Print("SELECTED_REL_t3t2t1 ", sel[3]*sel[2]*sel[1] = (),
        " REL_t1t2t3 ", sel[1]*sel[2]*sel[3] = (), "\n");
  Print("RH_2g_minus_2 ", -18 + Sum(sel, p -> 9 - Length(Orbits(Group(p),[1..9]))), "\n");
  Print("AUT_DESSIN_centralizer_in_S9 ", Size(Centralizer(SymmetricGroup(9), G)), "\n");
  # local monodromy orders
  ords := List(sel, Order);
  Print("ORDERS ", ords, "\n");
  return G;
end;;

#############################################################################
## PART 1 -- the PILOT-2 production target (genus 4, [9,9,9])
#############################################################################
Read("scratchpad/pilot2_s1_triple_v1.g");;
Print("SCHEMA pilot2-s1-probe/v2\n");
Print("TARGET_SRC_SHA16 ", P2SrcSha16, "\n");
G := Analyse("genus-4 target [9,9,9]", P2Passport, P2Stored);;

# --- class labels inside G, indexed by gg^1, gg^2, gg^4 --------------------
els9 := Filtered(AsList(G), z -> Order(z) = 9);;
gg := els9[1];;
ccl9 := List([1,2,4], k -> gg^k);;
ClassOf := function(z) local i;
  for i in [1..3] do if IsConjugate(G, z, ccl9[i]) then return i; fi; od;
  return 0; end;;
RP := function(t) return List(t, ClassOf); end;;

good := [];;
for x in els9 do for y in els9 do
  if Order(x*y) = 9 and Size(Group(x,y)) = 504 then Add(good, [x,y,(x*y)^-1]); fi;
od; od;
Print("N_GENERATING_TRIPLES ", Length(good), "\n");
rps := List(good, RP);;
rpset := Set(rps);;
Print("N_REFINED_PASSPORTS ", Length(rpset), "\n");
Print("RIGIDITY_ALL_ONE ", ForAll(rpset, r -> Number(rps, s -> s=r) = 504), "\n");

NS := Normalizer(SymmetricGroup(9), G);;
Print("N_S9_OF_G_ORDER ", Size(NS), "\n");
orbN := Orbits(NS, good, OnTuples);;
Print("N_DESSINS_S9_classes ", Length(orbN), "\n");
# partition of refined passports induced by the S9-normaliser orbits
part1 := Set(List(orbN, o -> Set(List(o, RP))));;
Print("PARTITION_by_S9normaliser ", part1, "\n");
# partition induced by the diagonal power map n=2 (branch-cycle / Galois)
PowShift := function(r) return List(r, i -> ClassOf(ccl9[i]^2)); end;;
part2 := Set(List(rpset, r -> Set([r, PowShift(r), PowShift(PowShift(r))])));;
Print("PARTITION_by_powermap_n2 ", part2, "\n");
Print("PARTITIONS_EQUAL ", part1 = part2, "\n");
Print("POWERMAP_n8_is_identity_on_rps ",
      ForAll(rpset, r -> List(r, i -> ClassOf(ccl9[i]^8)) = r), "\n");

# --- census pair, intrinsically ------------------------------------------
CheckGF8();;
SPerm := MatToPermGF8(MakeMatGF8(1,0,1,1));;
TPerm := MatToPermGF8(MakeMatGF8(4,3,1,5));;
X4 := (SPerm*TPerm^-1)^2;;
Y4 := SPerm^-1*X4*SPerm;;
Z4 := (X4*Y4)^-1;;
P4 := Group(X4,Y4);;
Print("CENSUS_P4_ORDER ", Size(P4), "\n");
Print("CENSUS_P4_CONJ_TO_G_in_S9 ",
      RepresentativeAction(SymmetricGroup(9), P4, G) <> fail, "\n");
Print("CENSUS_P4_EQUALS_G ", P4 = G, "\n");
Print("CENSUS_ORDERS ", [Order(X4),Order(Y4),Order(Z4)], "\n");
Print("CENSUS_CYCLE_TYPES ", List([X4,Y4,Z4], p->CycleLengths(p,[1..9])), "\n");
Print("CENSUS_X4_conj_Y4_in_P4 ", IsConjugate(P4, X4, Y4), "\n");
Print("CENSUS_X4_conj_Z4_in_P4 ", IsConjugate(P4, X4, Z4), "\n");
Print("CENSUS_REFINED_PASSPORT_IS_CCC ",
      IsConjugate(P4,X4,Y4) and IsConjugate(P4,X4,Z4), "\n");
Print("CENSUS_CENTRALIZER_IN_S9 ", Size(Centralizer(SymmetricGroup(9),P4)), "\n");

# --- the four candidate readings of the census pair ----------------------
Readings := [ ["R1_anchor_(X,Y)", [X4, Y4, (X4*Y4)^-1]],
              ["R2_swap_(Y,X)",   [Y4, X4, (Y4*X4)^-1]],
              ["R3_inv_(X^-1,Y^-1)", [X4^-1, Y4^-1, (X4^-1*Y4^-1)^-1]],
              ["R4_inv_swap",     [Y4^-1, X4^-1, (Y4^-1*X4^-1)^-1]] ];;
dbw := List(P2Passport, t -> [t[3],t[2],t[1]]);;   # workshop order x*y*z=id
Print("DBW_ALL_xyz_id ", ForAll(dbw, t -> t[1]*t[2]*t[3] = ()), "\n");
Print("DBW_REFINED_PASSPORTS ", List(dbw, RP), "\n");
Relabel := function(t,p) local a,b; a:=t[1^p];; b:=t[2^p];;
  return [a,b,(a*b)^-1]; end;;
MirrorC := function(t)   # complex conjugation: keeps 0,1,infinity in place
  return [t[1]^-1, t[1]*t[2]^-1*t[1]^-1,
          (t[1]*t[2])*t[3]^-1*(t[1]*t[2])^-1]; end;;
Print("MIRRORC_preserves_relator ",
      ForAll(good, t -> MirrorC(t)[1]*MirrorC(t)[2]*MirrorC(t)[3] = ()), "\n");
Print("MIRRORC_preserves_rp ", ForAll(good, t -> RP(MirrorC(t)) = RP(t)), "\n");
Print("MIRRORC_is_G_conjugate_to_original_ALL ",
      ForAll(good, t -> RepresentativeAction(G, MirrorC(t), t, OnTuples) <> fail),
      "  (=> every dessin here is reflexible)\n");

for lst in Readings do
  Print("READING ", lst[1], " matches DB members: ");
  for i in [1..Length(dbw)] do
    for p in AsList(SymmetricGroup(3)) do
      if RepresentativeAction(SymmetricGroup(9), Relabel(dbw[i],p),
                              lst[2], OnTuples) <> fail then
        Print("[member=", i, ",relabel=", p, "] ");
      fi;
    od;
  od;
  Print("\n");
od;

# unique conjugator under the frozen anchor R1 with the identity relabelling
tt := [X4, Y4, (X4*Y4)^-1];;
for i in [1..Length(dbw)] do
  c := RepresentativeAction(SymmetricGroup(9), dbw[i], tt, OnTuples);;
  if c <> fail then
    Print("ANCHOR_CONJUGATOR member=", i, " c=", c,
          " unique=", Size(Centralizer(SymmetricGroup(9), Group(dbw[i][1],dbw[i][2]))) = 1, "\n");
  fi;
od;

# --- S3 relabelling action on the SET OF DESSINS -------------------------
DessOf := function(t) local i;
  for i in [1..Length(orbN)] do if t in orbN[i] then return i; fi; od;
  return 0; end;;
Print("OUR_DESSIN_INDEX ", DessOf(tt), " (0 = census triple not literally in G's orbit list)\n");
reps := List(orbN, o -> o[1]);;
Print("DESSIN_REPS_RP ", List(reps, RP), "\n");
for p in AsList(SymmetricGroup(3)) do
  Print("RELABEL_ON_DESSINS ", p, " -> ",
        List(reps, t -> DessOf(Relabel(t,p))), "\n");
od;
# which dessin is the [C,C,C] one, and is it relabel-invariant
k := First([1..Length(reps)], i -> Size(Set(RP(reps[i]))) = 1);;
Print("EQUILATERAL_DESSIN_INDEX ", k, " rp=", RP(reps[k]), "\n");
Print("EQUILATERAL_IS_RELABEL_INVARIANT ",
      ForAll(AsList(SymmetricGroup(3)), p -> DessOf(Relabel(reps[k],p)) = k), "\n");

# --- the automorphism of X induced by the cyclic relabelling -------------
t := reps[k];;
cyc := RepresentativeAction(SymmetricGroup(9), Relabel(t,(1,2,3)), t, OnTuples);;
Print("CYCLIC_RELABEL_CONJUGATOR ", cyc, " in_G ", cyc in G,
      " order ", Order(cyc), " cycle_type ", CycleLengths(cyc,[1..9]),
      " n_fixed_points ", Number([1..9], i -> i^cyc = i), "\n");
u := RepresentativeAction(SymmetricGroup(9), Relabel(t,(1,2)), t, OnTuples);;
Print("TRANSPOSITION_RELABEL_CONJUGATOR ", u, " in_G ", u in G,
      " order ", Order(u), " cycle_type ", CycleLengths(u,[1..9]),
      " n_fixed_points ", Number([1..9], i -> i^u = i), "\n");

# --- orbifold signature of Gamma' and the S_k dimension fingerprint ------
# a cycle of length l over an elliptic point of order e gives a point of
# order e/l ; all cycles here have length 9 = e, so Gamma' is torsion-free.
Print("ELLIPTIC_ORDERS_OF_X ",
      List(t, p -> List(CycleLengths(p,[1..9]), l -> 9/l)), "\n");
Print("GAMMA_TORSION_FREE ",
      ForAll(t, p -> ForAll(CycleLengths(p,[1..9]), l -> l = 9)), "\n");
Print("DIM_S_k_for_k_2_4_6_8_10_12 ",
      List([2,4,6,8,10,12], kk -> 3*(kk-1) + 1 - 1 + 0*kk), " (=3(k-1) for k>=4; k=2 special)\n");
Print("DIM_S_2 ", 4, "  DIM_S_k_even_ge4 3(k-1)\n");
Print("KITE_AREA_over_pi ", 2*(1 - 3/9), "  FD_AREA_over_pi ", 9*2*(1-3/9),
      "  GAUSS_BONNET_2pi(2g-2)/pi ", 2*(2*4-2), "\n");

#############################################################################
## PART 2 -- PILOT-1 genus-0 calibration target: the SAME argument must
##           predict field of moduli = Q, which is KNOWN to be true.
#############################################################################
Read("scratchpad/pilot2_s1_triple_cal0_v1.g");;
Print("\nCAL0_SRC_SHA16 ", P2SrcSha16, "\n");
Print("CAL0_DB_SIZE ", P2Size, "\n");
H := Group(P2Stored[1], P2Stored[2]);;
Print("CAL0_G_ORDER ", Size(H), "\n");
Print("CAL0_CYCLE_TYPES ", List(P2Stored, p -> CycleLengths(p,[1..9])), "\n");
Print("CAL0_REL_t3t2t1 ", P2Stored[3]*P2Stored[2]*P2Stored[1] = (), "\n");
cgood := [];;
els7 := Filtered(AsList(H), z -> Order(z) = 7);;
els2 := Filtered(AsList(H), z -> Order(z) = 2);;
for x in els7 do for y in els2 do
  if Order(x*y) = 3 and Size(Group(x,y)) = 504 then Add(cgood, [x,y,(x*y)^-1]); fi;
od; od;
Print("CAL0_N_GENERATING_TRIPLES ", Length(cgood), "\n");
cccl := List(Filtered(ConjugacyClasses(H), c -> Order(Representative(c)) = 7),
             Representative);;
Print("CAL0_N_CLASSES_ORDER7 ", Length(cccl), "\n");
CClassOf := function(z) local i;
  for i in [1..Length(cccl)] do
    if IsConjugate(H, z, cccl[i]) then return i; fi; od; return 0; end;;
Print("CAL0_REFINED_PASSPORTS ", Set(List(cgood, t -> CClassOf(t[1]))), "\n");
Print("CAL0_RIGIDITY_ALL_ONE ",
      ForAll(Set(List(cgood, t -> CClassOf(t[1]))),
             r -> Number(cgood, t -> CClassOf(t[1]) = r) = 504), "\n");
NH := Normalizer(SymmetricGroup(9), H);;
Print("CAL0_N_S9_ORDER ", Size(NH), "\n");
Print("CAL0_N_DESSINS ", Length(Orbits(NH, cgood, OnTuples)), "\n");
Print("CAL0_AUT_DESSIN ", Size(Centralizer(SymmetricGroup(9), H)), "\n");
Print("CAL0_POWERMAP_ORBIT_ON_7CLASSES ",
      List([1,2,3,4,5,6], n -> [n, List(cccl, z -> CClassOf(z^n))]), "\n");
Print("\nDONE\n");
QUIT;

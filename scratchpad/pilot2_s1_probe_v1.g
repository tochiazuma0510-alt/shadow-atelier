#############################################################################
## pilot2_s1_probe_v1.g -- PILOT-2 spec S1/S2 minimal exact computation.
##
## Scope (frozen before running, ruling 1796):
##   (i)   relator test on the machine-parsed BelyiDB skeleton triple
##   (ii)  group = PSL(2,8) (order 504), transitive, primitive, genus 4 by RH
##   (iii) the [9,9,9] passport: G-orbits, refined passports (class triples),
##         rigidity, N_{S9}-orbits
##   (iv)  the census pair (X4,Y4) rebuilt from the producer's own construction,
##         its refined passport, and the unique simultaneous conjugator to the
##         matching DB passport member
##   (v)   the S3 x C2 (relabelling x mirror) action and the (Z/9)^* branch-cycle
##         (Galois) action on the set of refined passports
## Nothing numerical/analytic. Pure integer group theory.
#############################################################################

Read("search/week3-psl-common.g");;
Read("scratchpad/pilot2_s1_triple_v1.g");;

Print("SCHEMA pilot2-s1-probe/v1\n");
Print("SRC_SHA16 ", P2SrcSha16, "\n");

#### ---- (i) relator, cycle types -----------------------------------------
lam := P2Stored;;
Print("REL_lam1lam2lam3_is_id ", lam[1]*lam[2]*lam[3] = (), "\n");
Print("REL_lam3lam2lam1_is_id ", lam[3]*lam[2]*lam[1] = (), "\n");
Print("CYCLE_TYPES ", List(lam, p -> CycleLengths(p, [1..9])), "\n");
Print("ORDERS ", List(lam, Order), "\n");

#### ---- (ii) group, transitivity, primitivity, genus ----------------------
G := Group(lam[1], lam[2]);;
Print("G_ORDER ", Size(G), "\n");
Print("G_IS_PSL28 ", IsomorphismGroups(G, PSL(2,8)) <> fail, "\n");
Print("G_TRANSITIVE ", IsTransitive(G, [1..9]), "\n");
Print("G_PRIMITIVE ", IsPrimitive(G, [1..9]), "\n");
Print("G_SIMPLE ", IsSimpleGroup(G), "\n");
d := 9;;
rh := -2*d + Sum(lam, p -> d - Length(Orbits(Group(p), [1..d])));;
Print("RH_2g_minus_2 ", rh, "\n");
Print("RH_GENUS ", (rh+2)/2, "\n");
Print("DB_GENUS_FIELD ", P2Genus, "\n");

#### ---- (iii) conjugacy classes of order 9, indexed by power maps ---------
# fix a generator gg of one nonsplit torus; classes are C[k] = class of gg^k.
els9 := Filtered(AsList(G), z -> Order(z) = 9);;
Print("N_ELEMENTS_ORDER9 ", Length(els9), "\n");
gg := els9[1];;
ccl9 := [];;                      # list of class representatives, indexed 1,2,4
clsidx := [];;                    # clsidx[k] = index into ccl9 for gg^k
for k in [1,2,4] do Add(ccl9, gg^k); od;
ClassOf := function(z)
  local i;
  for i in [1..Length(ccl9)] do
    if IsConjugate(G, z, ccl9[i]) then return i; fi;
  od;
  return 0;
end;;
Print("CLASS_LABELS_ARE gg^1,gg^2,gg^4\n");
Print("CLASS_OF_gg_inverse ", ClassOf(gg^-1), " (1 means gg ~ gg^-1)\n");
Print("CLASS_SIZES ", List(ccl9, z -> Size(ConjugacyClass(G, z))), "\n");
Print("POWER_MAP_ON_CLASSES ",
      List([1,2,4,5,7,8], n -> [n, List(ccl9, z -> ClassOf(z^n))]), "\n");

#### ---- the [9,9,9] passport ---------------------------------------------
# workshop convention: triple (x,y,z) with x*y*z = id (x over 0, y over 1,
# z over infinity), all of cycle type [9].
good := [];;
for x in els9 do
  for y in els9 do
    if Order(x*y) = 9 then
      Add(good, [x, y, (x*y)^-1]);
    fi;
  od;
od;
Print("N_TRIPLES_xyz_id_all_order9 ", Length(good), "\n");
gen := Filtered(good, t -> Size(Group(t[1], t[2])) = 504);;
Print("N_TRIPLES_GENERATING ", Length(gen), "\n");
Print("N_TRIPLES_NONGENERATING ", Length(good) - Length(gen), "\n");

# refined passport = ordered class triple
RP := function(t) return List(t{[1,2,3]}, ClassOf); end;;
rps := List(gen, RP);;
rpset := Set(rps);;
Print("REFINED_PASSPORTS_PRESENT ", rpset, "\n");
Print("REFINED_PASSPORT_COUNTS ",
      List(rpset, r -> [r, Number(rps, s -> s = r)]), "\n");
Print("RIGIDITY_each_count_over_504 ",
      List(rpset, r -> Number(rps, s -> s = r)/504), "\n");

# G-orbits under simultaneous conjugation (OnTuples)
orb := Orbits(G, gen, OnTuples);;
Print("N_G_ORBITS ", Length(orb), "\n");
Print("G_ORBIT_SIZES ", List(orb, Length), "\n");
Print("G_ORBIT_REFINED_PASSPORTS ", List(orb, o -> RP(o[1])), "\n");

NS := Normalizer(SymmetricGroup(9), G);;
Print("NORMALISER_IN_S9_ORDER ", Size(NS), "\n");
orbN := Orbits(NS, gen, OnTuples);;
Print("N_S9NORMALISER_ORBITS ", Length(orbN), "\n");
Print("S9NORM_ORBIT_SIZES ", List(orbN, Length), "\n");

#### ---- (iv) the census pair (X4,Y4) --------------------------------------
CheckGF8();;
SMat := MakeMatGF8(1,0,1,1);;  TMat := MakeMatGF8(4,3,1,5);;
SPerm := MatToPermGF8(SMat);;  TPerm := MatToPermGF8(TMat);;
WPerm := SPerm * TPerm^-1;;
X4 := WPerm^2;;
Y4 := SPerm^-1 * X4 * SPerm;;
P4 := Group(X4, Y4);;
Print("CENSUS_P4_ORDER ", Size(P4), "\n");
Print("CENSUS_X4 ", X4, "\n");
Print("CENSUS_Y4 ", Y4, "\n");
Print("CENSUS_Z4 ", (X4*Y4)^-1, "\n");
Print("CENSUS_ORDERS ", [Order(X4), Order(Y4), Order(X4*Y4)], "\n");
Print("CENSUS_CYCLE_TYPES ",
      List([X4, Y4, (X4*Y4)^-1], p -> CycleLengths(p, [1..9])), "\n");
Print("CENSUS_BRAID_REL_holds ", X4*Y4*X4 = Y4*X4*Y4, "\n");
Print("CENSUS_SAME_GROUP_AS_DB ", P4 = G, "\n");
ctriple := [X4, Y4, (X4*Y4)^-1];;
Print("CENSUS_REFINED_PASSPORT ", RP(ctriple), "\n");

# match against the DB passport members (all 6), in all 6 orderings, allowing
# mirror; report every exact S9-simultaneous conjugacy found and its conjugator.
dbtriples := P2Passport;;
Print("DB_PASSPORT_RELATOR_t3t2t1 ",
      List(dbtriples, t -> t[3]*t[2]*t[1] = ()), "\n");
# put every DB member into the workshop order x*y*z = id by reversal
dbw := List(dbtriples, t -> [t[3], t[2], t[1]]);;
Print("DBW_ALL_xyz_id ", ForAll(dbw, t -> t[1]*t[2]*t[3] = ()), "\n");
Print("DBW_REFINED_PASSPORTS ", List(dbw, RP), "\n");

Relabel := function(t, p)   # p a permutation of [1,2,3]; repair the relator
  local a, b;
  a := t[1^p];; b := t[2^p];;
  return [a, b, (a*b)^-1];
end;;
Mirror := function(t) return [t[1]^-1, t[3]^-1, t[2]^-1]; end;;

Print("MATCH_TABLE (member,relabel,mirror,conjugator_or_fail)\n");
for i in [1..Length(dbw)] do
  for p in AsList(SymmetricGroup(3)) do
    for m in [0,1] do
      tt := Relabel(dbw[i], p);;
      if m = 1 then tt := Mirror(tt); fi;
      c := RepresentativeAction(SymmetricGroup(9), tt, ctriple, OnTuples);;
      if c <> fail then
        Print("  MATCH member=", i, " relabel=", p, " mirror=", m,
              " conj=", c, " conj_in_G=", c in G,
              " conj_in_NS9=", c in NS, "\n");
      fi;
    od;
  od;
od;
Print("CENTRALISER_OF_CENSUS_PAIR_IN_S9 ",
      Size(Centralizer(SymmetricGroup(9), P4)), "\n");

#### ---- (v) group actions on the set of refined passports ----------------
# relabelling: S3 permutes the ordered class triple.
# mirror: transposes positions 2,3 (inverses preserve these classes).
# branch-cycle/Galois: n in (Z/9)^* acts by the power map on each class.
Print("RP_LIST ", rpset, "\n");
for p in AsList(SymmetricGroup(3)) do
  Print("RELABEL ", p, " -> ",
        List(rpset, r -> Position(rpset, [r[1^p], r[2^p], r[3^p]])), "\n");
od;
Print("MIRROR -> ",
      List(rpset, r -> Position(rpset, [r[1], r[3], r[2]])), "\n");
pw := List(ccl9, z -> z);;
for n in [1,2,4,5,7,8] do
  Print("GALOIS n=", n, " -> ",
        List(rpset, r -> Position(rpset, List(r, i -> ClassOf(ccl9[i]^n)))),
        "\n");
od;
# orbit of OUR refined passport under <S3 relabel, mirror> and under Galois
Print("OUR_RP_POSITION ", Position(rpset, RP(ctriple)), "\n");
Print("DONE\n");
QUIT;

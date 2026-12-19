#############################################################################
## pilot2_s1_probe_v3.g -- two-sided calibration of the field-of-moduli
## criterion used in PILOT-2's S2/G-5' design.
##
## Criterion (to be calibrated):
##   passport rigid (one G-class of triples per ordered class triple)
##   => Galois acts on the refined passports by the cyclotomic power map;
##   dessins = N_{S_d}(G)-orbits of triples;
##   => field of moduli of a dessin has degree = size of the orbit of its
##      refined passport under { power map } modulo { N_{S_d}(G)-fusion }.
##
## Calibration A (KNOWN ANSWER Q):        PILOT-1 target, 9T27 [7,2,3], g=0.
## Calibration B (KNOWN ANSWER Q(sqrt-7)): KMSV Example 5.27, a (7,7,7)
##   triple generating PSL(2,7) = GL(3,2) on 7 points, genus 3, whose
##   published quartic and Belyi map have coefficients in Q(omega),
##   omega = (-1+sqrt(-7))/2  (KMSV printed pp.49-51).
## The two calibrations differ EXACTLY in whether the outer automorphism of
## the monodromy group is realised inside the ambient symmetric group.
#############################################################################

Print("SCHEMA pilot2-s1-probe/v3\n");

CalibrateB := function()
  local d, s0, s1, si, G, els, ccl, ClassOf, good, rps, rpset, NS, orbN,
        part1, part2, r, n, PowShift, ord, i;
  d := 7;
  s0 := (1,2,3,4,5,6,7);
  s1 := (1,6,2,5,7,3,4);
  si := (1,5,3,6,2,4,7);
  Print("\n===== CALIBRATION B: KMSV Example 5.27, (7,7,7), PSL(2,7) =====\n");
  Print("B_REL_s0s1si ", s0*s1*si = (), "  B_REL_sis1s0 ", si*s1*s0 = (), "\n");
  G := Group(s0, s1);
  Print("B_G_ORDER ", Size(G), "  TRANSITIVE ", IsTransitive(G,[1..d]),
        "  PRIMITIVE ", IsPrimitive(G,[1..d]), "\n");
  Print("B_RH_2g_minus_2 ",
        -2*d + Sum([s0,s1,si], p -> d - Length(Orbits(Group(p),[1..d]))), "\n");
  Print("B_AUT_DESSIN_centralizer ", Size(Centralizer(SymmetricGroup(d), G)), "\n");
  ccl := List(Filtered(ConjugacyClasses(G), c -> Order(Representative(c)) = 7),
              Representative);
  Print("B_N_CLASSES_ORDER7 ", Length(ccl), "\n");
  ClassOf := function(z) local i;
    for i in [1..Length(ccl)] do
      if IsConjugate(G, z, ccl[i]) then return i; fi; od; return 0; end;
  els := Filtered(AsList(G), z -> Order(z) = 7);
  good := [];
  for i in els do for n in els do
    if Order(i*n) = 7 and Size(Group(i,n)) = Size(G) then
      Add(good, [i, n, (i*n)^-1]); fi;
  od; od;
  Print("B_N_GENERATING_TRIPLES ", Length(good), "\n");
  rps := List(good, t -> List(t, ClassOf));
  rpset := Set(rps);
  Print("B_REFINED_PASSPORTS ", rpset, "\n");
  Print("B_COUNTS ", List(rpset, r -> Number(rps, s -> s=r)), "\n");
  Print("B_RIGIDITY_ALL_ONE ",
        ForAll(rpset, r -> Number(rps, s -> s=r) = Size(G)), "\n");
  NS := Normalizer(SymmetricGroup(d), G);
  Print("B_N_S7_OF_G_ORDER ", Size(NS), "  OUTER_REALISED_IN_S7 ",
        Size(NS) > Size(G), "\n");
  orbN := Orbits(NS, good, OnTuples);
  Print("B_N_DESSINS ", Length(orbN), "\n");
  part1 := Set(List(orbN, o -> Set(List(o, t -> List(t, ClassOf)))));
  Print("B_PARTITION_by_normaliser ", part1, "\n");
  PowShift := function(r, n) return List(r, i -> ClassOf(ccl[i]^n)); end;
  for n in [1..6] do
    Print("B_POWERMAP n=", n, " on classes ",
          List(ccl, z -> ClassOf(z^n)), "\n");
  od;
  part2 := Set(List(rpset, r -> Set(List([1..6], n -> PowShift(r,n)))));
  Print("B_PARTITION_by_powermap ", part2, "\n");
  Print("B_PARTITIONS_EQUAL ", part1 = part2, "\n");
  Print("B_PREDICTED_FIELD_DEGREE_of_each_dessin ",
        List(orbN, o -> Length(Set(List([1..6],
             n -> PowShift(List(o[1], ClassOf), n))))
             / Length(Set(List(o, t -> List(t, ClassOf))))), "\n");
  Print("B_KMSV_PUBLISHED_FIELD Q(omega), omega=(-1+sqrt(-7))/2, degree 2\n");
end;;

CalibrateB();
Print("\nDONE\n");
QUIT;

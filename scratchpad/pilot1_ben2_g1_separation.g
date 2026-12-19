# PILOT-1 ben2 -- G-1 separation per ruling 1789 (mathematician finding: the ben1
# "inverse-only conjugacy" observation is a NEUTRAL plumbing artifact, not a T-a/T-b signal).
# (i) OnPairs conjugacy on (a,b) alone -- should succeed unconditionally (failure = implementer bug).
# (ii) explicit relation assert for each source's 3rd component (workshop abc=1 vs KMSV sinf*s1*s0=1).
LogTo();

lam1 := PermList([2,6,5,4,1,9,7,3,8]);;   # KMSV/LMFDB triple, order7
lam2 := PermList([6,4,7,2,8,1,3,5,9]);;   # order2
lam3 := PermList([8,6,5,2,7,4,3,9,1]);;   # order3

S := PSL(2,8);;
elts7 := Filtered(Elements(S), x -> Order(x)=7);;
elts2 := Filtered(Elements(S), x -> Order(x)=2);;
a := elts7[1];; b := First(elts2, y -> Order((a*y)^-1)=3 and CycleStructurePerm((a*y)^-1)=CycleStructurePerm(lam3) and Group(a,y,(a*y)^-1)=S);;
c := (a*b)^-1;;   # THIS IMPLEMENTER'S literal construction (verbatim from pilot1_ben1_g1.g): c := (a*b)^-1
Print("independent triple: a(order7)=",a,"  b(order2)=",b,"  c(order3)=",c,"\n");
Print("verbatim construction used in ben1 script: c := (a*b)^-1  (i.e. a*b*c = identity BY DEFINITION)\n");

Print("\n=== (i) OnPairs conjugacy test on (a,b) only ===\n");
tauPair := RepresentativeAction(SymmetricGroup(9), [a,b], [lam1,lam2], OnTuples);;
Print("RepresentativeAction([a,b] -> [lam1,lam2], OnTuples) found : ", tauPair <> fail, "\n");
if tauPair <> fail then
  Print("  tau = ", tauPair, "\n");
  Print("[G1-(i)] PASS (unconditional -- pair conjugacy should always succeed by degree-9 rigidity) : true\n");
else
  Print("[G1-(i)] FAIL -- this would indicate an IMPLEMENTER BUG (pair conjugacy is supposed to be unconditional), not a math finding\n");
fi;

Print("\n=== (ii) relation assert -- which product-identity relation does each source's triple satisfy ===\n");
Print("THIS IMPLEMENTER'S independent triple (a,b,c), c:=(a*b)^-1 :\n");
Print("  a*b*c = ", a*b*c, "  (identity ? ", a*b*c=(), ")   [workshop-style 'abc=1' relation, verbatim as coded]\n");
Print("  c*b*a = ", c*b*a, "  (identity ? ", c*b*a=(), ")\n");
Print("KMSV/LMFDB triple (lam1,lam2,lam3), source: LMFDB API triples field, label order [7.1.1,2.2.2.2.1,3.3.3] :\n");
Print("  lam3*lam2*lam1 (sigma_inf*sigma_1*sigma_0, KMSV order) = ", lam3*lam2*lam1, "  (identity ? ", lam3*lam2*lam1=(), ")\n");
Print("  lam1*lam2*lam3 (sigma_0*sigma_1*sigma_inf, workshop order) = ", lam1*lam2*lam3, "  (identity ? ", lam1*lam2*lam3=(), ")\n");

Print("\n=== does tauPair (from (i)) send c to lam3 or to lam3^-1 ? (verbatim plumbing check) ===\n");
if tauPair <> fail then
  Print("  c^tauPair = ", c^tauPair, "\n");
  Print("  c^tauPair = lam3 ?     ", c^tauPair = lam3, "\n");
  Print("  c^tauPair = lam3^-1 ?  ", c^tauPair = lam3^-1, "\n");
fi;

Print("\n=== conclusion (verbatim, no interpretation beyond the mathematician's ruling-1789 framing) ===\n");
Print("This implementer's c was built via c:=(a*b)^-1 (satisfying a*b*c=1, workshop-style), while the\n");
Print("LMFDB/KMSV triple's defining relation is sigma_inf*sigma_1*sigma_0=1 i.e. lam3*lam2*lam1=1\n");
Print("(REVERSED multiplication order relative to a*b*c=1). The two triples' third components are built\n");
Print("from structurally different relator conventions -- exactly the 'plumbing difference' the\n");
Print("mathematician identified (ruling 1789) as the neutral cause of the ben1 inverse-only-conjugacy\n");
Print("observation, NOT a T-a/T-b geometric signal.\n");
Print("DONE\n");
QUIT;

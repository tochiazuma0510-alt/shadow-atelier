## scratchpad/diag_m3_timing_v1.g -- diagnostic timing probe (throwaway, not the checker)
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

LogStep := function(msg)
  AppendTo("scratchpad/diag_m3_timing_v1.log", msg, " t=", GAPLIB_WallElapsedMs(), "\n");
end;;

PrintTo("scratchpad/diag_m3_timing_v1.log", "start t=", GAPLIB_WallElapsedMs(), "\n");

BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

Read("search/iso_census83_deep15_data.g");;
Rec154161 := First(DEEP15, r -> r.id = [1152, 154161]);;

LogStep("before BuildWindow");

genElts := List(Rec154161.words, w -> EvalString(w));;
N := Subgroup(B3, genElts);;
LogStep("subgroup built, index=" );
idxOk := (Index(B3, N) = Rec154161.index);;
LogStep(Concatenation("index checked idxOk=", String(idxOk)));

hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
LogStep("nat hom built");
Gimg := Image(hm);;
LogStep(Concatenation("Gimg order=", String(Size(Gimg))));

isoQ := IsomorphismPermGroup(Gimg);;
LogStep("isoQ built");
s1 := Image(isoQ, Image(hm, ga));;
s2 := Image(isoQ, Image(hm, gb));;
LogStep("s1,s2 built");

Bq := Group(s1, s2);;
LogStep(Concatenation("Bq order=", String(Size(Bq)), " degree=", String(Length(MovedPoints(Bq)))));

xx := s1^2;; yy := s2^2;;
PN := Group(xx, yy);;
LogStep(Concatenation("PN order=", String(Size(PN)), " degree=", String(Length(MovedPoints(PN)))));

P := DerivedSubgroup(PN);;
LogStep(Concatenation("P order=", String(Size(P)), " degree=", String(Length(MovedPoints(P)))));

PP := DerivedSubgroup(P);;
LogStep(Concatenation("PP order=", String(Size(PP)), " degree=", String(Length(MovedPoints(PP)))));

natMap := NaturalHomomorphismByNormalSubgroup(P, PP);;
LogStep("natMap built");
Pab := Image(natMap);;
LogStep(Concatenation("Pab order=", String(Size(Pab))));

invariants := AbelianInvariants(Pab);;
LogStep(Concatenation("invariants=", String(invariants)));

## hypothesis: Pab inherits an expensive (degree-1152) representation from P via natMap;
## re-encode into a PcGroup for cheap element arithmetic.
isoPabPc := IsomorphismPcGroup(Pab);;
LogStep("isoPabPc built");
PabPc := Image(isoPabPc);;
LogStep(Concatenation("PabPc order=", String(Size(PabPc))));

elemsPabPc := Elements(PabPc);;
LogStep(Concatenation("Elements(PabPc) count=", String(Length(elemsPabPc))));

ord4 := Filtered(elemsPabPc, e -> Order(e) = 4);;
LogStep(Concatenation("ord4 count=", String(Length(ord4))));

g1 := ord4[1];; g2 := ord4[2];;
LogStep("picked g1,g2 (may not be independent, just timing test)");

sub12 := Subgroup(PabPc, [g1,g2]);;
LogStep("Subgroup(g1,g2) built");
sz12 := Size(sub12);;
LogStep(Concatenation("Size(sub12)=", String(sz12)));

sub1 := Subgroup(PabPc,[g1]);;
sub2 := Subgroup(PabPc,[g2]);;
LogStep("sub1,sub2 built");
intr := Intersection(sub1,sub2);;
LogStep(Concatenation("Intersection size=", String(Size(intr))));

## now the 16-combo ExponentsInBasis-style search, repeated 100x to see per-call cost
testElt := g1^2 * g2^3;;
cnt := 0;;
for rep in [1..100] do
  for aa in [0..3] do
    for bb in [0..3] do
      if g1^aa * g2^bb = testElt then cnt := cnt + 1; fi;
    od;
  od;
od;
LogStep(Concatenation("100x16x16 combo search done, matches=", String(cnt)));

# one GroupHomomorphismByImages + Image test (mimic actionFn), then push through to PabPc
psi := GroupHomomorphismByImages(PN, PN, [xx,yy], [xx, yy]);;
LogStep(Concatenation("trivial psi built, fail?=", String(psi=fail)));
imgtest := Image(psi, P);;
LogStep(Concatenation("Image(psi,P) computed, equal P=", String(imgtest=P)));

preim1 := PreImagesRepresentative(natMap, PreImagesRepresentative(isoPabPc, g1));;
LogStep("preim1 (via PabPc->Pab->P) computed");
img1 := Image(isoPabPc, Image(natMap, preim1));;
LogStep(Concatenation("img1=g1 check=", String(img1=g1)));

LogStep("ALL DONE");
QUIT;

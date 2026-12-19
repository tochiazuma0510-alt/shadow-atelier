## Probe: confirm cohomolo's Cohomolo(chr,false,true,false,file) modrelvals
## convention matches the reading used in the S3.5 driver design (relval for
## relator i, basis j = eps-coordinate under class vec), by cross-checking
## against a genuinely constructed extension group + real group arithmetic,
## on a SMALL test module (p=2, dim=2, the reg2 self-extension block, which
## has a known nonsplit structure) before trusting the formula more broadly.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
LoadPackage("cohomolo");;

S4grp := Group((1,2),(1,3,4));;
theta := (1,2);; tau := (1,3,4);;
FS4 := FreeGroup(2);;
FqS4 := FS4 / [FS4.1^2, FS4.2^3, (FS4.1*FS4.2)^4];;
rels := RelatorsOfFpGroup(FqS4);;
Print("num relators = ", Length(rels), "\n");
Print("rel1 = ", rels[1], "  (expect FS4.1^2)\n");
Print("rel2 = ", rels[2], "  (expect FS4.2^3)\n");
Print("rel3 = ", rels[3], "  (expect (FS4.1*FS4.2)^4)\n");
Print("rel1 = FS4.1^2 : ", rels[1] = FS4.1^2, "\n");
Print("rel2 = FS4.2^3 : ", rels[2] = FS4.2^3, "\n");

## Use the reg2 dim-1... actually use a dim-2 module with nonzero H2: p2_d2_a2b0c0
## (a=2,b=0,c=0 -> V = triv (+) triv, dim2). From census: dim_H2_S4 = 4 for this one.
## Use instead p2_d2_a0b0c1 (D block alone, dim2, dim_H2_S4=1) -- smaller, only 2 classes.
triv_a := [[Z(2)^0]];; triv_b := [[Z(2)^0]];;
V4norm := Filtered(NormalSubgroups(S4grp), n -> Size(n) = 4)[1];;
quoS3 := NaturalHomomorphismByNormalSubgroup(S4grp, V4norm);;
S3q := Image(quoS3);;
gl22 := GL(2,2);;
isoS3toGL22 := IsomorphismGroups(S3q, gl22);;
D_a := Image(isoS3toGL22, Image(quoS3, theta));;
D_b := Image(isoS3toGL22, Image(quoS3, tau));;
ma := D_a;; mb := D_b;; ## dim 2, socle D (a=0,b=0,c=1)

chr := CHR(S4grp, 2, FqS4, [ma, mb]);;
h2 := SecondCohomologyDimension(chr);;
Print("dim H2(S4,V) for D block = ", h2, "  (expect 1, per census)\n");

## Trigger modrelvals computation the same way NonsplitExtension does.
Cohomolo(chr, false, true, false, "scratchpad/.tmp_probe_s35_cohomolo");;
Print("codim2 = ", chr.codim2, "\n");
Print("IsBound(chr.modrelvals) = ", IsBound(chr.modrelvals), "\n");
if IsBound(chr.modrelvals) then
  Print("modrelvals = ", chr.modrelvals, "\n");
fi;

## Now build BOTH extensions (vec=[0] split, vec=[1] nonsplit) and cross-check
## eps_Delta = U0^2, eps_delta = W0^3 computed via REAL group arithmetic
## against the formula eps[j] = sum_k vec[k]*modrelvals[k][i][j] mod p
## (i=1 for a^2 relator = eps_Delta, i=2 for b^3 relator = eps_delta).
for vec in [[0],[1]] do
  Print("\n--- vec = ", vec, " ---\n");
  if vec = [0] then
    Eext := SplitExtensionCHR(chr);;
  else
    Eext := NonsplitExtension(chr, vec);;
  fi;
  Print("Size(Eext) = ", Size(Eext), " (expect 24*", 2^h2, "=", 24*2^h2, ")\n");
  iso := IsomorphismPcGroup(Eext);;
  Epc := Image(iso);;
  EGpc := List(GeneratorsOfGroup(Eext), g -> Image(iso,g));;
  ng := 2;; dim := 2;;
  U0 := EGpc[1];; W0 := EGpc[2];;
  ## V-basis images
  Vgens := EGpc{[ng+1 .. ng+dim]};;
  ## decode a group element g (known to lie in <Vgens>) into F_2-coordinates
  ## by brute-force search over F_2^dim (dim small, fine).
  DecodeV := function(g)
    local a1,a2,cand;
    for a1 in [0,1] do for a2 in [0,1] do
      cand := Vgens[1]^a1 * Vgens[2]^a2;
      if cand = g then return [a1,a2]; fi;
    od; od;
    Error("DecodeV: element not in <Vgens> as expected");
  end;;
  epsDeltaGroup := DecodeV(U0^2);;
  epsDeltaFormula := List([1..dim], j -> (Sum([1..h2], k -> vec[k]*chr.modrelvals[k][1][j]) mod 2));;
  Print("eps_Delta (group arith) = ", epsDeltaGroup, "   (formula) = ", epsDeltaFormula,
        "   MATCH=", epsDeltaGroup=epsDeltaFormula, "\n");
  epsDeltaGroupB := DecodeV(W0^3);;
  epsDeltaFormulaB := List([1..dim], j -> (Sum([1..h2], k -> vec[k]*chr.modrelvals[k][2][j]) mod 2));;
  Print("eps_delta (group arith) = ", epsDeltaGroupB, "   (formula) = ", epsDeltaFormulaB,
        "   MATCH=", epsDeltaGroupB=epsDeltaFormulaB, "\n");
od;

Print("\nPROBE_DONE\n");
QUIT;

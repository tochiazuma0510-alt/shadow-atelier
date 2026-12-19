# koubou158_completeness_p4side_v1.g
# Package 1 (cheap corroboration), P4 side: B4 Artin presentation -> kernel
# of B4 -> S4 (index 24) via Reidemeister-Schreier -> Tietze-simplified
# presentation -> LowIndexSubgroupsFpGroup(.,6) count + abelianizations, to
# compare against Phat's (already computed: 44298 subgroups, all torsion-
# free abelianizations -- search/certs/koubou158_completeness_probe1_v1_raw.json).
Read("search/probe/wac_v1/gap_output_prelude.g");

F := FreeGroup("s1","s2","s3");;
s1 := F.1;; s2 := F.2;; s3 := F.3;;
B := F / [ s1*s2*s1*(s2*s1*s2)^-1, s2*s3*s2*(s3*s2*s3)^-1, s1*s3*(s3*s1)^-1 ];;

hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
Print("hom defined, checking...\n");
P := Kernel(hom);;
Print("Kernel computed, index=", Index(B,P), "\n");

pres := PresentationSubgroup(B, P);;
Print("PresentationSubgroup done, tietze gens=", pres!.tietze[TZ_NUMGENS],
      " rels=", pres!.tietze[TZ_NUMRELS], "\n");

TzGoGo(pres);;
Print("After TzGoGo, tietze gens=", pres!.tietze[TZ_NUMGENS],
      " rels=", pres!.tietze[TZ_NUMRELS], "\n");

Psimpl := FpGroupPresentation(pres);;
Print("Psimpl generator count: ", Length(GeneratorsOfGroup(Psimpl)), "\n");
Print("Psimpl relator count: ", Length(RelatorsOfFpGroup(Psimpl)), "\n");
Print("Psimpl abelian invariants: ", AbelianInvariants(Psimpl), "\n");

low4 := LowIndexSubgroupsFpGroup(Psimpl, 6);;
Print("P4side low_index_le6_count=", Length(low4), "\n");
abel4 := List(low4, H -> AbelianInvariants(H));;

# Compact comparison: histogram of abelianization RANKS (free rank = number
# of 0-entries in AbelianInvariants; torsion parts recorded separately),
# since the raw list is too large to eyeball directly.
rankHist := rec();;
torsionCount := 0;;
for a in abel4 do
  r := Length(Filtered(a, x -> x = 0));
  if Length(a) > r then torsionCount := torsionCount + 1; fi;
  key := String(r);
  if IsBound(rankHist.(key)) then
    rankHist.(key) := rankHist.(key) + 1;
  else
    rankHist.(key) := 1;
  fi;
od;
Print("P4side rank histogram: ", rankHist, "\n");
Print("P4side torsion_subgroup_count: ", torsionCount, "\n");

PrintTo("search/certs/koubou158_completeness_p4side_v1_raw.json",
  "{\n",
  "  \"B4_kernel_index\": ", Index(B,P), ",\n",
  "  \"psimpl_gen_count\": ", Length(GeneratorsOfGroup(Psimpl)), ",\n",
  "  \"psimpl_rel_count\": ", Length(RelatorsOfFpGroup(Psimpl)), ",\n",
  "  \"psimpl_abelian_invariants\": ", AbelianInvariants(Psimpl), ",\n",
  "  \"P4side_low_index_le6_count\": ", Length(low4), ",\n",
  "  \"P4side_rank_histogram\": ", rankHist, ",\n",
  "  \"P4side_torsion_subgroup_count\": ", torsionCount, "\n",
  "}\n"
);

Print("P4SIDE_DONE\n");

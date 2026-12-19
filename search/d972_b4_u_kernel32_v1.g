#############################################################################
## d972_b4_u_kernel32_v1.g -- canonical index-32 kernel probe.
##
## The parity rows of the 158-relator presentation kill the map
## U_M -> (C2)^5 sending generators 1..5 to the standard basis and
## generator 6 to their sum.  This script constructs that map from the
## canonical v2 input and asks GAP for a Reidemeister--Schreier presentation
## of its kernel.  The output is deliberately diagnostic until an
## independently replayable Schreier certificate is added.
#############################################################################

if LoadPackage("json") <> true then
  Error("U kernel32 v1: GAP json package unavailable");
fi;

D972UKInput := "search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
if IsBound(D972_B4_U_KERNEL32_INPUT) then
  D972UKInput := D972_B4_U_KERNEL32_INPUT;
fi;
D972UKOutput := Filename(DirectoryTemporary(),
  "d972_b4_u_kernel32_v1.json");;
if IsBound(D972_B4_U_KERNEL32_OUTPUT) then
  D972UKOutput := D972_B4_U_KERNEL32_OUTPUT;
fi;
D972UKSourceSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972UKRelSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972UKRho := [[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]];;

D972UKJoin := function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;
D972UKJson := function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("U kernel32 JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972UKJson(x[i]));;
  return Concatenation("[",D972UKJoin(p,","),"]");
end;;
D972UKSignedWord := function(a,fg)
  local w,v;
  w:=One(fg[1]);;
  for v in a do
    if v>0 then w:=w*fg[v]; else w:=w*fg[-v]^-1; fi;
  od;
  return w;
end;;

D972UKSource := StringFile(D972UKInput);;
if D972UKSource=fail then Error("U kernel32 v1: canonical input missing"); fi;
if HexSHA256(D972UKSource)<>D972UKSourceSha then
  Error("U kernel32 v1: canonical source SHA drift");
fi;
D972UKObj := JsonStringToGap(D972UKSource);;
if not IsRecord(D972UKObj) or
   D972UKObj.schema<>"d972-b4-p2-magnus-input/v2" or
   Length(D972UKObj.all_relators)<>158 or
   D972UKObj.rho_words<>D972UKRho or
   D972UKObj.all_relators_sha256<>D972UKRelSha then
  Error("U kernel32 v1: canonical input gate failed");
fi;

D972UKF := FreeGroup(6);; D972UKFG := GeneratorsOfGroup(D972UKF);;
D972UKRels := List(D972UKObj.all_relators,
  w->D972UKSignedWord(w,D972UKFG));;
D972UKU := D972UKF/D972UKRels;;
D972UKUG := GeneratorsOfGroup(D972UKU);;
D972UKAb := AbelianInvariants(D972UKU);;
Print("B4_U_KERNEL32_INPUT_PASS source_sha256=",D972UKSourceSha,
  " relator_sha256=",D972UKRelSha," relators=",Length(D972UKRels),
  " abelian_invariants=",D972UKAb,"\n");

## Build E=(C2)^5 and the prescribed map directly on the six U generators.
D972UKE := AbelianGroup([2,2,2,2,2]);;
D972UKEG := GeneratorsOfGroup(D972UKE);;
D972UKImages := Concatenation(D972UKEG,[Product(D972UKEG)]);;
D972UKPhi := GroupHomomorphismByImages(D972UKU,D972UKE,
  D972UKUG,D972UKImages);;
D972UKRelImages := List(D972UKObj.all_relators,
  w->D972UKSignedWord(w,D972UKImages));;
D972UKRelatorsKill := ForAll(D972UKRelImages,IsOne);
D972UKImage := Image(D972UKPhi);;
D972UKImageSize := Size(D972UKImage);;
D972UKSurjective := (D972UKImageSize=32);
Print("B4_U_KERNEL32_MAP relators_killed=",D972UKRelatorsKill,
  " image_size=",D972UKImageSize," surjective=",D972UKSurjective,"\n");
if not D972UKRelatorsKill or not D972UKSurjective then
  Error("U kernel32 v1: target map gate failed");
fi;

## Kernel(phi) is normal and has index exactly 32 because the image is E.
D972UK := Kernel(D972UKPhi);;
D972UKKernelG := GeneratorsOfGroup(D972UK);;
Print("B4_U_KERNEL32_KERNEL generators=",Length(D972UKKernelG),"\n");

## GAP can reuse the quotient structure carried by the fp homomorphism when
## obtaining this table.  We retain the table in the receipt for an eventual
## independent Schreier checker.
D972UKTable := CosetTable(D972UKU,D972UK);;
D972UKCosets := Length(D972UKTable[1]);;
Print("B4_U_KERNEL32_COSET_TABLE cosets=",D972UKCosets,
  " columns=",Length(D972UKTable),"\n");
if D972UKCosets<>32 then
  Error("U kernel32 v1: expected 32 cosets");
fi;

D972UKPres := PresentationSubgroupRrs(D972UKU,D972UKTable,"k");;
D972UKPG := GeneratorsOfPresentation(D972UKPres);;
## PresentationSubgroupRrs returns a Tietze record, not an fp group.
D972UKPresFp := FpGroupPresentation(D972UKPres);;
D972UKPR := RelatorsOfFpGroup(D972UKPresFp);;
D972UKPLens := List(D972UKPR,Length);;
Print("B4_U_KERNEL32_RRS generators=",Length(D972UKPG),
  " relators=",Length(D972UKPR),"\n");

## Optional Tietze simplification is bounded by a caller switch.  Even a
## zero-generator output remains diagnostic until its transformation data
## are independently replayed.
D972UKSimplify := false;;
if IsBound(D972_B4_U_KERNEL32_SIMPLIFY) then
  D972UKSimplify := D972_B4_U_KERNEL32_SIMPLIFY;
fi;
D972UKSimpleGens := -1;; D972UKSimpleRels := -1;;
if D972UKSimplify then
  D972UKIso := IsomorphismSimplifiedFpGroup(D972UKPresFp);;
  D972UKSimple := Range(D972UKIso);;
  D972UKSimpleGens := Length(GeneratorsOfGroup(D972UKSimple));;
  D972UKSimpleRels := Length(RelatorsOfFpGroup(D972UKSimple));;
  Print("B4_U_KERNEL32_SIMPLIFIED generators=",D972UKSimpleGens,
    " relators=",D972UKSimpleRels,"\n");
fi;

D972UKTableJson := D972UKJson(D972UKTable);;
D972UKTableSha := HexSHA256(D972UKTableJson);;
D972UKImagesBits := [[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],
  [0,0,0,1,0],[0,0,0,0,1],[1,1,1,1,1]];;
D972UKOutJson := Concatenation(
  "{\"schema\":\"d972-b4-u-kernel32/v1\",",
  "\"status\":\"RRS_DIAGNOSTIC_ONLY\",",
  "\"source_sha256\":\"",D972UKSourceSha,"\",",
  "\"relator_sha256\":\"",D972UKRelSha,"\",",
  "\"relator_count\":158,\"original_generator_count\":6,",
  "\"abelian_invariants\":",D972UKJson(D972UKAb),",",
  "\"target_type\":\"C2^5\",\"target_order\":32,",
  "\"generator_image_bits\":",D972UKJson(D972UKImagesBits),",",
  "\"relators_killed\":",D972UKJson(D972UKRelatorsKill),",",
  "\"image_size\":",String(D972UKImageSize),",",
  "\"kernel_index\":32,\"coset_count\":",String(D972UKCosets),",",
  "\"coset_table_sha256\":\"",D972UKTableSha,"\",",
  "\"rrs_generator_count\":",String(Length(D972UKPG)),",",
  "\"rrs_relator_count\":",String(Length(D972UKPR)),",",
  "\"rrs_relator_lengths\":",D972UKJson(D972UKPLens),",",
  "\"simplify_requested\":",D972UKJson(D972UKSimplify),",",
  "\"simplified_generator_count\":",D972UKJson(D972UKSimpleGens),",",
  "\"simplified_relator_count\":",D972UKJson(D972UKSimpleRels),",",
  "\"proof_level\":\"DIAGNOSTIC_NO_REPLAYABLE_SCHREIER_CERTIFICATE\",",
  "\"coset_table\":",D972UKTableJson,"}");;
D972UKFout:=OutputTextFile(D972UKOutput,false);;
SetPrintFormattingStatus(D972UKFout,false);;
PrintTo(D972UKFout,Concatenation(D972UKOutJson,"\n"));;
CloseStream(D972UKFout);;
Print("B4_U_KERNEL32_RECEIPT output=",D972UKOutput,
  " status=RRS_DIAGNOSTIC_ONLY\n");
QUIT;

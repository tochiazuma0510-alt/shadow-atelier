#############################################################################
## d972_b4_u_structure_v1.g -- exact structural probe for U_M.
##
## This lane consumes the canonical v2 JSON directly, records the exact
## six-generator presentation, and asks GAP for a Tietze simplification.
## A simplifier result is diagnostic only: a terminal U_M ~= C2^5 claim
## requires replayable maps/derivations, not an opaque IsOne/Size call.
#############################################################################

if LoadPackage("json") <> true then
  Error("U structure v1: GAP json package unavailable");
fi;

D972USInput := "search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
if IsBound(D972_B4_U_STRUCTURE_INPUT) then
  D972USInput := D972_B4_U_STRUCTURE_INPUT;
fi;
D972USOutput := Filename(DirectoryTemporary(),
  "d972_b4_u_structure_v1.json");;
if IsBound(D972_B4_U_STRUCTURE_OUTPUT) then
  D972USOutput := D972_B4_U_STRUCTURE_OUTPUT;
fi;
D972USSourceSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972USRelSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972USRho := [[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]];;

D972USJoin := function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;
D972USJson := function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("U structure JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972USJson(x[i]));;
  return Concatenation("[",D972USJoin(p,","),"]");
end;;
D972USSignedWord := function(a,fg)
  local w,v;
  w:=One(fg[1]);;
  for v in a do
    if v>0 then w:=w*fg[v]; else w:=w*fg[-v]^-1; fi;
  od;
  return w;
end;;
D972USSigned := function(w)
  local e,o,i,g,n,j;
  e:=ExtRepOfObj(w);; o:=[];; i:=1;;
  while i<=Length(e) do
    g:=e[i];; n:=e[i+1];;
    if n>0 then for j in [1..n] do Add(o,g); od;
    else for j in [1..-n] do Add(o,-g); od; fi;
    i:=i+2;
  od;
  return o;
end;;

D972USSource := StringFile(D972USInput);;
if D972USSource=fail then Error("U structure v1: canonical input missing"); fi;
if HexSHA256(D972USSource)<>D972USSourceSha then
  Error("U structure v1: canonical source SHA drift");
fi;
D972USObj := JsonStringToGap(D972USSource);;
if not IsRecord(D972USObj) or
   D972USObj.schema<>"d972-b4-p2-magnus-input/v2" or
   Length(D972USObj.all_relators)<>158 or
   D972USObj.rho_words<>D972USRho or
   D972USObj.all_relators_sha256<>D972USRelSha then
  Error("U structure v1: canonical input gate failed");
fi;

D972USF := FreeGroup(6);; D972USG := GeneratorsOfGroup(D972USF);;
D972USRels := List(D972USObj.all_relators,
  w->D972USSignedWord(w,D972USG));;
D972USU := D972USF/D972USRels;;
D972USUG := GeneratorsOfGroup(D972USU);;
D972USAb := AbelianInvariants(D972USU);;
Print("B4_U_STRUCTURE_INPUT_PASS source_sha256=",D972USSourceSha,
  " relator_sha256=",D972USRelSha," relators=",Length(D972USRels),
  " abelian_invariants=",D972USAb,"\n");

## Tietze simplification is a finite, reproducible diagnostic.  Keep the
## simplified relator list in the receipt so a later checker can bind it.
D972USIso := IsomorphismSimplifiedFpGroup(D972USU);;
D972USS := Range(D972USIso);;
D972USSG := GeneratorsOfGroup(D972USS);;
D972USSRels := RelatorsOfFpGroup(D972USS);;
D972USLens := List(D972USSRels,Length);;
D972USSimpleWords := List(D972USSRels,D972USSigned);
D972USSimpleWordsSha := HexSHA256(D972USJson(D972USSimpleWords));;
Print("B4_U_STRUCTURE_SIMPLIFIED generators=",Length(D972USSG),
  " relators=",Length(D972USSRels)," lengths=",D972USLens,"\n");

## These are syntactic diagnostics on the simplified presentation only.  In
## particular, they do not call fp-group equality (which can launch another
## unbounded coset computation), and they do not label U finite without an
## independently replayable inverse/Tietze certificate.
D972USShape := (Length(D972USSG)=5);;
D972USInvolutionRelators := List([1..5],i->Position(D972USSimpleWords,[i,i])<>fail);;
D972USCommutatorRelators := [];;
for i in [1..5] do for j in [i+1..5] do
  Add(D972USCommutatorRelators,
    Position(D972USSimpleWords,[i,j,-i,-j])<>fail);
od; od;

D972USOutJson := Concatenation(
  "{\"schema\":\"d972-b4-u-structure/v1\",",
  "\"status\":\"SIMPLIFIED_DIAGNOSTIC_ONLY\",",
  "\"source_sha256\":\"",D972USSourceSha,"\",",
  "\"relator_sha256\":\"",D972USRelSha,"\",",
  "\"relator_count\":158,\"original_generator_count\":6,",
  "\"abelian_invariants\":",D972USJson(D972USAb),",",
  "\"simplified_generator_count\":",String(Length(D972USSG)),",",
  "\"simplified_relator_count\":",String(Length(D972USSRels)),",",
  "\"simplified_relator_lengths\":",D972USJson(D972USLens),",",
  "\"simplified_relator_words_sha256\":\"",D972USSimpleWordsSha,"\",",
  "\"simplified_relator_words\":",D972USJson(D972USSimpleWords),",",
  "\"expected_elementary_abelian_shape\":",D972USJson(D972USShape),",",
  "\"direct_involution_relators\":",D972USJson(D972USInvolutionRelators),",",
  "\"direct_commutator_relators\":",D972USJson(D972USCommutatorRelators),",",
  "\"proof_level\":\"DIAGNOSTIC_NO_INVERSE_Tietze_CERTIFICATE\"}");;
D972USFout:=OutputTextFile(D972USOutput,false);;
SetPrintFormattingStatus(D972USFout,false);;
PrintTo(D972USFout,Concatenation(D972USOutJson,"\n"));;
CloseStream(D972USFout);;
Print("B4_U_STRUCTURE_RECEIPT output=",D972USOutput,
  " status=SIMPLIFIED_DIAGNOSTIC_ONLY\n");
QUIT;

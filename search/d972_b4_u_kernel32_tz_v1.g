#############################################################################
## d972_b4_u_kernel32_tz_v1.g -- proof-oriented Tietze stage driver.
##
## This file is deliberately versioned and leaves the frozen kernel32 driver
## untouched.  It builds exactly the canonical RRS presentation, initializes
## GAP's generator-image tracing, and applies at most one elementary
## TzEliminateGen1 operation per logged stage.  Each stage records the old
## generator list, the defining relator used by the elimination, the new
## image/preimage maps, and a digest of the current presentation.  A later
## independent checker can replay the elementary substitutions from the first
## RRS relator list; this is not a Size/Isomorphism claim.
#############################################################################

if LoadPackage("json") <> true then
  Error("U kernel32 Tz v1: json package unavailable");
fi;

D972UKTZV1Path := "search/d972_b4_u_kernel32_v1.g";;
D972UKTZV1Sha :=
  "cce5d773239d41f8f79ae4ba33852fbba30ffa1019dca7a92e5a200b92938f09";;
D972UKTZV1Input := "search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
D972UKTZV1SourceSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972UKTZV1RelSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972UKTZV1Output := Filename(DirectoryTemporary(),
  "d972_b4_u_kernel32_tz_v1.json");;
if IsBound(D972_B4_U_KERNEL32_TZ_OUTPUT) then
  D972UKTZV1Output := D972_B4_U_KERNEL32_TZ_OUTPUT;
fi;
D972UKTZV1MaxStages := 10000;;
if IsBound(D972_B4_U_KERNEL32_TZ_MAXSTAGES) then
  D972UKTZV1MaxStages := D972_B4_U_KERNEL32_TZ_MAXSTAGES;
fi;

## Extract the frozen v1 immediately before its optional simplification and
## receipt.  The prefix still performs all canonical input/map/RRS gates.
D972UKTZV1Src := StringFile(D972UKTZV1Path);;
if D972UKTZV1Src = fail or HexSHA256(D972UKTZV1Src) <> D972UKTZV1Sha then
  Error("U kernel32 Tz v1: frozen source SHA drift");
fi;
D972UKTZV1Cut := PositionSublist(D972UKTZV1Src,
  "## Optional Tietze simplification is bounded");;
if D972UKTZV1Cut = fail then
  Error("U kernel32 Tz v1: simplification marker drift");
fi;
D972UKTZV1Tmp := Filename(DirectoryTemporary(),
  "d972_b4_u_kernel32_tz_v1_prefix.g");;
FileString(D972UKTZV1Tmp,D972UKTZV1Src{[1..D972UKTZV1Cut-1]});;
Read(D972UKTZV1Tmp);;

if not IsBound(D972UKPres) or not IsBound(D972UKTable) or
   Length(D972UKTable[1]) <> 32 then
  Error("U kernel32 Tz v1: RRS prefix did not produce 32-coset kernel");
fi;

## RRS is already a Tietze presentation.  Keep the original RRS generator
## names as the tracing base; no opaque FpGroup simplifier is called here.
D972UKTZV1RrsGens := GeneratorsOfPresentation(D972UKPres);;
D972UKTZV1RrsRels := RelatorsOfPresentation(D972UKPres);;
D972UKTZV1OldGens := ShallowCopy(D972UKTZV1RrsGens);;
TzInitGeneratorImages(D972UKPres);;
TzOptions(D972UKPres).printLevel := 0;;
TzOptions(D972UKPres).generatorsLimit := 0;;
TzOptions(D972UKPres).eliminationsLimit := 1;;
TzOptions(D972UKPres).expandLimit := 100000;;
TzOptions(D972UKPres).lengthLimit := 2^31-1;;

D972UKTZV1Signed := function(w)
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
D972UKTZV1Json := function(x)
  local p,i,names;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if IsRecord(x) then
    names:=SortedList(RecNames(x));;
    p:=List(names,i->Concatenation("\"",i,"\":",
      D972UKTZV1Json(x.(i))));;
    return Concatenation("{",JoinStringsWithSeparator(p,","),"}");
  fi;
  if not IsList(x) then Error("U kernel32 Tz v1: JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972UKTZV1Json(x[i]));;
  return Concatenation("[",JoinStringsWithSeparator(p,","),"]");
end;;
D972UKTZV1Canonical := function(rels)
  local out,w;
  out:=[];
  for w in rels do
    if Length(w)>0 then Add(out,w); fi;
  od;
  Sort(out);
  return out;
end;;
D972UKTZV1DigestWords := function(words)
  return HexSHA256(D972UKTZV1Json(D972UKTZV1Canonical(words)));
end;;
D972UKTZV1DigestPresentation := function()
  local rels;
  rels:=List(RelatorsOfPresentation(D972UKPres),D972UKTZV1Signed);;
  return D972UKTZV1DigestWords(rels);
end;;
D972UKTZV1Words := function(ws)
  return List(ws,D972UKTZV1Signed);
end;;

D972UKTZV1Initial := D972UKTZV1Words(D972UKTZV1RrsRels);;
D972UKTZV1Stages := [];;
D972UKTZV1Status := "UNKNOWN_STAGE_LIMIT";;
D972UKTZV1Stage := 0;;
Print("B4_U_KERNEL32_TZ_INPUT_PASS source_sha256=",D972UKTZV1SourceSha,
  " relator_sha256=",D972UKTZV1RelSha," rrs_generators=",
  Length(D972UKTZV1RrsGens)," rrs_relators=",Length(D972UKTZV1RrsRels),
  " initial_presentation_sha256=",D972UKTZV1DigestPresentation(),"\n");

## Do not ask TzGo to run its opaque multi-step loop.  One TzEliminateGen1
## call is one elementary generator substitution (plus GAP's deterministic
## free cancellation/sorting).  The before/after maps and presentation
## digest are sufficient for an independent replay implementation.
while D972UKTZV1Stage < D972UKTZV1MaxStages and
      Length(GeneratorsOfPresentation(D972UKPres)) > 0 do
  D972UKTZV1BeforeAbs := ShallowCopy(GeneratorsOfPresentation(D972UKPres));;
  D972UKTZV1BeforeG := List(D972UKTZV1BeforeAbs,
    D972UKTZV1Signed);;
  D972UKTZV1BeforeR := List(RelatorsOfPresentation(D972UKPres),
    D972UKTZV1Signed);;
  D972UKTZV1BeforeDigest := D972UKTZV1DigestPresentation();;
  D972UKTZV1BeforeCount := Length(D972UKTZV1BeforeG);;
  ## TzEliminateGens with eliminationsLimit=1 performs one pivot search and
  ## then removes its redundant generator bookkeeping.  It is used instead
  ## of TzGo so no hidden multi-loop simplifier runs.
  TzEliminateGens(D972UKPres);;
  D972UKTZV1AfterAbs := ShallowCopy(GeneratorsOfPresentation(D972UKPres));;
  D972UKTZV1AfterG := List(D972UKTZV1AfterAbs,
    D972UKTZV1Signed);;
  D972UKTZV1AfterR := List(RelatorsOfPresentation(D972UKPres),
    D972UKTZV1Signed);;
  D972UKTZV1AfterDigest := D972UKTZV1DigestPresentation();;
  D972UKTZV1AfterCount := Length(D972UKTZV1AfterG);;
  D972UKTZV1NewMap := TzImagesOldGens(D972UKPres);;
  if D972UKTZV1AfterCount >= D972UKTZV1BeforeCount then
    D972UKTZV1Status := "UNKNOWN_NO_ELEMENTARY_ELIMINATION";
    break;
  fi;
  D972UKTZV1Removed := Filtered(D972UKTZV1BeforeAbs,
    x->not x in D972UKTZV1AfterAbs);;
  if Length(D972UKTZV1Removed) <> 1 then
    D972UKTZV1Status := "UNKNOWN_MULTI_GENERATOR_STAGE";
    break;
  fi;
  D972UKTZV1PivotWord := D972UKTZV1Signed(D972UKTZV1Removed[1]);;
  if Length(D972UKTZV1PivotWord) <> 1 then
    D972UKTZV1Status := "UNKNOWN_PIVOT_WORD_SHAPE";
    break;
  fi;
  D972UKTZV1Pivot := AbsInt(D972UKTZV1PivotWord[1]);;
  D972UKTZV1Defining := Filtered(D972UKTZV1BeforeR,
    r->Number(r,z->AbsInt(z)=D972UKTZV1Pivot)=1);;
  if Length(D972UKTZV1Defining)=0 then
    D972UKTZV1Status := "UNKNOWN_MISSING_DEFINING_RELATOR";
    break;
  fi;
  Add(D972UKTZV1Stages,rec(stage:=D972UKTZV1Stage+1,
    before_generator_count:=D972UKTZV1BeforeCount,
    after_generator_count:=D972UKTZV1AfterCount,
    before_relator_count:=Length(D972UKTZV1BeforeR),
    after_relator_count:=Length(D972UKTZV1AfterR),
    before_digest:=D972UKTZV1BeforeDigest,
    after_digest:=D972UKTZV1AfterDigest,
    before_generators:=D972UKTZV1BeforeG,
    after_generators:=D972UKTZV1AfterG,
    pivot:=D972UKTZV1Pivot,
    defining_relator_candidates:=D972UKTZV1Defining,
    old_generator_images:=D972UKTZV1Words(D972UKTZV1NewMap)));
  D972UKTZV1Stage:=D972UKTZV1Stage+1;;
od;
if Length(GeneratorsOfPresentation(D972UKPres))=0 then
  D972UKTZV1Status := "COMPLETE_TZ_ZERO_GENERATORS";
elif D972UKTZV1Stage >= D972UKTZV1MaxStages then
  D972UKTZV1Status := "UNKNOWN_STAGE_LIMIT";
fi;

D972UKTZV1FinalG := List(GeneratorsOfPresentation(D972UKPres),
  D972UKTZV1Signed);;
D972UKTZV1FinalR := List(RelatorsOfPresentation(D972UKPres),
  D972UKTZV1Signed);;
D972UKTZV1JsonText := Concatenation(
  "{\"schema\":\"d972-b4-u-kernel32-tz/v1\",",
  "\"status\":",D972UKTZV1Json(D972UKTZV1Status),",
  "\"source_sha256\":",D972UKTZV1Json(D972UKTZV1SourceSha),",
  "\"relator_sha256\":",D972UKTZV1Json(D972UKTZV1RelSha),",
  "\"frozen_v1_sha256\":",D972UKTZV1Json(D972UKTZV1Sha),",
  "\"rrs_generator_count\":",String(Length(D972UKTZV1OldGens)),",
  "\"rrs_relator_count\":",String(Length(D972UKTZV1Initial)),",
  "\"initial_relators\":",D972UKTZV1Json(D972UKTZV1Initial),",
  "\"stage_count\":",String(Length(D972UKTZV1Stages)),",
  "\"stages\":",D972UKTZV1Json(D972UKTZV1Stages),",
  "\"final_generators\":",D972UKTZV1Json(D972UKTZV1FinalG),",
  "\"final_relators\":",D972UKTZV1Json(D972UKTZV1FinalR),",
  "\"proof_level\":\"ELEMENTARY_TZ_REPLAY_REQUIRED\"}");;
D972UKTZV1Out:=OutputTextFile(D972UKTZV1Output,false);;
SetPrintFormattingStatus(D972UKTZV1Out,false);;
PrintTo(D972UKTZV1Out,Concatenation(D972UKTZV1JsonText,"\n"));;
CloseStream(D972UKTZV1Out);;
Print("B4_U_KERNEL32_TZ_FINAL_MARKER status=",D972UKTZV1Status,
  " stages=",Length(D972UKTZV1Stages)," final_generators=",
  Length(D972UKTZV1FinalG)," output=",D972UKTZV1Output,"\n");
QUIT;

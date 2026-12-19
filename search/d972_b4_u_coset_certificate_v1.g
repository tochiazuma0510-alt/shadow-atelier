#############################################################################
## Exact trivial-subgroup Todd--Coxeter certificate for U_M.
##
## This is a separate lane from the bounded low-index and broken exploratory
## KBMAG files.  It consumes the corrected v2 JSON, runs the library Felsch
## enumerator on all 158 original relators, and emits the complete coset table
## plus canonical representatives.  A 32-row table is still accepted only by
## the independent Python checker, which validates every relator, inverse
## column, transitivity, and the explicit C2^5 lower-bound map.
#############################################################################

if LoadPackage("json") <> true then
  Error("U coset certificate: json package unavailable");
fi;

D972UCInput := "search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
D972UCOutput := Filename(DirectoryTemporary(),
  "d972_b4_u_coset_certificate_v1.json");;
if IsBound(D972_B4_U_COSET_INPUT) then D972UCInput:=D972_B4_U_COSET_INPUT; fi;
if IsBound(D972_B4_U_COSET_OUTPUT) then D972UCOutput:=D972_B4_U_COSET_OUTPUT; fi;
D972UCSourceSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972UCRelSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;

D972UCJoin := function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;
D972UCJson := function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("U coset JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972UCJson(x[i]));;
  return Concatenation("[",D972UCJoin(p,","),"]");
end;;
D972UCSigned := function(a,fg)
  local w,v;
  w:=One(fg[1]);;
  for v in a do
    if v>0 then w:=w*fg[v]; else w:=w*fg[-v]^-1; fi;
  od;
  return w;
end;;
D972UCSignedWord := function(w)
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

D972UCSource := StringFile(D972UCInput);;
if D972UCSource=fail or HexSHA256(D972UCSource)<>D972UCSourceSha then
  Error("U coset certificate: corrected source SHA drift");
fi;
D972UCObj := JsonStringToGap(D972UCSource);;
if not IsRecord(D972UCObj) or
   D972UCObj.schema<>"d972-b4-p2-magnus-input/v2" or
   Length(D972UCObj.all_relators)<>158 or
   D972UCObj.all_relators_sha256<>D972UCRelSha then
  Error("U coset certificate: canonical input gate failed");
fi;

D972UCF := FreeGroup(6);; D972UCG := GeneratorsOfGroup(D972UCF);;
D972UCRels := List(D972UCObj.all_relators,
  w->D972UCSigned(w,D972UCG));;
D972UCU := D972UCF/D972UCRels;;
Print("B4_U_COSET_INPUT_PASS source_sha256=",D972UCSourceSha,
  " relator_sha256=",D972UCRelSha," relators=",Length(D972UCRels),"\n");

## The Felsch enumerator constructs a trivial-subgroup table directly.  The
## returned 12-column table alternates g,g^-1 for each of six generators.
D972UCTable12 := GAPTCENUM.CosetTableFromGensAndRels(
  FreeGeneratorsOfFpGroup(D972UCU),RelatorsOfFpGroup(D972UCU),[]);;
D972UCIndex := IndexCosetTab(D972UCTable12);;
if D972UCIndex>0 then
  CheckCosetTableFpGroup(D972UCU,D972UCTable12);;
fi;
D972UCPositive := List([1..D972UCIndex],i->
  List([1..6],j->D972UCTable12[2*j-1][i]));;

## Representatives are reconstructed from the table itself by a BFS from
## coset 1.  They are not used as an opaque order claim; the checker verifies
## each transition and relator independently.
D972UCReps:=[];; D972UCSeen:=[];;
if D972UCIndex>0 then
  D972UCReps[1]:=[];; D972UCSeen:=[1];;
  for D972UCi in [1..Length(D972UCSeen)] do
    D972UCc:=D972UCSeen[D972UCi];;
    for D972UCj in [1..6] do
      D972UCd:=D972UCPositive[D972UCc][D972UCj];;
      if not IsBound(D972UCReps[D972UCd]) then
        D972UCReps[D972UCd]:=Concatenation(D972UCReps[D972UCc],[D972UCj]);;
        Add(D972UCSeen,D972UCd);;
      fi;
    od;
  od;
fi;
D972UCConnected:=Length(D972UCSeen)=D972UCIndex;;
D972UCStatus:="UNKNOWN";;
if D972UCIndex=32 and D972UCConnected then D972UCStatus:="COMPLETE_INDEX_32_TABLE"; fi;

D972UCJsonText:=Concatenation(
  "{\"schema\":\"d972-b4-u-coset-certificate/v1\",",
  "\"status\":",D972UCJson(D972UCStatus),",
  "\"source_sha256\":",D972UCJson(D972UCSourceSha),",
  "\"relator_sha256\":",D972UCJson(D972UCRelSha),",
  "\"relator_count\":158,\"index\":",String(D972UCIndex),",
  "\"connected\":",D972UCJson(D972UCConnected),",
  "\"table_positive\":",D972UCJson(D972UCPositive),",
  "\"representatives\":",D972UCJson(D972UCReps),"}");;
D972UCOut:=OutputTextFile(D972UCOutput,false);;
SetPrintFormattingStatus(D972UCOut,false);;
PrintTo(D972UCOut,Concatenation(D972UCJsonText,"\n"));;
CloseStream(D972UCOut);;
Print("B4_U_COSET_DONE index=",D972UCIndex,
  " connected=",D972UCConnected," output=",D972UCOutput,"\n");
if D972UCStatus="COMPLETE_INDEX_32_TABLE" then
  Print("B4_U_COSET_FINAL_MARKER status=COMPLETE_INDEX_32_TABLE\n");
else
  Print("B4_U_COSET_FINAL_MARKER status=UNKNOWN\n");
fi;
QUIT;

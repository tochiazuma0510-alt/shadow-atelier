#############################################################################
## d972_b4_u_anupq_kernel_v1.g -- exploratory finite p-quotients of K.
##
## This lane is intentionally K-level: a nonidentity exact norm in a finite
## quotient of K is enough for B4-A after taking core_U(kernel), since
## [U:K]=32.  It does not claim a six-generator U permutation receipt.
#############################################################################

if LoadPackage("json")<>true then Error("ANUPQ K: json package unavailable"); fi;
if not IsBound(PQuotient) then Error("ANUPQ K: PQuotient is unavailable"); fi;

D972ANInput:="search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
D972ANWords:="search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
D972ANOutput:=Filename(DirectoryTemporary(),"d972_b4_u_anupq_kernel_v1.json");;
if IsBound(D972_B4_ANUPQ_INPUT) then D972ANInput:=D972_B4_ANUPQ_INPUT; fi;
if IsBound(D972_B4_ANUPQ_WORDS) then D972ANWords:=D972_B4_ANUPQ_WORDS; fi;
if IsBound(D972_B4_ANUPQ_OUTPUT) then D972ANOutput:=D972_B4_ANUPQ_OUTPUT; fi;
D972ANSourceSha:="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972ANRelSha:="12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972ANNormSha:="ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e";;
D972ANRho:=[[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]];;

D972ANJoin:=function(xs,sep)
  local z,i; if Length(xs)=0 then return ""; fi; z:=xs[1];
  for i in [2..Length(xs)] do z:=Concatenation(z,sep,xs[i]); od; return z;
end;;
D972ANJson:=function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\""); fi;
  if x=true then return "true"; fi; if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("ANUPQ JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972ANJson(x[i]));
  return Concatenation("[",D972ANJoin(p,","),"]");
end;;
D972ANSigned:=function(w)
  local e,o,i,g,n,j; e:=ExtRepOfObj(w); o:=[]; i:=1;
  while i<=Length(e) do g:=e[i]; n:=e[i+1];
    if n>0 then for j in [1..n] do Add(o,g); od;
    else for j in [1..-n] do Add(o,-g); od; fi; i:=i+2;
  od; return o;
end;;
D972ANSignedWord:=function(row,fg)
  local w,x; w:=One(fg[1]);
  for x in row do if x>0 then w:=w*fg[x]; else w:=w*fg[-x]^-1; fi; od;
  return w;
end;;
D972ANRhoMap:=function(w,fg,imgs)
  return MappedWord(w,fg,imgs);
end;;

D972ANSource:=StringFile(D972ANInput);;
if D972ANSource=fail or HexSHA256(D972ANSource)<>D972ANSourceSha then Error("ANUPQ source SHA drift"); fi;
D972ANObj:=JsonStringToGap(D972ANSource);;
if D972ANObj.schema<>"d972-b4-p2-magnus-input/v2" or
   Length(D972ANObj.all_relators)<>158 or D972ANObj.rho_words<>D972ANRho or
   D972ANObj.all_relators_sha256<>D972ANRelSha then Error("ANUPQ source gate failed"); fi;
D972ANWordSource:=StringFile(D972ANWords);;
if D972ANWordSource=fail then Error("ANUPQ word artifact missing"); fi;
D972ANWordObj:=JsonStringToGap(D972ANWordSource);;
if D972ANWordObj.schema<>"d972-b4-word-key-artifact/v1" or
   D972ANWordObj.count<>972 then Error("ANUPQ word artifact gate failed"); fi;

D972ANF:=FreeGroup(6);; D972ANFG:=GeneratorsOfGroup(D972ANF);;
D972ANRels:=List(D972ANObj.all_relators,w->D972ANSignedWord(w,D972ANFG));;
D972ANU:=D972ANF/D972ANRels;; D972ANUG:=GeneratorsOfGroup(D972ANU);;
D972ANE:=AbelianGroup([2,2,2,2,2]);; D972ANEG:=GeneratorsOfGroup(D972ANE);;
D972ANPhi:=GroupHomomorphismByImages(D972ANU,D972ANE,D972ANUG,
  Concatenation(D972ANEG,[Product(D972ANEG)]));;
D972ANK:=Kernel(D972ANPhi);; D972ANTable:=CosetTable(D972ANU,D972ANK);;
if Length(D972ANTable)<>12 or Length(D972ANTable[1])<>32 then Error("ANUPQ index drift"); fi;
Print("B4_ANUPQ_INPUT_PASS source_sha256=",D972ANSourceSha,
  " relator_sha256=",D972ANRelSha," norm_sha256=",D972ANNormSha,
  " index=32\n");

## Rebuild exactly the ordinary GAP RRS presentation of K.
D972ANAug:=AugmentedCosetTableRrs(D972ANU,D972ANTable,2,"k");;
D972ANAug.subgroupRelators:=RewriteSubgroupRelators(D972ANAug,D972ANAug.groupRelators);;
D972ANT:=PresentationAugmentedCosetTable(D972ANAug,"k");;
TzOptions(D972ANT).protected:=D972ANT!.tree[TR_PRIMARY];;
TzHandleLength1Or2Relators(D972ANT);; D972ANT!.hasRun1Or2:=true;
TzOptions(D972ANT).protected:=0;; TzSort(D972ANT);;
D972ANKfp:=FpGroupPresentation(D972ANT);;
D972ANKgens:=GeneratorsOfGroup(D972ANKfp);;
if Length(D972ANKgens)<>132 or Length(RelatorsOfFpGroup(D972ANKfp))<>4695 then
  Error("ANUPQ RRS dimensions drift"); fi;
Print("B4_ANUPQ_RRS_PASS generators=132 relators=4695\n");

## Construct exact six-generator norm words and rewrite them into K's RRS
## basis.  Removing primary words from a copied augmented table makes the
## public GAP RewriteSubgroupRelators routine return only the requested lift.
D972ANCopy:=CopiedAugmentedCosetTable(D972ANAug);;
D972ANCopy.primaryGeneratorWords:=[];;
D972ANFree:=FreeGroupOfFpGroup(D972ANU);; D972ANFreeG:=GeneratorsOfGroup(D972ANFree);;
D972ANRhoFree:=[(D972ANFreeG[3]*D972ANFreeG[5]*D972ANFreeG[6])^-1,
 D972ANFreeG[3],D972ANFreeG[5],(D972ANFreeG[1]*D972ANFreeG[2]*D972ANFreeG[3])^-1,
 (D972ANFreeG[1]*D972ANFreeG[4]*D972ANFreeG[5])^-1,D972ANFreeG[1]];;
D972ANNormFree:=function(row)
  local jf,a,orb,v,t,z;
  jf:=One(D972ANFreeG[1]);;
  for a in row do
    if a=1 then jf:=jf*D972ANFreeG[1]; elif a=-1 then jf:=jf*D972ANFreeG[1]^-1;
    elif a=2 then jf:=jf*D972ANFreeG[4]; elif a=-2 then jf:=jf*D972ANFreeG[4]^-1;
    else Error("ANUPQ F2 alphabet drift"); fi;
  od;
  orb:=[];; v:=jf;; for t in [1..5] do Add(orb,v); v:=MappedWord(v,D972ANFreeG,D972ANRhoFree); od;
  z:=One(D972ANFreeG[1]);; for t in Reversed([1..5]) do z:=z*orb[t]; od; return z;
end;;
D972ANRewriteNorm:=function(w)
  local got;
  got:=RewriteSubgroupRelators(D972ANCopy,[w],[1]);;
  if Length(got)>1 then Error("ANUPQ norm rewrite is nonunique"); fi;
  if Length(got)=0 then return []; fi;
  return got[1];
end;;
D972ANNormRS:=[];; D972ANNormF2:=[];;
for D972ANRow in D972ANWordObj.rows do
  D972ANW:=D972ANNormFree(D972ANRow[3]);;
  Add(D972ANNormF2,D972ANRow[3]);;
  Add(D972ANNormRS,D972ANRewriteNorm(D972ANW));;
od;
if Length(D972ANNormRS)<>972 then Error("ANUPQ norm count drift"); fi;
Print("B4_ANUPQ_NORM_REWRITE_PASS count=972\n");

D972ANClasses:=[];;
D972ANClassBounds:=[2,3];;
if IsBound(D972_B4_ANUPQ_CLASSES) then D972ANClassBounds:=D972_B4_ANUPQ_CLASSES; fi;
for D972ANClass in D972ANClassBounds do
  Print("B4_ANUPQ_CLASS_BEGIN class=",D972ANClass,"\n");
  D972ANQ:=PQuotient(D972ANKfp,3,D972ANClass,4096,"combinatorial":noninteractive);;
  if D972ANQ=fail then
    Add(D972ANClasses,rec(class:=D972ANClass,status:="UNKNOWN_RESOURCE"));;
    Print("B4_ANUPQ_CLASS_UNKNOWN class=",D972ANClass,"\n"); continue;
  fi;
  D972ANMap:=EpimorphismQuotientSystem(D972ANQ);; D972ANH:=Image(D972ANMap);;
  D972ANQG:=List(D972ANKgens,g->Image(D972ANMap,g));;
  D972ANBad:=[];;
  for D972ANI in [1..972] do
    D972ANZ:=One(D972ANH);;
    for D972ANLetter in D972ANNormRS[D972ANI] do
      if D972ANLetter>0 then D972ANZ:=D972ANZ*D972ANQG[D972ANLetter];
      else D972ANZ:=D972ANZ*D972ANQG[-D972ANLetter]^-1; fi;
    od;
    if not IsOne(D972ANZ) then Add(D972ANBad,[D972ANI,D972ANZ]); fi;
  od;
  if Length(D972ANBad)>0 then D972ANClassStatus:="DEFECT";
  else D972ANClassStatus:="ALLPASS"; fi;
  Add(D972ANClasses,rec(class:=D972ANClass,status:=D972ANClassStatus,
    order:=Size(D972ANH),bad_count:=Length(D972ANBad)));
  Print("B4_ANUPQ_CLASS_DONE class=",D972ANClass," order=",Size(D972ANH),
    " bad_count=",Length(D972ANBad),"\n");
  if Length(D972ANBad)>0 then
    Print("B4_ANUPQ_FIRST_DEFECT class=",D972ANClass," index=",D972ANBad[1][1],"\n");
    break;
  fi;
od;
D972ANOut:=Concatenation("{\"schema\":\"d972-b4-u-anupq-kernel/v1\",",
  "\"source_sha256\":\"",D972ANSourceSha,"\",\"relator_sha256\":\"",D972ANRelSha,
  "\",\"norm_sha256\":\"",D972ANNormSha,"\",\"rs_generator_count\":132,",
  "\"rs_relator_count\":4695,\"norm_count\":972,\"classes\":",D972ANJson(D972ANClasses),"}");
D972ANFout:=OutputTextFile(D972ANOutput,false);; SetPrintFormattingStatus(D972ANFout,false);
PrintTo(D972ANFout,Concatenation(D972ANOut,"\n"));; CloseStream(D972ANFout);
Print("B4_ANUPQ_FINAL_MARKER output=",D972ANOutput,"\n");
QUIT;

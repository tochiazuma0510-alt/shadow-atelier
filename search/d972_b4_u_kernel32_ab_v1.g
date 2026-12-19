#############################################################################
## d972_b4_u_kernel32_ab_v1.g -- exact K_ab matrix producer.
##
## This is a fresh lane: it rebuilds the canonical U presentation, the
## surjection U -> C2^5, its 32-coset kernel, and the ordinary GAP
## Reidemeister--Schreier presentation.  The complete integer relator words
## are emitted so an independent Python checker can build the exponent-sum
## matrix and recompute Smith normal form without GAP internals.
#############################################################################

if LoadPackage("json")<>true then Error("K_ab v1: json package unavailable"); fi;
D972KAInput:="search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
if IsBound(D972_B4_U_KERNEL32_AB_INPUT) then D972KAInput:=D972_B4_U_KERNEL32_AB_INPUT; fi;
D972KAOutput:=Filename(DirectoryTemporary(),"d972_b4_u_kernel32_ab_v1.json");;
if IsBound(D972_B4_U_KERNEL32_AB_OUTPUT) then D972KAOutput:=D972_B4_U_KERNEL32_AB_OUTPUT; fi;
D972KASourceSha:="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972KARelSha:="12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972KARho:=[[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]];;

D972KAJoin:=function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;
D972KAJson:=function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("K_ab JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972KAJson(x[i]));;
  return Concatenation("[",D972KAJoin(p,","),"]");
end;;
D972KASignedWord:=function(a,fg)
  local w,v;
  w:=One(fg[1]);;
  for v in a do if v>0 then w:=w*fg[v]; else w:=w*fg[-v]^-1; fi; od;
  return w;
end;;
D972KASignedExt:=function(w)
  local e,out,i,g,n,j;
  e:=ExtRepOfObj(w);; out:=[];; i:=1;;
  while i<=Length(e) do
    g:=e[i];; n:=e[i+1];;
    if n>0 then for j in [1..n] do Add(out,g); od;
    else for j in [1..-n] do Add(out,-g); od; fi;
    i:=i+2;
  od;
  return out;
end;;

D972KASource:=StringFile(D972KAInput);;
if D972KASource=fail or HexSHA256(D972KASource)<>D972KASourceSha then
  Error("K_ab canonical source SHA drift");
fi;
D972KAObj:=JsonStringToGap(D972KASource);;
if not IsRecord(D972KAObj) or D972KAObj.schema<>"d972-b4-p2-magnus-input/v2" or
   Length(D972KAObj.all_relators)<>158 or D972KAObj.rho_words<>D972KARho or
   D972KAObj.all_relators_sha256<>D972KARelSha then
  Error("K_ab canonical input gate failed");
fi;

D972KAF:=FreeGroup(6);; D972KAFG:=GeneratorsOfGroup(D972KAF);;
D972KARels:=List(D972KAObj.all_relators,w->D972KASignedWord(w,D972KAFG));;
D972KAU:=D972KAF/D972KARels;; D972KAUG:=GeneratorsOfGroup(D972KAU);;
D972KAAb:=AbelianInvariants(D972KAU);;
Print("B4_U_KERNEL32_AB_INPUT_PASS source_sha256=",D972KASourceSha,
  " relator_sha256=",D972KARelSha," relators=158 abelian_invariants=",D972KAAb,"\n");

## The prescribed surjection: e_1,...,e_5 and e_1+...+e_5.
D972KAE:=AbelianGroup([2,2,2,2,2]);; D972KAEG:=GeneratorsOfGroup(D972KAE);;
D972KAImages:=Concatenation(D972KAEG,[Product(D972KAEG)]);;
D972KAPhi:=GroupHomomorphismByImages(D972KAU,D972KAE,D972KAUG,D972KAImages);;
D972KARelKill:=ForAll(List(D972KAObj.all_relators,w->D972KASignedWord(w,D972KAImages)),IsOne);;
D972KAEImage:=Image(D972KAPhi);; D972KAEOrder:=Size(D972KAEImage);;
if not D972KARelKill or D972KAEOrder<>32 then Error("K_ab map gate failed"); fi;
Print("B4_U_KERNEL32_AB_MAP_PASS relators_killed=true image_size=",D972KAEOrder,"\n");

D972KAK:=Kernel(D972KAPhi);; D972KATable:=CosetTable(D972KAU,D972KAK);;
if Length(D972KATable)<>12 or Length(D972KATable[1])<>32 then
  Error("K_ab expected 32-coset table drift");
fi;
D972KATableJson:=D972KAJson(D972KATable);;
D972KATableSha:=HexSHA256(D972KATableJson);;
Print("B4_U_KERNEL32_AB_COSET_PASS cosets=32 table_sha256=",D972KATableSha,"\n");

D972KAPres:=PresentationSubgroupRrs(D972KAU,D972KATable,"k");;
## RRS returns a Tietze record; converting it to an fp group exposes words
## in the current 132-generator free basis in a stable signed-list form.
D972KAPresFp:=FpGroupPresentation(D972KAPres);;
D972KAPresG:=GeneratorsOfGroup(D972KAPresFp);;
D972KAPresRels:=RelatorsOfFpGroup(D972KAPresFp);;
D972KARelWords:=List(D972KAPresRels,D972KASignedExt);;
if Length(D972KAPresG)<>132 or Length(D972KARelWords)<>4695 then
  Error("K_ab RRS presentation count drift: ",Length(D972KAPresG),"/",Length(D972KARelWords));
fi;
D972KARelWordsJson:=D972KAJson(D972KARelWords);;
D972KARelWordsSha:=HexSHA256(D972KARelWordsJson);;
D972KAAbK:=AbelianInvariants(D972KAPresFp);;
Print("B4_U_KERNEL32_AB_RRS generators=132 relators=4695 relword_sha256=",
  D972KARelWordsSha," gap_abelian_invariants=",D972KAAbK,"\n");

D972KAOut:=Concatenation(
  "{\"schema\":\"d972-b4-u-kernel32-ab/v1\",\"status\":\"AB_MATRIX_READY\",",
  "\"source_sha256\":\"",D972KASourceSha,"\",\"relator_sha256\":\"",D972KARelSha,"\",",
  "\"original_abelian_invariants\":",D972KAJson(D972KAAb),",",
  "\"target_type\":\"C2^5\",\"target_order\":32,\"relators_killed\":true,",
  "\"coset_count\":32,\"coset_table_sha256\":\"",D972KATableSha,"\",",
  "\"rrs_generator_count\":132,\"rrs_relator_count\":4695,",
  "\"rrs_relator_words_sha256\":\"",D972KARelWordsSha,"\",",
  "\"gap_abelian_invariants\":",D972KAJson(D972KAAbK),",",
  "\"generator_image_bits\":[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1],[1,1,1,1,1]],",
  "\"coset_table\":",D972KATableJson,",\"rrs_relator_words\":",D972KARelWordsJson,"}");
D972KAFout:=OutputTextFile(D972KAOutput,false);; SetPrintFormattingStatus(D972KAFout,false);
PrintTo(D972KAFout,Concatenation(D972KAOut,"\n"));; CloseStream(D972KAFout);
Print("B4_U_KERNEL32_AB_RECEIPT output=",D972KAOutput,
  " status=AB_MATRIX_READY\n");
QUIT;

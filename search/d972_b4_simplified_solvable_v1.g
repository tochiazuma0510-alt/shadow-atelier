#############################################################################
## d972_b4_simplified_solvable_v1.g -- exact 5/141 solvable-quotient lane.
##
## The input is the pinned 5-generator/141-relator transport receipt.  This
## driver is bounded by the requested prime list or integer size and never
## promotes an all-pass quotient to a terminal result.  A defect row exposes
## a pc presentation, all five generator images, and the first norm image so
## an independent checker can replay it without importing this file.
#############################################################################

if LoadPackage("json")<>true then Error("SQ v1: json package unavailable"); fi;
if not IsBound(EpimorphismSolvableQuotient) then
  Error("SQ v1: EpimorphismSolvableQuotient unavailable");
fi;

D972SQInput:="C:/Users/81905/AppData/Local/Temp/d972_b4_u_simplified_transport_v1_receipt.json";;
D972SQOutput:=Filename(DirectoryTemporary(),"d972_b4_simplified_solvable_v1.json");;
if IsBound(D972_B4_SOLVABLE_INPUT) then D972SQInput:=D972_B4_SOLVABLE_INPUT; fi;
if IsBound(D972_B4_SOLVABLE_OUTPUT) then D972SQOutput:=D972_B4_SOLVABLE_OUTPUT; fi;
D972SQTransportSha:="535d033019140e76cb9d3d7452b3e551c156f50ce74728b76bf6238d81806323";;
D972SQSourceSha:="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972SQRelSha:="12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972SQNormSha:="ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e";;
D972SQSimpleRelSha:="6d614c32365753d62477cad8803420ffa58bcca0b5d18b0e5eadaaf6bf81b35a";;
D972SQSimpleNormSha:="127f029a2bafc7f8adf249b8c5f37cda594b105d3e1b567ba00400771cdca63e";;

D972SQJoin:=function(xs,sep)
  local z,i;
  if Length(xs)=0 then return ""; fi;
  z:=xs[1]; for i in [2..Length(xs)] do z:=Concatenation(z,sep,xs[i]); od;
  return z;
end;;
D972SQJson:=function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\""); fi;
  if IsList(x) then
    p:=List([1..Length(x)],i->D972SQJson(x[i]));
    return Concatenation("[",D972SQJoin(p,","),"]");
  fi;
  Error("SQ v1 JSON type drift");
end;;
D972SQSigned:=function(row,gens)
  local w,x;
  w:=One(gens[1]);
  for x in row do
    if x>0 then w:=w*gens[x]; else w:=w*gens[-x]^-1; fi;
  od;
  return w;
end;;
D972SQEval:=function(row,images)
  local z,x;
  z:=One(images[1]);
  for x in row do
    if x>0 then z:=z*images[x]; else z:=z*images[-x]^-1; fi;
  od;
  return z;
end;;

D972SQRaw:=StringFile(D972SQInput);;
if D972SQRaw=fail or HexSHA256(D972SQRaw)<>D972SQTransportSha then
  Error("SQ v1 transport receipt SHA drift");
fi;
D972SQObj:=JsonStringToGap(D972SQRaw);;
if D972SQObj.schema<>"d972-b4-u-simplified-transport/v1" or
   D972SQObj.source_sha256<>D972SQSourceSha or
   D972SQObj.relator_sha256<>D972SQRelSha or
   D972SQObj.roof_norm_sha256<>D972SQNormSha or
   D972SQObj.simple_generator_count<>5 or D972SQObj.simple_relator_count<>141 or
   D972SQObj.simple_relators_sha256<>D972SQSimpleRelSha or
   D972SQObj.simple_norms_sha256<>D972SQSimpleNormSha or
   Length(D972SQObj.simple_relators)<>141 or
   Length(D972SQObj.simple_norm_words)<>972 then
  Error("SQ v1 transport contract drift");
fi;
Print("B4_SQ_INPUT_PASS transport_sha256=",D972SQTransportSha,
  " simple_generators=5 simple_relators=141 norms=972\n");

D972SQF:=FreeGroup(5);; D972SQG:=GeneratorsOfGroup(D972SQF);;
D972SQRels:=List(D972SQObj.simple_relators,w->D972SQSigned(w,D972SQG));;
D972SQS:=D972SQF/D972SQRels;; D972SQSG:=GeneratorsOfGroup(D972SQS);;
D972SQNorms:=D972SQObj.simple_norm_words;;

D972SQSelftest:=not (IsBound(D972_B4_SOLVABLE_RUN) and
  D972_B4_SOLVABLE_RUN=true);;
D972SQTargets:=[];;
if IsBound(D972_B4_SOLVABLE_PRIME_LISTS) then
  D972SQTargets:=D972_B4_SOLVABLE_PRIME_LISTS;
elif IsBound(D972_B4_SOLVABLE_INTEGER_BOUNDS) then
  D972SQTargets:=D972_B4_SOLVABLE_INTEGER_BOUNDS;
fi;
if D972SQSelftest then
  if Length(D972SQTargets)<>0 then Error("SQ v1 selftest target drift"); fi;
  Print("B4_SQ_SELFTEST_PASS input_shape=5/141 norms=972 api=EpimorphismSolvableQuotient\n");
else
  if Length(D972SQTargets)=0 then Error("SQ v1 no bounded target supplied"); fi;
  D972SQRows:=[];;
  for D972SQTarget in D972SQTargets do
    Print("B4_SQ_TARGET_BEGIN target=",D972SQTarget,"\n");
    D972SQMap:=EpimorphismSolvableQuotient(D972SQS,D972SQTarget);;
    D972SQH:=Image(D972SQMap);;
    D972SQImages:=List(D972SQSG,g->Image(D972SQMap,g));;
    D972SQPcgs:=Pcgs(D972SQH);;
    D972SQOrders:=List(RelativeOrders(D972SQPcgs),Int);;
    D972SQPowers:=List([1..Length(D972SQPcgs)],i->
      List(ExponentsOfPcElement(D972SQPcgs,
        D972SQPcgs[i]^D972SQOrders[i]),Int));
    D972SQConjugates:=[];;
    if Length(D972SQPcgs)>1 then
      for D972SQI in [2..Length(D972SQPcgs)] do
        for D972SQJ in [1..D972SQI-1] do
          Add(D972SQConjugates,[D972SQI,D972SQJ,
            List(ExponentsOfPcElement(D972SQPcgs,
              D972SQPcgs[D972SQI]^D972SQPcgs[D972SQJ]),Int)]);
        od;
      od;
    fi;
    D972SQImageExponents:=List(D972SQImages,g->
      List(ExponentsOfPcElement(D972SQPcgs,g),Int));
    D972SQBad:=[];; D972SQFirst:=fail;;
    for D972SQI in [1..Length(D972SQNorms)] do
      D972SQZ:=D972SQEval(D972SQNorms[D972SQI],D972SQImages);;
      if not IsOne(D972SQZ) then
        Add(D972SQBad,D972SQI);
        if D972SQFirst=fail then
          D972SQFirst:=rec(index:=D972SQI,norm:=D972SQNorms[D972SQI],
            image:=List(ExponentsOfPcElement(D972SQPcgs,D972SQZ),Int));
        fi;
      fi;
    od;
    D972SQDerived:=DerivedSeries(D972SQH);;
    D972SQRowStatus:="UNKNOWN_ALLPASS";;
    if Length(D972SQBad)>0 then D972SQRowStatus:="DEFECT"; fi;
    Add(D972SQRows,rec(target:=D972SQTarget,status:=D972SQRowStatus,
      order:=Size(D972SQH),prime_divisors:=PrimeDivisors(Size(D972SQH)),
      derived_length:=Length(D972SQDerived)-1,
      is_abelian:=IsAbelian(D972SQH),pcgs_relative_orders:=D972SQOrders,
      pcgs_power_relations:=D972SQPowers,
      pcgs_conjugate_relations:=D972SQConjugates,
      generator_images:=D972SQImageExponents,bad_count:=Length(D972SQBad),
      bad_indices:=D972SQBad,first_defect:=D972SQFirst));
    Print("B4_SQ_TARGET_DONE target=",D972SQTarget,
      " order=",Size(D972SQH)," derived_length=",Length(D972SQDerived)-1,
      " bad_count=",Length(D972SQBad),"\n");
  od;
  D972SQStatus:="UNKNOWN_ALLPASS";;
  if ForAny(D972SQRows,r->r.status="DEFECT") then
    D972SQStatus:="B4_A_CANDIDATE_PENDING_REPLAY";
  fi;
  D972SQRowJson:=function(r)
    local first;
    if r.first_defect=fail then first:="null";
    else first:=Concatenation("{\"index\":",String(r.first_defect.index),
      ",\"norm\":",D972SQJson(r.first_defect.norm),
      ",\"image\":",D972SQJson(r.first_defect.image),"}"); fi;
    return Concatenation("{\"target\":",D972SQJson(r.target),
      ",\"status\":",D972SQJson(r.status),",\"order\":",String(r.order),
      ",\"prime_divisors\":",D972SQJson(r.prime_divisors),
      ",\"derived_length\":",String(r.derived_length),
      ",\"is_abelian\":",D972SQJson(r.is_abelian),
      ",\"pcgs_relative_orders\":",D972SQJson(r.pcgs_relative_orders),
      ",\"pcgs_power_relations\":",D972SQJson(r.pcgs_power_relations),
      ",\"pcgs_conjugate_relations\":",D972SQJson(r.pcgs_conjugate_relations),
      ",\"generator_images\":",D972SQJson(r.generator_images),
      ",\"bad_count\":",String(r.bad_count),
      ",\"bad_indices\":",D972SQJson(r.bad_indices),
      ",\"first_defect\":",first,"}");
  end;;
  D972SQRowsJson:=List(D972SQRows,D972SQRowJson);;
  D972SQOut:=Concatenation(
    "{\"schema\":\"d972-b4-simplified-solvable/v1\",",
    "\"status\":",D972SQJson(D972SQStatus),
    ",\"transport_receipt_sha256\":",D972SQJson(D972SQTransportSha),
    ",\"source_sha256\":",D972SQJson(D972SQSourceSha),
    ",\"simple_relators_sha256\":",D972SQJson(D972SQSimpleRelSha),
    ",\"simple_norms_sha256\":",D972SQJson(D972SQSimpleNormSha),
    ",\"norm_count\":972,\"targets\":[",
    D972SQJoin(D972SQRowsJson,","),"]}\n");
  D972SQFout:=OutputTextFile(D972SQOutput,false);; SetPrintFormattingStatus(D972SQFout,false);
  PrintTo(D972SQFout,D972SQOut);; CloseStream(D972SQFout);
  Print("B4_SQ_FINAL_MARKER output=",D972SQOutput," status=",D972SQStatus,"\n");
fi;

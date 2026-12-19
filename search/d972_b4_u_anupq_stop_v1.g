#############################################################################
## d972_b4_u_anupq_stop_v1.g -- p-quotient stop certificate driver.
##
## This is a thin, fail-closed wrapper around the canonical raw161 ANUPQ
## presentation.  It does not alter or import a reduced/Tietze presentation.
## The wrapper asks ANUPQ for class 2, 3, and 4 lower-exponent-3 quotients of
## the exact raw161 presentation.  If all three orders agree, the
## lower-exponent-3 series has no class-4 extension (conditional on ANUPQ's
## PQuotient maximality contract).  The existing v2 class-2/3 receipt is
## kept as a separate input gate.  PqPCover is not used: this Windows build's
## PqPCover/PqStandardPresentation path dies in pq I/O even on a two-generator
## smoke group, while noninteractive PQuotient is reproducible.
##
## Direct invocation is selftest-only.  A caller must set
## D972_B4_ANUPQ_STOP_RUN:=true in a preamble to start the expensive run.
#############################################################################

if not IsBound(LoadPackage) then
  Error("ANUPQ stop: GAP package loader unavailable");
fi;

D972StopV2Path := "search/d972_b4_u_anupq_kernel_v2.g";;
D972StopV2Sha :=
  "ae605e53f0a6823b6362ffe9e063cb9b4ea824ff1a28992c17da8706feb62576";;
D972StopNeedle := "D972ANV2H:=Image(D972ANV2Map);;";;

D972StopJson := function(x)
  local y, i;
  if IsInt(x) then return String(x); fi;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsString(x) then
    return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\"");
  fi;
  if IsList(x) then
    if Length(x)=0 then return "[]"; fi;
    y:=List([1..Length(x)],i->D972StopJson(x[i]));
    return Concatenation("[",JoinStringsWithSeparator(y,","),"]");
  fi;
  Error("ANUPQ stop JSON type drift");
end;;

D972StopRowJson := function(r)
  if r.status="UNKNOWN_RESOURCE" then
    return Concatenation("{\"class\":",String(r.class),
      ",\"status\":\"UNKNOWN_RESOURCE\"}");
  fi;
  return Concatenation("{\"class\":",String(r.class),
    ",\"status\":\"DONE\",\"quotient_order\":",
    String(r.quotient_order),",\"quotient_relative_orders\":",
    D972StopJson(r.quotient_relative_orders),
    ",\"quotient_is_abelian\":",D972StopJson(r.quotient_is_abelian),"}");
end;;

D972StopReplaceOnce := function(src, needle, replacement)
  local p, q, left, right;
  p:=PositionSublist(src,needle);
  if p=fail then Error("ANUPQ stop injection needle missing"); fi;
  q:=p+Length(needle);
  if p=1 then left:=""; else left:=src{[1..p-1]}; fi;
  if q>Length(src) then right:=""; else right:=src{[q..Length(src)]}; fi;
  if PositionSublist(right,needle)<>fail then
    Error("ANUPQ stop injection needle occurs more than once");
  fi;
  return Concatenation(left,needle,replacement,right);
end;;

D972StopSource:=StringFile(D972StopV2Path);;
if D972StopSource=fail or HexSHA256(D972StopSource)<>D972StopV2Sha then
  Error("ANUPQ stop frozen v2 source SHA drift: ",
    HexSHA256(D972StopSource));
fi;

## The source has one exact image-group assignment.  Inject after it, before
## the norm scan, while D972ANV2Kfp and D972ANV2Class are both in scope.
D972StopInjection:=Concatenation(
  "\nD972StopQPcgs:=Pcgs(D972ANV2H);;\n",
  "Add(D972StopRows,rec(class:=D972ANV2Class,status:=\"DONE\",",
  "quotient_order:=Size(D972ANV2H),",
  "quotient_relative_orders:=List(RelativeOrders(D972StopQPcgs),Int),",
  "quotient_is_abelian:=IsAbelian(D972ANV2H)));\n");
D972StopSource:=D972StopReplaceOnce(D972StopSource,D972StopNeedle,
  D972StopInjection);;

D972StopSelftest:=not (IsBound(D972_B4_ANUPQ_STOP_RUN) and
  D972_B4_ANUPQ_STOP_RUN=true);;
if D972StopSelftest then
  Print("B4_ANUPQ_STOP_SELFTEST_PASS frozen_v2_sha=",D972StopV2Sha,
    " injection_count=1 classes=2,3,4 api=PQuotient\n");
else
  if LoadPackage("anupq")<>true or LoadPackage("json")<>true or
     not IsBound(PQuotient) then
    Error("ANUPQ stop: ANUPQ/json/PQuotient unavailable");
  fi;
  D972StopOutput:=Filename(DirectoryTemporary(),
    "d972_b4_u_anupq_stop_v1.json");;
  if IsBound(D972_B4_ANUPQ_STOP_OUTPUT) then
    D972StopOutput:=D972_B4_ANUPQ_STOP_OUTPUT;
  fi;
  D972StopRows:=[];;
  ## Request consecutive class bounds.  The wrapped producer still runs all
  ## canonical raw-RS/input/norm gates for each bound.
  D972_B4_ANUPQ_CLASSES:=[2,3,4];;
  D972_B4_ANUPQ_OUTPUT:=Filename(DirectoryTemporary(),
    "d972_b4_u_anupq_stop_underlying.json");;
  D972StopTemp:=Filename(DirectoryTemporary(),
    "d972_b4_u_anupq_stop_v1_exec.g");;
  FileString(D972StopTemp,Concatenation(
    "D972_B4_ANUPQ_CLASSES:=[2,3,4];;\n",
    "D972_B4_ANUPQ_OUTPUT:=\"",D972_B4_ANUPQ_OUTPUT,"\";;\n",
    D972StopSource,"\n"));
  Read(D972StopTemp);;
  D972StopRowsJson:=List(D972StopRows,D972StopRowJson);;
  D972StopStatus:="UNKNOWN_P3_PQUOTIENT";;
  if Length(D972StopRows)=3 and
     ForAll(D972StopRows,r->r.status="DONE") and
     ForAll(D972StopRows,r->r.quotient_order= D972StopRows[1].quotient_order) then
    D972StopStatus:="P3_STOP_CONDITIONAL_ANUPQ_PQUOTIENT_STABLE";
  fi;
  D972StopOut:=Concatenation(
    "{\"schema\":\"d972-b4-u-anupq-stop/v1\",",
    "\"status\":\"",D972StopStatus,"\",",
    "\"source_sha256\":\"c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9\",",
    "\"raw_rs_relators_sha256\":\"29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e\",",
    "\"norm_rs_sha256\":\"f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8\",",
    "\"quotient_prime\":3,\"class_bounds\":[2,3,4],\"quotient_rows\":",
    "[",JoinStringsWithSeparator(D972StopRowsJson,","),"]}\n");
  D972StopFout:=OutputTextFile(D972StopOutput,false);;
  SetPrintFormattingStatus(D972StopFout,false);;
  PrintTo(D972StopFout,D972StopOut);;
  CloseStream(D972StopFout);;
  Print("B4_ANUPQ_STOP_FINAL_MARKER output=",D972StopOutput,
    " rows=",Length(D972StopRows),"\n");
fi;

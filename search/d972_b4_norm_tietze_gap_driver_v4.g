#############################################################################
## d972_b4_norm_tietze_gap_driver_v4.g
##
## Failure-preserving official KBMAG 1.6.0 wrapper for the local 158 route.
## This is versioned separately from the tracked norm/Tietze v3 driver.
## Failures remain uploadable diagnostics; no terminal/B/raw-A18 claim.
#############################################################################
D972KB160V4Version:="1.6.0";;
D972KB160V4URL:="https://github.com/gap-packages/kbmag/releases/download/v1.6.0/kbmag-1.6.0.tar.gz";;
D972KB160V4SHA:="de28d1dcaabbca77561ab74a0a66588358938e58ad4dcadb1a8e479e36c7228a";;
D972KB160V4Source:="search/d972_b4_norm_tietze_gap_driver_v1.g";;
D972KB160V4SourceSHA:="e2ac9216c21f06737d6d6bf5300889b8ae9b958c3829c0932539ea9a962c4398";;
D972KB160V4GapRoot:="/home/runner/gap";;
D972KB160V4Root:="/tmp/d972_b4_kbmag160_v4";;
D972KB160V4Pkg:="/tmp/d972_b4_kbmag160_v4/pkg/kbmag";;
D972KB160V4Archive:="/tmp/d972_b4_kbmag160_v4/kbmag-1.6.0.tar.gz";;
D972KB160V4Nested:="/tmp/d972_b4_kbmag160_v4/nested.g";;
D972KB160V4BuildStatus:="/tmp/d972_b4_kbmag160_v4/build.status";;
D972KB160V4BuildLog:="ci/out/d972_b4_norm_tietze_gap_driver_v4_build.log";;
D972KB160V4NestedStatus:="/tmp/d972_b4_kbmag160_v4/nested.status";;
D972KB160V4NestedLog:="ci/out/d972_b4_norm_tietze_gap_driver_v4_nested.log";;
D972KB160V4Receipt:="ci/out/d972_b4_norm_tietze_gap_driver_v4.json";;
D972KB160V4V1Receipt:="ci/out/d972_b4_norm_tietze_gap_driver_v1.json";;
D972KB160V4Route:="LOCAL_NONTERMINAL_CURRENT_RHO_158";;
D972KB160V4Selftest:=0;;
if IsBound(D972_B4_KBMAG160_V4_SELFTEST) then D972KB160V4Selftest:=D972_B4_KBMAG160_V4_SELFTEST; fi;
if not IsInt(D972KB160V4Selftest) or not D972KB160V4Selftest in [0,1] then
  Error("KBMAG v4 wrapper: SELFTEST must be 0 or 1");
fi;
D972KB160V4Quote:=function(s)
  local c;
  if not IsString(s) or s="" then Error("KBMAG v4 wrapper: bad path"); fi;
  for c in ["'","`","$","\\","\n","\r",";","|","&",">","<","(",")"] do
    if Position(s,c)<>fail then Error("KBMAG v4 wrapper: unsafe path"); fi;
  od;
  return Concatenation("'",s,"'");
end;;
D972KB160V4Join:=function(xs,sep)
  local i,out;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  if Length(xs)>1 then for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od; fi;
  return out;
end;;
D972KB160V4Json:=function(x)
  local p,i,names;
  if x=true then return "true"; elif x=false then return "false"; elif x=fail then return "null"; fi;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\""); fi;
  if IsRecord(x) then
    names:=SortedList(RecNames(x));; p:=List(names,i->Concatenation("\"",i,"\":",D972KB160V4Json(x.(i))));;
    return Concatenation("{",D972KB160V4Join(p,","),"}");
  fi;
  if not IsList(x) then Error("KBMAG v4 wrapper: JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972KB160V4Json(x[i]));;
  return Concatenation("[",D972KB160V4Join(p,","),"]");
end;;
D972KB160V4Write:=function(obj)
  local f;
  f:=OutputTextFile(D972KB160V4Receipt,false);;
  if f=fail then Print("D972_B4_KBMAG160_V4_RECEIPT_WRITE_FAIL\n"); return; fi;
  SetPrintFormattingStatus(f,false); PrintTo(f,Concatenation(D972KB160V4Json(obj),"\n")); CloseStream(f);
end;;
D972KB160V4Tail:=function(raw)
  local n;
  if raw=fail then return "<log-missing>"; fi;
  n:=Length(raw);; if n<=4000 then return raw; fi;
  return Concatenation("<bounded-tail>\n",raw{[n-3999..n]});
end;;
D972KB160V4Fail:=function(status,buildrc,nestedrc,logpath,raw)
  D972KB160V4Write(rec(schema:="d972-b4-kbmag160-wrapper/v4",status:=status,
    nonterminal:=true,raw_a18_used:=false,route_scope:=D972KB160V4Route,
    official_version:=D972KB160V4Version,archive_url:=D972KB160V4URL,archive_sha256:=D972KB160V4SHA,
    v1_source_sha256:=D972KB160V4SourceSHA,build_exit_code:=buildrc,nested_exit_code:=nestedrc,
    diagnostic_log:=logpath,diagnostic_tail:=D972KB160V4Tail(raw),global_b_status:="UNKNOWN_NOT_GLOBAL_B"));
  Print("D972_B4_KBMAG160_V4_DIAGNOSTIC_TAIL_BEGIN status=",status,"\n",D972KB160V4Tail(raw),
    "\nD972_B4_KBMAG160_V4_DIAGNOSTIC_TAIL_END\n");
  Print("D972_B4_KBMAG160_V4_FINAL_MARKER status=",status,
    " nonterminal=true raw_a18_used=false route_scope=",D972KB160V4Route,"\n");
end;;

if D972KB160V4Selftest=1 then
  if D972KB160V4Version<>"1.6.0" or D972KB160V4URL<>"https://github.com/gap-packages/kbmag/releases/download/v1.6.0/kbmag-1.6.0.tar.gz" or
     D972KB160V4SHA<>"de28d1dcaabbca77561ab74a0a66588358938e58ad4dcadb1a8e479e36c7228a" or
     D972KB160V4GapRoot<>"/home/runner/gap" or D972KB160V4Root<>"/tmp/d972_b4_kbmag160_v4" or
     D972KB160V4Source<>"search/d972_b4_norm_tietze_gap_driver_v1.g" or
     D972KB160V4SourceSHA<>"e2ac9216c21f06737d6d6bf5300889b8ae9b958c3829c0932539ea9a962c4398" or
     D972KB160V4Route<>"LOCAL_NONTERMINAL_CURRENT_RHO_158" then Error("KBMAG v4 wrapper: fixed selftest drift"); fi;
  D972KB160V4Raw:=StringFile(D972KB160V4Source);;
  if D972KB160V4Raw=fail or HexSHA256(D972KB160V4Raw)<>D972KB160V4SourceSHA then Error("KBMAG v4 wrapper: source SHA drift"); fi;
  Print("D972_B4_KBMAG160_V4_SELFTEST_PASS version=1.6.0 raw_a18_used=false route_scope=",D972KB160V4Route,"\n");
  Print("D972_B4_KBMAG160_V4_FINAL_MARKER status=SELFTEST_PASS nonterminal=true raw_a18_used=false route_scope=",D972KB160V4Route,"\n");
else
  D972KB160V4Raw:=StringFile(D972KB160V4Source);;
  if D972KB160V4Raw=fail or HexSHA256(D972KB160V4Raw)<>D972KB160V4SourceSHA then
    D972KB160V4Fail("SOURCE_SHA_STOP",fail,fail,D972KB160V4Source,D972KB160V4Raw);
  else
    D972KB160V4Quote(D972KB160V4GapRoot);;
    D972KB160V4Roots:=Concatenation(";",D972KB160V4GapRoot,";/tmp/gaproot;",D972KB160V4Root);;
    D972KB160V4Build:=Concatenation("set -eu; rm -rf ",D972KB160V4Quote(D972KB160V4Root),
      "; mkdir -p ",D972KB160V4Quote(Concatenation(D972KB160V4Root,"/pkg")),
      "; curl --fail --location --silent --show-error --retry 3 --output ",D972KB160V4Quote(D972KB160V4Archive)," ",D972KB160V4Quote(D972KB160V4URL),
      "; printf '%s  %s\\n' ",D972KB160V4Quote(D972KB160V4SHA)," ",D972KB160V4Quote(D972KB160V4Archive)," | sha256sum --check --status",
      "; tar --extract --gzip --file ",D972KB160V4Quote(D972KB160V4Archive)," --directory ",D972KB160V4Quote(Concatenation(D972KB160V4Root,"/pkg")),
      "; src=$(find ",D972KB160V4Quote(Concatenation(D972KB160V4Root,"/pkg"))," -mindepth 1 -maxdepth 1 -type d -name \"kbmag*\" -print -quit); test -n \"$src\"",
      "; if [ \"$src\" != ",D972KB160V4Quote(D972KB160V4Pkg)," ]; then mv \"$src\" ",D972KB160V4Quote(D972KB160V4Pkg),"; fi",
      "; test -f ",D972KB160V4Quote(Concatenation(D972KB160V4Pkg,"/PackageInfo.g")),"; grep -Fq 'Version := \"1.6.0\"' ",D972KB160V4Quote(Concatenation(D972KB160V4Pkg,"/PackageInfo.g")),
      "; cd ",D972KB160V4Quote(D972KB160V4Pkg)," && ./configure ",D972KB160V4Quote(D972KB160V4GapRoot)," && make -j2");;
    D972KB160V4BuildFull:=Concatenation("rm -f ",D972KB160V4Quote(D972KB160V4BuildStatus),"; ( ",D972KB160V4Build,
      " ) > ",D972KB160V4Quote(D972KB160V4BuildLog)," 2>&1; rc=$?; printf '%s' \"$rc\" > ",D972KB160V4Quote(D972KB160V4BuildStatus),"; exit \"$rc\"");;
    Exec(D972KB160V4BuildFull);; D972KB160V4BuildRaw:=StringFile(D972KB160V4BuildLog);; D972KB160V4BuildRc:=StringFile(D972KB160V4BuildStatus);;
    if D972KB160V4BuildRc=fail or D972KB160V4BuildRc<>"0" then D972KB160V4Fail("BUILD_FAILED",D972KB160V4BuildRc,fail,D972KB160V4BuildLog,D972KB160V4BuildRaw);
    else
      D972KB160V4NestedText:=Concatenation("if GAPInfo.Version <> \"4.16.0\" then Error(\"GAP version drift\"); fi;;\n",
        "if LoadPackage(\"kbmag\") <> true then Error(\"kbmag load failed\"); fi;;\n",
        "D972KB160V4Info:=PackageInfo(\"kbmag\");;\n",
        "if Length(D972KB160V4Info)=0 or not IsBound(D972KB160V4Info[1].Version) or D972KB160V4Info[1].Version <> \"1.6.0\" then Error(\"PackageInfo version gate failed\"); fi;;\n",
        "Print(\"D972_B4_KBMAG160_V4_PACKAGE_PASS version=1.6.0\\n\");;\n",
        "D972_B4_NORM_TZ_BOOTSTRAP:=0;; D972_B4_NORM_TZ_SELFTEST:=0;;\nRead(\"search/d972_b4_norm_tietze_gap_driver_v1.g\");\n");;
      D972KB160V4NF:=OutputTextFile(D972KB160V4Nested,false);;
      if D972KB160V4NF=fail then D972KB160V4Fail("NESTED_DRIVER_WRITE_FAILED",0,fail,D972KB160V4BuildLog,D972KB160V4BuildRaw);
      else
        SetPrintFormattingStatus(D972KB160V4NF,false); PrintTo(D972KB160V4NF,D972KB160V4NestedText); CloseStream(D972KB160V4NF);;
        D972KB160V4NestedCmd:=Concatenation("gap -l ",D972KB160V4Quote(D972KB160V4Roots)," --quitonbreak -q -o 12g ",D972KB160V4Quote(D972KB160V4Nested));;
        D972KB160V4NestedFull:=Concatenation("rm -f ",D972KB160V4Quote(D972KB160V4NestedStatus),"; ",D972KB160V4NestedCmd,
          " > ",D972KB160V4Quote(D972KB160V4NestedLog)," 2>&1; rc=$?; printf '%s' \"$rc\" > ",D972KB160V4Quote(D972KB160V4NestedStatus),"; exit \"$rc\"");;
        Exec(D972KB160V4NestedFull);; D972KB160V4NestedRaw:=StringFile(D972KB160V4NestedLog);; D972KB160V4NestedRc:=StringFile(D972KB160V4NestedStatus);;
        if D972KB160V4NestedRc=fail or D972KB160V4NestedRc<>"0" then D972KB160V4Fail("NESTED_GAP_FAILED",0,D972KB160V4NestedRc,D972KB160V4NestedLog,D972KB160V4NestedRaw);
        elif D972KB160V4NestedRaw=fail or Position(D972KB160V4NestedRaw,"D972_B4_KBMAG160_V4_PACKAGE_PASS version=1.6.0")=fail or Position(D972KB160V4NestedRaw,"B4_NORM_TZ_GAP_DRIVER_FINAL_MARKER")=fail or Position(D972KB160V4NestedRaw,"Error,")<>fail or Position(D972KB160V4NestedRaw,"Syntax error:")<>fail then
          D972KB160V4Fail("NESTED_GATE_FAILED",0,0,D972KB160V4NestedLog,D972KB160V4NestedRaw);
        else
          D972KB160V4V1Raw:=StringFile(D972KB160V4V1Receipt);;
          if D972KB160V4V1Raw=fail or LoadPackage("json")<>true then D972KB160V4Fail("V1_RECEIPT_MISSING_OR_JSON_FAILED",0,0,D972KB160V4NestedLog,D972KB160V4NestedRaw);
          else
            D972KB160V4Obj:=JsonStringToGap(D972KB160V4V1Raw);;
            if not IsRecord(D972KB160V4Obj) or not IsBound(D972KB160V4Obj.schema) or not IsBound(D972KB160V4Obj.status) or not IsBound(D972KB160V4Obj.producer_exit_code) or not IsBound(D972KB160V4Obj.checker_exit_code) or
               D972KB160V4Obj.schema<>"d972-b4-norm-tietze-gap-driver/v1" or D972KB160V4Obj.status<>"KBMAG_CANDIDATE_PENDING_REPLAY" or D972KB160V4Obj.producer_exit_code<>0 or D972KB160V4Obj.checker_exit_code<>0 then
              D972KB160V4Fail("V1_RECEIPT_GATE_FAILED",0,0,D972KB160V4NestedLog,D972KB160V4NestedRaw);
            else
              D972KB160V4Write(rec(schema:="d972-b4-kbmag160-wrapper/v4",status:="PASS",nonterminal:=true,raw_a18_used:=false,route_scope:=D972KB160V4Route,
                official_version:=D972KB160V4Version,archive_url:=D972KB160V4URL,archive_sha256:=D972KB160V4SHA,v1_source_sha256:=D972KB160V4SourceSHA,
                build_exit_code:=0,nested_exit_code:=0,diagnostic_log:=D972KB160V4NestedLog,v1_receipt_sha256:=HexSHA256(D972KB160V4V1Raw),v1_status:=D972KB160V4Obj.status,
                global_b_status:="UNKNOWN_NOT_GLOBAL_B"));
              Print("D972_B4_KBMAG160_V4_FINAL_MARKER status=PASS nonterminal=true raw_a18_used=false route_scope=",D972KB160V4Route,"\n");
            fi;
          fi;
        fi;
      fi;
    fi;
  fi;
fi;

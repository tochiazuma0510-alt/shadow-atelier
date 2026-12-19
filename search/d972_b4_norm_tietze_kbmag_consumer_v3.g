#############################################################################
## d972_b4_norm_tietze_kbmag_consumer_v3.g
##
## Versioned KBMAG consumer for the independently checked 35-step/126-
## generator canonical Tietze receipt.  This is a candidate lane only:
## KBMAG has no ancestry back to the 158 source relators here.
## There is deliberately no QUIT; generic gap-run reads this file.
#############################################################################

if LoadPackage("json") <> true then
  Error("norm Tietze KBMAG v3: json package unavailable");
fi;
if LoadPackage("kbmag") <> true then
  Error("norm Tietze KBMAG v3: kbmag package unavailable");
fi;

D972NKBV3Input := "ci/out/d972_b4_norm_tietze_trace_v3.json";;
D972NKBV3Output := "ci/out/d972_b4_norm_tietze_kbmag_v3.json";;
if IsBound(D972_B4_NORM_TZ_ARTIFACT) then
  D972NKBV3Input := D972_B4_NORM_TZ_ARTIFACT;
fi;
if IsBound(D972_B4_NORM_TZ_KBMAG_OUTPUT) then
  D972NKBV3Output := D972_B4_NORM_TZ_KBMAG_OUTPUT;
fi;
D972NKBV3MaxEqns := 50000;;
D972NKBV3MaxStates := 50000;;
D972NKBV3MaxWdiffs := 50000;;
D972NKBV3MaxStored := [100,100];;
if IsBound(D972_B4_NORM_TZ_MAXEQNS) then D972NKBV3MaxEqns:=D972_B4_NORM_TZ_MAXEQNS; fi;
if IsBound(D972_B4_NORM_TZ_MAXSTATES) then D972NKBV3MaxStates:=D972_B4_NORM_TZ_MAXSTATES; fi;
if IsBound(D972_B4_NORM_TZ_MAXWDIFFS) then D972NKBV3MaxWdiffs:=D972_B4_NORM_TZ_MAXWDIFFS; fi;
if IsBound(D972_B4_NORM_TZ_MAXSTORED) then D972NKBV3MaxStored:=D972_B4_NORM_TZ_MAXSTORED; fi;
if not IsInt(D972NKBV3MaxEqns) or D972NKBV3MaxEqns<=0 or
   not IsInt(D972NKBV3MaxStates) or D972NKBV3MaxStates<=0 or
   not IsInt(D972NKBV3MaxWdiffs) or D972NKBV3MaxWdiffs<=0 or
   not IsList(D972NKBV3MaxStored) or Length(D972NKBV3MaxStored)<>2 then
  Error("norm Tietze KBMAG v3: numeric cap drift");
fi;

D972NKBV3SourceSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972NKBV3RelSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972NKBV3RowsSha :=
  "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930";;
D972NKBV3NormSha :=
  "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e";;
D972NKBV3WordArtifactSha :=
  "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
D972NKBV3BasisId := "f2^5-positive-transversal-mask-order-v1";;
D972NKBV3PairSha :=
  "2be7ef40bbe19177a9777774e3685c4b5f564466a1f65fc55d5466b6dc34ca7e";;
D972NKBV3RawRsSha :=
  "29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e";;
D972NKBV3NormRsSha :=
  "f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8";;
D972NKBV3FinalRelSha :=
  "06f46abd21c74c271c20a6e10cff685a22a6a3fd5f770e222b3f6857c0d1c5ca";;
D972NKBV3FinalNormSha :=
  "810873e37e05d73df65294539d45ab352884efcaed28f7b35093897b188b2629";;

D972NKBV3Join := function(xs,sep)
  local z,i;
  if Length(xs)=0 then return ""; fi;
  z:=xs[1];;
  for i in [2..Length(xs)] do z:=Concatenation(z,sep,xs[i]); od;
  return z;
end;;
D972NKBV3Json := function(x)
  local p,i,names;
  ## In GAP 4.16 [] also satisfies IsString; empty lists must come first.
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if IsInt(x) then return String(x); fi;
  if IsRecord(x) then
    names:=SortedList(RecNames(x));;
    p:=List(names,i->Concatenation("\"",i,"\":",D972NKBV3Json(x.(i))));;
    return Concatenation("{",D972NKBV3Join(p,","),"}");
  fi;
  if not IsList(x) then Error("norm Tietze KBMAG v3: JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972NKBV3Json(x[i]));;
  return Concatenation("[",D972NKBV3Join(p,","),"]");
end;;
D972NKBV3Reduce := function(w)
  local out,x;
  out:=[];;
  for x in w do
    if Length(out)>0 and Last(out)=-x then Remove(out);
    else Add(out,x); fi;
  od;
  return out;
end;;
D972NKBV3Canonical := function(rows)
  local out,w;
  out:=[];;
  for w in rows do
    w:=D972NKBV3Reduce(w);;
    if Length(w)>0 then Add(out,w); fi;
  od;
  Sort(out);;
  return out;
end;;
D972NKBV3Digest := function(rows)
  return HexSHA256(D972NKBV3Json(D972NKBV3Canonical(rows)));
end;;
D972NKBV3DigestRows := function(rows)
  return HexSHA256(D972NKBV3Json(List(rows,D972NKBV3Reduce)));
end;;
D972NKBV3SignedWord := function(row,gens)
  local z,a;
  z:=One(gens[1]);;
  for a in row do
    if a>0 then z:=z*gens[a]; else z:=z*gens[-a]^-1; fi;
  od;
  return z;
end;;

D972NKBV3Raw := StringFile(D972NKBV3Input);;
if D972NKBV3Raw=fail then Error("norm Tietze KBMAG v3: artifact missing"); fi;
D972NKBV3Obj := JsonStringToGap(D972NKBV3Raw);;
if not IsRecord(D972NKBV3Obj) or
   D972NKBV3Obj.schema<>"d972-b4-norm-tietze-trace/v3" or
   D972NKBV3Obj.trace_base_schema<>"d972-b4-norm-tietze-trace/v2" or
   D972NKBV3Obj.source_sha256<>D972NKBV3SourceSha or
   D972NKBV3Obj.relator_sha256<>D972NKBV3RelSha or
   D972NKBV3Obj.normalized_rows_sha256<>D972NKBV3RowsSha or
   D972NKBV3Obj.roof_norm_words_sha256<>D972NKBV3NormSha or
   D972NKBV3Obj.word_artifact_sha256<>D972NKBV3WordArtifactSha or
   D972NKBV3Obj.basis_id<>D972NKBV3BasisId or
   D972NKBV3Obj.gen_bits<>[1,2,4,8,16,31] or
   D972NKBV3Obj.rs_generator_count<>161 or
   D972NKBV3Obj.rs_relator_count<>5056 or D972NKBV3Obj.norm_count<>972 or
   D972NKBV3Obj.max_steps<>35 or
   D972NKBV3Obj.dense_target_max_generators<>126 or
   Length(D972NKBV3Obj.events)<>35 or
   D972NKBV3Obj.final_generator_count<>126 or
   D972NKBV3Obj.final_relators_sha256<>D972NKBV3FinalRelSha or
   D972NKBV3Obj.final_norm_words_sha256<>D972NKBV3FinalNormSha then
  Error("norm Tietze KBMAG v3: source/trace pin failed");
fi;
if D972NKBV3Obj.rs_pair_words_sha256<>D972NKBV3PairSha or
   Length(D972NKBV3Obj.rs_pair_words)<>161 or
   D972NKBV3Obj.rs_relators_sha256<>D972NKBV3RawRsSha or
   D972NKBV3Obj.norm_rs_words_sha256<>D972NKBV3NormRsSha then
  Error("norm Tietze KBMAG v3: raw/norm RS basis digest drift");
fi;
if Length(D972NKBV3Obj.final_relators)=0 or
   Length(D972NKBV3Obj.final_norm_words)<>972 then
  Error("norm Tietze KBMAG v3: final dense artifact count drift");
fi;
D972NKBV3N := D972NKBV3Obj.final_generator_count;;
if D972NKBV3N>63 then
  Error("norm Tietze KBMAG v3: stock MAXGEN=127 permits at most 63 generators; use v4");
fi;
for D972NKBV3W in D972NKBV3Obj.final_relators do
  if not IsList(D972NKBV3W) or
     ForAny(D972NKBV3W,x->x=0 or not IsInt(x) or AbsInt(x)>D972NKBV3N) then
    Error("norm Tietze KBMAG v3: final relator alphabet drift");
  fi;
od;
for D972NKBV3W in D972NKBV3Obj.final_norm_words do
  if not IsList(D972NKBV3W) or
     ForAny(D972NKBV3W,x->x=0 or not IsInt(x) or AbsInt(x)>D972NKBV3N) then
    Error("norm Tietze KBMAG v3: final norm alphabet drift");
  fi;
od;
if D972NKBV3Digest(D972NKBV3Obj.final_relators)<>D972NKBV3FinalRelSha or
   D972NKBV3DigestRows(D972NKBV3Obj.final_norm_words)<>D972NKBV3FinalNormSha then
  Error("norm Tietze KBMAG v3: final digest mismatch");
fi;
Print("B4_NORM_TZ_KBMAG_V3_INPUT_PASS raw_rs=161/5056 norm=972 final_generators=",
  D972NKBV3N,"\n");

D972NKBV3F:=FreeGroup(D972NKBV3N);;
D972NKBV3FG:=GeneratorsOfGroup(D972NKBV3F);;
D972NKBV3Rels:=List(D972NKBV3Obj.final_relators,
  w->D972NKBV3SignedWord(w,D972NKBV3FG));;
D972NKBV3G:=D972NKBV3F/D972NKBV3Rels;;
D972NKBV3GG:=GeneratorsOfGroup(D972NKBV3G);;
D972NKBV3Rws:=KBMAGRewritingSystem(D972NKBV3G);;
SetOrderingOfKBMAGRewritingSystem(D972NKBV3Rws,"shortlex");;
D972NKBV3Opts:=OptionsRecordOfKBMAGRewritingSystem(D972NKBV3Rws);;
D972NKBV3Opts.maxeqns:=D972NKBV3MaxEqns;;
D972NKBV3Opts.maxstates:=D972NKBV3MaxStates;;
D972NKBV3Opts.maxwdiffs:=D972NKBV3MaxWdiffs;;
D972NKBV3Opts.maxstoredlen:=D972NKBV3MaxStored;;
Print("B4_NORM_TZ_KBMAG_V3_BEGIN maxeqns=",D972NKBV3MaxEqns,
  " maxstates=",D972NKBV3MaxStates," maxwdiffs=",D972NKBV3MaxWdiffs,"\n");
KnuthBendix(D972NKBV3Rws);;
D972NKBV3Reduced:=IsBound(D972NKBV3Rws!.reduced) and
  D972NKBV3Rws!.reduced=true;;
D972NKBV3Bits:=[];;
if D972NKBV3Reduced then
  for D972NKBV3I in [1..972] do
    D972NKBV3RW:=ReducedForm(D972NKBV3Rws,
      D972NKBV3SignedWord(D972NKBV3Obj.final_norm_words[D972NKBV3I],D972NKBV3GG));;
    Add(D972NKBV3Bits,IsOne(D972NKBV3RW));;
  od;
fi;
D972NKBV3Zero:=Number(D972NKBV3Bits,x->x=false);;
if Length(D972NKBV3Bits)=972 and D972NKBV3Zero=0 then
  D972NKBV3Status:="ALL_972_EMPTY_CANDIDATE_NEEDS_REPLAY";
elif Length(D972NKBV3Bits)=972 then
  D972NKBV3Status:="B4_A_SIDE_CANDIDATE_NEEDS_REPLAY";
else
  D972NKBV3Status:="UNKNOWN_NO_COMPLETE_REDUCTION";
fi;
D972NKBV3Receipt:=D972NKBV3Json(rec(
  schema:="d972-b4-norm-tietze-kbmag/v3",status:=D972NKBV3Status,
  artifact_sha256:=HexSHA256(D972NKBV3Raw),
  artifact_schema:=D972NKBV3Obj.schema,
  source_sha256:=D972NKBV3SourceSha,relator_sha256:=D972NKBV3RelSha,
  raw_rs_sha256:=D972NKBV3RawRsSha,norm_rs_sha256:=D972NKBV3NormRsSha,
  final_relators_sha256:=D972NKBV3FinalRelSha,
  final_norm_words_sha256:=D972NKBV3FinalNormSha,
  final_generator_count:=D972NKBV3N,norm_count:=972,
  reduced_available:=D972NKBV3Reduced,reduced_count:=Length(D972NKBV3Bits),
  roof_bits:=D972NKBV3Bits,roof_zero_count:=D972NKBV3Zero,
  maxeqns:=D972NKBV3MaxEqns,maxstates:=D972NKBV3MaxStates,
  maxwdiffs:=D972NKBV3MaxWdiffs,maxstored:=D972NKBV3MaxStored,
  proof_level:="KBMAG_CANDIDATE_INDEPENDENT_TZ_REPLAY_REQUIRED"));;
D972NKBV3Out:=OutputTextFile(D972NKBV3Output,false);;
SetPrintFormattingStatus(D972NKBV3Out,false);;
PrintTo(D972NKBV3Out,Concatenation(D972NKBV3Receipt,"\n"));;
CloseStream(D972NKBV3Out);;
Print("B4_NORM_TZ_KBMAG_V3_FINAL_MARKER status=",D972NKBV3Status,
  " reduced=",Length(D972NKBV3Bits)," zero=",D972NKBV3Zero,
  " output=",D972NKBV3Output,"\n");

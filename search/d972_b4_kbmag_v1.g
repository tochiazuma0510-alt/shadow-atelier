#############################################################################
## d972_b4_kbmag_v1.g -- bounded KBMAG/Tietze proof-search lane for U_M.
##
## This script is intentionally a candidate producer.  A non-confluent
## all-reduce result is never promoted to B.  Even a confluent result is
## reported with provenance gates for an independent replay.
#############################################################################

if LoadPackage("kbmag") <> true then
  Print("B4_KBMAG_PACKAGE_FAIL kbmag\n");
  Error("d972_b4_kbmag_v1: KBMAG package unavailable");
fi;
Print("B4_KBMAG_PACKAGE_PASS kbmag\n");

D972KBJoin := function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;

D972KBJson := function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  ## GAP also classifies [] as IsString; retain JSON array semantics for
  ## any future empty list in this receipt serializer.
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if not IsList(x) then Error("KBMAG JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972KBJson(x[i]));
  return Concatenation("[",D972KBJoin(p,","),"]");
end;;

D972KBOutput := "ci/out/d972_b4_kbmag_v1.json";;
if IsBound(D972_B4_KBMAG_OUTPUT) then D972KBOutput:=D972_B4_KBMAG_OUTPUT; fi;
D972KBShard := "shortlex";;
if IsBound(D972_B4_KBMAG_SHARD) then D972KBShard:=D972_B4_KBMAG_SHARD; fi;
D972KBMaxEqns := 50000;;
if IsBound(D972_B4_KBMAG_MAXEQNS) then D972KBMaxEqns:=D972_B4_KBMAG_MAXEQNS; fi;
D972KBMaxStates := 50000;;
if IsBound(D972_B4_KBMAG_MAXSTATES) then D972KBMaxStates:=D972_B4_KBMAG_MAXSTATES; fi;
D972KBMaxWdiffs := 50000;;
if IsBound(D972_B4_KBMAG_MAXWDIFFS) then D972KBMaxWdiffs:=D972_B4_KBMAG_MAXWDIFFS; fi;
D972KBMaxStored := [100,100];;
if IsBound(D972_B4_KBMAG_MAXSTOREDLEN) then D972KBMaxStored:=D972_B4_KBMAG_MAXSTOREDLEN; fi;

D972KBWrite := function(s)
  local f;
  f:=OutputTextFile(D972KBOutput,false);;
  SetPrintFormattingStatus(f,false);;
  PrintTo(f,Concatenation(s,"\n"));;
  CloseStream(f);;
end;;

D972KBSelfTest := function()
  local F,G,rws,o,w,rf;
  Print("B4_KBMAG_SELFTEST_BEGIN\n");
  F:=FreeGroup("a");;
  G:=F/[F.1^2];;
  rws:=KBMAGRewritingSystem(G);;
  SetOrderingOfKBMAGRewritingSystem(rws,"shortlex");;
  o:=OptionsRecordOfKBMAGRewritingSystem(rws);;
  o.maxeqns:=100; o.maxstates:=100; o.maxwdiffs:=100;;
  KnuthBendix(rws);;
  w:=F.1^2;; rf:=ReducedForm(rws,w);;
  if not IsOne(rf) then Error("KBMAG selftest reduction failed"); fi;
  if not IsConfluent(rws) then Error("KBMAG selftest did not converge"); fi;
  Print("B4_KBMAG_SELFTEST_PASS confluent=",IsConfluent(rws),"\n");
end;;

if IsBound(D972_B4_KBMAG_SELFTEST) and D972_B4_KBMAG_SELFTEST=true then
  D972KBSelfTest();;
else
## Reuse only the definition prefix of the independently versioned universal
## producer.  The truncation marker is before LowIndexSubgroupsFpGroup, so no
## subgroup enumeration is launched by this lane.
D972KBLoadPrefix := function()
  local src,at,tmp;
  src:=StringFile("search/d972_b4_lowindex_v1.g");;
  if src=fail then Error("KBMAG: low-index producer missing"); fi;
  at:=PositionSublist(src,"\nli:=LowIndexSubgroupsFpGroup");;
  if at=fail then Error("KBMAG: low-index truncation marker missing"); fi;
  tmp:=Filename(DirectoryTemporary(),"d972_b4_kbmag_prefix.g");;
  FileString(tmp,src{[1..at-1]});;
  Read(tmp);;
end;;

Print("B4_KBMAG_BEGIN shard=",D972KBShard," maxeqns=",D972KBMaxEqns,
  " maxstates=",D972KBMaxStates," maxwdiffs=",D972KBMaxWdiffs,"\n");
D972KBLoadPrefix();;
if not IsBound(Ufp) or not IsBound(relWords) or not IsBound(roofWords) then
  Error("KBMAG: canonical Ufp/roof definitions unavailable");
fi;
if Length(relWords)<>158 or Length(roofWords)<>972 then
  Error("KBMAG: canonical input count drift");
fi;
if targetDigest<>"9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62" or
   relDigest<>"12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e" then
  Error("KBMAG: canonical input digest drift");
fi;
Print("B4_KBMAG_INPUT_PASS relators=158 roof=972 target_digest=",targetDigest,
  " relator_digest=",relDigest," roof_digest=",roofDigest,"\n");

if not D972KBShard in ["shortlex","recursive","wreathprod"] then
  Error("KBMAG: shard must be shortlex, recursive, or wreathprod");
fi;
rws:=KBMAGRewritingSystem(Ufp);;
if D972KBShard="shortlex" then
  SetOrderingOfKBMAGRewritingSystem(rws,"shortlex");
elif D972KBShard="recursive" then
  SetOrderingOfKBMAGRewritingSystem(rws,"recursive",[1,1,1,1,1,1]);
else
  SetOrderingOfKBMAGRewritingSystem(rws,"wreathprod");
fi;
opts:=OptionsRecordOfKBMAGRewritingSystem(rws);;
opts.maxeqns:=D972KBMaxEqns;;
opts.maxstates:=D972KBMaxStates;;
opts.maxwdiffs:=D972KBMaxWdiffs;;
opts.maxstoredlen:=D972KBMaxStored;;
Print("B4_KBMAG_RUN shard=",D972KBShard," ordering=",
  OrderingOfKBMAGRewritingSystem(rws),"\n");
KnuthBendix(rws);;
confluent:=IsConfluent(rws);;
reducedAvailable:=IsBound(rws!.reduced) and rws!.reduced=true;;
Print("B4_KBMAG_DONE confluent=",confluent,
  " reduced_available=",reducedAvailable,"\n");

## Translate signed F2 roof words into the Ufp free-generator alphabet.
D972KBToUWord:=function(sw)
  local w,a;
  w:=One(ug[1]);;
  for a in sw do
    if a>0 then w:=w*ug[a]; else w:=w*ug[-a]^-1; fi;
  od;
  return w;
end;;

roofBits:=[];; reducedWords:=[];; roofFailures:=[];;
if reducedAvailable then
  for ii in [1..Length(roofWords)] do
    if GAPLIB_WallElapsedMs()/1000.0 > 600.0 then
      Print("B4_KBMAG_CAP_EXCEEDED at roof index ",ii,"\n");
      break;
    fi;
    rw:=ReducedForm(rws,D972KBToUWord(roofWords[ii]));;
    Add(reducedWords,D972SignedWord(rw));;
    if IsOne(rw) then Add(roofBits,true); else Add(roofBits,false); fi;
  od;
else
  Print("B4_KBMAG_REDUCTION_UNAVAILABLE\n");
fi;
if Length(roofBits)<>972 then
  roofStatus:="INCOMPLETE";;
else
  roofStatus:="ALL_REDUCED";;
fi;
roofDigestBits:=HexSHA256(D972KBJson(roofBits));;
zeroCount:=Number(roofBits,x->x=false);;
if Length(roofBits)=972 and zeroCount=0 and confluent then
  status:="CONFLUENT_ALLPASS_CANDIDATE";
elif Length(roofBits)=972 and zeroCount=0 then
  status:="NONCONFLUENT_ALL_REDUCE_CANDIDATE";
else
  status:="NO_TERMINAL_ROOF_RESULT";
fi;

## No B verdict is emitted.  A confluent all-pass receipt still needs an
## independent replay/derivation audit before it can support any theorem.
json:=Concatenation(
  "{\"schema\":\"d972-b4-kbmag/v1\",",
  "\"status\":\"",status,"\",",
  "\"shard\":\"",D972KBShard,"\",",
  "\"ordering\":\"",D972KBShard,"\",",
  "\"relator_count\":158,\"roof_count\":972,",
  "\"target_key_digest\":\"",targetDigest,"\",",
  "\"relator_digest\":\"",relDigest,"\",",
  "\"roof_word_digest\":\"",roofDigest,"\",",
  "\"roof_bits\":",D972KBJson(roofBits),",",
  "\"roof_bits_sha256\":\"",roofDigestBits,"\",",
  "\"roof_zero_count\":",String(zeroCount),",",
  "\"confluent\":",D972KBJson(confluent),",",
  "\"reduced_available\":",D972KBJson(reducedAvailable),",",
  "\"proof_level\":\"CANDIDATE_NEEDS_INDEPENDENT_REPLAY\"}");;
D972KBWrite(json);;
Print("B4_KBMAG_RECEIPT status=",status," roof_bits=",Length(roofBits),
  " zero_count=",zeroCount," output=",D972KBOutput,"\n");
fi;

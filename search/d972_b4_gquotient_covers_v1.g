#############################################################################
## d972_b4_gquotient_covers_v1.g
##
## B4-A finite-image lane for small linear and central-cover targets.
## This driver is bounded by target choice and never promotes an all-pass
## target family to B.  A defect receipt contains explicit six-generator
## images and is replayed by check_d972_b4_finite_image_v2.py.
##
## Modes:
##   D972_B4_GQ_MODE=selftest : no universal presentation is loaded.
##   otherwise                : target name comes from D972_B4_GQ_TARGET.
##
## The universal presentation is loaded only through the prefix of the
## existing p-quotient source, before its SmallGroup loops.  This keeps the
## exact 158-relator/972-row construction shared while making target scans
## independent of the old finite-image loop body.
#############################################################################

if not IsBound(GetEnv) then GetEnv := name -> fail; fi;
D972GQMode := fail;;
if IsBound(D972_B4_GQ_MODE) then D972GQMode:=D972_B4_GQ_MODE; fi;
if D972GQMode=fail then D972GQMode:=GetEnv("D972_B4_GQ_MODE"); fi;
## Fail closed to the canary: a missing mode must never start a heavy scan.
if D972GQMode=fail or D972GQMode="" then D972GQMode:="selftest"; fi;
D972GQTargetName := fail;;
if IsBound(D972_B4_GQ_TARGET) then D972GQTargetName:=D972_B4_GQ_TARGET; fi;
if D972GQTargetName=fail then D972GQTargetName:=GetEnv("D972_B4_GQ_TARGET"); fi;
if D972GQTargetName=fail or D972GQTargetName="" then
  D972GQTargetName:="SL2_3";
fi;
D972GQOutput := fail;;
if IsBound(D972_B4_GQ_OUTPUT) then D972GQOutput:=D972_B4_GQ_OUTPUT; fi;
if D972GQOutput=fail then D972GQOutput:=GetEnv("D972_B4_GQ_OUTPUT"); fi;
if D972GQOutput=fail or D972GQOutput="" then
  D972GQOutput:=Filename(DirectoryTemporary(),"d972_b4_gquotient_v1.json");
fi;
D972GQReceiptOutput:=Concatenation(D972GQOutput,".defect.json");;
D972GQWorkerExpectedSha:=
  "f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8";;

## Forward declarations silence GAP's parse-time warnings before the audited
## p-quotient prefix supplies these globals.
P2Signed:=fail;; P2RoofWords:=fail;; P2MakeReceipt:=fail;;
Ufp:=fail;; Ugens:=fail;; relsU:=fail;;

D972GQJoin := function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;

D972GQJson := function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then
    return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\"");
  fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("GQ JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972GQJson(x[i]));
  return Concatenation("[",D972GQJoin(p,","),"]");
end;;

D972GQWrite := function(s)
  local f;
  f:=OutputTextFile(D972GQOutput,false);;
  SetPrintFormattingStatus(f,false);;
  PrintTo(f,Concatenation(s,"\n"));;
  CloseStream(f);;
end;;

## Signed-word evaluation helper used by the canary and target scan.
D972GQEvalSigned := function(w,row)
  local q,v;
  q:=One(row[1]);;
  for v in w do
    if v>0 then q:=q*row[v]; else q:=q*row[-v]^-1; fi;
  od;
  return q;
end;;

## A convention canary that is intentionally asymmetric in U2 and U4.
## It does not assert any U-relator; it only rejects the old direct-F2 map.
D972GQConventionSelfTest := function()
  local h, rho, hp, sw, eval, good, bad, t, a, b;
  h:=[(1,2),Identity(SymmetricGroup(3)),
    Identity(SymmetricGroup(3)),(1,2,3),
    Identity(SymmetricGroup(3)),Identity(SymmetricGroup(3))];;
  ## Use the same six-generator rho images as signed integer words.
  rho:=[[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]];;
  hp:=[];; Add(hp,h);;
  for t in [1..4] do
    Add(hp,List([1..6],a->D972GQEvalSigned(rho[a],hp[t])));
  od;
  sw:=[2];;
  eval:=function(w,row,a,b)
    local q,v;
    q:=One(a);;
    for v in w do
      if v=1 then q:=q*a;
      elif v=-1 then q:=q*a^-1;
      elif v=2 then q:=q*b;
      elif v=-2 then q:=q*b^-1;
      else Error("GQ selftest word drift"); fi;
    od;
    return q;
  end;
  good:=eval(sw,hp[1],hp[1][1],hp[1][4]);;
  bad:=eval(sw,hp[1],hp[1][1],hp[1][2]);;
  if good=bad then Error("GQ asymmetric U4 guard failed"); fi;
  Print("B4_GQ_SELFTEST_PASS asymmetric_y_U4=true\n");
end;;

if D972GQMode="selftest" then
  ## GAP parses function bodies before dispatch, so the helper is defined
  ## above even though no presentation or target group is constructed here.
  D972GQConventionSelfTest();;
else

## Build a target in a permutation representation.  Matrix-group names are
## retained in the receipt; the permutation copy is only an implementation
## representation for GQuotients and explicit replay.
D972GQBuildTarget := function(label)
  local G,iso,Gp,ord;
  if label="SL2_3" then G:=SL(2,3);
  elif label="GL2_3" then G:=GL(2,3);
  elif label="SL2_4" then G:=SL(2,4);
  elif label="GL2_4" then G:=GL(2,4);
  elif label="SL2_5" then G:=SL(2,5);
  elif label="GL2_5" then G:=GL(2,5);
  elif label="SL2_7" then G:=SL(2,7);
  elif label="GL2_7" then G:=GL(2,7);
  elif label="SL2_8" then G:=SL(2,8);
  elif label="PSL2_7" then G:=PSL(2,7);
  elif label="PGL2_7" then G:=PGL(2,7);
  elif label="PSL2_8" then G:=PSL(2,8);
  elif label="PGL2_8" then G:=PGL(2,8);
  else Error("GQ unknown target label: ",label);
  fi;
  ord:=Size(G);;
  iso:=IsomorphismPermGroup(G);;
  if iso=fail then Error("GQ target permutation conversion failed: ",label); fi;
  Gp:=Image(iso);;
  if Size(Gp)<>ord then Error("GQ target order drift: ",label); fi;
  return rec(label:=label,source:=G,group:=Gp,order:=ord,
    permutation_degree:=LargestMovedPoint(Gp));
end;;

## Load exactly the canonical U_M and roof-word prefix.  The source prefix
## ends inside two surrounding GAP if-blocks; close those blocks explicitly.
D972GQLoadP2Prefix := function()
  local src,at,tmp,tail;
  src:=StringFile("search/d972_b4_pquotient_v1.g");;
  if src=fail then Error("GQ p-quotient source missing"); fi;
  src:=ReplacedString(src,
    "323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd",
    D972GQWorkerExpectedSha);;
  at:=PositionSublist(src,"## SmallGroup targets");;
  if at=fail then Error("GQ p-quotient prefix marker drift"); fi;
  tail:=Concatenation(src{[1..at-1]},"\nfi;\nfi;\n");;
  tmp:=Filename(DirectoryTemporary(),"d972_b4_gq_p2_prefix.g");;
  FileString(tmp,tail);;
  Read(tmp);;
end;;

## Recompute the exact six-generator norm independently of P2Roof.  The
## expected digest is pinned to the corrected F6 construction.
D972GQNormWords := function(words, f6g, rho)
  local out,sw,jf,orb,v,t,a,z;
  out:=[];;
  for sw in words do
    jf:=One(f6g[1]);;
    for a in sw do
      if a=1 then jf:=jf*f6g[1];
      elif a=-1 then jf:=jf*f6g[1]^-1;
      elif a=2 then jf:=jf*f6g[4];
      elif a=-2 then jf:=jf*f6g[4]^-1;
      else Error("GQ roof row is not F2"); fi;
    od;
    orb:=[];; v:=jf;;
    for t in [1..5] do
      Add(orb,v);;
      v:=MappedWord(v,f6g,rho);;
    od;
    z:=One(f6g[1]);;
    for t in Reversed([1..5]) do z:=z*orb[t]; od;
    Add(out,P2Signed(z));;
  od;
  return out;
end;;

## Check all 158 relators in all five rho images, and evaluate exact F6 norm
## words.  P2Roof remains a second in-process convention cross-check.
D972GQScan := function(target, normWords, rho)
  local h0,hp,t,r,bad,one,fails,first,w,z;
  h0:=List(Ugens,g->Image(target,g));;
  hp:=[];; Add(hp,h0);;
  for t in [1..4] do
    Add(hp,List([1..6],r->D972GQEvalSigned(rho[r],hp[t])));
  od;
  one:=One(h0[1]);;
  bad:=[];;
  for t in [1..5] do
    for r in relsU do
      if D972GQEvalSigned(P2Signed(r),hp[t])<>one then
        Add(bad,[t,Position(relsU,r)]);;
      fi;
    od;
  od;
  if List([1..6],r->D972GQEvalSigned(rho[r],hp[5]))<>h0 then
    Error("GQ target rho^5 image failure");
  fi;
  fails:=[];; first:=fail;;
  for t in [1..Length(normWords)] do
    w:=normWords[t];; z:=D972GQEvalSigned(w,h0);;
    if z<>one then
      Add(fails,t);;
      if first=fail then first:=rec(index:=t,word:=P2RoofWords[t],defect:=z); fi;
    fi;
  od;
  return rec(h0:=h0,hp:=hp,relator_bad:=bad,fails:=fails,first:=first,
    rho5:=true);
end;;

## Return the first defect receipt through the existing exact serializer.
D972GQScanTarget := function(targetRec, normWords, rho)
  local qs,epiCount,i,epi,scan,row,receipt,summary;
  Print("B4_GQ_TARGET_BEGIN label=",targetRec.label,
    " order=",targetRec.order," degree=",targetRec.permutation_degree,"\n");
  qs:=GQuotients(Ufp,targetRec.group:findall:=true);;
  epiCount:=Length(qs);;
  Print("B4_GQ_EPISODE_COUNT label=",targetRec.label," count=",epiCount,"\n");
  summary:=[];; receipt:=fail;; i:=0;;
  for epi in qs do
    i:=i+1;;
    scan:=D972GQScan(epi,normWords,rho);;
    row:=rec(epi_index:=i,epi_count:=epiCount,
      relator_bad_count:=Length(scan.relator_bad),
      roof_fail_count:=Length(scan.fails),rho5:=scan.rho5);
    Add(summary,row);;
    if scan.first<>fail and receipt=fail then
      receipt:=P2MakeReceipt(targetRec.label,targetRec.order,scan.h0,
        rec(first:=scan.first),i,epiCount);
      Print("B4_GQ_DEFECT label=",targetRec.label," epi=",i,
        " roof_index=",scan.first.index,"\n");
    fi;
  od;
  return rec(epi_count:=epiCount,summary:=summary,receipt:=receipt);
end;;

## Canonical prefix performs the source/artifact gates.  Run the asymmetric
## convention selftest again after the prefix has loaded P2's definitions.
D972GQLoadP2Prefix();;
Print("B4_GQ_PREFIX_PASS relators=",Length(relsU)," roof=",Length(P2RoofWords),
  " target_digest=",P2TargetDigest," relator_digest=",P2RelDigest,
  " word_key_digest=",P2WordKeyDigest,"\n");
D972GQConventionSelfTest();;

F6GQ:=FreeGroup(6);; F6GensGQ:=GeneratorsOfGroup(F6GQ);;
RhoGQ:=[(F6GensGQ[3]*F6GensGQ[5]*F6GensGQ[6])^-1,
  F6GensGQ[3],F6GensGQ[5],
  (F6GensGQ[1]*F6GensGQ[2]*F6GensGQ[3])^-1,
  (F6GensGQ[1]*F6GensGQ[4]*F6GensGQ[5])^-1,
  F6GensGQ[1]];;
NormWordsGQ:=D972GQNormWords(P2RoofWords,F6GensGQ,RhoGQ);;
NormDigestGQ:=HexSHA256(P2Json(NormWordsGQ));;
if NormDigestGQ<>"ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e" then
  Error("GQ exact norm digest drift: ",NormDigestGQ);
fi;
Print("B4_GQ_NORM_PASS digest=",NormDigestGQ," order=[4,3,2,1,0]\n");

TargetGQ:=D972GQBuildTarget(D972GQTargetName);;
RunGQ:=D972GQScanTarget(TargetGQ,NormWordsGQ,RhoGQ);;
if RunGQ.receipt<>fail then
  localReceipt:=OutputTextFile(D972GQReceiptOutput,false);;
  SetPrintFormattingStatus(localReceipt,false);;
  PrintTo(localReceipt,Concatenation(RunGQ.receipt,"\n"));;
  CloseStream(localReceipt);;
  Print("B4_GQ_RECEIPT_WRITTEN output=",D972GQReceiptOutput,"\n");
fi;
passCount:=Number(RunGQ.summary,r->r.roof_fail_count=0 and
  r.relator_bad_count=0 and r.rho5=true);;
defectCount:=Number(RunGQ.summary,r->r.roof_fail_count>0);;
status:="UNKNOWN_ALLPASS_CONTINUE";;
if defectCount>0 then status:="B4_A_SIDE_CANDIDATE_PENDING_REPLAY"; fi;
summaryJson:=Concatenation(
  "{\"schema\":\"d972-b4-gquotient-covers/v1\",",
  "\"status\":",D972GQJson(status),
  ",\"target\":",D972GQJson(D972GQTargetName),
  ",\"target_order\":",String(TargetGQ.order),
  ",\"target_permutation_degree\":",String(TargetGQ.permutation_degree),
  ",\"relator_count\":158,\"roof_count\":972,",
  "\"target_key_digest\":",D972GQJson(P2TargetDigest),
  ",\"relator_digest\":",D972GQJson(P2RelDigest),
  ",\"normalized_rows_digest\":",D972GQJson(P2WordKeyDigest),
  ",\"roof_norm_digest\":",D972GQJson(NormDigestGQ),
  ",\"epi_count\":",String(RunGQ.epi_count),
  ",\"allpass_epi_count\":",String(passCount),
  ",\"defect_epi_count\":",String(defectCount),
  ",\"receipt_present\":",D972GQJson(RunGQ.receipt<>fail),
  ",\"receipt_output\":",D972GQJson(D972GQReceiptOutput),"}");
D972GQWrite(summaryJson);;
Print("B4_GQ_DONE label=",D972GQTargetName," epis=",RunGQ.epi_count,
  " allpass=",passCount," defects=",defectCount,
  " output=",D972GQOutput,"\n");
Print("B4_GQ_FINAL_MARKER status=",status," target=",D972GQTargetName,
  " epis=",RunGQ.epi_count," defects=",defectCount,"\n");
fi;

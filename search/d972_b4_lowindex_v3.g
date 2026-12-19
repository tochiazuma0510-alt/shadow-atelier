#############################################################################
## D972 B4-A low-index max-8 scanner, canonical-v2 input.
##
## Numeric-only preamble controls:
##   D972_B4_LI_V3_MAX_INDEX:=8;; D972_B4_LI_V3_SELFTEST:=0;;
## Full mode uses the supplied bound (7 or 8); other values fail closed.  It builds
## F6/<158 exact relators> from the corrected c61b2 JSON, enumerates every
## LowIndexSubgroupsFpGroup subgroup through the requested index, and checks every exact
## rho^4...rho^0 roof norm.  All-pass is UNKNOWN.  A valid first roof defect
## is emitted as a d972-b4-finite-image/v2 receipt for the independent checker.
#############################################################################

if not IsBound(GetEnv) then GetEnv:=name->fail; fi;;
if LoadPackage("json")<>true then Error("LI v3: json package unavailable"); fi;
if not IsBound(D972_B4_LI_V3_MAX_INDEX) then D972_B4_LI_V3_MAX_INDEX:=8;; fi;;
D972LIV3Max:=D972_B4_LI_V3_MAX_INDEX;; D972LIV3Selftest:=0;;
if IsBound(D972_B4_LI_V3_MAX_INDEX) then
  D972LIV3Max:=D972_B4_LI_V3_MAX_INDEX;
fi;
if IsBound(D972_B4_LI_V3_SELFTEST) then
  D972LIV3Selftest:=D972_B4_LI_V3_SELFTEST;
fi;
if not IsInt(D972LIV3Max) or
   (D972LIV3Max<>7 and D972LIV3Max<>8) then
  Error("LI v3: max-index must be numeric 7 or 8");
fi;
if not IsInt(D972LIV3Selftest) or
   (D972LIV3Selftest<>0 and D972LIV3Selftest<>1) then
  Error("LI v3: numeric selftest flag drift");
fi;

D972LIV3SourceSha:="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972LIV3Rho:=[[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]];;
D972LIV3RhoSha:="23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed";;
D972LIV3RelSha:="12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972LIV3RoofSha:="3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8";;
D972LIV3NormSha:="ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e";;
D972LIV3TargetSha:="9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62";;
D972LIV3WordKeySha:="283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930";;
D972LIV3InputPath:="search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
D972LIV3InputSchema:="d972-b4-p2-magnus-input/v2";;
D972LIV3Out:="ci/out/d972_b4_lowindex_v3.json";;
D972LIV3DefectOut:="ci/out/d972_b4_lowindex_v3.defect.json";;
if IsBound(D972_B4_LI_V3_INPUT) then D972LIV3InputPath:=D972_B4_LI_V3_INPUT; fi;;
if IsBound(D972_B4_LI_V3_OUTPUT) then D972LIV3Out:=D972_B4_LI_V3_OUTPUT; fi;;
if IsBound(D972_B4_LI_V3_DEFECT_OUTPUT) then D972LIV3DefectOut:=D972_B4_LI_V3_DEFECT_OUTPUT; fi;;

D972LIV3Join:=function(xs,sep)
  local out,i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;
D972LIV3Json:=function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("LI v3: JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972LIV3Json(x[i]));;
  return Concatenation("[",D972LIV3Join(p,","),"]");
end;;
D972LIV3Write:=function(path,s)
  local f;
  f:=OutputTextFile(path,false);; SetPrintFormattingStatus(f,false);
  PrintTo(f,Concatenation(s,"\n"));; CloseStream(f);
end;;

D972LIV3RelWords:=fail;; D972LIV3RoofWords:=fail;; D972LIV3Keys:=fail;;
D972LIV3SourceActual:=fail;; D972LIV3RelDigest:=fail;;
D972LIV3RoofDigest:=fail;; D972LIV3TargetDigest:=fail;;
D972LIV3NormRows:=fail;; D972LIV3NormDigest:=fail;;

D972LIV3LoadInput:=function()
  local src,obj,keys,joined,i;
  src:=StringFile(D972LIV3InputPath);;
  if src=fail then Error("LI v3: corrected JSON input missing"); fi;
  D972LIV3SourceActual:=HexSHA256(src);;
  if D972LIV3SourceActual<>D972LIV3SourceSha then
    Error("LI v3: corrected JSON source SHA drift: ",D972LIV3SourceActual);
  fi;
  obj:=JsonStringToGap(src);;
  if not IsRecord(obj) or obj.schema<>D972LIV3InputSchema then
    Error("LI v3: corrected input schema drift");
  fi;
  if obj.rho_words<>D972LIV3Rho or
     not IsBound(obj.rho_words_source) or
     obj.rho_words_source<>"universal_v2_canonical" then
    Error("LI v3: canonical rho drift");
  fi;
  D972LIV3RelWords:=obj.all_relators;; D972LIV3RoofWords:=obj.roof_words;;
  D972LIV3Keys:=obj.target_keys;; D972LIV3RelDigest:=obj.all_relators_sha256;;
  D972LIV3RoofDigest:=obj.roof_words_sha256;; D972LIV3TargetDigest:=obj.target_key_digest;;
  if Length(D972LIV3RelWords)<>158 or Length(D972LIV3RoofWords)<>972 or
     Length(D972LIV3Keys)<>972 then Error("LI v3: input count drift"); fi;
  if D972LIV3RelDigest<>D972LIV3RelSha or
     D972LIV3RoofDigest<>D972LIV3RoofSha or
     D972LIV3TargetDigest<>D972LIV3TargetSha then
    Error("LI v3: input digest metadata drift");
  fi;
  if HexSHA256(D972LIV3Json(D972LIV3RelWords))<>D972LIV3RelSha then
    Error("LI v3: relator digest recomputation drift");
  fi;
  if HexSHA256(D972LIV3Json(D972LIV3RoofWords))<>D972LIV3RoofSha then
    Error("LI v3: roof digest recomputation drift");
  fi;
  keys:=ShallowCopy(D972LIV3Keys);; Sort(keys);; joined:="";;
  for i in [1..Length(keys)] do joined:=Concatenation(joined,keys[i],"\n"); od;
  if HexSHA256(joined)<>D972LIV3TargetSha then
    Error("LI v3: target digest recomputation drift");
  fi;
  Print("B4_LI_V3_INPUT_AUDIT_PASS source_sha256=",D972LIV3SourceActual,
    " relators=158 roofs=972 rho_sha256=",D972LIV3RhoSha,"\n");
end;;

D972LIV3EvalSigned:=function(w,imgs)
  local q,x,g;
  if not IsList(imgs) or Length(imgs)<>6 then Error("LI v3: image list drift"); fi;
  q:=One(imgs[1]);;
  for x in w do
    if not IsInt(x) or x=0 or AbsInt(x)>6 then Error("LI v3: signed letter drift"); fi;
    g:=AbsInt(x);; if x>0 then q:=q*imgs[g]; else q:=q*imgs[g]^-1; fi;
  od;
  return q;
end;;
D972LIV3EvalFree:=function(w,imgs)
  local e,i,g,n,q;
  e:=ExtRepOfObj(w);; q:=One(imgs[1]);; i:=1;
  while i<=Length(e) do
    g:=e[i];; n:=e[i+1];;
    if not IsInt(g) or not IsInt(n) or g<1 or g>6 or n=0 then
      Error("LI v3: free ExtRep drift");
    fi;
    q:=q*imgs[g]^n;; i:=i+2;
  od;
  return q;
end;;
D972LIV3ExtToSigned:=function(e)
  local out,i,g,n,j;
  out:=[];; i:=1;;
  while i<=Length(e) do
    g:=e[i];; n:=e[i+1];;
    if n>0 then for j in [1..n] do Add(out,g); od;
    else for j in [1..-n] do Add(out,-g); od; fi;
    i:=i+2;
  od;
  return out;
end;;

F6LIV3:=FreeGroup(6);; F6LIV3Gens:=GeneratorsOfGroup(F6LIV3);;
D972LIV3SignedToFree:=function(a)
  local w,x;
  w:=One(F6LIV3Gens[1]);;
  for x in a do
    if x>0 then w:=w*F6LIV3Gens[x]; else w:=w*F6LIV3Gens[-x]^-1; fi;
  od;
  return w;
end;;
D972LIV3BuildNormRows:=function()
  local rows,a,jf,x,orb,v,z,t,rhofree;
  rhofree:=List(D972LIV3Rho,D972LIV3SignedToFree);; rows:=[];;
  for a in D972LIV3RoofWords do
    jf:=One(F6LIV3Gens[1]);;
    for x in a do
      if x=1 then jf:=jf*F6LIV3Gens[1];
      elif x=-1 then jf:=jf*F6LIV3Gens[1]^-1;
      elif x=2 then jf:=jf*F6LIV3Gens[4];
      elif x=-2 then jf:=jf*F6LIV3Gens[4]^-1;
      else Error("LI v3: roof row is not F2"); fi;
    od;
    orb:=[];; v:=jf;;
    for t in [1..5] do Add(orb,v);; v:=D972LIV3EvalFree(v,rhofree); od;
    z:=One(F6LIV3Gens[1]);;
    for t in Reversed([1..5]) do z:=z*orb[t]; od;
    Add(rows,D972LIV3ExtToSigned(ExtRepOfObj(z)));
  od;
  return rows;
end;;

D972LIV3SelfTest:=function()
  local S,id,h,one;
  S:=SymmetricGroup(4);; id:=One(S);;
  h:=[(1,2),id,(1,3,4),(2,3),(2,4),(1,4)];; one:=One(S);
  if h[2]=h[4] then Error("LI v3: y/U4 guard drift"); fi;
  if D972LIV3EvalSigned([1,-1],h)<>one then
    Error("LI v3: inverse evaluator selftest failed");
  fi;
  if D972LIV3Rho[1]<>[-6,-5,-3] or D972LIV3Rho[4]<>[-3,-2,-1] or
     D972LIV3Rho[5]<>[-5,-4,-1] then
    Error("LI v3: canonical rho selftest failed");
  fi;
  Print("B4_LI_V3_SELFTEST_PASS max_index=",D972LIV3Max," numeric_controls=true y_to_U4=true\n");
end;;

if D972LIV3Selftest=1 then
  D972LIV3SelfTest();;
  Print("B4_LI_V3_SELFTEST_FINAL_MARKER max_index=",D972LIV3Max,"\n");
else
  D972LIV3LoadInput();;
  D972LIV3NormRows:=D972LIV3BuildNormRows();;
  D972LIV3NormDigest:=HexSHA256(D972LIV3Json(D972LIV3NormRows));;
  if D972LIV3NormDigest<>D972LIV3NormSha then
    Error("LI v3: norm digest drift: ",D972LIV3NormDigest);
  fi;
  Print("B4_LI_V3_NORM_PASS digest=",D972LIV3NormDigest,
    " order=[4,3,2,1,0] j=(1->U1,2->U4)\n");

  RelsLIV3:=List(D972LIV3RelWords,D972LIV3SignedToFree);;
  UfpLIV3:=F6LIV3/RelsLIV3;; UgensLIV3:=GeneratorsOfGroup(UfpLIV3);;
  if Length(UgensLIV3)<>6 then Error("LI v3: U generator count drift"); fi;
  relsU_LIV3:=RelsLIV3;;

  D972LIV3Scan:=function(qh)
    local h0,hp,t,r,one,bad,relok,rho5,fails,first,z;
    h0:=List(UgensLIV3,g->Image(qh,g));;
    hp:=[];; Add(hp,h0);;
    for t in [1..4] do
      Add(hp,List([1..6],r->D972LIV3EvalSigned(D972LIV3Rho[r],hp[t])));
    od;
    one:=One(h0[1]);; bad:=[];; relok:=[];;
    for r in [1..Length(relsU_LIV3)] do
      Add(relok,IsOne(D972LIV3EvalSigned(D972LIV3RelWords[r],h0)));
    od;
    for t in [1..5] do
      for r in [1..Length(D972LIV3RelWords)] do
        if D972LIV3EvalSigned(D972LIV3RelWords[r],hp[t])<>one then Add(bad,[t,r]); fi;
      od;
    od;
    rho5:=List([1..6],r->D972LIV3EvalSigned(D972LIV3Rho[r],hp[5]))=h0;;
    fails:=[];; first:=fail;;
    if Length(bad)=0 and rho5 then
      for t in [1..Length(D972LIV3NormRows)] do
        z:=D972LIV3EvalSigned(D972LIV3NormRows[t],h0);;
        if z<>one then
          Add(fails,t);;
          if first=fail then first:=rec(index:=t,word:=D972LIV3RoofWords[t],defect:=z); fi;
        fi;
      od;
    fi;
    return rec(h0:=h0,relok:=relok,bad:=bad,rho5:=rho5,fails:=fails,first:=first);
  end;;

  D972LIV3Receipt:=function(scan,qi,qcount,qindex,qorder)
    local degree,wit,defect;
    degree:=qindex;; wit:=scan.first;; defect:=wit.defect;;
    D972LIV3Write(D972LIV3DefectOut,Concatenation(
      "{\"schema\":\"d972-b4-finite-image/v2\",\"target\":\"LI",String(D972LIV3Max),"\",",
      "\"target_order\":",String(qorder),",\"epi_index\":",String(qi),
      ",\"epi_count\":",String(qcount),",\"h_images\":",D972LIV3Json(
        List(scan.h0,g->List([1..degree],i->i^g))),
      ",\"rho_words\":",D972LIV3Json(D972LIV3Rho),
      ",\"rho_words_source\":\"universal_v2_canonical\",\"rho_words_legacy_json_mismatch\":false",
      ",\"rho_words_sha256\":",D972LIV3Json(D972LIV3RhoSha),
      ",\"source_sha256\":",D972LIV3Json(D972LIV3SourceActual),
      ",\"p2_input_schema\":",D972LIV3Json(D972LIV3InputSchema),
      ",\"p2_input_file_sha256\":",D972LIV3Json(D972LIV3SourceActual),
      ",\"all_relators\":",D972LIV3Json(D972LIV3RelWords),
      ",\"all_relators_sha256\":",D972LIV3Json(D972LIV3RelSha),
      ",\"relator_bools\":",D972LIV3Json(scan.relok),",\"rho5\":true",
      ",\"target_keys\":",D972LIV3Json(D972LIV3Keys),
      ",\"target_key_digest\":",D972LIV3Json(D972LIV3TargetSha),
      ",\"roof_words\":",D972LIV3Json(D972LIV3RoofWords),
      ",\"roof_words_sha256\":",D972LIV3Json(D972LIV3RoofSha),
      ",\"witness_index\":",String(wit.index),",\"witness_word\":",
      D972LIV3Json(wit.word),",\"expected_defect\":",D972LIV3Json(
        List([1..degree],i->i^defect)),
      ",\"word_key_artifact_sha256\":",D972LIV3Json(D972LIV3WordKeySha),"}"));
  end;;

  Print("B4_LI_V3_LOW_INDEX_BEGIN max_index=",D972LIV3Max," exhaustive=true\n");
  liLIV3:=LowIndexSubgroupsFpGroup(UfpLIV3,D972LIV3Max);;
  qRowsLIV3:=[];; firstLIV3:=fail;; qiLIV3:=0;;
  for HqLIV3 in liLIV3 do
    qiLIV3:=qiLIV3+1;; mLIV3:=Index(UfpLIV3,HqLIV3);;
    qhLIV3:=FactorCosetAction(UfpLIV3,HqLIV3);;
    scanLIV3:=D972LIV3Scan(qhLIV3);;
    if scanLIV3.first<>fail and firstLIV3=fail then
      firstLIV3:=rec(scan:=scanLIV3,qi:=qiLIV3,index:=mLIV3,
        order:=Size(Image(qhLIV3)));
    fi;
    Add(qRowsLIV3,Concatenation(
      "{\"index\":",String(mLIV3),",\"order\":",String(Size(Image(qhLIV3))),
      ",\"relator_bad\":",String(Number(scanLIV3.relok,x->not x)),
      ",\"rho5\":",D972LIV3Json(scanLIV3.rho5),
      ",\"roof_fail_count\":",String(Length(scanLIV3.fails)),"}"));
    Print("B4_LI_V3_Q qi=",qiLIV3," index=",mLIV3," order=",Size(Image(qhLIV3)),
      " rel_bad=",Number(scanLIV3.relok,x->not x)," rho5=",scanLIV3.rho5,
      " roof_fails=",Length(scanLIV3.fails),"\n");
  od;
  if firstLIV3<>fail then
    D972LIV3Receipt(firstLIV3.scan,firstLIV3.qi,Length(liLIV3),
      firstLIV3.index,firstLIV3.order);;
  fi;
  StatusLIV3:="UNKNOWN_ALLPASS_CONTINUE";;
  if firstLIV3<>fail then StatusLIV3:="DEFECT_CANDIDATE_PENDING_REPLAY"; fi;
  D972LIV3ReceiptField:="null";;
  if firstLIV3<>fail then D972LIV3ReceiptField:=D972LIV3Json(D972LIV3DefectOut); fi;
  SummaryLIV3:=Concatenation(
    "{\"schema\":\"d972-b4-lowindex/v3\",\"status\":",
    D972LIV3Json(StatusLIV3),",\"max_index\":",String(D972LIV3Max),",\"exhaustive\":true,",
    "\"quotient_count\":",String(Length(liLIV3)),",\"relator_count\":158,\"roof_count\":972,",
    "\"source_sha256\":",D972LIV3Json(D972LIV3SourceActual),
    ",\"p2_input_schema\":",D972LIV3Json(D972LIV3InputSchema),
    ",\"p2_input_file_sha256\":",D972LIV3Json(D972LIV3SourceActual),
    ",\"rho_words_source\":\"universal_v2_canonical\",\"rho_words_legacy_json_mismatch\":false",
    ",\"rho_words_sha256\":",D972LIV3Json(D972LIV3RhoSha),
    ",\"all_relators_sha256\":",D972LIV3Json(D972LIV3RelSha),
    ",\"roof_words_sha256\":",D972LIV3Json(D972LIV3RoofSha),
    ",\"roof_norm_sha256\":",D972LIV3Json(D972LIV3NormSha),
    ",\"target_key_digest\":",D972LIV3Json(D972LIV3TargetSha),
    ",\"word_key_artifact_sha256\":",D972LIV3Json(D972LIV3WordKeySha),
    ",\"quotients\":[",D972LIV3Join(qRowsLIV3,","),
    "],\"defect_receipt\":",D972LIV3ReceiptField,"}");
  D972LIV3Write(D972LIV3Out,SummaryLIV3);;
  Print("B4_LI_V3_ARTIFACT_WRITTEN path=",D972LIV3Out,"\n");
  if firstLIV3<>fail then Print("B4_LI_V3_DEFECT_RECEIPT path=",D972LIV3DefectOut,"\n"); fi;
  Print("B4_LI_V3_FINAL_MARKER status=",StatusLIV3,
    " max_index=",D972LIV3Max," quotients=",Length(liLIV3),"\n");
fi;

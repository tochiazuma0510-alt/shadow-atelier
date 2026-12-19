#############################################################################
## D972 k=9 roof: the unique marked trivial C3 cell, v5.
##
## This producer is GHA-only.  It intentionally never constructs an infinite
## PB3/PB4 subgroup presentation and never calls an infinite fp conversion API.  PB3 is
## represented by its standard finite-presentation source ledger
## <x12,x13,x23 | [c,x12]=[c,x13]=[c,x23]=1>, c=x12*x13*x23.  Images of
## that presentation are checked in finite targets.  Equality of the five
## coface intersection with the candidate PB3 kernel is proved by finite
## factor maps in both directions between their finite images.
##
## The marked trivial-action line is realized by the six C9 scalar lifts
## z in {1,2,4,5,7,8}; these are the first missing radix above the unique
## F3 line, and all have center order 3.  Each is a below-M extension only
## when ker(H -> M)>1.  The semantic assertion M=K^(9) intersect N_S4 is
## emitted as a named binding gate and remains false unless an independent
## semantic receipt is supplied.  Frozen 972 rows are evaluated exactly in
## each finite cell when the finite gates pass; an all-pass fibre is never B.
#############################################################################

if LoadPackage("json")<>true then Error("k9 relative c3 v5: json unavailable"); fi;;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

K9V5Json:=function(x)
  local a,i;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return JStr(x); fi;
  if IsList(x) then
    a:=List([1..Length(x)],i->K9V5Json(x[i]));;
    return Concatenation("[",JoinC(a,","),"]");
  fi;
  Error("k9 relative c3 v5: JSON value drift");
end;;

K9V5Eval:=function(w,imgs)
  local q,x,k;
  q:=One(imgs[1]);;
  for x in w do
    if x=0 or AbsInt(x)>Length(imgs) then Error("k9 v5: word alphabet drift"); fi;
    k:=AbsInt(x);;
    if x>0 then q:=q*imgs[k]; else q:=q*imgs[k]^-1; fi;
  od;
  return q;
end;;

## W-4 paper product: paper a*b*c is native GAP c*b*a.
K9V5Paper:=function(xs)
  local q,i;
  q:=One(xs[1]);;
  for i in [Length(xs),Length(xs)-1..1] do q:=q*xs[i]; od;
  return q;
end;;

K9V5DelWord:=function(w,imgs)
  return K9V5Eval(w,imgs);
end;;

K9V5PB3RelPass:=function(imgs)
  local c;
  c:=imgs[1]*imgs[2]*imgs[3];;
  return ForAll(imgs,q->Comm(c,q)=One(q));
end;;

## PB4 edge words in [x12,x13,x14,x23,x24,x34] and native PB3 order.
K9V5CofaceWords:=[[[1],[2],[4]],[[4],[5],[6]],[[2,4],[3,5],[6]],
  [[1,2],[3],[5,6]],[[1],[2,3],[4,5]]];;

K9V5CofaceCanary:=function()
  return Length(K9V5CofaceWords)=5 and
    K9V5CofaceWords[1]=[[1],[2],[4]] and
    K9V5CofaceWords[2]=[[4],[5],[6]] and
    K9V5CofaceWords[3]=[[2,4],[3,5],[6]] and
    K9V5CofaceWords[4]=[[1,2],[3],[5,6]] and
    K9V5CofaceWords[5]=[[1],[2,3],[4,5]];
end;;

K9V5FactorPass:=function(src,tgt,srcImgs,tgtImgs)
  local f;
  f:=GroupHomomorphismByImages(src,tgt,srcImgs,tgtImgs);;
  return f<>fail;
end;;

if IsBound(D972_B4_K9_RELATIVE_C3_V5_SELFTEST) and
   D972_B4_K9_RELATIVE_C3_V5_SELFTEST=true then
  if not K9V5CofaceCanary() then Error("k9 v5 coface canary drift"); fi;
  if not K9V5CofaceWords[1]=[[1],[2],[4]] then Error("k9 v5 native order drift"); fi;
  Print("D972_B4_K9_RELATIVE_C3_V5_SELFTEST_PASS finite_source=true no_infinite_fp=true\n");
else
  K9V5Input:="search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
  K9V5Output:="ci/out/d972_b4_k9_relative_c3_v5.json";;
  if IsBound(D972_B4_K9_RELATIVE_C3_V5_INPUT) then K9V5Input:=D972_B4_K9_RELATIVE_C3_V5_INPUT; fi;
  if IsBound(D972_B4_K9_RELATIVE_C3_V5_OUTPUT) then K9V5Output:=D972_B4_K9_RELATIVE_C3_V5_OUTPUT; fi;
  wordsSha:="564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
  canonPath:="search/certs/ihnec_r4b_run_20260801.json";;
  canonSha:="fdf5fd367cdd00e4aafde4d1ac4ef3708e6f3efd338f7b7945646879e0002fd2";;
  canonRowSha:="e9e1cb711dc700b3588902b7b05f83ae0ca1967983d70d46fc22825b96b0136c";;
  targetKeySha:="9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62";;
  tupleSha:="32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91";;
  artifactCanonicalSha:="283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930";;
  src:=StringFile(K9V5Input);; if src=fail or HexSHA256(src)<>wordsSha then Error("k9 v5 word SHA drift"); fi;
  obj:=JsonStringToGap(src);;
  if obj=fail or obj.schema<>"d972-b4-word-key-artifact/v1" or obj.count<>972 or Length(obj.rows)<>972 then Error("k9 v5 word artifact drift"); fi;
  rows:=obj.rows;;
  canon:=StringFile(canonPath);; if canon=fail or HexSHA256(canon)<>canonSha then Error("k9 v5 canonical SHA drift"); fi;
  if obj.source_target_key_digest<>targetKeySha or obj.frozen_tuple_sha256<>tupleSha or
     obj.canonical_bytes_sha256<>artifactCanonicalSha then Error("k9 v5 artifact digest drift"); fi;

  ## Exact finite roof construction used by the existing D972 base lane.
  g9:=MakeGn(9);; CheckGF8();;
  Smat:=MakeMatGF8(1,0,1,1);; Tmat:=MakeMatGF8(4,3,1,5);;
  Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);;
  Xp:=(Sperm*Tperm^-1)^2;; Yp:=Sperm^-1*Xp*Sperm;;
  XM:=Sum3(g9.x,27,Xp,9);; YM:=Sum3(g9.y,27,Yp,9);; GM:=Group(XM,YM);;
  if Size(GM)<>1469664 then Error("k9 v5 M order drift"); fi;

  ## The F3 line has six C9 scalar lifts; enumerate all before judging the
  ## finite fibre.  This closes the missing radix rather than selecting z=1.
  C9:=CyclicGroup(IsPermGroup,9);; radix:=[1,2,4,5,7,8];; resultJsons:=[];;
  totalZero:=0;; anyFinite:=true;;
  for z9 in radix do
  E3:=DirectProduct(GM,C9);; em:=Embedding(E3,1);; ec:=Embedding(E3,2);;
  c9gen:=Image(ec,GeneratorsOfGroup(C9)[1]);;
  lx:=Image(em,XM)*c9gen^z9;; l13:=Image(em,XM^-1*YM^-1)*c9gen^z9;; ly:=Image(em,YM)*c9gen^z9;;
  H:=Group(lx,ly);; P:=Group(lx,l13,ly);;
  hToM:=GroupHomomorphismByImages(H,GM,[lx,ly],[XM,YM]);;
  pToM:=GroupHomomorphismByImages(P,GM,[lx,l13,ly],[XM,XM^-1*YM^-1,YM]);;
  hOnto:=hToM<>fail and Size(Image(hToM))=Size(GM);;
  pOnto:=pToM<>fail and Size(Image(pToM))=Size(GM);;
  hKer:=fail;; pKer:=fail;; if hToM<>fail then hKer:=Size(Kernel(hToM)); fi;;
  if pToM<>fail then pKer:=Size(Kernel(pToM)); fi;;
  hp:=H=P;; center:=lx*l13*ly;; centerCentral:=ForAll([lx,l13,ly],q->Comm(center,q)=One(P));;
  tauMap:=GroupHomomorphismByImages(H,H,[lx,ly],[ly,lx^-1*ly^-1]);;
  tauPass:=tauMap<>fail and lx^-1*ly^-1=(ly*lx)^-1 and lx^-1*ly^-1<>(lx*ly)^-1;;

  ## Four deletion maps are finite word maps into GM; no PB4 fp group is made.
  delRows:=[ [[],[],[],[1],[2],[3]], [[],[1],[2],[],[],[3]],
    [[1],[],[2],[],[3],[]], [[1],[2],[],[3],[],[]] ];;
  baseImgs:=[XM,XM^-1*YM^-1,YM];;
  delImgs:=List(delRows,r->List(r,w->K9V5DelWord(w,baseImgs)));;
  D4:=DirectProduct(GM,GM,GM,GM,C9);; de:=List([1..5],i->Embedding(D4,i));;
  edgeImgs:=List([1..6],j->Product(Concatenation(
    List([1..4],i->Image(de[i],delImgs[i][j])),[Image(de[5],c9gen^z9)])));;
  cofaceImgs:=List(K9V5CofaceWords,t->List(t,w->K9V5Eval(w,edgeImgs)));;
  cofaceRelPass:=ForAll(cofaceImgs,K9V5PB3RelPass);;
  cofaceCanary:=K9V5CofaceCanary();;

  ## N_PB3 is the kernel of the joint five-coface map.  Its finite image
  ## is compared with the candidate P image by factors in both directions.
  D5:=DirectProduct(D4,D4,D4,D4,D4);; d5:=List([1..5],i->Embedding(D5,i));;
  jointImgs:=List([1..3],j->Product(List([1..5],k->Image(d5[k],cofaceImgs[k][j]))));;
  jointGroup:=Group(jointImgs);;
  pRelPass:=K9V5PB3RelPass([lx,l13,ly]);;
  pToJoint:=GroupHomomorphismByImages(P,jointGroup,[lx,l13,ly],jointImgs);;
  jointToP:=GroupHomomorphismByImages(jointGroup,P,jointImgs,[lx,l13,ly]);;
  cofaceFactors:=ForAll(cofaceImgs,t->GroupHomomorphismByImages(jointGroup,Group(t),jointImgs,t)<>fail);;
  nPB3Exact:=pRelPass and pToJoint<>fail and jointToP<>fail and cofaceRelPass and cofaceFactors;

  ## The block diagonal construction is the named semantic bridge anchor.
  ## It is not silently promoted to equality with K^(9) intersect N_S4:
  ## normality/semantic-kernel evidence is an independent required receipt.
  semanticName:="M=K^(9) intersect N_S4";;
  semanticOrderPin:=Size(GM)=1469664;; semanticBindingExact:=false;;
  semanticReason:="block-diagonal M construction and order pin only; K9/N_S4 kernel equality receipt absent";;

  finiteCell:=Order(center)=3 and centerCentral and tauPass and hOnto and pOnto and hp and hKer<>fail and hKer>1 and
    nPB3Exact and semanticOrderPin;;
  rowBits:=[];; fails:=[];;
  if finiteCell then
    th:=GroupHomomorphismByImages(H,H,[lx,ly],[ly,lx]);;
    if th<>fail then
      for ri in [1..Length(rows)] do
        ff:=K9V5Eval(rows[ri][4],[lx,ly]);; m:=rows[ri][1];; u:=2*m+1;;
        h10:=K9V5Paper([ff,Image(th,ff)])=One(H);;
        ymf:=K9V5Paper([ly^m,ff]);; ty:=Image(tauMap,ymf);;
        h11:=K9V5Paper([Image(tauMap,ty),ty,ymf])=One(H);;
        ga:=lx^u;; gb:=K9V5Paper([ff^-1,ly^u,ff]);;
        good:=h10 and h11 and Size(Group(ga,gb))=Size(P);;
        Add(rowBits,good);; if not good then Add(fails,ri); fi;
      od;
    fi;
  fi;
  if Length(rowBits)<>Length(rows) then rowBits:=List(rows,q->false);; fails:=[1..Length(rows)]; fi;
  anyZero:=Length(fails)>0;; totalZero:=totalZero+Length(fails);;
  fiberStatus:="FINITE_CELL_COMPUTED_NOT_SEMANTIC";;
  if not finiteCell then fiberStatus:="FINITE_CELL_GATE_FAILED"; fi;
  if finiteCell and not anyZero then fiberStatus:="ALL_PASS_NONTERMINAL"; fi;
  if not finiteCell then anyFinite:=false; fi;

  oneResult:=Concatenation(
    "{\"radix\":",String(z9),",\"status\":\"FINITE_C9_CELL\",",
    "\"action\":\"trivial\",\"target\":\"M=K9_intersect_N_S4\",\"M_order\":",String(Size(GM)),",
    "\"coefficient_ring\":\"Z/9Z\",\"lambda_mod3\":[1,1,1],",
    "\"pb3_presentation\":\"<x12,x13,x23 | [c,xi]=1, c=x12*x13*x23>\",",
    "\"edge_order\":[\"12\",\"13\",\"14\",\"23\",\"24\",\"34\"],",
    "\"paper_to_native_coface\":[1,3,2],\"tau_gap_word\":\"X^-1*Y^-1\",",
    "\"center_order\":",String(Order(center)),",\"center_central\":",K9V5Json(centerCentral),",
    "\"H_order\":",String(Size(H)),",\"P_order\":",String(Size(P)),",
    "\"H_equals_P\":",K9V5Json(hp),",\"H_to_M_onto\":",K9V5Json(hOnto),",
    "\"H_to_M_kernel_order\":",K9V5Json(hKer),",\"P_to_M_onto\":",K9V5Json(pOnto),",
    "\"P_to_M_kernel_order\":",K9V5Json(pKer),",\"charming_onto\":",K9V5Json(hp and pOnto),",
    "\"coface_count\":5,\"coface_relation_pass\":",K9V5Json(cofaceRelPass),",
    "\"pb3_candidate_relation_pass\":",K9V5Json(pRelPass),",
    "\"coface_inverse_kernel_inclusion\":",K9V5Json(cofaceFactors),",
    "\"N_PB3_intersection_exact\":",K9V5Json(nPB3Exact),",
    "\"finite_factor_P_to_joint\":",K9V5Json(pToJoint<>fail),",
    "\"finite_factor_joint_to_P\":",K9V5Json(jointToP<>fail),",
    "\"semantic_M_name\":",JStr(semanticName),",\"semantic_M_order_pin\":",K9V5Json(semanticOrderPin),",
    "\"semantic_M_binding_exact\":",K9V5Json(semanticBindingExact),",\"semantic_M_binding_reason\":",JStr(semanticReason),",
    "\"finite_cell_gate\":",K9V5Json(finiteCell),",\"fiber_status\":",JStr(fiberStatus),",
    "\"row_bits\":",K9V5Json(rowBits),",\"fail_indices\":",K9V5Json(fails),",
    "\"zero_fiber_count\":",String(Length(fails)),",
    "\"canonical_cert\":{\"path\":",JStr(canonPath),",\"sha256\":",JStr(canonSha),",\"rows_sha256\":",JStr(canonRowSha),",\"row_count\":972,\"outside_648_identified\":false},",
    "\"source_word_artifact\":{\"path\":",JStr(K9V5Input),",\"sha256\":",JStr(wordsSha),",\"row_count\":972,\"source_target_key_digest\":",JStr(targetKeySha),",\"frozen_tuple_sha256\":",JStr(tupleSha),",\"canonical_bytes_sha256\":",JStr(artifactCanonicalSha),"},",
    "\"bridge\":{\"arithmetic_label\":\"UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE\",\"outside_label\":\"UNAVAILABLE_TYPED_OUTSIDE_LABEL\",\"terminal_allowed\":false},",
    "\"provenance\":{\"gap_version\":",JStr(GAPInfo.Version),",\"infinite_fp_api_used\":false,\"producer\":\"d972_b4_k9_relative_c3_v5.g\"}}");
  Add(resultJsons,oneResult);
  od;
  res:=Concatenation(
    "{\"schema\":\"d972-b4-k9-relative-c3/v5\",\"status\":\"FINITE_C9_RADIX\",",
    "\"cell\":\"d972-k3-c3-exponent-v5\",\"action\":\"trivial\",\"radix\":",K9V5Json(radix),",
    "\"target\":\"M=K9_intersect_N_S4\",\"M_order\":1469664,\"results\":[",JoinC(resultJsons,","),"],",
    "\"semantic_M_name\":\"M=K^(9) intersect N_S4\",\"semantic_M_binding_exact\":false,",
    "\"frozen_972\":{\"row_count\":972,\"outside_648_identified\":false,\"canonical_sha256\":",JStr(canonSha),",\"canonical_rows_sha256\":",JStr(canonRowSha),\"word_sha256\":",JStr(wordsSha),"},",
    "\"zero_fiber_count_total\":",String(totalZero),",\"all_finite_cells\":",K9V5Json(anyFinite),",
    "\"bridge\":{\"arithmetic_label\":\"UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE\",\"outside_label\":\"UNAVAILABLE_TYPED_OUTSIDE_LABEL\",\"terminal_allowed\":false},",
    "\"provenance\":{\"gap_version\":",JStr(GAPInfo.Version),",\"infinite_fp_api_used\":false,\"producer\":\"d972_b4_k9_relative_c3_v5.g\"}}\n");
  WriteFile(K9V5Output,res);;
  Print("D972_B4_K9_RELATIVE_C3_V5_WRITTEN ",K9V5Output," radix=",Length(radix)," all_finite=",anyFinite," zero_fiber_total=",totalZero,"\n");
fi;

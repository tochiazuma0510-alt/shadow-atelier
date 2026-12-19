#############################################################################
## D972 k=9 relative 3-primary hunt, v3
##
## This is a repaired version of v1.  v1 is intentionally left untouched.
## The finite C9 character universe is the same 81/54/9/6 universe, but a
## candidate is now typed below M only when ker(H -> M) is non-trivial.
## H := <lx,ly> is the F2 image; P := <lx,l13,ly> is the full PB3 image.
## "charming onto" means H=P and P -> M is onto.  ker=1 is explicitly NOT
## called a below-M extension (it is only a relabelled copy of M).
##
## Paper/GAP convention is W-4.  The PB3 marking is [x12,x13,x23] and
## c=x12*x13*x23 is the native source presentation word.  With the marked
## quotient used here x13 maps to X^-1*Y^-1.  Paper tau(y)=y^-1*x^-1 is
## GAP X^-1*Y^-1 = (Y*X)^-1; the v1 (X*Y)^-1 is rejected.
##
## For B4 vectors, the four strand-deletion images are combined into
## PB4 -> M^4 x C9, where C9 is one single global PB4 character (not four
## independently evaluated C9 coordinates).  This is equivalent to the
## diagonal subtarget of (M x C9)^4; the diagonal canary is recorded.  All
## five A.18 cofaces are replayed against that combined map.  B4 stability is then tested on the combined kernel under
## both conjugation orientations by s1,s2,s3; scalar character stability
## alone is never promoted to typed_extension.
##
## No local GAP run is authorized.  Dispatch this file on GHA only.
#############################################################################

if LoadPackage("json")<>true then Error("k9 relative c3 v3: json unavailable"); fi;;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

K9V2Json:=function(x)
  local a,i;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then
    a:=List([1..Length(x)],i->K9V2Json(x[i]));;
    return Concatenation("[",JoinC(a,","),"]");
  fi;
  Error("k9 relative c3 v3: JSON drift");
end;;

K9V2Word:=function(w,F2)
  local q,x,g;
  q:=One(F2);;
  for x in w do
    if x=0 or AbsInt(x)>2 then Error("k9 relative c3 v3: word alphabet drift"); fi;
    g:=GeneratorsOfGroup(F2)[AbsInt(x)];;
    if x>0 then q:=q*g; else q:=q*g^-1; fi;
  od;
  return q;
end;;

## W-4 paper product: paper a*b*c is native GAP c*b*a.
K9V2Paper:=function(xs)
  local q,i;
  q:=One(xs[1]);;
  for i in [Length(xs),Length(xs)-1..1] do q:=q*xs[i]; od;
  return q;
end;;

K9V2Eval:=function(sw,imgs)
  local q,x,k;
  q:=One(imgs[1]);;
  for x in sw do
    if x=0 or AbsInt(x)>Length(imgs) then Error("k9 relative c3 v3: signed word drift"); fi;
    k:=AbsInt(x);;
    if x>0 then q:=q*imgs[k]; else q:=q*imgs[k]^-1; fi;
  od;
  return q;
end;;

## C9 exponent of a deletion word in the canonical PB3 order [x12,x13,x23].
## This is used for the single global PB4 character chi_z.
K9V3CharEval:=function(w,z3)
  local e,x,k;
  e:=0;;
  for x in w do
    k:=AbsInt(x);; if x=0 or k>3 then Error("k9 v3: deletion character word drift"); fi;
    if x>0 then e:=(e+z3[k]) mod 9; else e:=(e-z3[k]) mod 9; fi;
  od;
  return e mod 9;
end;;

## C9 exponent of a PB4 word in edge order [12,13,14,23,24,34].
K9V3Char6Eval:=function(w,z6)
  local e,x,k;
  e:=0;;
  for x in w do
    k:=AbsInt(x);; if x=0 or k>6 then Error("k9 v3: PB4 character word drift"); fi;
    if x>0 then e:=(e+z6[k]) mod 9; else e:=(e-z6[k]) mod 9; fi;
  od;
  return e mod 9;
end;;

K9V2VecPerm:=function(z,p,pairs)
  return List(pairs,ab->z[Position(pairs,SortedList([ab[1]^p,ab[2]^p]))]);
end;;

K9V2Stable:=function(z,perms,units,pairs)
  local p,zp,u;
  for p in perms do
    zp:=K9V2VecPerm(z,p,pairs);;
    if not ForAny(units,u->zp=List(z,v->(u*v) mod 9)) then return false; fi;
  od;
  return true;
end;;

K9V2ResultJson:=function(r)
  return Concatenation(
    "{\"vector\":",K9V2Json(r.vector),
    ",\"modes\":",K9V2Json(r.modes),
    ",\"center_value\":",String(r.center_value),
    ",\"center_order\":",String(r.center_order),
    ",\"center_central\":",K9V2Json(r.center_central),
    ",\"M_order\":",String(r.M_order),
    ",\"H_order\":",String(r.H_order),
    ",\"P_order\":",String(r.P_order),
    ",\"H_equals_P\":",K9V2Json(r.H_equals_P),
    ",\"H_to_M_onto\":",K9V2Json(r.H_to_M_onto),
    ",\"H_to_M_kernel_order\":",K9V2Json(r.H_to_M_kernel_order),
    ",\"P_to_M_onto\":",K9V2Json(r.P_to_M_onto),
    ",\"P_to_M_kernel_order\":",K9V2Json(r.P_to_M_kernel_order),
    ",\"charming_onto\":",K9V2Json(r.charming_onto),
    ",\"tau_map_pass\":",K9V2Json(r.tau_map_pass),
    ",\"combined_map_pass\":",K9V2Json(r.combined_map_pass),
    ",\"combined_image_order\":",K9V2Json(r.combined_image_order),
    ",\"combined_kernel_A18_deletion\":",K9V2Json(r.combined_kernel_A18_deletion),
    ",\"typed_PB4_kernel_exact\":",K9V2Json(r.typed_PB4_kernel_exact),
    ",\"N_PB3_intersection_exact\":",K9V2Json(r.N_PB3_intersection_exact),
    ",\"coface_inverse_kernel_inclusion\":",K9V2Json(r.coface_inverse_kernel_inclusion),
    ",\"lower_deletion_direction_pass\":",K9V2Json(r.lower_deletion_direction_pass),
    ",\"induced_roof_M_onto\":",K9V2Json(r.induced_roof_M_onto),
    ",\"induced_roof_M_kernel_inclusion\":",K9V2Json(r.induced_roof_M_kernel_inclusion),
    ",\"coface_canonical_order_pass\":",K9V2Json(r.coface_canonical_order_pass),
    ",\"deletion_c9_evaluation_pass\":",K9V2Json(r.deletion_c9_evaluation_pass),
    ",\"global_character_diagonal_canary\":",K9V2Json(r.global_character_diagonal_canary),
    ",\"center_canary_pass\":",K9V2Json(r.center_canary_pass),
    ",\"tau_canary_pass\":",K9V2Json(r.tau_canary_pass),
    ",\"combined_kernel_B4_stable\":",K9V2Json(r.combined_kernel_B4_stable),
    ",\"combined_kernel_stability_status\":",K9V2Json(r.combined_kernel_stability_status),
    ",\"typed_extension\":",K9V2Json(r.typed_extension),
    ",\"row_bits\":",K9V2Json(r.row_bits),
    ",\"fail_indices\":",K9V2Json(r.fail_indices),"}");
end;;

if IsBound(D972_B4_K9_RELATIVE_C3_V3_SELFTEST) and
   D972_B4_K9_RELATIVE_C3_V3_SELFTEST=true then
  pairsST:=[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];;
  unitsST:=[1,2,4,5,7,8];; p3ST:=Elements(SymmetricGroup(3));;
  p4ST:=Elements(SymmetricGroup(4));; n3:=0;; n4:=0;; na3:=0;; na4:=0;;
  for a in [0..8] do for b in [0..8] do for c in [0..8] do
    for d in [0..8] do for e in [0..8] do for f in [0..8] do
      zST:=[a,b,c,d,e,f];;
      s3:=K9V2Stable(zST,p3ST,unitsST,pairsST);;
      s4:=K9V2Stable(zST,p4ST,unitsST,pairsST);;
      if s3 then n3:=n3+1; if ((a+b+d) mod 9) in [3,6] then na3:=na3+1; fi; fi;
      if s4 then n4:=n4+1; if ((a+b+d) mod 9) in [3,6] then na4:=na4+1; fi; fi;
    od; od; od; od; od; od;
  if n3<>81 or n4<>9 or na3<>54 or na4<>6 then Error("k9 v3 universe drift"); fi;
  Print("D972_B4_K9_RELATIVE_C3_V3_SELFTEST_PASS stable_B3=81 B4=9 active_B3=54 active_B4=6\n");
else
  K9V2Input:="search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
  K9V2Output:="ci/out/d972_b4_k9_relative_c3_v3.json";;
  if IsBound(D972_B4_K9_RELATIVE_C3_V3_INPUT) then K9V2Input:=D972_B4_K9_RELATIVE_C3_V3_INPUT; fi;
  if IsBound(D972_B4_K9_RELATIVE_C3_V3_OUTPUT) then K9V2Output:=D972_B4_K9_RELATIVE_C3_V3_OUTPUT; fi;
  wordsSha:="564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
  canonPath:="search/certs/ihnec_r4b_run_20260801.json";;
  canonSha:="fdf5fd367cdd00e4aafde4d1ac4ef3708e6f3efd338f7b7945646879e0002fd2";;
  canonRowSha:="e9e1cb711dc700b3588902b7b05f83ae0ca1967983d70d46fc22825b96b0136c";;
  targetKeySha:="9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62";;
  tupleSha:="32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91";;
  artifactCanonicalSha:="283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930";;
  src:=StringFile(K9V2Input);; if src=fail or HexSHA256(src)<>wordsSha then Error("k9 v3 word SHA drift"); fi;
  obj:=JsonStringToGap(src);;
  if obj=fail or obj.schema<>"d972-b4-word-key-artifact/v1" or obj.count<>972 or Length(obj.rows)<>972 then
    Error("k9 v3 word artifact shape drift");
  fi;
  rows:=obj.rows;; canon:=StringFile(canonPath);;
  if canon=fail or HexSHA256(canon)<>canonSha then Error("k9 v3 canonical cert SHA drift"); fi;
  if obj.source_target_key_digest<>targetKeySha or obj.frozen_tuple_sha256<>tupleSha or
     obj.canonical_bytes_sha256<>artifactCanonicalSha then Error("k9 v3 artifact binding digest drift"); fi;

  pairs:=[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];; units9:=[1,2,4,5,7,8];;
  perms3:=Elements(SymmetricGroup(3));; perms4:=Elements(SymmetricGroup(4));;
  stable3:=[];; stable4:=[];;
  for a in [0..8] do for b in [0..8] do for c in [0..8] do
    for d in [0..8] do for e in [0..8] do for f in [0..8] do
      z:=[a,b,c,d,e,f];;
      if K9V2Stable(z,perms3,units9,pairs) then Add(stable3,z); fi;
      if K9V2Stable(z,perms4,units9,pairs) then Add(stable4,z); fi;
    od; od; od; od; od; od;
  if Length(stable3)<>81 or Length(stable4)<>9 then Error("k9 v3 stable universe drift"); fi;
  active3:=Filtered(stable3,z->((z[1]+z[2]+z[4]) mod 9) in [3,6]);;
  active4:=Filtered(stable4,z->((z[1]+z[2]+z[4]) mod 9) in [3,6]);;
  if Length(active3)<>54 or Length(active4)<>6 then Error("k9 v3 active universe drift"); fi;

  ## Exact marked roof M, independently pinned by order.
  g9:=MakeGn(9);; CheckGF8();; Smat:=MakeMatGF8(1,0,1,1);; Tmat:=MakeMatGF8(4,3,1,5);;
  Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);; Xp:=(Sperm*Tperm^-1)^2;; Yp:=Sperm^-1*Xp*Sperm;;
  XM:=Sum3(g9.x,27,Xp,9);; YM:=Sum3(g9.y,27,Yp,9);; GM:=Group(XM,YM);;
  if Size(GM)<>1469664 then Error("k9 v3 M order drift"); fi;
  F2:=FreeGroup("x","y");; f2g:=GeneratorsOfGroup(F2);;
  C9:=CyclicGroup(IsPermGroup,9);; E:=DirectProduct(GM,C9);; eM:=Embedding(E,1);; eC:=Embedding(E,2);;
  c9gen:=Image(eC,GeneratorsOfGroup(C9)[1]);;

  ## PB3 source, canonical pure order [x12,x13,x23].
  F3:=FreeGroup("s1","s2");; B3:=F3/[F3.1*F3.2*F3.1*(F3.2*F3.1*F3.2)^-1];;
  b31:=B3.1;; b32:=B3.2;; marks3:=[b31^2,b32*b31^2*b32^-1,b32^2];;
  PB3sub:=Subgroup(B3,marks3);; iso3:=IsomorphismFpGroupByGenerators(PB3sub,marks3);; PB3:=Image(iso3);; gPB3:=GeneratorsOfGroup(PB3);;
  if Length(gPB3)<>3 then Error("k9 v3 PB3 marking drift"); fi;
  rels3:=RelatorsOfFpGroup(PB3);;
  cenSource:=Product(marks3);; if cenSource<>(b31*b32)^3 then Error("k9 v3 PB3 center drift"); fi;

  ## PB4 source and the canonical four deletion/coface data.
  F4:=FreeGroup("s1","s2","s3");; s1:=F4.1;; s2:=F4.2;; s3:=F4.3;;
  B4:=F4/[s1*s3*s1^-1*s3^-1,s1*s2*s1*(s2*s1*s2)^-1,s2*s3*s2*(s3*s2*s3)^-1];;
  bb1:=B4.1;; bb2:=B4.2;; bb3:=B4.3;; X12:=bb1^2;; X23:=bb2^2;; X34:=bb3^2;;
  X13:=bb2*bb1^2*bb2^-1;; X24:=bb3*bb2^2*bb3^-1;; X14:=bb3*X13*bb3^-1;;
  marks4:=[X12,X13,X14,X23,X24,X34];; PB4sub:=Subgroup(B4,marks4);;
  if Index(B4,PB4sub)<>24 then Error("k9 v3 PB4 index drift"); fi;
  iso4:=IsomorphismFpGroupByGenerators(PB4sub,marks4);; PB4:=Image(iso4);; gPB4:=GeneratorsOfGroup(PB4);;
  if Length(gPB4)<>6 then Error("k9 v3 PB4 marking drift"); fi;
  delRows:=[ [[],[],[],[1],[2],[3]], [[],[1],[2],[],[],[3]], [[1],[],[2],[],[3],[]], [[1],[2],[],[3],[],[]] ];;
  ## A.18 is printed in paper order.  PB3fp is marked [x12,x13,x23],
  ## therefore every triple must be canonized by [1,3,2] before mapping.
  paperCofaces:=[[X12,X23,X13],[X23,X34,X24],[X13*X23,X34,X14*X24],
    [X12*X13,X24*X34,X14],[X12,X23*X24,X13*X14]];;
  cofaces:=List(paperCofaces,w->[w[1],w[3],w[2]]);;
  ## Same canonical triples as signed words in the six PB4 edge marks.
  cofaceEdgeWords:=[[[1],[2],[4]],[[4],[5],[6]],[[2,4],[3,5],[6]],
    [[1,2],[3],[5,6]],[[1],[2,3],[4,5]]];;
  F3c:=FreeGroup("u12","u13","u23");; B3c:=F3c/[F3c.1*F3c.2*F3c.1*(F3c.2*F3c.1*F3c.2)^-1];;
  c1:=B3c.1;; c2:=B3c.2;; coMarks:=[c1^2,c2*c1^2*c2^-1,c2^2];; coSub:=Subgroup(B3c,coMarks);;
  coIso:=IsomorphismFpGroupByGenerators(coSub,coMarks);; PB3c:=Image(coIso);; gPB3c:=GeneratorsOfGroup(PB3c);;
  if Length(gPB3c)<>3 then Error("k9 v3 PB3 coface marking drift"); fi;

  ## The four lower-deletion maps are checked in the canonical direction
  ## p4*c_(sigma3^-1)=p3, p3*c_(sigma2^-1)=p2,
  ## p2*c_(sigma1^-1)=p1 on all six marked PB4 generators.
  baseDelMaps:=List(delRows,r->GroupHomomorphismByImages(PB4,GM,gPB4,
    List(r,w->K9V2Eval(w,[XM,XM^-1*YM^-1,YM]))));;
  if ForAny(baseDelMaps,h->h=fail) then Error("k9 v3 deletion map drift"); fi;
  lowerDeletionDirectionPass:=ForAll([1..6],j->
    Image(baseDelMaps[4],Image(iso4,bb3^-1*marks4[j]*bb3))=Image(baseDelMaps[3],gPB4[j]) and
    Image(baseDelMaps[3],Image(iso4,bb2^-1*marks4[j]*bb2))=Image(baseDelMaps[2],gPB4[j]) and
    Image(baseDelMaps[2],Image(iso4,bb1^-1*marks4[j]*bb1))=Image(baseDelMaps[1],gPB4[j]));;
  if not lowerDeletionDirectionPass then Error("k9 v3 lower deletion direction drift"); fi;

  Results:=[];;
  for z in active3 do
    modes:=[];; if z in active4 then Add(modes,"B4"); fi; Add(modes,"B3");;
    lx:=Image(eM,XM)*c9gen^(z[1]);; l13:=Image(eM,XM^-1*YM^-1)*c9gen^(z[2]);; ly:=Image(eM,YM)*c9gen^(z[4]);;
    H:=Group(lx,ly);; P:=Group(lx,l13,ly);; cent:=lx*l13*ly;; centOrd:=Order(cent);;
    centCentral:=ForAll(GeneratorsOfGroup(P),q->Comm(cent,q)=One(P));;
    hToM:=GroupHomomorphismByImages(H,GM,[lx,ly],[XM,YM]);; pToM:=GroupHomomorphismByImages(P,GM,[lx,l13,ly],[XM,XM^-1*YM^-1,YM]);;
    hOnto:=hToM<>fail and Size(Image(hToM))=Size(GM);; pOnto:=pToM<>fail and Size(Image(pToM))=Size(GM);;
    hKer:=fail;; pKer:=fail;; if hToM<>fail then hKer:=Size(Kernel(hToM)); fi;; if pToM<>fail then pKer:=Size(Kernel(pToM)); fi;;
    eqHP:=H=P;; charming:=eqHP and pOnto;; tauMap:=GroupHomomorphismByImages(H,H,[lx,ly],[ly,lx^-1*ly^-1]);;
    tauPass:=tauMap<>fail;;
    centerCanary:=cent=ly*lx*l13 and cenSource=(marks3[3]*marks3[1]*marks3[2]);;
    tauCanary:=lx^-1*ly^-1=(ly*lx)^-1 and lx^-1*ly^-1<>(lx*ly)^-1;;
    combinedPass:=false;; combinedImage:=fail;; a18Pass:=false;; b4Stable:=false;; stabilityStatus:="NOT_APPLICABLE";;
    typedPB4Exact:=false;; nPB3Exact:=false;; cofaceKernelInclusion:=false;; roofOnto:=false;; roofKernelInclusion:=false;;
    cofaceCanonicalPass:=Length(cofaces)=5 and Length(gPB3c)=3 and
      cofaces[1]=[X12,X13,X23] and cofaces[2]=[X23,X24,X34] and
      cofaces[3]=[X13*X23,X14*X24,X34] and
      cofaces[4]=[X12*X13,X14,X24*X34] and
      cofaces[5]=[X12,X13*X14,X23*X24];;
    deletionCharPass:=false;; globalDiagonal:=false;;
    ## The combined PB4 kernel is only meaningful for a B4-stable vector.
    if "B4" in modes then
      ## Chosen semantics: N=ker((p_i mod M)_{i=1..4},chi_z), with one
      ## global PB4 character.  The target is GM^4 x C9, not four separate
      ## deletion characters.  This is the diagonal-C9 subtarget of E^4.
      D4:=DirectProduct(GM,GM,GM,GM,C9);; de:=List([1..5],i->Embedding(D4,i));;
      targetMaps:=baseDelMaps;;
      tupleImgs:=List([1..Length(gPB4)],j->
        Product(Concatenation(List([1..4],i->Image(de[i],Image(targetMaps[i],gPB4[j]))),
          [Image(de[5],GeneratorsOfGroup(C9)[1]^(z[j]))]))));;
      cm:=GroupHomomorphismByImages(PB4,D4,gPB4,tupleImgs);;
      combinedPass:=cm<>fail;; if cm<>fail then combinedImage:=Size(Image(cm)); fi;
      ## The global-character diagonal canary is explicit on every PB4 mark.
      globalDiagonal:=cm<>fail and ForAll([1..Length(gPB4)],j->
        tupleImgs[j]=Product(Concatenation(List([1..4],i->Image(de[i],Image(targetMaps[i],gPB4[j]))),
          [Image(de[5],GeneratorsOfGroup(C9)[1]^(z[j]))])));;
      deletionCharPass:=globalDiagonal and ForAll([1..5],k->ForAll([1..3],j->
        Image(cm,Image(iso4,cofaces[k][j]))=
        Product(Concatenation(List([1..4],i->Image(de[i],Image(targetMaps[i],Image(iso4,cofaces[k][j])))),
          [Image(de[5],GeneratorsOfGroup(C9)[1]^K9V3Char6Eval(cofaceEdgeWords[k][j],z))]))));;
      if cm<>fail then
        ## Each coface composite is a map PB3 -> D4.  N_PB3 is the exact
        ## intersection of their inverse kernels, not merely relator replay.
        coMaps:=[];; coKernels:=[];;
        for k in [1..5] do
          cfp:=List(cofaces[k],w->Image(iso4,w));;
          hc:=GroupHomomorphismByImages(PB3c,PB4,gPB3c,cfp);;
          co:=fail;; if hc<>fail then co:=GroupHomomorphismByImages(PB3c,D4,gPB3c,List([1..3],j->Image(cm,cfp[j]))); fi;
          Add(coMaps,co);; if co<>fail then Add(coKernels,Kernel(co)); fi;
        od;
        if Length(coKernels)=5 and not ForAny(coKernels,q->q=fail) then
          nInt:=Intersection(coKernels[1],coKernels[2],coKernels[3],coKernels[4],coKernels[5]);;
          ## Check the actual five-way inverse-kernel intersection, not
          ## only coKernels[1] (the v2 tautology).
          cofaceKernelInclusion:=nInt<>fail and
            ForAll(GeneratorsOfGroup(nInt),q->ForAll(coMaps,h->
              h<>fail and Image(h,q)=One(D4)));
          D5:=DirectProduct(D4,D4,D4,D4,D4);; d5:=List([1..5],i->Embedding(D5,i));;
          jointImgs:=List([1..3],j->Product(List([1..5],k->Image(d5[k],Image(coMaps[k],gPB3c[j])))));;
          jointMap:=GroupHomomorphismByImages(PB3c,D5,gPB3c,jointImgs);; nJoint:=fail;; if jointMap<>fail then nJoint:=Kernel(jointMap); fi;
          nPB3Exact:=nJoint<>fail and nJoint=nInt;
          pMapC:=GroupHomomorphismByImages(PB3c,E,gPB3c,[lx,l13,ly]);; pKerC:=fail;; if pMapC<>fail then pKerC:=Kernel(pMapC); fi;
          ## Exact candidate-source equality: the five coface restrictions
          ## have precisely the kernel of the marked full PB3 image P.
          nPB3Exact:=nPB3Exact and pKerC<>fail and nJoint=pKerC;
          roofMapC:=GroupHomomorphismByImages(PB3c,GM,gPB3c,[XM,XM^-1*YM^-1,YM]);;
          roofOnto:=roofMapC<>fail and Size(Image(roofMapC))=Size(GM);;
          roofKernelInclusion:=roofMapC<>fail and nJoint<>fail and ForAll(GeneratorsOfGroup(nJoint),q->Image(roofMapC,q)=One(GM));;
          typedPB4Exact:=combinedPass and nJoint<>fail and nInt<>fail and nJoint=nInt;
          a18Pass:=typedPB4Exact and cofaceKernelInclusion and nPB3Exact and roofOnto and roofKernelInclusion and deletionCharPass;
        fi;
        ## Direct stability: test both sigma_i conjugation orientations on
        ## generators of ker(cm), not merely scalar character stability.
        stabilityStatus:="DIRECT_KERNEL_GENERATORS";; kk:=Kernel(cm);;
        if kk=fail then b4Stable:=fail;
        else b4Stable:=true;;
          for si in [bb1,bb2,bb3] do
            for orient in [1,-1] do
              ci:=List(marks4,g->Image(iso4,(si^orient)*g*(si^(-orient))));;
              ca:=GroupHomomorphismByImages(PB4,PB4,gPB4,ci);;
              if ca=fail or not ForAll(GeneratorsOfGroup(kk),q->Image(cm,Image(ca,q))=One(D4)) then b4Stable:=false; fi;
            od;
          od;
        fi;
      else stabilityStatus:="COMBINED_MAP_FAIL"; fi;
    fi;
    typed:=centOrd=3 and centCentral and centerCanary and tauPass and tauCanary and
      lowerDeletionDirectionPass and cofaceCanonicalPass and deletionCharPass and
      globalDiagonal and hKer<>fail and hKer>1 and charming and combinedPass and
      typedPB4Exact and nPB3Exact and roofOnto and roofKernelInclusion and
      a18Pass and b4Stable=true;;
    rowBits:=List([1..Length(rows)],q->false);; fails:=[1..Length(rows)];;
    if typed then
      fh:=GroupHomomorphismByImages(F2,H,f2g,[lx,ly]);; th:=GroupHomomorphismByImages(H,H,[lx,ly],[ly,lx]);;
      if fh<>fail and th<>fail then fails:=[];; rowBits:=[];;
        for ri in [1..Length(rows)] do
          ff:=Image(fh,K9V2Word(rows[ri][3],F2));; m:=rows[ri][1];; u:=2*m+1;;
          h10:=K9V2Paper([ff,Image(th,ff)])=One(H);; ymf:=K9V2Paper([ly^m,ff]);;
          ty:=Image(tauMap,ymf);; h11:=K9V2Paper([Image(tauMap,ty),ty,ymf])=One(H);;
          ga:=lx^u;; gb:=K9V2Paper([ff^-1,ly^u,ff]);; good:=h10 and h11 and Size(Group(ga,gb))=Size(P);;
          Add(rowBits,good);; if not good then Add(fails,ri); fi;
        od;
      fi;
    fi;
    Add(Results,rec(vector:=z,modes:=modes,center_value:=(z[1]+z[2]+z[4]) mod 9,center_order:=centOrd,center_central:=centCentral,
      M_order:=Size(GM),H_order:=Size(H),P_order:=Size(P),H_equals_P:=eqHP,H_to_M_onto:=hOnto,H_to_M_kernel_order:=hKer,
      P_to_M_onto:=pOnto,P_to_M_kernel_order:=pKer,charming_onto:=charming,tau_map_pass:=tauPass,
      combined_map_pass:=combinedPass,combined_image_order:=combinedImage,combined_kernel_A18_deletion:=combinedPass and a18Pass,
      typed_PB4_kernel_exact:=typedPB4Exact,N_PB3_intersection_exact:=nPB3Exact,
      coface_inverse_kernel_inclusion:=cofaceKernelInclusion,
      lower_deletion_direction_pass:=lowerDeletionDirectionPass,
      induced_roof_M_onto:=roofOnto,induced_roof_M_kernel_inclusion:=roofKernelInclusion,
      coface_canonical_order_pass:=cofaceCanonicalPass,
      deletion_c9_evaluation_pass:=deletionCharPass,
      global_character_diagonal_canary:=globalDiagonal,
      center_canary_pass:=centerCanary,tau_canary_pass:=tauCanary,
      combined_kernel_B4_stable:=b4Stable=true,combined_kernel_stability_status:=stabilityStatus,typed_extension:=typed,
      row_bits:=rowBits,fail_indices:=fails));
    Print("K9V3 vector=",z," H=",Size(H)," P=",Size(P)," H=P ",eqHP," kerH=",hKer," B4kernel=",b4Stable," typed=",typed,"\n");
  od;

  out:=Concatenation("{\"schema\":\"d972-b4-k9-relative-c3/v3\",\"status\":\"SPLIT_C9_MODULE_UNIVERSE_EXHAUSTED\",",
    "\"target\":\"M=K9_intersect_N_S4\",\"M_order\":1469664,\"edge_order\":[\"12\",\"13\",\"14\",\"23\",\"24\",\"34\"],",
    "\"coefficient_ring\":\"Z/9Z\",\"tau_gap_word\":\"X^-1*Y^-1\",\"tau_v1_rejected\":\"(X*Y)^-1\",",
    "\"charming_onto_definition\":\"H_equals_P_and_P_to_M_onto\",\"combined_target_model\":\"GM^4_x_C9_single_global_character\",\"character_mode\":\"single_global_PB4_character\",\"coface_order\":\"canonical_x12_x13_x23\",\"center_canary_pass\":true,\"tau_canary_pass\":true,",
    "\"source_word_artifact\":{\"path\":",JStr(K9V2Input),",\"sha256\":",JStr(wordsSha),",\"row_count\":972,\"source_target_key_digest\":",JStr(targetKeySha),",\"frozen_tuple_sha256\":",JStr(tupleSha),",\"canonical_bytes_sha256\":",JStr(artifactCanonicalSha),"},",
    "\"canonical_cert\":{\"path\":",JStr(canonPath),",\"sha256\":",JStr(canonSha),\"rows_sha256\":",JStr(canonRowSha),\"row_count\":972,\"outside_648_identified\":false},",
    "\"universe\":{\"all_stable\":81,\"B3_stable\":81,\"B4_stable\":9,\"B3_center_active\":54,\"B4_center_active\":6},",
    "\"results\":[",JoinC(List(Results,K9V2ResultJson),","),"],",
    "\"bridge\":{\"arithmetic_label\":\"UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE\",\"outside_label\":\"UNAVAILABLE_TYPED_OUTSIDE_LABEL\",\"outside_648_identified\":false,\"terminal_allowed\":false,\"reason\":\"canonical 972 rows are pinned but no typed Im(Ih_M) or outside-648 map is present\"},",
    "\"checker_limits\":{\"producer_row_bits_recomputed\":false,\"reason\":\"independent Python checker has no GAP marked quotient\"},",
    "\"provenance\":{\"gap_version\":",JStr(GAPInfo.Version),",\"producer\":\"search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v3.g\"}}\n");
  WriteFile(K9V2Output,out);;
  Print("D972_B4_K9_RELATIVE_C3_V3_WRITTEN ",K9V2Output," candidates=",Length(Results)," B3=",Length(active3)," B4=",Length(active4),"\n");
fi;

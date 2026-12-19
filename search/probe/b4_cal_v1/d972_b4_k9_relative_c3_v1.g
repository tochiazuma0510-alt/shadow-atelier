#############################################################################
## D972 k=9 relative 3-primary hunt, v1
##
## Purpose: exhaust the preregistered split abelian C9-module layer directly
## below M=K^(9) intersect N_S4.  This is not a generic NormalSubgroups or
## IsomorphismGroups search.
##
## Universe (fixed before execution):
##   PB4^ab = Z^6 with edge order
##     (12,13,14,23,24,34).
##   z in (Z/9)^6 defines chi_z on the six pure PB4 edge generators.
##   A B3-normal (respectively B4-normal) kernel is retained exactly when
##   every strand permutation sends z to u*z for some u in (Z/9)^*.  The
##   scalar is allowed because Aut(C9) acts on the kernel module.
##   Only center-active vectors z12+z13+z23 = 3 or 6 are retained; these
##   are exactly the cases where the PB3 center has order 3 in the C9 layer.
##
## The combined finite quotient is the graph of (PB3 -> M, chi_z) inside
## M x C9, with canonical pure marking [X, X^-1*Y^-1, Y].  A roof f-word
## is tested in the derived F2 image of this quotient.  If the projection of
## that derived image to M is bijective, the tested lift is the unique
## charming lift in this split C9 layer; a failed hexagon is then a finite
## non-lift candidate.  No arithmetic/outside label is inferred here.
##
## This lane is deliberately narrower than all H^2(B3/M,V): nonsplit and
## higher-dimensional modules remain out of scope and are reported as such.
## It is nevertheless an exhaustive finite certificate for the stated
## split C9 module universe.
##
## No local run is authorized for this file.  GHA command is in the reply.
#############################################################################

if not IsBound(GetEnv) then GetEnv:=name->fail; fi;;
if LoadPackage("json")<>true then Error("k9 relative c3: json package unavailable"); fi;;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

K9RJson:=function(x)
  local p,i;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then
    p:=List([1..Length(x)],i->K9RJson(x[i]));;
    return Concatenation("[",JoinC(p,","),"]");
  fi;
  Error("k9 relative c3: JSON type drift");
end;;

K9RWord:=function(w,F2)
  local out,x,g;
  out:=One(F2);;
  for x in w do
    if x=0 or AbsInt(x)>2 then Error("k9 relative c3: F2 word alphabet drift"); fi;
    g:=GeneratorsOfGroup(F2)[AbsInt(x)];;
    if x>0 then out:=out*g; else out:=out*g^-1; fi;
  od;
  return out;
end;;

K9RVecPerm:=function(z,p,pairs)
  return List(pairs,ab->z[Position(pairs,SortedList([ab[1]^p,ab[2]^p]))]);
end;;

K9RStable:=function(z,perms,units,pairs)
  local p,zp,u;
  for p in perms do
    zp:=K9RVecPerm(z,p,pairs);;
    if not ForAny(units,u->zp=List(z,v->(u*v) mod 9)) then return false; fi;
  od;
  return true;
end;;

K9RStableModes:=function(z,perms3,perms4,units,pairs)
  local modes;
  modes:=[];;
  if K9RStable(z,perms3,units,pairs) then Add(modes,"B3"); fi;
  if K9RStable(z,perms4,units,pairs) then Add(modes,"B4"); fi;
  return modes;
end;;

K9RVecJson:=function(rows)
  return K9RJson(List(rows,z->z));
end;;

K9RResultJson:=function(r)
  return Concatenation(
    "{\"vector\":",K9RJson(r.vector),
    ",\"modes\":",K9RJson(r.modes),
    ",\"center_value\":",String(r.center_value),
    ",\"center_order\":",String(r.center_order),
    ",\"center_central\":",K9RJson(r.center_central),
    ",\"M_order\":",String(r.M_order),
    ",\"F2_lift_order\":",String(r.F2_lift_order),
    ",\"projection_onto\":",K9RJson(r.projection_onto),
    ",\"projection_kernel_order\":",K9RJson(r.projection_kernel_order),
    ",\"unique_derived_lift\":",K9RJson(r.unique_derived_lift),
    ",\"typed_extension\":",K9RJson(r.typed_extension),
    ",\"hex10_pass\":",String(r.hex10_pass),
    ",\"hex11_pass\":",String(r.hex11_pass),
    ",\"generation_pass\":",String(r.generation_pass),
    ",\"row_bits\":",K9RJson(r.row_bits),
    ",\"fail_indices\":",K9RJson(r.fail_indices),"}");
end;;

if IsBound(D972_B4_K9_RELATIVE_C3_SELFTEST) and
   D972_B4_K9_RELATIVE_C3_SELFTEST=true then
  pairsST:=[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];;
  unitsST:=[1,2,4,5,7,8];;
  perms3ST:=Elements(SymmetricGroup(3));;
  perms4ST:=Elements(SymmetricGroup(4));;
  allST:=[];; b3ST:=[];; b4ST:=[];;
  for a in [0..8] do for b in [0..8] do for c in [0..8] do
    for d in [0..8] do for e in [0..8] do for f in [0..8] do
      zST:=[a,b,c,d,e,f];;
      modesST:=K9RStableModes(zST,perms3ST,perms4ST,unitsST,pairsST);;
      if Length(modesST)>0 then Add(allST,zST); fi;
      if "B3" in modesST then Add(b3ST,zST); fi;
      if "B4" in modesST then Add(b4ST,zST); fi;
    od; od; od; od; od; od;
  od;
  b3ActiveST:=Filtered(b3ST,z->((z[1]+z[2]+z[4]) mod 9) in [3,6]);;
  b4ActiveST:=Filtered(b4ST,z->((z[1]+z[2]+z[4]) mod 9) in [3,6]);;
  if Length(allST)<>81 or Length(b3ST)<>81 or Length(b4ST)<>9 or
     Length(b3ActiveST)<>54 or Length(b4ActiveST)<>6 then
    Error("k9 relative c3 selftest: stable-universe count drift");
  fi;
  Print("D972_B4_K9_RELATIVE_C3_V1_SELFTEST_PASS stable_all=81 B3=81 B4=9 active_B3=54 active_B4=6\n");
else
  K9RInput:="search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
  K9ROutput:="ci/out/d972_b4_k9_relative_c3_v1.json";;
  if IsBound(D972_B4_K9_RELATIVE_C3_INPUT) then K9RInput:=D972_B4_K9_RELATIVE_C3_INPUT; fi;;
  if IsBound(D972_B4_K9_RELATIVE_C3_OUTPUT) then K9ROutput:=D972_B4_K9_RELATIVE_C3_OUTPUT; fi;;
  K9RWordsSha:="564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
  K9RSource:=StringFile(K9RInput);;
  if K9RSource=fail or HexSHA256(K9RSource)<>K9RWordsSha then
    Error("k9 relative c3: word artifact SHA drift");
  fi;
  K9RObj:=JsonStringToGap(K9RSource);;
  if K9RObj=fail or K9RObj.schema<>"d972-b4-word-key-artifact/v1" or
     K9RObj.count<>972 or Length(K9RObj.rows)<>972 then
    Error("k9 relative c3: word artifact shape drift");
  fi;
  K9RRows:=K9RObj.rows;;

  pairs:=[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];;
  units9:=[1,2,4,5,7,8];;
  perms3:=Elements(SymmetricGroup(3));;
  perms4:=Elements(SymmetricGroup(4));;
  allStable:=[];; b3Stable:=[];; b4Stable:=[];;
  for a in [0..8] do for b in [0..8] do for c in [0..8] do
    for d in [0..8] do for e in [0..8] do for f in [0..8] do
      z:=[a,b,c,d,e,f];;
      modes:=K9RStableModes(z,perms3,perms4,units9,pairs);;
      if Length(modes)>0 then Add(allStable,rec(z:=z,modes:=modes)); fi;
      if "B3" in modes then Add(b3Stable,z); fi;
      if "B4" in modes then Add(b4Stable,z); fi;
    od; od; od; od; od; od;
  od;
  if Length(allStable)<>81 or Length(b3Stable)<>81 or Length(b4Stable)<>9 then
    Error("k9 relative c3: stable-universe count drift");
  fi;
  b3Active:=Filtered(b3Stable,z->((z[1]+z[2]+z[4]) mod 9) in [3,6]);;
  b4Active:=Filtered(b4Stable,z->((z[1]+z[2]+z[4]) mod 9) in [3,6]);;
  if Length(b3Active)<>54 or Length(b4Active)<>6 then
    Error("k9 relative c3: active-universe count drift");
  fi;

  ## Correct M construction, independently pinned by the Phase-A order.
  g9:=MakeGn(9);; CheckGF8();;
  Smat:=MakeMatGF8(1,0,1,1);; Tmat:=MakeMatGF8(4,3,1,5);;
  Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);;
  Xp:=(Sperm*Tperm^-1)^2;; Yp:=Sperm^-1*Xp*Sperm;;
  XM:=Sum3(g9.x,27,Xp,9);; YM:=Sum3(g9.y,27,Yp,9);;
  GM:=Group(XM,YM);; if Size(GM)<>1469664 then Error("k9 relative c3: M order drift"); fi;
  F2:=FreeGroup("x","y");; f2g:=GeneratorsOfGroup(F2);;
  hM:=GroupHomomorphismByImages(F2,GM,f2g,[XM,YM]);;
  if hM=fail then Error("k9 relative c3: M marking map failed"); fi;
  C9:=CyclicGroup(IsPermGroup,9);; D:=DirectProduct(GM,C9);;
  eM:=Embedding(D,1);; eC:=Embedding(D,2);; c9gen:=Image(eC,GeneratorsOfGroup(C9)[1]);;

  Results:=[];;
  for z in b3Active do
    modes:=K9RStableModes(z,perms3,perms4,units9,pairs);;
    ## x12,x13,x23 are positions 1,2,4 in the edge order.
    lx:=Image(eM,XM)*c9gen^(z[1]);;
    l13:=Image(eM,XM^-1*YM^-1)*c9gen^(z[2]);;
    ly:=Image(eM,YM)*c9gen^(z[4]);;
    H:=Group(lx,ly);; P:=Group(lx,l13,ly);;
    cent:=lx*l13*ly;; centOrd:=Order(cent);;
    centCentral:=ForAll(GeneratorsOfGroup(P),q->Comm(cent,q)=One(P));;
    hOrder:=Size(H);;
    proj:=GroupHomomorphismByImages(H,GM,[lx,ly],[XM,YM]);;
    projOk:=proj<>fail and Size(Image(proj))=Size(GM);;
    kerOrd:=fail;; if projOk then kerOrd:=Size(Kernel(proj)); fi;
    uniqueDerived:=projOk and kerOrd=1 and hOrder=Size(GM);
    th:=GroupHomomorphismByImages(H,H,[lx,ly],[ly,lx]);;
    tauZ:=(lx*ly)^-1;;
    ta:=GroupHomomorphismByImages(H,H,[lx,ly],[ly,tauZ]);;
    typed:=centOrd=3 and centCentral and projOk and uniqueDerived and
           th<>fail and ta<>fail;
    rowBits:=[];; failIdx:=[];; h10c:=0;; h11c:=0;; genC:=0;;
    if typed then
      fh:=GroupHomomorphismByImages(F2,H,f2g,[lx,ly]);;
      for ri in [1..Length(K9RRows)] do
        rw:=K9RWord(K9RRows[ri][3],F2);; ff:=Image(fh,rw);;
        m:=K9RRows[ri][1];; u:=2*m+1;;
        h10:=(AbstractProd([ff,Image(th,ff)])=One(H));;
        ymf:=AbstractProd([ly^m,ff]);; ty:=Image(ta,ymf);; t2:=Image(ta,ty);;
        h11:=(AbstractProd([t2,ty,ymf])=One(H));;
        ga:=lx^u;; gb:=AbstractProd([ff^-1,ly^u,ff]);;
        genOk:=Size(Group(ga,gb))=hOrder;;
        if h10 then h10c:=h10c+1; fi;; if h11 then h11c:=h11c+1; fi;; if genOk then genC:=genC+1; fi;;
        bit:=h10 and h11 and genOk;; Add(rowBits,bit);
        if not bit then Add(failIdx,ri); fi;
      od;
    else
      rowBits:=List([1..Length(K9RRows)],q->false);;
    fi;
    Add(Results,rec(vector:=z,modes:=modes,center_value:=(z[1]+z[2]+z[4]) mod 9,
      center_order:=centOrd,center_central:=centCentral,M_order:=Size(GM),
      F2_lift_order:=hOrder,projection_onto:=projOk,projection_kernel_order:=kerOrd,
      unique_derived_lift:=uniqueDerived,typed_extension:=typed,
      hex10_pass:=h10c,hex11_pass:=h11c,generation_pass:=genC,
      row_bits:=rowBits,fail_indices:=failIdx));
    Print("K9R vector=",z," modes=",modes," center=",centOrd,
      " typed=",typed," fails=",Length(failIdx),"\n");
  od;
  resultJson:=Concatenation(
    "{\"schema\":\"d972-b4-k9-relative-c3/v1\",",
    "\"status\":\"SPLIT_C9_MODULE_UNIVERSE_EXHAUSTED\",",
    "\"target\":\"M=K9_intersect_N_S4\",\"M_order\":1469664,",
    "\"source_word_artifact\":{\"path\":",JStr(K9RInput),",\"sha256\":",JStr(K9RWordsSha),",\"row_count\":972},",
    "\"edge_order\":[\"12\",\"13\",\"14\",\"23\",\"24\",\"34\"],",
    "\"coefficient_ring\":\"Z/9Z\",\"module_action\":\"strand permutation up to a unit in (Z/9Z)^*\",",
    "\"universe\":{\"all_stable\":",String(Length(allStable)),
      ",\"B3_stable\":",String(Length(b3Stable)),",\"B4_stable\":",String(Length(b4Stable)),
      ",\"B3_center_active\":",String(Length(b3Active)),",\"B4_center_active\":",String(Length(b4Active)),
      ",\"expected\":{\"all_stable\":81,\"B3_stable\":81,\"B4_stable\":9,\"B3_center_active\":54,\"B4_center_active\":6}},",
    "\"results\":[",JoinC(List(Results,r->K9RResultJson(r)),","),"],",
    "\"bridge\":{\"arithmetic_label\":\"UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE\",",
      "\"outside_label\":\"UNAVAILABLE_TYPED_OUTSIDE_LABEL\",",
      "\"terminal_allowed\":false,\"reason\":\"finite M roof rows and word keys do not define Im(Ih_M)\"},",
    "\"scope_out\":[\"nonsplit H2 classes\",\"higher-dimensional F3 modules\",\"global/cofinal lift\",\"B4 original-GT promotion\"],",
    "\"provenance\":{\"gap_version\":",JStr(GAPInfo.Version),
      ",\"producer\":\"search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v1.g\"}}\n");
  WriteFile(K9ROutput,resultJson);;
  Print("D972_B4_K9_RELATIVE_C3_V1_WRITTEN ",K9ROutput,
    " candidates=",Length(Results)," B3_active=",Length(b3Active)," B4_active=",Length(b4Active),"\n");
fi;

#############################################################################
## d972_b4_cm_npb3_exact_v1.g
##
## Finite adjudicator for the twenty maps h_(i,j)=p_i o phi_j on the
## compact marked quotient Q0=F2/M_F.  This is deliberately an F2/PB3
## centre-killed lane: it never labels Q0 as PB3/M and never asserts B4
## typing.  The output is lossless enough for an independent checker.
##
## Run only through the repository GAP wrapper, for example:
##   .\gap.ps1 search\d972_b4_cm_npb3_exact_v1.g
## Optional output variable: D972_CM_NPB3_OUTPUT.
#############################################################################

Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

CMReduce := function(w)
  local out, z;
  out := [];
  for z in w do
    if z = 0 then Error("CM: zero in signed word"); fi;
    if Length(out) > 0 and Last(out) = -z then
      Remove(out);
    else
      Add(out,z);
    fi;
  od;
  return out;
end;;

CMInv := function(w)
  return Reversed(List(w,z -> -z));
end;;

CMMul := function(a,b)
  return CMReduce(Concatenation(a,b));
end;;

CMSubstituteWord := function(w,a,b)
  local out, z, v;
  out := [];
  for z in w do
    if AbsInt(z) = 1 then v := a; else
      if AbsInt(z) = 2 then v := b;
      else Error("CM: F2 word alphabet drift"); fi;
    fi;
    if z < 0 then v := CMInv(v); fi;
    out := CMMul(out,v);
  od;
  return out;
end;;

CMEvalWord := function(w,a,b)
  local out, z, v;
  out := One(a);
  for z in w do
    if AbsInt(z) = 1 then v := a; else
      if AbsInt(z) = 2 then v := b;
      else Error("CM: F2 word alphabet drift"); fi;
    fi;
    if z < 0 then v := v^-1; fi;
    out := out*v;
  od;
  return out;
end;;

CMSignedWord := function(w)
  local ext, ans, i, g, e, j;
  ext := ExtRepOfObj(w); ans := []; i := 1;
  while i <= Length(ext) do
    g := ext[i]; e := ext[i+1];
    if e > 0 then for j in [1..e] do Add(ans,g); od;
    else for j in [1..-e] do Add(ans,-g); od; fi;
    i := i+2;
  od;
  return ans;
end;;

## PB4 edges are ordered as x12,x13,x14,x23,x24,x34.  After deleting
## strand d, x13 is represented in PB3/[centre] by x12^-1*x23^-1.
CMEdges := [ [1,2], [1,3], [1,4], [2,3], [2,4], [3,4] ];;
CMDeletedEdgeWord := function(edge,d)
  local remain, a, b;
  if d in edge then return []; fi;
  remain := Filtered([1..4],z -> z <> d);
  a := Position(remain,edge[1]);
  b := Position(remain,edge[2]);
  if [a,b] = [1,2] then return [1]; fi;
  if [a,b] = [2,3] then return [2]; fi;
  if [a,b] = [1,3] then return [-1,-2]; fi;
  Error("CM: deletion edge shape drift");
end;;

## A.18 on the F2 source generators x12,x23.  All entries are positive
## PB4-edge words; keeping them as words makes the convention auditable.
CMCofaceNames := [ "123", "234", "12,3,4", "1,23,4", "1,2,34" ];;
CMCofaceWords := [
  [ [1],    [4] ],
  [ [4],    [6] ],
  [ [2,4],  [6] ],
  [ [1,2],  [5,6] ],
  [ [1],    [4,5] ]
];;

CMComposite := function(d,coface,source)
  local out, z, edge, v;
  out := [];
  for z in CMCofaceWords[coface][source] do
    v := CMDeletedEdgeWord(CMEdges[AbsInt(z)],d);
    if z < 0 then v := CMInv(v); fi;
    out := CMMul(out,v);
  od;
  return out;
end;;

CMJsonWord := function(w) return String(w); end;;
CMJsonWords := function(rows) return String(rows); end;;
CMJsonPerm := function(p,n)
  return String(List([1..n],i -> i^p));
end;;
CMJsonBool := function(x) return JB(x); end;;

CMDirectSum := function(p,np,q,nq)
  local vals,i;
  vals := [1..np+nq];
  for i in [1..nq] do vals[np+i] := np+(i^q); od;
  return p*PermList(vals);
end;;

CMBuildQ0 := function()
  local g9, smat, tmat, sp, tp, w, xp, yp, xm, ym, q0, f2, epi,
        iso, qfp, qgens, rels;
  g9 := MakeGn(9);;
  if Size(g9.G) <> 2916 then Error("CM: MakeGn(9) order drift"); fi;
  CheckGF8();
  smat := MakeMatGF8(1,0,1,1);;
  tmat := MakeMatGF8(4,3,1,5);;
  sp := MatToPermGF8(smat);;
  tp := MatToPermGF8(tmat);;
  w := sp*tp^-1;;
  xp := w^2;; yp := sp^-1*xp*sp;;
  if Size(Group(xp,yp)) <> 504 then Error("CM: PSL(2,8) order drift"); fi;
  xm := CMDirectSum(g9.x,27,xp,9);;
  ym := CMDirectSum(g9.y,27,yp,9);;
  q0 := Group(xm,ym);;
  if Size(q0) <> 1469664 then Error("CM: Q0 order drift"); fi;
  f2 := FreeGroup("x12","x23");;
  epi := GroupHomomorphismByImages(f2,q0,[f2.1,f2.2],[xm,ym]);;
  if epi = fail or not IsSurjective(epi) then Error("CM: marked F2 epimorphism failed"); fi;
  iso := IsomorphismFpGroupByGenerators(q0,[xm,ym],"cm");;
  if iso = fail then Error("CM: Q0 fp presentation failed"); fi;
  qfp := Image(iso);;
  qgens := GeneratorsOfGroup(qfp);;
  if Length(qgens) <> 2 or Image(iso,xm) <> qgens[1] or Image(iso,ym) <> qgens[2]
     or Size(qfp) <> 1469664 then Error("CM: Q0 marking/order gate failed"); fi;
  rels := RelatorsOfFpGroup(qfp);;
  return rec(q0:=q0,f2:=f2,epi:=epi,xm:=xm,ym:=ym,fp:=qfp,
    qgens:=qgens,rels:=rels,relwords:=List(rels,CMSignedWord));
end;;

CMRunSelftest := function()
  local expected, got, d, j;
  if CMCofaceNames <> ["123","234","12,3,4","1,23,4","1,2,34"] then
    Error("CM selftest: coface names drift");
  fi;
  if Length(CMCofaceWords) <> 5 then Error("CM selftest: coface count drift"); fi;
  expected := [ [ [1],[2] ], [ [2],[] ],
    [ [-1,-2],[2] ], [ [1],[] ], [ [1],[2] ] ];
  got := List([1..5],j -> [CMComposite(4,j,1),CMComposite(4,j,2)]);
  if got[1] <> expected[1] then Error("CM selftest: h_(4,123) is not identity"); fi;
  if Length(got) <> 5 then Error("CM selftest: composite count drift"); fi;
  for d in [1..4] do for j in [1..5] do
    if Length(CMComposite(d,j,1)) < 0 or Length(CMComposite(d,j,2)) < 0 then
      Error("CM selftest: malformed composite");
    fi;
  od; od;
  Print("D972_CM_NPB3_EXACT_V1_SELFTEST_PASS maps=20 center_quotient=F2\n");
end;;

if IsBound(D972_CM_NPB3_SELFTEST) and D972_CM_NPB3_SELFTEST = true then
  CMRunSelftest();
  QUIT;
fi;

if not IsBound(D972_CM_NPB3_OUTPUT) then
  D972_CM_NPB3_OUTPUT := "ci/out/d972_b4_cm_npb3_exact_v1.json";;
fi;

CM := CMBuildQ0();;
CMRows := [];;
CMAllDescend := true;;
CMFirstFailure := fail;;
CMKernelMaps := [];;
for CMd in [1..4] do
  for CMj in [1..5] do
    CMwx := CMComposite(CMd,CMj,1);;
    CMwy := CMComposite(CMd,CMj,2);;
    CMix := CMEvalWord(CMwx,CM.xm,CM.ym);;
    CMiy := CMEvalWord(CMwy,CM.xm,CM.ym);;
    CMrelRows := [];;
    CMbad := 0;;
    for CMk in [1..Length(CM.rels)] do
      CMimgword := CMSubstituteWord(CM.relwords[CMk],CMwx,CMwy);;
      CMimg := CMEvalWord(CMimgword,CM.xm,CM.ym);;
      CMone := IsOne(CMimg);;
      if not CMone then CMbad := CMbad+1; fi;
      Add(CMrelRows,Concatenation("{\"index\":",String(CMk),
        ",\"relator\":",CMJsonWord(CM.relwords[CMk]),
        ",\"image_word\":",CMJsonWord(CMimgword),
        ",\"image_perm\":",CMJsonPerm(CMimg,36),
        ",\"identity\":",CMJsonBool(CMone),"}"));
      if not CMone and CMFirstFailure=fail then
        CMFirstFailure := rec(deletion:=CMd,coface:=CMj,relator_index:=CMk,
          relator:=CM.relwords[CMk],image_word:=CMimgword,image_perm:=CMimg);
      fi;
    od;
    CMdesc := (CMbad=0);;
    if not CMdesc then CMAllDescend := false; fi;
    if CMdesc then
      CMhom := GroupHomomorphismByImages(CM.q0,CM.q0,[CM.xm,CM.ym],[CMix,CMiy]);
      if CMhom=fail then CMdesc:=false; CMAllDescend:=false; fi;
    else CMhom := fail; fi;
    if CMhom<>fail then Add(CMKernelMaps,Kernel(CMhom)); fi;
    Add(CMRows,Concatenation(
      "{\"deletion\":",String(CMd),",\"coface\":",String(CMj),
      ",\"coface_name\":",JStr(CMCofaceNames[CMj]),
      ",\"source_images\":",CMJsonWords([CMwx,CMwy]),
      ",\"target_images\":[",CMJsonPerm(CMix,36),",",CMJsonPerm(CMiy,36),"],",
      "\"relator_count\":",String(Length(CM.rels)),
      ",\"bad_relators\":",String(CMbad),
      ",\"descends\":",CMJsonBool(CMdesc),
      ",\"relators\":[",JoinC(CMrelRows,","),"]}"));
  od;
od;

CMIntersectionStatus := "NOT_AVAILABLE_NON_DESCENDING";;
CMIntersectionOrder := fail;;
CMIntersectionKernelOrder := fail;;
if CMAllDescend then
  CMInt := CM.q0;;
  for CMk in CMKernelMaps do CMInt := Intersection(CMInt,CMk); od;
  CMIntersectionKernelOrder := Size(CMInt);
  CMIntersectionOrder := Size(CM.q0)/CMIntersectionKernelOrder;
  CMIntersectionStatus := "COMPUTED_IN_Q0";
fi;

CMFailureJson := "null";;
if CMFirstFailure<>fail then
  CMFailureJson := Concatenation("{\"deletion\":",String(CMFirstFailure.deletion),
    ",\"coface\":",String(CMFirstFailure.coface),
    ",\"relator_index\":",String(CMFirstFailure.relator_index),
    ",\"relator\":",CMJsonWord(CMFirstFailure.relator),
    ",\"image_word\":",CMJsonWord(CMFirstFailure.image_word),
    ",\"image_perm\":",CMJsonPerm(CMFirstFailure.image_perm,36),"}");
fi;
CMKernelJson := "null";;
CMQuotientJson := "null";;
if CMIntersectionKernelOrder<>fail then CMKernelJson := String(CMIntersectionKernelOrder); fi;
if CMIntersectionOrder<>fail then CMQuotientJson := String(CMIntersectionOrder); fi;

CMJson := Concatenation(
  "{\"schema\":\"d972-b4-cm-npb3-exact/v1\",",
  "\"status\":\"Q0_F2_CENTER_KILLED_ONLY\",",
  "\"source_group\":\"F2=PB3/<c>\",\"target_group\":\"Q0=F2/M_F\",",
  "\"center_typing\":\"MISSING\",\"pb3_m_claim\":false,",
  "\"q0\":{\"order\":1469664,\"degree\":36,\"generator_names\":[\"XM\",\"YM\"],",
  "\"generator_images\":[",CMJsonPerm(CM.xm,36),",",CMJsonPerm(CM.ym,36),"],",
  "\"relator_count\":",String(Length(CM.rels)),
  ",\"relators\":",CMJsonWords(CM.relwords),"},",
  "\"cofaces\":",CMJsonWords(CMCofaceWords),",
  "\"composite_count\":20,\"all_descend\":",CMJsonBool(CMAllDescend),
  ",\"composites\":[",JoinC(CMRows,","),"],",
  "\"first_failure\":",CMFailureJson,",
  "\"intersection\":{\"status\":",JStr(CMIntersectionStatus),
  ",\"q0_order\":1469664,\"kernel_order\":",CMKernelJson,
  ",\"quotient_order\":",CMQuotientJson,"},",
  "\"scope\":\"No PB3 center/order typing; no B4/NFI claim\"}");
WriteFile(D972_CM_NPB3_OUTPUT,CMJson);;
Print("D972_CM_NPB3_EXACT_V1_WRITTEN ",D972_CM_NPB3_OUTPUT,
  " all_descend=",CMAllDescend,"\n");

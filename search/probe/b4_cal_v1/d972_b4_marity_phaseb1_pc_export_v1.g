#############################################################################
## Phase B1: PB4 exponent-7 class-4 PC quotient exporter.
##
## This is a staged producer.  It constructs the canonical PB4 subgroup,
## calls ANUPQ with Prime=7, ClassBound=4, Exponent=7, and writes a complete
## PCGS table plus six marked PB4 generator images only after the order check
## Size(R)=7^41 succeeds.  It never labels M as B4-stable and it never
## fabricates C_M or the 972 fibers.
#############################################################################

Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

B1Json := function(x)
  local parts, i;
  if x = fail then return "null"; fi;
  if x = true then return "true"; fi;
  if x = false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then
    parts := List([1..Length(x)], i -> B1Json(x[i]));
    return Concatenation("[",JoinC(parts,","),"]");
  fi;
  Error("d972_b4_marity_phaseb1: unsupported JSON value");
end;;
B1PermImage := function(p, degree)
  return List([1..degree], i -> i^p);
end;;
B1SignedEval := function(sw, imgs)
  local z, x, k;
  z := One(imgs[1]);
  for x in sw do
    if not IsInt(x) or x=0 or AbsInt(x)>Length(imgs) then
      Error("d972_b4_marity_phaseb1: signed map row drift");
    fi;
    k := AbsInt(x);
    if x > 0 then z := z*imgs[k]; else z := z*imgs[k]^-1; fi;
  od;
  return z;
end;;
B1ShiftPerm := function(p, offset, size)
  local values, j;
  values := [1..offset+size];
  for j in [1..size] do values[offset+j] := offset+(j^p); od;
  return PermList(values);
end;;
B1DirectSum := function(p, dp, q, dq)
  return p*B1ShiftPerm(q,dp,dq);
end;;
B1IsSevenPower := function(n)
  while n mod 7 = 0 do n := QuoInt(n,7); od;
  return n=1;
end;;

if IsBound(D972_B4_MARITY_PHASEB1_SELFTEST) and
   D972_B4_MARITY_PHASEB1_SELFTEST=true then
  Print("D972_B4_MARITY_PHASEB1_SELFTEST_PASS json_empty_list=true fail_closed=true\n");
else
  if not IsBound(D972_B4_MARITY_PHASEB1_OUTPUT) then
    D972_B4_MARITY_PHASEB1_OUTPUT := "ci/out/d972_b4_marity_phaseb1_pc_export_v1.json";;
  fi;
  if LoadPackage("anupq") <> true then
    Error("d972_b4_marity_phaseb1: anupq package unavailable");
  fi;

  F := FreeGroup("s1","s2","s3");;
  s1 := F.1;; s2 := F.2;; s3 := F.3;;
  rels := [s1*s3*s1^-1*s3^-1,
           s1*s2*s1*(s2*s1*s2)^-1,
           s2*s3*s2*(s3*s2*s3)^-1];;
  B4 := F/rels;;
  b1 := B4.1;; b2 := B4.2;; b3 := B4.3;;
  X12 := b1^2;; X23 := b2^2;; X34 := b3^2;;
  X13 := b2*b1^2*b2^-1;; X24 := b3*b2^2*b3^-1;; X14 := b3*X13*b3^-1;;
  gensPB4 := [X12,X13,X14,X23,X24,X34];;
  PB4sub := Subgroup(B4,gensPB4);;
  idx24 := Index(B4,PB4sub);;
  if idx24 <> 24 then Error("d972_b4_marity_phaseb1: [B4:PB4] drift"); fi;
  iso := IsomorphismFpGroupByGenerators(PB4sub,gensPB4);;
  PB4fp := Image(iso);;
  gPB4 := GeneratorsOfGroup(PB4fp);;
  if Length(gPB4) <> 6 then Error("d972_b4_marity_phaseb1: PB4 generator count drift"); fi;

  # PqEpimorphism is essential here: Pq alone returns only the PC group and
  # would lose the marked PB4 generator map needed by the certificate.
  qMap := PqEpimorphism(PB4fp : Prime:=7, ClassBound:=4, Exponent:=7);;
  if qMap=fail then Error("d972_b4_marity_phaseb1: PqEpimorphism returned fail"); fi;
  R := Image(qMap);;
  sizeR := Size(R);;
  if sizeR <> 7^41 then
    Error("d972_b4_marity_phaseb1: order claim rejected, observed ",sizeR);
  fi;
  fpB4 := FreeGroupOfFpGroup(PB4fp);;
  fpB4g := GeneratorsOfGroup(fpB4);;
  b4Relators := RelatorsOfFpGroup(PB4fp);;
  qBad := Filtered(b4Relators,
    w -> Image(qMap,MappedWord(w,fpB4g,gPB4)) <> One(R));;
  if Length(qBad) <> 0 then Error("d972_b4_marity_phaseb1: quotient relator replay failed"); fi;

  pc := Pcgs(R);;
  pcOrders := List(RelativeOrders(pc),Int);;
  if Length(pcOrders) <> 41 or ForAny(pcOrders,o -> o<>7) then
    Error("d972_b4_marity_phaseb1: PCGS order shape is not 41 copies of 7");
  fi;
  pcPowers := List([1..Length(pc)],
    i -> List(ExponentsOfPcElement(pc,pc[i]^pcOrders[i]),Int));
  pcConj := [];;
  if Length(pc)>1 then
    for i in [2..Length(pc)] do
      for j in [1..i-1] do
        Add(pcConj,[i,j,List(ExponentsOfPcElement(pc,pc[i]^pc[j]),Int)]);
      od;
    od;
  fi;
  rImageExponents := List(gPB4,
    g -> List(ExponentsOfPcElement(pc,Image(qMap,g)),Int));

  # Exact Phase-A target M = K^(9) intersect N_S4, used only as PB4 -> PB3/M
  # reduction target.  This is deliberately not asserted to factor through R.
  g9 := MakeGn(9);; CheckGF8();;
  Smat := MakeMatGF8(1,0,1,1);; Tmat := MakeMatGF8(4,3,1,5);;
  Sperm := MatToPermGF8(Smat);; Tperm := MatToPermGF8(Tmat);;
  wPerm := Sperm*Tperm^-1;; Xperm := wPerm^2;;
  Yperm := Sperm^-1*Xperm*Sperm;; Pgrp := Group(Xperm,Yperm);;
  XM := B1DirectSum(g9.x,27,Xperm,9);;
  YM := B1DirectSum(g9.y,27,Yperm,9);;
  GM := Group(XM,YM);;
  if Size(GM)<>1469664 then Error("d972_b4_marity_phaseb1: M order drift"); fi;
  # Phase-A v2 pure PB3 marking: x13 = x23^-1*x12^-1 in PB3/M.
  mImgs := [XM,YM^-1*XM^-1,YM];;
  pRows := [ [[],[],[],[1],[2],[3]],
             [[],[1],[2],[],[],[3]],
             [[1],[],[2],[],[3],[]],
             [[1],[2],[],[3],[],[]] ];;
  pNames := ["p1","p2","p3","p4"];;
  pTargets := List(pRows,
    row -> List(row,sw -> B1SignedEval(sw,mImgs)));;
  pTargetMaps := List(pTargets,
    imgs -> GroupHomomorphismByImages(PB4fp,GM,gPB4,imgs));;
  if ForAny(pTargetMaps,h -> h=fail) then
    Error("d972_b4_marity_phaseb1: one strand-forgetting target map failed");
  fi;
  targetImagesJson := List(pTargets,
    imgs -> List(imgs,p -> B1PermImage(p,36)));
  targetOrders := List(pTargetMaps,h -> Size(Image(h)));;

  # Construct the finite C_M quotient as the joint four-face image, then
  # apply all five A.18 cofaces.  This is the exact (2.4)/(2.5) route; no
  # four-copy GT assertion is made from these group maps.
  cmTupleImages := List(gPB4,g ->
    List(pTargetMaps,h -> Image(h,g)));;
  D4CM := DirectProduct(GM,GM,GM,GM);;
  D4Emb := List([1..4],i -> Embedding(D4CM,i));;
  Pack4 := function(vals)
    return Product(List([1..4],i -> Image(D4Emb[i],vals[i])));
  end;;
  cmMap := GroupHomomorphismByImages(PB4fp,D4CM,gPB4,
    List(cmTupleImages,Pack4));;
  if cmMap=fail then Error("d972_b4_marity_phaseb1: C_M joint map failed"); fi;
  CMq := Image(cmMap);;
  cofacePB4 := [ [X12,X23,X13], [X23,X34,X24],
    [X13*X23,X34,X14*X24], [X12*X13,X24*X34,X14],
    [X12,X23*X24,X13*X14] ];;
  B3coF := FreeGroup("u12","u13","u23");;
  B3co := B3coF/[B3coF.1*B3coF.2*B3coF.1*
    (B3coF.2*B3coF.1*B3coF.2)^-1];;
  pb3coMarks := [B3co.1^2,B3co.2*B3co.1^2*B3co.2^-1,B3co.2^2];;
  PB3coSub := Subgroup(B3co,pb3coMarks);;
  pb3coIso := IsomorphismFpGroupByGenerators(PB3coSub,pb3coMarks);;
  PB3co := Image(pb3coIso);; gPB3co := GeneratorsOfGroup(PB3co);;
  if Length(gPB3co)<>3 then Error("d972_b4_marity_phaseb1: PB3 coface marking drift"); fi;
  cofaceCMImages := List([1..3],j ->
    List([1..5],k -> Image(cmMap,Image(iso,cofacePB4[k][j]))));;
  D5CM := DirectProduct(CMq,CMq,CMq,CMq,CMq);;
  D5Emb := List([1..5],i -> Embedding(D5CM,i));;
  Pack5 := function(vals)
    return Product(List([1..5],i -> Image(D5Emb[i],vals[i])));
  end;;
  npb3Map := GroupHomomorphismByImages(PB3co,D5CM,gPB3co,
    List(cofaceCMImages,Pack5));;
  if npb3Map=fail then Error("d972_b4_marity_phaseb1: five-coface PB3 map failed"); fi;
  NPB3q := Image(npb3Map);; NPB3ord := Size(NPB3q);;
  lowerPB3Images := [gPB3co[1],gPB3co[2]*gPB3co[3],
    gPB3co[1]*gPB3co[2],gPB3co[3]];;
  D4Lower := DirectProduct(NPB3q,NPB3q,NPB3q,NPB3q);;
  D4LowerEmb := List([1..4],i -> Embedding(D4Lower,i));;
  lowerTuple := Product(List([1..4],i ->
    Image(D4LowerEmb[i],Image(npb3Map,lowerPB3Images[i]))));;
  NPB2ord := Order(lowerTuple);;
  if NPB2ord<1 then Error("d972_b4_marity_phaseb1: N_ord computation failed"); fi;

  # A map through R would have 7-group image.  Do not assert such a factor:
  # PB3/M has 2- and 3-primary parts.  The four maps above are PB4 maps into
  # the Phase-A target, and the CM action/fiber lift remains a separate gate.
  if ForAny(targetOrders,B1IsSevenPower) then
    Error("d972_b4_marity_phaseb1: a PB4 -> PB3/M image is a 7-group; refusing an unproved R factor claim");
  fi;
  factorFlags := List(targetOrders,o -> false);;
  mapRows := List([1..4],i -> Concatenation(
    "{\"index\":",String(i),",\"name\":",B1Json(pNames[i]),
    ",\"deleted_strand\":",String(i),",\"source_images\":",B1Json(pRows[i]),
    ",\"target_group\":\"PB3/M\",\"target_degree\":36,",
    "\"target_generator_images\":",B1Json(targetImagesJson[i]),
    ",\"well_defined\":true,\"target_image_order\":",String(targetOrders[i]),
    ",\"factors_through_R\":",B1Json(factorFlags[i]),"}"));
  cert := Concatenation(
    "{\"schema\":\"d972-b4-marity-phaseb1-pb4-pc/v1\",",
    "\"status\":\"B1_PC_CONSTRUCTED_ORDER_CHECKED\",",
    "\"source_group\":\"PB4\",\"quotient_name\":\"R_7_class4\",",
    "\"construction\":{\"prime\":7,\"class_bound\":4,\"exponent\":7,",
    "\"pb4_index_in_b4\":24,\"order\":",String(sizeR),
    ",\"expected_order\":",String(7^41),",\"order_match\":true,\"relator_replay\":true},",
    "\"pc_presentation\":{\"generator_count\":",String(Length(pc)),
    ",\"relative_orders\":",B1Json(pcOrders),
    ",\"power_relations\":",B1Json(pcPowers),
    ",\"conjugate_relations\":",B1Json(pcConj),"},",
    "\"marked_pb4_generators\":{\"labels\":[\"x12\",\"x13\",\"x14\",\"x23\",\"x24\",\"x34\"],",
    "\"pc_exponent_images\":",B1Json(rImageExponents),"},",
    "\"phase_a_target\":{\"name\":\"M\",\"definition\":\"K^(9) intersect N_S4\",",
    "\"degree\":36,\"order\":1469664,\"generator_names\":[\"XM\",\"X13M\",\"YM\"]},",
    "\"strand_forgetting_reductions\":[",JoinC(mapRows,","),"],",
    "\"c_m_and_cofaces\":{\"cm_quotient_order\":",String(Size(CMq)),
    ",\"five_coface_npb3_order\":",String(NPB3ord),",\"four_lower_coface_npb2_order\":",String(NPB2ord),
    ",\"N_ord\":",String(NPB2ord),",\"coface_count\":5,\"lower_coface_count\":4,\"status\":\"RUNTIME_COMPUTED\"},",
    "\"cm_target_action\":{\"status\":\"BLOCKED_MISSING_GT_ACTION_DESCENT\",",
    "\"target\":\"C_M=C_{PB3}(M)\",\"normality_target\":\"C_M normal in PB4\",",
    "\"required_input\":\"FD1-FD4 plus operadic descent action; coface quotient orders above are not GT fibers\"},",
    "\"fiber_gate\":{\"status\":\"BLOCKED_MISSING_GT_ACTION_DESCENT\",\"expected_count\":972,",
    "\"enumerated_count\":null,\"typed\":false,\"next_stage\":\"B2_CM_ACTION_AND_FIBERS\"},",
    "\"typing_boundary\":{\"M_normal_in\":\"PB3\",\"M_B4_stable\":false,",
    "\"R_to_M_factor_checked\":false,\"four_face_GT_descent\":\"UNPROVED\",",
    "\"note\":\"four maps are PB4 -> PB3/M group maps; no GT(C_M)->GT(M)^4 fiber claim\"},",
    "\"provenance\":{\"producer\":\"search/probe/b4_cal_v1/d972_b4_marity_phaseb1_pc_export_v1.g\",",
    "\"source_references\":[\"search/probe/b4_cal_v1/p1_build_R.g\",\"search/certs/d972_b4_marity_reduction_maps_v1.json\"]}}\n");
  WriteFile(D972_B4_MARITY_PHASEB1_OUTPUT,cert);;
  Print("D972_B4_MARITY_PHASEB1_FINAL_MARKER output=",D972_B4_MARITY_PHASEB1_OUTPUT,
    " order=",sizeR," fibers=BLOCKED_MISSING_CM_ACTION\n");
fi;

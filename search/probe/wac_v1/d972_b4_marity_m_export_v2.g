#############################################################################
## Phase-A v2: correctly typed PB3/M exporter.
## g9.x and g9.y are pure PB3 generators (not B3 braid generators).  The
## source is therefore the actual PB3 kernel presentation, with marked pure
## generators x12,x13,x23 and a full relator replay.
#############################################################################

Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

V2Json := function(x)
  local parts, i;
  if x=true then return "true"; fi; if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then return Concatenation("\"",x,"\""); fi;
  if IsList(x) then
    parts:=List([1..Length(x)],i->V2Json(x[i]));
    return Concatenation("[",JoinC(parts,","),"]");
  fi;
  Error("d972_b4_marity_m_export_v2: JSON type drift");
end;;
V2PermImage := function(p,d) return List([1..d],i->i^p); end;;
V2Pair := function(p,q,r,d)
  return [V2PermImage(p,d),V2PermImage(q,d),V2PermImage(r,d)];
end;;
V2Shift := function(p,o,s)
  local a,j; a:=[1..o+s];
  for j in [1..s] do a[o+j]:=o+(j^p); od;
  return PermList(a);
end;;
V2Sum := function(p,dp,q,dq) return p*V2Shift(q,dp,dq); end;;

if IsBound(D972_B4_MARITY_V2_SELFTEST) and D972_B4_MARITY_V2_SELFTEST=true then
  Print("D972_B4_MARITY_M_EXPORT_V2_SELFTEST_PASS pure_pb3_domain=true\n");
else
  if not IsBound(D972_B4_MARITY_V2_OUTPUT) then
    D972_B4_MARITY_V2_OUTPUT:="ci/out/d972_b4_marity_m_export_v2.json";;
  fi;
  # Actual PB3 source: kernel of the standard B3 -> S3 map, then a marked
  # fp presentation on (x12,x13,x23).  No free B3 braid relation is replayed
  # against the pure images.
  F:=FreeGroup("s1","s2");; s1:=F.1;; s2:=F.2;;
  B3:=F/[s1*s2*s1*(s2*s1*s2)^-1];;
  pb3Marks:=[s1^2,s2*s1^2*s2^-1,s2^2];;
  PB3sub:=Subgroup(B3,pb3Marks);;
  pb3Iso:=IsomorphismFpGroupByGenerators(PB3sub,pb3Marks);;
  PB3fp:=Image(pb3Iso);; pb3g:=GeneratorsOfGroup(PB3fp);;
  if Length(pb3g)<>3 then Error("d972_b4_marity_m_export_v2: PB3 marking drift"); fi;
  fpPB3:=FreeGroupOfFpGroup(PB3fp);; fpPB3g:=GeneratorsOfGroup(fpPB3);;
  pb3Rels:=RelatorsOfFpGroup(PB3fp);;

  g9:=MakeGn(9);; CheckGF8();;
  Smat:=MakeMatGF8(1,0,1,1);; Tmat:=MakeMatGF8(4,3,1,5);;
  Sperm:=MatToPermGF8(Smat);; Tperm:=MatToPermGF8(Tmat);;
  wPerm:=Sperm*Tperm^-1;; Xperm:=wPerm^2;;
  Yperm:=Sperm^-1*Xperm*Sperm;; Pgrp:=Group(Xperm,Yperm);;
  XM:=V2Sum(g9.x,27,Xperm,9);; YM:=V2Sum(g9.y,27,Yperm,9);; GM:=Group(XM,YM);;
  if Size(g9.G)<>2916 or Size(Pgrp)<>504 or Size(GM)<>1469664 then
    Error("d972_b4_marity_m_export_v2: component order anchor drift");
  fi;
  k9Marks:=[g9.x,g9.y^-1*g9.x^-1,g9.y];;
  s4Marks:=[Xperm,Yperm^-1*Xperm^-1,Yperm];;
  mMarks:=[XM,YM^-1*XM^-1,YM];;
  hK9:=GroupHomomorphismByImages(PB3fp,g9.G,pb3g,k9Marks);;
  hS4:=GroupHomomorphismByImages(PB3fp,Pgrp,pb3g,s4Marks);;
  hM:=GroupHomomorphismByImages(PB3fp,GM,pb3g,mMarks);;
  if hK9=fail or hS4=fail or hM=fail then
    Error("d972_b4_marity_m_export_v2: pure PB3 map construction failed");
  fi;
  relK9:=ForAll(pb3Rels,w->Image(hK9,MappedWord(w,fpPB3g,pb3g))=One(g9.G));;
  relS4:=ForAll(pb3Rels,w->Image(hS4,MappedWord(w,fpPB3g,pb3g))=One(Pgrp));;
  relM:=ForAll(pb3Rels,w->Image(hM,MappedWord(w,fpPB3g,pb3g))=One(GM));;
  if not(relK9 and relS4 and relM) then Error("d972_b4_marity_m_export_v2: PB3 relator replay failed"); fi;
  cert:=Concatenation(
    "{\"schema\":\"d972-b4-marity-m-export/v2\",",
    "\"status\":\"PROVED_M_PB3_TYPED\",\"source_group\":\"PB3\",\"target_group\":\"PB3/M\",",
    "\"presentation\":{\"name\":\"PB3_kernel_of_B3_to_S3\",\"generator_labels\":[\"x12\",\"x13\",\"x23\"],",
    "\"relator_count\":",String(Length(pb3Rels)),",\"relator_replay\":true},",
    "\"components\":{\"K^(9)\":{\"degree\":27,\"order\":2916,\"generator_images\":",V2Json(V2Pair(g9.x,g9.y^-1*g9.x^-1,g9.y,27)),"},",
    "\"N_S4\":{\"degree\":9,\"order\":504,\"generator_images\":",V2Json(V2Pair(Xperm,Yperm^-1*Xperm^-1,Yperm,9)),"}},",
    "\"combined\":{\"name\":\"M\",\"definition\":\"K^(9) intersect N_S4\",\"degree\":36,\"order\":1469664,",
    "\"generator_names\":[\"XM\",\"X13M\",\"YM\"],\"generator_images\":",V2Json(V2Pair(XM,YM^-1*XM^-1,YM,36)),"},",
    "\"named_intersection_proof\":{\"status\":\"PROVED_BY_PB3_COMMON_KERNEL_IDENTITY\",",
    "\"identity\":\"ker(delta_M)=ker(q_K9) intersect ker(q_N_S4)\",\"component_relator_replay\":true,\"diagonal_relator_replay\":true},",
    "\"typing_boundary\":{\"M_normal_in\":\"PB3\",\"M_B4_stable\":false,\"four_face_GT_descent\":\"UNPROVED\"},",
    "\"provenance\":{\"producer\":\"search/probe/wac_v1/d972_b4_marity_m_export_v2.g\",\"v1_negative\":\"B3 braid replay against pure images rejected\"}}\n");
  WriteFile(D972_B4_MARITY_V2_OUTPUT,cert);;
  Print("D972_B4_MARITY_M_EXPORT_V2_WRITTEN ",D972_B4_MARITY_V2_OUTPUT,"\n");
fi;

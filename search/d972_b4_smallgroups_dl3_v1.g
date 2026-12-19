#############################################################################
## d972_b4_smallgroups_dl3_v1.g -- derived-length >=3 SmallGroups lane.
##
## This is a bounded finite-image search only.  It consumes the pinned exact
## 5-generator/141-relator transport receipt and never promotes an all-pass
## scan to a terminal claim.  One JSON event is appended after every target,
## so a long GAP run remains auditable after a wrapper timeout.
##
## Numeric controls (set in a temporary GAP preamble):
##   D972_B4_SG_MIN_ORDER, D972_B4_SG_MAX_ORDER
##   D972_B4_SG_SELFTEST (true/false)
##   D972_B4_SG_PROGRESS, D972_B4_SG_OUTPUT, D972_B4_SG_DEFECT_OUTPUT
#############################################################################

if LoadPackage("json")<>true then Error("SG v1: json package unavailable"); fi;
if LoadPackage("smallgrp")<>true then Error("SG v1: smallgrp package unavailable"); fi;

D972SGSourceSha:="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972SGTransportSha:="535d033019140e76cb9d3d7452b3e551c156f50ce74728b76bf6238d81806323";;
D972SGSimpleRelSha:="6d614c32365753d62477cad8803420ffa58bcca0b5d18b0e5eadaaf6bf81b35a";;
D972SGSimpleNormSha:="127f029a2bafc7f8adf249b8c5f37cda594b105d3e1b567ba00400771cdca63e";;
D972SGTransportPath:="C:/Users/81905/AppData/Local/Temp/d972_b4_u_simplified_transport_v1_receipt.json";;
D972SGProgress:=Filename(DirectoryTemporary(),"d972_b4_smallgroups_dl3_v1.events.jsonl");;
D972SGOutput:=Filename(DirectoryTemporary(),"d972_b4_smallgroups_dl3_v1.json");;
D972SGDefectOutput:=Filename(DirectoryTemporary(),"d972_b4_smallgroups_dl3_v1.defect.json");;
D972SGMin:=129;; D972SGMax:=256;; D972SGSelftest:=false;;
D972SGStart:=1;; D972SGEnd:=0;;
if IsBound(D972_B4_SG_INPUT) then D972SGTransportPath:=D972_B4_SG_INPUT; fi;;
if IsBound(D972_B4_SG_PROGRESS) then D972SGProgress:=D972_B4_SG_PROGRESS; fi;;
if IsBound(D972_B4_SG_OUTPUT) then D972SGOutput:=D972_B4_SG_OUTPUT; fi;;
if IsBound(D972_B4_SG_DEFECT_OUTPUT) then D972SGDefectOutput:=D972_B4_SG_DEFECT_OUTPUT; fi;;
if IsBound(D972_B4_SG_MIN_ORDER) then D972SGMin:=D972_B4_SG_MIN_ORDER; fi;;
if IsBound(D972_B4_SG_MAX_ORDER) then D972SGMax:=D972_B4_SG_MAX_ORDER; fi;;
if IsBound(D972_B4_SG_SELFTEST) then D972SGSelftest:=D972_B4_SG_SELFTEST; fi;;
if IsBound(D972_B4_SG_START_TARGET) then D972SGStart:=D972_B4_SG_START_TARGET; fi;;
if IsBound(D972_B4_SG_END_TARGET) then D972SGEnd:=D972_B4_SG_END_TARGET; fi;;
if not IsInt(D972SGMin) or not IsInt(D972SGMax) or
   D972SGMin<1 or D972SGMax<D972SGMin then
  Error("SG v1: numeric order range drift");
fi;
if not IsBool(D972SGSelftest) then Error("SG v1: selftest flag drift"); fi;

D972SGJoin:=function(xs,sep)
  local z,i;
  if Length(xs)=0 then return ""; fi;
  z:=xs[1];;
  for i in [2..Length(xs)] do z:=Concatenation(z,sep,xs[i]); od;
  return z;
end;;
D972SGJson:=function(x)
  local p,i;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then
    return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\"");
  fi;
  if not IsList(x) then Error("SG v1 JSON type drift"); fi;
  if Length(x)=0 then return "[]"; fi;
  p:=List([1..Length(x)],i->D972SGJson(x[i]));;
  return Concatenation("[",D972SGJoin(p,","),"]");
end;;
D972SGEmit:=function(path,line)
  local f;
  f:=OutputTextFile(path,true);; SetPrintFormattingStatus(f,false);
  PrintTo(f,Concatenation(line,"\n"));; CloseStream(f);
end;;
D972SGSigned:=function(row,gens)
  local w,x;
  w:=One(gens[1]);;
  for x in row do
    if x>0 then w:=w*gens[x]; else w:=w*gens[-x]^-1; fi;
  od;
  return w;
end;;
D972SGEval:=function(row,images)
  local w,x;
  w:=One(images[1]);;
  for x in row do
    if x>0 then w:=w*images[x]; else w:=w*images[-x]^-1; fi;
  od;
  return w;
end;;

D972SGRaw:=StringFile(D972SGTransportPath);;
if D972SGRaw=fail or HexSHA256(D972SGRaw)<>D972SGTransportSha then
  Error("SG v1: transport receipt SHA drift");
fi;
D972SGObj:=JsonStringToGap(D972SGRaw);;
if D972SGObj.schema<>"d972-b4-u-simplified-transport/v1" or
   D972SGObj.source_sha256<>D972SGSourceSha or
   D972SGObj.simple_generator_count<>5 or
   D972SGObj.simple_relator_count<>141 or
   D972SGObj.simple_relators_sha256<>D972SGSimpleRelSha or
   D972SGObj.simple_norms_sha256<>D972SGSimpleNormSha or
   Length(D972SGObj.simple_relators)<>141 or
   Length(D972SGObj.simple_norm_words)<>972 then
  Error("SG v1: transport contract drift");
fi;
Print("B4_SG_INPUT_PASS source_sha256=",D972SGSourceSha,
  " transport_sha256=",D972SGTransportSha,
  " simple_generators=5 simple_relators=141 norms=972\n");

D972SGF:=FreeGroup(5);; D972SGFG:=GeneratorsOfGroup(D972SGF);;
D972SGSimpleRels:=D972SGObj.simple_relators;;
D972SGRelators:=List(D972SGSimpleRels,w->D972SGSigned(w,D972SGFG));;
D972SGPresentation:=D972SGF/D972SGRelators;;
D972SGGens:=GeneratorsOfGroup(D972SGPresentation);;
D972SGNorms:=D972SGObj.simple_norm_words;;

if D972SGSelftest then
  if D972SGMin<>129 or D972SGMax<>256 then
    Error("SG v1: selftest range drift");
  fi;
  Print("B4_SG_SELFTEST_PASS input_shape=5/141 norms=972 range=129..256\n");
else
  D972SGGroups:=AllSmallGroups(Size,[D972SGMin..D972SGMax]);;
  D972SGDL3:=Filtered(D972SGGroups,Q->Length(DerivedSeries(Q))-1>=3);;
  if D972SGEnd=0 then D972SGEnd:=Length(D972SGDL3); fi;;
  if not IsInt(D972SGStart) or not IsInt(D972SGEnd) or
     D972SGStart<1 or D972SGEnd<D972SGStart or
     D972SGEnd>Length(D972SGDL3) then
    Error("SG v1: target slice drift");
  fi;
  D972SGEmit(D972SGProgress,Concatenation(
    "{\"event\":\"begin\",\"schema\":\"d972-b4-smallgroups-dl3/v1\",",
    "\"source_sha256\":",D972SGJson(D972SGSourceSha),
    ",\"transport_sha256\":",D972SGJson(D972SGTransportSha),
    ",\"simple_relators_sha256\":",D972SGJson(D972SGSimpleRelSha),
    ",\"simple_norms_sha256\":",D972SGJson(D972SGSimpleNormSha),
    ",\"min_order\":",String(D972SGMin),",\"max_order\":",String(D972SGMax),
    ",\"all_group_count\":",String(Length(D972SGGroups)),
    ",\"dl3_group_count\":",String(Length(D972SGDL3)),
    ",\"start_target\":",String(D972SGStart),
    ",\"end_target\":",String(D972SGEnd),"}"));
  Print("B4_SG_DL3_BEGIN min=",D972SGMin," max=",D972SGMax,
    " all=",Length(D972SGGroups)," dl3=",Length(D972SGDL3),"\n");

  D972SGRows:=[];; D972SGDefect:=fail;; D972SGTargetNo:=D972SGStart-1;;
  for D972SGTargetPos in [D972SGStart..D972SGEnd] do
    D972SGQ:=D972SGDL3[D972SGTargetPos];;
    D972SGTargetNo:=D972SGTargetPos;;
    D972SGId:=IdGroup(D972SGQ);;
    D972SGOrder:=Size(D972SGQ);;
    D972SGEmit(D972SGProgress,Concatenation(
      "{\"event\":\"target_begin\",\"target_no\":",String(D972SGTargetNo),
      ",\"order\":",String(D972SGOrder),",\"id\":",D972SGJson(D972SGId),"}"));
    D972SGHoms:=GQuotients(D972SGPresentation,D972SGQ);;
    D972SGBad:=[];; D972SGFirst:=fail;; D972SHEpi:=0;;
    for D972SGHom in D972SGHoms do
      D972SHEpi:=D972SHEpi+1;;
      D972SGImages:=List(D972SGGens,g->Image(D972SGHom,g));;
      for D972SGI in [1..Length(D972SGNorms)] do
        D972SGZ:=D972SGEval(D972SGNorms[D972SGI],D972SGImages);;
        if not IsOne(D972SGZ) then
          Add(D972SGBad,D972SGI);;
          if D972SGFirst=fail then
            D972SGFirst:=rec(index:=D972SGI,image:=D972SGZ,
              generator_images:=D972SGImages,hom:=D972SGHom);;
          fi;
        fi;
      od;
      if Length(D972SGBad)>0 then break; fi;
    od;
    D972SGRow:=rec(target_no:=D972SGTargetNo,order:=D972SGOrder,id:=D972SGId,
      epi_count:=Length(D972SGHoms),tested_epis:=D972SHEpi,
      bad_count:=Length(D972SGBad),bad_indices:=D972SGBad,
      status:="UNKNOWN_ALLPASS");;
    if Length(D972SGBad)>0 then
      D972SGRow.status:="DEFECT";;
      D972SGDefect:=rec(row:=D972SGRow,hom:=D972SGFirst);;
      D972SGDefectQ:=D972SGQ;;
      D972SGEmit(D972SGProgress,Concatenation(
        "{\"event\":\"defect\",\"target_no\":",String(D972SGTargetNo),
        ",\"order\":",String(D972SGOrder),",\"id\":",D972SGJson(D972SGId),
        ",\"epi\":",String(D972SHEpi),",\"norm_index\":",String(D972SGFirst.index),"}"));
      Add(D972SGRows,D972SGRow);;
      break;
    fi;
    Add(D972SGRows,D972SGRow);;
    D972SGEmit(D972SGProgress,Concatenation(
      "{\"event\":\"target_done\",\"target_no\":",String(D972SGTargetNo),
      ",\"order\":",String(D972SGOrder),",\"id\":",D972SGJson(D972SGId),
      ",\"epi_count\":",String(Length(D972SGHoms)),",\"bad_count\":0}"));
    Print("B4_SG_TARGET_DONE no=",D972SGTargetNo," order=",D972SGOrder,
      " id=",D972SGId," epis=",Length(D972SGHoms)," bad_count=0\n");
  od;

  D972SGStatus:="UNKNOWN_ALLPASS";;
  if D972SGDefect<>fail then D972SGStatus:="DEFECT_PENDING_REPLAY"; fi;
  D972SGRowJson:=List(D972SGRows,r->Concatenation(
    "{\"target_no\":",String(r.target_no),",\"order\":",String(r.order),
    ",\"id\":",D972SGJson(r.id),",\"epi_count\":",String(r.epi_count),
    ",\"tested_epis\":",String(r.tested_epis),",\"bad_count\":",String(r.bad_count),
    ",\"bad_indices\":",D972SGJson(r.bad_indices),
    ",\"status\":",D972SGJson(r.status),"}"));;
  D972SGFinal:=Concatenation(
    "{\"schema\":\"d972-b4-smallgroups-dl3/v1\",",
    "\"status\":",D972SGJson(D972SGStatus),
    ",\"source_sha256\":",D972SGJson(D972SGSourceSha),
    ",\"transport_sha256\":",D972SGJson(D972SGTransportSha),
    ",\"min_order\":",String(D972SGMin),",\"max_order\":",String(D972SGMax),
    ",\"all_group_count\":",String(Length(D972SGGroups)),
    ",\"dl3_group_count\":",String(Length(D972SGDL3)),
    ",\"start_target\":",String(D972SGStart),
    ",\"end_target\":",String(D972SGEnd),
    ",\"completed_target_count\":",String(Length(D972SGRows)),
    ",\"norm_count\":972,\"rows\":[",D972SGJoin(D972SGRowJson,","),"]}");;
  D972SGFout:=OutputTextFile(D972SGOutput,false);; SetPrintFormattingStatus(D972SGFout,false);
  PrintTo(D972SGFout,D972SGFinal);; CloseStream(D972SGFout);;
  D972SGEmit(D972SGProgress,Concatenation(
    "{\"event\":\"final\",\"status\":",D972SGJson(D972SGStatus),
    ",\"completed_target_count\":",String(Length(D972SGRows)),"}"));
  if D972SGDefect<>fail then
    D972SGQReg:=RegularActionHomomorphism(D972SGDefectQ);;
    D972SGRegImages:=List(D972SGDefect.hom.generator_images,
      g->Image(D972SGQReg,g));;
    D972SGPermLists:=List(D972SGRegImages,p->List([1..D972SGOrder],i->i^p));;
    D972SGSimpleBad:=[];;
    for D972SGI in [1..Length(D972SGSimpleRels)] do
      if not IsOne(D972SGEval(D972SGSimpleRels[D972SGI],D972SGDefect.hom.generator_images)) then
        Add(D972SGSimpleBad,D972SGI);
      fi;
    od;
    D972SGNormPerm:=List([1..D972SGOrder],i->i^Image(D972SGQReg,D972SGDefect.hom.image));;
    D972SGDefectJson:=Concatenation(
      "{\"schema\":\"d972-b4-smallgroups-defect/v1\",",
      "\"source_sha256\":",D972SGJson(D972SGSourceSha),
      ",\"transport_sha256\":",D972SGJson(D972SGTransportSha),
      ",\"simple_relators_sha256\":",D972SGJson(D972SGSimpleRelSha),
      ",\"simple_norms_sha256\":",D972SGJson(D972SGSimpleNormSha),
      ",\"order\":",String(D972SGOrder),",\"id\":",D972SGJson(D972SGId),
      ",\"target_no\":",String(D972SGDefect.row.target_no),
      ",\"epi\":",String(D972SHEpi),
      ",\"generator_images_regular\":",D972SGJson(D972SGPermLists),
      ",\"simple_relator_count\":141,\"simple_relator_bad_indices\":",D972SGJson(D972SGSimpleBad),
      ",\"norm_count\":972,\"norm_index\":",String(D972SGDefect.hom.index),
      ",\"norm_image_regular\":",D972SGJson(D972SGNormPerm),"}");;
    D972SGDefectFile:=OutputTextFile(D972SGDefectOutput,false);; SetPrintFormattingStatus(D972SGDefectFile,false);
    PrintTo(D972SGDefectFile,D972SGDefectJson);; CloseStream(D972SGDefectFile);;
    Print("B4_SG_DEFECT output=",D972SGDefectOutput,"\n");
  fi;
  Print("B4_SG_FINAL_MARKER output=",D972SGOutput," status=",D972SGStatus,
    " progress=",D972SGProgress,"\n");
fi;

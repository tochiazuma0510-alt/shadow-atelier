#############################################################################
## d972_b4_u_metabelian_kbmag_v2.g -- v2 terminal receipt wrapper.
##
## The frozen v1 producer remains the only KBMAG implementation.  This
## wrapper pins and reads it, forces its same-job v1 FSA/GpAxioms replay, then
## independently gates the v1 replay receipt before emitting one v2 receipt.
## A v2 terminal status is never emitted without the v1 replay artifact.
#############################################################################

if LoadPackage("json")<>true then Error("metabelian v2: json unavailable"); fi;

D972MCV2V1Path := "search/d972_b4_u_metabelian_kbmag_v1.g";;
D972MCV2V1Sha :=
  "a3972236122dac32e74c6c8527d8dec8c8adc61e7f4dabb107af7660bc039dac";;
D972MCV2Output := Filename(DirectoryTemporary(),
  "d972_b4_u_metabelian_kbmag_v2.json");;
D972MCV2V1Output := Filename(DirectoryTemporary(),
  "d972_b4_u_metabelian_kbmag_v1_inner.json");;
D972MCV2ReplayOutput :=
  "ci/out/d972_b4_u_metabelian_kbmag_replay_v1.json";;
D972MCV2ReplayOutputFixed := D972MCV2ReplayOutput;;
D972MCV2AbExpected := [9,9,9,9,9,9,9,9,9,9];;
D972MCV2PostReplay := true;;
if IsBound(D972_B4_METABELIAN_V2_OUTPUT) then
  D972MCV2Output:=D972_B4_METABELIAN_V2_OUTPUT;
fi;
if IsBound(D972_B4_METABELIAN_V2_V1_OUTPUT) then
  D972MCV2V1Output:=D972_B4_METABELIAN_V2_V1_OUTPUT;
fi;
if IsBound(D972_B4_METABELIAN_V2_REPLAY_OUTPUT) then
  D972MCV2ReplayOutput:=D972_B4_METABELIAN_V2_REPLAY_OUTPUT;
fi;
if IsBound(D972_B4_METABELIAN_V2_POST_REPLAY) then
  D972MCV2PostReplay:=D972_B4_METABELIAN_V2_POST_REPLAY;
fi;
if not IsString(D972MCV2Output) or not IsString(D972MCV2V1Output) or
   not IsString(D972MCV2ReplayOutput) or
   not IsBool(D972MCV2PostReplay) or D972MCV2PostReplay<>true then
  Error("metabelian v2: output/replay settings must be strings and POST_REPLAY=true");
fi;
if D972MCV2ReplayOutput<>D972MCV2ReplayOutputFixed then
  Error("metabelian v2: v1 replay output path is frozen");
fi;

D972MCV2V1Raw := StringFile(D972MCV2V1Path);;
if D972MCV2V1Raw=fail or HexSHA256(D972MCV2V1Raw)<>D972MCV2V1Sha then
  Error("metabelian v2: pinned v1 source SHA drift");
fi;
if PositionSublist(D972MCV2V1Raw,Concatenation("QU","IT;"))<>fail then
  Error("metabelian v2: bare QUIT in v1 Read context");
fi;

## Force the inner v1 producer to retain its own same-job replay.  The v1
## script fixes the replay artifact path above; its other settings are passed
## through unchanged from the numeric dispatch preamble.
D972_B4_METABELIAN_OUTPUT:=D972MCV2V1Output;;
D972_B4_METABELIAN_POST_REPLAY:=true;;
Read(D972MCV2V1Path);;
if not IsBound(D972MCStatus) or not IsBound(D972MCAuto) or
   not IsBound(D972MCGpGenMult) or not IsBound(D972MCGpCheckMult) or
   not IsBound(D972MCAxioms) or not IsBound(D972MCCommBits) or
   not IsBound(D972MCNormBits) or not IsBound(D972MCAb) or
   not IsBound(D972MCOutput) then
  Error("metabelian v2: v1 bindings missing");
fi;
if D972MCOutput<>D972MCV2V1Output or
   Length(D972MCCommBits)<>12880 or Length(D972MCNormBits)<>972 then
  Error("metabelian v2: complete v1 ledger/output drift");
fi;
if not IsBound(D972_B4_METABELIAN_REPLAY_OUTPUT) or
   D972_B4_METABELIAN_REPLAY_OUTPUT<>D972MCV2ReplayOutputFixed then
  Error("metabelian v2: v1 POST_REPLAY binding drift");
fi;

D972MCV2V1ReceiptRaw:=StringFile(D972MCV2V1Output);;
if D972MCV2V1ReceiptRaw=fail then
  Error("metabelian v2: v1 producer receipt missing");
fi;
D972MCV2V1Obj:=JsonStringToGap(D972MCV2V1ReceiptRaw);;
D972MCV2ReplayRaw:=StringFile(D972MCV2ReplayOutputFixed);;
if D972MCV2ReplayRaw=fail then
  Error("metabelian v2: v1 replay receipt missing");
fi;
D972MCV2ReplayObj:=JsonStringToGap(D972MCV2ReplayRaw);;

if D972MCV2V1Obj.schema<>"d972-b4-u-metabelian-kbmag/v1" or
   D972MCV2V1Obj.automatic_success<>true or
   D972MCV2V1Obj.gpgenmult_rechecked<>true or
   D972MCV2V1Obj.gpcheckmult_rechecked<>true or
   D972MCV2V1Obj.gpaxioms_rechecked<>true or
   D972MCV2V1Obj.raw_rs_generator_count<>161 or
   D972MCV2V1Obj.raw_rs_relator_count<>5056 or
   D972MCV2V1Obj.norm_count<>972 or
   D972MCV2V1Obj.commutator_count<>12880 or
   D972MCV2V1Obj.large<>D972MCLarge or
   D972MCV2V1Obj.filestore<>D972MCFilestore or
   D972MCV2V1Obj.diff1<>D972MCDiff1 or
   D972MCV2V1Obj.post_replay_requested<>true or
   D972MCV2V1Obj.abelian_invariants<>D972MCV2AbExpected then
  Error("metabelian v2: v1 producer receipt gate failed");
fi;
if D972MCV2ReplayObj.schema<>"d972-b4-u-metabelian-kbmag-replay/v1" or
   D972MCV2ReplayObj.producer_receipt_sha256<>HexSHA256(D972MCV2V1ReceiptRaw) or
   D972MCV2ReplayObj.source_sha256<>D972ANV2SourceSha or
   D972MCV2ReplayObj.rs_constructor_sha256<>D972MCSourceSha or
   D972MCV2ReplayObj.rho_words_sha256<>D972MCRhoSha or
   D972MCV2ReplayObj.relator_sha256<>D972ANV2RelSha or
   D972MCV2ReplayObj.norm_original_sha256<>D972ANV2NormSha or
   D972MCV2ReplayObj.norm_count<>972 or
   D972MCV2ReplayObj.commutator_count<>12880 or
   D972MCV2ReplayObj.gpgenmult_rechecked<>true or
   D972MCV2ReplayObj.gpcheckmult_rechecked<>true or
   D972MCV2ReplayObj.gpaxioms_rechecked<>true or
   D972MCV2ReplayObj.automata_replayed<>true then
  Error("metabelian v2: v1 replay receipt gate failed");
fi;
D972MCV2CommEmpty:=Number(D972MCCommBits,x->x=true);;
D972MCV2NormEmpty:=Number(D972MCNormBits,x->x=true);;
if D972MCV2ReplayObj.commutator_empty_count<>D972MCV2CommEmpty or
   D972MCV2ReplayObj.norm_empty_count<>D972MCV2NormEmpty or
   D972MCV2ReplayObj.commutator_ledger_sha256<>
      D972MCV2V1Obj.commutator_ledger_sha256 or
   D972MCV2ReplayObj.norm_ledger_sha256<>
      D972MCV2V1Obj.norm_ledger_sha256 then
  Error("metabelian v2: v1 replay ledger gate failed");
fi;
D972MCV2ExpectedReplayStatus:="UNKNOWN_K_NONABELIAN_REPLAYED";;
if D972MCV2CommEmpty=12880 and D972MCV2NormEmpty<972 then
  D972MCV2ExpectedReplayStatus:="B4_A_CANDIDATE_METABELIAN_REPLAYED";
elif D972MCV2CommEmpty=12880 and D972MCV2NormEmpty=972 then
  D972MCV2ExpectedReplayStatus:="B4_B_TERMINAL_CANDIDATE_METABELIAN_REPLAYED";
fi;
if D972MCV2ReplayObj.status<>D972MCV2ExpectedReplayStatus then
  Error("metabelian v2: v1 replay status drift");
fi;

D972MCV2Status:="UNKNOWN_AUTOMATIC_OR_AXIOMS";;
if D972MCAuto=true and D972MCGpGenMult=true and
   D972MCGpCheckMult=true and D972MCAxioms=true then
  if D972MCV2CommEmpty<>12880 then
    D972MCV2Status:="UNKNOWN_K_NONABELIAN";
  elif SortedList(D972MCAb)<>SortedList(D972MCV2AbExpected) then
    D972MCV2Status:="UNKNOWN_K_AB_INVARIANTS";
  elif D972MCV2NormEmpty<972 then
    D972MCV2Status:="B4_A_TERMINAL";
  elif D972MCV2ReplayObj.status=
      "B4_B_TERMINAL_CANDIDATE_METABELIAN_REPLAYED" then
    D972MCV2Status:="B4_B_FINITE_ORDER_TERMINAL";
  else
    D972MCV2Status:="UNKNOWN_NORM_LEDGER";
  fi;
fi;
if D972MCV2Status="B4_A_TERMINAL" and
   D972MCV2ReplayObj.status<>"B4_A_CANDIDATE_METABELIAN_REPLAYED" then
  Error("metabelian v2: A status missing replay confirmation");
fi;

D972MCV2Json:=function(x)
  local p,i;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then
    return Concatenation("\"",ReplacedString(x,"\"","\\\""),"\"");
  fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if not IsList(x) then Error("metabelian v2: JSON type drift"); fi;
  p:=List([1..Length(x)],i->D972MCV2Json(x[i]));;
  return Concatenation("[",JoinStringsWithSeparator(p,","),"]");
end;;
D972MCV2AbSorted:=SortedList(D972MCAb);;
D972MCV2AbOrder:=Product(D972MCV2AbSorted);;
D972MCV2UOrder:=32*D972MCV2AbOrder;;
D972MCV2NormFirst:=[];;
if Length(D972MCNormBad)>0 then
  D972MCV2NormFirst:=ShallowCopy(D972MCNormBad[1]);
fi;
D972MCV2Out:=Concatenation(
  "{\"schema\":\"d972-b4-u-metabelian-kbmag/v2\",",
  "\"status\":",D972MCV2Json(D972MCV2Status),",
  "\"producer_v1_sha256\":",D972MCV2Json(D972MCV2V1Sha),",
  "\"producer_v1_receipt_sha256\":",
    D972MCV2Json(HexSHA256(D972MCV2V1ReceiptRaw)),",
  "\"replay_v1_receipt_sha256\":",
    D972MCV2Json(HexSHA256(D972MCV2ReplayRaw)),",
  "\"replay_v1_status\":",D972MCV2Json(D972MCV2ReplayObj.status),",
  "\"replay_v1_output\":",D972MCV2Json(D972MCV2ReplayOutputFixed),",
  "\"source_sha256\":",D972MCV2Json(D972ANV2SourceSha),",
  "\"rs_constructor_sha256\":",D972MCV2Json(D972MCSourceSha),",
  "\"rho_words_sha256\":",D972MCV2Json(D972MCRhoSha),",
  "\"word_artifact_sha256\":",D972MCV2Json(D972ANV2WordsSha),",
  "\"word_artifact_canonical_sha256\":",
    D972MCV2Json(D972ANV2WordObj.canonical_bytes_sha256),",
  "\"relator_sha256\":",D972MCV2Json(D972ANV2RelSha),",
  "\"norm_original_sha256\":",D972MCV2Json(D972ANV2NormSha),",
  "\"raw_rs_relators_sha256\":",
    D972MCV2Json(HexSHA256(D972ANV2Json(D972ANV2Raw.relators))),",
  "\"norm_rs_sha256\":",
    D972MCV2Json(HexSHA256(D972ANV2Json(D972ANV2NormRows))),",
  "\"raw_rs_generator_count\":161,\"raw_rs_relator_count\":5056,",
  "\"norm_count\":972,\"commutator_count\":12880,",
  "\"commutator_empty_count\":",String(D972MCV2CommEmpty),",
  "\"norm_empty_count\":",String(D972MCV2NormEmpty),",
  "\"commutator_ledger\":",D972MCV2Json(D972MCCommBits),",
  "\"norm_ledger\":",D972MCV2Json(D972MCNormBits),",
  "\"commutator_ledger_sha256\":",
    D972MCV2Json(HexSHA256(D972MCV2Json(D972MCCommBits))),",
  "\"norm_ledger_sha256\":",
    D972MCV2Json(HexSHA256(D972MCV2Json(D972MCNormBits))),",
  "\"automatic_success\":",D972MCV2Json(D972MCAuto),",
  "\"gpgenmult_rechecked\":",D972MCV2Json(D972MCGpGenMult),",
  "\"gpcheckmult_rechecked\":",D972MCV2Json(D972MCGpCheckMult),",
  "\"gpaxioms_rechecked\":",D972MCV2Json(D972MCAxioms),",
  "\"large\":",D972MCV2Json(D972MCLarge),",
  "\"filestore\":",D972MCV2Json(D972MCFilestore),",
  "\"diff1\":",D972MCV2Json(D972MCDiff1),",
  "\"v1_post_replay_requested\":true,",
  "\"v1_replay_gpaxioms_rechecked\":true,",
  "\"v1_replay_automata_replayed\":true,",
  "\"abelian_invariants\":",D972MCV2Json(D972MCV2AbSorted),",
  "\"kernel_index\":32,\"kernel_order\":",String(D972MCV2AbOrder),",
  "\"u_order\":",String(D972MCV2UOrder),",
  "\"first_norm_defect\":",D972MCV2Json(D972MCV2NormFirst),",
  "\"proof_level\":\"V1_GPAxioms_FSA_REPLAY_AND_V2_LEDGER_GATE\",",
  "\"terminal_claim\":false}");;
D972MCV2F:=OutputTextFile(D972MCV2Output,false);;
SetPrintFormattingStatus(D972MCV2F,false);;
PrintTo(D972MCV2F,Concatenation(D972MCV2Out,"\n"));;
CloseStream(D972MCV2F);;
if D972MCV2Status="B4_B_FINITE_ORDER_TERMINAL" or
   D972MCV2Status="B4_A_TERMINAL" then
  Print("B4_U_METABELIAN_V2_TERMINAL_MARKER status=",D972MCV2Status,
    " output=",D972MCV2Output," comm_empty=",D972MCV2CommEmpty,
    "/12880 norm_empty=",D972MCV2NormEmpty,"/972 u_order=",
    D972MCV2UOrder," replay=",D972MCV2ReplayOutputFixed,"\n");
else
  Print("B4_U_METABELIAN_V2_FINAL_MARKER status=",D972MCV2Status,
    " output=",D972MCV2Output," replay=",D972MCV2ReplayOutputFixed,"\n");
fi;

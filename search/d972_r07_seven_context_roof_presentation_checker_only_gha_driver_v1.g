#############################################################################
## Task 317 authenticated checker-only driver v1.
## ASCII only.  The captured producer member is consumed; its producer is not
## invoked or imported.  The independent checker is run exactly once.
#############################################################################

if not IsBound(D972_R07_SEVEN_CONTEXT_ROOF_PRESENTATION_CHECKER_ONLY_V1_MODE) then
  Error("task317 driver: MODE must be bound to CHECKER_ONLY or PRODUCTION");
fi;
D317Mode:=D972_R07_SEVEN_CONTEXT_ROOF_PRESENTATION_CHECKER_ONLY_V1_MODE;;
if D317Mode<>"CHECKER_ONLY" and D317Mode<>"PRODUCTION" then
  Error("task317 driver: invalid MODE");
fi;

D317Checker:="crosscheck/check_d972_r07_seven_context_roof_presentation_v1.py";;
D317CheckerBytes:=157253;;
D317CheckerSHA:="001277d44dbbc2acd7e03c6ecb6c6419df84996ae188cbb4be7b18f7cfb56ca1";;
D317Receipt:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";;
D317CaptureManifest:="ci/in/d972_r07_seven_context_roof_presentation_v1.producer_capture.manifest.json";;
D317CaptureAttestation:="ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt";;
D317Task176Receipt:="ci/in/d972_r07_all_seven_extension_section_census_v1.json";;
D317Task176Manifest:="ci/in/d972_r07_all_seven_extension_section_census_v1.manifest.json";;
D317RawVerdict:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.raw_checker_verdict.json";;
D317Verdict:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.verdict.json";;
D317CheckerLog:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.checker.log";;
D317CheckerAttestation:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.checker.attestation.txt";;
D317CheckerTerminal:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.checker.terminal.txt";;
D317OK:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.ok";;
D317Shell:="ci/out/d972_r07_seven_context_roof_presentation_checker_only_v1.command.sh";;

D317ReceiptBytes:=31017244;;
D317ReceiptSHA:="d4bccb2f6443acde5ebe07c3648fc9a505315fd4b2eb00e6cdbad372fa9c5f4b";;
D317ReceiptSelf:="cdfd677f4d912232ad7d125bfec092905619e99f3d9ba9d6896614236443fec7";;
D317Rows:=6441;;
D317RowsSHA:="e00880c01bc96ba8f0549311f4955662668d74001ecf5c06097646dad4268950";;
D317Terminal:="ROOF_BRIDGE_ISOMORPHISM";;
D317CaptureRun:="33155653989";;
D317CaptureHead:="bed1d5e6b41477b8799f2a33a24e46f7800f9510";;
D317CaptureArtifactID:="9684074697";;
D317CaptureArtifactSHA:="adbd58fb887bce0b3be86ce1302447f7a1fd875607384ef39c159ba855b36840";;
D317CaptureManifestBytes:=986;;
D317CaptureManifestSHA:="34b2dba916afd90e9dec51c09e4cc0ec1bafd9e1423eb2b0b3d347bbe76fcd14";;
D317CaptureAttestationBytes:=576;;
D317CaptureAttestationSHA:="80e4372ee0ef3f2a64e6640cd833bcd8976fa7b5d76b592eec6617c50ee8c48f";;
D317Task176ReceiptBytes:=13649089;;
D317Task176ReceiptSHA:="715441d8ecb1b4bb39a51cf3df15f04d6179ee6adeafa5b925485dbbe91f7f41";;
D317Task176ManifestBytes:=349;;
D317Task176ManifestSHA:="de62e5e55a2e348a3cce297764f7ff4bfedc10ebe2545f22cbc1551f15e1adc1";;

D317CheckerPass:="R07_SEVEN_CONTEXT_ROOF_PRESENTATION_V1_CHECKER_PASS terminal=ROOF_BRIDGE_ISOMORPHISM rows=6441";;
D317OKExpected:=Concatenation(
  "R07_SEVEN_CONTEXT_ROOF_PRESENTATION_CHECKER_ONLY_V1_GHA_DRIVER_PASS mode=",
  D317Mode,
  " terminal=ROOF_BRIDGE_ISOMORPHISM process_count=1\n");;
D317RawVerdictExpected:="{\"accepted\":true,\"independent\":true,\"receipt_terminal\":\"ROOF_BRIDGE_ISOMORPHISM\",\"schema\":\"d972-r07-seven-context-roof-presentation/v1/crosscheck/v2\"}";;
D317VerdictBody:="{\"accepted\":true,\"independent\":true,\"receipt_bytes\":31017244,\"receipt_self_digest_sha256\":\"cdfd677f4d912232ad7d125bfec092905619e99f3d9ba9d6896614236443fec7\",\"receipt_sha256\":\"d4bccb2f6443acde5ebe07c3648fc9a505315fd4b2eb00e6cdbad372fa9c5f4b\",\"receipt_terminal\":\"ROOF_BRIDGE_ISOMORPHISM\",\"rows\":6441,\"schema\":\"d972-r07-seven-context-roof-presentation/v1/checker-only-verdict/v1\"}";;
D317VerdictBodySHA:=HexSHA256(D317VerdictBody);;
D317VerdictExpected:=Concatenation(D317VerdictBody{[1..Length(D317VerdictBody)-1]},"\",\"self_digest_sha256\":\"",D317VerdictBodySHA,"\"}");;
D317CheckerAttestationSchema:="d972-r07-seven-context-roof-presentation/v1/checker-attestation/v1";;
D317Estimate:="TASK317_CHECKER_ONLY_RESOURCE_ESTIMATE wall_seconds=14400 rss_bytes=8000000000 q0_states=1469664 q0_edges=2939328 presentation_rows=6441 gamma_operations=10000000 dag_nodes=10000000 serialized_bytes=2000000000 checkpoint_bytes=100000000 process_count=1 physical_process_count=1 task198_producer_invocations=0 receipt_parses_in_checker_process=1 independent_6441_row_checker_replay=1";;

D317CaptureManifestExpected:="{\"artifact_digest_sha256\":\"adbd58fb887bce0b3be86ce1302447f7a1fd875607384ef39c159ba855b36840\",\"artifact_id\":\"9684074697\",\"head\":\"bed1d5e6b41477b8799f2a33a24e46f7800f9510\",\"member\":\"d972_r07_seven_context_roof_presentation_v1.json\",\"member_bytes\":31017244,\"member_self_digest_sha256\":\"cdfd677f4d912232ad7d125bfec092905619e99f3d9ba9d6896614236443fec7\",\"member_sha256\":\"d4bccb2f6443acde5ebe07c3648fc9a505315fd4b2eb00e6cdbad372fa9c5f4b\",\"producer_log_bytes\":399,\"producer_log_sha256\":\"d0d025088bae5f418a6e586d3c926d08740697c0872c0bc0ca3506f0af787bd1\",\"producer_ok_file_bytes\":55,\"producer_ok_file_sha256\":\"21132c5d1dc58a8c56673089c8bf29b7a53f960d60fd4595cea0321e47ea89e7\",\"producer_terminal_file_bytes\":24,\"producer_terminal_file_sha256\":\"871dcf46449cf9e5313a6de0d5478d66813fa2879d185960b66f114cf91d5f3b\",\"rows_sha256\":\"e00880c01bc96ba8f0549311f4955662668d74001ecf5c06097646dad4268950\",\"run\":\"33155653989\",\"schema\":\"d972-r07-seven-context-roof-presentation/v1/producer-capture-authority/v1\"}";;
D317CaptureAttestationExpected:=Concatenation(
  "schema=d972-r07-seven-context-roof-presentation/v1/producer-capture-attestation/v1\n",
  "run=33155653989\n",
  "head=bed1d5e6b41477b8799f2a33a24e46f7800f9510\n",
  "artifact_id=9684074697\n",
  "artifact_digest_sha256=adbd58fb887bce0b3be86ce1302447f7a1fd875607384ef39c159ba855b36840\n",
  "member=d972_r07_seven_context_roof_presentation_v1.json\n",
  "receipt_bytes=31017244\n",
  "receipt_sha256=d4bccb2f6443acde5ebe07c3648fc9a505315fd4b2eb00e6cdbad372fa9c5f4b\n",
  "receipt_self_digest_sha256=cdfd677f4d912232ad7d125bfec092905619e99f3d9ba9d6896614236443fec7\n",
  "producer_terminal=ROOF_BRIDGE_ISOMORPHISM\n",
  "independent_checker=absent\n");;
D317Task176ManifestExpected:=Concatenation(
  "{\"artifact_id\":\"9635036013\",\"head\":\"0533e42019c9f67f6cec3d1566152db17b903836\",\"member\":\"d972_r07_all_seven_extension_section_census_v1.json\",\"member_bytes\":13649089,\"member_sha256\":\"715441d8ecb1b4bb39a51cf3df15f04d6179ee6adeafa5b925485dbbe91f7f41\",\"run\":\"33044121344\",\"zip_sha256\":\"250e25c992cbe8562f59fb808a8b0d86a7b54fdb750a57f2b1cd1c6cd0c89912\"}","\n");;

## The normalized checker cone is copied from the current independent
## checker, plus the checker itself and its two checker-only roots omitted
## from that normalized cone.  No task198 producer path is included.
D317Cone:=[
  ["ci/b345_157ee_artifacts_32359956713/d972_b345_joint_kernel_qstar_closure_v1.json",2166036,"1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df"],
  ["ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json",231570,"3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"],
  ["crosscheck/check_d972_r07_all_seven_extension_section_census_v1.py",84980,"4e6b97aa315fdccb4250de21e99dd78302477b90fd420215de6c6bea7d1fa695"],
  ["crosscheck/check_d972_r07_all_seven_raw_bridge_preflight_v1.py",88503,"0b45c3daa1db6cad63d434170c65d0dbfa928efc51543b881dc0aa2e3a0f1fce"],
  ["crosscheck/check_d972_r07_full_e4_orbit_preflight_v7.py",12423,"e3917ec05b95b8996e3a5cec1cc2bfde51c3ed8c6972175fd9be9e1178205c23"],
  ["crosscheck/check_d972_r07_positive_common_word_colgen_v1.py",73780,"de1d821c26cfc24c8069258ed1f19567358c86705dbc99103fff05a98d164c1d"],
  [D317Checker,D317CheckerBytes,D317CheckerSHA],
  ["search/certs/d972_r07_full_e4_orbit_preflight_v7_20260827.json",45246709,"86c6f3a72a3f852a1be7c5323bf72c7ad987377fd5483b6e32528fe263e290ff"],
  ["search/certs/d972_r07_seven_context_roof_presentation_selftest_v1_20260828.json",1605,"fb31f6a0be2f2f5b530c6fe99796476ea16edb72fe7ddc192323995f2ae55ce7"],
  ["search/check_d972_b345_joint_kernel_qstar_closure_v1.py",47661,"9e721634d1f16be806e315eec263ec272bc023587f862703c094b7dd37c0111f"],
  ["search/check_d972_b345_joint_kernel_qstar_closure_v2.py",5942,"5c3b03af26a47f00fbfbd8484e17c591c5399ac708e566506d726d5dbd03ba88"],
  ["search/check_d972_b345_seedspan_triple4_v1.py",574347,"ef5125e3b7e328ce8aa8cfd4c36d0937e28f44a480188fcd4ed01a37eb80b981"],
  ["search/check_d972_r07_616_to_760_commutator_affine_rhs_v3.py",33409,"f8c7fc7f5b5bbfffa0cf147a59313981c5a4b2c6c00504a9f773029097fdde5f"],
  ["search/d972_b345_full_d2_dual_correlation_v1.py",78832,"6903b745be2c005c573d7a368beb826d5f411f0f4a353eeedf3a8cccbc9fde52"],
  ["search/d972_b345_full_d2_dual_correlation_v2.py",42449,"6557bcfea70c0846158951fafe3d6ef8790479a5c7010db896ed76540dd5ae5f"],
  ["search/d972_b345_joint_kernel_qstar_closure_gha_driver_v2.g",3912,"8ff80ba97f3801daf28ad61b19d2f0a01572a5720c13578f11c56bf0d7ad26e7"],
  ["search/d972_b345_joint_kernel_qstar_closure_v1.py",67945,"06ba6cf361957db3e339d48d14b3d4fbc689de9642e3f96273fbe8f3160e76dc"],
  ["search/d972_b345_seedspan_triple4_v1.py",535219,"fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"],
  ["search/d972_b345_target6_dual_colgen_v2.py",444497,"b361dc5e7b025bb7efe3507b145e5480c6c67dfecc2e712134a8d521585e73c7"],
  ["search/d972_b345_triple_cube_raw_lambda_census_v1.py",126942,"d4a290984ae8a93b6959f06d20c1de037b2814707778fba03c59ac87b2f736db"],
  ["search/d972_r07_all_seven_extension_section_census_gha_driver_v1.g",15929,"1c6dc7f10d9b27092c2441a274ff74726d8899599ac10c2b8cc47cb59da02995"],
  ["search/d972_r07_all_seven_extension_section_census_v1.py",66109,"878cf1d8d44e74a993309ed1c613c9fc57eb62fd2da48a30fd8797ff4b19af3b"],
  ["search/d972_r07_all_seven_raw_bridge_preflight_gha_driver_v1.g",22052,"919e7a9efe7385444c480203dc51525873e770236777dd61e2f6fc1ef22de494"],
  ["search/d972_r07_all_seven_raw_bridge_preflight_v1.py",60306,"1e0a65f5182157bb928638c2c9a71d475b3b788a6694ee4ded09f5a0ffd38cfa"],
  ["search/d972_r07_full_e4_joint_orbit_preflight_v7.py",21918,"92701bb1ed84de9b9aa0fb8a986197f76b86e1f42af83ee18319700be0647eed"],
  ["search/d972_r07_positive_common_word_colgen_gha_driver_v1.g",12872,"48f95b79cfea29d54f539f25c649465599aac081d647e7ab87d851a2695aa97b"],
  ["search/d972_r07_positive_common_word_colgen_v1.py",123870,"47116826e1b94750fa5eaa0c577586aeaec23a476c5f004fc0d5ea83892845c7"],
  ["sol/audit_r07_all_seven_bridge_checkpoint_v123.md",5017,"272aabc882599031c4da0472f8f2340043b32571e8e05ecaa58fc5ad1c6a31ac"],
  ["sol/luna_reply_157ee_b345_joint_kernel_qstar_closure.md",4118,"53f20c2cb1395b8ff59ee961e1d5a14d55156a488eb6fa49edefed5dd7619eee"],
  ["sol/luna_reply_173_r07_all_seven_raw_bridge_inventory_v1.md",24283,"189a642fc8654f163b0b7964b75043ea393cac31a0b56b84ae0fddf2f73c3695"],
  ["sol/luna_reply_174_r07_target6_context_image_census_v1.md",13224,"516d15d4ad73e9e2d8e564789e856224c35a30a235e46e87ad857cb20470b49f"],
  ["sol/luna_task_157ee_b345_joint_kernel_qstar_closure.md",11226,"64a32c0b7e3d4efc41ddb8e0e7036282b0b5430d9ab46bbfe125b588478a95d4"],
  ["sol/luna_task_175_r07_all_seven_raw_bridge_preflight_v1.md",8584,"5d0d8e006c6a752e5a525b188c9d95ba0c858aa69147432e639fe3e735ffefee"],
  ["sol/luna_task_175b_r07_all_seven_raw_bridge_implementation_repair.md",5136,"a41f2446fd1c9f0bd60a7189db682784f4e69e24e8958f7c4505cd1eb9741836"],
  ["sol/luna_task_176_r07_all_seven_extension_section_census_v1.md",7054,"a1778c17c33e42880a6dd0c2480303a13702cb38950cf836a4ca9d8cca6fa332"],
  ["sol/luna_task_179_r07_positive_common_word_colgen_v1.md",13105,"f97870ec0243b2c399928bcef4f89134f1cd41f15869cc88e3ba7d9dc6956a73"],
  ["sol/proof_pb3_two_relator_presentation_equality_v121.md",5762,"efd51ee51d496543e359704349877523a9d5d4aea686aee97e33c00dd6b84bd5"],
  ["sol/proof_pb4_eleven_relator_presentation_equality_v108.md",6742,"4a228f2b055fae7657ac5ca5b2e242eb05afcb04f6fb75ae79e9e776b3bca42f"],
  ["sol/proof_r07_actual_singleton_coarse_inverse_selector_v142.md",4942,"5f0fffe64b729a8e44643ce86e9d588ef96cbe199ef8ca03741c712c2b162ee8"],
  ["sol/proof_r07_actual_weighted_support_hitting_selector_v143.md",5253,"aae57d5481d7e649d449b58d06ade2d9cbf90fa48d50a8ae43650da5243cf259"],
  ["sol/proof_r07_all_seven_extension_section_orbit_reduction_v125.md",8545,"b82c81e0a053658fdb48cbb4d3054a094a57a81b2fd5d0153bcd0735ef4852b3"],
  ["sol/proof_r07_cubic_moment_resource_cap_erratum_v138.md",6371,"9dc94b6de5120e54f3b5a5324fb58a24646ad5917b3bd85c36162af29aa86456"],
  ["sol/proof_r07_e3_context_kernel_retraction_bridge_v122.md",7939,"daadae2bed6a91ded8d3f1abec4d2fb6d379b80706f6387fa12abfd8f29e1348"],
  ["sol/proof_r07_full_e4_seven_evaluation_orbit_selector_v110.md",12136,"dd0b75d6dc85229405a3a95e3631a709aa40a0ad21f2c17b96106dae2c7989dc"],
  ["sol/proof_r07_positive_only_common_word_colgen_v140.md",10073,"6d388a74c75d55d215b0035496c451aa9de5bbc7a8248c277e76021092b8562b"],
  ["sol/proof_r07_q4_q0_noncontiguous_deletion_layout_v135.md",4539,"75c511a765ad88ec1aa72c63a0d1965ac85724695d743cbf00350572a884cf67"],
  ["sol/proof_r07_witness_first_fibre_dovetail_selector_v139.md",8310,"62e2160348db38eca1570b2ca6eb8934b885569f4e8cfb276a91b98c9b983920"]
];;

D317Read:=function(path,label)
  local raw;
  raw:=StringFile(path);;
  if raw=fail or Length(raw)=0 then
    Error("task317 driver: missing ",label," ",path);
  fi;
  return raw;
end;;

D317Count:=function(raw,needle)
  local count,at;
  if Length(needle)=0 then Error("task317 driver: empty count needle"); fi;
  count:=0;;
  at:=PositionSublist(raw,needle);;
  while at<>fail do
    count:=count+1;;
    at:=PositionSublist(raw,needle,at+1);;
  od;
  return count;
end;;

D317Pin:=function(row)
  local raw;
  raw:=D317Read(row[1],"dependency pin");;
  if Length(raw)<>row[2] or HexSHA256(raw)<>row[3] then
    Error("task317 driver: dependency pin drift ",row[1]);
  fi;
  return true;
end;;

D317ExactPath:=function(path,expected,label)
  if path<>expected or Length(path)=0 or path[1]='/' or
     PositionSublist(path,"\\")<>fail or
     PositionSublist(path,"..")<>fail or
     PositionSublist(path,":")<>fail or
     PositionSublist(path,"\n")<>fail or
     PositionSublist(path,"\r")<>fail then
    Error("task317 driver: noncanonical ",label," path");
  fi;
  return true;
end;;

D317StagePin:=function(path,expected,bytes,sha,label)
  local raw;
  D317ExactPath(path,expected,label);;
  raw:=D317Read(path,label);;
  if Length(raw)<>bytes or HexSHA256(raw)<>sha then
    Error("task317 driver: staged pin drift ",label);
  fi;
  return raw;
end;;

D317RejectOwned:=function(paths)
  local path;
  if Length(paths)<>Length(Set(paths)) then
    Error("task317 driver: duplicate owned path");
  fi;
  for path in paths do
    if IsExistingFile(path) then
      Error("task317 driver: stale owned output ",path);
    fi;
  od;
end;;

D317ShellQuote:=function(path)
  if PositionSublist(path,"'")<>fail or
     PositionSublist(path,"\n")<>fail or
     PositionSublist(path,"\r")<>fail then
    Error("task317 driver: unsafe shell path");
  fi;
  return Concatenation("'",path,"'");
end;;

D317ConePaths:=List(D317Cone,row->row[1]);;
if Length(D317Cone)<>47 or Length(Set(D317ConePaths))<>47 then
  Error("task317 driver: incomplete or duplicate dependency cone");
fi;
for D317Row in D317Cone do D317Pin(D317Row);; od;

D317ReceiptRaw:=D317StagePin(D317Receipt,D317Receipt,D317ReceiptBytes,
                             D317ReceiptSHA,"captured receipt");;
D317CaptureManifestRaw:=D317StagePin(D317CaptureManifest,D317CaptureManifest,
                                     D317CaptureManifestBytes,
                                     D317CaptureManifestSHA,
                                     "capture manifest");;
D317CaptureAttestationRaw:=D317StagePin(D317CaptureAttestation,
                                        D317CaptureAttestation,
                                        D317CaptureAttestationBytes,
                                        D317CaptureAttestationSHA,
                                        "producer attestation");;
if D317CaptureManifestRaw<>D317CaptureManifestExpected then
  Error("task317 driver: capture manifest is not exact canonical authority");
fi;
if D317CaptureAttestationRaw<>D317CaptureAttestationExpected then
  Error("task317 driver: producer attestation is not exact");
fi;
if D317Count(D317ReceiptRaw,"\"schema\":\"d972-r07-seven-context-roof-presentation/v1\"")<>1 or
   D317Count(D317ReceiptRaw,"\"status\":\"COMPLETE\"")<1 or
   D317Count(D317ReceiptRaw,"\"terminal\":\"ROOF_BRIDGE_ISOMORPHISM\"")<>1 or
   D317Count(D317ReceiptRaw,"\"row_count\":6441")<1 or
   D317Count(D317ReceiptRaw,Concatenation("\"rows_sha256\":\"",D317RowsSHA,"\""))<1 or
   D317Count(D317ReceiptRaw,Concatenation("\"self_digest_sha256\":\"",D317ReceiptSelf,"\""))<>1 then
  Error("task317 driver: captured receipt envelope gate");
fi;

D317Task176ReceiptRaw:=D317StagePin(D317Task176Receipt,D317Task176Receipt,
                                    D317Task176ReceiptBytes,
                                    D317Task176ReceiptSHA,
                                    "task176 receipt");;
D317Task176ManifestRaw:=D317StagePin(D317Task176Manifest,D317Task176Manifest,
                                     D317Task176ManifestBytes,
                                     D317Task176ManifestSHA,
                                     "task176 manifest");;
if D317Task176ManifestRaw<>D317Task176ManifestExpected then
  Error("task317 driver: task176 manifest is not exact");
fi;
if D317Count(D317Task176ReceiptRaw,
             "\"schema\":\"d972-r07-all-seven-extension-section-census/v1\"")<>1 or
   D317Count(D317Task176ReceiptRaw,"\"status\":\"COMPLETE\"")<1 then
  Error("task317 driver: task176 production input gate");
fi;

D317Owned:=[D317RawVerdict,D317Verdict,D317CheckerLog,
            D317CheckerAttestation,D317CheckerTerminal,D317OK,D317Shell];;
D317RejectOwned(D317Owned);;
if not IsDirectoryPath("ci/out") then
  if CreateDir("ci/out")=fail then Error("task317 driver: cannot create ci/out"); fi;
fi;
if not IsDirectoryPath("ci/out") then Error("task317 driver: ci/out is not a directory"); fi;

D317ShellStream:=OutputTextFile(D317Shell,false);;
if D317ShellStream=fail then Error("task317 driver: shell output open"); fi;
SetPrintFormattingStatus(D317ShellStream,false);;
PrintTo(D317ShellStream,"#!/usr/bin/env bash\nset -euo pipefail\n");
PrintTo(D317ShellStream,"command -v python3 >/dev/null\ncommand -v sha256sum >/dev/null\n");
PrintTo(D317ShellStream,"command -v awk >/dev/null\ncommand -v grep >/dev/null\n");
PrintTo(D317ShellStream,"command -v tr >/dev/null\ncommand -v wc >/dev/null\n");
PrintTo(D317ShellStream,"command -v find >/dev/null\n");
PrintTo(D317ShellStream,"d317_checker_source_path=",D317ShellQuote(D317Checker),"\n");
PrintTo(D317ShellStream,"d317_receipt=",D317ShellQuote(D317Receipt),"\n");
PrintTo(D317ShellStream,"d317_capture_manifest=",D317ShellQuote(D317CaptureManifest),"\n");
PrintTo(D317ShellStream,"d317_capture_attestation=",D317ShellQuote(D317CaptureAttestation),"\n");
PrintTo(D317ShellStream,"d317_task176_receipt=",D317ShellQuote(D317Task176Receipt),"\n");
PrintTo(D317ShellStream,"d317_task176_manifest=",D317ShellQuote(D317Task176Manifest),"\n");
PrintTo(D317ShellStream,"d317_raw_verdict=",D317ShellQuote(D317RawVerdict),"\n");
PrintTo(D317ShellStream,"d317_verdict_path=",D317ShellQuote(D317Verdict),"\n");
PrintTo(D317ShellStream,"d317_checker_log=",D317ShellQuote(D317CheckerLog),"\n");
PrintTo(D317ShellStream,"d317_checker_attestation=",D317ShellQuote(D317CheckerAttestation),"\n");
PrintTo(D317ShellStream,"d317_checker_terminal=",D317ShellQuote(D317CheckerTerminal),"\n");
PrintTo(D317ShellStream,"d317_ok=",D317ShellQuote(D317OK),"\n");
PrintTo(D317ShellStream,"d317_receipt_bytes='31017244'\n");
PrintTo(D317ShellStream,"d317_receipt_sha='",D317ReceiptSHA,"'\n");
PrintTo(D317ShellStream,"d317_receipt_self='",D317ReceiptSelf,"'\n");
PrintTo(D317ShellStream,"d317_task176_receipt_bytes='13649089'\n");
PrintTo(D317ShellStream,"d317_task176_receipt_sha='",D317Task176ReceiptSHA,"'\n");
PrintTo(D317ShellStream,"d317_capture_manifest_bytes='986'\n");
PrintTo(D317ShellStream,"d317_capture_manifest_sha='",D317CaptureManifestSHA,"'\n");
PrintTo(D317ShellStream,"d317_capture_attestation_bytes='576'\n");
PrintTo(D317ShellStream,"d317_capture_attestation_sha='",D317CaptureAttestationSHA,"'\n");
PrintTo(D317ShellStream,"d317_seconds='14400'\n");
PrintTo(D317ShellStream,"d317_rss_bytes='8000000000'\n");
PrintTo(D317ShellStream,"d317_q0_states='1469664'\n");
PrintTo(D317ShellStream,"d317_q0_edges='2939328'\n");
PrintTo(D317ShellStream,"d317_presentation_rows='6441'\n");
PrintTo(D317ShellStream,"d317_gamma_operations='10000000'\n");
PrintTo(D317ShellStream,"d317_dag_nodes='10000000'\n");
PrintTo(D317ShellStream,"d317_serialized_bytes='2000000000'\n");
PrintTo(D317ShellStream,"d317_checkpoint_bytes='100000000'\n");
PrintTo(D317ShellStream,"d317_process_count='1'\n");
PrintTo(D317ShellStream,"d317_physical_process_count='1'\n");
PrintTo(D317ShellStream,"d317_producer_invocations='0'\n");
PrintTo(D317ShellStream,"d317_receipt_parses='1'\n");
PrintTo(D317ShellStream,"d317_checker_replays='1'\n");
PrintTo(D317ShellStream,"d317_checker_pass=",D317ShellQuote(D317CheckerPass),"\n");
PrintTo(D317ShellStream,"d317_expected_raw=",D317ShellQuote(D317RawVerdictExpected),"\n");
PrintTo(D317ShellStream,"d317_verdict_body=",D317ShellQuote(D317VerdictBody),"\n");
PrintTo(D317ShellStream,"d317_run_id=\"${GITHUB_RUN_ID:-}\"\n");
PrintTo(D317ShellStream,"d317_head_sha=\"${GITHUB_SHA:-}\"\n");
PrintTo(D317ShellStream,"test -n \"$d317_run_id\"\ntest -n \"$d317_head_sha\"\n");
PrintTo(D317ShellStream,"case \"$d317_run_id\" in *[!0123456789]*) exit 1 ;; esac\n");
PrintTo(D317ShellStream,"test \"${#d317_head_sha}\" -eq 40\n");
PrintTo(D317ShellStream,"case \"$d317_head_sha\" in *[!0123456789abcdefABCDEF]*) exit 1 ;; esac\n");
PrintTo(D317ShellStream,"if [ -d ci/in ]; then\n");
PrintTo(D317ShellStream,"  d317_bad_inputs=\"$(find ci/in -mindepth 1 -maxdepth 1 -printf '%f\\n' | awk '$0 ~ /^d972_r07_seven_context_roof_presentation_v1/ && $0 != \"d972_r07_seven_context_roof_presentation_v1.json\" && $0 != \"d972_r07_seven_context_roof_presentation_v1.producer_capture.manifest.json\" && $0 != \"d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt\" {bad=1} END {exit bad}')\"\n");
PrintTo(D317ShellStream,"  test -z \"$d317_bad_inputs\"\nfi\n");
PrintTo(D317ShellStream,"if [ -d ci/out ]; then\n");
PrintTo(D317ShellStream,"  d317_bad_outputs=\"$(find ci/out -mindepth 1 -maxdepth 1 -printf '%f\\n' | awk '$0 ~ /^d972_r07_seven_context_roof_presentation_checker_only_v1/ && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.raw_checker_verdict.json\" && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.verdict.json\" && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.checker.log\" && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.checker.attestation.txt\" && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.checker.terminal.txt\" && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.ok\" && $0 != \"d972_r07_seven_context_roof_presentation_checker_only_v1.command.sh\" {bad=1} END {exit bad}')\"\n");
PrintTo(D317ShellStream,"  test -z \"$d317_bad_outputs\"\nfi\n");
PrintTo(D317ShellStream,"for d317_stale in \"$d317_raw_verdict\" \"$d317_verdict_path\" \"$d317_checker_log\" \"$d317_checker_attestation\" \"$d317_checker_terminal\" \"$d317_ok\"; do test ! -e \"$d317_stale\"; test ! -L \"$d317_stale\"; done\n");
PrintTo(D317ShellStream,"mkdir -p ci/out\n");
PrintTo(D317ShellStream,"for d317_input in \"$d317_receipt\" \"$d317_capture_manifest\" \"$d317_capture_attestation\" \"$d317_task176_receipt\" \"$d317_task176_manifest\"; do test -f \"$d317_input\"; test ! -L \"$d317_input\"; done\n");
PrintTo(D317ShellStream,"test \"$(wc -c < \"$d317_receipt\" | tr -d '[:space:]')\" = \"$d317_receipt_bytes\"\n");
PrintTo(D317ShellStream,"test \"$(sha256sum \"$d317_receipt\" | awk '{print $1}')\" = \"$d317_receipt_sha\"\n");
PrintTo(D317ShellStream,"test \"$(wc -c < \"$d317_capture_manifest\" | tr -d '[:space:]')\" = \"$d317_capture_manifest_bytes\"\n");
PrintTo(D317ShellStream,"test \"$(sha256sum \"$d317_capture_manifest\" | awk '{print $1}')\" = \"$d317_capture_manifest_sha\"\n");
PrintTo(D317ShellStream,"test \"$(wc -c < \"$d317_capture_attestation\" | tr -d '[:space:]')\" = \"$d317_capture_attestation_bytes\"\n");
PrintTo(D317ShellStream,"test \"$(sha256sum \"$d317_capture_attestation\" | awk '{print $1}')\" = \"$d317_capture_attestation_sha\"\n");
PrintTo(D317ShellStream,"test \"$(wc -c < \"$d317_task176_receipt\" | tr -d '[:space:]')\" = \"$d317_task176_receipt_bytes\"\n");
PrintTo(D317ShellStream,"test \"$(sha256sum \"$d317_task176_receipt\" | awk '{print $1}')\" = \"$d317_task176_receipt_sha\"\n");
PrintTo(D317ShellStream,"printf '%s\\n' \"TASK317_CHECKER_ONLY_RESOURCE_ESTIMATE wall_seconds=${d317_seconds} rss_bytes=${d317_rss_bytes} q0_states=${d317_q0_states} q0_edges=${d317_q0_edges} presentation_rows=${d317_presentation_rows} gamma_operations=${d317_gamma_operations} dag_nodes=${d317_dag_nodes} serialized_bytes=${d317_serialized_bytes} checkpoint_bytes=${d317_checkpoint_bytes} process_count=${d317_process_count} physical_process_count=${d317_physical_process_count} task198_producer_invocations=${d317_producer_invocations} receipt_parses_in_checker_process=${d317_receipt_parses} independent_6441_row_checker_replay=${d317_checker_replays}\"\n");
PrintTo(D317ShellStream,"if ! python3 -u -B \"$d317_checker_source_path\" --receipt \"$d317_receipt\" --verdict \"$d317_raw_verdict\" --task176-receipt \"$d317_task176_receipt\" --seconds \"$d317_seconds\" --rss-bytes \"$d317_rss_bytes\" --q0-states \"$d317_q0_states\" --q0-edges \"$d317_q0_edges\" --presentation-rows \"$d317_presentation_rows\" --gamma-operations \"$d317_gamma_operations\" --dag-nodes \"$d317_dag_nodes\" --serialized-bytes \"$d317_serialized_bytes\" --checkpoint-bytes \"$d317_checkpoint_bytes\" > \"$d317_checker_log\" 2>&1; then cat \"$d317_checker_log\" >&2 || true; exit 1; fi\n");
PrintTo(D317ShellStream,"test \"$(wc -l < \"$d317_checker_log\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"$d317_checker_pass\" \"$d317_checker_log\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(wc -c < \"$d317_raw_verdict\" | tr -d '[:space:]')\" -eq 150\n");
PrintTo(D317ShellStream,"test \"$(sha256sum \"$d317_raw_verdict\" | awk '{print $1}')\" = 'ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de'\n");
PrintTo(D317ShellStream,"test \"$(cat \"$d317_raw_verdict\")\" = \"$d317_expected_raw\"\n");
PrintTo(D317ShellStream,"d317_body_sha=\"$(printf '%s' \"$d317_verdict_body\" | sha256sum | awk '{print $1}')\"\n");
PrintTo(D317ShellStream,"d317_verdict_value=\"${d317_verdict_body%?},\\\"self_digest_sha256\\\":\\\"${d317_body_sha}\\\"}\"\n");
PrintTo(D317ShellStream,"printf '%s' \"$d317_verdict_value\" > \"$d317_verdict_path\"\n");
PrintTo(D317ShellStream,"test \"$(wc -c < \"$d317_verdict_path\" | tr -d '[:space:]')\" -gt 0\n");
PrintTo(D317ShellStream,"d317_verdict_bytes=\"$(wc -c < \"$d317_verdict_path\" | tr -d '[:space:]')\"\n");
PrintTo(D317ShellStream,"d317_verdict_sha=\"$(sha256sum \"$d317_verdict_path\" | awk '{print $1}')\"\n");
PrintTo(D317ShellStream,"printf '%s\\n' \"$d317_checker_pass\" > \"$d317_checker_terminal\"\n");
PrintTo(D317ShellStream,"test \"$(wc -l < \"$d317_checker_terminal\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"$d317_checker_pass\" \"$d317_checker_terminal\")\" -eq 1\n");
PrintTo(D317ShellStream,"{\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"schema=",D317CheckerAttestationSchema,"\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"run_id=${d317_run_id}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"head_sha=${d317_head_sha}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"checker_source_path=${d317_checker_source_path}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'checker_source_bytes=157253'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'checker_source_sha256=",D317CheckerSHA,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"verdict_path=${d317_verdict_path}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"verdict_bytes=${d317_verdict_bytes}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"verdict_sha256=${d317_verdict_sha}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' \"receipt_path=${d317_receipt}\"\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'receipt_bytes=31017244'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'receipt_sha256=",D317ReceiptSHA,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'receipt_self_digest_sha256=",D317ReceiptSelf,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'producer_capture_run=",D317CaptureRun,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'producer_capture_head=",D317CaptureHead,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'producer_capture_artifact_id=",D317CaptureArtifactID,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'producer_capture_artifact_digest_sha256=",D317CaptureArtifactSHA,"'\n");
PrintTo(D317ShellStream,"  printf '%s\\n' 'terminal=ROOF_BRIDGE_ISOMORPHISM'\n");
PrintTo(D317ShellStream,"} > \"$d317_checker_attestation\"\n");
PrintTo(D317ShellStream,"test \"$(wc -l < \"$d317_checker_attestation\")\" -eq 18\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"schema=",D317CheckerAttestationSchema,"\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"run_id=${d317_run_id}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"head_sha=${d317_head_sha}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"checker_source_path=${d317_checker_source_path}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'checker_source_bytes=157253' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'checker_source_sha256=",D317CheckerSHA,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"verdict_path=${d317_verdict_path}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"verdict_bytes=${d317_verdict_bytes}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"verdict_sha256=${d317_verdict_sha}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc \"receipt_path=${d317_receipt}\" \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'receipt_bytes=31017244' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'receipt_sha256=",D317ReceiptSHA,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'receipt_self_digest_sha256=",D317ReceiptSelf,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'producer_capture_run=",D317CaptureRun,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'producer_capture_head=",D317CaptureHead,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'producer_capture_artifact_id=",D317CaptureArtifactID,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'producer_capture_artifact_digest_sha256=",D317CaptureArtifactSHA,"' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"test \"$(grep -Fxc 'terminal=ROOF_BRIDGE_ISOMORPHISM' \"$d317_checker_attestation\")\" -eq 1\n");
PrintTo(D317ShellStream,"d317_final_pass=",D317ShellQuote(Concatenation(
  "R07_SEVEN_CONTEXT_ROOF_PRESENTATION_CHECKER_ONLY_V1_GHA_DRIVER_PASS mode=",
  D317Mode,
  " terminal=ROOF_BRIDGE_ISOMORPHISM process_count=1")),"\n");
PrintTo(D317ShellStream,"printf '%s\\n' \"$d317_final_pass\" > \"$d317_ok\"\n");
CloseStream(D317ShellStream);;

D317ShellRaw:=D317Read(D317Shell,"generated shell");;
if D317Count(D317ShellRaw,"\\\n")<>0 then
  Error("task317 driver: generated shell contains GAP continuation");
fi;
if D317Count(D317ShellRaw,D317Checker)<>1 or
   D317Count(D317ShellRaw,"python3 -u -B")<>1 or
   D317Count(D317ShellRaw,"--seconds \"$d317_seconds\"")<>1 or
   D317Count(D317ShellRaw,"--rss-bytes \"$d317_rss_bytes\"")<>1 or
   D317Count(D317ShellRaw,"--q0-states \"$d317_q0_states\"")<>1 or
   D317Count(D317ShellRaw,"--q0-edges \"$d317_q0_edges\"")<>1 or
   D317Count(D317ShellRaw,"--presentation-rows \"$d317_presentation_rows\"")<>1 or
   D317Count(D317ShellRaw,"--gamma-operations \"$d317_gamma_operations\"")<>1 or
   D317Count(D317ShellRaw,"--dag-nodes \"$d317_dag_nodes\"")<>1 or
   D317Count(D317ShellRaw,"--serialized-bytes \"$d317_serialized_bytes\"")<>1 or
   D317Count(D317ShellRaw,"--checkpoint-bytes \"$d317_checkpoint_bytes\"")<>1 or
   D317Count(D317ShellRaw,"task198_producer_invocations=")<>1 or
   D317Count(D317ShellRaw,"receipt_parses_in_checker_process=")<>1 or
   D317Count(D317ShellRaw,"independent_6441_row_checker_replay=")<>1 then
  Error("task317 driver: generated shell static shape");
fi;

Exec(Concatenation("bash ",D317Shell));;

D317CheckerLogRaw:=D317Read(D317CheckerLog,"checker log");;
D317RawVerdictRaw:=D317Read(D317RawVerdict,"raw checker verdict");;
D317VerdictRaw:=D317Read(D317Verdict,"enriched verdict");;
D317CheckerTerminalRaw:=D317Read(D317CheckerTerminal,"checker terminal");;
D317CheckerAttestationRaw:=D317Read(D317CheckerAttestation,
                                      "checker attestation");;
D317OKRaw:=D317Read(D317OK,"final sentinel");;
if D317CheckerLogRaw<>Concatenation(D317CheckerPass,"\n") or
   D317RawVerdictRaw<>D317RawVerdictExpected or
   D317VerdictRaw<>D317VerdictExpected or
   D317CheckerTerminalRaw<>Concatenation(D317CheckerPass,"\n") then
  Error("task317 driver: checker positive envelope mismatch");
fi;
if D317Count(D317VerdictRaw,"\"accepted\":true")<>1 or
   D317Count(D317VerdictRaw,"\"independent\":true")<>1 or
   D317Count(D317VerdictRaw,"\"receipt_bytes\":31017244")<>1 or
   D317Count(D317VerdictRaw,Concatenation("\"receipt_sha256\":\"",D317ReceiptSHA,"\""))<>1 or
   D317Count(D317VerdictRaw,Concatenation("\"receipt_self_digest_sha256\":\"",D317ReceiptSelf,"\""))<>1 or
   D317Count(D317VerdictRaw,"\"receipt_terminal\":\"ROOF_BRIDGE_ISOMORPHISM\"")<>1 or
   D317Count(D317VerdictRaw,"\"rows\":6441")<>1 or
   D317Count(D317VerdictRaw,"\"self_digest_sha256\":\"")<>1 then
  Error("task317 driver: enriched verdict boundary");
fi;
if D317Count(D317CheckerAttestationRaw,
             Concatenation("schema=",D317CheckerAttestationSchema))<>1 or
   D317Count(D317CheckerAttestationRaw,"run_id=")<>1 or
   D317Count(D317CheckerAttestationRaw,"head_sha=")<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("checker_source_path=",D317Checker))<>1 or
   D317Count(D317CheckerAttestationRaw,"checker_source_bytes=157253")<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("checker_source_sha256=",D317CheckerSHA))<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("verdict_path=",D317Verdict))<>1 or
   D317Count(D317CheckerAttestationRaw,"verdict_bytes=")<>1 or
   D317Count(D317CheckerAttestationRaw,"verdict_sha256=")<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("receipt_path=",D317Receipt))<>1 or
   D317Count(D317CheckerAttestationRaw,"receipt_bytes=31017244")<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("receipt_sha256=",D317ReceiptSHA))<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("receipt_self_digest_sha256=",D317ReceiptSelf))<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("producer_capture_run=",D317CaptureRun))<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("producer_capture_head=",D317CaptureHead))<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("producer_capture_artifact_id=",D317CaptureArtifactID))<>1 or
   D317Count(D317CheckerAttestationRaw,
             Concatenation("producer_capture_artifact_digest_sha256=",D317CaptureArtifactSHA))<>1 or
   D317Count(D317CheckerAttestationRaw,"terminal=ROOF_BRIDGE_ISOMORPHISM")<>1 or
   Length(D317CheckerAttestationRaw)<>Length(D317CheckerAttestationRaw{[1..Length(D317CheckerAttestationRaw)-1]})+1 then
  Error("task317 driver: checker attestation boundary");
fi;
if D317OKRaw<>D317OKExpected or
   D317Count(D317OKRaw,"R07_SEVEN_CONTEXT_ROOF_PRESENTATION_CHECKER_ONLY_V1_GHA_DRIVER_PASS")<>1 or
   D317Count(D317OKRaw,"terminal=ROOF_BRIDGE_ISOMORPHISM")<>1 or
   D317Count(D317OKRaw,"process_count=1")<>1 or
   D317OKRaw[Length(D317OKRaw)]<>'\n' then
  Error("task317 driver: final sentinel boundary");
fi;
Print(D317Estimate,"\n");
Print("R07_SEVEN_CONTEXT_ROOF_PRESENTATION_CHECKER_ONLY_V1_GHA_DRIVER_PASS mode=",
      D317Mode," terminal=ROOF_BRIDGE_ISOMORPHISM process_count=1\n");

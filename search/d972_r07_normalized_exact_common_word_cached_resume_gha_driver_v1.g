#############################################################################
## Task295 task192 sealed-checkpoint resume transport driver v1.
## ASCII only. This driver transports bytes; it does not alter the math engine.
#############################################################################
D295Driver:="search/d972_r07_normalized_exact_common_word_cached_resume_gha_driver_v1.g";;
D295Schema:="d972-r07-normalized-exact-cached-colgen/resume-transport/v1";;
D295Version:="task295-v1";;
D295Zip:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.zip";;
D295Manifest:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.manifest.json";;
D295Member:="d972_r07_normalized_exact_common_word_cached_v3.json.checkpoint.json";;
D295ResumeInput:="ci/resume/task192_run33149728601_checkpoint.json";;
D295Producer:="search/d972_r07_normalized_exact_common_word_cached_v3.py";;
D295Checker:="crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py";;
D295SerialDriver:="search/d972_r07_normalized_exact_common_word_cached_gha_driver_v3.g";;
D295Receipt:="ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json";;
D295Checkpoint:="ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json.checkpoint.json";;
D295ProducerLog:="ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.producer.log";;
D295CheckerLog:="ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.checker.log";;
D295Shell:="ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.sh";;
D295OK:="ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.ok";;
D295ExtractMarker:=Concatenation(
  "TASK295_EXTRACT_PASS member=",D295Member,
  " bytes=86368039 sha256=c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab");;
D295Sentinel:="R07_TASK192_CHECKPOINT_RESUME_TRANSPORT_V1_SENTINEL";;
D295Common:="R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_COMMON_WORD";;
D295ProducerTerminal:="R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_PRODUCER_TERMINAL";;
D295CheckerPass:="R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_CHECKER_PASS";;

if not IsExistingFile(D295Driver) or
   D295Schema<>"d972-r07-normalized-exact-cached-colgen/resume-transport/v1" or
   D295Version<>"task295-v1" then
  Error("task295 driver path/schema/version identity");
fi;

D295Pins:=[
 [D295Zip,5001811,"f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566"],
 [D295Manifest,1328,"6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302"],
 [D295Producer,193704,"f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37"],
 [D295Checker,154009,"dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10"],
 [D295SerialDriver,11548,"2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d"]
];;

D295TerminalGrammar:=Concatenation(
 "(",D295Common,
 "|UNKNOWN_RESOURCE:(phase=(task175_reconstruction|fine_deletion|Q0_discovery|A_L_membership_scan|L_subgroup_closure|typed_singleton_equality|Q0_positive_shortlex_section):cap=(wall_seconds|rss_bytes)",
 "|phase=resume_rebuild:cap=(boundary_pairs|fibre_scans|candidate_words|retained_columns|global_roster|oracle_rounds)",
 "|phase=coarse_inverse_build:cap=(fibre_scans|wall_seconds|rss_bytes)",
 "|phase=positive_boundary_correlation:cap=(boundary_pairs|wall_seconds|rss_bytes)",
 "|phase=rank_increase:cap=(retained_columns|wall_seconds|rss_bytes)",
 "|phase=positive_correction_candidate:cap=(candidate_words|wall_seconds|rss_bytes)",
 "|phase=(weighted_eleven_occurrence_formula|weighted_support_fibre):cap=(wall_seconds|rss_bytes)",
 "|phase=weighted_global_prefix:cap=(global_roster|wall_seconds|rss_bytes)",
 "|phase=checkpoint_serialization:cap=checkpoint_bytes",
 "|phase=positive_global_fallback:cap=global_roster",
 "|phase=positive_correction_dovetail:cap=oracle_rounds):value=[0-9.]+:limit=[0-9.]+",
 "|UNKNOWN_INPUT:(module_not_uniquely_pinned|module_missing|module_pin|module_loader|missing|pin|task175:not_READY|resume:input_identity|resume:target|resume:normalized_semantics|resume:monitor_limits)(:[^[:cntrl:]]*)?)");;

D295Read:=function(path)
  local raw;
  raw:=StringFile(path);;
  if raw=fail or Length(raw)=0 then Error("task295 missing ",path); fi;
  return raw;
end;;

D295Pin:=function(row)
  local raw;
  raw:=D295Read(row[1]);;
  if Length(raw)<>row[2] or HexSHA256(raw)<>row[3] then
    Error("task295 pin drift ",row[1]);
  fi;
end;;

D295Reject:=function(paths)
  local path;
  if Length(paths)<>Length(Set(paths)) then Error("task295 duplicate fresh path"); fi;
  for path in paths do
    if IsExistingFile(path) then Error("task295 stale output ",path); fi;
  od;
end;;

for D295Row in D295Pins do D295Pin(D295Row);; od;
D295Reject([D295ResumeInput,D295Receipt,D295Checkpoint,D295ProducerLog,
  D295CheckerLog,D295Shell,D295OK]);;

D295Stream:=OutputTextFile(D295Shell,false);;
if D295Stream=fail then Error("task295 shell open"); fi;
SetPrintFormattingStatus(D295Stream,false);;
PrintTo(D295Stream,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");

## Guarded single-member extraction. No repository module is imported.
PrintTo(D295Stream,"if python3 - ",D295Zip," ",D295Manifest," ",D295ResumeInput,
  " > ",D295ProducerLog," 2>&1 <<'PY'\n");
PrintTo(D295Stream,"import hashlib\nimport json\nimport sys\nimport zipfile\n");
PrintTo(D295Stream,"from pathlib import Path, PurePosixPath\n\n");
PrintTo(D295Stream,"ZIP_PATH='",D295Zip,"'\n");
PrintTo(D295Stream,"MANIFEST_PATH='",D295Manifest,"'\n");
PrintTo(D295Stream,"OUTPUT_PATH='",D295ResumeInput,"'\n");
PrintTo(D295Stream,"MEMBER='",D295Member,"'\n");
PrintTo(D295Stream,"ZIP_BYTES=5001811\nZIP_SHA='f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566'\n");
PrintTo(D295Stream,"MANIFEST_BYTES=1328\nMANIFEST_SHA='6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302'\n");
PrintTo(D295Stream,"RAW_BYTES=86368039\nRAW_SHA='c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab'\n");
PrintTo(D295Stream,"expected={\n");
PrintTo(D295Stream," 'schema':'d972-r07-normalized-exact-cached-colgen/resume-input/v1',\n");
PrintTo(D295Stream," 'source_run_id':33149728601,\n");
PrintTo(D295Stream," 'source_head_sha':'7dd85c94c01e35e090917f9d11f9a7252a260523',\n");
PrintTo(D295Stream," 'source_artifact_id':9681838782,\n");
PrintTo(D295Stream," 'source_artifact_digest':'sha256:66ed561b0c19c22dd56ce6aaa1626159d8267788fa282d3f2cb72f33c36e6917',\n");
PrintTo(D295Stream," 'source_receipt':{'bytes':8759,'sha256':'955a6bebb442f6bbe111ffcb4c1eda732f8bbbe26292c4e5da451c69dbaf5dcc','terminal':'UNKNOWN_RESOURCE:phase=positive_boundary_correlation:cap=wall_seconds:value=10801.537010798002:limit=10800.0'},\n");
PrintTo(D295Stream," 'zip':{'path':ZIP_PATH,'bytes':ZIP_BYTES,'sha256':ZIP_SHA,'member':MEMBER},\n");
PrintTo(D295Stream," 'raw_checkpoint':{'bytes':RAW_BYTES,'sha256':RAW_SHA},\n");
PrintTo(D295Stream," 'progress':{'phase':'positive_boundary_correlation','boundary_pairs':3145728,'retained_columns':2896,'candidate_words':0},\n");
PrintTo(D295Stream," 'claims':{'common_word':False,'separator':False,'finite_common_word':False,'cofinal_lift':False,'fake':False,'ihara_witness':False}\n");
PrintTo(D295Stream,"}\n");
PrintTo(D295Stream,"def reject(reason):\n raise SystemExit('TASK295_EXTRACT_REJECT:'+reason)\n");
PrintTo(D295Stream,"def sha(raw):\n return hashlib.sha256(raw).hexdigest()\n");
PrintTo(D295Stream,"if len(sys.argv)!=4: reject('argv')\n");
PrintTo(D295Stream,"zip_arg,manifest_arg,output_arg=map(Path,sys.argv[1:])\n");
PrintTo(D295Stream,"if zip_arg.as_posix()!=ZIP_PATH or manifest_arg.as_posix()!=MANIFEST_PATH or output_arg.as_posix()!=OUTPUT_PATH: reject('fixed_paths')\n");
PrintTo(D295Stream,"if any(path.is_absolute() or '..' in path.parts for path in (zip_arg,manifest_arg,output_arg)): reject('path_traversal')\n");
PrintTo(D295Stream,"root=Path.cwd().resolve()\ntarget=(root/output_arg).resolve()\nresume_root=(root/'ci'/'resume').resolve()\n");
PrintTo(D295Stream,"if target.parent!=resume_root or target.name!='task192_run33149728601_checkpoint.json': reject('output_boundary')\n");
PrintTo(D295Stream,"if target.exists(): reject('stale_output')\n");
PrintTo(D295Stream,"zip_raw=zip_arg.read_bytes()\nmanifest_raw=manifest_arg.read_bytes()\n");
PrintTo(D295Stream,"if len(zip_raw)!=ZIP_BYTES or sha(zip_raw)!=ZIP_SHA: reject('zip_identity')\n");
PrintTo(D295Stream,"if len(manifest_raw)!=MANIFEST_BYTES or sha(manifest_raw)!=MANIFEST_SHA: reject('manifest_identity')\n");
PrintTo(D295Stream,"try:\n manifest=json.loads(manifest_raw.decode('utf-8'))\nexcept (UnicodeError,json.JSONDecodeError):\n reject('manifest_json')\n");
PrintTo(D295Stream,"if manifest!=expected: reject('manifest_contract')\n");
PrintTo(D295Stream,"member_path=PurePosixPath(MEMBER)\n");
PrintTo(D295Stream,"if member_path.is_absolute() or '..' in member_path.parts or len(member_path.parts)!=1: reject('member_path')\n");
PrintTo(D295Stream,"try:\n");
PrintTo(D295Stream," with zipfile.ZipFile(zip_arg,'r') as archive:\n");
PrintTo(D295Stream,"  infos=archive.infolist()\n");
PrintTo(D295Stream,"  if archive.namelist()!=[MEMBER] or len(infos)!=1: reject('namelist')\n");
PrintTo(D295Stream,"  info=infos[0]\n");
PrintTo(D295Stream,"  if info.filename!=MEMBER or info.is_dir() or info.file_size!=RAW_BYTES: reject('member_metadata')\n");
PrintTo(D295Stream,"  raw=archive.read(info)\n");
PrintTo(D295Stream,"except (OSError,zipfile.BadZipFile,RuntimeError,KeyError):\n reject('zip_read')\n");
PrintTo(D295Stream,"if len(raw)!=RAW_BYTES or sha(raw)!=RAW_SHA: reject('raw_identity')\n");
PrintTo(D295Stream,"target.parent.mkdir(parents=True,exist_ok=True)\n");
PrintTo(D295Stream,"try:\n with target.open('xb') as stream:\n  stream.write(raw)\nexcept FileExistsError:\n reject('stale_race')\n");
PrintTo(D295Stream,"written=target.read_bytes()\n");
PrintTo(D295Stream,"if len(written)!=RAW_BYTES or sha(written)!=RAW_SHA: reject('written_identity')\n");
PrintTo(D295Stream,"print('TASK295_EXTRACT_PASS member='+MEMBER+' bytes='+str(RAW_BYTES)+' sha256='+RAW_SHA)\n");
PrintTo(D295Stream,"PY\nthen\n  :\nelse\n  cat ",D295ProducerLog,"\n  exit 1\nfi\n");
PrintTo(D295Stream,"grep -Fxc '",D295ExtractMarker,"' ",D295ProducerLog," | grep -qx 1\n");

## Resume the existing producer with the exact commissioned monitor limits.
PrintTo(D295Stream,"if ! python3 -u -B ",D295Producer,
  " --mode PRODUCTION --output ",D295Receipt," --resume ",D295ResumeInput,
  " --seconds 19800 --boundary-pairs 8000000 --fibre-scans 80000000",
  " --candidate-words 2000000 --retained-columns 250000",
  " --checkpoint-bytes 4000000000 --rss-bytes 5700000000",
  " --oracle-rounds 1 >> ",D295ProducerLog," 2>&1; then cat ",
  D295ProducerLog,"; exit 1; fi\n");
PrintTo(D295Stream,"cat ",D295ProducerLog,"\n");
PrintTo(D295Stream,"test \"$(grep -c '^",D295ProducerTerminal,
  " ' ",D295ProducerLog,")\" -eq 1\n");
PrintTo(D295Stream,"grep -Ec '^",D295ProducerTerminal," ",D295TerminalGrammar,
  "$' ",D295ProducerLog," | grep -qx 1\n");
PrintTo(D295Stream,"grep -Fxc '",D295ExtractMarker,"' ",D295ProducerLog,
  " | grep -qx 1\n");

## Always run the existing helper-nonshared checker after the producer.
PrintTo(D295Stream,"if ! python3 -u -B ",D295Checker," ",D295Receipt,
  " > ",D295CheckerLog," 2>&1; then cat ",D295CheckerLog,"; exit 1; fi\n");
PrintTo(D295Stream,"cat ",D295CheckerLog,"\n");
PrintTo(D295Stream,"test \"$(grep -c '^",D295CheckerPass,
  " terminal=' ",D295CheckerLog,")\" -eq 1\n");
PrintTo(D295Stream,"grep -Ec '^",D295CheckerPass," terminal=",D295TerminalGrammar,
  "$' ",D295CheckerLog," | grep -qx 1\n");
PrintTo(D295Stream,"producer_terminal=$(grep -E '^",D295ProducerTerminal,
  " ' ",D295ProducerLog," | sed -E 's/^",D295ProducerTerminal," //')\n");
PrintTo(D295Stream,"checker_terminal=$(grep -E '^",D295CheckerPass,
  " terminal=' ",D295CheckerLog," | sed -E 's/^",D295CheckerPass,
  " terminal=//')\n");
PrintTo(D295Stream,"test \"$producer_terminal\" = \"$checker_terminal\"\n");

## Shell-level sidecar check in addition to the independent checker.
PrintTo(D295Stream,"if python3 - ",D295Receipt," ",D295Checkpoint,
  " \"$producer_terminal\" >> ",D295CheckerLog," 2>&1 <<'PY'\n");
PrintTo(D295Stream,"import hashlib\nimport json\nimport sys\nfrom pathlib import Path\n");
PrintTo(D295Stream,"receipt_path=Path(sys.argv[1])\nsidecar=Path(sys.argv[2])\nterminal=sys.argv[3]\n");
PrintTo(D295Stream,"def reject(reason):\n raise SystemExit('TASK295_SIDECAR_REJECT:'+reason)\n");
PrintTo(D295Stream,"try:\n receipt=json.loads(receipt_path.read_text(encoding='utf-8'))\nexcept (OSError,UnicodeError,json.JSONDecodeError):\n reject('receipt')\n");
PrintTo(D295Stream,"if receipt.get('terminal')!=terminal: reject('terminal')\n");
PrintTo(D295Stream,"def check_reference(ref):\n");
PrintTo(D295Stream," if not isinstance(ref,dict) or set(ref)!={'path','bytes','sha256'}: reject('reference_shape')\n");
PrintTo(D295Stream," if ref.get('path')!=sidecar.name or Path(ref['path']).name!=ref['path']: reject('reference_path')\n");
PrintTo(D295Stream," if not sidecar.is_file(): reject('sidecar_missing')\n");
PrintTo(D295Stream," raw=sidecar.read_bytes()\n");
PrintTo(D295Stream," if len(raw)!=ref.get('bytes') or hashlib.sha256(raw).hexdigest()!=ref.get('sha256'): reject('sidecar_identity')\n");
PrintTo(D295Stream,"ref=receipt.get('checkpoint')\n");
PrintTo(D295Stream,"if terminal=='",D295Common,"':\n");
PrintTo(D295Stream," if 'checkpoint' in receipt or sidecar.exists(): reject('common_sidecar')\n");
PrintTo(D295Stream,"elif terminal.startswith('UNKNOWN_RESOURCE:'):\n");
PrintTo(D295Stream," if ref is None: reject('resource_reference')\n check_reference(ref)\n");
PrintTo(D295Stream,"elif terminal.startswith('UNKNOWN_INPUT:'):\n");
PrintTo(D295Stream," if ref is None:\n  if sidecar.exists(): reject('unreferenced_sidecar')\n else:\n  check_reference(ref)\n");
PrintTo(D295Stream,"else:\n reject('terminal_grammar')\n");
PrintTo(D295Stream,"print('TASK295_SIDECAR_PASS terminal='+terminal)\n");
PrintTo(D295Stream,"PY\nthen\n  :\nelse\n  cat ",D295CheckerLog,"\n  exit 1\nfi\n");
PrintTo(D295Stream,"grep -Ec '^TASK295_SIDECAR_PASS terminal=",D295TerminalGrammar,
  "$' ",D295CheckerLog," | grep -qx 1\n");
PrintTo(D295Stream,"test -s ",D295Receipt," -a -s ",D295ProducerLog,
  " -a -s ",D295CheckerLog,"\n");
PrintTo(D295Stream,"printf '%s' '",D295Sentinel,"' > ",D295OK,"\n");
PrintTo(D295Stream,"test -s ",D295OK,"\n");
CloseStream(D295Stream);;

Exec(Concatenation("bash ",D295Shell));;
D295ObservedSentinel:=D295Read(D295OK);;
if D295ObservedSentinel<>D295Sentinel then
  Error("task295 sentinel payload mismatch");
fi;
Print("R07_TASK192_CHECKPOINT_RESUME_TRANSPORT_V1_DRIVER_PASS terminal=AUTHENTICATED_CHECKER_TERMINAL\n");

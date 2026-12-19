#############################################################################
## Task533 A4 bordered physical resume. ASCII only; one producer first.
#############################################################################
if not IsBound(D972_R07_A4_TASK533_MODE) or D972_R07_A4_TASK533_MODE<>"ACTUAL_PRODUCTION" then Error("task533 mode"); fi;
D533Producer:="search/d972_r07_word_independent_successor_kernel_v26.py";; D533ProducerBytes:=83978;; D533ProducerSHA:="63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3";;
D533ProducerGeneratedBytes:=365327;; D533ProducerGeneratedSHA:="eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14";;
D533Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py";; D533CheckerBytes:=39762;; D533CheckerSHA:="7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb";;
D533CheckerGeneratedBytes:=348399;; D533CheckerGeneratedSHA:="3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff";;
D533V25:="search/d972_r07_word_independent_successor_kernel_v25.py";; D533V25Bytes:=27075;; D533V25SHA:="8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f";; D533V25GeneratedBytes:=286439;; D533V25GeneratedSHA:="e4fb7ead7e1dcfc5806574481f1e83e008991e516de20e2eb3a67753fec03098";;
D533V35:="crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py";; D533V35Bytes:=10246;; D533V35SHA:="c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7";; D533V35GeneratedBytes:=312553;; D533V35GeneratedSHA:="2ffcdede9a20acdd99bab3c4847db4c4a4f013e33fc151ac01b77f088d21df75";;
D533Parent:="search/d972_r07_word_independent_successor_kernel_gha_driver_v47.g";; D533ParentBytes:=12536;; D533ParentSHA:="ba74cd1bb09bb87b50c582330bf54f943a5c4c1c77522a518460acf76a5748aa";;
D533Proof434:="sol/proof_r07_boundary_quotient_bordered_echelon_v434.md";; D533Proof434Bytes:=10042;; D533Proof434SHA:="78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d";;
D533Proof272:="sol/proof_r07_lazy_full_boundary_affine_kernel_algorithm_v272.md";; D533Proof272Bytes:=11518;; D533Proof272SHA:="2db9e14600eb33948f45b176a40c8fbdadf99655f5637552e2c9e273338fe551";;
D533Proof273:="sol/proof_r07_lazy_kernel_boundary_discrepancy_v273.md";; D533Proof273Bytes:=10760;; D533Proof273SHA:="9ee9975f5c6303572dbf1b51a90c096d279e6230728b20c854d1b1b1c3d13367";;
D533Proof274:="sol/proof_r07_finite_active_coordinate_dual_oracle_v274.md";; D533Proof274Bytes:=7295;; D533Proof274SHA:="f5fb31d1169e854c07ded5afb8fc0eed1ed662bd5e3531fcae1b1444e5d40222";;
D533Proof285:="sol/proof_r07_mixed_echelon_action_and_adapted_ledger_v285.md";; D533Proof285Bytes:=11105;; D533Proof285SHA:="15af0d6bf1f283fb40950d375bb15a2517019ee3f0202df860d1bf218b52223b";;
D533Proof425:="sol/proof_r07_a4_intraquery_physical_shard_resume_v425.md";; D533Proof425Bytes:=6538;; D533Proof425SHA:="96ebedf23592249a994631fd58c4b62979cfb51e1d1e204a743c43dbb44496ec";;
D533Proof430:="sol/proof_r07_a4_actual_production_shard_wiring_v430.md";; D533Proof430Bytes:=7137;; D533Proof430SHA:="acea72aea1a8f62a3de1c84a7bf4cab95fc4da85162bbe226b1a5f158755a904";;
D533Reply532:="sol/sol_reply_532_audit_r07_a4_row27_resource_artifact_v1.md";; D533Reply532Bytes:=7593;; D533Reply532SHA:="82458179e76c9ecf85c9901fb7c5a1ce1abd12fe97aca904ac2f8fbbd400cb04";;
D533Release:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip";; D533ReleaseBytes:=841367330;; D533ReleaseSHA:="2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7";;
D533Input:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";; D533Acceptance:="ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json";; D533ProducerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt";; D533CheckerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt";; D533Verdict:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.verdict.json";;
D533InputBytes:=31017244;; D533InputSHA:="82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5";; D533AcceptanceBytes:=2722;; D533AcceptanceSHA:="cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4";; D533ProducerAttBytes:=81;; D533ProducerAttSHA:="b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090";; D533CheckerAttBytes:=95;; D533CheckerAttSHA:="260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e";; D533VerdictBytes:=150;; D533VerdictSHA:="ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de";;
D533Zip:="ci/out/task533_row27_base.zip";; D533Ordinary:="ci/out/task533_row27_ordinary.head.checkpoint.json";; D533Root:="ci/out/task533_v26_physical";; D533Output:="ci/out/task533_v26_producer.json";; D533Checkpoint:="ci/out/task533_v26.producer.head.checkpoint.json";; D533PLog:="ci/out/task533_v26.producer.log";; D533COutput:="ci/out/task533_v36_checker.json";; D533Ckpt:="ci/out/task533_v36.checker.checkpoint.json";; D533CLog:="ci/out/task533_v36.checker.log";; D533OK:="ci/out/task533_v48.success";; D533Script:="ci/out/task533_v48.sh";;
D533Authority:=[D533Input,D533Acceptance,D533ProducerAtt,D533CheckerAtt,D533Verdict];;
for D533File in [D533Producer,D533Checker,D533V25,D533V35,D533Parent,D533Proof434,D533Proof272,D533Proof273,D533Proof274,D533Proof285,D533Proof425,D533Proof430,D533Reply532] do if not IsExistingFile(D533File) then Error("task533 missing pin ",D533File); fi; od;
for D533File in [D533Zip,D533Ordinary,D533Root,D533Output,D533Checkpoint,D533PLog,D533COutput,D533Ckpt,D533CLog,D533OK,D533Script] do if IsExistingFile(D533File) or IsDirectoryPath(D533File) then Error("task533 stale output ",D533File); fi; od;
D533S:=Concatenation(
 "#!/usr/bin/env bash\nset -euo pipefail\numask 077\n",
 "command -v curl >/dev/null; command -v sha256sum >/dev/null; command -v timeout >/dev/null; command -v python3 >/dev/null; command -v realpath >/dev/null\n",
 "root=\"$(pwd -P)\"\ntest -f \"$root/",D533Input,"\"\ntest \"$(realpath -- ",D533Input,")\" = \"$root/",D533Input,"\"\n",
 "for authority in ",D533Input," ",D533Acceptance," ",D533ProducerAtt," ",D533CheckerAtt," ",D533Verdict,"; do test -f \"$root/$authority\"; test ! -L \"$root/$authority\"; done\n",
 "test \"$(wc -c < ",D533Input,")\" = ",String(D533InputBytes),"; test \"$(sha256sum ",D533Input," | cut -d' ' -f1)\" = ",D533InputSHA,"\n",
 "test \"$(wc -c < ",D533Acceptance,")\" = ",String(D533AcceptanceBytes),"; test \"$(sha256sum ",D533Acceptance," | cut -d' ' -f1)\" = ",D533AcceptanceSHA,"\n",
 "test \"$(wc -c < ",D533ProducerAtt,")\" = ",String(D533ProducerAttBytes),"; test \"$(sha256sum ",D533ProducerAtt," | cut -d' ' -f1)\" = ",D533ProducerAttSHA,"\n",
 "test \"$(wc -c < ",D533CheckerAtt,")\" = ",String(D533CheckerAttBytes),"; test \"$(sha256sum ",D533CheckerAtt," | cut -d' ' -f1)\" = ",D533CheckerAttSHA,"\n",
 "test \"$(wc -c < ",D533Verdict,")\" = ",String(D533VerdictBytes),"; test \"$(sha256sum ",D533Verdict," | cut -d' ' -f1)\" = ",D533VerdictSHA,"\n",
 "test \"$(wc -c < ",D533Producer,")\" = ",String(D533ProducerBytes),"; test \"$(sha256sum ",D533Producer," | cut -d' ' -f1)\" = ",D533ProducerSHA,"\n",
 "test \"$(wc -c < ",D533Checker,")\" = ",String(D533CheckerBytes),"; test \"$(sha256sum ",D533Checker," | cut -d' ' -f1)\" = ",D533CheckerSHA,"\n",
 "test \"$(wc -c < ",D533V25,")\" = ",String(D533V25Bytes),"; test \"$(sha256sum ",D533V25," | cut -d' ' -f1)\" = ",D533V25SHA,"\n",
 "test \"$(wc -c < ",D533V35,")\" = ",String(D533V35Bytes),"; test \"$(sha256sum ",D533V35," | cut -d' ' -f1)\" = ",D533V35SHA,"\n",
 "test \"$(python3 -u -B ",D533Producer," --source-patch-info | python3 -c 'import json,sys; x=json.load(sys.stdin); print(str(x[\"generated\"][\"bytes\"])+\":\"+x[\"generated\"][\"sha256\"])')\" = ",String(D533ProducerGeneratedBytes),":",D533ProducerGeneratedSHA,"\n",
 "test \"$(python3 -u -B ",D533Checker," --source-patch-info | python3 -c 'import json,sys; x=json.load(sys.stdin); print(str(x[\"generated\"][\"bytes\"])+\":\"+x[\"generated\"][\"sha256\"])')\" = ",String(D533CheckerGeneratedBytes),":",D533CheckerGeneratedSHA,"\n",
 "test \"$(python3 -u -B ",D533V25," --source-patch-info | python3 -c 'import json,sys; x=json.load(sys.stdin); print(str(x[\"generated\"][\"bytes\"])+\":\"+x[\"generated\"][\"sha256\"])')\" = ",String(D533V25GeneratedBytes),":",D533V25GeneratedSHA,"\n",
 "test \"$(python3 -u -B ",D533V35," --source-patch-info | python3 -c 'import json,sys; x=json.load(sys.stdin); print(str(x[\"generated\"][\"bytes\"])+\":\"+x[\"generated\"][\"sha256\"])')\" = ",String(D533V35GeneratedBytes),":",D533V35GeneratedSHA,"\n",
 "for pin in ",D533Parent," ",D533Proof434," ",D533Proof272," ",D533Proof273," ",D533Proof274," ",D533Proof285," ",D533Proof425," ",D533Proof430," ",D533Reply532,"; do test -f \"$pin\"; done\n",
 "test \"$(wc -c < ",D533Parent,")\" = ",String(D533ParentBytes),"; test \"$(sha256sum ",D533Parent," | cut -d' ' -f1)\" = ",D533ParentSHA,"\n",
 "test \"$(wc -c < ",D533Proof434,")\" = ",String(D533Proof434Bytes),"; test \"$(sha256sum ",D533Proof434," | cut -d' ' -f1)\" = ",D533Proof434SHA,"\n",
 "test \"$(wc -c < ",D533Proof272,")\" = ",String(D533Proof272Bytes),"; test \"$(sha256sum ",D533Proof272," | cut -d' ' -f1)\" = ",D533Proof272SHA,"\n",
 "test \"$(wc -c < ",D533Proof273,")\" = ",String(D533Proof273Bytes),"; test \"$(sha256sum ",D533Proof273," | cut -d' ' -f1)\" = ",D533Proof273SHA,"\n",
 "test \"$(wc -c < ",D533Proof274,")\" = ",String(D533Proof274Bytes),"; test \"$(sha256sum ",D533Proof274," | cut -d' ' -f1)\" = ",D533Proof274SHA,"\n",
 "test \"$(wc -c < ",D533Proof285,")\" = ",String(D533Proof285Bytes),"; test \"$(sha256sum ",D533Proof285," | cut -d' ' -f1)\" = ",D533Proof285SHA,"\n",
 "test \"$(wc -c < ",D533Proof425,")\" = ",String(D533Proof425Bytes),"; test \"$(sha256sum ",D533Proof425," | cut -d' ' -f1)\" = ",D533Proof425SHA,"\n",
 "test \"$(wc -c < ",D533Proof430,")\" = ",String(D533Proof430Bytes),"; test \"$(sha256sum ",D533Proof430," | cut -d' ' -f1)\" = ",D533Proof430SHA,"\n",
 "test \"$(wc -c < ",D533Reply532,")\" = ",String(D533Reply532Bytes),"; test \"$(sha256sum ",D533Reply532," | cut -d' ' -f1)\" = ",D533Reply532SHA,"\n",
 "test 14400 -lt 15000; test 8000000000 -lt 8704000000; ulimit -v 8500000\n",
 "mkdir -p ci/out\ntest ! -e ",D533Zip,"; curl --fail --location --retry 3 --silent --show-error ",D533Release," -o ",D533Zip,"\n",
 "test \"$(wc -c < ",D533Zip,")\" = ",String(D533ReleaseBytes),"; test \"$(sha256sum ",D533Zip," | cut -d' ' -f1)\" = ",D533ReleaseSHA,"\n");
D533S:=Concatenation(D533S,
 "python3 -u - ",D533Zip," ",D533Ordinary," <<'PY'\n",
 "import json, re, shutil, sys, zipfile\n",
 "from pathlib import Path\n",
 "zip_path, ordinary_text = sys.argv[1], sys.argv[2]\n",
 "ordinary = Path(ordinary_text); out = ordinary.parent\n",
 "with zipfile.ZipFile(zip_path, 'r') as zf:\n",
 "    all_infos = zf.infolist(); all_names = [info.filename for info in all_infos]\n",
 "    if len(all_names) != len(set(all_names)): raise SystemExit('duplicate zip member')\n",
 "    infos = {info.filename: info for info in all_infos}\n",
 "    names = sorted(infos)\n",
 "    heads = [name for name in names if name.endswith('.producer.head.checkpoint.json') and not name.startswith('task514_v25_physical/')]\n",
 "    if len(heads) != 1: raise SystemExit('ordinary head cardinality')\n",
 "    head_name = heads[0]\n",
 "    with zf.open(infos[head_name], 'r') as stream: head = json.loads(stream.read().decode('ascii'))\n",
 "    base_path = head.get('base', {}).get('path')\n",
 "    if not isinstance(base_path, str) or '/' in base_path or '\\\\' in base_path or '..' in base_path: raise SystemExit('ordinary base path')\n",
 "    if base_path not in infos: raise SystemExit('ordinary base missing')\n",
 "    delta_names = []\n",
 "    for name in names:\n",
 "        if name.startswith(head_name + '.delta.'):\n",
 "            match = re.search(r'\\.delta\\.(\\d{8})\\.json$', name)\n",
 "            if match is None: raise SystemExit('ordinary delta name')\n",
 "            delta_names.append((int(match.group(1)), name))\n",
 "    delta_names.sort()\n",
 "    if [seq for seq, _ in delta_names] != list(range(1, len(delta_names) + 1)): raise SystemExit('ordinary delta order')\n",
 "    def emit(member, target):\n",
 "        target = Path(target)\n",
 "        if target.exists() or target.is_symlink(): raise SystemExit('stale extracted member')\n",
 "        with zf.open(infos[member], 'r') as src, target.open('xb') as dst: shutil.copyfileobj(src, dst, 1024 * 1024)\n",
 "    emit(head_name, ordinary)\n",
 "    emit(base_path, out / base_path)\n",
 "    for seq, member in delta_names: emit(member, out / (ordinary.name + '.delta.%08d.json' % seq))\n",
 "PY\n",
 "test -s ",D533Ordinary,"; test ! -L ",D533Ordinary,"\n");
D533S:=Concatenation(D533S,
 "mkdir -p ",D533Root,"\n",
 "producer_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D533Producer," --input ",D533Input," --output ",D533Output," --checkpoint ",D533Checkpoint," --resume ",D533Ordinary," --physical-root ",D533Root," --base-zip ",D533Zip," --seconds 14400 --rss-bytes 8000000000 > ",D533PLog," 2>&1\n",
 "producer_elapsed=$((SECONDS-producer_start)); test \"$producer_elapsed\" -lt 15000\n",
 "test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D533PLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D533PLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D533PLog," || true)\" = 0; test \"$(grep -Fc ERROR ",D533PLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D533PLog," || true)\" = 0\n",
 "if grep -Fqx 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL UNKNOWN_RESOURCE' ",D533PLog,"; then test -s ",D533Output,"; test -s ",D533Checkpoint,"; test \"$(grep -Fc 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL' ",D533PLog," || true)\" = 0; python3 -c 'import json; x=json.load(open(\"",D533Output,"\")); assert x.get(\"status\")==\"UNKNOWN_RESOURCE\" and x.get(\"terminal\")==\"UNKNOWN_RESOURCE\" and x.get(\"complete\") is False; assert all(x.get(k) is False for k in (\"A0\",\"COMMON\",\"NONMEMBER\",\"A4\") if k in x); assert x.get(\"forbidden_downstream\")=={\"lift\":False,\"fake\":False,\"Ihara\":False}'\n",
 " printf '%s\\n' 'TASK533_R07_A4_RESOURCE terminal=UNKNOWN_RESOURCE checker=0 base=task533_row27_base.zip ordinary=task533_row27_ordinary.head.checkpoint.json' > ",D533OK,"; else\n",
 " test -s ",D533Output,"; test \"$(grep -Fxc 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS' ",D533PLog," || true)\" = 1; python3 -c 'import json; x=json.load(open(\"",D533Output,"\")); assert x.get(\"complete\") is True; assert x.get(\"forbidden_downstream\")=={\"lift\":False,\"fake\":False,\"Ihara\":False,\"base_pairs\":False,\"ambient_E3_E4_enumeration\":False}'\n",
 " checker_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D533Checker," --input ",D533Input," --producer ",D533Output," --output ",D533COutput," --checkpoint ",D533Ckpt," --base-zip ",D533Zip," --seconds 14400 --rss-bytes 8000000000 > ",D533CLog," 2>&1\n",
 " checker_elapsed=$((SECONDS-checker_start)); test \"$checker_elapsed\" -lt 15000\n",
 " test -s ",D533COutput,"; test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D533CLog," || true)\" = 1; test \"$(grep -Fc UNKNOWN_INPUT ",D533CLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D533CLog," || true)\" = 0; test \"$(grep -Fc ERROR ",D533CLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D533CLog," || true)\" = 0\n",
 " if grep -Fqx 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL UNKNOWN_RESOURCE' ",D533CLog,"; then python3 -c 'import json; x=json.load(open(\"",D533COutput,"\")); assert x.get(\"status\")==\"UNKNOWN_RESOURCE\" and x.get(\"terminal\")==\"UNKNOWN_RESOURCE\" and x.get(\"complete\") is False; assert x.get(\"forbidden_downstream\")=={\"lift\":False,\"fake\":False,\"Ihara\":False}'; printf '%s\\n' 'TASK533_R07_A4_RESOURCE terminal=UNKNOWN_RESOURCE checker=1' > ",D533OK,"; else test \"$(grep -Fxc 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS' ",D533CLog," || true)\" = 1; python3 -c 'import json; x=json.load(open(\"",D533COutput,"\")); assert x.get(\"complete\") is True; assert x.get(\"forbidden_downstream\")=={\"lift\":False,\"fake\":False,\"Ihara\":False,\"base_pairs\":False,\"ambient_E3_E4_enumeration\":False}'; printf '%s\\n' 'TASK533_R07_A4_PASS terminal=POSITIVE producer=1 checker=1 base=task533_row27_base.zip physical=task533_v26_physical' > ",D533OK,"; fi; fi\n");
D533Out:=OutputTextFile(D533Script,false);; if D533Out=fail then Error("task533 shell open"); fi; SetPrintFormattingStatus(D533Out,false); PrintTo(D533Out,D533S); CloseStream(D533Out);
Exec("chmod 700 ci/out/task533_v48.sh");; Exec("bash -n ci/out/task533_v48.sh");; Exec("bash ci/out/task533_v48.sh");;
if not IsExistingFile(D533OK) then Error("task533 marker missing"); fi;
D533Marker:=StringFile(D533OK);;
if D533Marker<>"TASK533_R07_A4_RESOURCE terminal=UNKNOWN_RESOURCE checker=0 base=task533_row27_base.zip ordinary=task533_row27_ordinary.head.checkpoint.json\n" and
   D533Marker<>"TASK533_R07_A4_RESOURCE terminal=UNKNOWN_RESOURCE checker=1\n" and
   D533Marker<>"TASK533_R07_A4_PASS terminal=POSITIVE producer=1 checker=1 base=task533_row27_base.zip physical=task533_v26_physical\n" then Error("task533 marker drift"); fi;
Print("TASK533_R07_A4_BORDERED_ECHELON_RESUME_TRANSPORT_PASS\n");

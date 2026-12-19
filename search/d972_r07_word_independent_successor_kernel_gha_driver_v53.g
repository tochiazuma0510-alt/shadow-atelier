#############################################################################
## Task819 A4 bordered resume repair v6. ASCII only; producer then checker.
#############################################################################
if IsBound(D972_R07_A4_TASK552_MODE) and D972_R07_A4_TASK552_MODE<>"ACTUAL_PRODUCTION" then Error("task819 mode"); fi;
D819Producer:="search/d972_r07_word_independent_successor_kernel_v31.py";; D819ProducerBytes:=79623;; D819ProducerSHA:="906c3a8e8eb799ee8404e0ee635eedb7ef5f32edcf40f20af43d2a59a02a6bba";;
D819ProducerGeneratedBytes:=365327;; D819ProducerGeneratedSHA:="eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14";;
D819Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py";; D819CheckerBytes:=105891;; D819CheckerSHA:="e2f3f2a448c06ba7c734e23688b73a746281ed5b830741397c51c3fa40e9162e";;
D819CheckerGeneratedBytes:=348399;; D819CheckerGeneratedSHA:="3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff";;
D819V30:="search/d972_r07_word_independent_successor_kernel_v30.py";; D819V30Bytes:=126082;; D819V30SHA:="e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d";;
D819V40:="crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py";; D819V40Bytes:=123232;; D819V40SHA:="32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f";;
D819V28:="search/d972_r07_word_independent_successor_kernel_v28.py";; D819V28Bytes:=88560;; D819V28SHA:="60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb";;
D819V36:="crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py";; D819V36Bytes:=39762;; D819V36SHA:="7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb";;
D819V26:="search/d972_r07_word_independent_successor_kernel_v26.py";; D819V26Bytes:=83978;; D819V26SHA:="63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3";;
D819V25:="search/d972_r07_word_independent_successor_kernel_v25.py";; D819V25Bytes:=27075;; D819V25SHA:="8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f";;
D819V35:="crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py";; D819V35Bytes:=10246;; D819V35SHA:="c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7";;
D819V34:="crosscheck/check_d972_r07_word_independent_successor_kernel_v34.py";; D819V34Bytes:=5838;; D819V34SHA:="b00219523c2e5703b8c6c52c7bf24655c727ddc72c7da9fd06c746063875a9ba";;
D819Proof434:="sol/proof_r07_boundary_quotient_bordered_echelon_v434.md";; D819Proof434Bytes:=10042;; D819Proof434SHA:="78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d";;
D819Audit812:="sol/sol_reply_812_audit_r07_a4_bordered_resume_repair_v5.md";;
D819Task793:="sol/sol_task_793_audit_r07_a4_bordered_resume_repair_v4.txt";;
D819Reply793:="sol/sol_reply_793_audit_r07_a4_bordered_resume_repair_v4.md";;
D819Reply797:="sol/luna_reply_797_r07_a4_bordered_resume_repair_v5.md";;
D819Task819:="sol/luna_task_819_r07_a4_bordered_resume_repair_v6.md";;
D819Driver52:="search/d972_r07_word_independent_successor_kernel_gha_driver_v52.g";;
D819Release:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip";; D819ReleaseBytes:=841367330;; D819ReleaseSHA:="2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7";;
D819Input:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";; D819Acceptance:="ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json";; D819ProducerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt";; D819CheckerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt";; D819Verdict:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.verdict.json";;
D819InputBytes:=31017244;; D819InputSHA:="82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5";; D819AcceptanceBytes:=2722;; D819AcceptanceSHA:="cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4";; D819ProducerAttBytes:=81;; D819ProducerAttSHA:="b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090";; D819CheckerAttBytes:=95;; D819CheckerAttSHA:="260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e";; D819VerdictBytes:=150;; D819VerdictSHA:="ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de";;
D819OrdinaryDir:="ci/out/task819_ordinary_chain";; D819Root:="ci/out/task819_v31_physical";; D819Zip:="ci/out/task819_row27_base.zip";; D819Output:="ci/out/task819_v31_producer.json";; D819PLog:="ci/out/task819_v31_producer.log";; D819COutput:="ci/out/task819_v41_checker.json";; D819Ckpt:="ci/out/task819_v41_checker.checkpoint.json";; D819CLog:="ci/out/task819_v41_checker.log";; D819OK:="ci/out/task819_v53.success";; D819Script:="ci/out/task819_v53.sh";;
D819Authority:=[D819Input,D819Acceptance,D819ProducerAtt,D819CheckerAtt,D819Verdict];;
D819Owners:=[D819Producer,D819Checker,D819V30,D819V40,D819V28,D819V36,D819V26,D819V25,D819V35,D819V34,D819Proof434];;
for D819File in Concatenation(D819Owners,[D819Audit812,D819Task793,D819Reply793,D819Reply797,D819Task819,D819Driver52]) do if not IsExistingFile(D819File) then Error("task819 missing pin ",D819File); fi; od;
for D819File in [D819Zip,D819OrdinaryDir,D819Root,D819Output,D819PLog,D819COutput,D819Ckpt,D819CLog,D819OK,D819Script] do if IsExistingFile(D819File) or IsDirectoryPath(D819File) then Error("task819 stale output ",D819File); fi; od;
D819S:=Concatenation(
 "#!/usr/bin/env bash\nset -euo pipefail\numask 077\n",
 "command -v curl >/dev/null; command -v sha256sum >/dev/null; command -v timeout >/dev/null; command -v python3 >/dev/null; command -v realpath >/dev/null\n",
 "root=\"$(pwd -P)\"\ntest -f \"$root/",D819Input,"\"\ntest \"$(realpath -- ",D819Input,")\" = \"$root/",D819Input,"\"\n",
 "for authority in ",D819Input," ",D819Acceptance," ",D819ProducerAtt," ",D819CheckerAtt," ",D819Verdict,"; do test -f \"$root/$authority\"; test ! -L \"$root/$authority\"; done\n",
 "test \"$(wc -c < ",D819Input,")\" = ",String(D819InputBytes),"; test \"$(sha256sum ",D819Input," | cut -d' ' -f1)\" = ",D819InputSHA,"\n",
 "test \"$(wc -c < ",D819Acceptance,")\" = ",String(D819AcceptanceBytes),"; test \"$(sha256sum ",D819Acceptance," | cut -d' ' -f1)\" = ",D819AcceptanceSHA,"\n",
 "test \"$(wc -c < ",D819ProducerAtt,")\" = ",String(D819ProducerAttBytes),"; test \"$(sha256sum ",D819ProducerAtt," | cut -d' ' -f1)\" = ",D819ProducerAttSHA,"\n",
 "test \"$(wc -c < ",D819CheckerAtt,")\" = ",String(D819CheckerAttBytes),"; test \"$(sha256sum ",D819CheckerAtt," | cut -d' ' -f1)\" = ",D819CheckerAttSHA,"\n",
 "test \"$(wc -c < ",D819Verdict,")\" = ",String(D819VerdictBytes),"; test \"$(sha256sum ",D819Verdict," | cut -d' ' -f1)\" = ",D819VerdictSHA,"\n",
 "test \"$(wc -c < ",D819Producer,")\" = ",String(D819ProducerBytes),"; test \"$(sha256sum ",D819Producer," | cut -d' ' -f1)\" = ",D819ProducerSHA,"\n",
 "test \"$(wc -c < ",D819Checker,")\" = ",String(D819CheckerBytes),"; test \"$(sha256sum ",D819Checker," | cut -d' ' -f1)\" = ",D819CheckerSHA,"\n",
 "test \"$(wc -c < ",D819V30,")\" = ",String(D819V30Bytes),"; test \"$(sha256sum ",D819V30," | cut -d' ' -f1)\" = ",D819V30SHA,"\n",
 "test \"$(wc -c < ",D819V40,")\" = ",String(D819V40Bytes),"; test \"$(sha256sum ",D819V40," | cut -d' ' -f1)\" = ",D819V40SHA,"\n",
 "test \"$(wc -c < ",D819V28,")\" = ",String(D819V28Bytes),"; test \"$(sha256sum ",D819V28," | cut -d' ' -f1)\" = ",D819V28SHA,"\n",
 "test \"$(wc -c < ",D819V36,")\" = ",String(D819V36Bytes),"; test \"$(sha256sum ",D819V36," | cut -d' ' -f1)\" = ",D819V36SHA,"\n",
 "test \"$(wc -c < ",D819V26,")\" = ",String(D819V26Bytes),"; test \"$(sha256sum ",D819V26," | cut -d' ' -f1)\" = ",D819V26SHA,"\n",
 "test \"$(wc -c < ",D819V25,")\" = ",String(D819V25Bytes),"; test \"$(sha256sum ",D819V25," | cut -d' ' -f1)\" = ",D819V25SHA,"\n",
 "test \"$(wc -c < ",D819V35,")\" = ",String(D819V35Bytes),"; test \"$(sha256sum ",D819V35," | cut -d' ' -f1)\" = ",D819V35SHA,"\n",
 "test \"$(wc -c < ",D819V34,")\" = ",String(D819V34Bytes),"; test \"$(sha256sum ",D819V34," | cut -d' ' -f1)\" = ",D819V34SHA,"\n",
 "test \"$(wc -c < ",D819Proof434,")\" = ",String(D819Proof434Bytes),"; test \"$(sha256sum ",D819Proof434," | cut -d' ' -f1)\" = ",D819Proof434SHA,"\n",
 "for frozen in ",D819Audit812," ",D819Task793," ",D819Reply793," ",D819Reply797," ",D819Task819," ",D819Driver52,"; do test -f \"$frozen\"; done\n",
 "test 14400 -lt 15000; test 8000000000 -lt 8704000000; ulimit -v 8500000\n",
 "mkdir -p ci/out\ntest ! -e ",D819Zip,"; curl --fail --location --retry 3 --silent --show-error ",D819Release," -o ",D819Zip,"\n",
 "test \"$(wc -c < ",D819Zip,")\" = ",String(D819ReleaseBytes),"; test \"$(sha256sum ",D819Zip," | cut -d' ' -f1)\" = ",D819ReleaseSHA,"\n",
 "test ! -e ",D819OrdinaryDir,"; mkdir -p ",D819OrdinaryDir,"\n");
D819S:=Concatenation(D819S,
 "D819OrdinaryName=$(python3 -u - ",D819Zip," ",D819OrdinaryDir," <<'PY'\n",
 "import json, re, shutil, sys, zipfile\n",
 "from pathlib import Path\n",
 "zip_path, out_text = sys.argv[1], sys.argv[2]\n",
 "out = Path(out_text)\n",
 "with zipfile.ZipFile(zip_path, 'r') as zf:\n",
 "    infos = {info.filename: info for info in zf.infolist()}\n",
 "    names = sorted(infos)\n",
 "    if len(names) != len(set(names)): raise SystemExit('duplicate member')\n",
 "    heads = [name for name in names if name.endswith('.producer.head.checkpoint.json') and not name.startswith('task514_v25_physical/') and '/' not in name and '\\\\' not in name]\n",
 "    if len(heads) != 1: raise SystemExit('ordinary head cardinality')\n",
 "    head_name = heads[0]\n",
 "    head = json.loads(zf.read(head_name).decode('ascii'))\n",
 "    base_name = head.get('base', {}).get('path')\n",
 "    if not isinstance(base_name, str) or not base_name or '/' in base_name or '\\\\' in base_name or '..' in base_name or base_name not in infos: raise SystemExit('ordinary base')\n",
 "    deltas = []\n",
 "    for name in names:\n",
 "        if name.startswith(head_name + '.delta.'):\n",
 "            match = re.fullmatch(re.escape(head_name) + r'\\.delta\\.(\\d{8})\\.json', name)\n",
 "            if match is None: raise SystemExit('ordinary delta name')\n",
 "            deltas.append((int(match.group(1)), name))\n",
 "    deltas.sort()\n",
 "    if [seq for seq, _ in deltas] != list(range(1, len(deltas) + 1)): raise SystemExit('ordinary delta order')\n",
 "    def emit(member):\n",
 "        target = out / Path(member).name\n",
 "        info = infos[member]\n",
 "        if target.exists() or target.is_symlink() or ((int(info.external_attr) >> 16) & 0o120000): raise SystemExit('stale or symlink member')\n",
 "        with zf.open(info, 'r') as src, target.open('xb') as dst: shutil.copyfileobj(src, dst, 1024 * 1024)\n",
 "    emit(head_name); emit(base_name)\n",
 "    for _, member in deltas: emit(member)\n",
 "print(head_name)\n",
 "PY\n",
 ")\n",
 "D819Ordinary=",D819OrdinaryDir,"/$D819OrdinaryName\ntest -s \"$D819Ordinary\"; test ! -L \"$D819Ordinary\"\n");
D819S:=Concatenation(D819S,
 "producer_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D819Producer," --input ",D819Input," --output ",D819Output," --checkpoint \"$D819Ordinary\" --resume \"$D819Ordinary\" --physical-root ",D819Root," --base-zip ",D819Zip," --base-release-url ",D819Release," --seconds 14400 --rss-bytes 8000000000 > ",D819PLog," 2>&1\n",
 "producer_elapsed=$((SECONDS-producer_start)); test \"$producer_elapsed\" -lt 15000\n",
 "test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D819PLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D819PLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D819PLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D819PLog," || true)\" = 0\n",
 "checker_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D819Checker," --input ",D819Input," --producer ",D819Output," --output ",D819COutput," --checkpoint ",D819Ckpt," --base-zip ",D819Zip," --seconds 14400 --rss-bytes 8000000000 > ",D819CLog," 2>&1\n",
 "checker_elapsed=$((SECONDS-checker_start)); test \"$checker_elapsed\" -lt 15000\n",
 "test -s ",D819COutput,"; test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D819CLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D819CLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D819CLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D819CLog," || true)\" = 0\n",
 "python3 - ",D819Output," ",D819COutput," \"$D819Ordinary\" <<'PY'\n",
 "import json, sys\n",
 "p = json.load(open(sys.argv[1])); c = json.load(open(sys.argv[2]))\n",
 "assert p.get('forbidden_downstream', {}).get('lift') is False and p.get('forbidden_downstream', {}).get('fake') is False and p.get('forbidden_downstream', {}).get('Ihara') is False\n",
 "assert p.get('status') in ('COMPLETE', 'UNKNOWN_RESOURCE') and c.get('status') in ('COMPLETE', 'UNKNOWN_RESOURCE')\n",
 "if p.get('status') == 'UNKNOWN_RESOURCE':\n",
 "    assert p.get('complete') is False and c.get('complete') is False and c.get('terminal') == 'UNKNOWN_RESOURCE'\n",
 "    assert p.get('checkpoint', {}).get('kind') == 'physical_shard_chain'\n",
 "    assert c.get('checkpoint', {}).get('schema') == 'd972-r07-word-independent-successor-kernel/v41/ordinary-continuation'\n",
 "    assert not any(c.get('checkpoint', {}).get(key) for key in ('K_roster', 'K_items', 'K_rows', 'k_insertion'))\n",
 "else:\n",
 "    assert p.get('complete') is True and c.get('complete') is True and c.get('accepted') is True and c.get('independent') is True\n",
 "    assert isinstance(p.get('physical_reference'), dict)\n",
 "    assert c.get('kernel', {}).get('physical_replay', {}).get('base_consumed') is True\n",
 "    assert c.get('kernel', {}).get('physical_replay', {}).get('delta_count') == len(p['physical_reference'].get('shards', []))\n",
 "    assert c.get('kernel', {}).get('bordered_stream', {}).get('row_owner_count') == 1\n",
 "PY\n",
 "if grep -Fqx 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL UNKNOWN_RESOURCE' ",D819PLog,"; then printf '%s\\n' 'TASK819_R07_A4_RESOURCE producer=1 checker=1 physical=1 ordinary=1' > ",D819OK,"; else printf '%s\\n' 'TASK819_R07_A4_PASS terminal=POSITIVE producer=1 checker=1 physical=1 ordinary=1' > ",D819OK,"; fi\n");
D819Out:=OutputTextFile(D819Script,false);; if D819Out=fail then Error("task819 shell open"); fi; SetPrintFormattingStatus(D819Out,false); PrintTo(D819Out,D819S); CloseStream(D819Out);
Exec(Concatenation("chmod 700 ",D819Script));; Exec(Concatenation("bash -n ",D819Script));;
if not IsExistingFile(D819Script) then Error("task819 script missing"); fi;
Print("TASK819_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN\n");

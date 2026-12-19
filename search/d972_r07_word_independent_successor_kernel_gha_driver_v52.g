#############################################################################
## Task797 A4 bordered resume repair v5. ASCII only; producer then checker.
#############################################################################
if not IsBound(D972_R07_A4_TASK552_MODE) or D972_R07_A4_TASK552_MODE<>"ACTUAL_PRODUCTION" then Error("task797 mode"); fi;
D774Producer:="search/d972_r07_word_independent_successor_kernel_v30.py";; D774ProducerBytes:=126082;; D774ProducerSHA:="e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d";;
D774ProducerGeneratedBytes:=365327;; D774ProducerGeneratedSHA:="eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14";;
D774Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py";; D774CheckerBytes:=123232;; D774CheckerSHA:="32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f";;
D774CheckerGeneratedBytes:=348399;; D774CheckerGeneratedSHA:="3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff";;
D774V26:="search/d972_r07_word_independent_successor_kernel_v26.py";; D774V26Bytes:=83978;; D774V26SHA:="63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3";;
D774V36:="crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py";; D774V36Bytes:=39762;; D774V36SHA:="7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb";;
D774V25:="search/d972_r07_word_independent_successor_kernel_v25.py";; D774V25Bytes:=27075;; D774V25SHA:="8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f";;
D774V35:="crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py";; D774V35Bytes:=10246;; D774V35SHA:="c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7";;
D774Proof434:="sol/proof_r07_boundary_quotient_bordered_echelon_v434.md";; D774Proof434Bytes:=10042;; D774Proof434SHA:="78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d";;
D774Audit766:="sol/sol_reply_766_audit_r07_a4_bordered_resume_v50.md";;
D774Task774:="sol/luna_task_774_r07_a4_bordered_resume_repair_v4.md";;
D774Reply774:="sol/luna_reply_774_r07_a4_bordered_resume_repair_v4.md";;
D797Task797:="sol/luna_task_797_r07_a4_bordered_resume_repair_v5.md";;
D797Reply797:="sol/luna_reply_797_r07_a4_bordered_resume_repair_v5.md";;
D774Driver50:="search/d972_r07_word_independent_successor_kernel_gha_driver_v51.g";;
D774Release:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip";; D774ReleaseBytes:=841367330;; D774ReleaseSHA:="2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7";;
D774Input:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";; D774Acceptance:="ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json";; D774ProducerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt";; D774CheckerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt";; D774Verdict:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.verdict.json";;
D774InputBytes:=31017244;; D774InputSHA:="82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5";; D774AcceptanceBytes:=2722;; D774AcceptanceSHA:="cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4";; D774ProducerAttBytes:=81;; D774ProducerAttSHA:="b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090";; D774CheckerAttBytes:=95;; D774CheckerAttSHA:="260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e";; D774VerdictBytes:=150;; D774VerdictSHA:="ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de";;
D774OrdinaryDir:="ci/out/task797_ordinary_chain";; D774Root:="ci/out/task797_v30_physical";; D774Zip:="ci/out/task797_row27_base.zip";; D774Output:="ci/out/task797_v30_producer.json";; D774PLog:="ci/out/task797_v30_producer.log";; D774COutput:="ci/out/task797_v40_checker.json";; D774Ckpt:="ci/out/task797_v40_checker.checkpoint.json";; D774CLog:="ci/out/task797_v40_checker.log";; D774OK:="ci/out/task797_v52.success";; D774Script:="ci/out/task797_v52.sh";;
D774Authority:=[D774Input,D774Acceptance,D774ProducerAtt,D774CheckerAtt,D774Verdict];;
for D774File in [D774Producer,D774Checker,D774V26,D774V36,D774V25,D774V35,D774Proof434,D774Audit766,D774Task774,D774Reply774,D797Task797,D797Reply797,D774Driver50] do if not IsExistingFile(D774File) then Error("task797 missing pin ",D774File); fi; od;
for D774File in [D774Zip,D774OrdinaryDir,D774Root,D774Output,D774PLog,D774COutput,D774Ckpt,D774CLog,D774OK,D774Script] do if IsExistingFile(D774File) or IsDirectoryPath(D774File) then Error("task797 stale output ",D774File); fi; od;
D774S:=Concatenation(
 "#!/usr/bin/env bash\nset -euo pipefail\numask 077\n",
 "command -v curl >/dev/null; command -v sha256sum >/dev/null; command -v timeout >/dev/null; command -v python3 >/dev/null; command -v realpath >/dev/null\n",
 "root=\"$(pwd -P)\"\ntest -f \"$root/",D774Input,"\"\ntest \"$(realpath -- ",D774Input,")\" = \"$root/",D774Input,"\"\n",
 "for authority in ",D774Input," ",D774Acceptance," ",D774ProducerAtt," ",D774CheckerAtt," ",D774Verdict,"; do test -f \"$root/$authority\"; test ! -L \"$root/$authority\"; done\n",
 "test \"$(wc -c < ",D774Input,")\" = ",String(D774InputBytes),"; test \"$(sha256sum ",D774Input," | cut -d' ' -f1)\" = ",D774InputSHA,"\n",
 "test \"$(wc -c < ",D774Acceptance,")\" = ",String(D774AcceptanceBytes),"; test \"$(sha256sum ",D774Acceptance," | cut -d' ' -f1)\" = ",D774AcceptanceSHA,"\n",
 "test \"$(wc -c < ",D774ProducerAtt,")\" = ",String(D774ProducerAttBytes),"; test \"$(sha256sum ",D774ProducerAtt," | cut -d' ' -f1)\" = ",D774ProducerAttSHA,"\n",
 "test \"$(wc -c < ",D774CheckerAtt,")\" = ",String(D774CheckerAttBytes),"; test \"$(sha256sum ",D774CheckerAtt," | cut -d' ' -f1)\" = ",D774CheckerAttSHA,"\n",
 "test \"$(wc -c < ",D774Verdict,")\" = ",String(D774VerdictBytes),"; test \"$(sha256sum ",D774Verdict," | cut -d' ' -f1)\" = ",D774VerdictSHA,"\n",
 "test \"$(wc -c < ",D774Producer,")\" = ",String(D774ProducerBytes),"; test \"$(sha256sum ",D774Producer," | cut -d' ' -f1)\" = ",D774ProducerSHA,"\n",
 "test \"$(wc -c < ",D774Checker,")\" = ",String(D774CheckerBytes),"; test \"$(sha256sum ",D774Checker," | cut -d' ' -f1)\" = ",D774CheckerSHA,"\n",
 "test \"$(wc -c < ",D774V26,")\" = ",String(D774V26Bytes),"; test \"$(sha256sum ",D774V26," | cut -d' ' -f1)\" = ",D774V26SHA,"\n",
 "test \"$(wc -c < ",D774V36,")\" = ",String(D774V36Bytes),"; test \"$(sha256sum ",D774V36," | cut -d' ' -f1)\" = ",D774V36SHA,"\n",
 "test \"$(wc -c < ",D774V25,")\" = ",String(D774V25Bytes),"; test \"$(sha256sum ",D774V25," | cut -d' ' -f1)\" = ",D774V25SHA,"\n",
 "test \"$(wc -c < ",D774V35,")\" = ",String(D774V35Bytes),"; test \"$(sha256sum ",D774V35," | cut -d' ' -f1)\" = ",D774V35SHA,"\n",
 "test \"$(wc -c < ",D774Proof434,")\" = ",String(D774Proof434Bytes),"; test \"$(sha256sum ",D774Proof434," | cut -d' ' -f1)\" = ",D774Proof434SHA,"\n",
 "for frozen in ",D774Audit766," ",D774Task774," ",D774Reply774," ",D797Task797," ",D797Reply797," ",D774Driver50,"; do test -f \"$frozen\"; done\n",
 "test 14400 -lt 15000; test 8000000000 -lt 8704000000; ulimit -v 8500000\n",
 "mkdir -p ci/out\ntest ! -e ",D774Zip,"; curl --fail --location --retry 3 --silent --show-error ",D774Release," -o ",D774Zip,"\n",
 "test \"$(wc -c < ",D774Zip,")\" = ",String(D774ReleaseBytes),"; test \"$(sha256sum ",D774Zip," | cut -d' ' -f1)\" = ",D774ReleaseSHA,"\n",
 "test ! -e ",D774OrdinaryDir,"; mkdir -p ",D774OrdinaryDir,"\n");
D774S:=Concatenation(D774S,
 "D774OrdinaryName=$(python3 -u - ",D774Zip," ",D774OrdinaryDir," <<'PY'\n",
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
 "D774Ordinary=",D774OrdinaryDir,"/$D774OrdinaryName\ntest -s \"$D774Ordinary\"; test ! -L \"$D774Ordinary\"\n");
D774S:=Concatenation(D774S,
 "producer_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D774Producer," --input ",D774Input," --output ",D774Output," --checkpoint \"$D774Ordinary\" --resume \"$D774Ordinary\" --physical-root ",D774Root," --base-zip ",D774Zip," --base-release-url ",D774Release," --seconds 14400 --rss-bytes 8000000000 > ",D774PLog," 2>&1\n",
 "producer_elapsed=$((SECONDS-producer_start)); test \"$producer_elapsed\" -lt 15000\n",
 "test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D774PLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D774PLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D774PLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D774PLog," || true)\" = 0\n",
 "checker_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D774Checker," --input ",D774Input," --producer ",D774Output," --output ",D774COutput," --checkpoint ",D774Ckpt," --base-zip ",D774Zip," --seconds 14400 --rss-bytes 8000000000 > ",D774CLog," 2>&1\n",
 "checker_elapsed=$((SECONDS-checker_start)); test \"$checker_elapsed\" -lt 15000\n",
 "test -s ",D774COutput,"; test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D774CLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D774CLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D774CLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D774CLog," || true)\" = 0\n",
 "python3 - ",D774Output," ",D774COutput," \"$D774Ordinary\" <<'PY'\n",
 "import json, sys\n",
 "p = json.load(open(sys.argv[1])); c = json.load(open(sys.argv[2]))\n",
 "assert p.get('forbidden_downstream', {}).get('lift') is False and p.get('forbidden_downstream', {}).get('fake') is False and p.get('forbidden_downstream', {}).get('Ihara') is False\n",
 "assert p.get('status') in ('COMPLETE', 'UNKNOWN_RESOURCE') and c.get('status') in ('COMPLETE', 'UNKNOWN_RESOURCE')\n",
 "if p.get('status') == 'UNKNOWN_RESOURCE':\n",
 "    assert p.get('complete') is False and c.get('complete') is False and c.get('terminal') == 'UNKNOWN_RESOURCE'\n",
 "    assert p.get('checkpoint', {}).get('kind') == 'physical_shard_chain'\n",
 "else:\n",
 "    assert p.get('complete') is True and c.get('complete') is True and c.get('accepted') is True and c.get('independent') is True\n",
 "    assert isinstance(p.get('physical_reference'), dict)\n",
 "    assert c.get('kernel', {}).get('physical_replay', {}).get('base_consumed') is True\n",
 "    assert c.get('kernel', {}).get('physical_replay', {}).get('delta_count') == len(p['physical_reference'].get('shards', []))\n",
 "PY\n",
 "if grep -Fqx 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL UNKNOWN_RESOURCE' ",D774PLog,"; then printf '%s\\n' 'TASK552_R07_A4_RESOURCE producer=1 checker=1 physical=1 ordinary=1' > ",D774OK,"; else printf '%s\\n' 'TASK552_R07_A4_PASS terminal=POSITIVE producer=1 checker=1 physical=1 ordinary=1' > ",D774OK,"; fi\n");
D774Out:=OutputTextFile(D774Script,false);; if D774Out=fail then Error("task797 shell open"); fi; SetPrintFormattingStatus(D774Out,false); PrintTo(D774Out,D774S); CloseStream(D774Out);
Exec(Concatenation("chmod 700 ",D774Script));; Exec(Concatenation("bash -n ",D774Script));;
if not IsExistingFile(D774Script) then Error("task797 script missing"); fi;
Print("TASK797_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN\n");

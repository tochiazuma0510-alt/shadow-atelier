#############################################################################
## Task763 A4 bordered resume repair v3. ASCII only; producer then checker.
#############################################################################
if not IsBound(D972_R07_A4_TASK552_MODE) or D972_R07_A4_TASK552_MODE<>"ACTUAL_PRODUCTION" then Error("task552 mode"); fi;
D552Producer:="search/d972_r07_word_independent_successor_kernel_v28.py";; D552ProducerBytes:=88560;; D552ProducerSHA:="60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb";;
D552ProducerGeneratedBytes:=88560;; D552ProducerGeneratedSHA:="60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb";;
D552Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v38.py";; D552CheckerBytes:=33177;; D552CheckerSHA:="c69da9e771bd6f18f1a66f9d870f69fb5e318d8e4188fbe68b288686baaee107";;
D552CheckerGeneratedBytes:=33177;; D552CheckerGeneratedSHA:="c69da9e771bd6f18f1a66f9d870f69fb5e318d8e4188fbe68b288686baaee107";;
D552V26:="search/d972_r07_word_independent_successor_kernel_v26.py";; D552V26Bytes:=83978;; D552V26SHA:="63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3";;
D552V36:="crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py";; D552V36Bytes:=39762;; D552V36SHA:="7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb";;
D552V25:="search/d972_r07_word_independent_successor_kernel_v25.py";; D552V25Bytes:=27075;; D552V25SHA:="8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f";;
D552V35:="crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py";; D552V35Bytes:=10246;; D552V35SHA:="c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7";;
D552Proof434:="sol/proof_r07_boundary_quotient_bordered_echelon_v434.md";; D552Proof434Bytes:=10042;; D552Proof434SHA:="78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d";;
D552Audit546:="sol/sol_reply_546_audit_r07_a4_bordered_echelon_resume_v1.md";;
D552Task533:="sol/luna_task_533_r07_a4_bordered_echelon_resume_v1.md";;
D552Reply533:="sol/luna_reply_533_r07_a4_bordered_echelon_resume_v1.md";;
D552Driver48:="search/d972_r07_word_independent_successor_kernel_gha_driver_v49.g";;
D552Release:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip";; D552ReleaseBytes:=841367330;; D552ReleaseSHA:="2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7";;
D552Input:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";; D552Acceptance:="ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json";; D552ProducerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt";; D552CheckerAtt:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt";; D552Verdict:="ci/in/d972_r07_seven_context_roof_presentation_v1.checker.verdict.json";;
D552InputBytes:=31017244;; D552InputSHA:="82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5";; D552AcceptanceBytes:=2722;; D552AcceptanceSHA:="cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4";; D552ProducerAttBytes:=81;; D552ProducerAttSHA:="b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090";; D552CheckerAttBytes:=95;; D552CheckerAttSHA:="260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e";; D552VerdictBytes:=150;; D552VerdictSHA:="ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de";;
D552OrdinaryDir:="ci/out/task552_ordinary_chain";; D552Root:="ci/out/task552_v28_physical";; D552Zip:="ci/out/task552_row27_base.zip";; D552Output:="ci/out/task552_v28_producer.json";; D552PLog:="ci/out/task552_v28_producer.log";; D552COutput:="ci/out/task552_v38_checker.json";; D552Ckpt:="ci/out/task552_v38_checker.checkpoint.json";; D552CLog:="ci/out/task552_v38_checker.log";; D552OK:="ci/out/task552_v50.success";; D552Script:="ci/out/task552_v50.sh";;
D552Authority:=[D552Input,D552Acceptance,D552ProducerAtt,D552CheckerAtt,D552Verdict];;
for D552File in [D552Producer,D552Checker,D552V26,D552V36,D552V25,D552V35,D552Proof434,D552Audit546,D552Task533,D552Reply533,D552Driver48] do if not IsExistingFile(D552File) then Error("task552 missing pin ",D552File); fi; od;
for D552File in [D552Zip,D552OrdinaryDir,D552Root,D552Output,D552PLog,D552COutput,D552Ckpt,D552CLog,D552OK,D552Script] do if IsExistingFile(D552File) or IsDirectoryPath(D552File) then Error("task552 stale output ",D552File); fi; od;
D552S:=Concatenation(
 "#!/usr/bin/env bash\nset -euo pipefail\numask 077\n",
 "command -v curl >/dev/null; command -v sha256sum >/dev/null; command -v timeout >/dev/null; command -v python3 >/dev/null; command -v realpath >/dev/null\n",
 "root=\"$(pwd -P)\"\ntest -f \"$root/",D552Input,"\"\ntest \"$(realpath -- ",D552Input,")\" = \"$root/",D552Input,"\"\n",
 "for authority in ",D552Input," ",D552Acceptance," ",D552ProducerAtt," ",D552CheckerAtt," ",D552Verdict,"; do test -f \"$root/$authority\"; test ! -L \"$root/$authority\"; done\n",
 "test \"$(wc -c < ",D552Input,")\" = ",String(D552InputBytes),"; test \"$(sha256sum ",D552Input," | cut -d' ' -f1)\" = ",D552InputSHA,"\n",
 "test \"$(wc -c < ",D552Acceptance,")\" = ",String(D552AcceptanceBytes),"; test \"$(sha256sum ",D552Acceptance," | cut -d' ' -f1)\" = ",D552AcceptanceSHA,"\n",
 "test \"$(wc -c < ",D552ProducerAtt,")\" = ",String(D552ProducerAttBytes),"; test \"$(sha256sum ",D552ProducerAtt," | cut -d' ' -f1)\" = ",D552ProducerAttSHA,"\n",
 "test \"$(wc -c < ",D552CheckerAtt,")\" = ",String(D552CheckerAttBytes),"; test \"$(sha256sum ",D552CheckerAtt," | cut -d' ' -f1)\" = ",D552CheckerAttSHA,"\n",
 "test \"$(wc -c < ",D552Verdict,")\" = ",String(D552VerdictBytes),"; test \"$(sha256sum ",D552Verdict," | cut -d' ' -f1)\" = ",D552VerdictSHA,"\n",
 "test \"$(wc -c < ",D552Producer,")\" = ",String(D552ProducerBytes),"; test \"$(sha256sum ",D552Producer," | cut -d' ' -f1)\" = ",D552ProducerSHA,"\n",
 "test \"$(wc -c < ",D552Checker,")\" = ",String(D552CheckerBytes),"; test \"$(sha256sum ",D552Checker," | cut -d' ' -f1)\" = ",D552CheckerSHA,"\n",
 "test \"$(wc -c < ",D552V26,")\" = ",String(D552V26Bytes),"; test \"$(sha256sum ",D552V26," | cut -d' ' -f1)\" = ",D552V26SHA,"\n",
 "test \"$(wc -c < ",D552V36,")\" = ",String(D552V36Bytes),"; test \"$(sha256sum ",D552V36," | cut -d' ' -f1)\" = ",D552V36SHA,"\n",
 "test \"$(wc -c < ",D552V25,")\" = ",String(D552V25Bytes),"; test \"$(sha256sum ",D552V25," | cut -d' ' -f1)\" = ",D552V25SHA,"\n",
 "test \"$(wc -c < ",D552V35,")\" = ",String(D552V35Bytes),"; test \"$(sha256sum ",D552V35," | cut -d' ' -f1)\" = ",D552V35SHA,"\n",
 "test \"$(wc -c < ",D552Proof434,")\" = ",String(D552Proof434Bytes),"; test \"$(sha256sum ",D552Proof434," | cut -d' ' -f1)\" = ",D552Proof434SHA,"\n",
 "for frozen in ",D552Audit546," ",D552Task533," ",D552Reply533," ",D552Driver48,"; do test -f \"$frozen\"; done\n",
 "test 14400 -lt 15000; test 8000000000 -lt 8704000000; ulimit -v 8500000\n",
 "mkdir -p ci/out\ntest ! -e ",D552Zip,"; curl --fail --location --retry 3 --silent --show-error ",D552Release," -o ",D552Zip,"\n",
 "test \"$(wc -c < ",D552Zip,")\" = ",String(D552ReleaseBytes),"; test \"$(sha256sum ",D552Zip," | cut -d' ' -f1)\" = ",D552ReleaseSHA,"\n",
 "test ! -e ",D552OrdinaryDir,"; mkdir -p ",D552OrdinaryDir,"\n");
D552S:=Concatenation(D552S,
 "D552OrdinaryName=$(python3 -u - ",D552Zip," ",D552OrdinaryDir," <<'PY'\n",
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
 "D552Ordinary=",D552OrdinaryDir,"/$D552OrdinaryName\ntest -s \"$D552Ordinary\"; test ! -L \"$D552Ordinary\"\n");
D552S:=Concatenation(D552S,
 "producer_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D552Producer," --input ",D552Input," --output ",D552Output," --checkpoint \"$D552Ordinary\" --resume \"$D552Ordinary\" --physical-root ",D552Root," --base-zip ",D552Zip," --base-release-url ",D552Release," --seconds 14400 --rss-bytes 8000000000 > ",D552PLog," 2>&1\n",
 "producer_elapsed=$((SECONDS-producer_start)); test \"$producer_elapsed\" -lt 15000\n",
 "test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D552PLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D552PLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D552PLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D552PLog," || true)\" = 0\n",
 "checker_start=$SECONDS\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",D552Checker," --input ",D552Input," --producer ",D552Output," --output ",D552COutput," --checkpoint ",D552Ckpt," --base-zip ",D552Zip," --seconds 14400 --rss-bytes 8000000000 > ",D552CLog," 2>&1\n",
 "checker_elapsed=$((SECONDS-checker_start)); test \"$checker_elapsed\" -lt 15000\n",
 "test -s ",D552COutput,"; test \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ",D552CLog," || true)\" = 1\n",
 "test \"$(grep -Fc UNKNOWN_INPUT ",D552CLog," || true)\" = 0; test \"$(grep -Fc HARD_STOP ",D552CLog," || true)\" = 0; test \"$(grep -Fc Traceback ",D552CLog," || true)\" = 0\n",
 "python3 - ",D552Output," ",D552COutput," \"$D552Ordinary\" <<'PY'\n",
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
 "if grep -Fqx 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL UNKNOWN_RESOURCE' ",D552PLog,"; then printf '%s\\n' 'TASK552_R07_A4_RESOURCE producer=1 checker=1 physical=1 ordinary=1' > ",D552OK,"; else printf '%s\\n' 'TASK552_R07_A4_PASS terminal=POSITIVE producer=1 checker=1 physical=1 ordinary=1' > ",D552OK,"; fi\n");
D552Out:=OutputTextFile(D552Script,false);; if D552Out=fail then Error("task552 shell open"); fi; SetPrintFormattingStatus(D552Out,false); PrintTo(D552Out,D552S); CloseStream(D552Out);
Exec("chmod 700 ci/out/task552_v50.sh");; Exec("bash -n ci/out/task552_v50.sh");;
if not IsExistingFile(D552Script) then Error("task552 script missing"); fi;
Print("TASK552_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN\n");

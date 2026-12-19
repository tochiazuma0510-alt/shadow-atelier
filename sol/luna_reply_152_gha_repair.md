# Luna 便 152 — GHA DMTCP provisioning repair receipt

指定された `sol/luna_task_152_gha_repair.md`、`AGENTS.md`、受信便、Sol 返信、d972 v2 の六ファイルを先頭から末尾まで読んだ。run `31902666498` と job `95055698114` を確認した。

## 1. run 31902666498 の事実

- workflow: `.github/workflows/d972-dovetail-v2.yml`
- source commit: `acfb39415a9eca599fcc3659c110a6ba2170276d`
- conclusion: `failure`
- failed step: `Install and inventory GAP plus DMTCP`
- exact log: Ubuntu 24.04 の apt が `Package 'dmtcp' has no installation candidate` を返し、exit code 100。
- producer、checker、DMTCP smoke、GAP smoke、checkpoint、数学 campaign、artifact は未実行・未生成。

したがって、この run には数学的 A/B receipt も resume predecessor も存在しない。失敗原因は GAP や worker ではなく、Ubuntu noble の `dmtcp` binary package 欠品である。

再現確認コマンド:

```text
gh run view 31902666498 --json status,conclusion,headSha,jobs,url
gh run view 31902666498 --log-failed
```

## 2. 実施した修理

変更は d972 v2 の workflow と manifest、およびこの返信だけである。apt の `dmtcp` を別名で緩く置き換えることはせず、DMTCP を release source から再現可能に構築する。

固定値:

```text
DMTCP release tag       = v4.2.0
DMTCP release commit    = f8009ce7b4ad211311ca2f72a929b975e4aa1155
archive URL              = https://api.github.com/repos/dmtcp/dmtcp/tarball/v4.2.0
archive SHA-256          = 0288457860517cf3b221da794bbf0bea8804d846fcb629a50181a7225b93a392
archive root             = dmtcp-dmtcp-f8009ce
provisioning SHA-256     = e91b29b61ebb4eb35ce863c2f66b68bfaeed565dc24c63cd9cfeff2b886cebc0
DMTCP contract SHA-256   = 46a1e95024ebb148c01a982828dc58e163166fbcab65afd3fd1393581e5a403b
```

workflow は `gap build-essential ca-certificates curl` のみ apt から導入し、archive を `curl --fail --location --retry 5 --retry-all-errors` で取得、SHA-256 検査後に展開する。`./configure --prefix=$GITHUB_WORKSPACE/.dmtcp-prefix`、`make -j$(nproc)`、`make install` を実行し、以後の全 step はその prefix の `bin` を `PATH` の先頭にする。

さらに `dmtcp_launch`、`dmtcp_command`、`dmtcp_coordinator`、`dmtcp_restart` の `command -v` が prefix 内の実体と一致することを要求する。runtime version receipt には release commit と archive SHA を付加するため、resume 時にも同じ供給物であることが DMTCP/GAP/Python runtime compatibility に結合される。provisioning の digest は dmtcp contract の `provisioning_sha256` として contract hash に含めた。

既存の coordinator、`--kcheckpoint`、open-file checkpoint、stateful restart smoke、GAP worker-v2 smoke、secret-free `env -i`、fail-closed terminal gate は変更していない。

## 3. 変更ファイルと最終 SHA-256

```text
.github/workflows/d972-dovetail-v2.yml
  636c2e5ffd36ad053446d30d9d2fd7ea773f4f14b375d6745c03c766172ed8d7
search/d972_dovetail_manifest_v2.json
  c30d101d5156e25b4a800d85da3730bd3ce1711f114ab52c531afbcb95caa9ef
search/d972_dovetail_worker_v2.g
  7367780a6c11fa65aeafdf8214065d881141b7461d2d71eadac8db6ea4bd98f0
search/d972_dovetail_producer_v2.py
  8bd965efa7c5564478b277a1649dd2dfaa01f022619c99590de95be92bbed5dc
search/check_d972_dovetail_v2.py
  46445ae5cbea96c87b3548e1df227fc546d895a0d64f3c0a7fd9c74cf8a6e4b2
search/d972_dovetail_state_schema_v2.json
  85acbb14729ddfec366564b8663cdb085ca21bf329a386fca616bef2c23cae78
```

前回から変わらない四つの v2 code/schema hash も再計算して記載した。manifest 変更により producer self-test の新しい binding set SHA-256 は `1124f7c47449402537f1839e222979d0d72bd955553a6815f45916d59f5667b3` である。

## 4. 実行した検査

すべて PASS:

```text
python -B search/d972_dovetail_producer_v2.py --self-test
  status=PASS
  contract_sha256=46a1e95024ebb148c01a982828dc58e163166fbcab65afd3fd1393581e5a403b
  binding_set_sha256=1124f7c47449402537f1839e222979d0d72bd955553a6815f45916d59f5667b3

python -B search/check_d972_dovetail_v2.py --self-test
  status=PASS
  negative_cases=11
  independent_calibration_positive=PASS
  independent_calibration_tamper_negative=2
  partial_checkpoint_terminal_authority=false

embedded Python heredoc compile from parsed workflow YAML
  11 blocks PASS

workflow YAML parse
  PASS

manifest JSON parse, canonical provisioning digest, canonical contract digest
  PASS

git diff --check -- workflow and manifest
  PASS
```

Windows 側では Linux `apt`、DMTCP source build、POSIX coordinator/restart、GAP smoke を実行できないため、これらを local cross-check と称していない。次の GHA run が provisioning、stateful restart、実 GAP smoke を fail-closed に実証する。

## 5. 親 broker への dispatch 指示

commit/push/dispatch は行っていない。親が上記 workflow と manifest を含む commit を作成して push した後、次を初回入力にする。

```text
workflow: .github/workflows/d972-dovetail-v2.yml
resume_run_id: ""
slice_minutes: "240"
```

run `31902666498` は失敗 artifact を持たないため、そこから resume してはならない。新 commit を ref にした fresh dispatch が正しい。source commit、workflow SHA、manifest contract SHA、DMTCP archive SHA が一致しない場合は実行せず fail closed とする。

成功しても `UNKNOWN_RESUME` は数学的結論ではなく、直ちに同一最新 artifact を継続する。`A_WITNESS_CROSSCHECKED` と `final-v2-completion.json` の完全な final seal が揃うまで A/B を宣言しない。timeout、cap、nontermination、checkpoint から B は推論しない。

```text
RUN_31902666498_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31902666498_FAILURE=APT_DMTCP_NO_CANDIDATE;
DMTCP_PROVISIONING=PINNED_SOURCE_V4.2.0;
DMTCP_ARCHIVE_SHA256=0288457860517cf3b221da794bbf0bea8804d846fcb629a50181a7225b93a392;
REPAIR_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
DISPATCH_REQUIRED=YES;
```

## 6. v2 repair — run 31904750698 (`--version` probe)

親から指定された run `31904750698`（job `95060721958`、source commit `2470d8cb77bf0dc40544274be2ee8259ec6dcd36`）を追加監査した。source download の SHA 検査、展開、configure、make、make install はすべて成功している。失敗はその直後で、数学処理には到達していない。

### 6.1 source-level cause audit

DMTCP v4.2.0 source archive の `src/dmtcp_launch.cpp` では、`processArgs` の

```cpp
} else if ((s == "--version") && argc == 1) {
  printf("%s", DMTCP_VERSION_AND_COPYRIGHT_INFO);
  exit(0);
}
```

が確認できる。一方、同じ archive の `src/dmtcp_command.cpp` は version 表示後に `return 1`、`src/dmtcprestartinternal.cpp` の restart probe は `exit(0)` である。従って `--version` の終了コードを一律に「表示成功なら常に zero」と仮定するのは危険であり、run 31904750698 の実環境で `dmtcp_launch --version` が `set -e` の assignment を停止させたことを、output を隠したまま無視しないよう修理した。

新 probe は `set +e` の狭い範囲で終了コードを取得し、次を全て要求する。

1. 終了コードが manifest の `version_probe.allowed_exit_codes = [0,1]` に含まれる。
2. captured output に `DMTCP` が含まれる。
3. captured output に manifest 固定 release tag `v4.2.0` の version token `4.2.0` が含まれる。
4. `dmtcp_launch`、`dmtcp_command`、`dmtcp_coordinator`、`dmtcp_restart` は従来どおり pinned prefix の実体である。
5. runtime receipt は `version_probe_exit`、source commit、archive SHA を結合する。

従って、任意の非 zero を飲み込む変更ではない。version output の内容、pinned source archive、4つの binary path、後続の help gate、stateful restart smoke が全て残り、異常な status/output は fail-closed のままである。今回の実行では source 内の launch 分岐は zero を明記しているため、実際の status が 1 でも正しい固定 output がなければ停止する。

### 6.2 v2 変更と新 digest

`search/d972_dovetail_manifest_v2.json` の provisioning に version probe policy を追加し、provisioning digest と contract digest を更新した。

```text
provisioning_sha256 = 425dafd0b4a303a8c6b1f59df2a241825382109ca84ddcfe578eb21158ff7570
contract_sha256     = 8fc91988171621c78e5d674f37f14fd546d487d9a77665934a8c0cd6a0c54ffd
producer binding    = 5999ea1750af283186d09e8810afbac78dc8a5c4387514b039a240082596ec29
workflow SHA-256    = 455fb21a440ad93cdea8d9c789651d17fa4b3cdea4ce8674616a2a7d419c8886
manifest SHA-256    = 7baa250272f5aa5f4add3d481db87be85a2f07cd5f976beb6930fbe114283195
```

### 6.3 v2 tests

```text
python -B search/d972_dovetail_producer_v2.py --self-test       PASS
python -B search/check_d972_dovetail_v2.py --self-test          PASS
workflow YAML parse                                             PASS
embedded Python heredocs                                        11/11 PASS
canonical provisioning + contract digest                        PASS
git diff --check (workflow, manifest, reply)                     PASS
```

この session では Linux binary の直接起動はできないため、run 31904750698 の observed status をローカルで捏造していない。次の fresh dispatch は、上記 v2 workflow/manifest を含む親 commit に対して `resume_run_id=""`, `slice_minutes="240"` とする。run 31904750698 は失敗 artifact を持たず、resume 対象ではない。

```text
RUN_31904750698_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31904750698_FAILURE=POST_INSTALL_DMTCP_VERSION_PROBE;
VERSION_PROBE=CAPTURED_OUTPUT_PLUS_PINNED_TOKEN_AND_ALLOWED_RC;
REPAIR_V2_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 7. v3 correction — run 31904750698 attribution retracted

Sol の親監査を受理し、§6 の帰属を訂正する。run `31904750698` のログは `make install` の最後で止まっており、silent command substitution のどれが nonzero だったかはログだけから特定できない。従って、§6 が「`dmtcp_launch --version` が停止原因」と断定したのは不正確であり、**その attribution を撤回する**。

凍結した v4.2.0 source の一次確認結果は次のとおりである。

- `src/dmtcp_launch.cpp:234-239`: `--version` は `printf` 後 `exit(0)`。
- `src/dmtcp_command.cpp:86-91`: `--help` と `--version` は表示後 `return 1`。
- `src/dmtcprestartinternal.cpp:696-701`: `dmtcp_restart --help` は表示後 `exit(0)`。

このため、v3 は probe semantics を source と一致する exact policy にした。

```text
dmtcp_launch --version       allowed exit = [0]
dmtcp_command --help         allowed exit = [1]
dmtcp_restart --help         allowed exit = [0]
```

各 command はそれぞれ狭い `set +e` 範囲で output と status を捕捉し、manifest宣言の exact status を要求する。`dmtcp_command --help` は `--kcheckpoint`、`dmtcp_restart --help` は `--ckptdir` を必須 token とする。launch probe は `DMTCP` と `4.2.0` を必須とする。任意の nonzero を許容する処理ではなく、source-pinned executable、output token、exact exit code、後続 stateful restart smoke の全てが残る。

v3 manifest provisioning policy と contract は更新済みである。

```text
provisioning_sha256 = 37d739ea0a6775ff119e98e43e083541e954bd473fc2de89d10049655c39de50
contract_sha256     = 1c97981e298d33f342a6ee9e60b8449889c2450e1d986c69826e743d7b63ccf1
producer binding    = 325c2e2868ba5c7bb9566035dc66bf48dc52fbcfcd6189ab7c9939423fe8f4c6
```

検査結果:

```text
producer v2 self-test                       PASS
checker v2 self-test                        PASS
workflow YAML parse                         PASS
embedded Python heredocs                    11/11 PASS
canonical provisioning/contract digest      PASS
policy semantic assertions                   PASS
git diff --check                             PASS
```

v3 の最終ファイル SHA-256 は次のとおり。

```text
.github/workflows/d972-dovetail-v2.yml      732a899f286403014baf988b777788e13c48eaa29e98e1b50cb70a5362f6ebeb
search/d972_dovetail_manifest_v2.json       4f6b946e93c271c487ef790f6f0363fe9bdbd0afc646504afe174bc96954fbc7
```

上記はv3 policyを含む実ファイルの再計算値である。run `31904750698` は数学未到達・artifactなしであり、再dispatch はこのv3 workflow/manifestを含む fresh commit に対してのみ行う。`resume_run_id=""`, `slice_minutes="240"`。commit/push/dispatch は行っていない。

```text
RUN_31904750698_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31904750698_ATTRIBUTION_V2=RETRACTED;
V3_PROBE_POLICY=SOURCE_EXACT_LAUNCH0_COMMAND_HELP1_RESTART_HELP0;
REPAIR_V3_STATUS=READY_FOR_PARENT_AUDIT;
```

## 8. v4 correction — run 31905492945 Bash parser failure

run `31905492945`（job `95062483505`、source `f396e8cc`）を監査した。DMTCP source download/hash/configure/make/make install の失敗ではない。生成された install step は build後、line 46 の

```text
syntax error in conditional expression: unexpected token `;'
```

で Bash parser により停止した。従って v3 の三つの probe は一つも実行されておらず、status や output の証拠として扱わない。

原因は、manifestのsingleton policy membershipを Bash wildcard `[[ " ... " == *" ... "*" ]]` で判定した式である。この形式を workflow から全て除去した。

v4 は各 policy を Python の一行 loader で読み、`assert len(x)==1` を通った declared singleton code を得て、実測statusを単純な

```bash
test "$actual_rc" = "$declared_rc"
```

で比較する。比較対象は次の固定値である。

```text
dmtcp_launch --version       declared=0
dmtcp_command --help         declared=1
dmtcp_restart --help         declared=0
```

これにより wildcard、glob、semicolonを含むfragile conditionalは残っていない。policyがsingletonでなければ loader 自体が停止し、status mismatch、必須出力token欠落、pinned binary path不一致も従来どおり fail-closed である。

さらに expensive な source build より前、checkout lock の直後に `Bash syntax gate for exact DMTCP inventory step` を追加した。gateは別のfixtureを再入力せず、現在の `.github/workflows/d972-dovetail-v2.yml` から `Install and inventory GAP plus DMTCP` の実際の `run: |` blockを `awk` で `$RUNNER_TEMP` に抽出し、`bash -n` する。したがって同じ構文エラーは build時間を消費する前に検出される。

v4で追加のmanifest内容はなく、contract/provisioning digestは変更しない。

```text
contract_sha256       = 1c97981e298d33f342a6ee9e60b8449889c2450e1d986c69826e743d7b63ccf1
provisioning_sha256   = 37d739ea0a6775ff119e98e43e083541e954bd473fc2de89d10049655c39de50
producer binding       = 3437024fe4ce3823ac3701f744c2edb6ea4b7b71820415b05879aa368921d713
workflow SHA-256       = 80040dc42da759a62b43fc6164d7fe0ea0999f9d88685c5b8e86b6f02bb96848
manifest SHA-256       = 4f6b946e93c271c487ef790f6f0363fe9bdbd0afc646504afe174bc96954fbc7
```

v4 tests:

```text
producer v2 self-test                       PASS
checker v2 self-test                        PASS
workflow YAML parse                         PASS
embedded Python heredocs                    11/11 PASS
canonical provisioning/contract digest      PASS
singleton policy assertions                 PASS
git diff --check                             PASS
```

run `31905492945` は数学未到達・artifactなしであり、resume対象ではない。親brokerがv4を含むfresh commitをpush後、`resume_run_id=""`, `slice_minutes="240"` で再発火する。commit/push/dispatch は行っていない。

```text
RUN_31905492945_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31905492945_FAILURE=BASH_PARSE_IN_WILDCARD_MEMBERSHIP_CONDITIONAL;
V4_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 9. v5 correction — run 31905951044 dash-leading grep token

run `31905951044`（job `95063656915`）を確認した。v4のBash syntax gate、source build、version probe、help status probeは通過している。inventory末尾で

```text
grep: unrecognized option '--kcheckpoint'
```

となり exit 2 で停止した。原因はmanifest由来のdash-leading tokenを `grep -Fq "$dmtcp_command_help_token"` としており、grepがpatternをoptionとして解釈したことである。

workflow全体を監査し、外部/manifest由来のrequired token検索をすべて `grep -Fq -- "$token"` にした。対象はlaunch version token、`--kcheckpoint`、`--ckptdir` の三箇所である。固定文字列 `DMTCP`、hex completion regex、secret scanはtoken由来ではないため変更不要である。

同じ実inventory block内に回帰試験も追加した。manifest tokenがそれぞれ `--kcheckpoint` / `--ckptdir` であることを確認し、各token自身を

```bash
printf '%s\n' "$token" | grep -Fq -- "$token"
```

で検索する。従ってdash-leading option解釈の再発を、実際に使うinventory blockで検出する。checkout直後の実block `bash -n` gateも維持した。

manifest/contractは変更していない。

```text
contract_sha256       = 1c97981e298d33f342a6ee9e60b8449889c2450e1d986c69826e743d7b63ccf1
provisioning_sha256   = 37d739ea0a6775ff119e98e43e083541e954bd473fc2de89d10049655c39de50
producer binding       = d59f4c6c17dd7a43e97884eadafe586e1336583a44ae81b3afcec0b152bc8bd5
workflow SHA-256       = 87141c80e12ff7c956f914355c20ade0cd6f5e80087cba36537fdb67a296a6b0
manifest SHA-256       = 4f6b946e93c271c487ef790f6f0363fe9bdbd0afc646504afe174bc96954fbc7
```

検査結果:

```text
producer v2 self-test                       PASS
checker v2 self-test                        PASS
workflow YAML parse                         PASS
embedded Python heredocs                    11/11 PASS
canonical provisioning/contract digest      PASS
grep token audit (all required tokens)      PASS
git diff --check                             PASS
```

WindowsのGit Bashは既知のsignal-pipe Win32 error 5で起動できず、local `bash -n`直接実行は不可だった。しかしGHAで実際のworkflow blockを抽出して実行するsyntax gateを追加済みであり、v5の変更はそのgate自体にも含まれる。run `31905951044` は数学未到達・artifactなし。親brokerがv5を含むfresh commitをpush後、`resume_run_id=""`, `slice_minutes="240"` で発火する。commit/push/dispatchは行っていない。

```text
RUN_31905951044_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31905951044_FAILURE=DASH_LEADING_REQUIRED_TOKEN_GREP;
V5_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 10. v6 correction — run 31906350857 DMTCP checkpoint-kill semantics

run `31906350857`（job `95064698522`、source `15ad4e668c5cf3fa2b451218751c5cb14570e85e`）を実測ログと固定 v4.2.0 sourceの両方で監査した。inventory と static tests は成功している。stateful smoke は coordinator開始後、

```text
Computation was checkpointed and killed.
```

を出力して step exit 2 で停止した。

source `src/dmtcp_command.cpp` は `--kcheckpoint` を `K` commandへ変換し、`CoordCmdStatus::ERROR_NOT_RUNNING_STATE` の場合に上の成功メッセージを表示し、その直後 `return 2` する。従ってこれは失敗ではなく、DMTCP 4.2.0の checkpoint-and-kill 成功時の client exit semantics である。runの出力とsourceのstatusが一致する。

同じ source の `ProcessInfo::setCkptDir` は checkpoint directory直下を image rootにし、`CKPT_FILE_SUFFIX` は `.dmtcp`。restart scriptの正本名は `dmtcp_restart_script.sh`。v6 manifestに次を追加した。

```json
{
  "argv": ["dmtcp_command", "--kcheckpoint"],
  "allowed_exit_codes": [2],
  "required_output_tokens": ["Computation was checkpointed and killed."],
  "image_glob": "*.dmtcp",
  "image_max_depth": 1,
  "restart_script": "dmtcp_restart_script.sh"
}
```

manifest policyはinventory stepからGITHUB_ENVへ exact値を渡す。stateful smokeとproduction checkpointの両方で、`set +e` の狭い範囲で command output/statusを捕捉し、status=`2`、success token、restart script、少なくとも一つの `.dmtcp` imageを全て要求する。smokeの後続 restart、同一 token completion、productionの `seal-envelope` image/hash検査は維持している。production側の従来の `set -e`による潜在停止も閉じた。

contract/provisioning digestは更新済み。

```text
contract_sha256       = 8526cf912a0978530be4bc4483a3a5277bbe281e9b8bb0a4457817239a60b903
provisioning_sha256   = 11b344f5af7c4057f64bbb2a251626b4394b0e12c5a3bc9649dabce34129cfca
producer binding       = b716579cf4991b66b6f705aa76002abfa611c6c9f6bebfc76f8cdaa011c03a41
workflow SHA-256       = fa7bf1decf4718873e65fbe8700a7b6a52291a80d73794af68736c9c99595e92
manifest SHA-256       = dee97f16928ab91faa7ae15104a72c19711c75a5e2650f38e44d8ba3a61b7769
```

検査結果:

```text
producer v2 self-test                       PASS
checker v2 self-test                        PASS
workflow YAML parse                         PASS
embedded Python heredocs                    11/11 PASS
canonical provisioning/contract digest      PASS
checkpoint-kill policy (exit=2, depth=1)    PASS
grep/token audit                             PASS
git diff --check                             PASS
```

run `31906350857` は数学未到達・artifactなしであり、resume対象ではない。親brokerがv6を含むfresh commitをpush後、`resume_run_id=""`, `slice_minutes="240"` で発火する。commit/push/dispatchは行っていない。

```text
RUN_31906350857_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31906350857_FAILURE=EXPECTED_DMTCP_KCHECKPOINT_EXIT_2_UNHANDLED;
V6_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 11. v7 correction — campaign driver repeated producer/checker loop

The v6 smoke repair remains intact. An audit of run `31906350857` also exposed
that `campaign_driver` returned after exactly one producer cell and one checker
call. That made a 240-minute DMTCP slice behave as one-cell-per-run, rather
than keeping the checkpointed process alive until the external
`dmtcp_command --kcheckpoint`.

The v7 repair changes only the bound producer, manifest, and this reply:

- A fresh launch with no `state.json` enters producer first, allowing v2 to
  materialize the seed. Existing `CALIBRATION_PENDING`/`CHECKER_PENDING` states
  enter the checker; `UNKNOWN/RESUME` and `CONTINUE` re-enter producer.
- Every producer/checker phase must write a new 64-hex state checkpoint hash;
  unchanged state is a fail-closed `STATE_STOP` busy-loop guard. Any unknown
  nonterminal status is also fail-closed. Only a terminal state returns
  naturally; a DMTCP checkpoint-kill remains the external interruption point.
- The v2 adapter now replaces the legacy fallback enumerator deadline with
  `float("inf")`, and already ignores legacy subprocess timeout arguments.
  Thus no inner cell/fallback wall clock can end the campaign; the workflow's
  supervisor is the only clock. Ledger and checker agreement still occur at
  each required phase before the next producer iteration.
- The producer self-test includes a fixture for
  absent -> producer `CALIBRATION_PENDING` -> checker unlock -> producer
  `CHECKER_PENDING` -> checker -> next producer -> terminal phase selection.

The manifest contract records `producer_checker_loop`, per-phase hash
progress, `internal_cell_timeout=false`, and
`legacy_fallback_deadline_ignored=true`; its contract digest was recomputed
fail-closed.

```text
contract_sha256       = 8dc56a0a64a7eb6da4fbe01e20b9055b55d9909bb246a1d4cc9150a92e09b0af
provisioning_sha256   = 11b344f5af7c4057f64bbb2a251626b4394b0e12c5a3bc9649dabce34129cfca
producer binding       = 04bd7a76cace80445822c31747e8499ab79ce478bbc923ecc08bc27d1ab055e1
producer v2 SHA-256    = f13e34832d14f27e503aea342dab6d1e655ee070b28f251f255bae0700e21b27
workflow SHA-256       = fa7bf1decf4718873e65fbe8700a7b6a52291a80d73794af68736c9c99595e92
manifest SHA-256       = 256ca51a13d63f5030cf46f79755c3afe469d71ba9cda73d3a2d439f8e0c71eb
```

```text
producer v2 self-test (campaign_loop_fixture)  PASS
checker v2 self-test                         PASS
Python compile                               PASS
canonical contract/checkpoint policy digest  PASS
legacy deadline suppression audit            PASS
git diff --check                             PASS (after final check)
```

No GHA dispatch/commit/push was performed. The parent broker should commit
the intended v6/v7 repair files (workflow, manifest, producer, and this
reply) and dispatch a fresh 240-minute run; prior run
`31906350857` reached no mathematics and remains a checkpoint-semantics
failure, not a campaign result.

```text
RUN_31906350857_MATH_STATUS=NO_CAMPAIGN_REACHED;
V7_FAILURE=ONE_CELL_CAMPAIGN_DRIVER_RETURN;
V7_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 12. v8 correction — GAP 4.13 environment accessor compatibility

GHA run `31907793975` / job `95068214317` reached the DMTCP GAP-v2 smoke
worker and then stopped before the mathematical self-test with:

```text
Error, Variable: 'GetEnv' must have a value
```

The source audit found that GAP 4.13 has no `GetEnv` global, while the v2
worker loads the frozen v1 library before its own provenance code; the v1
library contains all of the mode/task environment reads. The repair installs
a compatibility `GetEnv(name)` only when that global is unbound, *before* the
v1 library is read. It reads the core `GAPInfo.SystemEnvironment` record and
returns `fail` for an absent name, preserving every existing fallback branch.
The v2 task-path reads now also use the fallback wrapper explicitly. Existing
newer GAP versions retain their native `GetEnv` implementation.

The manifest contract now binds this compatibility rule and its missing-value
semantics. No v1 source was changed and its expected SHA gate remains intact;
all v1 `GetEnv` calls are covered by the pre-load compatibility definition.

```text
run_id                  = 31907793975
job_id                  = 95068214317
failure                 = GAP_4_13_UNBOUND_GetEnv_BEFORE_MATH
contract_sha256         = fbce232bab9c1b658529f2e31dacc17f47dee3f48a899d93660cc25322c09b16
provisioning_sha256     = 11b344f5af7c4057f64bbb2a251626b4394b0e12c5a3bc9649dabce34129cfca
worker_v2_sha256        = 785a259d9674d896939613d1d3938fb04031f1698af2d6852cc2ad59792a61fa
workflow_sha256         = fa7bf1decf4718873e65fbe8700a7b6a52291a80d73794af68736c9c99595e92
manifest_sha256         = 21715258c1083d8e4ffe4efa3ab639a5295756d25b2c8f2f66c3e149ec6dc246
```

```text
producer v2 self-test                 PASS
checker v2 self-test                  PASS
Python compile                         PASS
contract canonical digest              PASS
GetEnv coverage/static ordering audit  PASS
local GAP launch                      BLOCKED (known Win32 signal-pipe error 5)
```

No commit, push, or dispatch was performed by Luna.

```text
RUN_31907793975_MATH_STATUS=NO_CAMPAIGN_REACHED;
V8_FAILURE=GAP_4_13_GetEnv_UNBOUND;
V8_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 13. v9 correction — GAP 4.13 byte-faithful v1 library materialization

Fresh GHA run `31908356471` / job `95069552544` passed the v8
environment-accessor gate, then failed while loading the generated v1 GAP
library. The actual temporary file contained a lone `.` at the source `od;`
boundary (line 92), producing `Badly formed number` and leaving
`D972CanonicalTable` unbound. This is a runtime materialization failure before
the mathematical smoke, not a mathematical result. The frozen v1 source was
not edited.

The v2 loader now uses GAP's `FileString(path,prefix)` rather than
`PrintTo(path,prefix)`, then immediately reads the file back with
`StringFile(path)` and requires exact equality with the normalized source
prefix before `Read(path)`. The manifest contract binds this writer,
round-trip equality, and the explicit `PrintTo` prohibition. The existing
full-source SHA gate remains before normalization, and the v1 API remains
unchanged.

```text
run_id                           = 31908356471
job_id                           = 95069552544
failure                          = GAP_4_13_CORRUPT_GENERATED_V1_PREFIX
contract_sha256                  = 6d46cf81b4ab73c2e1f1f070972dcef620851718974d23e43e5abf684a25897b
provisioning_sha256              = 11b344f5af7c4057f64bbb2a251626b4394b0e12c5a3bc9649dabce34129cfca
worker_v2_sha256                 = ed1de9c0a36e115bde1a5c18d5211f346496f558d0e6b75031fe89c38163293b
manifest_v2_sha256               = 655467b86e46263952532eef1cb9e5c8dc2541898d6fd122ec4a16504fd86125
producer_v2_sha256               = f13e34832d14f27e503aea342dab6d1e655ee070b28f251f255bae0700e21b27
workflow_sha256                  = fa7bf1decf4718873e65fbe8700a7b6a52291a80d73794af68736c9c99595e92
binding_set_sha256               = e991d54f9594cfad1df0045151edfe33d42b9cd779911cb6e66a620867eac0e4
```

```text
producer v2 self-test                         PASS
checker v2 self-test                          PASS
Python compile                                PASS
canonical contract digest                    PASS
FileString round-trip/static loader audit     PASS
GAP 4.13 local launch                         BLOCKED (known Win32 signal-pipe error 5)
C4 producer prior attempt                     TIMEOUT_180S_NO_OUTPUT (no JSON; not a result)
```

The C4 freeze artifact remains preserved; its producer attempt was terminated
after the 180-second bound without output and therefore supplies no Ext/lift
or A/B conclusion. No commit, push, or dispatch was performed by Luna.

```text
RUN_31908356471_MATH_STATUS=NO_CAMPAIGN_REACHED;
V9_FAILURE=GAP_4_13_PRINTTO_CORRUPTED_V1_PREFIX;
V9_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

## 14. v10 correction — frozen selftest payload compatibility and smallgrp

Run `31908723553` / job `95070463128` passed the FileString materialization
repair and loaded the complete worker, but the Python unwrap rejected the
real v1 selftest payload. Source audit at frozen v1 lines 1479--1496 shows
that this legacy selftest emits `schema` and `mode` but intentionally has no
`status`; production candidate/shadow emitters do have `status`. The v10
adapter therefore permits only the exact legacy selftest shape: v1 schema,
`mode=selftest`, no status field, envelope status `PASS`, `all_pass=true`, and
the complete fixed selftest key set. Candidate and shadow-fiber payloads still
require exact payload/envelope status equality. The producer selftest now
contains a negative candidate-without-status fixture, which must fail.

The same run showed GAP 4.13 warnings for unbound `SmallGroupsAvailable` and
`AllSmallGroups`. The v2 preamble now fail-closed loads `smallgrp` before the
frozen v1 library; the workflow installs the matching `gap-smallgrp` package.
No frozen v1 source was changed. The manifest binds both compatibility rules.

```text
run_id                           = 31908723553
job_id                           = 95070463128
failure                         = V2_UNWRAP_LEGACY_SELFTEST_STATUS_MISMATCH
contract_sha256                 = 269357ed40427837c3b71cf695e3a157a37653a6e2632da444f23fde8d8608f2
provisioning_sha256             = 11b344f5af7c4057f64bbb2a251626b4394b0e12c5a3bc9649dabce34129cfca
worker_v2_sha256                = 901141fddbbe4ddcb73cb774631d4a4ff0877d23fb32a19b29e008a0895a683e
manifest_v2_sha256              = 5d6e168f213ab290f1dacccedb3ed3a59acad94651eb1a8507335373a85e631a
producer_v2_sha256              = a3dc3cd11805d97655a53788b56b2748d7f63341a4e991c8422c266743852c78
workflow_sha256                 = 86806791346ed4cf9063a7c4fefaaa2c3aa414decc32973a3b4efa5633a41d7f
binding_set_sha256              = dda302e19c8ca13c99e1eada4f5a5b66ed48b37819fb6e1f7ecb15d060f79b76
```

```text
producer v2 self-test (including missing-status negative) PASS
checker v2 self-test                                   PASS
Python compile                                         PASS
canonical contract digest                             PASS
GAP smallgrp load ordering/static audit                PASS
local GAP launch                                       BLOCKED (known Win32 signal-pipe error 5)
```

No commit, push, or dispatch was performed by Luna. The C4 producer completed
after the earlier 180-second shell bound (the process itself took 278.7 s):
`COMPLETE_NO_RETAINED_CLASS`, 16 pairs, output SHA
`3181caf27f5a42431315f235e66873fb9a8a69058befd275079fec673e67fbf6`.

```text
RUN_31908723553_MATH_STATUS=NO_CAMPAIGN_REACHED;
V10_FAILURE=LEGACY_SELFTEST_STATUS_ABSENT_AND_SMALLGRP_UNLOADED;
V10_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

### v10 audit correction (final hashes)

The post-v10 audit required two fail-closed corrections: GAP package loading
now uses the repository idiom `LoadPackage("smallgrp") <> true`, and the
candidate missing-status negative fixture recomputes its authority
`checkpoint_sha256` before invoking the unwrap gate; the fixture additionally
asserts the status-mismatch error itself. The contract and bindings below are
the final values for this lane.

```text
contract_sha256                 = fc64a274d3236288c4117a223533a3172ac14bb934c4cfcc8564d7c17745aa1f
worker_v2_sha256                = dded1f9e2822c8cb21be863f6a1b09604628bc8a8e3bb1d8e374961f6b186cd8
manifest_v2_sha256              = 5d4ac096b657c50cae2887392bb86028ee82e8faed7688c53253f33fce1c07cd
producer_v2_sha256              = 625e51e8445aa547e97ad0210615a008bbabab11ce6ad4aaa5cfd6d2ea42d753
workflow_sha256                 = 86806791346ed4cf9063a7c4fefaaa2c3aa414decc32973a3b4efa5633a41d7f
binding_set_sha256              = 0c4a8066cc3668d5c195a003996a9d35265dd19737f7c3b8576f397d6f0f5787
```

```text
producer v2 self-test (real negative authority + status gate) PASS
```

### v10 audit correction 2 — smallgrp API globals (final)

The GAP 4.13 preamble now also requires `IsBound(SmallGroupsAvailable)` and
`IsBound(AllSmallGroups)` after the exact `LoadPackage("smallgrp") <> true`
gate. This closes the next API-availability ambiguity before kernel-catalog
execution. The final contract and binding values are:

```text
contract_sha256                 = 78ce564e6a443f95d52763b21d292af71113bb57a30b59cab36f41819f7d6cb8
worker_v2_sha256                = 868a22e5dd621a01c8765c8bb859a645f71d3f7245cddb93b171fc1e72d06590
manifest_v2_sha256              = 16dc045696c11adcab7e2f0a911a2700a6f1059917797afeef9c5f9836622e02
producer_v2_sha256              = 625e51e8445aa547e97ad0210615a008bbabab11ce6ad4aaa5cfd6d2ea42d753
workflow_sha256                 = 86806791346ed4cf9063a7c4fefaaa2c3aa414decc32973a3b4efa5633a41d7f
binding_set_sha256              = e51662a3aa4c2b7b64b663e4ab43b7fc62154c7bc0d01862e928bc1e027f8feb
```

```text
producer v2 self-test                         PASS
smallgrp package/API static binding audit     PASS
```

## 15. v11 correction — GAP 4.12.1 `Group`/MTC compatibility at base-audit

Run `31909445026` / job `95072212083` (source
`acdefa548931b8e3e420788aaa936d7409e5a66f`) reached the stateful worker after
the earlier smoke gates, then stopped in `base-audit` with GAP's `Group`
usage error. The frozen v1 source contains one call at line 277,
`Size(Group(a1,a2))`, where `a1` and `a2` are mappings. GAP 4.12.1 does not
accept that varargs mapping form. The exact compatibility form is
`Size(Group([a1,a2],IdentityMapping(G9)))`; a focused GAP probe accepted it.

The same audit exposed a second GAP 4.12/4.16 API incompatibility in the v2
exact-embedding gate: `PresentationSubgroupMtc(P,Hsub,"h",0)` rejects the
optional integer argument. The compatible three-argument call is now used by
the v2 gate, and the single matching frozen-v1 occurrence is rewritten in the
temporary materialized prefix. The frozen v1 file remains byte-for-byte
unchanged and its SHA gate is still checked before either rewrite.

Both rewrites are fail-closed: each needle is counted in the normalized
prefix and must occur exactly once; count drift aborts before `Read`. The
manifest separately binds both replacement counts, the exact source needles,
the replacements, and the frozen-source digest gate. The emitted envelope
also records both rewrite contracts. No mathematical result was reached by
the failed run.

```text
run_id                           = 31909445026
job_id                           = 95072212083
source_sha                       = acdefa548931b8e3e420788aaa936d7409e5a66f
failure                          = GAP_4_12_Group_MAPPING_VARARGS_BASE_AUDIT
secondary_compatibility          = PresentationSubgroupMtc_OPTIONAL_ARG_REJECTED
frozen_v1_sha256                  = 323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd
contract_sha256                  = fb2ecb913067d7b13d03cc2a9cab41e11082838f6f7f773bff8f19b7d6ad2aff
worker_v2_sha256                 = 08ef58f47263341e899d941406ab9e8e68f5b9fd934f31ca24c48b84b94130ae
manifest_v2_sha256               = d817860c44b62f6c206b7abc8835dbd576ac64341db05fe36e9404052a2a2181
producer_v2_sha256               = 625e51e8445aa547e97ad0210615a008bbabab11ce6ad4aaa5cfd6d2ea42d753
checker_v2_sha256                = 46445ae5cbea96c87b3548e1df227fc546d895a0d64f3c0a7fd9c74cf8a6e4b2
workflow_sha256                  = 86806791346ed4cf9063a7c4fefaaa2c3aa414decc32973a3b4efa5633a41d7f
binding_set_sha256               = b454d3b611b4adcc5b7a29a33103a677cc6a15e543a46a0fb11be84118565238
```

```text
producer v2 self-test                         PASS
checker v2 self-test                          PASS
Python compile (producer/checker)             PASS
canonical manifest contract digest            PASS
frozen-v1 SHA and rewrite-count audit         PASS (1 + 1)
focused Group mapping compatibility probe     PASS (A=2)
exact-gate staged probe                       PASS (both positive/negative cases)
complete v2 GAP selftest                      PASS (prior lane run; PASS/all_pass=true)
current local GAP rerun                       BLOCKED (Win32 signal-pipe error 5)
git diff --check (bound files)                 PASS
```

The current local launch block is an environment/process permission failure,
not a substituted mathematical outcome. No commit, push, or dispatch was
performed by Luna; parent remains the sole broker for a fresh GHA run.

```text
RUN_31909445026_MATH_STATUS=NO_CAMPAIGN_REACHED;
V11_FAILURE=GAP_4_12_MAPPING_GROUP_AND_MTC_API_COMPATIBILITY;
V11_STATUS=READY_FOR_PARENT_COMMIT_AND_FRESH_GHA;
```

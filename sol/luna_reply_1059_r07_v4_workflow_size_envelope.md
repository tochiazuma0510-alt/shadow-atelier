# Task1059 — 固定 v4 path の軽量 envelope-v2 提案

F1. **作者最終票。起動包装の静的提案は完成、具体的再承認と実 GHA は未了。** Task1059・固定 path 補遺1060・司令塔2191 ack を全文読了した。本便は WF 作者としての作業であり、自案の独立監査票ではない。変更は指定 TEMP `shadow-atelier-audit163/task1059/` と本返信だけ。既存 P/C/WF、受領親、driver 原本、registry、1055/1057 返信を変更していない。Python/import/AST/compile/数学/GHA/Git/network/credential/新 agent は実行していない。PowerShell/.NET の全 raw 読取・byte/SHA・文字列差分だけを用いた。

F2. **容量上限の見落としを本作者の欠落として記録する。** Task1059 の root 実観測では、commit `cb9b5c7e99664553d7f757426e9ce91d9ee2f958` 上の元 WF は全 raw 599085 B / `e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4` と Contents API でも一致したが、13:39:51Z 以降の複数照会で当 v4 の研究 run は0、workflow API は404、一覧134件にも未登録だった。周辺の旧 skip/Lean CI を研究実行へ数えない。root が読了した [GitHub 公式の workflow 容量制限](https://docs.github.com/en/actions/reference/limits#workflow-file-size) に対応する起動前の失敗であり、P/C の算術失敗とは扱わない。本便は外部 API を再照会していない。旧 WF pin の起動承認は2191で失効、P/C pins と資源・研究範囲は持越し。2191 ack は1136 B / `f0715db0f3d5e7aec33bde4c56150fb2a0cc5d8637a119735ec44f7cd2bc6e9e`、root 受領 HEAD は `ecce73da8c18e5ab56c2da7d8683048b91150a5e`。同意は修理方針までで、以下の具体 pin の再承認はまだない。

F3. **Task1060 の固定 path を採用した exact 3 path 案。** 下表の repo-relative path はすべて TEMP 提案内の同じ相対配置を指す。repo への差替え・新規配置は行っていない。

| 提案 repo path | 操作案 | bytes / LF | SHA256 |
|---|---|---:|---|
| `.github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml` | 同 active path を新 envelope-v2 本文へ更新 | 20296 / 351 | `c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623` |
| `search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver.py` | 固定 driver の全 raw を新規配置 | 529340 / 5721 | `22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae` |
| `ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v1.yml` | 旧 WF 全 raw の新規 archive | 599085 / 5985 | `e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4` |

3本とも ASCII、CR0、BOMなし、最終 LF、末尾空白0。active WF は実20296 Bで厳しい方の `<500000` を満たす。500 KB の発見・登録段階の上限は workflow 内の実行時 gate だけでは予防できないため、公開前の実 byte 計測も必須とする。bootstrap と終了時 recheck にも `stat` の `<500000` を置いた。旧599085 Bの archive は `.github/workflows` 外なので Actions discovery の対象にしない。既存 commit/root snapshot とも全 raw を保持する versioning であり、旧版の歴史を消去しない。

新 name は `d972-r07-fixed-lambda-cycle-batch-v4-envelope-v2`、marker は `[r07-fixed-lambda-cycle-batch-v4-envelope-v2-run]`。branch は同 `sol/r07-explicit-lift-20260825`。push paths は active WF/P4/新 driver/C4 の exact4件、workflow_dispatch・read 権限・checkout の実 `github.sha` と `persist-credentials:false` を保持した。REPORT/input directories と artifact names は v4 のまま。

当初案の新 active path `...-v4-envelope-v2.yml` は採用しない。P4 の公開 `WORKFLOW` L2725、`validate_launch` L2731–2736、`begin_invocation` L2830–2838 は v4.yml と実 `GITHUB_WORKFLOW_REF` を固定し、C4 の `CHECKER_WORKFLOW` L51 と invocation の L2507–2513 も同 path を要求する。固定 driver の `launch` L3003–3011 は実 run/attempt/head と `WF_FILE` を記録する。path を動かすとこの正しい gate が拒否するため、source を修理せず同 path を維持した。WF_FILE・API path・GITHUB_WORKFLOW_REF の偽装はない。

F4. **全 raw 保持と全差分。** 現 repo P4 は284974 B / `3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36` / LF4426、C4 は261170 B / `a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633` / LF3724、現 repo active WF は旧599085/e22c…であることを本便の実全 hash で再確認した。新 driver は task1055 の原本529340/22942…、archive は root 固定旧 WF snapshot と全 raw bytes が一致する。driver 内 `INHERITANCE_REGISTRY_RAW` を文字列の生区間として抽出し、旧 registry235914 B / `36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867` / LF1659 と全 raw 一致を確認した。追加の repo registry file はない。起動後の既存 `audit_mode` が従来どおり REPORT/audit-region-registry.json を全 raw 保存する。

旧 WF 全599085 Bを、固定 prefix8440 B＋driver の YAML 表示585450 B＋suffix5195 Bで完全復元した。表示585450 Bは空行を空行のまま残し、非空行だけ10空白を加えた固定 driver5721行である。Python の解析や実行で生成したものではない。新 WF も保存 prefix＋suffix の全 raw へ一致する。旧 env 全文は追加した `WORKFLOW_DRIVER_*` / `WORKFLOW_HISTORY_*` の6字段だけを除くと新 env 全文と一致する。2つの shell 全文は個別保存ファイルと WF 内で一意に一致する。

外枠差分は末尾 F9 に全文を収録した。元の5721行の driver raw 除去まで省かない全差分も下表の別 TEMP に保存した。F9 の marker は表示上だけの省略であり、その行を使う WF は提案していない。FC は長い行を表示時に折り返すため、diff 内の行番号を実 source の行番号とは扱わない。 F9 の4行の末尾空白も FC 原文として保持したが、実行対象3本と2 shell の末尾空白は0である。全外枠と全追加 shell 本文、初稿からの8変更箇所を読了した。同一の driver 本文の再掲部分は上記全 raw 比較で閉じ、数学の再監査・実行成功を主張しない。

| TEMP task1059 内の補助成果 | bytes / LF | SHA256 |
|---|---:|---|
| `bootstrap-envelope-v2.sh` | 2998 / 50 | `714140909bea3a055a4b30a7536edb4bcef5a1f8c4a6bdc10690c4e39c1894fd` |
| `recheck-envelope-v2.sh` | 2219 / 32 | `edeb7dd7034e1a683adb91aec8de1618302b4b5ee7d0f3bc03fa4a12115276d0` |
| `workflow-envelope-v1-to-v2-outer-full-diff.txt` | 16684 / 241 | `832188876253f34d4930eaf58a647451ae09729eeac5382c3634853578f3e545` |
| `workflow-envelope-v1-to-v2-full-diff.txt` | 659999 / 7278 | `5ab36fbf445cd29f69c89f3e8cc96042ef10a4fe8df932a6dfa026d995dd1aa0` |
| `workflow-draft1-to-final-full-diff.txt` | 4846 / 79 | `8bd1810d29a452c8917a69f5610549a2fa89335ab502800cfcba48c48b366247` |
| `final-envelope-static-metadata-v1.json` | 11712 / 213 | `548f390742d105ace959cb3711574bd42f41a279386650cc6ffc8be000d04a99` |

F5. **bootstrap と失敗時の実行条件。** checkout 同 commit の固定 path driver/archive と実 active WF について、全 component の directory/non-symlink、各 file の regular/non-symlink、実 GITHUB_WORKFLOW_REF、bytes と固定 SHA を確認してから fresh REPORT へ noclobber の raw copy を行う。コピー後の bytes/SHA と `cmp` が一致して初めて bootstrap は成功する。新 driver の path/bytes/SHA、旧 archive の path/bytes/SHA は WF env に実 literal で固定した。環境変数を動的に作り替えたり、認証前の Python driver 実行を加えたりしていない。

REPORT 形成後の bootstrap stdout/stderr と実 exit-code、before の5 file全SHA（checkout driver・REPORT driver・checkout archive・REPORT archive・active WF）と配置票を保存する。fresh-root gate以前に拒否した場合は新 REPORT 証拠の形成を保証しない。元の REPORT が存在したからといって recheck がそこにログを書き込むこともない。

別読1061とrootの必須 finding を採用した。初稿ではコピー後の不一致時にも旧 `always()` fixtures/preserve が未認証の REPORT/driver.py を実行できたため、baseline/checker/fixtures/preserve/envelope/final/candidate の7条件へ bootstrap 成功を明示した。default success の capture/source 等も失敗後は進まない。bootstrap 失敗時は全 driver 起動を止め、既に形成された shell 診断と無条件 always の raw upload を残す。終了時 recheck の continue-on-error も除き、後段 pin 不一致を job failure へ伝える。初稿20048/3da7ea83…から7条件の+280 B、続いて1行−32 B、最終20296/c8dc6981…である。新 source/算術の変更ではない。

bootstrap が成功した後の P/C failure、UNKNOWN_RESOURCE、未完成出力では、既存の full fixtures/archive、全親/source/input/output 保全を always 条件の下で維持する。終了時 shell は固定 driver/archive 両方の checkout と REPORT copy、active WF の全 bytes/hash/non-symlink と before/after の5 file SHA票一致を要求する。ここで失敗すれば final driver は起動せず、candidate は出さず、shell の実 failure と raw diagnostics を残す。新包装が失敗した run では旧型 run-receipt が未形成になり得る点を明記し、欠品を PASS にしない。正常な終了時照合の後だけ既存 final を実行する。最後の diagnostics upload は無条件 always・hidden含有・同 REPORT・30日を保持する。

F6. **固定 driver の通常 metadata 接続を静読した。** 新 checkout driver は21 Python＋3 rawの数学 closureへ混ぜず、従来から別欄だった REPORT/driver.py のインフラ依存として、今回追加した checkout同commit→literal pin→raw copy→before/after票へ全結合する。旧6歴史 source・共有kernel・16親の登録を増減しない。archive は非実行履歴であり、17番目の親でも新数学 source でもない。

`capture_sources` L3071–3089 は全24 source の rawコピー、実 active WF の REPORT/workflow.ymlコピー、source-before の実 driver/WF/launch pinを保存する。`source_mode` L3091–3116 は source-before の driver/WFを再照合し、21/3の元 closure・runtime・source-receiptへ結ぶ。`public_audit_registry` L3189以降と `audit_mode` は固定235914 raw registry/旧歴史 registry/source領域と元 driver をそのまま消費する。5 execution の L4550–4577 は source/acceptance/audit/driver/launch と開始票を結ぶ。P前の `intake-controls-before` 全scanには、既に保存した driver、archive copy、bootstrap logs/exit/before SHA/配置票も入る。

`post_producer` L4826–4858 は実全親/source/driver/WF と P後C前境界を照合する。`preservation_mode` L4860以降は source-before/after、全24コピー、REPORT driver、実 WFとそのコピー、全取得親/空dir復元/全fixturesを保持し、L4981–4993 で全P前 control file の pinと directory を再照合する。終了時 recheck の全票が形成された後に `final_mode` L5584–5680 の REPORT 全scanを行うため、それら新票も `envelope-inventory-before-run` と run-receipt の全 inventory pinに含まれる。run-receipt の schemaや数学字段を新規変更していない。新 shell票の `mathematical_execution_performed=false` は当該包装step自身の射程であり、将来の run 全体に P/C が未実行であるという札ではない。closure不変の札も定義の保持を指し、P/C source 入場・全計算の成功は既存の別 gate が要求する。

F7. **持ち越す範囲と未観測。** 同16親、旧continuation64/rank1450 と受理batch128/rank1578を別のまま保持する。親の36 empty dirsの復元・全再読、15親元型、全受理pin、実全128親row、旧8 loader/raw＋文脈、全EOF transition registryを変更していない。今回の計算は新lambda1578による一batch/k128/refill=false、metadata16、P[30,10,6]/C[28,9,6]、旧suite追加再走0。P5400秒/外6000秒、C10800秒/外11400秒、RSS7168 MiB、job330分、selftest300秒/外360秒を同じ固定 driver/外枠で保持する。新fixture/DEPENDENT/current-call coverage の機械的成功は未観測。`CURRENT_RUN` call coverage未測定、第三実装独立性を主張しない共有TCB、grade2/A0未決・verified=falseの限定を継承する。旧失敗集合や前進率から新128行の独立性・新rank・完走時間を先取りしない。

F8. **引渡しと再承認待ち。** Task1061 の別読者から、最終20296/c8dc6981…の全包装差分と2 finding閉鎖を読了し、残必須指摘なしという通知を受領した。これは起動包装契約の別読であり、同担当が作成した C 算術の独立監査へ読み替えない。正式 `sol/luna_reply_1061_r07_v4_small_envelope_review.md` は8101 B / `9d6c8025d91415bf8397164541070170977116b3e0adbf3b4b002e16972415bd` / LF42、末行 STATIC_CONTRACT_PASS。本作者も全42行と実pinを読了し、rootへ別読票として結ぶ。本作者は上表の3本と補助資料を凍結し、rootへ実pinと全raw差分を配達済み。rootが全静読し、具体3path・同active path更新・旧raw archive保存・driver内registry配置・WF容量の実測・作者/別読票を添えて再申請する。承認前の repo昇格・追加runは行わない。研究 v4はroot観測で依然未実行0、本軽量版の Bash/YAML/runtime/本P-C/保全/artifact/CV9実成功は未観測である。

F9. **旧外枠から最終 envelope-v2 への全差分本文。** 同一 driver の生5721行は固定raw markerに表示置換した。生全文を含む差分は F4 に別 pinで固定してあり、切詰めて消去していない。

```text
Comparing files C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt and C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
    1:  # Task1055: frozen parent1578 / new k128 source pins, public ABI and current transition registry.
    2:  name: d972-r07-fixed-lambda-cycle-batch-v4
    3:  
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
    1:  # Task1059/1060: envelope-v2 at the fixed v4 path; executable raw bytes stay unchanged.
    2:  name: d972-r07-fixed-lambda-cycle-batch-v4-envelope-v2
    3:  
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
   10:        - search/d972_r07_fixed_lambda_cycle_batch_v4.py
   11:        - search/check_d972_r07_fixed_lambda_cycle_batch_v4.py
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
   10:        - search/d972_r07_fixed_lambda_cycle_batch_v4.py
   11:        - search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver.py
   12:        - search/check_d972_r07_fixed_lambda_cycle_batch_v4.py
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  140:    WF_FILE: ".github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml"
  141:    PYTHONDONTWRITEBYTECODE: "1"
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  141:    WF_FILE: ".github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml"
  142:    WORKFLOW_DRIVER_FILE: "search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver.py"
  143:    WORKFLOW_DRIVER_BYTES: "529340"
  144:    WORKFLOW_DRIVER_SHA256: "22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae"
  145:    WORKFLOW_HISTORY_FILE: "ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v1.yml"
  146:    WORKFLOW_HISTORY_BYTES: "599085"
  147:    WORKFLOW_HISTORY_SHA256: "e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4"
  148:    PYTHONDONTWRITEBYTECODE: "1"
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  146:      if: ${{ github.ref == 'refs/heads/sol/r07-explicit-lift-20260825' && (github.event_name == 'workflow_dispatch' || contains(
  147:  github.event.head_commit.message, '[r07-fixed-lambda-cycle-batch-v4-run]')) }}
  148:      runs-on: ubuntu-24.04
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  153:      if: ${{ github.ref == 'refs/heads/sol/r07-explicit-lift-20260825' && (github.event_name == 'workflow_dispatch' || contains(
  154:  github.event.head_commit.message, '[r07-fixed-lambda-cycle-batch-v4-envelope-v2-run]')) }}
  155:      runs-on: ubuntu-24.04
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  157:            python-version: '3.13.15'
  158:        - name: Save the metadata driver before source and parent admission
  159:          shell: bash
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  164:            python-version: '3.13.15'
  165:        - name: Authenticate the frozen driver and archive before raw placement
  166:          id: bootstrap
  167:          shell: bash
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  161:            set -euo pipefail
  162:            test ! -e "$RUNNER_TEMP/fixed-lambda-batch-v4"
  163:            test ! -L "$RUNNER_TEMP/fixed-lambda-batch-v4"
  164:            test ! -e "$RUNNER_TEMP/fixed-lambda-batch-v4-inputs"
  165:            test ! -L "$RUNNER_TEMP/fixed-lambda-batch-v4-inputs"
  166:            mkdir "$RUNNER_TEMP/fixed-lambda-batch-v4" "$RUNNER_TEMP/fixed-lambda-batch-v4-inputs"
  167:            cat > "$RUNNER_TEMP/fixed-lambda-batch-v4/driver.py" <<'PY'
  168:            # FIXED_DRIVER_RAW_OMITTED_5721_LF_529340_B_SHA256_22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae
  169:            PY
  170:        - name: Preserve all source and raw bytes before runtime or parent admission
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  169:            set -euo pipefail
  170:            report="$RUNNER_TEMP/fixed-lambda-batch-v4"
  171:            inputs="$RUNNER_TEMP/fixed-lambda-batch-v4-inputs"
  172:            test ! -e "$report"
  173:            test ! -L "$report"
  174:            test ! -e "$inputs"
  175:            test ! -L "$inputs"
  176:            mkdir "$report" "$inputs"
  177:            exec > "$report/driver-bootstrap-stdout.log" 2> "$report/driver-bootstrap-stderr.log"
  178:            trap 'code=$?; printf "%s\n" "$code" > "$report/driver-bootstrap-exit-code.txt"; exit "$code"' EXIT
  179:            workflow="$GITHUB_WORKSPACE/$WF_FILE"
  180:            source="$GITHUB_WORKSPACE/$WORKFLOW_DRIVER_FILE"
  181:            history="$GITHUB_WORKSPACE/$WORKFLOW_HISTORY_FILE"
  182:            test "$GITHUB_WORKFLOW_REF" = "$GITHUB_REPOSITORY/$WF_FILE@$GITHUB_REF"
  183:            for directory in "$GITHUB_WORKSPACE" "$GITHUB_WORKSPACE/search" "$GITHUB_WORKSPACE/.github" "$GITHUB_WORKSPACE/.githu
  184:  b/workflows" "$GITHUB_WORKSPACE/ops" "$GITHUB_WORKSPACE/ops/workflow_versions"; do
  185:              test -d "$directory"
  186:              test ! -L "$directory"
  187:            done
  188:            for file in "$workflow" "$source" "$history"; do
  189:              test -f "$file"
  190:              test ! -L "$file"
  191:            done
  192:            workflow_bytes="$(stat -c '%s' -- "$workflow")"
  193:            test "$workflow_bytes" -lt 500000
  194:            test "$(stat -c '%s' -- "$source")" = "$WORKFLOW_DRIVER_BYTES"
  195:            test "$(stat -c '%s' -- "$history")" = "$WORKFLOW_HISTORY_BYTES"
  196:            printf '%s  %s\n' "$WORKFLOW_DRIVER_SHA256" "$source" | sha256sum --check --strict -
  197:            printf '%s  %s\n' "$WORKFLOW_HISTORY_SHA256" "$history" | sha256sum --check --strict -
  198:            set -o noclobber
  199:            cat -- "$source" > "$report/driver.py"
  200:            cat -- "$history" > "$report/workflow-envelope-v1.yml"
  201:            set +o noclobber
  202:            for file in "$report/driver.py" "$report/workflow-envelope-v1.yml"; do
  203:              test -f "$file"
  204:              test ! -L "$file"
  205:            done
  206:            test "$(stat -c '%s' -- "$report/driver.py")" = "$WORKFLOW_DRIVER_BYTES"
  207:            test "$(stat -c '%s' -- "$report/workflow-envelope-v1.yml")" = "$WORKFLOW_HISTORY_BYTES"
  208:            printf '%s  %s\n' "$WORKFLOW_DRIVER_SHA256" "$report/driver.py" | sha256sum --check --strict -
  209:            printf '%s  %s\n' "$WORKFLOW_HISTORY_SHA256" "$report/workflow-envelope-v1.yml" | sha256sum --check --strict -
  210:            cmp -- "$source" "$report/driver.py"
  211:            cmp -- "$history" "$report/workflow-envelope-v1.yml"
  212:            sha256sum -- "$source" "$report/driver.py" "$history" "$report/workflow-envelope-v1.yml" "$workflow" > "$report/drive
  213:  r-placement-before.sha256"
  214:            {
  215:              printf 'schema=task1059.driver-placement.v2\nstatus=PASS\n'
  216:              printf 'checkout_commit=%s\nworkflow_ref=%s\nworkflow_file=%s\nworkflow_bytes=%s\nworkflow_limit_exclusive=500000\n
  217:  ' "$GITHUB_SHA" "$GITHUB_WORKFLOW_REF" "$WF_FILE" "$workflow_bytes"
  218:              printf 'driver_repo_file=%s\ndriver_report_file=driver.py\ndriver_bytes=%s\ndriver_sha256=%s\n' "$WORKFLOW_DRIVER_F
  219:  ILE" "$WORKFLOW_DRIVER_BYTES" "$WORKFLOW_DRIVER_SHA256"
  220:              printf 'history_repo_file=%s\nhistory_report_file=workflow-envelope-v1.yml\nhistory_bytes=%s\nhistory_sha256=%s\n' 
  221:  "$WORKFLOW_HISTORY_FILE" "$WORKFLOW_HISTORY_BYTES" "$WORKFLOW_HISTORY_SHA256"
  222:              printf 'driver_raw_copy_equal=true\nhistory_raw_copy_equal=true\nmathematical_source_closure_unchanged=true\nmathem
  223:  atical_execution_performed=false\n'
  224:            } > "$report/driver-placement-before.txt"
  225:        - name: Preserve all source and raw bytes before runtime or parent admission
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  222:          id: baseline
  223:          if: ${{ always() && steps.producer.outcome != 'skipped' }}
  224:          shell: bash
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  277:          id: baseline
  278:          if: ${{ always() && steps.bootstrap.outcome == 'success' && steps.producer.outcome != 'skipped' }}
  279:          shell: bash
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  227:          id: checker
  228:          if: ${{ always() && steps.baseline.outcome == 'success' && steps.baseline.outputs.checker == 'true' && steps.metadata.o
  229:  utcome == 'success' && steps.ptest.outcome == 'success' && steps.ctest.outcome == 'success' }}
  230:          continue-on-error: true
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  282:          id: checker
  283:          if: ${{ always() && steps.bootstrap.outcome == 'success' && steps.baseline.outcome == 'success' && steps.baseline.outpu
  284:  ts.checker == 'true' && steps.metadata.outcome == 'success' && steps.ptest.outcome == 'success' && steps.ctest.outcome == 'succ
  285:  ess' }}
  286:          continue-on-error: true
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  234:          id: fixtures
  235:          if: ${{ always() }}
  236:          continue-on-error: true
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  290:          id: fixtures
  291:          if: ${{ always() && steps.bootstrap.outcome == 'success' }}
  292:          continue-on-error: true
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  240:          id: preserve
  241:          if: ${{ always() }}
  242:          continue-on-error: true
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  296:          id: preserve
  297:          if: ${{ always() && steps.bootstrap.outcome == 'success' }}
  298:          continue-on-error: true
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  244:          run: python -B "$RUNNER_TEMP/fixed-lambda-batch-v4/driver.py" preserve
  245:        - name: Join actual execution, complete comparison, final HEAD and all preservation gates
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  300:          run: python -B "$RUNNER_TEMP/fixed-lambda-batch-v4/driver.py" preserve
  301:        - name: Always recheck checkout driver archive and copied raw bytes
  302:          id: envelope
  303:          if: ${{ always() && steps.bootstrap.outcome == 'success' }}
  304:          shell: bash
  305:          run: |
  306:            set -euo pipefail
  307:            report="$RUNNER_TEMP/fixed-lambda-batch-v4"
  308:            test -d "$report"
  309:            test ! -L "$report"
  310:            exec > "$report/driver-placement-after-stdout.log" 2> "$report/driver-placement-after-stderr.log"
  311:            trap 'code=$?; printf "schema=task1059.driver-placement-after.v2\nexit_code=%s\nmathematical_execution_performed=fals
  312:  e\n" "$code" > "$report/driver-placement-after.txt"; exit "$code"' EXIT
  313:            workflow="$GITHUB_WORKSPACE/$WF_FILE"
  314:            source="$GITHUB_WORKSPACE/$WORKFLOW_DRIVER_FILE"
  315:            history="$GITHUB_WORKSPACE/$WORKFLOW_HISTORY_FILE"
  316:            test "$GITHUB_WORKFLOW_REF" = "$GITHUB_REPOSITORY/$WF_FILE@$GITHUB_REF"
  317:            for directory in "$GITHUB_WORKSPACE" "$GITHUB_WORKSPACE/search" "$GITHUB_WORKSPACE/.github" "$GITHUB_WORKSPACE/.githu
  318:  b/workflows" "$GITHUB_WORKSPACE/ops" "$GITHUB_WORKSPACE/ops/workflow_versions"; do
  319:              test -d "$directory"
  320:              test ! -L "$directory"
  321:            done
  322:            for file in "$workflow" "$source" "$history" "$report/driver.py" "$report/workflow-envelope-v1.yml" "$report/driver-b
  323:  ootstrap-exit-code.txt" "$report/driver-placement-before.sha256" "$report/driver-placement-before.txt"; do
  324:              test -f "$file"
  325:              test ! -L "$file"
  326:            done
  327:            test "$(cat -- "$report/driver-bootstrap-exit-code.txt")" = '0'
  328:            test "$(stat -c '%s' -- "$workflow")" -lt 500000
  329:            test "$(stat -c '%s' -- "$source")" = "$WORKFLOW_DRIVER_BYTES"
  330:            test "$(stat -c '%s' -- "$report/driver.py")" = "$WORKFLOW_DRIVER_BYTES"
  331:            test "$(stat -c '%s' -- "$history")" = "$WORKFLOW_HISTORY_BYTES"
  332:            test "$(stat -c '%s' -- "$report/workflow-envelope-v1.yml")" = "$WORKFLOW_HISTORY_BYTES"
  333:            printf '%s  %s\n' "$WORKFLOW_DRIVER_SHA256" "$source" | sha256sum --check --strict -
  334:            printf '%s  %s\n' "$WORKFLOW_DRIVER_SHA256" "$report/driver.py" | sha256sum --check --strict -
  335:            printf '%s  %s\n' "$WORKFLOW_HISTORY_SHA256" "$history" | sha256sum --check --strict -
  336:            printf '%s  %s\n' "$WORKFLOW_HISTORY_SHA256" "$report/workflow-envelope-v1.yml" | sha256sum --check --strict -
  337:            cmp -- "$source" "$report/driver.py"
  338:            cmp -- "$history" "$report/workflow-envelope-v1.yml"
  339:            sha256sum -- "$source" "$report/driver.py" "$history" "$report/workflow-envelope-v1.yml" "$workflow" > "$report/drive
  340:  r-placement-after.sha256"
  341:            cmp -- "$report/driver-placement-before.sha256" "$report/driver-placement-after.sha256"
  342:        - name: Join actual execution, complete comparison, final HEAD and all preservation gates
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  246:          id: final
  247:          if: ${{ always() }}
  248:          shell: bash
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  343:          id: final
  344:          if: ${{ always() && steps.bootstrap.outcome == 'success' && steps.envelope.outcome == 'success' }}
  345:          shell: bash
*****

***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\baseline-outer-with-fixed-driver-marker.yml.txt
  250:        - name: Upload only a completely compared candidate
  251:          if: ${{ success() && steps.final.outputs.candidate == 'true' && steps.producer.outcome == 'success' && steps.checker.ou
  252:  tcome == 'success' && steps.fixtures.outcome == 'success' && steps.preserve.outcome == 'success' }}
  253:          uses: actions/upload-artifact@v4
***** C:\USERS\81905\APPDATA\LOCAL\TEMP\SHADOW-ATELIER-AUDIT163\TASK1059\.GITHUB\WORKFLOWS\D972-R07-FIXED-LAMBDA-CYCLE-BATCH-V4.YML
  347:        - name: Upload only a completely compared candidate
  348:          if: ${{ success() && steps.bootstrap.outcome == 'success' && steps.envelope.outcome == 'success' && steps.final.outputs
  349:  .candidate == 'true' && steps.producer.outcome == 'success' && steps.checker.outcome == 'success' && steps.fixtures.outcome == 
  350:  'success' && steps.preserve.outcome == 'success' }}
  351:          uses: actions/upload-artifact@v4
*****

```

AUDIT_1059_VERDICT: STATIC_ENVELOPE_READY_APPROVAL_AND_RUNTIME_PENDING

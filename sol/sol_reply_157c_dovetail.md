# Sol 返信 157c — D972 calibration `STATE_STOP` の監査・修理

日付: 2026-08-23 (JST)  
対象: `ops/inbox_codex/sol_task_157c_dovetail_calibration.txt`

## 0. 結論

裁定は **(b)** である。ただし欠陥箇所を限定すると、主 producer
`search/d972_dovetail_producer_v2.py` の数学実装ではなく、
`search/check_d972_dovetail_v2.py` が独立校正用 GAP script を生成する部分の
escape 欠陥であった。

| 候補 | 裁定 | 理由 |
|---|---:|---|
| (a) 正常な campaign 中間状態 | 棄却 | slice 上限前に独立 checker が自然終了した。生きた DMTCP process がないため、新しい resume generation を正直に封印できない。 |
| (b) 独立校正 producer/checker の実装欠陥 | **採用** | 生成 GAP script の 5 個の `Print` 文で Python の `\n` が GAP 文字列内の物理改行になり、GAP が構文エラーを出した。 |
| (c) 5 分 chain と 240 分 chain の混在による schedule/cursor ずれ | 棄却 | `VERIFIED_RESUME` 後も source は `66c7398c...`、state/cursor は同じ campaign の generation 1 のままであり、同じ失敗は別の fresh run でも再現していた。 |

これは数学的な反例・不一致ではない。最終状態は **`UNKNOWN/RESUME`** であり、
A/B の数学的判定は引き続き UNKNOWN である。

修理は branch と master の双方で PASS した。master の最終 run は
`32610236709`、head/source commit は
`4a1e46ae247ffb12853b0ec765b20d196fbf7633` である。

## 1. 通報 run `32592298324` の監査

### 1.1 連鎖そのもの

- schedule run: `32592298324`、trigger head は
  `96161a2af0513fd6a24adb4f5299cccdc335c3fd`、slice は 240 分。
- 復元された artifact は ID `9478998154`、run `32585468349`、
  source commit `66c7398c182fc3348d4714261a615f909e00b666`、
  name `d972-dovetail-v2-state`、GitHub artifact size `69,324,966` bytes。
- log は
  `VERIFIED_RESUME a89b05fa79ed2c8692a5f8bd26222d5873358aa058305131ca4dbef862ffd881`
  を出し、実際の checkout/source も `66c7398c...` であった。したがって、
  trigger SHA と image source の取り違えはない。
- 実行は 2026-08-22 18:59 UTC 頃から 21:29 UTC 頃まで進み、
  `STATE_STOP incomplete independent calibration output` と
  `CALIBRATION_PENDING 3bfe4891f12950f1a7b5c4364f81a869bd1c1ef462bf6b6a9290288d80f55e9f`
  で終了した。run conclusion は failure、artifact API の `total_count` は 0。

復元 artifact 内の state/envelope を照合すると、state は
`CALIBRATION_PENDING`、sequence/cursor は 0、producer preflight と independent
calibration は未成立、engine は `UNASSESSED`、generation は 1 であった。
checkpoint/state digest は既存 generation と整合し、5 分側と 240 分側の
schedule/cursor 混在を示す差はなかった。

### 1.2 (a) を棄却する理由

通常の slice 境界なら、計算 process が生存している間に
`dmtcp_command --kcheckpoint` を行い、`UNKNOWN_RESUME` envelope を封印できる。
今回は独立 checker 自体が slice 上限前に終了したため、封印すべき生きた process が
存在しなかった。従って「generation 2 を作らなかった」こと自体は正しいが、旧 workflow
が失敗診断 artifact まで 0 件にしたことは運用上不十分だった。

修理後はこの二つを分離した。

- 生存中の slice 境界: resume artifact を封印する。
- 自然終了した `STATE_STOP`: 偽の resume artifact は作らず、bounded diagnostic receipt
  を必ず upload する。

### 1.3 (c) を棄却する追加証拠

同じ失敗は run `32055311874`（head `983bd8b960c5d71ef686ee0d8a590728913f61d7`）でも、
fresh 開始から約 146 分後に発生していた。今回だけの predecessor 選択や 5/240 分の
混在ではない。また `66c7398c...` の独立校正経路は
`v4-direct-bq` の explicit permutation BQ であり、旧 raw quotient / Todd--Coxeter
経路ではない。

## 2. 根因の確定

まず診断 receipt を出す v5 を作り、5 分 genesis の後に 240 分 resume を実行した。

- commit: `24fd23556344ed428fbc91c986f7a789feaf595a`
- fresh PASS run: `32602531363`
- 240 分 diagnostic run: `32602953031`
- predecessor 確認:
  `VERIFIED_RESUME dfabc6863f0553b925f752a17bd88a7f58c1cf1c81ddc46073db33518da88302`
- 自然終了: `D972_CAMPAIGN_NATURAL_EXIT_UNKNOWN rc=2`
- diagnostic artifact: ID `9485115512`、
  `d972-dovetail-v2-calibration-v5-diagnostics-32602953031`、906 bytes、
  expiry `2026-08-30T01:07:26Z`

receipt の自己 hash は
`e5f758df9b43e36e748a76face286149297bf50f1964e08fd4ad68561f66f925`。
主要 binding は次の通り。

- generated script: 46,810 bytes、SHA-256
  `e2cfd9a671ffdc6b56882f513f38b8fe3e98a5acd99a0d777132ac01fa52eb4a`
- stdout: 0 bytes、SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- stderr: 380 bytes、SHA-256
  `53bb7521718dfdf7f7af1071aff97680b5de453aed24b44d7e60aef958df28f5`
- GAP return code: 0 (`gap -q --quitonbreak`)

stderr の決定的箇所は、generated script 123--124 行の次の形である。

```text
Syntax error: String must not include <newline>
Print("D972_CAL_BQ 8817984 true
      ^^^^^^^^^^^^^^^^^^^^^^^^^
");
^^^
```

Python f-string 中の GAP `Print` 末尾を `\n` と書いていたため、Python がそれを
実改行へ展開していた。同型の欠陥は BQ marker、q-relator marker、semantic marker
開始/終了、completion marker の計 5 箇所にあった。GAP は入力を順に読み実行するため、
高価な BQ 構築を約 148 分行った後で初めて当該行に達した。また `--quitonbreak` が 0 を
返したため、旧 checker は completion marker の欠落しか観測できなかった。

stdout は空であり、producer と independent checker の数値比較には到達していない。
従って producer 数学との不一致を示す証拠はない。

## 3. 修理内容

### 3.1 診断・fresh-genesis v5 (`24fd2355...`)

master `96161a2a...` を親とし、実際に走っていた `66c7398c...` の D972 dependency
closure だけを昇格した。変更対象は以下の 10 files に限定した。

1. `.github/workflows/d972-dovetail-v2.yml`
2. `search/check_d972_dovetail_v1.py`
3. `search/check_d972_dovetail_v2.py`
4. `search/check_d972_semantic_m_v1.py`
5. `search/d972_dovetail_manifest_v1.json`
6. `search/d972_dovetail_manifest_v2.json`
7. `search/d972_dovetail_state_schema_v1.json`
8. `search/d972_dovetail_worker_v1.g`
9. `search/d972_dovetail_worker_v2.g`
10. `search/d972_semantic_m_manifest_v1.json`

v5 では stage/completion marker、script/stdout/stderr の最大 32 KiB tail と hash、
「return code 0 だが sentinel なし」を fail-closed UNKNOWN とする規則、自然終了 code の
記録、失敗時 diagnostic upload を追加した。artifact/campaign namespace は v5 に更新し、
旧 generation を移行しない fresh genesis とした。

### 3.2 最終 v6 (`4a1e46ae...`)

commit `4a1e46ae247ffb12853b0ec765b20d196fbf7633`
（親 `24fd2355...`）で次の 3 files を修正した。

- `.github/workflows/d972-dovetail-v2.yml`: 41,272 bytes、SHA-256
  `6abab8eba2acb336fd15eb26d21876b91b03dd962a98ed2da4d4e966085fcb62`
- `search/check_d972_dovetail_v2.py`: 91,862 bytes、SHA-256
  `70601aa3db3e1f13ae20daeb9a93d4923e5ebd06db63e5eb27cfcd99221f8599`
- `search/d972_dovetail_manifest_v2.json`: 15,357 bytes、SHA-256
  `8c58dbf645cc04c5d4fa60f748cb5a17fcc05325007b282035ae4f8b75e11f62`

修理は以下である。

- 5 個の改行を GAP 文字列中の literal `\\n` になるよう二重 escape した。
- generated GAP script の quoted string 内に物理改行がないことを調べる lexical scanner
  `gap_script_has_literal_string_newline` を runtime と self-test の双方に追加した。
- 実 GAP で generated script 全文を `ReadAsFunction` に通す parse-only gate を workflow
  の静的段階に追加した。高価な BQ を構築せず全構文を読む。期待 marker は
  `D972_CALIBRATION_GAP_SYNTAX_PASS v6`。
- schema/completion/failure receipt、campaign、artifact、concurrency を v6 namespace にした。
  最終 artifact 名は `d972-dovetail-v2-calibration-v6-state`。

最終 contract SHA-256 は
`025b897343368705e5ba6a7ce094e31dd940e64cebf3fdf5428706d93cf60f98`、
runtime binding-set SHA-256 は
`f48bc2c570455cfc6f6cf8e953e2ff3de3e7e7887641e8d8caa8bac1a6a141f5`。

supervisor bytes を変更したため、v5 artifact/gen を v6 に migrate/rebind していない。
v6 は空 predecessor から fresh genesis し、その v6 artifact だけを master へ渡した。

## 4. 機械確認と独立照合

### 4.1 ローカル

次を PASS した。

- manifest JSON parse と canonical contract digest 再計算
- workflow YAML parse
- producer/checker `py_compile`
- producer `--self-test`
- checker の全 self-test
- generated toy GAP script（10,083 bytes）の lexical scan
- v5 script に対する literal-newline negative canary

Windows sandbox では checker が作る一時 directory に deny ACL が付く既知の環境制約が
一度出た。既存の明示 writable temp context を与えると checker 全 self-test は PASS した。
Linux GHA では回避なしで同じ self-test と real GAP parse-only gate が PASS している。

### 4.2 helper 非共有の SymPy permutation 照合

独立した小スクリプトで、checker helper を import せず permutation を再構成した結果は
次の通りだった。

| 対象 | 観測値 |
|---|---:|
| fixed `G9` | 2,916 |
| fixed `P4` | 504 |
| explicit `BQ` | 8,817,984 |
| `split_c2` | `S=12`, `P=17,635,968`, ratio 2 |
| `nonsplit_q8_c0` | `S=48`, `P=17,635,968`, ratio 2 |
| `nonsplit_q8_c1` | `S=48`, `P=17,635,968`, ratio 2 |

これは explicit BQ と三つの `RunSmall` の order/kernel-size 前提の診断的照合である。
Lean 証明でも A/B の終端判定でもない。

## 5. commit / run 台帳

### 5.1 commits と master 統合

| commit | parent | 内容 |
|---|---|---|
| `24fd23556344ed428fbc91c986f7a789feaf595a` | `96161a2af0513fd6a24adb4f5299cccdc335c3fd` | dependency closure、v5 diagnostic、fresh genesis |
| `4a1e46ae247ffb12853b0ec765b20d196fbf7633` | `24fd23556344ed428fbc91c986f7a789feaf595a` | 5 escape 修理、lexical scanner、real-GAP parse-only gate、v6 genesis |

master は `96161a2a...` から `4a1e46ae...` へ非 force の fast-forward で更新した。
merge/rewrite はない。cron `31 */6 * * *` は有効なままである。

### 5.2 試行一覧

| run | ref / SHA | 入力 | conclusion | receipt |
|---|---|---|---:|---|
| `32602531363` | repair branch / `24fd2355...` | v5 fresh、5 分 | PASS | `SEALED dfabc686...`; artifact ID `9483357489`; archive SHA-256 `1b83b350...`; 64,399,360 archive bytes |
| `32602953031` | repair branch / `24fd2355...` | predecessor `32602531363`、240 分 | failure/UNKNOWN（診断成功） | `VERIFIED_RESUME dfabc686...`; exact syntax failure receipt artifact ID `9485115512` |
| `32609819775` | repair branch / `4a1e46ae...` | v6 fresh、5 分 | failure/RESOURCE | DMTCP source download が反復 HTTP 504。static test 前、artifact 0。source 修正理由ではない |
| `32609926297` | repair branch / `4a1e46ae...` | 同一 commit を再実行、v6 fresh、5 分 | **PASS** | 下記 branch receipt |
| `32610236709` | master / `4a1e46ae...` | predecessor `32609926297`、5 分 | **PASS** | 下記 master receipt |

branch 名は履歴上 `sol/157c-d972-calibration-v5` のままだが、後二 run の contract、
campaign、artifact namespace はすべて v6 である。

### 5.3 v6 branch fresh receipt (`32609926297`)

- job: `97121163383`、2026-08-23 01:15:44--01:22:32 UTC
- source: `4a1e46ae247ffb12853b0ec765b20d196fbf7633`
- install/static/self-test/real-GAP parse-only/DMTCP smoke: 全 step PASS
- campaign checkpoint:
  `rc=2`, token `Computation was checkpointed and killed.`
- process: `rc=0`, checkpoint images 2
- `SEALED ac1a93c792558b9fbd82cb946c5e1cf945becd0cdff85ab5415500fcdade2d06`
- archive: SHA-256
  `3011f31b5e189a7e0880d12c9fb72bf33da87d6bc115a4d9e053a8c8e538a3f1`,
  61,849,600 tar bytes
- GitHub artifact: ID `9485274098`、
  `d972-dovetail-v2-calibration-v6-state`、61,849,796 API bytes、
  expiry `2026-08-30T01:22:26Z`
- outcome: `UNKNOWN_RESUME`

## 6. master 最終 PASS receipt

run `32610236709`（job `97121968880`）は 2026-08-23
01:23:30--01:29:56 UTC に完走し、conclusion **success**。

```text
head/source commit  4a1e46ae247ffb12853b0ec765b20d196fbf7633
supervisor sha256   6abab8eba2acb336fd15eb26d21876b91b03dd962a98ed2da4d4e966085fcb62
predecessor run     32609926297
VERIFIED_RESUME     ac1a93c792558b9fbd82cb946c5e1cf945becd0cdff85ab5415500fcdade2d06
checkpoint result   rc=2, expected checkpoint-and-kill token
process result      rc=0, images=2
SEALED              7034586f5b0a20ff901e19b528770a295b01c29c6462966412e0f4e44be81e17
outcome             UNKNOWN_RESUME
```

最終 archive receipt:

- log archive SHA-256:
  `2af55ae4787aeda6d4f1f89c7c08871d83d78da0c49a1242ac2a784091ad8757`
- tar bytes: `75,806,720`
- GitHub artifact ID: `9485351078`
- name: `d972-dovetail-v2-calibration-v6-state`
- GitHub API size: `75,806,916` bytes
- expiry: `2026-08-30T01:29:52Z`
- pre-upload internal restart links: 1
- secret-like checkpoint environment gate: PASS

`VERIFIED_RESUME` は branch fresh envelope の exact hash を受理し、master は次の envelope を
別 hash で封印した。従って fresh genesis、cross-ref resume、source/supervisor 固定、
checkpoint、artifact upload の master 連鎖は最小 2-generation で閉じた。

## 7. 最終状態と運用上の注意

- 実装欠陥と artifact-0 診断欠落は修理済みで、branch/master の短時間連鎖は PASS。
- v6 の実 GAP 全文 parse gate により、今回の 5 個の物理改行構文欠陥は campaign 前に
  fail-fast できる。
- 旧 v5 および旧 `d972-dovetail-v2-state` artifact は retention 中だが、v6 へは移行して
  いない。最新の正当な継続点は master run `32610236709` の artifact `9485351078`。
- 短時間 run は校正計算そのものを終端まで走らせるものではない。従って数学台帳上は
  **UNKNOWN** のままであり、今回の `STATE_STOP` を数学的 FAIL と記帳してはならない。
- 次回 cron は v6 namespace の最新 artifact から同じ source/supervisor 契約で継続できる。

## 8. receipt 再取得コマンド

数値・時刻・marker は以下で再取得できる。

```powershell
gh run view 32610236709 --json status,conclusion,headSha,headBranch,event,createdAt,updatedAt,jobs
gh api repos/tochiazuma0510-alt/shadow-atelier/actions/jobs/97121968880/logs
gh api repos/tochiazuma0510-alt/shadow-atelier/actions/runs/32610236709/artifacts
gh api repos/tochiazuma0510-alt/shadow-atelier/actions/jobs/97103856412/logs
gh api repos/tochiazuma0510-alt/shadow-atelier/actions/runs/32602953031/artifacts
```

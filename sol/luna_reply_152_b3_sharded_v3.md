# Luna reply — B3 sharded v3

## 判定

実装は GHA 投入可能な状態まで完了した。ただし、まだ production GHA を dispatch しておらず、A/B の数学的結論は出していない。whole-process run `31943735532` は現在 `completed/failure`（calibration UNKNOWN、artifact なし）なので v3 の source には使えない。v3 は `completed/success` の v2 run と、同 run の唯一の live artifact `d972-dovetail-v2-state` が揃わない限り fail-closed する。

## 追加した versioned lane

- `.github/workflows/d972-dovetail-sharded-v3.yml`
- `search/d972_dovetail_sharded_manifest_v3.json`
- `search/d972_dovetail_sharded_v3.py` — planner/producer/whole-process DMTCP runner
- `search/check_d972_dovetail_sharded_v3.py` — producer/v2 checker を import しない独立 checker
- `search/d972_dovetail_sharded_worker_v3.g` — 1 cell の v2 worker wrapper
- `search/d972_dovetail_aut_preflight_v3.py` — exact Aut(H) preflight

既存の `.github/workflows/d972-dovetail-v2.yml` と v2 worker は変更していない。

## Prefix/handoff gate

checker は source artifact の state に対して、次を全て要求する。

1. `d972-dovetail-state/v1`、非 terminal、resumable、producer/checker/agreed cursor の完全一致。
2. state checkpoint hash、GHA run ID、active-cell v2 receipt（schema/status/mode/cursor/DMTCP contract）の一致。
3. 完全な SmallGroups H-table catalogue、q-relators、重複なし 972 target keys。
4. v2 runtime-integrity receipt が現行 checkout の v2 producer/checker/worker/workflow/manifest bytes と一致。
5. workflow 側でも handoff 内の source run ID が `source_run_id` input と一致。

6. `source_flat` とその authority（active v2 radix 付き agreed cursor、または zero cell-boundary）を bind。

したがって active/未知/古い/一部だけの prefix、cursor 不一致、catalogue 欠落、code drift は全て source handoff 段階で停止する。

## 非重複 partition

Sol監査の blocker を受け、未探索 H を飛ばさない契約に変更した。target H は source agreed cursor の H と完全一致し、同じ H の `source_flat` 以後だけを処理する。source H の suffix が尽きる前に later H を指定した plan は拒否される。later H は、v2 を新しい prefix まで進めて新しい handoff を作った後にのみ対象になる。

各 source H/table では次の固定 mixed radix を使う。

```text
flat = ((aut_pair_index * defect_count) + defect_index) * lift_pair_count
       + lift_pair_index
defect_count = k^relator_count
aut_pair_count = aut_count^2
lift_pair_count = marked_orbit_count = k^2
interval = [flat_start, flat_stop)
```

`balanced_interval(cell_count - source_flat, shard_count, shard_index)` を suffix に適用し、global interval は `[source_flat + local_start, source_flat + local_stop)` とする。空 shard、source suffix より前の interval、gap/overlap は拒否される。plan は shard index/count、table identity、source_flat、radix、before/after cursor、handoff/manifest/plan digest を全て固定する。worker task、candidate/shadow envelope、ledger row に task SHA、radix SHA、cursor SHA、flat/cursor bindings を保存する。

`aut_count` は入力値を authority としない。`search/d972_dovetail_aut_preflight_v3.py` が GHA 内で対象 table の label-0 固定全 permutation を exact enumeration し、receipt（table identity、全 permutation 数、count、receipt SHA）を生成する。independent checker も同じ有限定義を再生し、plan の `aut_count_authority` と radix を照合する。入力が空なら preflight 値を採用し、入力があれば一致しない限り停止する。

## DMTCP/restart 契約

workflow concurrency group は `source/H/shard_count/shard_index` を含むため、異なる shard は並列で動かせる。同一 source/H/shard tuple は同時には二重起動しない。各 shard は Python producer と GAP child 全体を `dmtcp_launch --join --ckpt-open-files` で包み、slice 到達時は外部 supervisor が `dmtcp_command --kcheckpoint` を発行する。

resume 時は fresh source から生成した `fresh-handoff.json` / `fresh-plan.json` を別名で保持する。restored artifact 内の fresh copies と runtime copies、さらに runtime `handoff.json` / `plan.json` を `cmp` で byte-identical 検査し、workflow receipt の source/H/aut/shard/handoff/plan bindings も一致しなければ停止する。checkpoint artifact の `cp -a` が fresh handoff/plan を上書きする経路は除去した。

ledger append 後、state transition 前に checkpoint が入る crash window も修復した。再開時は、完全に検証できるちょうど一行の durable ledger 先行だけを同じ transition として commit し、gap/fork/複数行先行は拒否する。

## Terminal semantics

producer は A authority を持たない。独立 checker の最終 seal のみが次を A とする。

```text
isolated == true
exact_972_fibers == true
target_key_count == 972
zero fiber が存在する完全な shard
```

partial/checkpoint/cap、non-isolated zero、shard exhaustion without zero は UNKNOWN。全 shard all-pass も `UNKNOWN_NOT_GLOBAL_B` であり、global B は一切出さない。

## 親が dispatch する入力

まず親が commit/push した後、完了済み v2 run の `source_run_id`、source agreed cursor と同じ `h_index` を指定し、`aut_count` は空（推奨、GHA exact preflight）または preflight と一致する値にする。例えば `shard_count=8` の `shard_index=0..7` をそれぞれ dispatch する。

```text
workflow: d972-dovetail-sharded-v3.yml
source_run_id: <completed successful v2 run>
h_index:      <exactly handoff source cursor H>
aut_count:    <empty or exact preflight count>
shard_count:  8
shard_index:  0 ... 7
slice_minutes: 240
```

resume は同じ source/H/aut/shard tuple の completed v3 run ID を `resume_run_id` に渡す。期待 artifact 名は
`d972-dovetail-sharded-v3-<source>-h<H>-a<A>-n<N>-s<S>`。

## 検査結果（GAP は起動していない）

- producer `--self-test`: PASS
- independent checker `--self-test`: PASS（gap/overlap/missing/duplicate/tamper）
- producer/checker `py_compile`: PASS
- no-GAP synthetic handoff/plan fixture: PASS（radix/cursor/source-H suffix/later-H rejection）
- exact Aut(H) toy preflight/checker fixture: PASS（C2/C3 finite enumeration）
- resume tamper contract: fresh/restored handoff・plan byte equality is mandatory
- append-before-state DMTCP recovery fixture: PASS
- workflow YAML parse: PASS（shell block 9 個の `bash -n` は既存監査で PASS）
- v3 DMTCP contract digest: `8e597b101b3ba612b3ea3cc555fe74d14021b8dcf3e73b28bcf0539a8fd34acc`

### SHA-256（最終 tree）

```text
b8bcedad74d8c4692e691656e66d62847f2d50fe100cb7cbe75d58380e054359  .github/workflows/d972-dovetail-sharded-v3.yml
afd55fcc2f151cbad6809f1741122988fcac506b27893216e0c4e4b72a31d469  search/d972_dovetail_sharded_manifest_v3.json
4a4ce206650ce729ba837d02610db263d7c23e3ba2e72bdb6bbc5d1df40ab57c  search/d972_dovetail_sharded_v3.py
db5eb9df9d53108d74717f02eabc816cf337e3ec38eec5ba18aed55e75adab94  search/check_d972_dovetail_sharded_v3.py
9c1099f4bffb01fba3a6136710c89ca637f4c26b0a3057a1c82da97b150eb22a  search/d972_dovetail_sharded_worker_v3.g
0871f4e8033d8fd1a913e30eeee12c7995df910e8066c1eb4d53b00aa9ba30b1  search/d972_dovetail_aut_preflight_v3.py
```

commit/push/dispatch は実行していない。親が上記 bundle files とこの reply のみを確認して broker 操作する。

## 最終安全監査追記

- 3点（same-H の未完了 suffix は `source_flat` 以後だけを half-open partition、resume は fresh-handoff/plan と artifact 内の両コピーを `cmp --silent` で byte 同一性確認、later-H の `Aut(H)` は GHA preflight の exact enumeration を producer input と独立 checker の双方で再計算）を v3 に固定した。partial/cap/all-pass は A/B ではなく `UNKNOWN_NOT_GLOBAL_B`、zero fiber のみ checker seal に進む。
- 主な anchor は producer `search/d972_dovetail_sharded_v3.py:375-405`、独立 checker `search/check_d972_dovetail_sharded_v3.py:438-500,640-680`、workflow の restore equality `:288-303`、DMTCP manifest-bound gate `:337-400`。
- DMTCP checkpoint lane の旧 `0/1` 許容を除去し、pin 済み v2 manifest の `allowed_exit_codes=[2]`、token、image glob/depth、restart script を動的に読み、exit/token/image/restart-script を fail-closed 検査する。workflow SHA は上記 `B8BC...4359`（完全値は上記ブロック）である。
- 実行した非 GAP 検査: producer/checker/aut-preflight の各 self-test PASS、3ファイル AST compile PASS。commit/push/dispatch はしていない。更新対象は v3 workflow とこの reply のみ（既存 v3 bundle の他ファイルは変更なし）。

## run 31943735532 の calibration failure

GHA の失敗ログは `STATE_STOP independent k=1,2 lossless calibration reconstruction UNKNOWN: GAP failed with exit 1` と `CALIBRATION_PENDING 2f2f23be0f053b81bffb0e4687c5df16386de24d9a58720dcce4de9608ae82d5` だけで、checkpoint artifact は生成されていない（run head `c1a0b91fc25604cd8599da949b7f1e9508c38b54`、job `95156552526`、step の fail-closed 終了コードは 2）。静的に生成される独立 calibration GAP の最初の具体的な停止候補は `search/check_d972_dovetail_v2.py:440` の `qToBase:=GroupHomomorphismByImages(Q,BQ,qg,[bs1,bs2]);;` 後の `qToBase=fail or not IsBijective(qToBase)`（`calibration presentation/base mismatch`）である。wrapper は GAP の stdout/stderr を例外に含めず捨てるため、exit 1 より深い GAP 診断まではこの run からは確定不能。従って本 run は A/B でも部分結果でもなく calibration UNKNOWN/再診断待ちであり、v3 はこの未知を緩めない。再発時は bounded stderr tail と生成 script SHA を receipt に残すのが最小の診断修正である。

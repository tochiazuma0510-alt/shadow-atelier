# D972 B3-only finite shard adapter v2

## 判定

既存 v3 の typed-promotion/hardening gate と B4 入力を使わない、generic
`gap-run.yml` 用の B3-only adapter を追加した。

追加ファイル：

* `search/d972_dovetail_b3_shard_adapter_v2.py` — frozen v2 worker を一候補ずつ呼ぶ有限 shard runner。
* `search/check_d972_dovetail_b3_shard_adapter_v2.py` — producer を import しない独立 ledger/merge checker。
* `search/d972_dovetail_b3_shard_gap_run_v2.g` — 登録済み generic gap-run の薄い実行 adapter。

既存 v2 worker、v2 manifest、workflow は変更していない。新 lane は B3 の有限計算に
限られ、`B4_A`、global B、typed promotion のいずれも出力しない。

## 凍結した数学・入力契約

runner/checker は次を全て digest-bind する。

* campaign: `d972-roof-A-semidecision-v2`
* universe: `B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2`
* input set: `48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969`
* v2 manifest: `c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace`
* v2 worker: `1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972`
* frozen v1 worker: `f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8`
* `week3-battery-common.g`: `aadf1afa5e1a171d10d0aa1f9657e823cad669b960e08da7b9e7618f2ea4f998`

紙面の積は `paper_left_to_right_AbstractProd_GAP_reversed` と固定した。すなわち
paper の語 `f1 f2 ... fk` は、凍結 worker がロードする `AbstractProd` の反転評価を
通す。runner は積を再実装せず、上記 worker/common の byte digest を検査するため、
GAP の permutation multiplication を Python の通常の積と取り違えない。

## shard と merge 契約

bundle は checkout 内の次を事前登録する。

```text
search/certs/d972_dovetail_b3_shard_bundle_v2/
  cell.json
  plan.json
```

`cell.json` は v2 source run/state/material digest、`k,H`、kernel table、q-relators、重複のない
972 target keys、`Aut(H)` count を束縛する。`plan.json` は cell identity、radix、
`[flat_start,flat_stop)`、shard index/count、manifest/worker digest、積の規約、plan SHA
を束縛する。flat order は

```text
((aut_pair_index * defect_count) + defect_index) * lift_pair_count
  + lift_pair_index
defect_count = k^relator_count
aut_pair_count = aut_count^2
lift_pair_count = k^2
```

であり、interval は half-open。runner の append-only ledger は row digest と parent
digest を持ち、state の `next_flat` は ledger 行数と一致しなければ進まない。

checker の `--merge` は全 shard plan を index 順に並べ、同じ source/cell/radix/count、
隣接する interval、index の完全性、全 cell end までの coverage、各 shard の state/ledger
を独立に再検査する。gap、overlap、missing shard、fork、stale plan は停止する。

## 端末分類

* `A_WITNESS_CANDIDATE`: 完全な candidate + shadow-fiber receipt があり、zero fiber、
  isolated、exact 972 fibers、target count 972 が揃う候補。A ではない。
* `EXHAUSTED_THIS_FINITE_SHARD`: 指定半開区間を全て完了し zero fiber がない。有限 shard
  の UNKNOWN であり、B ではない。
* `TIMEOUT`: 一候補の GAP worker timeout。cursor/ledger を進めない。
* `MALFORMED_RECEIPT`: worker 非零終了、schema/status/task digest 不一致、JSON 欠落。
* `INCOMPLETE_RECEIPT`: state/ledger/worker envelope が完了条件を満たさない。

全 receipt に `global_b_status=UNKNOWN_NOT_GLOBAL_B` を記録する。merge も全 finite cell
exhaustion を `EXHAUSTED_THIS_FINITE_CELL` とし、global B へ昇格しない。

## checkpoint の扱い

この generic `gap-run.yml` lane は DMTCP を起動・復元しない。raw `.dmtcp` image は
数学的 state の authority として受け付けず、checkpoint が利用可能な場合も、親が別の
trusted route で取り出した byte-verified `cell.json`/`plan.json` と durable state/ledger
だけを bundle として stage してから再開する。これらが無い場合の開始点は常に
`plan.shard.flat_start` であり、順序は deterministic、途中の推測 cursor は拒否する。
従って DMTCP artifact を直接 seed できない環境でも、fresh deterministic shard として
安全に実行できる。既存 v3 の B4 hardening や DMTCP contract を緩めていない。

## dispatch

まず GAP heavy path を走らせない Python self-test：

```text
gh workflow run gap-run.yml --ref <bundle-commit> `
  -f script=search/d972_dovetail_b3_shard_gap_run_v2.g `
  -f preamble='D972_B3_SHARD_ADAPTER_SELFTEST:=1;;' `
  -f out_dir=search/certs -f timeout_min=10 -f with_pquot_packages=false
```

trusted bundle の `cell.json`/`plan.json` を同じ commit に stage した後の一 shard：

```text
gh workflow run gap-run.yml --ref <bundle-commit> `
  -f script=search/d972_dovetail_b3_shard_gap_run_v2.g `
  -f preamble='D972_B3_SHARD_ADAPTER_SELFTEST:=0;; D972_B3_SHARD_BUNDLE:="search/certs/d972_dovetail_b3_shard_bundle_v2/shard-0";; D972_B3_SHARD_OUT:="ci/out/d972_b3_shard_0";;' `
  -f out_dir=search/certs -f timeout_min=330 -f with_pquot_packages=false
```

plan は source cursor 以後の suffix を、空 shard なしの balanced half-open interval に
分割して事前生成できる。

```text
python -B search/d972_dovetail_b3_shard_adapter_v2.py --make-plan `
  --cell-json search/certs/d972_dovetail_b3_shard_bundle_v2/cell.json `
  --source-flat <agreed-flat> --shard-count 8 --shard-index 0 `
  --plan-output search/certs/d972_dovetail_b3_shard_bundle_v2/shard-0/plan.json
```

`shard-index=0..7` の全 plan を独立に stage し、merge manifest に各 plan/state/ledger
path を列挙する。

回収対象は `ci/out/d972_dovetail_b3_shard_v2/` と
`ci/out/d972_b3_shard_adapter_v2.log`。独立 merge は、各 shard の plan/state/ledger を
列挙した `d972-dovetail-b3-merge/v2` manifest を親が作成した後、次で行う。

```text
python -B search/check_d972_dovetail_b3_shard_adapter_v2.py `
  --merge --merge-manifest <merge-manifest.json> `
  --output <merge-receipt.json>
```

bundle の実在・GHA dispatch・GAP 実行はこの作業では確認していない。

## 検査結果（Python/static のみ）

```text
python -B -m py_compile search/d972_dovetail_b3_shard_adapter_v2.py search/check_d972_dovetail_b3_shard_adapter_v2.py   PASS
python -B search/d972_dovetail_b3_shard_adapter_v2.py --self-test                         PASS
python -B search/check_d972_dovetail_b3_shard_adapter_v2.py --self-test                   PASS
synthetic 2-shard merge (8 rows, no zero) -> EXHAUSTED_THIS_FINITE_CELL / UNKNOWN_NOT_GLOBAL_B
```

local GAP、workflow、git、heavy computation は実行していない。

## 新規ファイル SHA256

```text
98ed0351237fef805f053eeb05914b7b9295e10f7cca106ddfa7c8cb5ba29bbd  search/d972_dovetail_b3_shard_adapter_v2.py
e30558bd74d7d26ed7705951b0b31b37cacdcdc2bc1e1b77a12288c9becd69ba  search/check_d972_dovetail_b3_shard_adapter_v2.py
3c3e204c3cd96e71e29a1091430d9fea28a5ae7a2cf62c30c5bd4f9fd3a256ba  search/d972_dovetail_b3_shard_gap_run_v2.g
```

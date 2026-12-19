# B3 terminal-A 並列探索の裁定

## 結論

現行の `d972-dovetail-v2` だけでは、run `31943735532` と deterministic に非重複な B3 shard を起動する安全な dispatch は作れない。したがって、この run に対する `gh workflow run` の追加コマンドは提示しない。既存 workflow を変更せずに可能なのは、入力契約を固定した partition の計画と、将来の versioned worker/producer が返す receipt の fail-closed 検査までである。

read-only の `gh run view` では、run `31943735532` は次の状態だった。

* workflow dispatch、`in_progress`、head `c1a0b91fc25604cd8599da949b7f1e9508c38b54`
* job `resume-or-run` (`95156552526`) の step 12 `Run or resume one whole-process slice` が実行中
* step 5 `Restore predecessor runtime` は skipped。したがってこの run は predecessor artifact を復元しておらず、現在の logical cursor/artifact は外から authoritative に取得できない

## なぜ現行 dispatch では shard にならないか

静的監査の根拠は以下。

* `.github/workflows/d972-dovetail-v2.yml:4-15` の dispatch input は `resume_run_id` と `slice_minutes` だけで、`shard_count/index`、task path、range、`k/H` のいずれもない。
* 同 workflow `:23-25` は全 run を `d972-dovetail-v2-whole-process` という一つの concurrency group に束ねる。
* `:43-77,94-101` は最新成功 predecessor artifact だけを選択・復元する。これは shard selector ではない。
* `:484-488` は固定の `d972_dovetail_producer_v2.py --campaign-driver` を起動する。producer が `D972_TASK_G` を内部生成するため、dispatch 側から task/range を注入できない。
* `search/d972_dovetail_producer_v2.py:403-419` は外部 task があれば単一 cursor を読むだけであり、range/shard の入力契約はない。DMTCP は process-tree の opaque state を復元するので、外側から cursor を切り出して並列 fork することも sound ではない。

従って、今の run が将来進む範囲を知らないまま別 run を出すと、同じ whole-process traversal を再実行するか、将来同じ cell に到達して重複する。現在の run との非重複は `UNKNOWN` であり、計画だけで `DISJOINT` とはしない。

## 作成した独立 planner/checker

新規 `search/d972_dovetail_shard_plan_v1.py` は producer/checker を import せず、GAP も起動しない。v1 の固定 task-radix は producer の `search/d972_dovetail_producer_v1.py:1309-1318` と worker v2 の `search/d972_dovetail_worker_v2.g:576-580` に合わせている。

固定 `(k,H)` cell について

```text
A = aut_count^2
D = k^relator_count
L = k^2
flat = ((aut_pair_index * D) + defect_index) * L + lift_pair_index
```

`lift_pair_index` が最速の半開区間 `[flat_start, flat_stop)` を balanced に割り、全 shard の合併が cell 全体を gap/overlap なく覆うことを独立に検査する。各 plan は campaign、universe、manifest/input digest、task-radix digest、plan digest、cursor 境界を固定する。実行中 run の interval を外部 receipt で与えない限り、`active_run_overlap` は明示的に `UNKNOWN_NO_ACTIVE_RUN_INTERVAL`。与えられた interval と重なる計画は拒否する。

計画/self-test のコマンドは次の通り（dispatch ではない）。

```text
python -B search/d972_dovetail_shard_plan_v1.py --self-test
```

実際の plan を作るには、exact worker receipt から得た `K,H,A,R,N,i` を使う。

```text
python -B search/d972_dovetail_shard_plan_v1.py \
  --k K --h-index H --aut-count A --relator-count R \
  --shard-count N --shard-index i --output plan-i.json
```

ここで `K,H,A,R` を推測してはいけない。現行 workflow にこの入力を渡す dispatch parameter が存在しないため、現時点の安全な exact dispatch command は「なし」である。

## receipt の端末条件

将来 versioned worker/producer が shard を実行する場合の最小 receipt binding は、`campaign_id`、`universe_id`、`input_digest`、`manifest_sha256`、`shard_count/index`、`task_radix_sha256`、`complete`、`cap_hit`、`zero_fiber`、`isolated`、`producer_checker_agree`、`final_postcheck_sealed` である。

* `zero_fiber=true` かつ isolated、producer/checker agreement、final postcheck seal の全てが揃った complete shardだけを `A_TERMINAL_ELIGIBLE` とする。
* cap、partial/missing shard、未sealed、non-isolated zero は `UNKNOWN`。partial shard set も `UNKNOWN` に落とす。
* 全 shard が exact cover を完了し、zero が一つもない場合の出力は `B_SIDE_EVIDENCE_LOCAL_SHARDS_EXHAUSTED` に限る。`global_b_status` は `UNKNOWN_NOT_GLOBAL_B` であり、global B や Ihara 結論は出さない。

このまま GHA で並列化するには、workflow/producer/worker を別 version にして、上記の shard/range inputs と active-cursor non-overlap receipt を workflow 自身が bind する必要がある。論理 cursor だけを DMTCP image から再構成する実装は採用しない。

## 検査結果・変更範囲

`python -m py_compile search/d972_dovetail_shard_plan_v1.py` と `python -B search/d972_dovetail_shard_plan_v1.py --self-test` は成功し、出力は `SELFTEST_PASS schema=d972-dovetail-shard-plan/v1`。境界 cursor、exact cover、active interval overlap 拒否、partial/cap UNKNOWN、sealed zero の A 分類、全 shard no-zero の local-only 分類を含む。

変更は新規 planner `search/d972_dovetail_shard_plan_v1.py` と本返信だけ。ローカル GAP/重計算、workflow 編集、commit、push、dispatch は行っていない。

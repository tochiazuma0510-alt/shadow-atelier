# Luna reply 797 — A4 bordered-resume reached-path repair v5

## Verdict

Task793 の controlling FAIL 一覧に対する到達可能な state/certificate 修理を、凍結した v434 数学・row-26 authority・candidate order/roster・caps・immutable pins の範囲で実装した。GHA、network、production replay、git は実行していない。`verified=false`。

修理済みの主な到達経路は、fresh nonempty ordinary B prefix の archive identity/reconciliation（zero local shard）、完全 HEAD、ordinary terminal/event と R:<row> の結合、同一 reducer による raw/normalized coset と scale (`2/1`) 検査、accepted row の即時挿入、stale `obsolete` の clear、arbitrary ordinary continuation/RESOURCE の origin・authority・no-progress 検査、独立 raw-K recurrence、full B+K/closure 比較である。

## Bounded evidence

実行したのは次の bounded checks のみ。

- `python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v30.py` — PASS
- `python -B -m py_compile crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py` — PASS
- `python -B search/d972_r07_word_independent_successor_kernel_v30.py --fixture` — PASS
- `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py --fixture` — PASS

Producer fixture の到達操作は `restore_files=1`, `direct_restore=1`, `archive_rows_reconciled=1`, `local_shards=0`, `prepare=2`, `close_batch=2`, `commit=1`, `publish_obsolete=1`, `stale_obsolete_cleared=true`。controls は fresh nonempty zero-local restore、forged/missing terminal、mixed row ID、unrelated coset、swapped scale、R27→R28 lifecycle、honest R28、2 physical rows、one packed B owner、duplicate metadata、2/1 migration、final positive EOF を全て true とした。主 fixture の physical counters は envelope/apply `1/1`、head compare `1`、query transition `1`、candidate reductions `2`、shard decodes `2`（最大 `2`）。

Checker fixture は `status=PASS`, `two_passes_max=2`, `route_guard=5`, `positive_route=4`, `physical_validation=3`, `resource_validation=5`, `k_rebuild=3`, `positive_compare=2`。fresh nonempty restore、forged terminal/HEAD、mixed row ID、unrelated/swapped scale、R27→R28 anchor、RESOURCE mutations、honest R28、raw-K reconstruction、fabricated K、forged full closure rejection を全て true とした。`resource_positive_exclusive=true`。

GAP driver generation は external mirror `C:\Users\81905\AppData\Local\Temp\task797_gap_455da3c156e14d2fafabb94c1c29dad5` で `gap.ps1 search\\d972_r07_word_independent_successor_kernel_gha_driver_v52.g -ExtraArgs -c D972_R07_A4_TASK552_MODE:=List([65,67,84,85,65,76,95,80,82,79,68,85,67,84,73,79,78],CharInt);;` を実行し `GAP_EXIT=0`。生成 shell は 10616 bytes / SHA-256 `109f1100e98ec274b966fd5cf2702bd33949f70805edcc05121a0760a3af42ba`。同じ external shell に `C:\Program Files\Git\bin\bash.exe -n ci/out/task797_v52.sh` を実行し exit `0`。GHA dispatch はしていない。

## Exact identities

全ファイルは UTF-8 LF（CRLF 0）。

- `search/d972_r07_word_independent_successor_kernel_v30.py`: 126082 bytes, SHA-256 `e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d`
- `crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py`: 123232 bytes, SHA-256 `32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f`
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v52.g`: 13267 bytes, SHA-256 `d0ee420bd3e06ec9a7335060afa5ca4fefc59c38639508da66f0c3da01090450`
- `sol/luna_reply_797_r07_a4_bordered_resume_repair_v5.md`: final LF identity is reported with the handoff (a file cannot embed its own SHA-256 without changing that SHA).

保持した frozen identities: v28 owner 88560 bytes / `60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb`, generated 365327 bytes / `eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14`; v36 owner 39762 bytes / `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb`, generated 348399 bytes / `3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff`; proof v434 `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d`; pinned base archive `841367330` bytes / `2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7`.

Peak RSS は bounded fixture では測定していない（production-sized replay は禁止）。

READY_FOR_SOL_AUDIT=yes

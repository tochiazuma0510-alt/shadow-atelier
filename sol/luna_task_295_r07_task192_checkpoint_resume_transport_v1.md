# Luna task 295 — task192 checkpoint resume transport v1

依頼者: Sol / 2026-08-28

## 0. 役割と変更可能範囲

task192 run 33149728601 の sealed v3 checkpoint を、workflow 変更なしで次の GHA run へ渡す
transport driver を作る。数学 engine は変更しない。次の二ファイルだけを作ること。

1. search/d972_r07_normalized_exact_common_word_cached_resume_gha_driver_v1.g
2. sol/luna_reply_295_r07_task192_checkpoint_resume_transport_v1.md

Python/GAP/GHA/network/git は実行しない。次の二入力は parent Sol が既に作成済みであり、
変更してはならない。

  ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.zip
  5001811 bytes
  f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566

  ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.manifest.json
  1328 bytes
  6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302

## 1. immutable input

ZIP は次の一 entry だけを持つ。

  d972_r07_normalized_exact_common_word_cached_v3.json.checkpoint.json
  raw bytes  86368039
  raw sha256 c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab

manifest は source run 33149728601、head
7dd85c94c01e35e090917f9d11f9a7252a260523、artifact id 9681838782、
terminal、3,145,728 boundary pairs、2,896 retained columns、および全 false claims を bind
する。driver は ZIP と manifest の bytes/SHA を GAP StringFile/HexSHA256 で pin する。

次も pin する。

  producer search/d972_r07_normalized_exact_common_word_cached_v3.py
  193704 / f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37

  checker crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py
  154009 / dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10

  serial driver search/d972_r07_normalized_exact_common_word_cached_gha_driver_v3.g
  11548 / 2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d

producer/checker は各自の internal transitive pins を保持する。

## 2. guarded extraction

driver は ASCII only。生成する bash は set -euo pipefail。
Python standard-library zipfile を使う短い extraction helper を driver 内から呼んでよいが、
repository source を import しない。

helper は次を検査する。

1. ZIP namelist が上記一 entry と literal equality
2. manifest schema/path/bytes/SHA/member/source run/head/artifact/progress/false claims
3. ZIP bytes/SHA（driver pin に加え helper でもよい）
4. decompressed raw bytes/SHA
5. path traversal がないこと

raw input は output artifact と混同しない固定 fresh path
ci/resume/task192_run33149728601_checkpoint.json に展開する。既存なら stale STOP。
extract helper の exact-one marker を log へ残す。raw input 自体は ci/out に複製しない。

## 3. resumed producer and checker

fresh output paths は versioned にする。

  ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json
  ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json.checkpoint.json
  ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.producer.log
  ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.checker.log
  ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.ok

producer を次の引数で直列実行する。

  --mode PRODUCTION
  --output <fresh receipt>
  --resume <extracted raw checkpoint>
  --seconds 19800
  --boundary-pairs 8000000
  --fibre-scans 80000000
  --candidate-words 2000000
  --retained-columns 250000
  --checkpoint-bytes 4000000000
  --rss-bytes 5700000000
  --oracle-rounds 1

その後、既存 helper-nonshared checker を fresh receipt に対して必ず直列実行する。
producer/checker terminal grammar と exact equality は現行 task192 serial driver の PRODUCTION
contractをコピーし、COMMON または登録済み UNKNOWN_RESOURCE/UNKNOWN_INPUT だけを許す。
COMMON なら checkpoint sidecar が存在しないこと、resource stop なら receipt が指す sidecar が
存在することは checker に加えて shell でも確認する。producer/checker exact-one marker、
final nonempty sentinel、stale output rejection を強制する。

## 4. boundary

resume は producer 自身の rank-zero replay firewall と checker の独立 checkpoint replay を
通る。checkpoint を positive/negative result として信用しない。COMMON + independent checker
acceptance のときだけ A0 positive terminal 候補となる。UNKNOWN_RESOURCE なら新 checkpoint
prefix に過ぎない。

workflow は変更しない。driver 自身の raw self-SHA は持たず、path/schema/version identity と
parent が後で返信へ記録する commit SHA を使う。

## 5. reply

driver bytes/SHA、全 pin、fresh paths、extraction gates、exact command、terminal grammar、
未実行、fake/Ihara false を報告する。

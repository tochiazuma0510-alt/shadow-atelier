# Luna reply 297 — task192 fixed-dual parallel boundary v4

Status: `UNEXECUTED`.

Created only the five authorized v4 paths. The producer parallelizes one
frozen-dual boundary correlation using Linux `multiprocessing` with explicit
fork workers. It authenticates contiguous shard cover, pair counts, dual and
descriptor digests, F3 partial merges, contributor order, the exact
`(block, translation_blob, relator_index)` winner, translated-row/scalar
equality, and two isolated dual epochs. The independent checker recomputes
the serial oracle and rejects all 20 declared semantic mutations.

The GAP driver pins v3 inputs and the v4 producer/checker/fixture by bytes and
SHA using `StringFile`/`HexSHA256`, generates an ASCII bash script with
`set -euo pipefail`, uses `nproc` to select 2–4 workers, rejects stale outputs,
requires exact terminal lines/equality, and emits one sentinel. Production
requires an explicit authenticated `ci/in/*` resume path and otherwise stops
closed as `UNKNOWN_INPUT`.

## File identities

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_normalized_exact_common_word_parallel_v4.py` | 12845 | `517953fde4c930cea706a26630d67651fdd7dc3ff1522045e240a7637c536170` |
| `crosscheck/check_d972_r07_normalized_exact_common_word_parallel_v4.py` | 9103 | `339433f0c1b677c6276079f740f44609e67754f0cd9f7a8552d9fed8d4e3661f` |
| `search/d972_r07_normalized_exact_common_word_parallel_gha_driver_v4.g` | 5685 | `48177b8e734ec578016da80601be93369bda0dd58c59e646e312587f2dc2e88e` |
| `search/certs/d972_r07_normalized_exact_common_word_parallel_selftest_v4_20260828.json` | 280 | `64b565fa910b0a66a06ee29258d523d79702d37f9d38b101a805e69f560dc1ec` |
| `sol/luna_reply_297_r07_task192_parallel_boundary_v4.md` | not self-pinned | not self-pinned |

SELFTEST contract: four frozen-dual cases (two-shard active, cross-shard
cancellation, exact lexicographic winner, and no-active), worker counts 2/3/4
against a separate serial oracle, two consecutive epochs with no state leak,
and 20/20 resealed mutation rejections. No SELFTEST or production execution
was performed.

The driver also immutably pins the imported v3 producer/checker/driver/fixture:
`193704/f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37`,
`154009/dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10`,
`11548/2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d`,
and `276/c49f434ad3daf1cc661ba45563dbb9557d436f91dca78c8ee0f47ed70332da12`.

No A0 COMMON result, compatible lift, fake certificate, or Ihara witness was
obtained. No mathematical claim is made.

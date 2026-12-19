# Luna reply 499 — A4 intra-query physical-shard resume v1

Implemented only the four requested outputs.  Task496/A0, arithmetic,
legal-source order, evaluator, caps, terminal meanings, workflow, git, GHA,
and production execution were not touched.

Semantic diff:

- `search/..._v23.py:32-184` is an exact-pin successor of v22.  Its
  in-memory generated successor adds sealed `prepare/query/commit` pending
  payloads (`R:27` equation), canonical 64-candidate shard batches, ordered
  shard/HEAD chain seals, physical raw-identity rows, boundary/combined
  details, formal/event/epoch fields, atomic shard/HEAD installation, and
  direct restore maps without insertion/reduction.
- `crosscheck/..._v32.py:24-74` is independent of v23 and exact-pins v31.
  It validates shard order/seals/chain/offsets, HEAD-ahead rejection,
  raw-identity and physical-row digests, both formal ledgers, pending target /
  word / bridge digests, open-query cursor equation, and duplicate completed
  terminal rejection.
- `..._v42.g:8-49` exact-pins v41, records all six immutable row-26 members,
  binds v23/v32 wrapper and generated-source pins, resumes at row 27, and
  emits a v42 producer/conditional-checker shell with distinct v42 paths.

Final pins:

| output | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v23.py` | 14472 | `d9c082570cfa5c52254e159cd91ad0e722e5ad0ee1ea2c52e8161c2729ee1d9a` |
| v23 generated source | 266117 | `d406f1128dc66bc526fe5babf0f9fee0b086d7fce348f1435a7516d8090b9ef6` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v32.py` | 10036 | `8582b707cc63a965d0eef55a9df5d514b0601afee68118dddba236765034ffa0` |
| v32 generated source | 293042 | `80ac3ff80b106691f667840891e99904b1a9f2bc58dfe0b700b893904ad38440` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v42.g` | 4362 | `650b1d052dbae8df65b2b8a4e8b7a33ab6f9c66d7b74117600e361b1dfa74629` |

Frozen v22/v31 owner pins were checked as specified; v42 pins v41 as
`2674 / 002dcea0d78bb14252e975ff69311f596aac742392658a9b7fb7022cf5c17bbd`.
The row-26 release/member registry is exact (`56410 /
5771806de2bfa769ef7d83364acd65d618be2a663d02a74497943c746a3360e3` and six
member pins from Task485).  No transient row-27 rank 138592 is claimed.

Bounded commands/results:

```text
python -B ...v23.py --self-test
R07_A4_PHYSICAL_SHARD_V23_SELFTEST_PASS batches=3 candidates=192 interruption=PASS head_ahead=REJECT raw_identity_drift=REJECT

python -B ...v32.py --self-test
R07_A4_PHYSICAL_SHARD_V32_SELFTEST_PASS batches=1 physical_entries=3 mutations=8 head_ahead=REJECT raw_identity_drift=REJECT terminal_duplicate=REJECT

AST wrapper/generated compilation: PASS
driver exact wrapper/generated pin check: PASS
GAP ReadAsFunction(v42): PASS
generated v42 shell bash -n: PASS
```

The synthetic interruption compares uninterrupted execution with restore
after three closed 64-candidate batches and requires exact final equality.
Restore direct-load is exercised with no insertion/reduction call.  No real
6441-row computation, GAP production, GHA, workflow, or git operation ran.
Mathematical status remains A4 `1/3 UNKNOWN_RESOURCE`, cross-checked through
row 26; fixture success is not progress.

TASK499_R07_A4_INTRAQUERY_PHYSICAL_SHARD_RESUME_PASS

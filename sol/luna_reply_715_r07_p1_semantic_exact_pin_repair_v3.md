# Task715 result — P1 semantic producer v3 exact-pin repair

Status: `READY_FOR_SOL_P1_SEMANTIC_V3_AUDIT`; `verified=false`.

Only the new v3 producer and this reply were created.  v2 and all earlier
files remain unchanged.  No real Task554 artifact, GHA, git, workflow, or
parallel computation was used.

## Three bounded repairs

1. Exact equality pins: lines 26--31 bind the four ordered record/lower/lifted
   triples and the commissioned aggregate digest.  `validate_equality_receipts`
   requires every indexed record literally, and `validate_prepare_receipt`
   requires the exact aggregate literal.  A changed valid-hex lower digest
   with a recomputed aggregate is rejected by the production join validator.
2. Exact DAG pins: line 32 binds all four indexed DAG digests.  Block replay
   requires its reconstructed body DAG digest to equal the indexed pin, and
   `validate_block_receipt` requires the same exact value at join.  A different
   valid-hex digest is rejected.
3. Exact CLI exclusion: `validate_cli` requires exactly one of selftest,
   prepare, block, or join and makes `--index` equivalent to selecting block.
   `main` calls it before any phase work.  Selftest covers no phase, two phases,
   missing block index, and all three forbidden index combinations.

All Task711 packet range/EOF, endpoint parity/Walsh, context-cache, deque FIFO,
three-value envelope, strict type/false flag, live kernel, and 65,340-count
repairs are retained.

## Bounded checks

```text
python -m py_compile search/d972_r07_grade2_p1_componentwise_semantic_replay_v3.py
PASS

python -B search/d972_r07_grade2_p1_componentwise_semantic_replay_v3.py --selftest
status=PASS
fixture_accept=2
rejections=33
valid_hex_dag_mutation=REJECT
coordinated_equality_mutation=REJECT
forbidden_index_combinations=REJECT
live_entry_points=exact_root,prepare_packet_range,block_envelope,actor_row,
  block_replay_kernel,projector_identity,join_receipt_validator,cli_validator

--selftest --index 0: exit 1, index_phase
--prepare-replay fixture --index 0: exit 1, index_phase
--join-receipts a b c d e --index 0: exit 1, index_phase
```

`REAL_TASK554_REPLAY=DEFERRED_TO_GHA`; `verified=false`.

## Exact output receipt

| file | bytes | LF | final LF | SHA-256 |
|---|---:|---:|---|---|
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v3.py` | 40889 | 380 | true | `4463072d6c013e9aa3bfeb90ecc997445c2c9fe06e17ca38abb0c1a18dd2ea8f` |

The reply's own exact byte/LF/final-LF/SHA-256 receipt is supplied externally
after sealing because embedding its own digest would change the preimage.

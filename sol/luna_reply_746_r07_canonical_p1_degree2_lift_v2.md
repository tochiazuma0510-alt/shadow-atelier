# Luna reply 746 -- canonical P1-DAG degree-two lift producer v2

Implemented only the designated producer.  The checker dependency is the
v494 checker-v4 amendment (the v3 source stopped on the finite sealed-head
schema defect).

## Exact producer file

| file | bytes | LF bytes | CR bytes | final LF | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_canonical_p1_dag_degree2_lift_v2.py` | 74018 | 1643 | 0 | yes | `de6efb8a513b2966e344d891ecb1f65dc47e259adbcce3194b3861838f24ab53` |

Pins are grade1-v4 `1fb4b296...`, grade2-prebuild-v1 `acffa387...`, semantic
replay-v5 `dc5931c3...`, and checker-v4
`cc9a27e8ab447ecd6e4fbebbd1240195e442d6c5eb14241a5f9d7c669154ee19`.
The launch schema binds the producer, semantic replay, and checker executable
hashes, five raw artifact identities, six receipt hashes, checker-result hash,
source run/attempt/head, and import hashes.

## Call graph and bounded state

The authenticated path is:

```text
load_exact (hashed bytes, ordinary transitive names)
  -> v5 phase validators + exact v5 join
  -> checker-v4 producer-chain/result validators
  -> raw-root/blob registry and launch boundary
  -> LazyP1 + on-demand projected seed/actor/v486 packet origin
  -> prior-only recurse_node
  -> PackedCache + flat InstructionSink
```

The producer does not call or copy
`origin_full_lift`, `build_b1_degree2_lifts`, `full_lower_zero`,
`assemble_b1_relations`, or any Task565 physical/module builder.  `LazyP1`
uses read-only packed matrices; projected seeds are evaluated per origin, and
actor/transition branches decode only the needed earlier row.  There is no
assembled global matrix, all-seed/projected array, or coefficient forest.
The cache is exactly 8,059 rows x 36,288 bytes = 292,444,992 bytes.  Both
streams are flushed and fsynced every 128 rows and at terminal; actual mode
uses mandatory Linux `/proc/self/status` RSS and stops as `UNKNOWN_RESOURCE`
on a cap, timeout, interrupt, or unavailable RSS.  Temporary candidates are
removed on failure and only an atomic fresh-output promotion can succeed.

## Bounded fixture and commands

The live dependency-injected fixture reaches canonical six-receipt,
checker-v4, and launch validation plus mutations; exact projected-seed and
all four `(1,-1,2,-2)` actor slots; the nonzero-P1 complete v486 projector and
packet-byte mutation; triangular actor P1-to-P2 change; ordered scale-two
reduction and P1 truncation mismatch; bool/forward/duplicate rejection;
packed cache, checkpoint, instruction LF/row/EOF, source-pin, and isolation
guards.  Its AST trap reports no forbidden calls.

```powershell
$pyc=Join-Path $env:TEMP 'task746-pyc'
$env:PYTHONPYCACHEPREFIX=$pyc
python -m py_compile search/d972_r07_canonical_p1_dag_degree2_lift_v2.py
python -B search/d972_r07_canonical_p1_dag_degree2_lift_v2.py --selftest
```

Observed selftest: `selftest=PASS`, `fixture_accept=3`, `rejections=16`,
`full_projector_nonzero_p1=true`, `all_four_actor_slots=true`, `scale_two=true`,
`forbidden_calls=[]`, `semantic_checker_launch_validation=true`.
No real parent roots, 292 MB cache, workflow, git, or GHA operation was run.

```text
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
GRADE2_DECISION=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
```

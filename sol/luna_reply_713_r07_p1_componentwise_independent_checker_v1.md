# Task713 result — independent P1 componentwise checker v1

Status: `READY_FOR_SOL_P1_INDEPENDENT_CHECK`; `verified=false`.

Only the commissioned checker and this reply were created.  The Task709/711
producer, pinned v4/structural sources, workflows, Git state, and real
Task554 artifacts were not changed.  No GHA, Git operation, or production
five-artifact replay was run locally.

## Exact files

| file | bytes | LF count | final LF | SHA-256 |
|---|---:|---:|---|---|
| `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py` | 120896 | 2502 | true | `8bdf4b915a7e1db04d2ba25c967d37e383293e70d7112e3f8e8ff195a0352c4f` |
| `sol/luna_reply_713_r07_p1_componentwise_independent_checker_v1.md` | 4897 | 122 | true | self-referential SHA intentionally omitted; reported to parent |

The producer source is read only for provenance and receipt binding.  Its
current pinned bytes are 37952 bytes, 362 LF, final LF true, SHA-256
`4f1236d9127f3ce3a92f15e0ec8e594b673ec827201bf80e1a3190f3b6e2404a`.
The checker imports only Python standard-library modules and numpy; it does
not import the producer, v4, structural, or any shared executable helper.

## Implemented independent route

The checker locally reconstructs quotient/affine/Fox arithmetic, all four
pure Q1 projector words and full endpoints, the Walsh table `[1,0,0,0]`,
packed GF(3) echelon insertion/reduction, actor actions, old closure and
lift DAGs, packet indexing, block FIFO/DAG replay, canonical JSON/HEAD/body
seals, safe roots, blob names/shapes/SHA/EOF, and stable file identities.

The actual `--check` mode takes seven positional values after `--check`:

```text
python crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py --check PREPARE_ROOT BLOCK0_ROOT BLOCK1_ROOT BLOCK2_ROOT BLOCK3_ROOT PRODUCER_RECEIPT OUTPUT
```

The equivalent named form is `--prepare-root PREPARE_ROOT --block-roots
BLOCK0_ROOT BLOCK1_ROOT BLOCK2_ROOT BLOCK3_ROOT --producer-receipt
PRODUCER_RECEIPT --out OUTPUT`.  A canonical checker receipt and the unique
success marker are emitted only after all five phases, all packet EOF/range
checks, exact component comparisons, and producer-receipt comparison pass.

The replay obligations are charged separately:

```text
old seed/lower       176
old actor/lower     8056
packet components  32928
new-row actors      24180
total               65340 = 176 + 8056 + 32928 + 24180
old/new DAG nodes   2014 + 6045 = 8059
```

The implementation retains one old character owner/lift or one new block
owner at a time, streams packet rows in 1 MiB chunks, and never constructs an
`8059 x 96776` resident matrix.  The resource guard applies wall/RSS caps
(`D972_P1_CHECKER_SECONDS`, `D972_P1_CHECKER_MAX_RSS`) throughout blob,
packet, closure, lift, and DAG loops; exhaustion raises only
`UNKNOWN_RESOURCE` and writes no receipt or success marker.

## Bounded checks

```text
python -m py_compile crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py
  PASS
python crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py --selftest
  PASS
  fixture_accept=6
  rejections=27
  actual_five_artifact_check=DEFERRED_TO_GHA
  verified=false
```

The selftest reached the live kernels `projector_identity`, `safe_root`,
`packet_segment`, `old_closure`, `old_reduction`, `old_lift_dag`,
`block_fifo`, and `receipt_comparison`.  These are calls through the same
production arithmetic/parser/replay functions, with toy dimensions only;
the real five roots were not opened.

## Fixture rejection table

Every row below returned `REJECT` through a live checker gate.

| mutation | result |
|---|---|
| second-character packet offset reset | REJECT |
| malformed/trailing packet | REJECT |
| sign flip | REJECT |
| coefficient 2 changed to 1 | REJECT |
| wrong actor order | REJECT |
| word reversal | REJECT |
| forward DAG edge | REJECT |
| wrong block basis byte | REJECT |
| projector vector mutation | REJECT |
| projector word reversal | REJECT |
| wrong obligation arithmetic | REJECT |
| bool-as-int | REJECT |
| nested bool count | REJECT |
| nested bool index | REJECT |
| nested bool rank | REJECT |
| nested bool telemetry | REJECT |
| wrong parent digest | REJECT |
| wrong source head | REJECT |
| producer claim A0 | REJECT |
| producer claim COMMON | REJECT |
| producer claim compatible lift | REJECT |
| producer claim FAKE | REJECT |
| producer claim IHARA | REJECT |
| producer claim verified | REJECT |

## Claim boundary

The only possible terminal claim is an independent match of the five-artifact
P1 componentwise semantic replay.  All downstream flags remain false:
`precision2=false`, `A0=false`, `COMMON=false`, `COMPATIBLE_LIFT=false`,
`FAKE=false`, `IHARA=false`, and `verified=false`; `resident_global_matrix`
is false.  `independent_checker=true` is checker metadata only.

```text
ACTUAL_FIVE_ARTIFACT_CHECK=DEFERRED_TO_GHA
verified=false
```

# Task709 result — phase-separated componentwise P1 producer

Status: `READY_FOR_SOL_P1_SEMANTIC_PRODUCER_AUDIT`; `verified=false`.

Only this new producer and this reply were created.  The frozen structural
producer, workflows, v220, source artifacts, grade1-v4, and all other files
were left unchanged.  No actual five-artifact replay and no parallel Python
were run: `REAL_REPLAY_DEFERRED_TO_GHA`.

## Implemented modes

`search/d972_r07_grade2_p1_componentwise_semantic_replay_v1.py` exposes:

- `--selftest`;
- `--prepare-replay PREP_ROOT`;
- `--block-replay PREP_ROOT BLOCK_ROOT --index I` for `I=0,1,2,3`;
- `--join-receipts PREP_JSON B0_JSON B1_JSON B2_JSON B3_JSON`.

The prepare path pins and authenticates the exact v4 arithmetic source,
Task554 prepare body/roster/blobs, rebuilds each old packed lower closure and
lift in isolation, and streams all four packet components in origin order.
The block path authenticates the selected packet and block envelope through
the repaired structural helpers, replays packet insertion and FIFO actor
closures, and compares expressions, DAG nodes, and packed basis bytes.  The
join requires ordered distinct block indices, common source/prepare ancestry,
all frozen body/basis digests, exact totals, and the field-level projector
identity before emitting the componentwise terminal.

No `8059 x 96776` matrix is assembled.  Prepare retains one character's
packed owner and lift at a time; packet data is streamed.  A block retains one
packed owner and one packet stream; no other block is loaded.

## Bounded selftest

```text
py_compile: PASS
selftest: PASS
fixture_accept: 1
rejections: 12
packet sign/raw-grade confusion: REJECT
packet byte mutation: REJECT
expression coefficient mutation: REJECT
DAG forward edge: REJECT
actor transition mutation: REJECT
shared-Aux omission: REJECT
wrong block index/ancestry: REJECT
duplicate/missing join receipt: REJECT
bool-as-int and noncanonical receipt: REJECT
actual replay: DEFERRED_TO_GHA
```

## Exact candidate receipt

| file | bytes | LF count | final LF | SHA-256 |
|---|---:|---:|---|---|
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v1.py` | 21571 | 190 | true | `c4574c4fd512a38c3c2a1b7a1e0abff126233c2eb07d5d26797ef8493db81e55` |

## Static import/API census

- pinned dynamic imports: grade1-v4 SHA
  `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` and
  repaired structural producer SHA
  `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73`;
- live arithmetic calls include `close_lower_block`,
  `evaluate_old_lifts`, `associated_grade_actor`, `PackedEchelon`, and
  packed-trit codecs;
- exact service tuples include the prepare artifact and all four block
  artifacts, with the frozen PARENTS/BASIS digests;
- no checker, grade-two claim, A0, COMMON, compatible lift, FAKE, IHARA, or
  Lean verification is asserted.

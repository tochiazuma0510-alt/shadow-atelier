# Task711 result — P1 componentwise semantic replay v2 finite repair

Status: `READY_FOR_SOL_P1_SEMANTIC_PRODUCER_AUDIT`; `verified=false`.

Only the new v2 producer and this reply were changed.  v1, workflows, v220,
git state, GHA, and real Task554 artifacts were not touched.  No actual
artifact replay or parallel/local heavy computation was run.

## Exact files and receipts

| file | bytes | LF count | final LF | SHA-256 |
|---|---:|---:|---|---|
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v2.py` | 37952 | 362 | true | `4f1236d9127f3ce3a92f15e0ec8e594b673ec827201bf80e1a3190f3b6e2404a` |
| `sol/luna_reply_711_r07_p1_componentwise_semantic_finite_repair_v2.md` |  |  |  |  |

The reply's own final digest is supplied in the handoff (embedding a digest
inside the bytes would make that digest self-referential).

## Finite repair evidence

| repair | implementation location | bounded evidence |
|---|---|---|
| 1 safe root | `load_module`, `exact_root` | `lstat().st_mode` directory/regular-file checks, symlink/reparse rejection, exact roster and case-fold collision retained; file-as-root fixture rejected |
| 2 dynamic loading | `load_module` | temporary name is installed in `sys.modules` before `exec_module`; prior entry is restored or removed on every load failure |
| 3 packet position | `seek_packet_range`, `consume_packet_range`, `replay_prepare` | each authenticated packet stream is opened once; each character seeks its authenticated `[begin,end)` range and must finish at `end*row_bytes`; final-range EOF is explicit; toy two-range fixture confirms the second range starts at row 2 |
| 4 block envelope | `block_envelope`, `replay_block` | exact `(safe_root, body, body_bytes)` triple is unpacked; returned safe root is used for basis reads; three-value stub fixture exercised |
| 5 actor row | `complete_actor_row`, `replay_block` | four slots are allocated before indexed writes and all slots are required before transition assignment; incomplete-row fixture rejected |
| 6 projector | `assert_projector_identity`, `validate_projector`, `join` | each pinned pure endpoint directly checks `(ID9,label[0],label[1])`, then `cv` computes all four parity sums `[1,0,0,0]` modulo 3; table, table digest, and pure-word digest are receipt-bound and independently recomputed at join; altered-cv/table/endpoint fixtures rejected |
| 7 obligations | `validate_join_receipts` | old local count is `176+8056=8232`; block compound total is `57108`; exact equation `8232+32928+24180=65340` is required |
| 8 receipts | `validate_prepare_receipt`, `validate_block_receipt`, `validate_join_receipts` | exact schemas, source ancestry, producer/body pins, nested keys, plain-int counts/ranks/attempts, equality digest, projector object, fixed parent/basis digests, false-by-identity flags, and non-bool telemetry are checked |
| 9 live fixtures | `selftest` | fixtures enter `exact_root`, packet range, `block_envelope`, `replay_block_kernel` (origin insert → accepted node → four actors → FIFO exhaustion), actor-row, projector, and the production join receipt validator; nested count/index/table/source/rank/flag/telemetry/DAG-digest mutations are rejected |

The prepare root safety gate now runs before sealed-body reads.  Packet
authentication remains whole-file once per component, while replay itself is
range-local and does not reread the first character range for later
characters.  The frozen phase split and packed-memory design are unchanged.

## Bounded checks

```text
py_compile: PASS
selftest: PASS
fixture_accept: 2
rejections: 26
live_entry_points: exact_root, prepare_packet_range, block_envelope,
  actor_row, block_replay_kernel, projector_identity, join_receipt_validator
REAL_TASK554_REPLAY=DEFERRED_TO_GHA
verified=false
```

The terminal remains only the componentwise P1 semantic replay claim.  The
producer still emits `independent_checker=false`, `precision2=false`,
`A0=false`, `COMMON=false`, `COMPATIBLE_LIFT=false`, `FAKE=false`,
`IHARA=false`, and `verified=false`.

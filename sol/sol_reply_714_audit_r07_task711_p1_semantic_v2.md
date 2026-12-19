# Sol Task714 — Task711 P1 componentwise semantic v2 release audit

## Verdict

```text
VERDICT=FAIL_P1_SEMANTIC_V2
SAFE_TO_DISPATCH_GHA=no
verified=false
```

The frozen v2 repairs the Task710 packet, block, projector, arithmetic, root,
loader, and hot-path failures, and its bounded selftest is genuinely live.
Release remains blocked by two exact-receipt omissions and one CLI
mutual-exclusion omission.  These are finite Task711/Task714 contract failures,
not requests for broader hardening or redesign.

## Frozen audit inputs

| file | bytes | LF | final LF | SHA-256 |
|---|---:|---:|---|---|
| `sol/sol_task_714_audit_r07_task711_p1_semantic_v2.txt` | 2,550 | 46 | yes | `acf676a09a4d6c9b9be2393bf7297bc4da771f7382a46bd977fa59328e6b17b6` |
| `sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md` | 7,343 | 162 | yes | `f8a8684544bcc125c075b59ff793041906aa9bb53cfff0d223166a4894597a92` |
| `sol/sol_reply_706_audit_r07_v482_componentwise_semantics.md` | 7,563 | 167 | yes | `220c019516da0bd7ee2fe4f6634bf448a581c451fab9c921c6b0b40ebafc13f3` |
| `sol/sol_reply_710_audit_r07_task709_p1_semantic_producer.md` | 13,212 | 259 | yes | `05f1d2f66fc8ad1d96b9ddb5a31f36ed70f0e99efbf3758ae08929862f54509a` |
| `sol/luna_task_711_r07_p1_componentwise_semantic_finite_repair_v2.md` | 5,622 | 113 | yes | `5abea1668788dd243847eeb450f89dc70a44fac6e4f9472c92781a82da3b353e` |
| `sol/luna_reply_711_r07_p1_componentwise_semantic_finite_repair_v2.md` | 4,028 | 54 | yes | `f3288fa3e05a1d92bf631b9309e59d93b6184316537a3d1dce6983dca611962a` |
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v2.py` | 37,952 | 362 | yes | `4f1236d9127f3ce3a92f15e0ec8e594b673ec827201bf80e1a3190f3b6e2404a` |

The v2 producer receipt exactly matches the Task714 frozen receipt.  Its two
loaded sources also match their literals: v4 is
`1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4`
and the structural producer is
`38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73`.

## F714-1 — exact block DAG receipt remains unbound (blocker)

`validate_block_receipt` checks only that `dag_sha256` is syntactically a
64-character lowercase hexadecimal string
(`search/d972_r07_grade2_p1_componentwise_semantic_replay_v2.py:240`).  It does
not compare it with the exact DAG digest from the corresponding frozen block
body, despite Task711 §1.8 requiring exact indexed parent/basis/DAG digests.
The later join checks at lines 250--259 never add that comparison.

A bounded mutation started with `_fixture_receipts`, changed block 0's DAG
digest to a different valid value (`"f" * 64`), and called the same
`validate_join_receipts` used by production `join` at line 259.  Result:

```text
VALID_HEX_DAG_MUTATION=ACCEPT
```

No hash collision is involved.  The built-in case at line 348 uses `"z" * 64`
and therefore tests only digest syntax; it does not cover this mutation.

Minimal repair: pin the four exact DAG digests obtained from the already frozen
block bodies and require the indexed literal in `validate_block_receipt` at
line 240.  Change the line-348 fixture to a different *valid* 64-hex digest so
the production validator must reject it.

## F714-2 — prepare equality values remain self-consistent but not exact (blocker)

Lines 204--209 enforce four ordered records and digest syntax.  Line 227 checks
only that `equality_receipts_sha256` hashes the received list.  Neither that
validator nor the later exact manifest/projector gates at line 259 compare the
three per-character equality digests with the deterministic values supplied by
the frozen prepare record/lower/lifted bodies.  Thus Task711 §1.8's exact-value
requirement is not closed.

A bounded mutation changed one `lower_sha256` to a different valid digest,
recomputed the list digest normally, and entered the production-called join
validator.  Result:

```text
COORDINATED_EQUALITY_MUTATION=ACCEPT
```

Again there is no collision: the validator simply accepts the new digest and
its new aggregate.  The built-in line-341 fixture changes a character index to
`True`; it does not exercise a coordinated valid-digest mutation.

Minimal repair: pin the four exact
`(record_sha256, lower_sha256, lifted_sha256)` triples derivable from the frozen
prepare body/blob receipts, compare each indexed record to its triple in
`validate_equality_receipts` at lines 204--209, retain the aggregate equality at
line 227, and add this coordinated valid-digest mutation to the live join
fixture.

## F714-3 — the four CLI phases are not mutually exclusive (blocker)

`main` parses all mode flags independently at line 354.  Selftest takes
unconditional precedence at line 355, while prepare and join at lines 357 and
359 do not reject a supplied `--index`.  Therefore extra mode material is
silently ignored.  The bounded command

```text
python -B search/d972_r07_grade2_p1_componentwise_semantic_replay_v2.py --selftest --index 0
```

ran the selftest and returned `MIXED_SELFTEST_INDEX_EXIT=0`.  This contradicts
Task714 item 4 and Task711 §2's four distinct CLI phases.

Minimal repair: before dispatch, require exactly one of `--selftest`,
`--prepare-replay`, `--block-replay`, and `--join-receipts`; require `--index`
exactly for block replay and forbid it for the other three modes.  Add one
bounded mixed-mode rejection.

## Task710 repair regression results

- Safe roots: PASS.  Lines 46--52 use the actual `lstat().st_mode` directory and
  regular-file predicates, reject links/reparse points, and preserve the
  case-fold gate.  `authenticated_prepare` invokes this gate before any sealed
  read at lines 111--113.  Dynamic loading installs the module before execution
  and restores/removes it on failure at lines 34--43.
- Prepare packets: PASS.  The pinned structural parent fixes old ranks
  `(505,503,503,503)`.  Lines 126--157 open four packet streams once; the
  authenticated contiguous spans `44+4*r_chi`, `begin==cursor`, and terminal
  cursor therefore give exactly `[0,2064)`, `[2064,4120)`, `[4120,6176)`, and
  `[6176,8232)`.  Lines 144 and 149 use negative reduction coefficients, and
  line 150 compares packet components in `p=0,1,2,3` order.
- Block replay: PASS.  Lines 163--164 unpack the exact
  `(safe_root,body,body_bytes)` triple, and line 192 reuses `safe_root`.  Lines
  166--178 allocate four transition slots, fill them in `ACTORS=(1,-1,2,-2)`
  order, require completion, and use `deque.popleft()` FIFO.
- Projector and arithmetic: PASS.  Lines 94--101 check every pinned word's full
  `(ID9,a,b)` endpoint and independently compute the four Walsh sums
  `[1,0,0,0]`.  Lines 224--256 require exact plain-integer counts and the exact
  equation `8232+32928+24180=65340`.
- Hot path: PASS within the commissioned boundary.  Packet files are
  authenticated/opened once per prepare phase (lines 126--127), and
  `context_for_state` is constructed once per block before the actor loop at
  line 182.  Each queued parent is densified once at line 173.  No repeated
  full context/basis reconstruction or retained global dense row family was
  found in the v1-to-v2 delta.
- Schemas, ancestry, canonical input, and claim boundary: PASS apart from
  F714-1/F714-2.  Full join uses exact top-level key sets and canonical JSON at
  lines 54--58 and 247--259; producer/source/body/parent/basis, plain integer
  dimensions, false-by-identity flags, telemetry, manifest, and recomputed
  projector are bound.  Successful CLI receipts are emitted as one canonical
  sorted compact JSON line after their phase returns.  No intermediate receipt
  file is written by this producer.  The terminal remains only componentwise P1
  replay and retains `independent_checker=false`, `precision2=false`,
  `A0=false`, `COMMON=false`, `COMPATIBLE_LIFT=false`, `FAKE=false`,
  `IHARA=false`, and `verified=false`.

## Bounded commands and live-fixture result

External-cache `py_compile` passed.  The only built-in execution was the
bounded `--selftest`, which exited 0 with:

```text
status=PASS
fixture_accept=2
rejections=26
live_entry_points=exact_root,prepare_packet_range,block_envelope,actor_row,
                  block_replay_kernel,projector_identity,join_receipt_validator
actual_replay=DEFERRED_TO_GHA
verified=false
```

Inspection confirms these labels correspond to calls into the shared helpers:
the packet range helper at line 299, block envelope at 307, actor-row gate at
310--311, actual insertion/four-actor/FIFO kernel at 328, projector at 329--338,
and the production join validator at 339--348.  They are not counter-only
fixtures.  The two receipt mutations above and the mixed CLI probe are the only
additional tiny adversarial checks; no Task554 artifact, large matrix, GHA,
production action, or git operation was run.

## Release and claim boundary

Task711 v2 is not authorized for GHA until F714-1 through F714-3 are repaired
and the three stated mutations reject through the same live gates.  No broader
optimization, file-safety redesign, mathematical redesign, or production-sized
fixture is requested.

This audit proves no P1 equality, grade-two MEMBER/NONMEMBER result, A0,
COMMON/lift/FAKE/IHARA assertion, order/full-Q0 result, cross-check, or Lean
verification.  The real Task554 replay remains deferred.

```text
REAL_TASK554_REPLAY=DEFERRED_TO_GHA
verified=false
```

The final reply byte count, LF count, final-LF status, and SHA-256 are measured
after sealing and supplied in the task handoff; embedding the digest in this
file would be self-referential.

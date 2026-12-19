# Luna reply 459 — compact K/A5 two-level owner v1

Status: **IMPLEMENTED (bounded gates PASS; production/GHA not run).**

I processed Task459 and the Task459a/v419 addendum together.  There was no
missing actual-arithmetic ABI.  Exactly the four commissioned outputs were
created; no workflow, production artifact, GHA dispatch, git operation, or
unrelated source was changed.

## 1. Physical outputs

```text
search/d972_r07_compact_k_a5_two_level_owner_v1.py
  bytes  = 37897
  sha256 = bb66f16b85c9d8652f32e70a8360c6f085e6b4fb258307ec75020206c8833612

crosscheck/check_d972_r07_compact_k_a5_two_level_owner_v1.py
  bytes  = 37587
  sha256 = 95954bc8c6f2b190d373491d8cf2592dd272c0fcb400774851dcfd09daab8107

search/d972_r07_compact_k_a5_two_level_owner_gha_driver_v1.g
  bytes  = 4932
  sha256 = ce9bab391d52b2614656385447679abecb90979c197140839cfea6cd9f9c3552
```

The driver exact-pins the first two identities above.

## 2. Authenticated owners and actual coordinate choice

The producer reconstructs the compact roster through the pinned Task411
producer and its pinned public inputs.  The independent checker reconstructs
it through the pinned Task411 checker instead.  Both require

```text
compact_relator_count = 44
relators_sha256 = 7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8
```

The production path uses the accepted v17 actual arithmetic owner restored
from `d972_r07_word_independent_successor_kernel_v17.py`: its real
`AuthorityAdapter`, `Runtime`, `BoundaryLedger`, `Oracle`, `WordDAG`, and
`accept_k`.  The checker independently restores v23's `Authority`,
`CheckerArithmetic`, `Boundary`, `Oracle`, and `WordNodeDAG`.  Task456-v5 is
used only for the actual eleven-occurrence A5 ABI (`DirectEngine` in the
producer, `CheckerModel` in the checker), with fail-fast Task193-v5 binding.

Thus production has no synthetic sparse-column coordinate, empty PB ledger,
or unbound target.  A0 occurrence coordinates and A5 image coordinates are
never used as K coordinates.  The tiny synthetic objects under `--fixture`
are isolated mutation/scheduling fixtures only and are unreachable from the
production branch.  No legacy checkpoint transport was repaired or inherited.

## 3. Implemented Task459/v418 K level

- Each of the 44 literal words is evaluated in the actual ten-context,
  seven-block A4 evaluator.
- K rank is decided by the complete typed PB quotient oracle, not by raw
  ambient row rank.
- Every rank-raising K item keeps a literal word through the hash-consed word
  DAG and its exact recurrence/discrepancy ledger.
- Only a retained K pivot enters the four-edge queue
  `x,x^-1,y,y^-1`; the counters enforce exactly `44 + 4t` attempts at full
  exhaustion.
- A dependent event retains the exact public D+K reduction ledger.  The
  producer stores the quotient-boundary pivots/ledgers/cursor/epoch, and the
  checker reconstructs and compares them through its independent oracle.

## 4. Implemented Task459a/v419 A5 schedule

- Every compact seed is sent to A5 before its K quotient query.
- Every spawned literal K conjugate is sent to A5 before its K quotient
  reduction.
- A normalized accepted K word is offered once to A5; word deduplication
  prevents a second physical column insertion while retaining the scheduling
  event.
- K-dependent candidates may still raise A5 rank but never spawn more K
  conjugates.
- The A5 owner retains the full pre-C eleven-occurrence row, closes accepted
  rows under the four marked left actions, and keeps PB slack in the separate
  actual outer-boundary oracle.
- An exact finite target reduction immediately emits the coefficient terms,
  selected PB support, `mu1`, and literal
  `M = sum a_gl ((w u_l)-w)`.  It does not require K exhaustion.
- `NONMEMBER` is emitted only after the 44 seeds, K action frontier, A5 action
  frontier, K quotient boundary, and A5 PB boundary all exhaust.  A7 is not
  started.

## 5. Checkpoint/progress/resource behavior

The single deterministic owner writes a sealed canonical checkpoint after
every compact seed and every completed K/A5 action batch.  It binds all owner
identities, Task193 identity, compact digest, K/A5 bases and ranks, both
frontiers/cursors and boundary ledgers, proof/word ancestry, target remainder,
and a rolling self-seal.  Resume deterministically replays to the stored
cursors and requires byte-level core equality before continuing.

Progress lines expose phase, seed ordinal/44, K rank/frontier, A5
rank/frontier, both boundary cursors, elapsed time, RSS, and checkpoint bytes.
The GHA driver fixes RSS at 5.6 GB (below the 5.7 GB contract), performs one
bounded run, and preserves a resumable checkpoint on resource stop.  RESUME
copies an authenticated `ci/in/` checkpoint to the owner's required versioned
`ci/out/` checkpoint path before replay.  It does not retry or launch other
work.

## 6. Independent checker

The checker never imports the Task459 producer.  It exact-pins its physical
source and independently performs:

- Task411 checker-side reconstruction of the selected 44 words;
- chronological replay of every disclosed K seed/action edge, quotient query,
  accepted word recurrence, dependency ledger, K roster, and typed-boundary
  state;
- for MEMBER, literal validation of every selected compact/K ancestry source,
  reconstruction of its actual A5 column and marked prefix, replay of selected
  PB rows, equality with the Task193 pointed target, and exact `mu1`/`M` pairs;
- for NONMEMBER, exact full K closure, exact v419 source-call schedule, full
  accepted A5 action closure, nonzero target pairing, annihilation of the full
  A5 span, and complete independent A5 PB zero-correlation;
- for UNKNOWN, confirmation that no mathematical claim is carried.

Mutation of a conjugation edge, a PB ledger item, or a cursor is rejected by
the bounded independent fixture.

## 7. Bounded gates

```text
PY_COMPILE_PASS 2
producer --help                         PASS
checker --help                          PASS
R07_COMPACT_K_A5_TWO_LEVEL_OWNER_V1 status=FIXTURE
R07_COMPACT_K_A5_TWO_LEVEL_CHECKER_V1 status=FIXTURE_PASS
R07_COMPACT_K_A5_TWO_LEVEL_OWNER_V1 PIN_CHECK_PASS owners=12
R07_COMPACT_K_A5_TWO_LEVEL_CHECKER_V1 PIN_CHECK_PASS owners=12 producer=1
DRIVER_ASCII_PIN_PASS 4932
```

The GAP `ReadAsFunction` parse-only invocation was attempted through
`gap.ps1`, but this Windows GAP installation aborted before reading the file:

```text
fatal error - couldn't create signal pipe, Win32 error 5
```

This is the known local GAP startup permission failure, not a driver syntax
terminal.  I did not escalate it, run production locally, or substitute a GHA
run.  Static ASCII/readback/exact-pin checks passed.

## 8. Claim boundary

This delivery implements the actual two-level owner and independent checker;
it does not report an A5 MEMBER/NONMEMBER, A6 witness, A7 result, compatible
lift, fake, or Ihara counterexample.  Those remain pending a future authorized
production run and independent receipt replay.


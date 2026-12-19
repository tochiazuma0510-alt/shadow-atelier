# Sol Task718 — Task713 independent P1 checker v1 release audit

## Verdict

```text
VERDICT=FAIL_P1_INDEPENDENT_CHECKER
SAFE_TO_DISPATCH_GHA=no
verified=false
```

The checker is runtime-independent and its componentwise arithmetic design is
the correct v482 design.  Its actual `--check` route nevertheless cannot
complete on the exact inputs: the block-body schema is internally impossible,
and the next block comparison addresses the wrong stored origin.  Four further
finite release-contract failures remain in producer-v4 integration, nested
boolean typing, CLI exclusion, and the claimed live fixtures.  The findings
below are the complete release-blocker list; no general hardening or redesign
is requested.

No real Task554 artifact was opened, no GHA or git operation was performed,
and no implementation file was changed.

## Exact audited receipts

| file | bytes | LF | final LF | SHA-256 |
|---|---:|---:|---|---|
| `sol/sol_task_718_audit_r07_task713_p1_independent_checker.txt` | 3,061 | 51 | yes | `0c07485276e2f693b5836cd022dd381b535ba592de2f3bb7206afc2e6d94dc05` |
| `sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md` | 7,343 | 162 | yes | `f8a8684544bcc125c075b59ff793041906aa9bb53cfff0d223166a4894597a92` |
| `sol/sol_reply_706_audit_r07_v482_componentwise_semantics.md` | 7,563 | 167 | yes | `220c019516da0bd7ee2fe4f6634bf448a581c451fab9c921c6b0b40ebafc13f3` |
| `sol/sol_reply_710_audit_r07_task709_p1_semantic_producer.md` | 13,212 | 259 | yes | `05f1d2f66fc8ad1d96b9ddb5a31f36ed70f0e99efbf3758ae08929862f54509a` |
| `sol/luna_reply_713_r07_p1_componentwise_independent_checker_v1.md` | 4,897 | 122 | yes | `691054255e717bc7046644d704f120042da108c4ce948b79073375a3b725915c` |
| `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py` | 120,896 | 2,502 | yes | `8bdf4b915a7e1db04d2ba25c967d37e383293e70d7112e3f8e8ff195a0352c4f` |

The checker exactly matches the parent-remeasured frozen receipt.

The parent additionally required the release integration to be judged against
the current producer-v4 candidate.  That source is
`search/d972_r07_grade2_p1_componentwise_semantic_replay_v4.py`, 41,259 bytes,
381 LF, final LF yes, SHA-256
`ff50d0ad50e080a15075bb52365987d9e389bf59e5e39666002b710947287a17`.
This records only the interface input supplied for Task718; it is not a
substitute for that producer's own Task721 audit.

## F718-1 — no block body can pass the production parser (blocker)

The exact key set in `validate_block_body` at checker lines 1375--1382 omits
`origin_reductions`.  The function then unconditionally evaluates
`body["origin_reductions"]` at line 1409.  Hence the contract is logically
unsatisfiable:

- an exact Task554 block body contains `origin_reductions` and fails
  `set(body) == required` at line 1382;
- a body without that key could pass the set test but raises `KeyError` at
  line 1409.

This occurs in `authenticate_block` (lines 1491--1498), before any block
semantic replay.  It is a deterministic perfect-input failure, not a malformed
input hardening question.

Minimal repair: add exactly `origin_reductions` to the required block-body key
set.  Preserve all existing cardinality, expression, DAG, basis, and ancestry
checks.

## F718-2 — every packet origin is compared with the final stored origin (blocker)

In the production comparison branch of `replay_block_kernel`, line 1637 uses
`expected_origin_reductions[-1]`; line 1639 then removes the first element.
The last element of every remaining suffix is the same original final record,
so computed origins 0 through 8231 are all compared with stored origin 8231.
The exact blocks have ranks 1,509/1,512/1,512/1,512 and therefore contain many
distinct accepted-pivot expressions; they cannot all equal that final
expression.  After F718-1 is repaired, a perfect block still deterministically
fails here.

Minimal repair: compare origin `packet_count-1` to the same indexed stored
origin (or consume index 0 before advancing), without repeated list slicing;
then require exact exhaustion as already intended.

## F718-3 — the checker is bound to the wrong, non-immutable producer interface (blocker)

Line 102 names the obsolete Task711 v2 source.  `producer_source_digest` at
lines 1702--1708 merely hashes whatever bytes currently occupy that path; it
does not compare with an immutable literal.  The resulting current digest is
v2's
`4f1236d9127f3ce3a92f15e0ec8e594b673ec827201bf80e1a3190f3b6e2404a`.
The production candidate has moved to v4, whose phase receipts carry
`ff50d0ad50e080a15075bb52365987d9e389bf59e5e39666002b710947287a17`.
`validate_peer_common` line 1993 therefore rejects every genuine v4 phase
receipt as `peer_producer_digest`—only after the expensive artifact replay.

There is also an exact receipt-shape mismatch.  Producer v4 emits one prepare
receipt, four block receipts, and a join terminal receipt.  `read_peer_bundle`
at lines 2058--2076 accepts only a separately constructed five-element phase
array or a two-key prepare/blocks object.  It neither accepts a six-receipt v4
chain nor parses/authenticates the v4 join receipt.  Passing the v4 join receipt
directly gives `peer_bundle_shape`; adding it to the array makes its length six
and also fails.  The five raw phase receipts are otherwise type-compatible
with the checker after the source-pin repair, but silently omitting the actual
producer join is not the commissioned production chain.

Minimal repair: version the checker against the exact accepted producer v4,
bind its path and immutable SHA-256 literal, and require the actual canonical
producer envelope containing prepare, ordered blocks 0--3, and the join
receipt.  Validate the join's exact schema/terminal, producer hash, counts and
false claims and its agreement with those five phase receipts.  No additional
alternate envelope forms are required.

## F718-4 — a nested bool mutation passes the peer firewall (blocker)

`validate_projector_receipt` compares the table with `[1,0,0,0]` using Python
equality at lines 1981--1984 but never requires plain integer entries.
`compare_semantic_receipts` again uses ordinary dictionary equality at lines
2085--2087.  Consequently the canonical peer mutation

```text
cv_sum_table = [true,false,false,false]
```

passes both comparisons because Python aliases `True == 1` and `False == 0`.
Leaving `cv_sum_table_sha256` equal to the valid integer-table digest also
passes, because that field is compared with a constant rather than recomputed
from the received typed table.  This requires no hash collision and violates
Task718's strict nested-bool requirement.

Minimal repair: require a four-element list whose entries are `plain_int`, then
require its exact integer value and recompute its canonical digest from that
received list.  Add this exact bool-table mutation to the live peer validator
fixture.

## F718-5 — CLI modes are not mutually exclusive (blocker)

`main` gives `--selftest` unconditional precedence at lines 2457--2472 and
gives compact `--check` precedence over all named-form arguments at lines
2473--2484.  It never rejects mixed forms or otherwise counts the selected
modes.  The bounded command

```text
python -B crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py \
  --selftest --out %TEMP%/task718_should_not_exist.json
```

ran the complete selftest and returned:

```text
MIXED_SELFTEST_OUT_EXIT=0
MIXED_OUTPUT_EXISTS=False
```

Thus an explicitly supplied production output option is silently ignored.
The same control flow ignores named arguments when `--check` is present.

Minimal repair: add one production-called CLI validator requiring exactly one
of selftest, compact check, or the complete named check form, with no fields
from either other form.  Add bounded mixed-mode rejection cases.

## F718-6 — the green selftest skips the failing production branches and
mislabels several rejections (blocker)

The selftest does reach genuine arithmetic helpers, but it cannot support the
release claims made for it:

1. It never calls `validate_block_body`, `authenticate_block`, `replay_block`,
   or `run_actual_check`, so F718-1 is invisible.
2. Its block call at lines 2331--2333 supplies none of
   `expected_origin_reductions`, `expected_nodes`, `expected_transitions`,
   `expected_basis`, or `expected_rank`.  Every production comparison branch
   at lines 1636--1695, including F718-2, is therefore skipped.
3. `wrong_parent_digest` at lines 2390--2392 does not mutate a receipt and call
   `validate_peer_block`; it merely asserts that a known-good digest equals
   zero.  Likewise the advertised lift/fake/Ihara/verified claim cases at
   lines 2399--2406 reject assertions that known-good false fields are true,
   rather than passing a mutated receipt through a production validator.
4. The sign case at lines 2360--2361 is only a generic unequal-byte call.  The
   old fixture uses zero projected grades and never enters `replay_prepare`, so
   it does not exercise either negative old-lift reduction at lines 1783--1802.
5. There is no mixed-CLI or bool projector-table case.

Minimal repair: keep the bounded design, but add a parser fixture reaching the
exact block key gate; use at least two distinct packet origins and the same
expected-value branch used by `replay_block`; exercise a nonzero negative
reduction; and feed actual mutated copies for parent/claims/bool table and CLI
through their production gates.  No real artifact or large matrix fixture is
needed.

## What is sound and complete in the design

Subject to F718-1/F718-2, the production route is semantic rather than a
counter/schema substitute:

- Runtime independence passes.  Lines 11--27 import only Python standard
  library modules and numpy.  There is no import, dynamic execution, or shared
  executable helper from Task709/711, v4, the Task554 structural replay, or
  Task565.  The producer source is only read as bytes at lines 1702--1708.
- Independent quotient, affine/Fox, projector, packed GF(3), actor, closure,
  lift, packet, and FIFO implementations occupy lines 181--1699.  The actual
  route reconstructs each old record and its lower/lift blobs, computes direct
  grade minus the stored old reductions at lines 1781--1814, and independently
  rebuilds each new block at lines 1875--1903.
- The exact authenticated ranges are fixed at line 58 and rebound at lines
  1774--1816 as `[0,2064)`, `[2064,4120)`, `[4120,6176)`, and
  `[6176,8232)`.  Four streams stay in packet order, positions and final EOF
  are checked, and file identity is rechecked after replay.
- Full Q1 endpoints are checked at lines 402--410 and 992--1013; the Walsh
  table is exactly `[1,0,0,0]`.  Actor order is exactly `(1,-1,2,-2)` and both
  old and new closures use `deque.popleft()` FIFO with four complete slots.
- Counts on the real route are tied to completed loops, not only constants:
  176 old seeds, 8,056 old actors, 32,928 direct packet components, and 24,180
  new actors.  Lines 2094--2112 require
  `176+8056+32928+24180=65340`, while completed old/new owners give
  `2014+6045=8059` DAG nodes.
- The five artifact roots use non-following regular-file checks, exact
  case-safe rosters, canonical HEAD/body seals, fixed body/basis ancestry,
  strict expression/DAG parsing, exact blob names/dimensions/SHA/EOF, and
  before/after stable identities (lines 793--971 and 1140--1500).  Independent
  equality/DAG/count/projector values are compared with the peer at lines
  2079--2141, so—apart from F718-4—the producer and artifact repeating a bad
  receipt value is not accepted without the checker's own arithmetic result.
- No resident `8059 x 96776` matrix or cross-block dense family is constructed.
  The largest semantic owners are one old character/lift or one 18,144-wide
  block at a time.  Context construction is outside actor loops; no repeated
  full context/closure build was found in a hot loop.
- Resource guards at lines 154--169 are called throughout the closure, lift,
  packet, authentication and block loops.  `ResourceExhausted` maps only to
  `UNKNOWN_RESOURCE` at lines 2487--2493; the result is written only at lines
  2179--2182 after every phase and peer comparison.  `atomic_write` enforces
  canonical final-LF bytes, no overwrite, fsync/replace/readback, and prints
  the unique success marker only after the replacement.
- The output claim boundary is correct: `independent_checker=true` is metadata,
  while `precision2`, `A0`, `COMMON`, `COMPATIBLE_LIFT`, `FAKE`, `IHARA`, and
  `verified` remain exactly false at lines 2153--2177.  No grade-two or Lean
  claim is made.

## Bounded commands and results

External-cache `py_compile` passed.  The exact bounded selftest exited 0 and
reported:

```text
status=PASS
fixture_accept=6
rejections=27
live_kernels=projector_identity,safe_root,packet_segment,old_closure,
             old_reduction,old_lift_dag,block_fifo,receipt_comparison
actual_five_artifact_check=DEFERRED_TO_GHA
verified=false
```

Its two progress records were `fixture-old current=256 total=1025` and
`fixture-lift current=256 total=504`.  Those live calls establish the limited
positive statements above, but do not cure F718-6.  The only additional
execution was the same bounded selftest with a conflicting `--out` argument to
demonstrate F718-5.  No artifact-scale replay or other computation was run.

## Release and claim boundary

The checker must not be dispatched against the five Task554 roots until
F718-1 through F718-6 and the exact producer-v4 six-receipt integration are
closed by a new frozen audit.  The componentwise design itself does not need
replacement.

```text
ACTUAL_FIVE_ARTIFACT_CHECK=DEFERRED_TO_GHA
INDEPENDENT_P1_RESULT=NOT_RUN
precision2=false
A0=false
COMMON=false
COMPATIBLE_LIFT=false
FAKE=false
IHARA=false
verified=false
```

The final reply byte count, LF count, final-LF status, and SHA-256 are measured
after sealing and supplied in the task handoff; embedding its own digest in
this file would be self-referential.

# Sol(max) Task756: A0 endpoint hotspot v6 hostile audit

## Decision

The monoid-cache idea and the production multiplication direction are correct,
and the production call graph really reduces generic endpoint-signature
evaluations to four actor atoms plus one for each reached seed.  The submitted
v6 is nevertheless not safe to dispatch.  Its candidate schema, marker, and
nested `occurrence` object are incompatible with checker v4; workflow v11 still
pins and invokes v5; its new item logging can emit more than four hundred
thousand unconditional flushed lines; and `extend_signature` does not enforce
its E3/E4 tags.  The bundled recurrence fixture is commutative and therefore
does not kill a reversed-product mutant.

These are finite release blockers.  No real parent, endpoint artifact, rho2,
GHA job, or git operation was used.  This is only a code-release ruling, not an
A0, fake, or Ihara claim.

```text
REAL_PARENT_REPLAY=NOT_RUN
FRESH_RHO2=NOT_PRODUCED
A0/FAKE/IHARA=NOT_DECLARED
verified=false
```

## Audited bytes

Every listed file is LF-only, has zero CR bytes, and ends in LF.

| path | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `sol/sol_task_756_audit_r07_a0_endpoint_hotspot_v6.txt` | 2,325 | 49 | `631e7387bac96ca2bf52a50f6c73010c38081f4a0fca7b54f1a1339b1f2ae849` |
| `sol/luna_task_753_r07_a0_endpoint_hotspot_v6.md` | 3,669 | 58 | `584a5d66f7fcee59b4a56c364459e384870416e04e2c900a1210763893a9eaea` |
| `sol/proof_r07_endpoint_signature_monoid_cache_v495.md` | 3,937 | 112 | `fd3f5cf0195fe0e018aea37dc9db0c240cce6a051ba770af865627a70b5c88a2` |
| `search/d972_r07_a0_fresh_precision2_endpoint_signature_v5.py` | 43,838 | 671 | `2f8cb910c79cb6046c8cd7a83f77e9e883187fe81b43209e3a8d09679a12ad6b` |
| `search/d972_r07_a0_fresh_precision2_endpoint_signature_v6.py` | 52,114 | 859 | `81265a0e198d0228bd10871c92e7f6944b8c4c48f0909d0002df49911e47e734` |
| `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v4.py` | 93,236 | 1,592 | `581f9a5a9aa65ae298bf6d6f785ed1063ddfb0caf8a0c06e15f30ec2e713fd6f` |
| `sol/luna_reply_753_r07_a0_endpoint_hotspot_v6.md` | 3,359 | 84 | `a94683ab90441702aab0b0e1cd5dabfd2feb7148562f444ee3be5648b5bc8cc8` |
| `.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v11.yml` | 11,866 | 182 | `b1b5dce5dbd97364d019420d47e6325073b48c33822360671bfe2f5e174d88e9` |

The quoted historical fact is consistent across Task753 and its reply: run
`33813729918/1`, job `100841127478`, head
`c414c05eec660d9f88306ef4030bab4826dfc698` passed authentication and bounded
fixtures, then the v5 producer was killed by the outer 45-minute timeout after
the zero-word-canary checkpoint.  Only its producer log survived; there was no
rho2 or checkpoint artifact.

## F756-1: algebra, direction, and typing

The v495 equations are implemented correctly for genuine producer-created
signatures:

- `TEN=(0,1,2,3,0,4,5,6,7,8,9)` realizes
  `(q0,q1,q2,q3,q0,q4,q5,...,q9)`, including the repeated `q0` slot.
- `signature` assigns E3 to the first six occurrence slots and E4 to the last
  five.  `identity_signature` returns six packed E3 identities followed by
  five packed E4 identities, after requiring
  `delete(E4.identity)==E3.identity`; it makes no generic empty-word call.
- `ATOM_LETTERS=(-2,-1,1,2)` is exact, and `build_atom_cache` evaluates each
  signed atom directly once.  Negative atoms are not guessed by an inverse
  shortcut, so both inverse actors use the evaluator's actual convention.
- At a trie edge `p -> pa`, `extend_signature` unpacks the parent on the left,
  the cached atom on the right, and calls `quotient.mul(left,right)`.  This is
  exactly v495's `S(pa)=S(p) odot S(a)` right recurrence.

I tested direction with noncommuting permutations, not the producer's
commutative fixture.  In E3 take `a=(1,0,2)` and `b=(0,2,1)` under the source
convention `mul(left,right)[i]=right[left[i]]`.  Then

```text
mul(a,b) = (2,0,1)
mul(b,a) = (1,2,0)
```

and analogously in E4, fixing point 3, the two results are `(2,0,1,3)` and
`(1,2,0,3)`.  The live v6 function returned the first result in every E3/E4
slot; a reversed-product mutant returned the second and did not match.  Thus
the implementation direction is right.

There is, however, a typed-contract defect at v6 lines 452--55.  The loop binds
`(kind,left_raw),(_kind,right_raw)` but never tests either tag; it selects the
quotient solely from the index and emits the parent's unchecked `kind`.  An
exact mutation changing an atom's slot-0 label from `E3` to `E4` while keeping
the valid three-point bytes was accepted.  Changing the parent's slot-0 label
the same way was also accepted and emitted an `E4` tag in an E3 position.
Production's internally built cache currently has correct tags, so this does
not reverse the proved recurrence, but it fails the explicit typed signature
gate and the requested hostile mutation test.

## F756-2: production endpoint call count

The AST/call-path closure gives an exact symbolic count.  In production:

1. `build_endpoint_minimal` constructs the producer and calls
   `identity_signature`; neither function calls `coordinates`.
2. `evaluate` calls `build_atom_cache` once.  Its fixed four-iteration loop is
   the only production caller of `signature`, and `signature` contains the one
   `model.coordinates(path)` call.  This contributes exactly four calls, in
   order `(-2),(-1),(1),(2)`.
3. Trie construction calls only `extend_signature`.  That function performs
   unpack, componentwise multiplication, and packing, with no `signature` or
   `coordinates` call.  The v5 full-prefix comparison was removed.
4. The reached-seed loop has the only other syntactic `coordinates` call and
   executes it once for each member of `raw_seed_gate(raw_terms)`.  This is a
   set of seed numbers in `1..44`, so its size `R` is at most 44.

Therefore the exact production count of generic endpoint-signature evaluations
is `4+R`, `0 <= R <= 44`: zero for the empty word, four for actor atoms, zero
for full-prefix comparisons, and exactly one per reached seed.  The separate
required `direct_column` calls are not signature replays.  The fixture's one
direct empty-word comparison is under `--selftest` only and is not reachable
from production `evaluate`.

## F756-3: checker-v4 contract incompatibility

The current v6 candidate cannot possibly pass checker v4.  The first mismatch
already occurs in `manifest_header_gate`:

| field | producer v6 emits | checker v4 requires |
|---|---|---|
| `schema` | `d972.r07.a0.fresh-precision2-endpoint-signature.v6` | `d972.r07.a0.fresh-precision2-endpoint-signature.v4` |
| `marker` | `R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V6_CANDIDATE` | `R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V4_CANDIDATE` |

A direct bounded call accepted the v4 pair and rejected the v6 pair with
`consumer_manifest`.  Even changing only those two literals would not suffice:
checker v4 line 567 requires exact equality of the nested occurrence object.
The key difference is:

```text
checker-v4-only:
  all_seven_canary

producer-v6-only:
  identity_signature_canary
  empty_endpoint_generic_evaluations
  actor_atom_generic_evaluations
  full_prefix_generic_comparisons
  atom_cache_letters
```

The other seven occurrence keys are common.  Because the checker compares the
whole dictionary, these extra/missing keys are a second deterministic rejection
after the header is repaired.

No new checker is warranted.  This is a runtime refactor with unchanged
mathematical payload semantics.  The old `all_seven_canary=true` remains an
honest semantic statement: v6 constructs the same all-seven empty identity
from authenticated quotient identities and deletion, and checker v4
independently evaluates `direct_signature(())`, rebuilds every prefix, and
compares the exact path-signature bytes.  The new call counters are profiling
facts, not rho2 payload semantics; they belong in selftest/log/reply evidence.
The smallest honest repair is to preserve the exact v4 candidate contract.

There is a separate dispatch mismatch.  Workflow v11 pins the v5 digest at
lines 31 and 62--63, compiles/tests v5 at lines 89--90, and invokes v5 at line
156.  Thus dispatching v11 as written would not exercise v6 at all and would
retry the implementation that timed out.  It does retain checker v4 at lines
160--64, but that does not make the uninvoked v6 releasable.

## F756-4: progress-log bound

The per-item start/completion logging is a release blocker.  `endpoint_checkpoint`
calls `meter.check` and then unconditionally executes its own `print(...,
flush=True)`.  The direct-column loop invokes it twice for every canonical term
and the aggregation loop twice for every signature bucket.

The literal-leaf cap is 100,000 and the authenticated prior has 2,622 terms.
Consequently

```text
L = len(complete) <= 102,622
G = len(buckets) <= L
unconditional direct/aggregation lines = 2L + 2G <= 410,488
```

This excludes the bounded atom/seed/build lines and the meter's own messages.
Hundreds of thousands of flushed pipe writes can dominate the intended
calculation and enlarge `producer.log` substantially.

The minimal logging rule needs no new timer.  The pinned v12f `Meter.check`
already emits progress at most once per 60 seconds.  For each of the two large
phases, emit one explicit phase-start line and one phase-complete line; inside
the loop call `meter.check` once after each completed item with a phase string
containing `done/total`, but do not call the unconditionally printing
`endpoint_checkpoint`.  Retain the per-item `guard` check.  This gives
time-throttled progress plus two boundary lines instead of `2L+2G` flushed
lines.  Atom and reached-seed item logs are bounded by 8 and 88 lines and need
not be generalized away for this repair.

## F756-5: mathematical noninterference

The complete v5-to-v6 source diff changes the module description, candidate
marker/schema, the identity construction, atom cache and trie recurrence,
progress calls, occurrence metadata, and bounded fixtures.  It does not change
the authenticated Task554/Task595/Task601 inputs, paper/source pins, word file,
or candidate coefficients.

The production universe and arithmetic remain:

- `raw_terms = roots['C_<1'].terms + replaced`, with the reached-seed set taken
  before cancellation;
- the same `terms` free reduction, mod-3 combination, ordering, and zero
  deletion;
- the same set of paths and, by the proved recurrence, the same signature at
  every trie node;
- one unchanged `direct_column(path, relator[seed-1])` call per complete term;
- the same `(seed,signature)` bucket key, mod-3 coefficient merging, and zero
  deletion;
- the same cache of all 44 precision-two seed rows and the same
  `act_precision2`/`aggregate_precision2` accumulation;
- the same lower width 32,260 and mandatory lower-zero gate, top width 48,384,
  packed rho2 width 12,096, pack/unpack roundtrip, and output receipts.

All mathematical terminal boundaries are unchanged: direct occurrence replay
is false, next residual is null, grade-2 MEMBER/NONMEMBER, A0, order/full-Q0,
COMMON, cofinal lift, FAKE, IHARA, cross-checked, and verified flags remain
false.  The bad versioned metadata and logging do not enlarge the candidate
universe, but they do prevent a valid release.

## F756-6: bounded probes and mutation results

Only source compilation, the two bounded selftests, AST inspection, and tiny
in-memory mutations were run.  Compilation used Python's `compile` builtin so
that no bytecode file was written.

```text
v6 producer compile: exit 0
checker-v4 compile:  exit 0

v6 --selftest:       exit 0, fixture=PASS
  actor_atom_generic_evaluations=4
  empty_endpoint_generic_evaluations=0
  full_prefix_generic_comparisons=0
  recurrence_cases=5

checker-v4 --selftest: exit 0, fixture=PASS, mutation_count=44
```

The independent noncommutative/type/schema probe returned:

```json
{"current_matches_right_recurrence":true,"missing_atom":"REJECTED:endpoint_atom_missing","mutated_atom_type":"ACCEPTED","mutated_parent_type":"ACCEPTED:E4","noncommuting":true,"reversed_mutant_matches":false}
```

and the checker header probe returned:

```text
v4 header: ACCEPTED
v6 header: REJECTED:consumer_manifest
occurrence key sets equal: false
```

The live function therefore has the correct side and rejects a missing atom,
but lacks tag rejection.  The bundled v6 direction fixture is insufficient:
all E3 generators are the same 3-cycle, all E4 context generators are the same
4-cycle, and the separate `mul` fixture is vector addition.  Every one of those
tests is commutative, so replacing `mul(left,right)` by `mul(right,left)` would
survive the bundled tests even though the independent noncommutative probe
catches it.

## F756-7: complete finite blocker list and minimal repair

1. **Candidate/checker contract mismatch.**  Create a versioned successor
   producer whose emitted schema and marker are exactly the v4 candidate
   literals and whose `occurrence` dictionary is exactly checker v4's eight-key
   object, including `all_seven_canary=true`.  Keep optimization counters only
   in bounded/selftest evidence.  Do not create a new checker.
2. **Workflow does not run the repaired producer.**  After freezing that
   successor, create the next versioned workflow which authenticates its exact
   bytes/SHA, compiles/tests it, and invokes it in production.  Retain the
   unchanged checker-v4 source/hash and v4 checker terminal.  Current v11 must
   not be dispatched as the v6 repair.
3. **Unbounded item logging.**  Replace the two per-item start/completion
   `endpoint_checkpoint` pairs by one start and one completion for each phase,
   with one per-completed-item `meter.check(done/total)` relying on its existing
   60-second throttle.  Keep the resource guard.
4. **Typed guard and mutation coverage.**  Before unpacking slot `index`, require
   both tags to equal `E3` for `index<6` and `E4` otherwise.  Add exact rejection
   fixtures for a missing/`None` atom, a mislabeled parent slot, and a mislabeled
   atom slot.  Replace the cyclic direction fixture with noncommuting E3 and E4
   images and require a deliberately reversed recurrence to disagree while the
   live right recurrence agrees, including signed atom cases.

After these four local repairs, bounded compile/selftests and a fresh audit are
required before any actual GHA dispatch.  No other mathematical or checker
change is requested.

VERDICT=FAIL_WITH_FINITE_BLOCKERS
SAFE_TO_DISPATCH_GHA=no

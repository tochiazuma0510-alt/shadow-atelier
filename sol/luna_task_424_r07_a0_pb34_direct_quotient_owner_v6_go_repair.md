# Luna task 424 — v6 production owner, one bounded GO repair

## Role and terminal objective

You are Luna, the implementation owner. Task423/v5 is **NO-GO** and must not
be dispatched. Produce one fresh v6 owner which executes the already frozen
v405/v406 A0 selector on GHA and reports real occurrence/physical ranks and
pivot nonzeros. This is a bounded repair of four confirmed blockers, not a new
architecture, profiling project, generic certificate system, or mathematical
redesign.

Read task423, its reply, v3, v4, v5, and the Sol audit quoted below. Preserve
the paper mathematics. In particular, never construct or retain the eliminated
PB3 boundary closure, the five eliminated PB4 central closures, or any legacy
translated-boundary echelon.

Allowed new outputs only:

1. `search/d972_r07_a0_pb34_direct_quotient_owner_v6.py`;
2. `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v6.py`;
3. `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v6.g`;
4. `sol/luna_reply_424_r07_a0_pb34_direct_quotient_owner_v6_go_repair.md`.

Do not modify workflows, old files, proofs, v220, checkpoints, or artifacts.
Do not commit, push, dispatch, or run production locally. Run only compile,
help, checker self-test, and seconds-scale bounded fixtures.

## Frozen NO-GO findings to repair

1. v5 `QuotientV5.transform` calls buggy v4 `transform` first. v4's
   `for ... else` has already discarded every coordinate except the last and
   raises on an empty row. A post-processing tau fixer cannot recover them.
2. v5 positive code calls undefined helpers in the `v4` namespace and can
   never emit `COMMON_CANDIDATE`.
3. v5 throttles checkpoint writes only when inherited v3 happens to call
   `save`; the occurrence loop never calls it after a completed parent. There
   is therefore no 300-second continuation during the main closure, and the
   RSS guard is missing after completed units and before serialization.
4. The v5 driver uses one path as both input and output checkpoint, replacing
   the input. The artifact lacks an authenticated input/output seal chain.
5. v5 artifact `durable_state` is populated from a sparse terminal return and
   substitutes false `unknown/0` values instead of the actual last durable
   checkpoint state.

These five items are the entire repair scope. Do not reopen passed portions:
`(ordinal,block)` grouping, central quotient formulas, the exact `[5:11]`
action roster, candidate non-promotion, compact source ancestry, and removal
of original-row duplication.

## A. Dependency and quotient implementation

The v6 producer must be dispatch-self-contained over the already frozen v3
dependencies. It may pin/load v3, but it must **not import or call v4/v5's
`Quotient.transform` or `Quotient.contract` wrappers**. Do not make known-bad
v4/v5 a runtime dependency merely to patch around them.

Implement the corrected PB3/PB4 quotient class in v6. It may subclass the
frozen v3 base for the underlying closed-form quotient, while overriding the
v4-required `h0`, `transform`, `contract`, and action-roster method. Required
gates:

- `transform({}) == {}`;
- a row containing at least two ordinary coordinates and a legacy raw tau key
  retains every nonzero coordinate;
- raw tau is recognized by its actual suffix and converted to the parseable
  canonical qkey in both `transform` and `contract`;
- PB3 transversal exponent uses the corrected sign and both H1/H2 blocks stay
  distinct;
- no method reaches the buggy v4 wrapper.

Retain v5's correct actor rule: group all entries by `(ordinal, block)`, compute
the occurrence-specific actor once per ordinal/letter, lift NEW coordinates,
call `contract(block, entries)` once per group, and restore the ordinal tag.
Copy the two normalized exponent coordinates unchanged. Never reinterpret a
NEW-coordinate section as an OLD-coordinate row.

## B. Own the short production loop

Do not monkey-patch and call inherited `v3.run`, because its save/guard call
sites are the confirmed continuation bug. Copy only the compact bootstrap and
two-echelon loop needed by v6 and own its state explicitly.

The live state is exactly:

- occurrence rows/order/expressions/compact sources;
- physical rows/order/expressions/compact sources;
- seed cursor, completed-parent/actor cursor, queue/frontier;
- six-action phase/cursor;
- checkpoint sequence and elapsed telemetry.

It must contain **zero** old boundary rows and no `_original_row` or duplicate
`physical_originals` map. Reconstruct a selected physical source only from its
authenticated occurrence pivot; reconstruct a selected action source only
from `[5:11]`, family index, and translation blob.

Use an explicit `save(phase, reason, force=False)` owned by v6. Atomically save:

1. after seed completion and every phase boundary;
2. at every controlled resource stop;
3. after a completed four-letter parent when state changed and at least 300
   seconds elapsed since the last durable save;
4. after a completed six-action batch under the same 300-second rule.

Never save in the middle of a four-letter parent. Check time and RSS before and
after every seed, completed parent, and action batch, and immediately before a
periodic serialization. Production RSS cap is `4_800_000_000` bytes. At the
cap, save and return `UNKNOWN_RESOURCE`; if a restored quotient state is
already at/above the cap, return `MEMORY_STATE_LIMIT` without blind work.
There is one owner process only and no Python fan-out.

Print preflight and post-bootstrap immediately. Print progress at least every
60 seconds or 32 new occurrence pivots, including:

```text
phase seed_cursor actor_cursor occurrence_rank physical_rank frontier
occurrence_pivot_nnz physical_pivot_nnz owner_rss_bytes elapsed_seconds
checkpoint_seq
```

Keep in-place sparse axpy. Do not copy a full pivot row on insertion and do not
compile/load the old 68 KB owner twice.

## C. Exact checkpoint/resume and telemetry

Give v6 a fresh binding salt over its schema and all pinned mathematical
inputs. Reject v3/v4/v5 checkpoints. The sealed checkpoint must validate:

- whole-file byte count and SHA-256 (streamed);
- inner compressed-payload byte count and SHA-256;
- schema/binding, phase, nonnegative and bounded cursors;
- normalized pivots, queue references, expression indices, and source types;
- absence of boundary-family sources, `_original_row`, originals maps, or any
  legacy boundary state.

The output artifact must obtain `durable_state` from the actual state last
successfully sealed in this run (or the authenticated restored state if no new
save occurred), never from terminal defaults. Report both echelon ranks and
both pivot-nnz totals separately, frontier, cursors, phase, checkpoint seq,
RSS, elapsed time, and the two boundary-free invariants.

The driver must preserve an input checkpoint under a distinct immutable input
path and write the new checkpoint to a fresh output path. Record, and let the
checker compare, whole-file bytes/SHA for both input and output. An initial
fresh run has no input checkpoint. The driver must never silently reuse the
same pathname for input and output.

## D. Positive path and checker boundary

Qualify all word/row helpers from the namespace in which they actually exist;
there may be no undefined `v4.*` helper. Remove v5's duplicate fresh transform
call. Preserve the strict internal gates:

- exact exponent pair `(0,0)`;
- all joint identities;
- fresh eleven-occurrence correction replay;
- fresh selected `[5:11]` action replay;
- `target + correction_sum + action_sum = 0`.

Even on success emit only `COMMON_CANDIDATE`, with every public promotion flag
(`common_word`, `A0_membership`, `fake`, `Ihara_witness`,
`compatible_lift`, `verified`) false. Preserve the literal word and full
compact ancestry for the later word-specific independent replay.

The v6 checker is the same bounded fail-closed discovery-envelope checker as
task423, plus the exact input/output checkpoint seals and durable-state
agreement. It must reject `COMMON_WORD`. On `UNKNOWN_RESOURCE` it must require
the authenticated output checkpoint. On `COMMON_CANDIDATE` it checks the
candidate envelope only and prints `CANDIDATE_ENVELOPE_PASS`, never
cross-checked or verified.

## E. Fixtures which must execute real paths

Constant booleans are not tests. The bounded fixtures must actually execute:

1. corrected empty and multi-coordinate/tau transform, in a way that would
   fail if v4's wrapper were called;
2. a mixed two-ordinal/two-block actor and one contraction per group;
3. in-place echelon insertion with no original duplicate;
4. one completed parent with a forced periodic-save clock, proving the
   checkpoint call site exists;
5. a split seed/parent resume whose rows, ranks, remainder, expressions and
   source coefficients equal uninterrupted execution;
6. distinct input/output checkpoint seals and rejection of input overwrite;
7. a bounded positive helper path or direct helper-resolution gate proving
   every helper used by the positive terminal is callable;
8. fresh-object mutation rejection for coefficient, translation, exponent,
   survivor row, seal, binding, and forbidden boundary/original source.

The checker self-test must rebuild a fresh valid object before each mutation.

## F. Reply and GO evidence

Report exact local bounded commands and output, file byte counts/SHA-256,
dependency pins, and a line-by-line answer to the five frozen NO-GO findings.
End with either `V6_LOCAL_GO_FOR_PARENT_DISPATCH` or a precise `NO-GO`.
Do not claim A0 progress from fixtures.


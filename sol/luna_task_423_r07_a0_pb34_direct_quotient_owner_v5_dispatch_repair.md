# Luna task 423 - one-pass v5 dispatch repair for the boundary-free A0 quotient

## Verdict and scope

You are Luna, the implementation owner.  Task422 v4 is **NO-GO** and must not
be dispatched.  Keep the frozen v405/v406 PB3+PB4 direct-quotient mathematics:
the new owner must never construct or retain the eliminated translated
boundary closures.  This task is the last bounded dispatch repair, not a new
architecture, profiling framework, or generic certificate project.

Allowed new outputs only:

1. `search/d972_r07_a0_pb34_direct_quotient_owner_v5.py`;
2. `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v5.py`;
3. `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v5.g`;
4. `sol/luna_reply_423_r07_a0_pb34_direct_quotient_owner_v5_dispatch_repair.md`.

Read task422, its reply, v4, v3, v405 and v406.  Do not modify old files,
proofs, workflows, v220, or checkpoints.  Do not run production locally,
commit, push, or dispatch.  Run only `py_compile`, help and seconds-scale
fixtures.

## A. Repair only the confirmed producer blockers

1. Fix `Quotient.transform`.  The ordinary-coordinate `else` must belong to
   the `if`, not the `for`.  Convert the exact legacy key
   `b"Q" + bytes((block,)) + b"tau"` by testing its actual suffix
   (`k[2:] == b"tau"`), in both `transform` and `contract`.  An empty row must
   return `{}`; a row with several ordinary coordinates and tau must retain
   every nonzero coordinate.

2. A normal occurrence row is an eleven-tag direct sum.  Replace v4's
   single-ordinal assertion by grouping entries by `(ordinal, block)`.
   Evaluate

   ```text
   P_o s_o(letter) P_o^-1
   ```

   once per ordinal, lift all coordinates of that ordinal/block through the
   new-coordinate section, call `contract(block, entries)` exactly once per
   group, and restore the same ordinal tag.  Copy the two `N` coordinates
   unchanged.  Never feed the new-coordinate section through the old
   `transform`.

3. Remove free globals from the positive path.  Qualify or explicitly pass
   `six_action_words` and `row_add`.  Reconstruct each selected physical
   original from its authenticated source:

   - `PHYSICAL`: fresh aggregation of `occ.rows[occurrence_pivot]`;
   - `action`: the pinned `[5:11]` relation and canonical translation blob.

   Do **not** retain `_original_row` inside every echelon source and do not
   checkpoint a duplicate originals map.  The source metadata above is the
   canonical replay.  Serialize only the permitted action fields
   `family_index`, `translation_blob`, `coefficient`, and an encoded replay
   row; no bytes-key dictionary may enter JSON.

4. Preserve the v403 internal strict gates: exact exponent pair, all joint
   identities, fresh eleven-occurrence correction row, fresh selected action
   rows, and

   ```text
   target + correction_sum + action_sum = 0.
   ```

   For this discovery dispatch, even a producer-positive terminal is emitted
   as `COMMON_CANDIDATE`, with every public promotion flag (`common_word`,
   `A0_membership`, `fake`, `Ihara_witness`, `compatible_lift`, `verified`)
   false.  Preserve the literal word and complete ancestry for the later
   word-specific independent replay.  Do not front-load a generic full
   positive checker into this task.

## B. Make resource continuation exact and cheap

1. Give v5 a binding salt containing the v5 schema and the pinned source/map
   identities.  A v3/v4 checkpoint must fail the v5 binding gate.
2. Stream checkpoint hashing.  In the artifact record and checker, use the
   same identity: byte count and SHA-256 of the **whole sealed checkpoint**.
   Separately verify the header's compressed-payload count and SHA.  Never use
   `read_bytes()` on the checkpoint.
3. Validate phase, nonnegative cursors, queue references, normalized pivots,
   and every echelon expression index against its source count on restore.
4. Checkpointing is a load-bearing continuation contract, not merely a
   resource-terminal receipt.  Atomically save at every phase boundary and
   controlled resource stop, and also after a completed parent/batch whenever
   at least 300 seconds have elapsed since the last durable save and the state
   has changed.  Thus a controlled stop or process failure followed by the
   workflow's `always()` artifact upload loses at most one coarse interval,
   not the whole run.  A total hosted-runner loss can only fall back to the
   preceding run's archived checkpoint and must not be claimed otherwise.
   Never checkpoint in the middle of a four-letter parent;
   either finish it before saving or persist an explicit next-letter cursor.
   A `six_action_rank_rise` must not save more often than this coarse interval;
   do not write a full checkpoint for every rank batch.
5. Print preflight and post-bootstrap immediately, then progress at least
   every 60 seconds or every 32 new occurrence pivots.  Actor values are
   cached once per ordinal/letter call.  Keep the in-place sparse axpy; no
   per-pivot full-row copies and no duplicate load of the old 68 KB owner.
6. Every artifact, including `UNKNOWN_RESOURCE`, must report the exact durable
   phase, seed/parent/action cursors, occurrence and physical ranks, frontier
   length, checkpoint sequence number, checkpoint byte count and whole-file
   SHA-256.  A resumed run must print the restored values before doing new
   work.  Split-run fixtures must demonstrate that an interrupted run and an
   uninterrupted run end with identical bases, remainder and source
   coefficients.
7. Production uses a Python RSS soft cap of **4,800,000,000 bytes**, not the
   former 5.7 GB edge.  Check it before and after every seed, completed
   four-letter parent, and six-action batch, and before starting a periodic
   checkpoint.  On reaching the cap, atomically save and return
   `UNKNOWN_RESOURCE`; never continue into the host OOM boundary.  No helper
   process or local/GHA Python fan-out may duplicate the owner state.
8. Add an explicit invariant and artifact telemetry

   ```text
   eliminated_boundary_rows = 0
   old_boundary_closure_present = false
   ```

   and reject any checkpoint/source whose family is an old translated
   `boundary`.  Resume restores only the two **quotient** echelons, their
   compact source metadata and the frontier/cursors.  Report each quotient
   rank and total pivot nonzeros before and after resume.  Do not claim that
   checkpointing solves monotone RAM growth: if a run stops at the RSS cap and
   the restored quotient state itself is already near that cap, label it
   `MEMORY_STATE_LIMIT` and do not recommend blind repeated resume.

## C. Bounded checker and fixtures

The v5 checker is deliberately a fail-closed discovery-envelope checker, not
a claimed independent positive proof.

- On `UNKNOWN_RESOURCE`, verify the whole checkpoint bytes/SHA against the
  artifact, verify its inner seal and require every promotion flag false.
- On every terminal, require `eliminated_boundary_rows == 0` and
  `old_boundary_closure_present == false`.
- On `UNKNOWN`, require every promotion flag false.
- On `COMMON_CANDIDATE`, require every promotion flag false, require a literal
  integer word with exact exponent pair `(0,0)`, structurally valid correction
  atoms and sanitized action ancestry, and replay the emitted sparse equation
  `target + correction + action = 0`.  Label the result explicitly
  `CANDIDATE_ENVELOPE_PASS`, never cross-checked or verified.
- Reject `COMMON_WORD` in this version.

Fixtures must execute the repaired helper paths, not constant booleans:

1. multi-coordinate transform including parseable tau and an empty row;
2. one actor input containing at least two occurrence ordinals and two PB3
   blocks, showing no tag is dropped or mixed;
3. an in-place echelon insertion with no stored original-row duplicate;
4. a sealed toy checkpoint, mutation rejection, and split seed/actor resume
   agreeing with uninterrupted rank/remainder/source coefficients;
5. candidate envelope with a selected action whose JSON serialization and
   sparse final-zero replay pass; mutations of coefficient, translation,
   exponent and survivor row fail.

## D. Driver

Pin producer and checker byte counts and SHA-256.  Use unique v5 artifact,
checkpoint and log names.  Resume an existing authenticated v5 checkpoint,
stream logs, invoke the checker, and accept only its explicit terminal marker.
Require a matching checkpoint for every `UNKNOWN_RESOURCE`.  A
`COMMON_CANDIDATE` is preserved as a candidate artifact and is not promoted.
The driver must never delete or silently replace an input checkpoint.  Write
the next checkpoint under the output path and identify both the input and
output seals in the artifact so the parent can archive the newest state and
bind it into the next GHA run.
The production command must explicitly pass `--rss-bytes 4800000000`.

Report exact commands, outputs, byte counts and SHA-256 values.  The required
end state is a dispatchable quotient discovery owner; no heavy local result
is requested.

`TASK423_R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V5_DISPATCH_REPAIR`

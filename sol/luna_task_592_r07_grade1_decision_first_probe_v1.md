# Luna Task592: bounded grade-one decision-first recovery probe v1

## Role and allowed writes

You are Luna.  Implement only the following versioned files and your reply:

1. `search/d972_r07_a0_first_rung_grade1_decision_probe_v1.py`
2. `search/check_d972_r07_a0_first_rung_grade1_decision_probe_v1.py`
3. `sol/luna_reply_592_r07_grade1_decision_first_probe_v1.md`

Do not edit v3/v4, their certificates, workflows, v220, or any other file.
Do not run the real 8,059-row calculation locally.

## Fixed source and purpose

Read v463 and the frozen v3 producer.  Reuse/import v3's exact constants,
input authentication, sealed-state readers, aggregation maps and measured
vectorized `PackedEchelon` implementation.  Do **not** import v4's bytewise
cursor reducer.  The probe consumes the already sealed v3 prepare and four
block states and decides only

`residual in span(physical grade rows)`.

It must not construct a separating dual, serialize ancestry DAGs or a
transition presentation, call `LiteralExpander`, replay degree two, or build
a final Task554 certificate.

## Required real algorithm

1. Authenticate the v3 prepare and all four exhausted v3 blocks exactly as
   the v3 merge does.
2. Reproduce the v3 lower-first route in the identical order: 2,014 old
   logical rows, then the four block bases of ranks
   `1509,1512,1512,1512`, total logical cursor 8,059.  Old rows whose lower
   remainder is nonzero stay in the lower owner with the synchronized grade
   companion; only lower-dependent old rows enter the grade owner.
3. Retain no `physical_roster`, lower/grade DAG node, origin reduction tree,
   or transition presentation.  Keep only the two live packed owners, lower
   grade companions, the grade leads, and the target reduction coefficients.
4. Print and flush structured progress at each 256 logical positions and the
   exact markers `LAST_LOGICAL_ROW_BEGIN`, `LAST_LOGICAL_ROW_END`,
   `TARGET_REDUCTION_BEGIN`, `TARGET_REDUCTION_END`, and
   `DECISION_SEAL_DONE`.
5. Immediately after target reduction atomically write a compact sealed
   decision body plus packed grade-basis blob.  Bind the prepare digest, four
   block digests, producer digest, logical cursor 8,059, lower/grade offer
   counts, lower and grade ranks, pivot leads, basis receipt, residual
   receipt/digest, packed remainder receipt/digest/support, and ordered member
   coefficients iff the remainder is zero.  Terminal must be exactly
   `GRADE1_DECISION_MEMBER` or `GRADE1_DECISION_NONMEMBER`.
6. Enforce explicit wall/RSS caps during row routing and target reduction.
   A cap or malformed input is `UNKNOWN_RESOURCE`/`UNKNOWN_INPUT`, never a
   mathematical terminal.  The real CLI accepts only an external state
   directory and never writes a repository certificate.

The compact state may use v3 canonical JSON and blob helpers, but give it a
new schema/stem so it cannot be confused with a full merge terminal.

## Bounded checker requirements

Write an independently structured small fixture checker which covers:

- lower-independent versus lower-dependent routing;
- all four block segments and exact cursor accounting;
- MEMBER and NONMEMBER targets;
- target coefficient replay for MEMBER;
- one-byte mutation rejection for body, basis and remainder;
- truncated/missing input rejection;
- absence of ancestry/transition/dual/final-certificate fields;
- all five progress/terminal markers on the fixture path.

The checker may import constants/encoding only for its fixture, but its dense
reference elimination must not call the production packed owner's reduction
method.  Run only `py_compile`, the producer fixture and checker fixture.
Report exact commands, hashes, byte counts and an honest READY/NOT_READY
verdict.  Do not make a wall-time claim from the fixture.


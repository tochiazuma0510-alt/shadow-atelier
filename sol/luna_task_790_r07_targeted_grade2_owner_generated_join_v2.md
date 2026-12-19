# Luna Task790: repair the targeted grade-two join as an owner-generated construction v2

Reply only to `sol/luna_reply_790_r07_targeted_grade2_owner_generated_join_v2.md`.
Create or edit only the three files named in Section 7.  Do not run production,
GHA, git, or a large local computation.  Read every numbered section, first to
last.

## 1. Superseding ruling

Task787 stopped at
`NOT_READY:join_key.selected_physical_to_p1_instruction`.  That stop is not a
real datum boundary.  It contradicts the accepted implementation contract in
`sol/sol_reply_647_r07_task640_to_v474_grade2_launch_contract.md`, whose verdict
is `READY_FOR_LUNA_CONTRACT` and which says explicitly that there is no missing
mathematical datum.

The v2 owner must not ask the caller for an inverse map from an arbitrary
physical row to one P1 instruction.  It generates every admissible physical
row forward from its typed source descriptor and emits the ancestry itself:

- a connection row is indexed by the dependent offer `i=0..8058`, starting
  from P1 instruction node `i` and its exact lower reduction recursion;
- an orbit row is indexed by `(character a, defect origin o, actor word w)`,
  starting from the exact Task554 seed/transition expression and the P1 nodes
  referenced by that expression;
- normalization in the physical echelon wraps the raw descriptor with the
  ordered prior reductions, actual lead, and scale.  It never erases or tries
  to infer the raw source descriptor from the normalized physical vector.

Delete the invented launch `join_key` requirement and its fixtures.  A missing
actual rho2 or parent artifact may still produce the exact appropriate
`NOT_READY`, but no result-independent source map may be demanded from the
caller.

## 2. Sources to read completely

Read completely, in this order:

1. `sol/sol_reply_647_r07_task640_to_v474_grade2_launch_contract.md`;
2. `sol/proof_r07_rho2_cegar_dual_decision_repair_v474.md`;
3. `sol/sol_reply_626_reaudit_r07_rho2_targeted_dual_v474.md`;
4. `sol/proof_r07_first_rung_witness_presentation_dovetail_v479.md`;
5. Task787's task, reply, producer, and checker;
6. `search/d972_r07_grade2_forward_adjoint_maps_v2.py`,
   `search/check_d972_r07_grade2_forward_adjoint_maps_v2.py`, and
   `sol/sol_reply_731_audit_r07_grade2_maps_v2.md`;
7. `search/d972_r07_a0_first_rung_grade1_v4.py` and
   `crosscheck/check_d972_r07_a0_first_rung_grade1_full_routing_v2.py`;
8. the current canonical P1 v7 producer and its v4 workflow;
9. the current fresh-rho2 producer v8 and checker v6.

Task647 is the authority for construction and traversal order.  Task565 is
translation material only.  The accepted maps-v2 audit allows its sparse
forward/adjoint construction to be translated or authenticated; it does not
turn an unrun artifact into an accepted parent.

## 3. Exact three-parent boundary

The production launch has three logically separate input families:

1. the future externally accepted fresh-rho2 payload/checker;
2. the canonical P1 cache/instruction payload;
3. the exact immutable Task554 prepare plus four block states from run
   `33677346616/1`, with the five artifact/state pins listed in Task647.

The P1 artifact may provide a convenient authenticated assembled cache, but
the producer and independent checker must use the raw Task554 states to
reconstruct or replay every source reduction and typed origin needed for the
connection and orbit descriptors.  Extend the canonical launch schema to name
these parents separately, with ordinary exact byte/SHA receipts.  Do not
invent result-dependent run ids, archive sizes, or hashes.

The audited sparse map tables may be either rebuilt deterministically from
the frozen formulas on each side or consumed later from a separately
authenticated actual maps-v2 artifact.  Implement both boundary types only if
that is simpler; otherwise implement deterministic local reconstruction and
state its bounded/runtime cost honestly.  Never accept self-declared map
digests without structural table replay.

## 4. Required result-independent implementation

Implement every result-independent component that can be completed now:

- exact Task554 prepare/four-block parsing and reconstruction of
  `Presentation1`, including the fixed 8,059 order, 44 seed reductions, all
  `4*8059` actor reductions, prior-only DAGs, leads, scales and EOF;
- `lift2(i)` in increasing `i`, with degree-one truncation byte-equal to
  `basis(i)`;
- `physical_lift(i)=(ell_i,g_i)` and the sequential
  `connection_step(i,lower_state)` transducer for all offer types, including a
  dependent nonzero connection and a zero connection;
- `defect_slice(a,o)` for the exact 44 seed and `4*8059` transition origins,
  after the full lower/auxiliary-zero gate;
- canonical sparse `T_fwd/T_adj/B_fwd/B_adj`, complete structural transpose
  checks, inverse-actor checks, and the Task647 actor-word order;
- packed physical echelon, raw-versus-normalized ancestry, canonical
  separator, and the targeted CEGAR state transitions;
- MEMBER expansion through every raw descriptor and direct 32,260/48,384
  coordinate replay; NONMEMBER only after 8,059 connection EOF plus all four
  dual FIFO/pairing EOF obligations.

If the full hot path cannot fit this turn, stop only at the first genuinely
unimplemented named operation from this list, with
`NOT_READY:implementation.<operation>`.  Do not reclassify a deterministic
construction prescribed by Task647 as absent caller data.

## 5. Ancestry and type rules

Use six P1 source occurrence tags and keep them distinct from the eleven
Task640 endpoint receipt slots.  Use the exact character order
`((0,0),(0,1),(1,0),(1,1))`.  Preserve actor nesting and extension order from
Task647: for `w=(t1,...,tm)`, use
`T[a,w]=T[a,t1]...T[a,tm]`, and right extension appends `t` through
`T_adj(a,t)`.

The raw descriptor is authoritative.  A connection descriptor records offer
`i`, `ell_i/g_i`, lower reductions, recursive `u_p` coefficients and the full
P1 literal DAG.  An orbit descriptor records `a,o,w`, the complete
seed/transition expression and every referenced P1 node.  Physical insertion
then records raw-row hash, prior S reductions, actual lead and normalization
scale.  Hashes are receipts, not substitutes for replay.

## 6. Cost and independence

Keep Task647's streaming envelope: mmap or sequential packed owners, one
decoded row/chunk, one character defect packet and one dual basis live,
connections streamed rather than stored, and flat content-addressed ancestry.
Do not copy Task565 nested coefficient forests, repeated dense casts, four
resident character packets, or per-defect repeated projector words.

The checker must not import the producer or a project helper.  Its bounded
fixtures must drive the live validators and include coefficient 2,
nonmonotone leads, dependent nonzero/zero connections, forward DAG edge,
actor reversal, sign/prefix, monomial split, transpose mutation, and every EOF
class.  Keep fixtures bounded; no mutation farm or broad benchmark.

## 7. Authorized files and verdict

Create only:

- `search/d972_r07_targeted_grade2_join_v2.py`;
- `search/check_d972_r07_targeted_grade2_join_v2.py`;
- `sol/luna_reply_790_r07_targeted_grade2_owner_generated_join_v2.md`.

Start from Task787 v1 where useful, but v2 must be standalone and versioned.
Report exact bytes/LF/SHA-256, bounded commands/results, the deepest live
operation reached, and one honest verdict:

- `READY_FOR_HOSTILE_AUDIT`, if all result-independent construction and
  parent gates are implemented; or
- `NOT_READY:implementation.<first-operation>`, if a named implementation
  operation remains.

No workflow, GHA, git operation, production computation, MEMBER, NONMEMBER,
COMMON, fake, Ihara, or Lean verification is authorized here.
`verified=false`.

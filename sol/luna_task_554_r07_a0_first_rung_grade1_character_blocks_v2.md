# Luna Task 554 — exact first relative grade with coupled monomial blocks

Role: Luna implementation/computation only. Process every numbered section
in order. This supersedes the withdrawn Task551 before any Task551 code was
written. Do not change the mathematics, search universe, or claim boundary.
Change only the designated outputs in section 11. Do not use git, GHA,
es7ops, another agent, or parallel local Python; the parent owns later audit
and dispatch.

## 1. Mathematical gate and complete inputs

Read in full:

1. `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md`
2. `sol/sol_reply_544_audit_r07_a0_relative_fibre_echelon_v1.md`
3. `sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md`
4. `sol/sol_reply_548_audit_r07_a0_explicit_g9_two_rung_twisting_v1.md`
5. `sol/proof_r07_a0_affine_truncated_two_rung_engine_v443.md`
6. `sol/proof_r07_filtered_transition_defect_closure_v444.md`
7. `sol/sol_reply_550_audit_r07_a0_affine_engine_transition_defects_v1.md`
8. `sol/proof_r07_first_rung_character_blocks_coupled_monomials_v446.md`
9. `sol/sol_reply_553_audit_r07_a0_character_blocks_coupled_monomials_v1.md`
10. `sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md`
11. `sol/sol_reply_547_audit_r07_a0_psl504_canonical_payload_v1.md`
12. `search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json`
13. `search/d972_r07_a0_c2fourier_joint_floor_v1.py`
14. `scratchpad/a0_paper_words_v1.json`
15. `scratchpad/fuda1_a0_rmax_data.g`

Do not implement unless Task553 ends in
`FIRST_RUNG_CHARACTER_BLOCKS_PASS` or an explicitly incorporated
`PASS_AFTER_REPAIR`. If absent or STOP, write the typed blocked reply and no
code. Pin exact byte/SHA-256 identities of every consumed input in the
manifest and reply.

## 2. Preregister the one finite question

The only search is the first positive grade of

```text
Q1 = PSL(2,8) x C2^2, order 2,016
Q2 = PSL(2,8) x (C3^3 semidirect C2^2), order 54,432
kernel V = C3^3
field = F3
precision = degrees 0 and 1 only
seeds = the registered 44 compact literal relators
source actors = x, x^-1, y, y^-1, correlated across all six tags
```

Use the exact section-left/kernel-right affine formulas. Do not enumerate
54,432 states, construct a multiplication table, add Cayley relators, use the
old 6,441 roster, close after physical aggregation, or test a later grade.

The exact new-grade widths are:

```text
source occurrence: 72,576 total
safe source split:  4 character blocks x 18,144
monomial factor:    dimension 3 and COUPLED inside each block
physical fibre:     one joint block of width 24,192
```

Never project a defect onto an individual degree-one monomial as a new legal
generator. The old `12 x 6,048` Task551 split is prohibited.

## 3. Canonical lower solution and direct residual

Read the frozen 3,936-term order-2016 literal preimage. Freely reduce each
conjugator, combine equal `(seed,reduced_conjugator)` keys in F3, and sort
deterministically. Replay equality with the original list in Q1. The paper
observation of 2,622 surviving terms is candidate until this producer
computes it.

Evaluate the canonical literal solution directly through precision one to
obtain the actual grade-one residual. Require its complete degree-zero
physical part, PB3 augmentation, and normalized exponent to vanish before
solving. The stored 511,576-entry Q0 residual is a digest cross-check only,
not an untyped coefficient input.

## 4. One paired reconstruction of the lower transition presentation

Task542 proves a particular lower preimage but does not retain the complete
degree-zero seed/transition presentation required by v444. Reconstruct it
exactly once, paired with its precision-one lift:

1. Fourier-project every full seed by the four legal C2^2 character
   idempotents.
2. In each degree-zero character block, build the deterministic source
   occurrence basis under all four actors.
3. Carry with every lower row its exact degrees-0-and-1 evaluation and compact
   literal instruction ancestry.
4. For every seed reduction and every actor child of every retained lower
   basis row, apply identical lower row operations to the lifted row.
5. If the lower remainder is zero, retain the complete degree-one transition
   or seed defect. Do not split its three monomial coordinates.
6. Project each complete defect only by the four legal character idempotents
   and route the resulting coupled rows to the four grade-one packets.

All 44 projected seeds, including dependent ones, and all four actor
transitions of every lower pivot are mandatory. Retain PB3 augmentation and
both normalized-exponent coordinates in the trivial lower character; omit
them elsewhere only after checking the audited zero formula.

This phase must reproduce the accepted order-2016 target as a consistency
gate. Its ranks and attempt counts are telemetry unless independently replayed.

## 5. Exhaust four exact coupled-monomial closures

For each character label, queue-exhaust the packet from section 4 under all
four associated-grade actor maps in the full 18,144-coordinate block. The
actor acts on the PSL/source position and character scalar while the
three-dimensional monomial tuple remains coupled.

Store one packed or memory-mapped echelon owner per running shard. Do not
keep duplicate dense rows in event objects or expand ancestry into a full
coefficient dictionary per pivot. A compact reduction DAG may refer to:

- one projected seed/transition-defect origin;
- earlier pivots and F3 scalars;
- the actor edge that created the row.

Each completed character result must seal its input manifest, pivot roster,
queue exhaustion, actor-transition reductions, origin/DAG digests, and a
streamable recipe for physical aggregation and literal recovery.

## 6. Persist the presentation needed by grades 2 through 6

The point of v444 is not merely to decide grade one. Assemble a reusable
precision-one transition presentation for the complete source space

```text
lifted degree-zero basis  +  four exhausted degree-one defect bases.
```

For lifted old pivots, record each actor reduction as its lifted old lower
combination plus the corresponding defect expression. For every new-grade
pivot, record all four exhausted actor reductions. Record every seed
reduction and keep compact literal instruction ancestry.

Seal this presentation independently of the target membership outcome. A
later grade must be able to lift these stored seed/transition records without
rediscovering historical actor words. Do not claim that this finite
presentation is already a cofinal compatible selector.

## 7. Complete lower-first physical fibre

After all four source blocks are sealed, stream into one joint two-block
physical echelon:

1. every aggregated lifted degree-zero basis row, reducing its full lower
   physical part first and retaining every zero-lower grade connection;
2. every aggregated coupled-monomial defect-basis row;
3. the actual canonical-solution residual only after the fibre is exhausted.

The grade owner has exactly 24,192 coordinates. Do not use the old
`6048+6048+12096` occurrence graph as three independent solves. Do not spend
time implementing a hypergraph optimization in this version. Maintain one
packed physical basis and bounded reducer scratch; stream source rows and do
not retain duplicate physical copies.

This is v441's exact test `rho_1 in K_1`, over every legal lower solution,
not merely corrections visibly divisible by the kernel ideal.

## 8. Mathematical terminals

For MEMBER, persist:

- fibre coefficients through compact DAG ancestry;
- the literal grade-one update and accumulated freely reduced F3 solution;
- zero lower change, PB3 augmentation, and normalized exponent;
- direct precision-one target replay using registered seed identities in Q2;
- the next degree-two residual and the reusable transition presentation.

A direct literal replay is load-bearing; discovery ranks may remain telemetry.

For NONMEMBER, persist a complete dual on the joint 24,192-coordinate fibre,
annihilation of every lifted-old connection and coupled-defect aggregate,
nonzero residual pairing, all four queue-exhaustion receipts, and all
transition records needed for independent completeness replay.

On any incomplete block, mismatch, timeout, memory stop, or ambiguous state,
emit `UNKNOWN_SEMANTIC` or `UNKNOWN_RESOURCE`. Never infer NONMEMBER from a
partial roster. All downstream claim flags remain false.

## 9. Simple phase and resume interface

Support exactly:

```text
--prepare <state-dir>
--block <0..3> --state-dir <state-dir>
--merge <state-dir>
--all <state-dir>
--fixture
```

`--prepare` writes the authenticated paired lower presentation and four
immutable coupled-defect packets atomically. Each `--block` consumes that
manifest and writes one sealed character closure. `--merge` requires exactly
one valid result for each character, constructs the joint physical fibre,
and writes the terminal certificate. `--all` calls those same phases; it is
not a separate algorithm.

A completed phase/block is resumable. No row-level distributed database or
new framework is requested. Print progress at least every 256 attempts or 30
seconds with phase, character, attempts, retained rank, queue length, elapsed
time, and RSS. Bind state files by schema, parent digest, dimensions, and
atomic body-before-HEAD writes.

## 10. Checker and runtime discipline

The checker must not import the producer or a new shared helper. It pins the
input/manifest chain. For MEMBER it may prove the conclusion by independent
direct literal precision-one replay; ranks then remain telemetry. For
NONMEMBER it independently checks all source exhaustion receipts, the entire
physical row roster, dual annihilation, and nonzero pairing.

Use only a seconds-scale actual-path fixture locally while any unrelated
Python job is active. After the parent releases the slot, one bounded
`--prepare` calibration is permitted only if plausibly below 15 minutes and
8 GB. Do not run four real blocks or merge locally. Do not add a mutation
campaign or heavy SELFTEST; three reached-path semantic mutations suffice.

Report measured phase estimates and peak ownership. The parent will decide
whether to dispatch the four block shards and merge on GHA after independent
code audit.

## 11. Designated outputs

Create only:

1. `search/d972_r07_a0_first_rung_grade1_v2.py`
2. `search/check_d972_r07_a0_first_rung_grade1_v2.py`
3. `search/certs/d972_r07_a0_first_rung_grade1_v2.json` only if a real merge
   reaches a mathematical terminal;
4. `sol/luna_reply_554_r07_a0_first_rung_grade1_character_blocks_v2.md`

Temporary states stay outside the repository. Record exact commands,
input/output hashes, timings, RSS, completed phases, and whether a terminal
certificate exists. End with:

`FIRST-GRADE ENGINE v2: IMPLEMENTED CANDIDATE; INDEPENDENT AUDIT REQUIRED`

`ORDER-2016 FLOOR: CROSS-CHECKED MEMBER INPUT`

`ORDER-54,432: NOT DECIDED UNLESS ALL SIX FIRST-RUNG GRADES PASS`

`FULL-Q0 / A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED`

`verified=false`

# Luna Task 551 — WITHDRAWN BEFORE DISPATCH; DO NOT EXECUTE

This commission was withdrawn before it was assigned. Its proposed split
into twelve independent Fourier--monomial closures is unsound: actor
invariance of the ambient monomial summands does not imply that the
defect-generated submodule contains the individual monomial projections.
The safe replacement retains coupled monomials inside four character
blocks, as stated in
`proof_r07_first_rung_character_blocks_coupled_monomials_v446.md`. A new
versioned commission must be used after independent audit of that repair.

# Historical withdrawn specification

Role: Luna implementation/computation only. Process every numbered section
in order. This task implements the first actual grade of the already proved
six-grade `Q1 -> Q2` lift. Do not change the mathematics, search universe, or
claim boundary. Change only the designated outputs in section 10. Do not use
git, GHA, es7ops, or parallel local Python; the parent owns any later GHA
dispatch.

## 1. Wait for and bind the mathematical audits

Read in full:

1. `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md`
2. `sol/sol_reply_544_audit_r07_a0_relative_fibre_echelon_v1.md`
3. `sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md`
4. `sol/sol_reply_548_audit_r07_a0_explicit_g9_two_rung_twisting_v1.md`
5. `sol/proof_r07_a0_affine_truncated_two_rung_engine_v443.md`
6. `sol/proof_r07_filtered_transition_defect_closure_v444.md`
7. `sol/proof_r07_first_rung_graded_fourier_blocks_v445.md`
8. `sol/sol_reply_550_audit_r07_a0_affine_engine_transition_defects_v1.md`
9. `sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md`
10. `sol/sol_reply_547_audit_r07_a0_psl504_canonical_payload_v1.md`
11. `search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json`
12. `search/d972_r07_a0_c2fourier_joint_floor_v1.py`
13. `scratchpad/a0_paper_words_v1.json`
14. `scratchpad/fuda1_a0_rmax_data.g`

Do not freeze implementation against v443--v445 until Task550 ends in PASS
or PASS_AFTER_REPAIR. If it is absent or STOP, write a typed blocked reply and
make no implementation claim. Pin every consumed input by exact SHA-256 in
the production manifest/certificate and reply.

## 2. Preregister the exact finite universe

The only mathematical question is the grade-one fibre for

```text
Q1 = PSL(2,8) x C2^2, order 2016
Q2 = PSL(2,8) x (C3^3 semidirect C2^2), order 54,432
kernel V = C3^3
precision = degree 0 plus degree 1 only
seeds = the registered 44 compact literal relators
actors = x, x^-1, y, y^-1, correlated across all six tags
```

Use the exact affine coordinates and section-left/kernel-right formulas of
the audited papers. Do not enumerate 54,432 abstract states, materialize a
group multiplication table, add Cayley relators, use the old 6,441 roster,
close aggregated physical rows, or test later grades.

The full degree-one occurrence/physical widths are 72,576 and 24,192. These
are coordinate counts, not predeclared ranks.

## 3. Canonicalize the accepted lower solution in memory

Read the frozen 3,936-term order-2016 literal preimage. Freely reduce every
conjugator, combine equal `(seed,reduced_conjugator)` keys over F3, and sort
deterministically. Independently replay equality with the original list in
Q1 before using it. The current paper observation is 2,622 surviving terms;
treat that number as candidate until computed by this producer.

Re-evaluate the canonical list through precision one to form the actual
grade-one residual. Check before solving that its degree-zero regular part,
PB3 augmentation, and normalized exponent are all zero. Do not consume the
511,576-entry Q0 residual as an untyped coefficient array; it is only a
cross-check digest for the same literal evaluation.

## 4. Build degree zero and its lifted defects in one pass

Implement v444 without flattening a global transition matrix. Fourier-split
the degree-zero occurrence closure into the four `C2^2` source characters.
For each projected seed and each actor child, carry simultaneously:

- its exact degree-zero occurrence row;
- the same literal instruction evaluated through degree one;
- compact word-bearing ancestry.

Reduce the lower row against the deterministic lower basis and apply the
identical operations to the lifted row. If the lower row is dependent, its
remaining pure-grade row is exactly the seed/transition defect of v444;
route every Fourier--monomial component to its grade-one block. If the lower
row gives a new pivot, retain the normalized lifted row and queue its four
actor children. Process all 44 projected seed relations, including dependent
ones, and exhaust every actor child of every retained lower basis row.

The trivial lower character must retain the genuine PB3 augmentation and two
normalized-exponent coordinates with their fixed actor action. Nontrivial
characters may omit them only after explicitly checking the audited zero
formula. Reproduce the accepted order-2016 target as a consistency gate, but
report all discovery ranks as telemetry unless independently replayed later.

## 5. Close only the pure new-grade defects in exact source blocks

Use v445 to close the defects in twelve independent source blocks

```text
(four source characters) x (three degree-one monomials),
each six-tag/two-component/PSL ambient width = 6,048.
```

The associated-grade actor is only PSL left translation times the source
character scalar and does not mix monomials. Queue-exhaust all four actors in
every nonempty block. A block may run as an independent shard, but its input
manifest must bind the common degree-zero preparation and exact block label.
Retain compact literal ancestry for every pivot used downstream.

Do not assume the three pure occurrence-transport components remain separate
physically. Lower-to-grade connection rows can join them.

## 6. Perform the complete physical fibre test

Only after all source blocks are exhausted:

1. aggregate every lifted old basis row with all six signs, occurrence maps,
   full `g760` prefixes, character transports and grade-one monomial signs;
2. reduce its complete lower block first and retain every zero-lower
   grade-one remainder with ancestry;
3. aggregate all retained pure-grade defect rows and add them to the fibre;
4. either use one joint 24,192-coordinate grade echelon, or use v445's pure
   graph augmented by every actual connection-support hyperedge; never use
   the unaugmented `6048+6048+12096` split as three independent solves;
5. reduce the actual canonical lower-solution residual against this complete
   fibre.

This is v441's `rho_1 in K_1` test and ranges over all order-2016 lower
solutions, not merely corrections visibly divisible by the kernel ideal.

## 7. Terminal payload

For MEMBER, persist:

- fibre coefficients and compact source ancestry;
- the literal grade-one update;
- the accumulated lower solution after free reduction/F3 collection;
- zero normalized exponent and zero lower change;
- direct precision-one target replay;
- the next degree-two residual recipe/digest.

Every selected conjugate must be a registered seed identity in Q2. A direct
literal target replay is the load-bearing MEMBER certificate.

For NONMEMBER, persist a complete dual on the full grade-one physical fibre,
annihilation of every connection and pure-defect row, nonzero residual
pairing, complete block/queue exhaustion receipts, and enough transition
records for independent replay. This terminal is only a candidate full-A0
obstruction until Sol independently rebinds every boundary and completeness
gate.

On any mismatch or resource stop, emit `UNKNOWN_SEMANTIC` or
`UNKNOWN_RESOURCE`; never infer NONMEMBER from an incomplete block roster.
All downstream flags remain false.

## 8. Shard/resume interface without a new framework

Support these simple modes in the single producer:

```text
--prepare <state-dir>
--block <0..11> --state-dir <state-dir>
--merge <state-dir>
--all <state-dir>
--fixture
```

`--prepare` writes the authenticated lower basis/lifts and twelve defect seed
packets atomically. Each `--block` consumes the immutable prepare manifest and
writes exactly one sealed block result. `--merge` requires one unambiguous
sealed result for every block, performs the physical fibre test, and writes
the final certificate. `--all` invokes the same phases sequentially; it must
not be a separate algorithm. This interface is intended for a later
12-member GHA matrix without changing arithmetic.

Use compact NumPy arrays or sparse rows with no duplicate full-basis copies.
Write progress at least every 256 attempts or 30 seconds, including phase,
block, attempted/retained counts, elapsed time and RSS. A block-complete state
is resumable; no row-level distributed database is requested.

## 9. Independent checker and local runtime discipline

The checker must not import the producer or a new shared helper. It must pin
the input and manifest chain. For MEMBER, it may establish the result by
direct literal precision-one replay without reproducing discovery pivots; in
that case ranks remain telemetry. For NONMEMBER it must independently replay
every completeness/exhaustion and dual gate.

Use only a tiny algebra/transition/connection fixture locally at first. Then
run a bounded real `--prepare` calibration only if it is plausibly below 15
minutes and 8 GB. Do not run all twelve real blocks locally if the calibrated
total is heavy. Report phase/block wall time and peak RSS so the parent can
choose and dispatch GHA. Do not add a long SELFTEST or mutation campaign;
three actual-path semantic mutations suffice.

## 10. Designated outputs

Create only:

1. `search/d972_r07_a0_first_rung_grade1_v1.py`
2. `search/check_d972_r07_a0_first_rung_grade1_v1.py`
3. `search/certs/d972_r07_a0_first_rung_grade1_v1.json` only if the real
   merge reaches a mathematical terminal;
4. `sol/luna_reply_551_r07_a0_first_rung_grade1_v1.md`

Temporary fixture and phase packets stay outside the repository. The reply
must record exact commands, hashes, timings, peak RSS, every completed phase
and whether a final certificate exists. End with the exact grade-one terminal
and then:

`ORDER-2016 FLOOR: CROSS-CHECKED MEMBER INPUT`

`ORDER-54,432: NOT DECIDED UNLESS ALL SIX GRADES LATER PASS`

`FULL-Q0 / A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED`

`verified=false`

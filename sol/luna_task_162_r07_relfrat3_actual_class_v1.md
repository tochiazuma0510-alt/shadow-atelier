# Luna task 162: R07 actual class at the relative Frattini-3 edge v1

Date: 2026-08-25
Role: Luna mechanical finite computation only
Requested reply: `sol/luna_reply_162_r07_relfrat3_actual_class_v1.md`

## 1. Objective

Retarget the existing 157da/157dl B3/B4 relative-Frattini-3 machinery to
the **actual frozen finite R07 branch word**, and determine one finite
successor edge at candidate grade.  This is an actual-class experiment for B1--B5 of
`sol/proof_r07_actual_class_full_pair_restriction_v83.md`; it is not an
abstract module census.

The frozen base word is the 616-letter signed word from
`sol/luna_reply_162_r07_p2_p3_joint_literal_v1.md`, with canonical signed
list SHA-256

```text
3680e8bcbac37747467175454b082485b2ae296f1fb05244435d8f44979d4e90
```

An independent GHA replay has already passed at finite p=2/p=3 scope in
run `32808165839`.  Reconstruct and hash-check this exact word.  Do not
substitute a shorter word, a row representative, or a word with merely the
same roof key.

There is presently no proof that this 616-letter finite branch word is the
projection of the abstract profinite word (F_{07}^{\mathcal C}).  Do not
claim such an identification.  The experiment is a literal one-edge test
for this frozen branch; a comparison with (F_{07}^{\mathcal C}) would be
a separate receipt.

## 2. Sources to audit before implementation

Read the full reports and their referenced versioned scripts/artifacts:

- `sol/luna_reply_157da_b345_q3_chief.md`;
- `sol/luna_reply_157dk_b345_q3_positive_run_record.md`;
- `sol/luna_reply_157dl_b345_relfrat3_fox.md`;
- `sol/luna_reply_162_r07_p2_p3_joint_literal_v1.md`;
- `sol/luna_reply_162_r07_p23_joint_checker_v1.md`;
- `sol/proof_r07_actual_class_full_pair_restriction_v83.md`;
- `sol/proof_r07_normalized_brunnian_obstruction_selector_v72.md`;
- `sol/proof_r07_noncircular_pab_chief_complex_v71.md`.

State exactly which code and frozen artifacts were reused.  Existing
versioned files must not be overwritten.

## 3. Mandatory type audit before searching

The old 157da success used one-based row 37 / zero-based row 36 in a
coarser q3 experiment.  Equality of that row number or its G9 key with R07
is **not** a typed identification.

Before carrying any correction across, evaluate the exact 616-letter R07
word and the old selected base word in every available source and target
coordinate:

1. the complete E3 and E4 values;
2. the ordered five B4 coface values;
3. the two literal hexagon values;
4. the full marked quotient values, recording explicitly which factors
   are present (G9 versus G36, PSL(2,8), and each p-quotient);
5. every correction-fibre index and multiplication-side convention.

Report lossless equality or the first mismatch.  If the machinery sees
only the G9 reduction, call it a **coarse equality** and do not promote it
to equality in K2/G36.  A type mismatch must stop any inheritance claim,
but it may be followed by a fresh R07 search if the existing exact
transition model still applies.

## 4. Actual one-edge computation

Use the exact 616-letter word as the base.  In the relative Frattini-3
extension of the actual current B4 kernel:

1. distinguish two different fibres.  The old q3 source fibre has 27
   elements and is complete only for choosing the coarse q3 lift.  The
   next relative-Frattini correction space (J_H/J_\Phi) is not proved to
   have 27 elements.  Reindex the 27 coarse lifts if useful, but do not
   call them the complete next-edge correction universe;
2. evaluate the literal printed-order A.18 defect and both hexagons for
   each candidate on the fixed multiplication side;
3. construct the actual residual vector beta and the actual correction
   map from words;
4. distinguish the left-Fox membership/presentation complex from the
   ordered arity-coface correction complex.  A left-Fox computation may
   certify kernel membership but may not be silently used as the A.18
   differential;
5. if a correction exists, materialize its word and directly replay the
   exact R07 mark, charmingness, two hexagons, all five cofaces, already
   settled p=2/p=3 quotients, and all available onto gates;
6. serialize bases, matrices, residuals, candidate order, and the selected
   word with SHA-256 records.

If the relative cohomology/full-pair model needed for B1--B4 can be built
without a new unbounded computation, also output the literal cocycle
`z_F`, H-nulling cochain `a_H`, and the chain-level comparison to the
cyclic beta.  Otherwise label precisely which of B1--B4 remains unbuilt;
do not infer it from matching dimensions.

## 5. Completeness and negative-result discipline

A negative result is permitted only after proving that the enumerated
**relative-Frattini** correction fibre (J_H/J_\Phi), not merely the
27-element coarse q3 source fibre, is the complete exact typed universe for
this edge and that all literal evaluations are exact.  Otherwise the
result is `UNKNOWN`, not obstruction/nonexistence.  In particular, the
existing v9/v10 registered 4096-word dictionary is a positive semidecision:
run `32261068150` exhausted those 4096 words with
`B345_RELFRAT3_WORDEXPR_SEARCH_INCOMPLETE`, explicitly
`unknown_not_obstruction`.  Retargeting that dictionary to the 616-letter
base preserves this boundary unless a new proof computes all of
(J_H/J_\Phi).

Use one of these exclusive terminal markers:

```text
R07_RELFRAT3_TYPED_CORRECTION_PASS_ONE_STAGE
R07_RELFRAT3_TYPED_OBSTRUCTION_ONE_PREFIX
R07_RELFRAT3_TYPE_MISMATCH_STOP
R07_RELFRAT3_UNKNOWN_RESOURCE
```

The obstruction terminal kills only this frozen prefix.  It is not a fake
certificate for the shadow and not a theorem about all possible lifts.

## 6. Independence and mutations

Provide an independent checker using no producer helper or serialized
truth value.  At minimum mutate:

- one A.18 coface inverse/sign;
- the order of two cofaces;
- the correction multiplication side;
- one correction-fibre coordinate;
- the base-word signed-list hash;
- one settled p=2 or p=3 target value.

Each mutation must fail at its intended gate.  If the full run is heavy,
prepare a GHA-ready checker and return the exact script path, timeout,
success marker, and expected resources; the parent Sol session will
dispatch it.

## 7. Scope boundary

Do not claim cross-check, Lean verification, arithmetic realization,
cofinality, representative independence, all-972 coverage, a fake, or an
Ihara witness.  Do not edit existing proof or report files.  New versioned
implementation/checker/certificate files and the requested Luna reply are
allowed.  Do not run git, `codex exec`, or external messaging tools.

# Luna reply 157ch — C2^24 chief/action consumer

## Verdict

`C2_24_CHIEF_CONSUMER_BLOCKED`

I audited the complete 157bd intersection producer, its independent checker,
the workflow, and the 157cb/157bz reports.  I intentionally did not create a
checker or workflow: the declared receipt fields do not determine the full
B4 action or the typed A.18 comparison required by this task.  Any consumer
written against the present fields would either trust an asserted action or
promote an ambient `V^4` norm calculation to a 325-lift claim, both of which
are unsound.

No production receipt is present under `search/certs/`; the workflow writes it
to a run artifact.  Therefore no run, artifact, or mathematical result is
claimed.

## What the current schema does determine

The producer schema is `d972-d972core-c2six-intersection/v1`.  Its
`intersection.generators` field contains 24 lossless source words, marked by
four coordinates and six module labels, together with target arrays that are
identity in `P^4` and `G9^4` and the six-dimensional `V` basis in one `E`
coordinate.  The existing checker independently replays these words and the
tuple tables.  Subject to the pinned receipt, this is enough to check the
ambient marked vector space

```text
C_P/C_E  ~=  V^4  ~=  F2^24,
rank = 24, order = 2^24.
```

The declared `b4_action` contains only six pure-generator block matrices,
two marked B3 stabilizer matrices (`theta`, `tau`), three coordinate
transpositions, and an asserted composition-factor record.  Those fields are
useful calibration data, but they are not a homomorphism from B4 on the
marked 24-dimensional basis.

## Gate audit

1. **Marked C2^24 basis — conditionally checkable.**  The 24 source words,
   target arrays, tuple rows, and independent E/P/G9 replay can establish this
   ambient basis once the parent-pinned receipt is supplied.  It does not
   identify a typed A.18 obstruction quotient.

2. **Full B4/Artin action — MISSING.**  The receipt has no 24-by-24 matrices
   (or equivalent lossless source words) for chosen Artin lifts
   `sigma_1,sigma_2,sigma_3`, no explicit stabilizer twist attached to each
   lift, and no independent braid-relation replay.  The coordinate-permutation
   list and the B3 `theta`/`tau` matrices do not determine those lifts.  The
   source-action kernel and the actual image order are consequently absent.

3. **B4-stable chief factors — BLOCKED by gate 2.**  The one
   24-dimensional irreducible factor is only conditional on the intended
   `P^4 semidirect S4` action.  The receipt's
   `composition_factors: [{dimension:24, irreducible:true}]` is an assertion,
   not an independently checked full-action conclusion.  No `6+12+6`
   substitute is accepted.

4. **Minimal polynomials, orders, and uniform norms — MISSING.**  Pure and
   marked-B3 matrices can have local profiles, but they do not cover every
   relevant B4 action matrix.  The exact least `n` with
   `I+T+...+T^(n-1)=0` and a uniform exponent therefore cannot be certified.
   The old PB3 profile `{2,3,4,6,9,12}` / uniform 36 is not transferable.

5. **Literal five-coface A.18 comparison — MISSING.**  There is no typed
   five-coface obstruction receipt, no equivariant map to or from the marked
   `C_P/C_E`, and no recorded kernel/cokernel.  The raw four-deletion core is
   not the A.18 obstruction module.  This gate alone forbids using any norm
   result as a 325-lift theorem.

## Smallest missing finite fields

The next receipt must add, on the same marked basis:

```text
b4_action.artin_generators:
  sigma_1, sigma_2, sigma_3: exact 24x24 F2 action (or lossless source words)
b4_action.twists: coordinate permutation + stabilizer twist for each lift
b4_action.relations: braid and PB4 conjugation checks
b4_action.image_order: exact order
b4_action.source_kernel: exact kernel certificate
chief: independently replayable invariant-subspace/composition-series data
norm: per-matrix minimal polynomial, order, least annihilating n, uniform n
a18_comparison:
  typed five-coface obstruction module and B4 action
  equivariant map in both marked bases
  kernel basis, cokernel basis, and equivariance replay
```

The eventual workflow must additionally receive a parent-pinned artifact
`run_id`, `artifact_id`, exact name/size, and receipt SHA-256 (or equivalent
required `workflow_dispatch` inputs).  No floating “latest artifact” contract
is acceptable.

Until these fields exist, the only sound conclusion is the ambient conditional
`C_2^24` result above.  No consumer/workflow is ready, and no B4 chief factor,
uniform norm exponent, or 325-lift implication is certified.

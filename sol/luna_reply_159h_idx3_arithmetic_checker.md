# Luna reply 159h — IDX3 arithmetic checker lane (pins 3+5)

## Terminal

`IDX3_ARITHMETIC_UNKNOWN_MARKED_COMMON_H_RESTRICTIONS_MISSING`

This lane is fail-closed.  The independent checker and its static adversarial
self-test are complete.  The parent broker supplied only the frozen producer
receipt/manifest paths and hashes; both bound exactly and the honest producer
terminal `BLOCKED_UNKNOWN` was independently corroborated.  The producer
emitted zero candidate rows because the canonical marked common-`H`
restriction maps are absent, so the 324-element subgroup predicates correctly
remain not run.  Nothing in this report is Lean-verified, and no object is
promoted from `A_cand` to `A_ar`.

## Author-separation declaration

I did not open, import, or hash any new producer/search-side source or helper.
The checker imports only Python's standard library.  It reads the frozen corpus
listed in its pin table and, when supplied, only an immutable JSON receipt and
execution manifest.  The manifest validator records the producer path/hash as
declared data but deliberately does not open the producer path.

## Artifacts

- `crosscheck/check_d972_idx3_arithmetic_v1.py`
- `crosscheck/verdicts/d972_idx3_arithmetic_crosscheck_v1_20260823.json`
- this report

The normal checker defaults to these author-separated inputs:

- `search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json`
- `search/certs/d972_idx3_arithmetic_execution_manifest_v1_20260823.json`

The handoff bound as follows:

- receipt: 10,559 bytes,
  SHA-256 `94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d`
- manifest: 936 bytes,
  SHA-256 `67996d298a261c449ddcaae1878a7b89faffb573b25a0c34f8f4c5a45631a03d`

The receipt/manifest both declare producer SHA-256
`cb931857f765b9cd117dc277ef0d1e7d04b7054528f1d90f8925f5ac8d05d3b6`.
The checker compared those two declarations but did not recompute the hash or
open the declared producer path.

## Strict receipt contract

The checker separates three gates which a producer cannot collapse into one
cardinality assertion.

1. **Finite `A_cand` gate.**  The receipt must give exactly 324 distinct,
   canonically sorted D972 word keys, bind their digest to the frozen 972-key
   artifact, and include the identity.  The checker independently replays all
   972 frozen words, checks row-by-row inclusion, derives generators greedily,
   performs complete BFS closure/equality, tests any producer-supplied
   generators, and reconstructs a two-sided inverse for every row.  Only after
   these checks does it report the finite ratio `972/324=3`.
2. **Finite marked-homomorphism gate.**  A bridge must give a full finite source
   group as explicit permutations, source generators and all source rows, plus
   each row's `chi mod 36`, `f`-word, canonical image key, and explicit witnesses
   for both `image subset A_cand` and `A_cand subset image`.  The checker rebuilds
   source closure, replays all generator edges, checks
   `m=(chi-1)/2 mod 18`, evaluates every `f`-word in the independently rebuilt
   marked quotient, checks homomorphism on all source-row/generator edges, and
   requires both directions row-by-row.  Passing this gate earns only
   `FINITE_MARKED_HOMOMORPHISM_CROSS_CHECKED_NOT_ARITHMETICALLY_TYPED`.
3. **Arithmetic source-typing gate.**  The finite source must additionally be
   certified as a marked finite quotient of `G_Q`, and its generator rows must
   be certified as actual values of the typed map
   `a_M = PR_M o Ih`.  Formula-shaped rows, a Boolean assertion, an abstract
   finite homomorphism, order 324, and one-direction/cardinality arguments are
   rejected.  Existing frozen sources do not close this gate.

## Helper-disjoint replay

The checker reconstructs, without a project helper, the compact marked quotient
used by the canonical word-key artifact: three copies of `D9`, the degree-nine
permutation representation of `PSL(2,8)` over an independently implemented
`GF(8)`, and the D972 shadow multiplication.  It then re-evaluates every one of
the 972 signed `x,y` words against its stored canonical key.

One convention-sensitive point is guarded explicitly: the frozen cache uses
GAP's right action.  In that convention the published factor
`f_1 E_1(f_2)` is replayed as `E_1(f_2) * f_1`, with
`E_1(y)=f_1 y^u f_1^-1`.  Identity and closure canaries make an accidental
left-action implementation fail closed.

The static self-test rejected 11 mutant classes, including malformed canonical
coordinates, invalid signed words/source generators, use of 2405's definitions
as an image theorem, an asserted `G_Q`-quotient Boolean, the wrong-type escape28
324 rows, the `972/3` construction shortcut, and replacement of both-direction
row witnesses by cardinality or one inclusion.

## Original-paper page-image audit

I rendered and visually inspected the original
`papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` rather than relying on
text extraction:

- printed pp. 4–5: (1.5) defines `Ih(g)=((chi(g)-1)/2,f_g)`, (1.6) gives the
  homomorphism to profinite GT, (1.11) defines `Ih_N=PR_N o Ih`, and
  (1.12)–(1.13) define the arithmetic image/cyclotomic diagram.  These formulas
  do not enumerate a finite Galois quotient or 324 generator images.
- printed pp. 25–26: Theorem 5.3 gives at `n=9` only the cyclotomic lower bound
  12.  In the frozen K9 note the translation order remains in `{1,3,9}` and
  `d_9=9` is still Conjecture 5.1 at `n=9`.

The later accepted theorem-framework package (T-37) does give the abstract
fibre-product order 324, but explicitly says that it did not append arithmetic
membership bits to the 972 D972 rows and that its conclusion needs no row
classifier.  P5′ identifies cyclic Kummer subgroups while retaining a unit
exponent and explicitly disclaiming equality of representatives.  Thus it does
not serialize the total marked restrictions `res_1:G1->H`, `res_2:G2->H` in
canonical row coordinates.  The escape28 set of 324 rows is instead a
lift-target/obstruction-row set, not a row list for the image of `G_Q`.

## Commands and current outcome

```text
python -B crosscheck/check_d972_idx3_arithmetic_v1.py --selftest-only
IDX3_ARITHMETIC_CHECKER_SELFTEST_PASS ... "attacks_rejected": 11 ... "universe_rows_replayed": 972
# measured runtime: 653 ms; exit 0

python -B crosscheck/check_d972_idx3_arithmetic_v1.py
{"arithmetic_typing":"BLOCKED_UNKNOWN","finite_subgroup":"NOT_EMITTED_BLOCKED_UNKNOWN","status":"BLOCKED_UNKNOWN","terminal":"IDX3_ARITHMETIC_UNKNOWN_MARKED_COMMON_H_RESTRICTIONS_MISSING",...}
# measured runtime: 654 ms; exit 0
```

Both handoff files passed their path/byte/hash/schema and author-separation
bindings.  The exact first missing mathematical datum is:

`IDX3-MARKED-COMMON-H-RESTRICTIONS-MISSING`

> The frozen corpus does not serialize the marked restriction homomorphisms
> `res_1:G1->H` and `res_2:G2->H` on the canonical K9/S4 rows.  In particular,
> no frozen unit-exponent/conjugator choice turns the P5′ Kummer-subgroup
> equality into equality of marked representatives.

The first repair payload is the canonical row list/multiplication table for
`H`, total `res_1` and `res_2` tables on the frozen `G1/G2` rows, and the unit
exponent/conjugator/representative convention.  Only then can a source
`Gamma=G1 x_H G2`, 324 image rows, subgroup closure/inverses, typed generator
rows, and both-direction row witnesses be serialized and replayed.  After such
a finite bridge exists, the independent Galois/Ihara theorem gate remains:

> An independently checkable theorem or geometric-action certificate that the
> supplied finite source is a quotient of `G_Q` and that every generator row is
> its actual `PR_M o Ih` image.

Therefore pins 3 (typed `A_ar` of order 324) and 5 remain open.  The index-three
statement is not inferred from `972/3`; even if the finite `A_cand` gate later
closes, its arithmetic inclusion/name remains a separate open gate.  In
particular this lane gives no `B3_ALL_648` promotion.

## Final reproducibility hashes

- checker: 60,155 bytes,
  SHA-256 `83cc30e74fe304cd870668338d93d71efd774314e4038828f54a4a2d06d2518a`
- verdict: 10,105 bytes,
  SHA-256 `ed2af68ddf773af75ff6296344b53b17330f1c46eafb4a1367497472d209c5d4`

No git operation, GHA dispatch, workflow edit, credential use, or es7ops call was
performed in this checker lane.

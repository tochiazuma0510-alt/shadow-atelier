# Sol Task 550 — audit the affine engine, transition defects, and graded Fourier blocks

Role: Sol mathematical auditor. Process every numbered section in order.
Change only the designated reply in section 7. Temporary checks must live
outside the repository. Do not implement the production engine, use GHA,
git, or es7ops.

## 1. Preconditions and frozen inputs

Read in full:

1. `sol/proof_r07_a0_affine_truncated_two_rung_engine_v443.md`
2. `sol/proof_r07_filtered_transition_defect_closure_v444.md`
3. `sol/proof_r07_first_rung_graded_fourier_blocks_v445.md`
4. `sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md`
5. `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md`
6. `sol/sol_reply_544_audit_r07_a0_relative_fibre_echelon_v1.md`
7. `sol/proof_r07_a0_c2fourier_joint_lift_v439.md`
8. `sol/sol_reply_540_audit_r07_a0_c2fourier_next_rung_v1.md`

Freeze:

```text
v443  bytes 10291
      sha256 80970217b415d7b764e399b5ce5892075b1f82f7f87f0c6199e9f6b0e404f24c
v444  bytes 9953
      sha256 705afdc595f21f64356b70469a8444708b8a8c8e6306c218e942863a560ef645
v445  bytes 9670
      sha256 98d073c896cae8304252327ea285b876f8868b6c2d00e8ba3c00465ea86612e7
```

Also read the final Task548 audit of v442 once it exists. If Task548 is STOP,
or either frozen hash differs, stop this audit rather than silently changing
the theorem.

## 2. Audit every normal-form formula in v443

Independently derive the section-left/kernel-right normal forms. Check:

- split-rung products (2.2), (2.4), inverse kernel coordinates (2.5)--(2.7),
  left actor (3.1), and occurrence operator (3.2);
- carry-rung quotient/product/cocycle (4.3)--(4.5), inverse carries (4.7),
  left actor (4.6), quotient occurrence (4.8), occurrence carry (4.9), and
  occurrence operator (4.10);
- exactly which right-hand parity acts in each formula;
- consistency with the right-action word/Fox evaluator;
- exact signed-permutation substitution through degree six;
- all cumulative dimensions in (6.1)--(6.2) and section 7.

Use a small independent exhaustive affine calculation if useful. Any
left/right reversal, missing carry, or wrong section convention is
load-bearing. Give an exact repair if local.

## 3. Audit Theorem 4.1 of v444

Prove or refute the transition-defect closure theorem without relying only on
its supplied proof. Check all of the following edge cases:

1. dependent original seeds can acquire a new-grade component, so the seed
   defects really are necessary;
2. dependent actor children can acquire a new-grade component, so all four
   transition defects are necessary;
3. the old basis lifts belong to the new legal orbit because their literal
   ancestry is retained;
4. closure of defects only in `ker r_d` is enough for generator stability;
5. the sum in (4.1) is direct;
6. normalized exponent and PB3 auxiliary coordinates must be included in the
   reduced module for defects to be genuinely pure-grade;
7. inverse actors and semilinear occurrence tags do not require an action on
   the aggregated physical module.

Construct at least one tiny independent filtered-module example with a
formerly dependent seed or actor edge that becomes nonzero upstairs, and
confirm the formula recovers the complete new orbit.

## 4. Audit the physical-fibre interface

Check that feeding the lifted old basis together with an exhausted defect
basis into v441 lower-first/fibre elimination gives the complete fibre. In
particular, determine whether physical dependencies among lifted old rows can
produce grade directions not in the pure occurrence defect span and whether
v444 correctly retains them. Confirm that closing only aggregated rows is
still prohibited.

## 5. Audit the first-rung graded Fourier blocks

Independently derive v445 rather than accepting its labels. Check:

1. Fourier decomposition over `F3[C2^2]`, including the normalization of the
   four idempotents;
2. the associated-grade actor formula and the assertion that every
   `(character, monomial)` source block is invariant;
3. inverse-character occurrence transport, signed monomial permutation, and
   the fact that crossed/prefix factors contribute only their constant term
   on a pure associated grade;
4. why lower-to-grade connection terms are nevertheless retained by the full
   lifted defects and lifted old basis;
5. the distinction between the pure occurrence-transport graph and the
   complete physical graph after actual connection-support hyperedges;
6. why those hyperedges are sufficient and why omitting them can be unsound;
7. in degree one, the exact `3+3+6` pure pair-orbit partition and candidate
   widths `6048+6048+12096=24192`, without assuming they remain separate in
   the complete fibre;
8. why the decomposition does not extend unchanged to the nonsplit second
   rung.

Use the six audited occurrence tables to enumerate the twelve degree-one
pair images independently. Construct a tiny connection row joining two pure
components, or otherwise verify the union/hyperedge rule directly. A wrong
orbit split or a blockwise solve that drops either cross-occurrence or
lower-to-grade coupling is load-bearing.

## 6. Audit the claimed efficiency boundary

Decide exactly what is and is not saved:

- whether old actor words need not be rediscovered after a complete
  seed/transition presentation is stored;
- which lower relations/DAGs must persist;
- whether the first post-2016 lift still needs one complete degree-zero pass
  because Task542 did not persist the full transition presentation;
- whether the stated 2,622-term preprocessing is merely a candidate count;
- why no rank/runtime/surjectivity or MEMBER conclusion follows.

Reject any hidden claim that this finite six-grade reuse proves the strict
all-cofinal-depth selector of v397/v400.

## 7. Verdict

Give separate findings for v443 split arithmetic, v443 carry arithmetic,
v443 Fox/action conventions and dimensions, v444 transition theorem, v444
physical interface, v445 graded Fourier/physical components, and claim
boundaries. The strongest status is cross-checked, never verified.

## 8. Designated reply

Write only:

`sol/sol_reply_550_audit_r07_a0_affine_engine_transition_defects_v1.md`

Record exact commands, hashes, independent examples and any corrected
formula. End with one of:

`AFFINE_ENGINE_TRANSITION_DEFECTS_PASS`

`AFFINE_ENGINE_TRANSITION_DEFECTS_PASS_AFTER_REPAIR`

`AFFINE_ENGINE_TRANSITION_DEFECTS_STOP`

then `verified=false`.

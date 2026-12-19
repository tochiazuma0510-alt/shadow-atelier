# Sol Task 548 — independent audit of explicit G9 two-rung twisting

Role: Sol mathematical auditor. Process every numbered section in order. Do
not implement the later six-grade searches and do not change any file except
the designated reply in section 7. Temporary independent checks must live
outside the repository. Do not use GHA, git, es7ops, or more than one local
compute process. Coordinate with the parent before starting Python because a
different independent audit may still be running.

## 1. Read the complete claim chain

Read in full:

1. `sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md`
2. `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md`
3. `sol/sol_reply_544_audit_r07_a0_relative_fibre_echelon_v1.md`
4. `sol/proof_r07_a0_c2fourier_joint_lift_v439.md`
5. `sol/sol_reply_540_audit_r07_a0_c2fourier_next_rung_v1.md`
6. `scratchpad/fuda1_a0_rmax_data.g`
7. `scratchpad/a0_paper_words_v1.json`

Pin the exact SHA-256 of every load-bearing input in the reply. The candidate
v442 hash at dispatch is
`afa91b6137f8321522cf97fa11502213bde45c7c4c325b3b2ad28e8f6e844de4`;
if it differs, stop and report the observed hash rather than auditing a moving
target.

## 2. Independently recover the affine group

From the frozen 36-point marked permutations, independently recover each
9-point block as affine maps `(r,e): t -> (-1)^e t+r`, respecting the actual
right-action multiplication convention. Check v442 (1.1)--(1.8), including:

- the affine coordinates of X and Y;
- the words and coordinates of `t1=X^10`, `t2=Y^10`, `t3=(XY)^10`;
- `N=<t1,t2,t3>=C9^3`;
- the explicit complement words `sX=X^9`,
  `sY=t1*t2^-1*t3*Y`, their rotations/parities/orders/commutation;
- the two diagonal conjugation actions.

Do not infer these only from the prose: replay the frozen permutations or an
independently written affine evaluator.

## 3. Independently check every occurrence table

For all six ordered substitutions in v442 (2.1), derive rather than copy:

- the images of `t1,t2,t3` and all six signed-permutation matrices `M_j`;
- the affine data of Z and U;
- the quotient action `A_j` on `C2^2`;
- both displayed crossed values `c_j(sX),c_j(sY)`;
- the crossed-law convention in (3.3) and the resulting full formula (3.4).

Check that the same convention is used by the current occurrence/Fox
artifacts. A transpose, left/right-action reversal, or wrong concatenation
order is load-bearing and must be a STOP unless repaired explicitly in the
reply.

## 4. Audit the two extension formulae

Check, with exact group arithmetic:

1. `Q2 -> Q1` is the stated split extension and has zero multiplication
   cocycle under the displayed section;
2. the first occurrence restriction and crossed cochain are precisely the
   reductions mod 3 of the audited tables;
3. the digit/carry formula (5.2) for `Q0 -> Q2` has the correct sign/order,
   is coordinatewise divisible by 3, and satisfies the cocycle identity;
4. the occurrence carry (5.3) is divisible by 3 and satisfies the required
   compatibility with multiplication for every quotient coordinate and all
   six occurrences.

A complete finite enumeration of the small affine quotient coordinates is
welcome, but it is an audit of the formula, not a new search.

## 5. Audit truncation and dimensions

Check (6.1), including the negative-column expansion through degree six and
the warning that crossed factors cannot be linearized. Independently derive
the grade multiplicities `(3,6,7,6,3,1)` and every occurrence/physical width
in section 7. Confirm these are widths only and that v442 does not claim any
positive-grade MEMBER result.

## 6. Give a mathematical verdict

Separate the verdict into:

- affine group/complement;
- six occurrence matrices and crossed terms;
- first split extension;
- second carry extension;
- truncated substitutions/dimensions;
- claimed algorithmic consequence and claim boundary.

If a displayed item is wrong but locally repairable, give the exact corrected
formula/table and judge whether the corrected statement is sound. Do not
promote a finite calculation to `verified`; the strongest possible verdict is
cross-checked.

## 7. Designated reply

Write only:

`sol/sol_reply_548_audit_r07_a0_explicit_g9_two_rung_twisting_v1.md`

Record exact commands, independently obtained data, input/output hashes, and
end with one of:

`EXPLICIT_G9_TWO_RUNG_TWISTING_PASS`

`EXPLICIT_G9_TWO_RUNG_TWISTING_PASS_AFTER_REPAIR`

`EXPLICIT_G9_TWO_RUNG_TWISTING_STOP`

then `verified=false`.

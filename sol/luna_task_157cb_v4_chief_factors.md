# Luna task 157cb — exact B4 chief factors below the C2^24 ambient module

## Objective

The strongest current B4-B candidate has ambient elementary kernel

`C_P/C_E ~= V^4 ~= (C2)^24`, with `dim(V)=6`,

and an S4 coordinate action.  Determine the first **actual** B4-stable chief
factors that the accepted four-deletion/core data justify.  Do not silently
replace the full action by a coordinate permutation: bind every action matrix
to an existing frozen artifact or report the missing action map.

If the action is sufficiently pinned, compute over F2:

1. an invariant-subspace/composition series of the 24-dimensional module;
2. factor dimensions, multiplicities, and action kernels/orders;
3. whether the expected permutation-module pattern `6,12,6` is correct or
   fails once the internal V action is included;
4. the exact norm annihilator condition `S_n(T)=0` for every relevant action
   class, and the smallest uniform exponents;
5. whether any resulting factor is already the full typed A.18 obstruction
   quotient needed to construct 325 ML lifts, rather than merely an ambient
   kernel factor.

Explain precisely how the answer would enter a minimal-bad-chief induction.
If the accepted data do not pin the B4 action or obstruction comparison,
identify the smallest missing finite artifact/map; do not guess it.

## Deliverable and discipline

Write only `sol/luna_reply_157cb_v4_chief_factors.md`, ending with
`V4_CHIEF_FACTORS_READY` or `V4_CHIEF_FACTORS_BLOCKED`.  Lightweight exact
Python linear algebra is allowed, but create no script/cert in the repository.
Do not run GAP, heavy local enumeration, Git, or GHA.

# Luna task 157at — C2^6 action and norm-exponent profile

## Role and scope

Act as Luna.  Use only existing Phase-2b source/checker artifacts and bounded
Python/finite permutation-linear algebra; do not run GAP, git, push, or GHA.
Do not change existing artifacts.  Write only
`sol/luna_reply_157at_c2six_action_norm_profile.md`.

## Objective

Test Sol's concrete hypothesis that the nearest first chief factor is the
irreducible `V=C2^6` in `PerfectGroup(32256,2)` and that short source-dependent
norm exponents are chiefly among `{2,3,4,7,9}`, with safe fallbacks
`{2,4,6,14,18}`.

1. Bind and recheck the existing Phase-2b producer/checker receipts and hashes.
   Reconstruct `V` losslessly as the 64-element normal elementary-abelian
   kernel of `E -> PSL(2,8)` without importing producer helper logic when an
   independent standard-library reconstruction is possible.
2. For every one of the 432 settled marked `E` shadow automorphisms, compute
   the induced `F2`-linear operator on `V`.  Canonicalize a basis and emit the
   exact histogram of operator order, fixed-space dimension, Jordan/minimal
   polynomial data, and multiplicity.
3. For each distinct operator `T`, compute the smallest positive `n` with
   `S_n(T)=I+T+...+T^(n-1)=0` as an operator, and verify the universal fallback
   `n=2*ord(T)`.  Separately report cases where `S_n(T)` is nonzero but has a
   large kernel, since an actual obstruction vector beta may admit a smaller
   exponent.
4. Relate the 432 source actions to the 54 target `PSL(2,8)` shadow keys and,
   where the artifact binding is lossless, to the 972 D972 roof keys.  Report
   whether multiple E lifts of one target induce different operators on V.
5. Adjudicate the proposed exponent lists.  State the exact observed minimal
   operator-annihilating set and any missing orders.  Do not assume the future
   full A.18 obstruction quotient is V: explain precisely what survives and
   what may change when passing to its five-coface subquotient.
6. Include reproduction commands, raw integer histograms, digests, and a
   fail-closed verdict:
   - `C2SIX_SHORT_NORM_PROFILE_CONFIRMED`
   - `C2SIX_SHORT_NORM_PROFILE_REVISED: <exact set>`
   - `C2SIX_ACTION_BINDING_INSUFFICIENT: <minimal missing datum>`

This is a structural input to POWER_325, not a B4 lift and not an A/B result.


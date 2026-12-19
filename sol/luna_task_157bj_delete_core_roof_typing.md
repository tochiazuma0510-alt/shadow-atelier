# Luna task 157bj — four-deletion core roof typing

You are Luna, acting as an adversarial mathematical auditor.  Do not run local
GAP, git, push, GHA, or edit implementation.  Write only
`sol/luna_reply_157bj_delete_core_roof_typing.md`.

## Objective

Close or refute the exact B4/PB3 typing bridge for the four-deletion cores.
Read the primary formulas/page images in `papers/2008.00066-what-are-gt-shadows.pdf`,
the pinned definitions/certificates of `N_E`, `N_P`, `K^(9)`, and
`M=K^(9) intersect N_P`, and replies 157ax, 157ba, 157bb, 157bd.  The parent
will separately audit your proof.

For a B3-normal finite-index subgroup `N <= PB3`, put

    C_N = intersection_{i=1}^4 d_i^{-1}(N) <= PB4,

with the ordered deletion maps used in 157bb.

## Required decisions

1. Give a complete proof (not a citation shortcut) that `C_N` is B4-normal
   and finite index.  Track the deleted-strand permutation and the induced B3
   conjugator.
2. Using the exact deletion naturality established in 157bb, prove or refute:
   if `N` is isolated in the B3 charming groupoid, then `C_N` is isolated in
   the B4 charming groupoid.  Fix quotient/domain notation carefully and do
   not assume the joint deletion map is onto.
3. Compute the induced subgroup `(C_N)_PB3` in the precise sense of 2008
   (2.4), not by analogy.  Decide losslessly whether it equals `N` for each of
   `N_E`, `N_P`, and `M`.  In particular, explicitly evaluate the three
   nontrivial deletion-to-PB2 conditions on an arbitrary element of `N`; use
   the marked quotient data and `N_ord`, rather than assuming they vanish.
4. If `(C_M)_PB3=M`, prove that the reduction map from the isolated B4 object
   `C_M` lands on the canonical 972 roof `X=GT^heart(M)` with the exact same
   `(m,f)` keys.  If equality fails, identify the exact smaller induced PB3
   subgroup and whether a modified core (for example adjoining the required
   PB2 kernels before core formation) repairs it without destroying the
   `C2^24` section.
5. Audit all prerequisite isolation claims for `N_E`, `N_P`, `K^(9)`, and M.
   Distinguish paper-proof/cross-checked/candidate grades.  Do not silently
   promote normality or complete finite enumeration to isolation.
6. State the exact consequence for the chain
   `K0=C_E intersect C_M <= C_M <= C_P`, including which objects are isolated,
   which induced PB3 roof each has, and whether this is now a typed first
   chief-cell input for the 325/B4-B route.  Do not claim 325 lifts or B4-B.

End with exactly one token:

- `DELETE_CORE_ROOF_TYPING_PASS`
- `DELETE_CORE_ROOF_TYPING_NEEDS_<short_reason>`
- `DELETE_CORE_ROOF_TYPING_REFUTED_<short_reason>`

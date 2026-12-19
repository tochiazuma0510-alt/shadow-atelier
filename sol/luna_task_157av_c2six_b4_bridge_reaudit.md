# Luna task 157av — hostile audit of the proposed C2^6 B4 bridge

## Scope

Act as an independent Luna mathematical auditor.  Read
`sol/luna_reply_157as_c2six_b4_chief_bridge.md` and all primary pages/artifacts
it cites in full.  Inspect the paper PDF by page image.  Do not run GAP, git,
push, or GHA.  Modify only
`sol/luna_reply_157av_c2six_b4_bridge_reaudit.md`.

## Required gates

1. Verify the direction and exact generator formulas of all five A.18 maps.
   Check whether the proposed forget-strand map `PB4 -> E/P` is actually the
   construction supplied by the cited proposition and whether its assignments
   satisfy the complete PB4 relations.
2. Verify `L_E<=L_P`, `L_P/L_E ~= V`, the S4-core definitions, and the claimed
   injection `C_P/C_E -> product_{S4} V_s`.  Check every normality, kernel,
   ambient-group, and equivariance step.  Determine whether the quotient can
   be zero and whether a nonzero chief section follows from existing data.
3. Audit isolated typing.  Decide exactly which part follows from the paper's
   isolatedization/intersection propositions and which part is a new finite
   computation.  Reject a use of “core” that guarantees B4-normality but not
   isolatedness.
4. Audit the A.18 complex.  Distinguish five coface occurrences in one
   pentagon relation from five independent residual equations.  Check the
   domains/codomains of d0,d1,d2, the quotient containing beta, the conjugation
   orientation, and whether the crossed-cocycle power law is justified for
   this full typed obstruction rather than only a guessed linearization.
5. Decide whether the stated “one missing lemma” is genuinely smaller than
   the desired first-chief lifting theorem or circularly assumes typed ML(K)
   lift equivalence.  Replace it by the smallest noncircular list of finite
   lemmas/computations if possible.
6. Adjudicate the exponent statements `{2,3,4,7,9}` and
   `{2,4,6,14,18}` only under actually established action-order hypotheses.

Return exactly one verdict:

- `PASS_C2SIX_B4_BRIDGE_REDUCTION`
- `REVISE_C2SIX_B4_BRIDGE: <minimal corrected theorem>`
- `BLOCKER_C2SIX_B4_BRIDGE: <fatal defect>`

No A/B conclusion is permitted.


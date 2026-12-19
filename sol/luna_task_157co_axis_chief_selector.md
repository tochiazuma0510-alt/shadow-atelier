# Luna task 157co — finite axis/chief selector for the B4-B induction

## Role and constraint

You are Luna.  Turn the now-fixed arithmetic-outside axis and the accepted
325/chief induction into an explicit finite selector.  Do not run GAP, Git,
GHA, or heavy/parallel local Python.  Small read-only JSON/table replays are
allowed.  Modify only this reply and, only if a complete bounded selector is
actually ready, the three optional versioned implementation files below.

## Fixed input

Use the accepted marked roof

```text
X = ((C9 x C9) semidirect C6) x C2,  |X|=972,
A <= I_K <= X,                       |A|=324.
```

The accepted field package gives full `C6 x C2` arithmetic projection and,
for `W=A intersect (C9 x C9)`, order 27 with both C9 projections onto.  Hence
`W/3V` is one of the two non-axis lines and the pure axis `e1=(1,0)` is outside
`A` independent of the sign.  The exact canonical target is frozen tuple
zero-based row 18 / one-based row 19:

```text
[0, [[2,0],[7,0],[0,0]], [1,2,3,4,5,6,7,8,9]]
```

with the exact word already recorded in reply 157cl.

The conditional theorem is accepted: 325 distinct actual typed lifts at each
isolated chief stage force the reduction image to be all 972; uniform
repetition over a cofinal isolated system and finite-fibre compactness gives
B4-B.  Do not re-audit that prime-index counting from scratch.

## Required mathematical/finite work

1. Reconstruct the index-three coset action from the marked semidirect
   product, allowing both Kummer-line signs and all complement twists.  Decide
   sign-independently the coset type of the pure axis and of `a*e1`, where `a`
   is any arithmetic element above a cyclotomic generator.  This is to supply
   the two moving-root types needed in characteristics 2 and 3 without a full
   324-row arithmetic table.
2. Specialize the chief-step norm/correction game to those two types.  For
   every elementary chief factor, give the exact finite selection rule for an
   arithmetic correction, root, exponent, and correction vector which both
   kills the complete literal typed obstruction and leaves an outside roof.
   Treat characteristic 2 and characteristic 3 separately; do not hide the
   p=3 lane behind prime-to-3 transfer.  Treat nonabelian chief factors by an
   ordered finite replay rule rather than a false linear norm.
3. Use the actual C2^6/C2^24 operator data and the exact row-19 binding to
   identify the first-stage operator/minimal polynomial/norm options.  Check
   whether an arithmetic correction can select a 3-prime-free annihilator in
   the p=2 lane, and whether the transposition-type moving seed permits an odd
   3-divisible annihilator in the p=3 lane.  Give exact finite tables/digests,
   not a generic existence slogan.
4. Replace any remaining existential choice by a complete finite enumeration
   contract: enumerate all relevant arithmetic corrections, chief correction
   vectors, and permitted exponents, replay both hexagons plus literal A.18
   five-coface pentagon, marking/onto/charming/heart, representative
   independence, and reduction.  State why acceptance is an actual `ML(K)`
   witness, not a necessary Magnus/Burau residual.
5. Give the uniform step lemma in a form applicable to every isolated
   refinement below M.  Use primary isolated cofinality/intersection facts to
   avoid demanding one preselected global chain if the full directed-system
   finite-intersection proof is cleaner.

The goal is either a proved uniform finite selector, or an implementation-ready
finite campaign whose exhaustive outcomes decide the remaining step.  Do not
call mapping/marking an open conceptual blocker: make it an explicit table or
finite replay field.

## Optional implementation files

Create these only if the selector is sufficiently specified to run and its
positive output is a sufficient typed lift certificate:

- `search/d972_b4_axis_chief_selector_v1.py`
- `search/check_d972_b4_axis_chief_selector_v1.py`
- `.github/workflows/d972-b4-axis-chief-selector-v1.yml`

Always write:

- `sol/luna_reply_157co_axis_chief_selector.md`

End with exactly one token:

- `AXIS_CHIEF_SELECTOR_READY`
- `AXIS_CHIEF_SELECTOR_NEEDS_FINITE_RUN`
- `AXIS_CHIEF_SELECTOR_BLOCKED`

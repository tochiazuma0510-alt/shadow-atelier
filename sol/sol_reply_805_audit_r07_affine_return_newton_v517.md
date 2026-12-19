# Sol Task805 — hostile audit of affine-return whole-point Newton v517

## Ruling

**FAIL as written.**  The group-side repair is correct.  For a right update
the returned correction really is

\[
 A_w(c)=w^{-1}\mathfrak r(c)\mathfrak r(w),
 \qquad \mathfrak r(wc)=wA_w(c),
\]

and on an elementary abelian active layer it has affine coordinate
\(\delta_r+\theta_{w,r}d\).  The average in v517, including coefficient two
and the ordered literal representative
\(c^{-1}A_w(c)^{-1}\), is also correct.  Conditional on that representative
being an element of the registered depth-filtered instruction source, the
depth-by-depth Newton argument retains the next return discrepancy and fixes
the defect found in v515.

The load-bearing failure is Lemma 1.1's passage from a **literal word known
to lie in the group kernel** to a **depth-\(r\), word-bearing record in
v504's pre-registered legal instruction source**.  V511 and v514 prove the
forward implication from an authenticated normal-relator DAG to a kernel
word and return an already authenticated tree.  They do not provide the
reverse, filtered, reduction-compatible lift for

\[
 \Delta_w=w^{-1}\mathfrak r(w)
\]

or for its product with the transported returned correction.  Calling the
lane “complete direct” assumes precisely that missing source-surjectivity.
Normality establishes membership in \(U\); it does not supply a normal-
relator decomposition, a depth-\(r\) source representative, or its side,
boundary, normalized and localization ancestry.  V504's
`PHYSICAL-JET-SATURATION` applies only after such a legal source record is
present and therefore cannot be invoked to create it.

This is not a defect in the affine formula, and v517 does not smuggle in a
preferred formation lane or a formal evaluated-state value.  The formula is
genuinely literal, and the formation sublane is correctly excluded.  The
remaining defect is nevertheless an actual source-membership/ancestry gate.
The paper theorem can be repaired finitely by adding an explicit
`AFFINE-RETURN-SOURCE-LIFT` ABI: for every compatible \(W_r,T_r\), it must
produce a compatible record in \(X^r\) materializing the displayed affine
partner, with all source tags, and it must retype the next discrepancy in
\(X^{r+1}\).  Discharging that ABI for the actual R07 owner requires a finite
normal-relator/source replay; it is not proved by v511/v514 alone.

## 1. Status of the commissioned chain

- V77 supplies the return anti-involution, return stability of the R07
  fibre, and a cofinal return-closed ladder.  Its midpoint is a statement in
  an abelian correction torsor; it does not supply a filtered instruction
  ancestry for a whole-point return difference.
- V400 proves that two actual points in one return-stable affine zero fibre
  have a fixed average.  It leaves the direct symmetric instruction image
  and its source legality open.
- V504 is usable exactly with the Task770 reading: its Newton theorem is
  conditional on an initial full path-bearing member and the actual,
  word-bearing `PHYSICAL-JET-SATURATION` ABI.  Its input at depth \(r\) is an
  element of the registered source \(X^r\), not merely a free word whose
  endpoint happens to lie in a depth-\(r\) group kernel.
- V511 proves
  \(\operatorname{Syn}(\mathcal R_n)\to U_n\).  A selected correction is
  thereby legal when its normal-relator leaves and ordered DAG are already
  retained.  It does not construct a typed inverse
  \(U_n\to\operatorname{Syn}(\mathcal R_n)\).
- V514 closes return on an existing source tree and materializes the
  characteristic-three average of two existing source trees.  It does not
  manufacture source ancestry for \(w^{-1}\mathfrak r(w)\).
- Task798 correctly identified the missing affine translation in v515.
  V517 fixes that algebraic omission, but not the source typing of the new
  translation term.

No initial A0 member, actual saturation receipt, preferred-formation
ancestry, compatible lift, fake certificate, or Ihara witness follows from
this chain.

## 2. Exact right-update formula

The two boxed formulas in v517 Section 1 are exact.  Anti-multiplicativity
gives

\[
 \mathfrak r(wc)=\mathfrak r(c)\mathfrak r(w)
 =w\bigl(w^{-1}\mathfrak r(c)\mathfrak r(w)\bigr).
\]

The involution calculation is also exact.  If \(A_w(c)=
w^{-1}\mathfrak r(c)\mathfrak r(w)\), then

\[
 \mathfrak r(A_w(c))=wc\mathfrak r(w)^{-1},
 \qquad A_w(A_w(c))=c.
\]

Thus it is an involution on every correction set which it preserves.  The
word “affine” is properly interpreted on the active abelian quotient; the
nonabelian map itself has an anti-homomorphic linear part.

Put

\[
 \Delta=w^{-1}\mathfrak r(w),
 \qquad \Theta(c)=w^{-1}\mathfrak r(c)w.
\]

Then the ordered factorization is

\[
 A_w(c)=\Theta(c)\Delta.
\]

More precisely than v517 records,

\[
 \Theta(\Delta)=\Delta^{-1},
 \qquad \Theta^2(c)=\Delta c\Delta^{-1}.
\]

Consequently, when \(c,\Delta\in C^r\), return and conjugation preserve the
filtration, and \(D_r=C^r/C^{r+1}\) is the stated abelian section, the
induced map is

\[
 A_{w,r}(d)=\delta_r+\theta_{w,r}d,
 \qquad \theta_{w,r}^2=1,
 \qquad \theta_{w,r}\delta_r=-\delta_r.
\]

There is no silent commutation of free words here: commutation is used only
after passage to \(D_r\).

## 3. Active-layer average and literal order

If \(d\) and \(A_{w,r}(d)\) are in the same affine zero fibre, linearity of
that one fibre gives

\[
 d_+^{\rm aff}
 =\frac12\bigl(d+\delta_r+\theta_{w,r}d\bigr).
\]

Using \(\theta^2=1\) and \(\theta\delta=-\delta\) gives

\[
 A_{w,r}(d_+^{\rm aff})=d_+^{\rm aff};
\]

averaging the two residual equations gives the same leading cancellation.
This is exactly the translation term omitted in v515.

Over \(\mathbf F_3\), \(1/2=2=-1\).  For the registered coefficient order
\((c,A_w(c))\), the word

\[
 c^{-1}A_w(c)^{-1}
\]

has active value

\[
 -d-A_{w,r}(d)=2\bigl(d+A_{w,r}(d)\bigr)
 =\frac12\bigl(d+A_{w,r}(d)\bigr).
\]

The displayed order is correct.  It must not be replaced by the inverse of
\(cA_w(c)\), whose two factors occur in the reverse order.  No exact
nonabelian equality with the additive average is asserted or needed.

## 4. Source-legality failure

V517 proves the following semantic group facts, assuming the advertised
return- and conjugation-stable group filtration:

\[
 \mathfrak r(c)\in U,
 \quad w^{-1}\mathfrak r(c)w\in U,
 \quad \Delta_w\in C^r\subseteq U,
 \quad A_w(c)\in C^r\subseteq U.
\]

If the side, normalization, boundary and localization conditions really are
translation conditions for one return-stable affine whole-point lane, the
difference between \(w\) and \(\mathfrak r(wc)\) has those semantic zero
conditions as well.  This part of Lemma 1.1 is sound at the value level.

What does not follow is a record

\[
 \widehat T_r\in X^r,
 \qquad m(\widehat T_r)=A_{w_r}(c_r),
\]

with the registered relative, side, boundary, normalized, localization and
reduction ancestry.  In particular, the literal expression
\(W_r^{-1}\mathfrak r(W_r)\) contains no normal-relator decomposition merely
because its evaluated coarse value is one.  Even an abstract normal-closure
existence statement would not by itself give the required depth-filtered and
compatible typed DAG.  This is the same source/value distinction enforced
by Task778.

Section 5's finite SLP is therefore a valid ambient free-word compiler, but
it is not yet a compiler into v504's legal source.  Treating
`AffineReturnPartner(W_r,T_r)` as a new legal source node without a source
expansion would repeat the forbidden move at a different target.  Unlike
v505, its word value is literal rather than formally assigned, so the repair
is smaller; nevertheless its **source type and filtration type** remain to
be proved.

The smallest adequate repair is one of the following equivalent explicit
premises.

1. Supply, at every depth, a compatible typed DAG for \(\Delta_r\) in
   \(X^r\), and prove that return, conjugation by \(W_r\), ordered product
   and inverse construct \(\widehat T_r,E_r\) in the same owner, including
   the promotion of the next discrepancy to \(X^{r+1}\).
2. Register a finite `AFFINE-RETURN-SOURCE-LIFT` constructor and prove its
   expansion into the pre-existing normal-relator grammar, with literal word
   equality, all source tags, depth, and reduction naturality.

For the actual R07 owner, either formulation is a finite source-membership
and ancestry replay.  It is not supplied by group normality and is not the
preferred-formation condition.  The preferred formation lane remains, as
v517 says, a separate stronger gate.

## 5. Theorem 3.1 depth by depth

After adding the missing source-lift premise, the induction is correct.

At the base, v77 gives that \(w_0\) and \(\mathfrak r(w_0)\) have the same
coarse R07 value, hence \(\Delta_0\) lies in the initial **group** relative
kernel.  It does not give the missing typed source record, so it does not
repair Lemma 1.1 by itself.

At depth \(r\), the ordinary v504 correction makes \(w_rc_r\) a solution
modulo \(C^{r+1}\).  Stability of the exact truncated solution locus and
the exact identity

\[
 \mathfrak r(w_rc_r)=w_rA_{w_r}(c_r)
\]

make the returned whole point a second actual solution in the same
truncated fibre.  Their active-layer average cancels the same leading
residual.  Once its record \(E_r\in X^r\) is legal, v504 Lemma 4.1 applies
to its exact literal materialization and puts the nonlinear Taylor remainder
one depth deeper.

Affine fixedness of the active class gives the exact useful expression

\[
 \Delta_{r+1}
 =(w_re_r)^{-1}\mathfrak r(w_re_r)
 =e_r^{-1}A_{w_r}(e_r)\in C^{r+1}.
\]

Thus the next translation is retained rather than discarded.  This fixes
the failed v515 induction invariant.

If the new source constructors commute with every registered reduction,
the ordinary compatible histories induce compatible partner and average
histories.  Since \(e_r\in C^r\), the products are Cauchy under v504's
unchanged materialization hypothesis.  In every fixed quotient both the
residual and \(\Delta_r\) eventually vanish; continuity, cofinality and
separatedness then give zero residual and exact return fixedness in the
limit.  No additional flaw occurs in this topological last step.

As written, however, Theorem 3.1 invokes v504 before its new correction has
been shown to be an element of v504's domain.  Hence the otherwise correct
induction is only conditional on an omitted actual source premise.

## 6. Exact claim boundary

There is no second **symmetric residual-image solve** once all of the
following are present: an ordinary actual member, return stability of the
actual truncated fibre, and a legal same-owner affine-partner source lift.
The second solution and its fixed average are then forced and the residual
cancellation is obtained by linear averaging.

V517 nevertheless hides new physical/source membership in the affine-
partner step.  Replaying the returned whole point as an ambient literal word
is not enough; its depth-filtered legal instruction ancestry must be
supplied.  Therefore “NO SECOND SYMMETRIC MEMBERSHIP SOLVE” is safe only
conditional on `AFFINE-RETURN-SOURCE-LIFT`, not paper-closed from v511/v514.
This gate is structural/source-side rather than a second solve against the
same target residual.

Nothing in v517 promotes the initial A0 member, actual
`PHYSICAL-JET-SATURATION`, preferred formation ancestry, compatible lift,
fake status, or Ihara status.

## 7. Terminal ruling

SMALLEST_LOAD_BEARING_DEFECT=MISSING_DEPTH_FILTERED_SAME_OWNER_SOURCE_LIFT_FOR_DELTA_W_AND_AFFINE_PARTNER
DEFECT_CLASS=ACTUAL_SOURCE_MEMBERSHIP_AND_ANCESTRY_GATE;FINITE_PAPER_REPAIR_IS_TO_ADD_IT_AS_AN_EXPLICIT_ABI_PREMISE
SEPARATE_SYMMETRIC_MEMBERSHIP_SEARCH_REQUIRED=conditional
INITIAL_A0=OPEN
PHYSICAL_JET_SATURATION=OPEN
COMPATIBLE_LIFT/FAKE/IHARA=NOT_CLAIMED
verified=false
VERDICT=FAIL_AFFINE_RETURN_NEWTON_V517

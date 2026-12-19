# Sol Task798 — hostile audit of return-fixed Newton v515

## Ruling

**FAIL as written.**  Lemma 1.1 is correct for the one affine fibre which it
states, and v514's characteristic-three word represents the advertised
average in the active elementary layer.  Proposition 3.1 also proves the
needed filtered *coverage* once its pointwise fibre hypothesis is imposed at
every depth.  The fatal gap is Theorem 4.1: a partial word fixed only modulo
the already settled filtration need not be a fixed base in the next active
affine quotient.  Its return has a translation term.  V515 averages
(t_r) with \(\theta t_r\) and omits that term, even though Section 2
explicitly permits the literal correction to create a deeper nonabelian
return defect.

Thus a one-time sentence that the base is a chosen return midpoint does not
justify the repeated use of Lemma 1.1.  Either a new midpoint must be made at
each active depth, or the affine translation must be included directly in
the averaged correction.  This is a finite paper repair and does not create
a second membership search, but it is load-bearing and is absent from v515.

I treated v504 only as the conditional theorem accepted by Task770:
`PHYSICAL-JET-SATURATION` and the initial full path-bearing member remain
open.  I did not use the formal remainder-owner construction rejected in
Task778 as a materialization theorem.

## 1. Status of the cited chain

The usable implications from the commissioned chain are the following.

- V77 supplies the affine midpoint at one return-closed abelian edge and the
  cofinal return-closed tower.  It also fixes the fact that literal return is
  order reversing.
- V400 proves averaging on one actual return-stable solution fibre.  It does
  not prove an arbitrary symmetric physical-image equality.
- V504 proves its Newton implication only under its actual, word-bearing
  `PHYSICAL-JET-SATURATION` ABI and initial-member premise.  Task770 accepts
  exactly that conditional theorem.
- V514 supplies a literal same-normal-kernel representative for a returned
  elementary-layer average.  It does not prove the physical image equality
  or the v504 saturation ABI.
- Task778 forbids repairing a missing source preimage by naming a formal
  evaluated-state or remainder constructor.  Any midpoint/return-defect term
  used below must therefore compile to an existing literal legal word in the
  same owner.

V515 respects the first four boundaries in its status paragraphs.  Its error
is in composing the correct one-layer statements into the all-depth claim.

## 2. Lemma 1.1

Lemma 1.1 passes exactly as restricted.  If

\[
 F(a_++d)=0,
 \qquad R(a_++d)=a_++\theta d,
\]

then intrinsic stability of the zero set gives

\[
 F(a_++\theta d)=0.
\]

Using the *same* affine formula
\(F(a_++x)=\beta_++Bx\) at those two points gives
\(B\theta d=-\beta_+\).  No action on the residual target and no
identity (B\theta=\theta_QB) is needed.  Linearity then gives

\[
 B\frac{d+\theta d}{2}=-\beta_+,
 \qquad
 \theta\frac{d+\theta d}{2}=\frac{d+\theta d}{2}.
\]

Consequently (1.7) is valid for the distinguished target
(-\beta_+), equivalently for this one return-stable zero fibre.  It is not
an equality (B(D)=B(D^+)), nor a statement about fibres over arbitrary
target vectors.  V515's sentence following (1.7) makes the required
restriction.

## 3. Literal materialization (2.1)

The active-layer calculation passes, with the following exact reading.
Over \(\mathbf F_3\),

\[
 \frac12=2=-1.
\]

For the registered coefficient order ((T,\mathfrak rT)), applying
coefficient (2) to each term therefore gives

\[
 m(T)^{-1}m(\mathfrak rT)^{-1}.
\]

This is not notation for
((m(T)m(\mathfrak rT))^{-1}), whose literal factor order would be reversed.
In the abelian exponent-three layer, the displayed word has value

\[
 -d-\theta d=2(d+\theta d)=\frac12(d+\theta d),
\]

so v515 uses the correct inverse convention and the correct registered
factor order.

Both factors are in the accumulated normal kernel, hence so is their ordered
product.  Inversion and return preserve the vanishing of the normalized
exponent (only preservation of the zero locus is required), so normalized
zero is retained.  Literal return, inverse, multiplication, and evaluation
commute with the registered reductions; consequently a compatible history
(T) gives a compatible history of these active-layer values.

This proves no nonabelian free-word equality.  In particular, after the
correction is multiplied on the chosen side of a noncommutative base word,
return reverses that product.  V515 correctly limits (2.1) to equality in the
active elementary layer and allows the discrepancy to occur one level
deeper.  That allowed discrepancy is precisely what its Newton induction
then fails to carry.

There is also a necessary typing convention: the \(\theta\) in Lemma 1.1
must be the linear part of return in the correction coordinate at the chosen
base, and \(\mathfrak rT\) must evaluate to that same \(\theta d\).  For a
right-multiplicative correction this may include transport/conjugation by the
base.  Raw return of an isolated kernel word may not silently be substituted
for this base-dependent correction involution.

## 4. Proposition 3.1

The exact hypothesis is fibrewise invariance

\[
 q^{-1}(c)\text{ is }\theta_U\text{-stable},
 \quad\text{i.e.}\quad
 q(u)=c\Longrightarrow q(\theta_Uu)=c,
\]

for every selected \(c\) and every depth at which the proposition is used.
Stability of one zero locus does not imply this for arbitrary targets.  For
example, with (q=1) and \(\theta_U=-1\), the zero fibre is stable but the
fibre over a nonzero (c) is not.  For the Newton cancellation target
(c=-\beta_+), (3.1) does follow from return stability of the corresponding
truncated zero fibre **when the correction affine space has already been
centred at a fixed base**.

Subject to (3.1), \(\theta_U(\mathcal F^rU)=\mathcal F^rU\), and
invertibility of (2), the proof of the coverage inclusion is correct:

\[
 \mathcal F^rC^+\subseteq q(\mathcal F^rU)
 \Longrightarrow
 \mathcal F^rC^+\subseteq q(\mathcal F^rU^+).
\]

The final equality sentence needs one additional containment.  From coverage
alone one cannot conclude
\(q(\mathcal F^rU^+)=\mathcal F^rC^+\), because fixed instructions
may have images outside the selected roster.  One must either assume

\[
 q(\mathcal F^rU^+)\subseteq\mathcal F^rC^+,
\]

or state surjectivity after restricting the domain to
\(q^{-1}(C^+)\cap U^+\).  The inclusion already proved is sufficient for
the class-specific Newton choice.

For the assertions about strict sections and closed sources, v515 must also
carry the relevant v504 topology explicitly: \(\theta_U\) is continuous,
the filtration is invariant, (U) is Hausdorff linearly compact with finite
grades, (q) is continuous and filtered, and (C^+) is closed in a
Hausdorff target.  Then (U^+=\ker(\theta_U-1)) is closed, its filtered pieces
are linearly compact, their images are closed, and averaging a continuous
filtered ordinary section gives a continuous filtered fixed section.  The
words “complete return-closed” alone do not state all of these facts.

## 5. Theorem 4.1: the failed induction

Let (a_r) be the current partial point.  Being return-fixed only modulo the
already settled depth means that, in the next active correction quotient,
return generally has the affine form

\[
 R(a_r+d)=a_r+\delta_r+\theta_r d,
 \qquad
 \delta_r=R(a_r)-a_r.
 \tag{A}
\]

The class \(\delta_r\) can be nonzero in that active grade.  If an ordinary
correction (d_r) makes (a_r+d_r) a truncated solution, return stability
says that the returned truncated solution has correction coordinate

\[
 \delta_r+\theta_r d_r,
\]

not merely \(\theta_r d_r\).  The fixed cancelling midpoint is therefore

\[
 \boxed{
 d_{r,+}
   =\frac12\bigl(d_r+\delta_r+\theta_r d_r\bigr)
   =\frac12\delta_r+\frac12(d_r+\theta_r d_r).}
 \tag{B}
\]

Indeed, involutivity gives
\(\theta_r\delta_r=-\delta_r\), and (B) satisfies
\(\delta_r+\theta_rd_{r,+}=d_{r,+}\).  Because it is the average of
two points in the same affine truncated zero fibre, it also cancels the same
leading residual.

V515 (4.1) is (B) only under the stronger condition
(delta_r=0) in the active quotient.  The induction hypothesis in lines
169--182 supplies no such condition.  Worse, lines 101--103 expressly allow
the materialized nonabelian correction to differ from its return at the next
filtration level.  That difference is the next \(\delta_{r+1}\).  Saying
“repeat” discards it rather than deferring it.

The proof sentence “the base is the chosen return midpoint” repairs at most
the initial layer.  If it is intended to choose a fresh midpoint at every
stage, then that base change, its change of residual, its legal literal word,
and its compatibility must appear before invoking v504 at the new base.
Choosing all later bases in advance as the unknown fixed branch would instead
be circular.

Once the correct (B) is in the legal depth-(r) source and cancels the leading
residual, v504's Taylor factorization does put the exact nonlinear remainder
one depth deeper.  Thus v504 is not the failed step.  The failure is the
unproved passage from the current partial word to a fixed-base affine fibre
to which Lemma 1.1 applies.  Without that passage, neither fixedness through
the active quotient nor fixedness of the inverse-limit word follows, even
though the residual can still converge to zero.

For a right update (w\,c), the literal returned point is

\[
 R(wc)=R(c)R(w),
\]

so its correction coordinate relative to (w) is
\(w^{-1}R(c)R(w)\).  The repair must authenticate this whole affine
partner (equivalently its base-transported linear part and its
\(\delta_r\) term), with the actual chosen update side.  V514's raw pair
\(T,\mathfrak rT\) alone does not state that side/base bridge.

## 6. Effect on the symmetric membership question

V515 does more than restate an open equality at one correctly centred fibre:
Lemma 1.1 proves that an ordinary actual solution in that return-stable fibre
has a fixed solution, and v514 gives its active-layer word representative.
No second linear membership search is needed there.

The all-depth conclusion is conditional on repairing (A)--(B), authenticating
the affine partner in the same word owner, and retaining the pointwise
truncated-fibre stability at every depth.  Those are structural/legality
checks, not a new search for a symmetric preimage.  Until they are stated and
proved, however, v515 cannot label the global symmetric search as
unconditionally “NOT REQUIRED.”

Nothing here promotes the initial A0 member, the actual
`PHYSICAL-JET-SATURATION` replay, a compatible R07 lift, fake, or Ihara.  In
particular, Task778 prevents the missing affine-partner word from being
supplied by a formal evaluated-state node.

## 7. Smallest finite paper repair

1. Replace the Newton invariant by the explicit pair
   \(\Phi(a_r)\in N_r\) and
   \(R(a_r)\equiv a_r\pmod{\mathcal F^r}\), write the induced affine
   return (A) on every active grade, and use (B), not (4.1).
2. Define the literal same-owner instruction for the returned *whole-point*
   correction on the registered multiplication side.  Prove that its value
   is \(\delta_r+\theta_rd_r\), that \(\delta_r\) lies in the same
   legal relative/side/normalized depth-(r) source, and that this constructor
   commutes with every reduction.  It must compile from pre-existing literal
   kernel operations, not be introduced as a formal remainder value.
3. Apply the truncated zero-locus stability to the two whole points, average
   them, and then invoke v504's already conditional Taylor estimate.  This
   establishes both residual depth (r+1) and return fixedness modulo depth
   (r+1).  Reduction compatibility then gives the Cauchy fixed inverse-limit
   word.
4. In Proposition 3.1, state fibre stability for each selected (c), add
   continuity/filteredness of \(\theta_U\) and (q), and either add the
   reverse image containment or weaken the equality sentence to filtered
   surjectivity onto (C^+).

These changes are finite and preserve the intended conditional conclusion:
after an actual unsymmetrized member and the genuine v504 saturation ABI are
available, return symmetry introduces no independent membership solve.

SEPARATE_SYMMETRIC_MEMBERSHIP_SEARCH_REQUIRED=conditional

verified=false

VERDICT=FAIL_RETURN_FIXED_NEWTON_V515

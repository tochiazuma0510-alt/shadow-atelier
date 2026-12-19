# R07 return-fixed Newton lift has no extra image obstruction v515

Author: root Sol / 2026-09-04

Status: paper corollary of v77, v400, v504 and v514. It proves that return
symmetry does not impose a second membership problem after an ordinary actual
correction has been obtained. At every elementary layer an arbitrary actual
solution can be averaged with its returned solution, and v514 materializes
that average in the same normal-kernel word owner. Applied successively, this
gives a return-fixed compatible Newton branch whenever the unsymmetrized v504
premises hold. It does not prove the initial A0 member or
`PHYSICAL-JET-SATURATION`, and declares no compatible R07 lift, fake or Ihara
witness. `verified=false`.

## 1. The layerwise statement needs only the solution locus

Work over (k=\mathbf F_3). At one return-closed elementary layer let

\[
 \mathcal A=a_++D,qquad R(a_++d)=a_++\theta d,qquad \theta^2=1,
                                                               \tag{1.1}
\]

where (D) already contains the relative, side, boundary, normalized and
localization conditions imposed on the correction. Let the complete actual
residual be

\[
 F(a_++d)=\beta_++Bd.                                  \tag{1.2}
\]

As in v400, do not postulate an action on the eleven-occurrence target. The
only return hypothesis is the intrinsic equality

\[
 R(F^{-1}(0))=F^{-1}(0).                                \tag{1.3}
\]

### Lemma 1.1 (NO SECOND FIXED-IMAGE TEST)

If (d\in D) satisfies

\[
 Bd=-\beta_+,                                           \tag{1.4}
\]

then

\[
 d_+=\frac12(d+\theta d)=2(d+\theta d)                 \tag{1.5}
\]

belongs to (D^+=\ker(\theta-1)) and satisfies

\[
 \boxed{Bd_+=-\beta_+.}                                 \tag{1.6}
\]

Consequently

\[
 \boxed{
 -\beta_+\in B(D)\quad\Longleftrightarrow\quad
 -\beta_+\in B(D^+).}                                  \tag{1.7}
\]

for this actual return-stable solution fibre.

#### Proof

Equation (1.4) says (a_++d\in F^{-1}(0)). By (1.3), its return
(a_++\theta d) is also a zero, and (1.2) gives
(B\theta d=-\beta_+). Averaging the two equalities gives (1.6), while
(\theta d_+=d_+). The reverse implication in (1.7) is inclusion
(D^+\subseteq D). \(\square\)

This is v400's orbit-doubling argument stated as an image comparison. It does
not use (B\theta=\theta_QB), value/connection parity, or a common action on
the eleven occurrences.

## 2. The average has a literal relative word

Let (T) be a word-bearing instruction for (d) in the return-closed normal
kernel owner of v514. Its returned instruction represents (\theta d). In
the elementary exponent-three layer, the fixed average (1.5) is represented
by the explicit ordered word

\[
 \boxed{
 \operatorname{Mat}(T_+)
 =\operatorname{Mat}(T)^{-1}
  \operatorname{Mat}(\mathfrak rT)^{-1}.}               \tag{2.1}
\]

V514 proves that (2.1) remains in the same accumulated kernel, has the same
normalized-zero property when (T) does, and commutes with every registered
reduction. Thus Lemma 1.1 is not merely a vector-space averaging argument: it
returns one explicit normal-closure SLP with the two source ancestries
((T,\mathfrak rT)).

The nonabelian word (2.1) need only represent (1.5) in the active elementary
layer. Any deeper difference belongs to the next filtration and is handled by
the next Newton step; no false equality of free words is asserted.

## 3. Strict fixed cover follows from ordinary cover

Let (U) be a complete return-closed word-bearing instruction source with
filtration \(\mathcal F^rU\), and let (C^+) be a closed filtered roster of
return-fixed actual defects. Write (q=Be) for the actual instruction map.
Assume, for (c\in\mathcal F^rC^+), the solution-fibre return property

\[
 q(u)=c\quad\Longrightarrow\quad q(\theta_Uu)=c.        \tag{3.1}
\]

This is equivalently the diagonal part of v400's orbit-doubled map; it does
not require an independently serialized target involution.

### Proposition 3.1 (ORDINARY STRICT COVER IMPLIES FIXED STRICT COVER)

If

\[
 \mathcal F^rC^+\subseteq q(\mathcal F^rU)
 \quad\text{for every }r,                               \tag{3.2}
\]

then

\[
 \boxed{
 \mathcal F^rC^+\subseteq
 q(\mathcal F^rU^+)\quad\text{for every }r,}            \tag{3.3}
\]

where (U^+=\ker(\theta_U-1)). If (3.2) is equality onto the selected
class target, so is (3.3).

#### Proof

Choose (u\in\mathcal F^rU) with (q(u)=c). Return preserves filtration,
and (3.1) gives (q(\theta_Uu)=c). Hence

\[
 u_+=\frac12(u+\theta_Uu)\in\mathcal F^rU^+,
 \qquad q(u_+)=c.                                       \tag{3.4}
\]

This proves (3.3). The final assertion follows because the codomain was
already restricted to (C^+). \(\square\)

Therefore v400 condition (4.4) on the fixed source is not an additional
surjectivity computation once the ordinary class-specific strict cover and
return-stability are known. A filtered section may first be chosen on the
ordinary source and then averaged. Formula (2.1) keeps its values
word-bearing.

## 4. Return-fixed Newton induction

Use the return-closed cofinal pro-(3) tower of v77 and the depth filtration
of v504. Suppose the unsymmetrized hypotheses of v504 Theorem 6.1 hold:

1. one full path-bearing initial member;
2. the actual word-bearing `PHYSICAL-JET-SATURATION` ABI;
3. closed strict actual images and filtered sections;
4. compatible side/source conditions and Cauchy materialization; and
5. continuity and separation.

Assume additionally that return preserves the registered sources,
filtrations and exact truncated solution loci. Start at a partial word which
is return-fixed modulo the already settled depth. At depth (r), v504
provides some word-bearing correction class (t_r\in\mathcal F^rD/
\mathcal F^{r+1}D) which kills the current leading residual. Lemma 1.1 and
Section 2 replace it by the explicit fixed class

\[
 t_{r,+}=\frac12(t_r+\theta t_r),                       \tag{4.1}
\]

without changing the cancellation. The exact nonlinear remainder is still
one depth deeper by v504, and the corrected partial word is return-fixed
through depth (r). Repeat.

### Theorem 4.1 (RETURN-FIXED PHYSICAL-JET NEWTON LIFT)

Under the preceding hypotheses, the v504 Newton construction may be chosen
at every depth in the return-fixed source. Its correction SLPs are the
ordinary instruction and its returned instruction combined by (2.1), reduce
compatibly at every finite refinement, and their Cauchy product has zero
actual residual and is return-fixed in the inverse limit.

#### Proof

Induct on depth. The base is the chosen return midpoint. At the induction
step, v504 supplies an ordinary cancelling class; Lemma 1.1 supplies its
fixed average, and v514 supplies the same-owner literal materialization.
Reduction commutes with return and with the scalar (1/2), so the averaged
classes remain compatible. V504's Taylor estimate moves the new exact error
to the next depth. The partial products are Cauchy. At every fixed quotient,
later corrections vanish, so the limit is both a residual zero and a fixed
point there. Cofinality and separatedness give the two inverse-limit
equalities. \(\square\)

The theorem says neither that the unsymmetrized member exists nor that the
actual remainder source is saturated. It says that, once those real gates
are discharged, return symmetry cannot fail as a second independent image
obstruction.

## 5. Exact effect on the current frontier

At the first rung, an accepted A0 actual member (d) automatically produces
the fixed member (1.5)/(2.1); a second symmetric membership search is
unnecessary. At all later pro-(3) depths, an accepted ordinary
`PHYSICAL-JET-SATURATION` certificate automatically gives its return-fixed
version by Proposition 3.1 and Theorem 4.1. Direct replay of both words is
still the appropriate finite authentication, but it checks a derived
equality rather than a new existence problem.

```text
ORDINARY ACTUAL MEMBER => RETURN-FIXED ACTUAL MEMBER:    PAPER-CLOSED
LITERAL SAME-KERNEL RETURN AVERAGE:                      PAPER-CLOSED BY v514
ORDINARY STRICT COVER => FIXED STRICT COVER:             PAPER-CLOSED
UNSYMMETRIZED v504 LIFT => RETURN-FIXED v504 LIFT:       PAPER-CLOSED
SEPARATE SYMMETRIC MEMBERSHIP SEARCH:                    NOT REQUIRED
INITIAL UNSYMMETRIZED A0 MEMBER:                         OPEN / AUDIT-RUN TRACK
UNSYMMETRIZED PHYSICAL-JET SATURATION:                   OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:                      NOT CLAIMED
verified=false
```

`R07_RETURN_FIXED_NEWTON_NO_EXTRA_OBSTRUCTION_V515`


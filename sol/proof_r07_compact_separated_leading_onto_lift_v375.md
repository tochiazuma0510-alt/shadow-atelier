# R07 compact separated leading-onto lift v375

Author: Sol / 2026-08-30

Status: **REJECTED DRAFT; superseded by v376.**  The abstract compactness
idea is retained, but this draft mistypes the v369 source, uses an
unsupported comparison-map direction, and abbreviates a closed-span step.
Nothing in this draft is promoted.  The intended statement was: a
continuous map of compact completed modules which is onto modulo the closed
relative augmentation ideal is already onto, and is automatically strict at
every ideal depth, provided only that the target is separated.  No finite
generation, projectivity, free target or continuous section is needed.  On
the enriched R07 lane, separation follows from its finite relative
(3)-group quotients.  The physical leading quotient and its actual onto
calculation, together with the intrinsic nonlinear remainder law, remain
open.  No compatible lift, fake certificate or Ihara witness is declared.
`verified=false`.

## 1. Closed ideal powers on compact modules

Let \(\Lambda\) be a compact Hausdorff topological ring and let
\(J\triangleleft\Lambda\) be a closed two-sided ideal.  For a compact
Hausdorff left \(\Lambda\)-module \(M\), write

\[
 J^nM=overline{\langle j_1\cdots j_n m:
             j_i\in J,\ m\in M\rangle}.
\tag{1.1}
\]

All ideal powers in this note have the closed meaning (1.1).  Say that
\(M\) is \(J\)-separated when

\[
 \bigcap_{n\geq0}J^nM=0.
\tag{1.2}
\]

If \(f:M\to N\) is continuous and \(\Lambda\)-linear, compactness makes
\(f(M)\) and every \(f(J^nM)\) compact, hence closed in the Hausdorff
target.

### Lemma 1.1 (ITERATED LEADING DENSITY)

Suppose

\[
 N=f(M)+JN.
\tag{1.3}
\]

Then for every \(n\geq1\),

\[
 \boxed{N=f(M)+J^nN.}
\tag{1.4}
\]

#### Proof

Assume \(N=f(M)+J^nN\).  By (1.3), every algebraic generator
\(j_1\cdots j_n y\) of \(J^nN\) can be written, after writing
\(y=f(x)+jz\), as an element of

\[
 J^nf(M)+J^{n+1}N\subseteq f(M)+J^{n+1}N.
\tag{1.5}
\]

The sum on the right is the image of the compact set
\(M\times J^{n+1}N\) under addition after \(f\), hence is closed.  It
therefore contains the closure of all generators of \(J^nN\).  This proves
the induction step, and (1.3) starts the induction. \(\square\)

## 2. Compact leading onto implies a strict epimorphism

### Theorem 2.1 (COMPACT SEPARATED LEADING-ONTO LIFT)

Let \(M,N\) be compact Hausdorff \(\Lambda\)-modules, let \(N\) be
\(J\)-separated, and let \(f:M\to N\) be continuous and
\(\Lambda\)-linear.  If the leading map

\[
 \bar f:M/JM\longrightarrow N/JN
\tag{2.1}
\]

is onto, then

\[
 \boxed{f(M)=N}
\tag{2.2}
\]

and, for every \(n\geq0\),

\[
 \boxed{f(J^nM)=J^nN.}
\tag{2.3}
\]

Thus \(f\) is strict for the closed \(J\)-adic filtrations.  The conclusion
does not assert that \(f\) has a continuous linear section.

#### Proof

Surjectivity of (2.1) is exactly (1.3).  Fix \(y\in N\).  By Lemma 1.1,
the sets

\[
 S_n=f(M)\cap(y+J^nN)
\tag{2.4}
\]

are nonempty.  They are closed subsets of the compact set \(f(M)\), and
they are nested.  Their intersection is therefore nonempty.  If
\(z\in\bigcap_nS_n\), then

\[
 y-z\in\bigcap_nJ^nN=0.
\tag{2.5}
\]

Hence \(y=z\in f(M)\), proving (2.2).

Linearity gives \(f(J^nM)\subseteq J^nf(M)=J^nN\).  Conversely, the
algebraic products \(j_1\cdots j_nf(x)\) lie in \(f(J^nM)\) by
linearity.  Their span is dense in \(J^nN\) by (1.1) and (2.2), while
\(f(J^nM)\) is compact and therefore closed.  This proves the reverse
inclusion and (2.3). \(\square\)

### Corollary 2.2 (DEPTHWISE PREIMAGES WITHOUT A SECTION)

Under Theorem 2.1, every \(z_n\in J^nN\) has at least one preimage

\[
 x_n\in J^nM,
 \qquad f(x_n)=z_n.
\tag{2.6}
\]

The choices for different \(n\) need not form a global section.  A Newton
recursion which materializes only the one value requested at depth \(n\)
therefore needs no projective target and no continuous splitting.

## 3. Separation from finite relative pro-three images

The separation hypothesis has a direct finite-state criterion suited to the
registered lane.

### Lemma 3.1 (FINITE RELATIVE-P SEPARATION)

Let

\[
 \Gamma=\varprojlim_i\Gamma_i,
 \qquad P=\varprojlim_iP_i\triangleleft\Gamma,
\tag{3.1}
\]

where every \(P_i\) is a finite \(p\)-group.  Put

\[
 \Lambda=\mathbf F_p[[\Gamma]],
 \qquad J=\ker(\Lambda\to\mathbf F_p[[\Gamma/P]]).
\tag{3.2}
\]

Let \(N=\varprojlim_iN_i\) be a compact module whose finite coordinates are
finite \(\mathbf F_p[\Gamma_i]\)-modules and whose action maps are the
registered reductions.  Then

\[
 \boxed{\bigcap_{n\geq0}J^nN=0.}
\tag{3.3}
\]

#### Proof

In \(\mathbf F_p[\Gamma_i]\), the image \(J_i\) of \(J\) is

\[
 I(P_i)\mathbf F_p[\Gamma_i],
\tag{3.4}
\]

where \(I(P_i)\) is the augmentation ideal of the finite \(p\)-group.
It is nilpotent.  Normality of \(P_i\) gives
\(J_i^n=I(P_i)^n\mathbf F_p[\Gamma_i]\), so some power of \(J_i\)
annihilates \(N_i\).

If \(x\in\bigcap_nJ^nN\), its image in every \(N_i\) lies in every
\(J_i^nN_i\), hence is zero.  The inverse-limit coordinates separate
points, so \(x=0\). \(\square\)

The lemma does not require a uniform nilpotence exponent over all finite
levels.

## 4. Application to the enriched R07 lane

Use v372's enriched joint group and relative pro-(3) subgroup

\[
 \widehat\Delta_\infty,
 \qquad \widehat P\triangleleft\widehat\Delta_\infty,
\tag{4.1}
\]

and put

\[
 \widehat\Xi=\mathbf F_3[[\widehat\Delta_\infty]],
 \qquad
 \widehat J=\ker\bigl(
 \widehat\Xi\to
 \mathbf F_3[[\widehat\Delta_\infty/\widehat P]]
 \bigr).
\tag{4.2}
\]

Let \(A_C\) be the completed free-seed correction module of v368--v369,
with the actual enriched occurrence action, and let

\[
 B_C:A_C\longrightarrow L_{\rm loc}
\tag{4.3}
\]

be the completed leading occurrence map.  Here \(L_{\rm loc}\) is the
path-bearing formation/Brunnian module of v372, not an endpoint-only
replacement.  Physical task198/task382 authentication of (4.3) remains
mandatory.

Each finite coordinate of \(L_{\rm loc}\) is a finite
\(\mathbf F_3\)-module, and the relative action factors through the finite
normal (3)-group image of \(\widehat P\).  Lemma 3.1 therefore gives

\[
 \bigcap_n\widehat J^nL_{\rm loc}=0.
\tag{4.4}
\]

### Theorem 4.1 (ONE LEADING ONTO TEST CLOSES THE LINEAR TAIL)

Assume the physical ABI makes (4.3) a continuous
\(\widehat\Xi\)-linear map and proves

\[
 \boxed{
 A_C/\widehat JA_C
 \longrightarrow
 L_{\rm loc}/\widehat JL_{\rm loc}
 \text{ is onto}.}
\tag{4.5}

Then

\[
 \boxed{
 B_C(A_C)=L_{\rm loc},
 \qquad
 B_C(\widehat J^nA_C)=\widehat J^nL_{\rm loc}
 \quad(n\geq0).}
\tag{4.6}

Consequently every residual already known to lie in
\(\widehat J^nL_{\rm loc}\) has a correction value at exactly the same
depth.  V369 then materializes that requested value by an actual relative
commutator word.  Neither finite generation of \(L_{\rm loc}\), a finite
free cover, projectivity nor a global continuous section is needed.

#### Proof

The modules in (4.3) are compact inverse limits and (4.4) gives the target
separation.  Apply Theorem 2.1 and then v369 Theorem 3.1. \(\square\)

This strictly weakens the finite-free/projective routes of v362 and v365.
Those routes remain useful when an explicit linear section or kernel
base-change is required.  The present theorem supplies only the depthwise
preimages needed by v369's section-free recursion.

## 5. What the first-successor calculation must still prove

V374 identifies the exact first Frattini endpoint target

\[
 Z_0^{\rm loc}
 =T_{H1,0}^S\oplus T_{H2,0}^S\oplus T_{P,0}^{\rm loc}
\tag{5.1}
\]

and proves, conditional on the physical owner,

\[
 \lambda_0(W_C)=\operatorname {im}D_0^{\rm act}.
\tag{5.2}

Equation (5.2) gives a direct one-successor membership test.  It must not be
silently relabelled as (4.5).  To use Theorem 4.1, the physical package must
also construct the canonical comparison

\[
 Z_0^{\rm loc}longrightarrow
 L_{\rm loc}/\widehat JL_{\rm loc}
\tag{5.3}

and prove that the image of the actual occurrence columns spans the whole
right side.  The quotient in (5.3), its action, and its complete boundaries
must come from the same enriched owner.

After (4.5), only one pro-(3) analytic issue remains: exact ordered word
materialization must return a residual in
\(\widehat J^{n+1}L_{\rm loc}\), not merely in
\(L_{\rm loc}\) or in the next endpoint kernel.  V252 and v374 prove the
corresponding intrinsic chief/Frattini depth gain; equality with the
\(\widehat J\)-adic localized depth is not asserted here.  That comparison,
or an equivalent direct nonlinear remainder identity, is still required.

The resulting boundary is therefore:

~~~text
COMPACT LEADING ONTO => FULL ONTO:                 PAPER PROOF
FULL ONTO => STRICT AT EVERY CLOSED J-DEPTH:       PAPER PROOF
ENRICHED R07 TARGET IS J-SEPARATED:                PAPER PROOF / ABI-CONDITIONAL
FINITE GENERATION / PROJECTIVITY / GLOBAL SECTION: NOT REQUIRED
PHYSICAL L_loc/JL_loc AND COMPARISON (5.3):         NOT CONSTRUCTED
ACTUAL LEADING ONTO (4.5):                         NOT COMPUTED
J-ADIC NONLINEAR ONE-DEPTH RETURN:                 OPEN
COMPATIBLE RELATIVE PRO-3 LIFT:                    NOT CONSTRUCTED
MIXED-PRIME / PERFECT-CORE / SETTLEMENT:           OPEN
FAKE / IHARA WITNESS:                              NOT DECLARED
~~~

`R07_COMPACT_SEPARATED_LEADING_ONTO_LIFT_V375_PAPER_GRADE`

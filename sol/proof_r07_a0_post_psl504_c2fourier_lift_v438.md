# R07 A0 after the PSL504 floor: the relative C2^2 Fourier lift (v438)

Author: Sol / 2026-09-03

Status: paper reduction of the first post-PSL504 lift.  Task538's producer
and checker agree on `PSL504_FLOOR_MEMBER` with correction rank 505 and
physical image rank 407; Task539 is auditing the MEMBER ancestry before it
is used as a literal correction.  This note proves that the next
order-2,916 fibre must not be enumerated as one block.  Its prime-to-three
quotient splits into three additional 504-state Fourier sectors, after
which its `C9^3` kernel has a finite 25-step augmentation filtration.  No
A0 COMMON, compatible lift, fake, Ihara witness, or Lean verification is
asserted here.  `verified=false`.

## 1. The characteristic post-504 quotient

Task537 proves

\[
 Q_0=P\times K,\qquad P\cong PSL(2,8),\quad |P|=504,
 \qquad K=\operatorname {Rad}(Q_0),\quad |K|=2916.       \tag{1.1}
\]

The frozen `G9` construction realizes (K\) inside (D_9^3), with marked
generators

\[
 X=(r,s,s),\qquad Y=(sr,r,sr).                            \tag{1.2}
\]

Reflection parity in the three dihedral factors sends these to

\[
 (0,1,1),\qquad(1,0,1),                                  \tag{1.3}
\]

which generate a copy of (C_2^2).  The frozen q3 receipt gives

\[
 |K'|=729,qquad K'\cong C_9^3.                           \tag{1.4}
\]

Since the parity kernel in (K) also has order (2916/4=729), it equals
(K').  Consequently

\[
 A:=K/K'\cong C_2^2,qquad
 Q_1:=Q_0/(1\times K')\cong P\times A,qquad |Q_1|=2016. \tag{1.5}
\]

The subgroup (K) is characteristic in (Q_0), and (K') is
characteristic in (K).  Hence (1\times K') is preserved by every one of
the five registered Nielsen occurrence automorphisms.  All six tagged Fox
occurrences and the fixed aggregation of v437 therefore descend to (Q_1)
without choosing a complement.

On the marked basis ((\bar X,\bar Y)) of (A), the five occurrence maps
are the invertible substitutions

```text
(X,Y), (X,X+Y), (Y,X+Y), (X+Y,X), (X+Y,Y)
```

over `F2`.  Thus the complete occurrence action on (A), including the
correlation between all six tags, is explicit.

## 2. Fourier decomposition in characteristic three

Put (k=\mathbf F_3).  Since (3\nmid |A|=4), all four characters

\[
 \widehat A=\operatorname {Hom}(A,\{1,-1\}\subset k^\times)
\]

are defined over (k), and the central idempotents

\[
 e_\lambda={1\over4}\sum_{a\in A}\lambda(a)^{-1}a
            =\sum_{a\in A}\lambda(a)a                    \tag{2.1}
\]

give

\[
 k[Q_1]=\bigoplus_{\lambda\in\widehat A} k[P]e_\lambda. \tag{2.2}
\]

Here (1/4=1) in (k).  Let (\alpha_o^A) denote the (A)-part of an
occurrence automorphism.  A source correction in its (\lambda)-sector is
carried in occurrence (o) to the target character

\[
 \lambda_o=\lambda\circ(\alpha_o^A)^{-1},
 qquad \alpha_o(e_\lambda)=e_{\lambda_o}.                \tag{2.3}
\]

This is the required semilinear bookkeeping: one must not use a common
physical translation after the six occurrences have been aggregated.
Before aggregation, however, conjugation by a source element ((p,a))
acts in the source-(\lambda) sector by the six correlated (P)-translations
and the scalar (\lambda(a)).  The scalar is common because

\[
 \lambda_o(\alpha_o^A(a))=\lambda(a).                    \tag{2.4}
\]

Therefore each source character sector is closed by the same four actor
letters as v437; the occurrence character labels are merely transported by
(2.3).

The trivial character sector is exactly the projection (Q_1\to P) tested
by Task538.  Its two normalized-exponent coordinates and the six central
augmentation coordinates also live only in this sector.  For every
nontrivial (\lambda), the central augmentation and normalized-exponent
parts vanish: explicitly,

\[
 \sum_{a\in A}\lambda(a)=0,
\]

so the idempotent combination of the four conjugates of any seed has
normalized exponent zero.

## 3. Size of the remaining exact test

For a nontrivial source character (\lambda), the two-generator cellular
boundary over (k[P]) has zero (H_0).  Equivalently, the total regular
boundary for the connected marked Cayley graph has one-dimensional cokernel
only in the trivial (A)-character.  Hence

\[
 \dim_k\ker\partial_\lambda=2|P|-|P|=504.                \tag{3.1}
\]

The projected correction sector, being a subspace of this kernel, has rank
at most 504.  For all three nontrivial characters together the exact
post-504 test consequently has

\[
 \begin{aligned}
 \text{occurrence ambient}&=3\cdot6\cdot2\cdot504=18,144,\\
 \text{physical ambient}&=3\cdot2\cdot2\cdot504=6,048,\\
 \text{correction rank}&\le3\cdot504=1,512,\\
 \text{seed-plus-action attempts}&\le3\cdot44+4\cdot1,512
                                      =6,180.              \tag{3.2}
 \end{aligned}
\]

There is no enumeration of (2916) kernel elements and no
24,200-coordinate full-(Q_1) recomputation.  Project each of the 44 seeds
by (2.1), keep the six transported occurrence characters from (2.3), close
under the four source actors, apply the fixed (g_{760}) aggregation in
each target character, and test the three nontrivial Fourier components of
the target.

### Theorem 3.1 (relative C2^2 lift)

Assume the trivial sector is MEMBER.  Then the full (Q_1)-floor is MEMBER
if and only if the three-sector system of (3.2) is MEMBER.

If the three-sector system is NONMEMBER, its dual, extended by zero on the
trivial sector, is a separator for the complete (Q_1) correction image and
hence for full A0.  If it is MEMBER, the four sector solutions combine by
the orthogonal idempotents (2.1) to one correction class over (Q_1).
Choosing fixed source-word lifts for the four elements of (A) turns every
idempotent projection into an explicit product of conjugated compact seeds;
there is no compatibility choice between the already-solved trivial sector
and the three new sectors.

#### Proof

Both the source relation module and target module split by the four
orthogonal idempotents.  Equation (2.3) records the only permutation of
character labels caused by an occurrence map, and the fixed aggregation is
linear.  The trivial source character maps only to the trivial target
character, while automorphisms of (A) send nontrivial characters to
nontrivial characters.  Thus the trivial equation and the joint
three-nontrivial-character equation are independent and exhaustive.  The
last assertion follows because each (e_\lambda) is the displayed finite
linear combination of four actual (A)-translations.  \(\square\)

## 4. The remaining 3-primary fibre is a finite radical ladder

After a (Q_1)-MEMBER, the remaining group kernel is

\[
 K'\cong C_9^3.                                           \tag{4.1}
\]

Let (I\) be the augmentation ideal of (k[K']), embedded as the two-sided
kernel ideal of (k[Q_0]\to k[Q_1]).  With generators (t_i) of the three
(C_9) factors and (u_i=t_i-1),

\[
 k[K']\cong
 k[u_1,u_2,u_3]/(u_1^9,u_2^9,u_3^9),qquad I^{25}=0.      \tag{4.2}
\]

Indeed, the largest nonzero monomial is (u_1^8u_2^8u_3^8), of total
degree 24.  Every registered occurrence automorphism preserves (K'), so
it preserves (I^d) for every (d).  This gives a canonical finite
relative ladder, not separately chosen chief factors.

Suppose an explicit correction (c_{<d}) has killed the defect modulo
(I^d).  Let (\beta_d) be its degree-(d) residual and let
(D_d^{\rm rel}) be the correction classes which change no lower degree and
have normalized exponent zero.  The next step is the finite linear equation

\[
 B_d(\delta_d)=-\beta_d,qquad
 B_d:D_d^{\rm rel}\longrightarrow
       I^d/I^{d+1}\otimes(\text{physical tags}).          \tag{4.3}
\]

A solution gives (c_{<d+1}=c_{<d}+\delta_d); a separating dual proves
NONMEMBER upstairs.  Since (I^{25}=0), at most 24 positive-degree
corrections reach the exact (Q_0) coarse equation.  This is the finite
class-specific homotopy promised by the relative-dihedral strategy.  What
remains to prove or compute is the surjectivity/membership of the actual
maps (B_d), not the existence of a cofinal selector by compactness.

```text
PSL504 TRIVIAL CHARACTER:       TASK538 PRODUCER/CHECKER MEMBER
MEMBER ANCESTRY AUDIT:          TASK539 RUNNING
NEXT C2^2 NONTRIVIAL SECTORS:   PAPER REDUCED TO <= 6,180 ATTEMPTS
REMAINING C9^3 RADICAL:         I^25 = 0, RELATIVE MAPS B_d OPEN
FULL Q0 COARSE MEMBER:          NOT YET DECLARED
A0 / COMPATIBLE LIFT:           NOT YET DECLARED
FAKE / IHARA:                   NOT DECLARED
verified:                       false
```

`R07_A0_POST_PSL504_C2FOURIER_LIFT_V438_PAPER`

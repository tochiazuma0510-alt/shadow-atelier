# R07 scalar class-four escape and the 3-primary degree-five gate v13

Author: Sol / 2026-08-25

Status: paper-proof candidate; no Lean certificate and no independent replay;
`verified=false`, `cross_checked=false`.

This note strengthens
`sol/proof_r07_class4_pentagon_and_degree5_gauge_v12.md`.  The normalizer
parameter of v12 moves inside one degree-five correction coset and therefore
cannot change its obstruction class.  There is, however, a second and
strictly larger family: powers of the complete class-four representative.
The exact R07 marked value has order nine, so powers with exponent
`1 mod 9` retain that value while changing the degree-three coefficient.

The main result is that degree five is rationally soluble without any
associator existence assumption, and the scalar family absorbs every
prime-to-three integral obstruction.  Thus the only possible degree-five
integer obstruction to this family is its 3-primary part.

This does **not** prove an all-level lift, a cofinal typed B4 component, or an
Ihara counterexample.

## 1. The exact order of the marked R07 value

Write

\[
\bar g_{07}=(g_{07},1,0),\qquad
g_{07}=([4,0],[32,0],[0,0]).
\tag{1.1}
\]

The source convention in `certificates/K36.v1.json` is

\[
[a,e]=r^as^e\in D_{36},\qquad r^{36}=s^2=1,\qquad srs=r^{-1}.
\tag{1.2}
\]

All three entries in (1.1) are rotations.  Therefore

\[
g_{07}^{\,k}=1
\iff 36\mid4k\text{ and }36\mid32k
\iff 9\mid k.
\tag{1.3}
\]

The PSL and C3 entries of \(\bar g_{07}\) are the identity.  Hence

\[
\boxed{\operatorname{ord}(\bar g_{07})=9.}
\tag{1.4}
\]

This is a direct consequence of the frozen marked convention, not a census
inference.  The K36 certificate and its independent verdict are
`certificates/K36.v1.json` and
`crosscheck/verdicts/K36.v1.verdict.json`; the present order calculation is
still only a paper derivation until the new end-to-end replay is returned.

## 2. An infinite scalar-normalizer family over the same R07 mark

Retain the v12 words

\[
H_b=p^{7(4b+1)}q^{7b}H_0,\qquad
A_b=H_b^{-1}TH_b,\qquad
f_b=\chi[A_b,S]
\tag{2.1}
\]

for \(b\in\mathbf Z\).  V12 proves on paper that

\[
q(f_b)=\bar g_{07},\qquad
\log f_b=\mathfrak h_3+F_5(b)+O(6),
\tag{2.2}
\]

where

\[
\mathfrak h_3=[X+Y,[X,Y]]
\tag{2.3}
\]

and the degree-four component is zero.  For integers \(n,b\), put

\[
\boxed{F_{n,b}:=f_b^{\,n}.}
\tag{2.4}
\]

Since the marked evaluation \(q\) is a homomorphism, (1.4) gives

\[
n\equiv1\pmod9
\quad\Longrightarrow\quad
q(F_{n,b})=\bar g_{07}^{\,n}=\bar g_{07}.
\tag{2.5}
\]

In the Malcev completion, powers of one element satisfy
\(\log(f_b^n)=n\log(f_b)\).  Thus

\[
\log F_{n,b}=n\mathfrak h_3+nF_5(b)+O(6).
\tag{2.6}
\]

Every factor occurring in either canonical hexagon or the ordered pentagon
starts in degree three.  Consequently all BCH brackets between distinct
factors start in degree six.  Through degree four the three relation defects
are therefore just the corresponding linear norms of
\(n\mathfrak h_3\).  The two hexagon norms vanish by the v6 calculation and
the ordered pentagon norm vanishes by v12, equation (3.6).  There is no
degree-four term.  Hence

\[
\boxed{n\equiv1\pmod9\Longrightarrow
F_{n,b}\text{ is a class-four GT solution over the exact R07 mark}.}
\tag{2.7}
\]

The side gates persist: \(m=0\), every \(F_{n,b}\) lies in
\([F_2,F_2]\), and its induced map on degree one is the identity, hence is
an automorphism on each finite nilpotent quotient under consideration.

The elements in (2.7) are not merely the v12 gauge written differently.
Modulo \(\gamma_5F_2\), their logarithms are
\(n\mathfrak h_3\).  Since \(\mathfrak h_3\ne0\) in the torsion-free group
\(\operatorname{gr}_3F_2\), distinct integers \(n\) give distinct
class-four nilpotent nodes.  Thus the explicit R07 class-four fibre now
contains the arithmetic progression of nodes indexed by

\[
n\in1+9\mathbf Z.
\tag{2.8}
\]

The parameter \(b\) moves inside each such node only at degree five.

## 3. Degree-five rational consistency is automatic

Let

\[
V_5=\operatorname{gr}_5F_2\otimes\mathbf Q
\tag{3.1}
\]

and retain the joint linear relation map of v12,

\[
\mathcal D_5(C)=
\bigl((1+\theta_*)C,
      (1+\tau_*+\tau_*^2)C,
      \nu_5(jC)\bigr).
\tag{3.2}
\]

For clarity, let \(\beta_5(n,b)\) denote the three degree-five defect
classes of \(F_{n,b}\).  Equation (2.6) and the same degree count used in
Section 2 give the exact identity

\[
\boxed{\beta_5(n,b)=n\mathcal D_5(F_5(b)).}
\tag{3.3}
\]

In particular,

\[
\beta_5(n,b)=n\beta_5(1,b).
\tag{3.4}
\]

There is no hidden affine term in (3.3): a bracket of two degree-three
terms has degree six, and a bracket involving the degree-five correction has
degree at least eight.

Let

\[
\Lambda_5=L_5(q)=
\operatorname{im}\left(
\gamma_5F_2\cap\ker q\longrightarrow
\gamma_5F_2/\gamma_6F_2\right).
\tag{3.5}
\]

V12 proves that \(\Lambda_5\) has full rank in
\(\operatorname{gr}_5F_2\), so

\[
\Lambda_5\otimes\mathbf Q=V_5.
\tag{3.6}
\]

For an unrestricted rational correction, (3.3) is solved by

\[
C=-nF_5(b).
\tag{3.7}
\]

Equations (3.6)--(3.7) prove

\[
\boxed{\text{the R07 degree-five joint correction equation is always
consistent over }\mathbf Q.}
\tag{3.8}
\]

Thus the rational-consistency sentence in v12 Section 6.1 can be upgraded
from a prounipotent prediction to a direct filtered proof.  The homogeneous
rank calculation remains useful: \(\ker\mathcal D_5\) is one-dimensional,
so the rational solution set is precisely

\[
-nF_5(b)+\ker\mathcal D_5.
\tag{3.9}
\]

Only the intersection of this affine line with the exact lattice
\(\Lambda_5\) remains undecided.

## 4. The finite integral obstruction group

Let \(J_5\) be the integral joint residual lattice containing the two
hexagon blocks and the ordered-pentagon block, and put

\[
I_5=\mathcal D_5(\Lambda_5)\subseteq J_5.
\tag{4.1}
\]

Inside \(J_5\), define the saturation

\[
I_5^{\mathrm{sat}}=
(I_5\otimes\mathbf Q)\cap J_5
\tag{4.2}
\]

and the finite saturation quotient

\[
T_5=I_5^{\mathrm{sat}}/I_5.
\tag{4.3}
\]

By (3.3) and (3.8), \(\beta_5(1,b)\in I_5^{\rm sat}\).  Define

\[
\alpha_5=[\beta_5(1,b)]\in T_5.
\tag{4.4}
\]

The class does not depend on \(b\).  Indeed, v12 gives

\[
\beta_5(1,b)=\beta_5(1,0)+\mathcal D_5(\Delta_b),
\qquad \Delta_b\in\Lambda_5.
\tag{4.5}
\]

Let \(t=\operatorname{ord}(\alpha_5)\), with \(t=1\) if
\(\alpha_5=0\).  A correction
\(c\in\gamma_5F_2\cap\ker q\) for \(F_{n,b}\) exists through class five
if and only if

\[
n\alpha_5=0.
\tag{4.6}
\]

Equivalently,

\[
t\mid n.
\tag{4.7}
\]

Combining (2.5) and (4.7) gives the decisive elementary criterion.

### Theorem 4.1 (scalar absorption criterion)

There are integers \(n\equiv1\pmod9\), \(b\), and a literal correction
\(c\in\gamma_5F_2\cap\ker q\) such that

\[
F_{n,b}c
\tag{4.8}
\]

has the exact R07 marked value and satisfies both canonical hexagons and the
ordered pentagon modulo degree six if and only if the 3-primary component of
\(\alpha_5\) is zero.  Equivalently,

\[
\boxed{\gcd(t,9)=1.}
\tag{4.9}
\]

#### Proof

If \(\gcd(t,9)=1\), the Chinese remainder theorem supplies

\[
n\equiv0\pmod t,
\qquad n\equiv1\pmod9.
\tag{4.10}
\]

For example, for \(t>1\) one may take the least positive residue of
\(t(t^{-1}\bmod9)\); for \(t=1\), take \(n=1\).  The first congruence and
(4.6) give a class \(C\in\Lambda_5\) with
\(\mathcal D_5(C)=-\beta_5(n,b)\).  By the definition of \(\Lambda_5\),
\(C\) has a representative
\(c\in\gamma_5F_2\cap\ker q\).  V12 equation (6.5) proves all three
relations modulo degree six.  The second congruence and (2.5) preserve the
exact R07 mark.

Conversely, every integer congruent to one modulo nine is prime to three.
Multiplication by such an integer is an automorphism of the 3-primary
subgroup of \(T_5\).  Hence a nonzero 3-primary component of \(\alpha_5\)
cannot be killed by (4.6).  This proves the equivalence. \(\square\)

The theorem has a useful computational reading: a full Smith calculation is
welcome, but for the existence decision the only load-bearing part is the
3-primary coordinate of \(\alpha_5\).  Every prime-to-three denominator or
cokernel component can be absorbed by choosing a larger scalar node while
retaining R07.

## 5. What the normalizer parameter still contributes

The scalar \(n\) changes the obstruction class from \(\alpha_5\) to
\(n\alpha_5\).  The v12 parameter \(b\) changes the residual only by an
actual image vector:

\[
\beta_5(n,b)-\beta_5(n,0)
=\mathcal D_5(n\Delta_b).
\tag{5.1}
\]

It therefore cannot alter the criterion (4.9).  Once (4.9) passes, however,
different \(b\) can change the literal representative of the same solution
coset and may shorten the kernel word \(c\).  The efficient order is thus:

1. compute \(\alpha_5\) from \(b=0\);
2. decide its 3-primary component;
3. choose \(n\) by (4.10);
4. only then vary \(b\) and the one-dimensional homogeneous kernel to
   minimize the explicit word.

Scanning many \(b\)'s before the saturation calculation cannot change the
existence verdict.

## 6. Consequences for fake versus witness

Theorem 4.1 sharpens the current boundary as follows.

\[
\begin{array}{c|c}
\text{degree-five result}&\text{legitimate conclusion}\\ \hline
(\alpha_5)_{(3)}=0&
\text{an explicit R07 class-five lift exists in the scalar family}\\
(\alpha_5)_{(3)}\ne0&
\text{the scalar-normalizer class-four family dies at degree five}
\end{array}
\tag{6.1}
\]

The second line does **not** prove that the entire R07 fibre is fake: a
different class-four R07 component, outside (2.7), may have another
3-primary obstruction.  The first line is substantial progress toward a
witness but is not yet a B4 cofinal component and not yet an Ihara
counterexample.

Degree five is exceptional in its linearity.  At degree six, brackets of two
degree-three terms appear and produce quadratic dependence on \(n\).  Thus
the scalar absorption theorem must not be extrapolated unchanged to all
degrees.  After a positive degree-five result, the next affine equation must
be rebuilt with its exact \(n\)-dependent degree-six residual, and the
surviving nilpotent branch must ultimately enter the typed `TREE-RDL`
cofinal B4 obstruction tree.

## 7. New exact boundary

\[
\begin{array}{c|c}
\text{item}&\text{status}\\ \hline
\operatorname{ord}(\bar g_{07})&9\text{ (direct paper calculation)}\\
\{f_b^n:n\equiv1\pmod9\}&
\text{infinite explicit class-four R07 family (paper)}\\
\text{degree-five rational consistency}&\text{proved on paper}\\
\text{degree-five integral existence}&
\text{equivalent to vanishing of one 3-primary class}\\
\text{value of }(\alpha_5)_{(3)}&\text{not yet computed}\\
\text{all-level/cofinal lift}&\text{not established}\\
\text{fake / Ihara witness}&\text{not established.}
\end{array}
\tag{7.1}
\]

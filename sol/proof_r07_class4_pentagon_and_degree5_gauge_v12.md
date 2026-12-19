# R07 class-4 pentagon closure and degree-5 gauge v12

Author: Sol / 2026-08-25

Status: paper-proof candidate; no Lean certificate and no independent replay;
`verified=false`, `cross_checked=false`.

This note strengthens
`sol/proof_r07_class4_matched_explicit_base_v11.md`.  It closes the missing
ordered pentagon through nilpotency class four and exhibits an infinite
one-parameter family of finite-invisible conjugator gauges which all retain
that class-four solution.  The first unknown joint obstruction is therefore
in degree five.

It does **not** prove an all-level profinite lift, a B4 component in every
finite window, or an Ihara counterexample.

## 1. The frozen explicit representative

Use the commutator convention

\[
[a,b]=aba^{-1}b^{-1},\qquad z=y^{-1}x^{-1},
\]

and put

\[
\chi=\chi_{07}=[x,y][y,z]^{-1}.
\tag{1.1}
\]

Retain the closed words of v11:

\[
\begin{aligned}
p&=k_1,&q&=k_2,&T&=pqp^3,&V_a&=q^{-a}Tq^a,\\
S&=V_2,&W&=pV_1,&D_7&=q^4V_5,&H_0&=V_4WD_7T.
\end{aligned}
\tag{1.2}
\]

For the v11 base point,

\[
\widehat H=p^7H_0,\qquad
\widehat A=\widehat H^{-1}T\widehat H,
\tag{1.3}
\]

and

\[
\boxed{f_{07}^{(4)}=\chi[\widehat A,S].}
\tag{1.4}
\]

The marked calculation and the degree-three conjugation-jet calculation in
v11 give

\[
q(f_{07}^{(4)})=(g_{07},1,0),
\qquad
[\widehat A,S]\in\gamma _5F_2,
\tag{1.5}
\]

and hence

\[
f_{07}^{(4)}\equiv\chi\pmod{\gamma _5F_2},
\qquad
\log f_{07}^{(4)}=\mathfrak h_3+O(5).
\tag{1.6}
\]

Here

\[
\mathfrak h_3=[X+Y,[X,Y]],\qquad X=\log x,\quad Y=\log y.
\tag{1.7}
\]

In particular the degree-two and degree-four logarithmic components are
zero.

## 2. An integral lower-central lemma for \(K(0,5)\)

The HS pentagon calculation was originally recorded over \(\mathbf Q\).  The
following standard almost-direct-product lemma is the bridge back to the
integral lower central series.

### Lemma 2.1 (almost-direct LCS splitting)

Let \(G=H\rtimes K\), where \(H\) and \(K\) are free groups and the action of
\(K\) on \(H^{\rm ab}\) is trivial.  Then, for every \(r\ge1\),

\[
\gamma_rG=\gamma_rH\rtimes\gamma_rK
\tag{2.1}
\]

and

\[
\operatorname{gr}_rG\cong
\operatorname{gr}_rH\oplus\operatorname{gr}_rK
\tag{2.2}
\]

as abelian groups.  In particular every \(\operatorname{gr}_rG\) is free
abelian.

#### Proof

Triviality on \(H^{\rm ab}\) is
\([H,K]\subseteq\gamma_2H\).  Induction with the three-subgroups lemma and
the standard commutator identities gives

\[
[\gamma_iH,\gamma_jK]\subseteq\gamma_{i+j}H
\qquad(i,j\ge1).
\tag{2.3}
\]

Induction on \(r\), applied to
\([\gamma_{r-1}G,G]\), now gives (2.1): the two unmixed commutators give
\(\gamma_rH\) and \(\gamma_rK\), while every mixed commutator lies in
\(\gamma_rH\) by (2.3).  Passing from (2.1) at levels \(r\) and \(r+1\)
gives (2.2).  The graded quotients of a free group are free abelian. \(\square\)

The Fadell--Neuwirth splitting, after removing the full-twist factor, is

\[
K(0,5)\cong F_3\rtimes F_2.
\tag{2.4}
\]

The action is IA: a pure braid sends each meridian of the forgotten-strand
fiber to a conjugate of that same meridian, and therefore fixes its
abelianization.  Lemma 2.1 consequently gives

\[
\boxed{\operatorname{gr}_rK(0,5)\text{ is torsion-free for every }r.}
\tag{2.5}
\]

This closes the torsion-free/rank portion of the integral bridge that was
left as `HSP-GAP-2` in the first version of
`docs/notes/hs_prop7_translation_v1.md`; it does not by itself certify every
chosen quadratic presentation.  The already
cross-checked finite \(p=7\) instance remains an independent finite
calibration; (2.5) is a paper argument, not a machine verification.

## 3. The ordered pentagon vanishes through degree four

Let \(j:F_2=K(0,4)\hookrightarrow K(0,5)\) be the canonical inclusion and
let \(\rho\) be the order-five automorphism used in HS (III).  Its norm is

\[
N_\rho(j(f))=
\rho^4(j(f))\rho^3(j(f))\rho^2(j(f))\rho(j(f))j(f).
\tag{3.1}
\]

The paper-proof `PENT-NORM` rewrite in
`docs/notes/hs_prop7_translation_v1.md` identifies (3.1), with this order,
with the canonical ordered pentagon after a cyclic rotation.

Write

\[
\log f=F_2+F_3+F_4+O(5).
\]

The degree-by-degree HS/BCH expansion is

\[
\Omega_3=\nu_3(jF_3),
\qquad
\Omega_4=\nu_4(jF_4)+c_2^2\Theta,
\tag{3.2}
\]

where \(\nu_r=1+\rho_*+\cdots+\rho_*^4\) on degree \(r\), and \(c_2\) is
the degree-two coefficient.  For (1.6),

\[
c_2=0,\qquad F_3=\mathfrak h_3,\qquad F_4=0.
\tag{3.3}
\]

The depth-three identity can be made integral rather than left as a rational
rank computation.  Write the five cyclic degree-one generators as \(T_i\)
(indices modulo five), and put

\[
w_i=[T_i,T_{i+1}],\qquad U=\sum_iT_i.
\]

The integer `D2-BLIND` certificate is \(\sum_iw_i=0\).  Non-neighbouring
cyclic edges commute.  Jacobi therefore gives

\[
[U,w_i]=[T_i+T_{i+1},w_i]
          -[T_i,w_{i+1}]+[w_{i-1},T_{i+1}].
\tag{3.4}
\]

After summing over \(i\), the last two sums cancel: with \(j=i-1\),

\[
[w_j,T_{j+2}]=[T_j,w_{j+1}].
\]

Consequently

\[
0=[U,\sum_iw_i]
  =\sum_i[T_i+T_{i+1},[T_i,T_{i+1}]].
\tag{3.5}
\]

The final sum is \(\nu_3(j\mathfrak h_3)\), up to the harmless global sign
between the conventions \([X+Y,[X,Y]]\) and \([[X,Y],X+Y]\).  Hence

\[
\boxed{\nu_3(j\mathfrak h_3)=0
\quad\text{already in }\operatorname{gr}_3K(0,5).}
\tag{3.6}
\]

Equations (3.2)--(3.3) and (3.6) give

\[
\Omega_3=0,\qquad\Omega_4=0.
\tag{3.7}
\]

Thus the norm defect is in \(\gamma_5K(0,5)\) after rationalization.  By
the torsion-freeness (2.5), no integral torsion class can remain, so

\[
\boxed{N_\rho(j(f_{07}^{(4)}))\in\gamma_5K(0,5).}
\tag{3.8}
\]

For completeness, this also lifts to the ordered \(PB_4\) defect at the same
filtration depth.  Let \(\pi:PB_4\twoheadrightarrow K(0,5)=PB_4/Z(PB_4)\).
Surjectivity gives

\[
\pi(\gamma_5PB_4)=\gamma_5K(0,5).
\]

Choose \(h\in\gamma_5PB_4\) with the same image as the ordered defect
\(D_P(f)\).  Both \(D_P(f)\) and \(h\) lie in \([PB_4,PB_4]\), while

\[
Z(PB_4)\cap[PB_4,PB_4]=1
\tag{3.9}
\]

because the full twist has nonzero image in \(PB_4^{\rm ab}\).  Hence
\(D_P(f)h^{-1}=1\), and

\[
\boxed{D_P(f_{07}^{(4)})\in\gamma_5PB_4.}
\tag{3.10}
\]

This argument uses the ordered norm formula, not a commutative reordering of
the five pentagon factors.

## 4. Class-four conclusion

The two canonical hexagons for \(\chi\) were proved in v6 to lie in
\(\gamma_5F_2\).  Since (1.5) says
\(f_{07}^{(4)}\equiv\chi\pmod{\gamma_5F_2}\), both hexagon defects of
\(f_{07}^{(4)}\) have the same property.  Together with (3.8),

\[
\boxed{
\begin{aligned}
f_{07}^{(4)}\theta(f_{07}^{(4)})&\in\gamma_5F_2,\\
\tau^2(f_{07}^{(4)})\tau(f_{07}^{(4)})f_{07}^{(4)}&\in\gamma_5F_2,\\
D_P(f_{07}^{(4)})&\in\gamma_5PB_4.
\end{aligned}}
\tag{4.1}
\]

Moreover \(m=0\), \(2m+1=1\), and
\(f_{07}^{(4)}\in\gamma_3F_2\subseteq[F_2,F_2]\).  The induced endomorphism
of \(F_2/\gamma_5F_2\) is the identity on degree one, hence on every
associated-graded quotient, and is therefore an automorphism.  Thus the
unit, charming, and onto side gates also hold on this nilpotent quotient.

Consequently:

\[
\boxed{
(0,f_{07}^{(4)})\text{ is an explicit integral class-four GT solution
with the exact marked R07 image.}}
\tag{4.2}
\]

The phrase “class-four GT solution” in (4.2) means precisely the three
relations modulo \(\gamma_5\), plus the side gates just listed.  It is not an
all-level lift and is not yet a finite typed B4 component in the sense of the
full cofinal obstruction tree.

## 5. A finite-invisible one-parameter gauge

The marked PSL transformations of v11 have

\[
p^7=q^7=1.
\tag{5.1}
\]

For \(p\), this is the pinned order-seven permutation.  For
\(q(t)=3t+7\), it follows because \(3\in\mathbf F_8^\times\) has order seven
and the affine map is conjugate to multiplication by \(3\).  Both \(p\) and
\(q\) lie in the marked G36 kernel.  Their C3 coordinates do not affect a
conjugate or a commutator.

For every \(b\in\mathbf Z\), define

\[
\boxed{
H_b:=p^{7(4b+1)}q^{7b}H_0,
\qquad
A_b:=H_b^{-1}TH_b,
\qquad
f_b:=\chi[A_b,S].}
\tag{5.2}
\]

All \(H_b\) have the same marked PSL and G36 image as \(H_0\).  Therefore

\[
q(f_b)=q(f_{07}^{(4)})=(g_{07},1,0)
\quad\text{for every }b.
\tag{5.3}
\]

The exponent ledger of \(H_b\) is

\[
(e_b,f_b^{\rm led})=(24+28b,,8+7b).
\tag{5.4}
\]

The load-bearing v11 coefficient is therefore

\[
e_b-4f_b^{\rm led}+8
=(24+28b)-4(8+7b)+8=0.
\tag{5.5}
\]

The same jet proof as in v11 yields

\[
[A_b,S]\in\gamma_5F_2,
\qquad
f_b\equiv\chi\pmod{\gamma_5F_2}
\tag{5.6}
\]

for every integer \(b\).  Hence every \(f_b\) satisfies (4.1)--(4.2).

This is the first explicit higher gauge supplied by the relative-dihedral
normalizer construction: the finite marked class and the complete class-four
jet stay fixed, while the degree-five jet is allowed to move.  Whether that
one parameter already kills the degree-five joint residual is a finite exact
question, not an assumption.

## 6. The exact degree-five correction equation

Let

\[
L_5(q):=
\operatorname{im}\!\left(
\gamma_5F_2\cap\ker q\longrightarrow
\gamma_5F_2/\gamma_6F_2
\right).
\tag{6.1}
\]

This is a full-rank sublattice of the rank-six free abelian group
\(\operatorname{gr}_5F_2\).  Indeed, if \(E\) is the exponent of the finite
marked target, then \(u^E\in\ker q\) for every \(u\in\gamma_5F_2\), so

\[
E\operatorname{gr}_5F_2\subseteq L_5(q).
\tag{6.2}
\]

For a fixed \(b\), let

\[
\beta_5(b)=
\bigl(\beta_{\theta,5}(b),\beta_{\tau,5}(b),
      \beta_{P,5}(b)\bigr)
\tag{6.3}
\]

be the degree-five classes of the two canonical hexagon defects and the
ordered pentagon defect of \(f_b\).  If \(c\in\gamma_5F_2\cap\ker q\) has
class \(C\in L_5(q)\), collection modulo degree six gives the single joint
linear map

\[
\mathcal D_5(C)=
\left(
(1+\theta_*)C,
(1+\tau_*+\tau_*^2)C,
\nu_5(jC)
\right).
\tag{6.4}
\]

Conjugations by \(f_b\in\gamma_3\) alter a degree-five correction only in
degree eight, so no omitted twisting term occurs in (6.4).  It follows that

\[
\boxed{
f_bc\text{ satisfies all three relations modulo degree six}
\iff
\mathcal D_5(C)=-\beta_5(b).}
\tag{6.5}
\]

All side gates and the exact marked R07 image are preserved by such a \(c\).
Thus (6.5), with \(b\in\mathbf Z\) and \(C\in L_5(q)\), is the first honest
finite-index congruence problem for the explicit R07 branch.

There is an important covariance which prevents overcounting the gauge as a
new obstruction-theoretic freedom.  Since \(f_0=f_{07}^{(4)}\), (5.3) and
(5.6) imply

\[
d_b:=f_0^{-1}f_b\in\gamma_5F_2\cap\ker q.
\tag{6.6}
\]

Let \(\Delta_b\in L_5(q)\) be its degree-five class.  Applying the three
relations to \(f_0d_b\) and collecting in degree five gives

\[
\boxed{\beta_5(b)=\beta_5(0)+\mathcal D_5(\Delta_b).}
\tag{6.7}
\]

Consequently the obstruction class

\[
[\beta_5(b)]\in
\operatorname{coker}\bigl(\mathcal D_5:L_5(q)\to\text{joint residual lattice}\bigr)
\tag{6.8}
\]

is independent of \(b\).  The family (5.2) is valuable because it provides
literal finite-invisible lattice elements and may shorten a correction word;
it cannot change a genuine cokernel obstruction once the **full** lattice
\(L_5(q)\) is used.  A negative computation in only the span of the displayed
gauge remains inconclusive.

The ambient ranks are small and fixed:

\[
\operatorname{rank}\operatorname{gr}_5F_2=6,
\qquad
\operatorname{rank}\operatorname{gr}_5K(0,5)
=\operatorname{Witt}(3,5)+\operatorname{Witt}(2,5)=48+6=54.
\tag{6.9}
\]

A solution of (6.5) gives an explicit class-five lift
\(f_{07}^{(5)}=f_bc\).  Failure for one \(b\), or even for the whole family
(5.2), kills only that registered class-four component unless the complete
class-four R07 fibre has also been proved to be covered.  No fake verdict is
permitted from a gauge-family failure alone.

### 6.1 Rational rank calibration

There is a useful paper prediction for the unrestricted rational system.
Let \(V\) be the standard two-dimensional representation of \(S_3\) on
\(\langle X,Y\rangle\).  The Witt character formula in prime degree five is

\[
\chi_{L_5(V)}(g)=\frac{\chi_V(g)^5-\chi_V(g^5)}5.
\tag{6.10}
\]

On the identity, a transposition, and a three-cycle this gives
\((6,0,0)\).  Hence

\[
L_5(V)\cong\mathbf1\oplus\operatorname{sgn}\oplus2V.
\tag{6.11}
\]

The kernel of \(1+\theta_*\) has dimension three.  Intersecting it with the
kernel of \(1+\tau_*+\tau_*^2\) removes the sign line and leaves one
anti-invariant line from each copy of \(V\).  Therefore

\[
\dim\ker\bigl((1+\theta_*)\oplus
 (1+\tau_*+\tau_*^2)\bigr)=2.
\tag{6.12}
\]

The pinned low-weight \(\mathfrak{grt}_1\) table has
\(\dim\mathfrak{grt}_{1,5}=1\).  More directly for the present equations,
the two independent E-DIM implementations computed

\[
\dim\mathcal S_5
=\dim\bigl(\ker(1+\theta_*)\cap
\ker(1+\tau_*+\tau_*^2)\cap\ker(\nu_5j)\bigr)=1.
\]

The durable records are
`docs/notes/b_type_synthesis_design_v1_addendum_edim56_result.md`,
`search/certs/edim56_20260806.json`, and the independent semidirect-model
replay recorded in `docs/notes/edim_semidirect_model_design_v1.md` C-4
(promoted to two-implementation cross-checked in ruling 652).  Thus adding
the third block of (6.4) leaves a one-dimensional homogeneous kernel, and
the rational calibration is

\[
\boxed{\operatorname{rank}_{\mathbf Q}\mathcal D_5=5,
\qquad\dim_{\mathbf Q}\ker\mathcal D_5=1.}
\tag{6.13}
\]

Standard prounipotent integration of the weight-three GT Lie element predicts
that the affine system attached to the jet \(\mathfrak h_3+O(5)\) is
consistent over \(\mathbf Q\); when consistent its solutions form an affine
line parallel to the weight-five generator.  This is a calibration
prediction, not a substitute for the integral equation (6.5).  The actual
new information is whether that rational affine line meets the exact lattice
\(L_5(q)\), possibly after varying \(b\).

## 7. Recursive form and the cofinal boundary

After choosing corrections through degree \(r-1\), multiplication by
\(c_r\in\gamma_rF_2\cap\ker q\) changes the first new residual by the
homogeneous joint map

\[
\mathcal D_r(C_r)=
\left(
(1+\theta_*)C_r,
(1+\tau_*+\tau_*^2)C_r,
\nu_r(jC_r)
\right),
\tag{7.1}
\]

while all earlier degrees remain fixed.  Hence a compatible lower-central
sequence can be built recursively by solving

\[
\mathcal D_r(C_r)=-\beta_r
\quad(r=5,6,\ldots).
\tag{7.2}
\]

This explains concretely what it means to choose the corrections \((c_r)\)
compatibly: the \(r\)-th correction lies in \(\gamma_r\), so it cannot undo
any earlier relation or marked finite coordinate.

The existing E-DIM campaign supplies the homogeneous rank calibrations for
the next four steps:

\[
\begin{array}{c|rrrr}
r&5&6&7&8\\ \hline
\operatorname{rank}\operatorname{gr}_rF_2&6&9&18&30\\
\dim\ker\mathcal D_r&1&0&1&1\\
\operatorname{rank}\mathcal D_r&5&9&17&29.
\end{array}
\tag{7.3}
\]

The \(r=5,6\) entries have the two-implementation E-DIM replay described in
§6.1.  The \(r=7,8\) entries are the later three-prime E-DIM measurements
with an independent checker (ruling 657); they remain machine-calibration
inputs rather than Lean verification.  In particular degree six has no
homogeneous freedom: if its affine equation is consistent, its rational
correction is unique.

The lower-central ladder is only a pro-nilpotent axis; it is not cofinal in
all finite B4-normal windows.  To reach the original profinite lifting
problem, the surviving nilpotent branch must still be inserted into the
`TREE-RDL` obstruction tree of
`sol/proof_relative_dihedral_b3_and_b4_small_window_v3.md`, including its
abelian and nonabelian chief steps and all five typed cofaces.

## 8. Current boundary

The status after this note is

\[
\begin{array}{c|c}
\text{item}&\text{status}\\ \hline
\text{literal R07 representative}&\text{explicit paper construction}\\
\text{exact marked K2 image}&\text{paper derivation; independent replay pending}\\
\text{two hexagons through class 4}&\text{paper proof}\\
\text{ordered pentagon through class 4}&\text{paper proof}\\
\text{class-4 GT solution}&\text{paper-proof candidate}\\
\text{degree-5 joint residual}&\text{not yet computed}\\
\text{all-level/cofinal lift}&\text{not established}\\
\text{fake / Ihara witness}&\text{not established.}
\end{array}
\tag{8.1}
\]

The next calculation is exactly (6.5).  It is local and small at degree five;
GHA is justified only if the later PB4/Magnus continuation exceeds the
registered local resource threshold.

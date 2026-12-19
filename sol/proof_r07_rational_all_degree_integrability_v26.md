# R07 rational all-degree integrability and the exact integral boundary v26

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

This note answers one precise part of the explicit-lift question.  The
degree-three jet

$$
\mathfrak h_3=[X+Y,[X,Y]]
$$

is not merely a class-four accident.  It is an integral element of the
stable derivation algebra, hence it exponentiates in $GRT_1$.  A rational
Drinfeld associator then transports that graded one-parameter subgroup to
a genuine all-degree point of the original pro-unipotent $GT_1$.

Consequently every lower-central correction equation on the R07 branch is
consistent over $\mathbf Q$.  What remains is exactly the denominator and
finite-torsion problem needed to keep the correction in the literal marked
kernel, followed by the finite Brunnian chief layers of v25.  No profinite
or Ihara conclusion is asserted here.

## 1. The degree-three element is in $\mathfrak{grt}_1$

Let $L_{\mathbf Z}=\operatorname{Lie}_{\mathbf Z}(X,Y)$ and put

$$
h(X,Y)=[X+Y,[X,Y]].
\tag{1.1}
$$

The defining linear relations for the stable derivation algebra are the
two-cycle, three-cycle, and infinitesimal five-cycle.  They all hold for
$h$ over $\mathbf Z$.

First,

$$
h(Y,X)=-h(X,Y).
\tag{1.2}
$$

For $X+Y+Z=0$, Jacobi gives

$$
\begin{aligned}
h(X,Y)+h(Y,Z)+h(Z,X)
&=-[Z,[X,Y]]-[X,[Y,Z]]-[Y,[Z,X]]\\
&=0.
\end{aligned}
\tag{1.3}
$$

For the five-cycle, write the cyclic degree-one generators of the pure
sphere five-braid Lie algebra as $T_i$, with indices in $\mathbf Z/5$.
The integral calculation in v12, (3.4)--(3.6), proves

$$
\sum_{i\in\mathbf Z/5}
[T_i+T_{i+1},[T_i,T_{i+1}]]=0.
\tag{1.4}
$$

This is exactly

$$
\sum_{i\in\mathbf Z/5}h(T_i,T_{i+1})=0,
\tag{1.5}
$$

the infinitesimal five-cycle.  Thus, after tensoring with $\mathbf Q$,

$$
\boxed{D_h\in\mathfrak{grt}_{1,3}(\mathbf Q).}
\tag{1.6}
$$

Here $D_h(X)=0$ and $D_h(Y)=[Y,h]$.  Formula (1.4) is integral, so (1.6)
does not come from a characteristic-zero rank count.

The primary-source conventions were checked against the page images of
`papers/delivered/furusho_RIMS1357_mzv_gt.pdf`: Definition 2.1.2 on printed
p. 9 gives the nonlinear $GRT$ cycles, Definition 2.1.11 on printed p. 11
gives exactly the three linear relations above, and Remark 2.1.12(3) on
printed p. 12 identifies their degree completion with
$\operatorname{Lie}GRT_1$.

## 2. Exponentiation on the graded side

The group $GRT_1$ is pro-unipotent over $\mathbf Q$.  Therefore the
one-dimensional Lie subalgebra $\mathbf QD_h$ exponentiates:

$$
g_t:=\operatorname{Exp}_{GRT_1}(tD_h)\in GRT_1(\mathbf Q),
\qquad t\in\mathbf Q.
\tag{2.1}
$$

The exponential in (2.1) is the exponential for the $GRT_1$ composition
law, not ordinary multiplication of free associative series.  Its tangent
series has degree-three term $t h$; the grading implies that the
one-parameter subgroup itself creates no degree-four tangent term.

At this point $g_t$ is a **graded** solution.  It must not yet be called a
solution of the original group-word equations: in the original $GT$
hexagon, $xyz=1$ involves BCH, whereas the graded three-cycle uses
$X+Y+Z=0$.

## 3. The associator bridge to the original $GT_1$

Drinfeld's middle torsor $M_1$ is a bi-torsor for the left $GRT_1$ action
and the right $GT_1$ action.  Moreover

$$
M_1(\mathbf Q)\ne\varnothing.
\tag{3.1}
$$

Choose one rational base point $\varphi_0\in M_1(\mathbf Q)$.  For each
$t$, freeness and transitivity give a unique $F_t\in GT_1(\mathbf Q)$
such that

$$
g_t\cdot\varphi_0=\varphi_0\cdot F_t.
\tag{3.2}
$$

Thus $F_t$ satisfies, at every degree in the rational Malcev completions,
the original two hexagons and ordered pentagon with

$$
\lambda=1,\qquad m=(\lambda-1)/2=0.
\tag{3.3}
$$

This use of (3.1) is essential: it is the step which turns the graded
solution into an original group-version solution.  The relevant
primary-source statements are the two action formulas and the two torsor
properties on printed p. 15 of the local Furusho PDF, followed by
$M_1(\mathbf Q)\ne\varnothing$ on printed p. 16.  The original $GT$
relations themselves are printed on p. 13.

### Lemma 3.1 (the transferred initial jet)

With $X=\log x$ and $Y=\log y$, the parameter can be normalized as in
(2.1) so that

$$
\boxed{\log F_t=t\mathfrak h_3+O(5).}
\tag{3.4}
$$

In particular its degree-two and degree-four parts vanish.

#### Proof

Write $u=\log\varphi_0$.  Since
$\varphi_0\in\exp[\widehat L,\widehat L]$, one has $u=O(2)$.  In the
right torsor action, the second input of $F_t$ is conjugated by
$\varphi_0$, so

$$
\operatorname{Ad}(\varphi_0^{-1})Y=Y+O(3).
\tag{3.5}
$$

Substituting the $O(3)$ part of (3.5) into the cubic polynomial $h$ can
first change it in degree five.  In the left action,
$g_t=1+t h+O(6)$ conjugates $Y$ by an element beginning in degree
three, so the altered input is $Y+O(4)$.  Substitution into the
degree-two initial part of $\varphi_0$ can again first contribute in
degree five.  Linearizing (3.2) therefore identifies the degree-three
part on the two sides with no degree-four correction.  Since a square of
a degree-three term starts in degree six, the same statement holds for
the ordinary Malcev logarithm. $\square$

Combining (2.1)--(3.4) gives the all-degree characteristic-zero result:

### Theorem 3.2 (FORMAL-R07)

There is a rational all-degree original $GT_1$ solution $F_1$ whose
Malcev logarithm begins with

$$
\log F_1=\mathfrak h_3+O(5).
\tag{3.6}
$$

This is an existence theorem in the rational pro-unipotent completion.  It
does not assert that $F_1$ is a discrete or profinite word.

## 4. Comparison with the explicit marked R07 word

Let $q:F_2\twoheadrightarrow Q$ be the complete finite marked quotient
used for R07, and let

$$
f_0=f_{07}^{(4)}=\chi[A,S]
\tag{4.1}
$$

be the explicit v12 representative.  It has the exact marked value and

$$
\log f_0=\mathfrak h_3+O(5).
\tag{4.2}
$$

Equations (3.6) and (4.2) imply, inside the rational Malcev completion,

$$
f_0^{-1}F_1\in\Gamma_5F_2^{\mathrm{un}}(\mathbf Q).
\tag{4.3}
$$

Thus the explicit relative-dihedral construction has already landed on
the correct class-four truncation of a genuine all-degree rational branch.

To locate the remaining arithmetic issue, put $N=\ker q$ and

$$
L_r(q)=\operatorname{im}\left(
N\cap\gamma_rF_2\longrightarrow
\gamma_rF_2/\gamma_{r+1}F_2\right).
\tag{4.4}
$$

If $E=\exp(Q)$, then for every $a\in\gamma_rF_2$ one has $a^E\in N$ and

$$
[a^E]=E[a]\quad\text{in }\operatorname{gr}_rF_2.
\tag{4.5}
$$

Consequently

$$
E\operatorname{gr}_rF_2\subseteq L_r(q),
\qquad
L_r(q)\otimes\mathbf Q=\operatorname{gr}_rF_2\otimes\mathbf Q
\quad(r\ge1).
\tag{4.6}
$$

Starting with (4.3), recursively take the degree-$r$ class of the
difference from $F_1$.  By (4.6) it is represented by a rational linear
combination of classes of actual words in $N\cap\gamma_rF_2$.  Correcting
by that rational class changes no earlier degree.  Completeness therefore
gives a compatible sequence of kernel-rational corrections

$$
C_r\in L_r(q)\otimes\mathbf Q,
\qquad r=5,6,\ldots,
\tag{4.7}
$$

which carries the jet of $f_0$ to $F_1$ at every finite depth.

The adjective "kernel-rational" in (4.7) is deliberate.  Rational powers
of kernel words have no canonical value under the finite map $q$.
Equation (4.7) is not yet an exact marked lift; it identifies the place
where denominators can enter.

## 5. Every affine lower-central obstruction is torsion

Suppose corrections through degree $r-1$ have been chosen along the
rational branch.  Let $\beta_r$ be the first joint residual of the two
hexagons and the ordered pentagon.  As in v12, multiplication by a
degree-$r$ correction changes it by

$$
\mathcal D_r(C)=
\left((1+\theta_*)C,
      (1+\tau_*+\tau_*^2)C,
      \nu_r(jC)\right).
\tag{5.1}
$$

Since the target $F_1$ has zero residual in every degree, the correction
constructed in (4.7) satisfies

$$
\boxed{\mathcal D_r(C_r)=-\beta_r
\quad\text{over }\mathbf Q\text{ for every }r\ge5.}
\tag{5.2}
$$

In particular, put

$$
T_r=\operatorname{gr}_rF_2\oplus\operatorname{gr}_rF_2
     \oplus\operatorname{gr}_rK(0,5),
\tag{5.3}
$$

the integral joint residual lattice.  Then the obstruction class

$$
[\beta_r]\in
T_r/\mathcal D_r(L_r(q))
\tag{5.4}
$$

is torsion whenever the earlier stages have been chosen on this branch.
There is no characteristic-zero deformation obstruction at any degree.
The literal marked problem is whether the torsion class (5.4) itself is
zero, not merely whether some multiple of it is zero.

At $r=5$, v15--v16 do more: the explicit coefficient

$$
[AABAC]P_5(W)=2
\tag{5.5}
$$

is a $3$-adic unit, and the scalar-family argument produces an actual
integral marked class-five correction.  Theorem 3.2 explains why rational
consistency at that stage was expected; (5.5) is the extra arithmetic fact
which the formal argument cannot supply.

## 6. Exact scope

The conclusions now separate cleanly:

$$
\begin{array}{c|c}
\text{question}&\text{answer}\\ \hline
h_3\text{ satisfies the full infinitesimal GT relations}
&\text{yes, integrally}\\
h_3\text{ lies on an all-degree original }GT_1(\mathbf Q)\text{ branch}
&\text{yes, via }M_1(\mathbf Q)\neq\varnothing\\
\text{all lower-central affine equations are rationally consistent}
&\text{yes}\\
\text{all corrections lie in the literal finite marked kernel}
&\text{not yet; torsion/denominators remain}\\
\text{all finite Brunnian chief layers of v25 are absorbed}
&\text{not established}\\
\text{Ihara witness or fake certificate}
&\text{not established.}
\end{array}
\tag{6.1}
$$

Thus a future failure cannot be blamed on a missing rational higher-degree
lift of the cubic jet.  It must occur in integral saturation, finite
torsion, a nonabelian Brunnian layer, or one of the finite side gates.

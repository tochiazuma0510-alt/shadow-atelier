# R07 Brunnian-compressed integral lift recursion v31

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

V26 proves that the explicit R07 cubic jet lies on an all-degree rational
original-$GT_1$ branch.  V30 computes the exact integral Brunnian target in
every lower-central degree.  The present note combines them into a literal
degree-by-degree lifting criterion which keeps the finite R07 marking.

The result is not a universal existence theorem.  It separates the next
integral step into two finite-rank lattice tests and proves that every class
which can occur on the rational branch is torsion:

$$
\boxed{
\text{hexagon affine lattice}
\quad\Longrightarrow\quad
\text{Brunnian pentagon cokernel}.}
\tag{0.1}
$$

This is the precise recursion for constructing an explicit coherent lift;
there is no longer a $54$-row ambient pentagon ambiguity in degree five.

## 1. The marked correction lattice

Let

$$
F=F(x,y),\qquad q:F\twoheadrightarrow Q,\qquad N=\ker q
\tag{1.1}
$$

be the complete finite marked quotient used for R07.  Put

$$
\Lambda_r=\gamma_rF/\gamma_{r+1}F,
\qquad
M_r(q)=\operatorname{im}\left(
N\cap\gamma_rF\longrightarrow\Lambda_r\right).
\tag{1.2}
$$

Thus $M_r(q)$ is exactly the lattice of degree-$r$ corrections which have
literal marked value one.  Every class in it has an actual representative
in $N\cap\gamma_rF$ by definition.

Let

$$
E_r:\Lambda_r\longrightarrow\Lambda_r^{\oplus2},
\qquad
E_r(C)=\bigl((1+\theta_*)C,
             (1+\tau_*+\tau_*^2)C\bigr)
\tag{1.3}
$$

be the two homogeneous hexagon blocks.  Their common marked kernel is

$$
H_r(q)=M_r(q)\cap\ker E_r.
\tag{1.4}
$$

Finally let

$$
\mathcal B_r=
\operatorname{br}^{PB_4}_r(\operatorname{Brun}_4)
=
\bigoplus_{\substack{i,j,k\geq1\\i+j+k=r}}
L_{i,j,k}(a,b,c)
\tag{1.5}
$$

be the saturated Brunnian lattice of v30.

## 2. One exact lower-central step

Assume that a commutator representative $f_{<r}$ has the exact R07 marked
value and satisfies both hexagons and the ordered pentagon modulo degree
$r$.  Write its first residual classes as

$$
h_r=(h_r^{(1)},h_r^{(2)})\in\Lambda_r^{\oplus2},
\qquad
p_r\in\mathcal B_r.
\tag{2.1}
$$

The second membership uses BRUN-DEF and v30: the literal pentagon defect is
Brunnian, and the assumption on lower degrees places its initial class in
$\mathcal B_r$.

Let

$$
\widetilde P_r:\Lambda_r\longrightarrow
\operatorname{gr}_rPB_4
\tag{2.2}
$$

be the homogeneous linearization of the ordered five-coface word.  A
correction $C\in M_r(q)$ changes the residual by

$$
(h_r,p_r)\longmapsto
\bigl(h_r+E_r(C),\ p_r+\widetilde P_r(C)\bigr).
\tag{2.3}
$$

First consider the integral affine hexagon fibre

$$
\mathcal A_r(h_r;q)
=\{C\in M_r(q):E_r(C)=-h_r\}.
\tag{2.4}
$$

If it is nonempty, choose $C_0\in\mathcal A_r(h_r;q)$.  Since
$f_{<r}C_0$ satisfies the two hexagons one degree farther, BRUN-DEF gives

$$
\eta_r(C_0):=p_r+\widetilde P_r(C_0)\in\mathcal B_r.
\tag{2.5}
$$

For $Z\in H_r(q)$, linearized BRUN-DEF gives

$$
\widetilde P_r(Z)\in\mathcal B_r.
\tag{2.6}
$$

Write

$$
P_r=\widetilde P_r|_{H_r(q)}:
H_r(q)\longrightarrow\mathcal B_r.
\tag{2.7}
$$

### Theorem 2.1 (BRUN-REC)

There is an exact marked correction through degree $r$ if and only if

$$
\boxed{
\mathcal A_r(h_r;q)\ne\varnothing
\quad\text{and}\quad
-\eta_r(C_0)\in P_r(H_r(q)).}
\tag{2.8}
$$

The second condition is independent of the choice of $C_0$.  If
$Z\in H_r(q)$ satisfies

$$
P_r(Z)=-\eta_r(C_0),
\tag{2.9}
$$

then any actual kernel word representing $C_0+Z$ is a required
degree-$r$ correction.

#### Proof

Every correction solving the two hexagons lies in the affine coset

$$
\mathcal A_r(h_r;q)=C_0+H_r(q).
\tag{2.10}
$$

For $C=C_0+Z$, equation (2.3) makes the pentagon residual

$$
\eta_r(C_0)+P_r(Z).
\tag{2.11}
$$

It vanishes exactly when (2.9) holds.  If $C_0$ is replaced by
$C_0+Z_0$, then $\eta_r$ changes by $P_r(Z_0)$, so its cokernel class is
unchanged.  Finally (1.2) supplies a literal word in
$N\cap\gamma_rF$ representing the chosen class; multiplying by it changes
no lower degree and preserves the marked value.  $\square$

For $m=0$, the unit gate remains automatic.  Degree-$r$ corrections with
$r\geq2$ remain in the commutator subgroup.  On the nilpotent truncation,
the induced endomorphism is the identity on degree one and hence an
automorphism.  Thus (2.8) is the complete new relation obstruction at an
ambient lower-central step; arbitrary finite chief steps still require the
side-gate analysis of v27.

## 3. The two obstruction classes

The first condition in (2.8) is the vanishing of

$$
o_r^{\mathrm{hex}}
=[h_r]
\in
\Lambda_r^{\oplus2}/E_r(M_r(q)).
\tag{3.1}
$$

Once it vanishes, the second is the well-defined class

$$
\boxed{
o_r^{\mathrm{pent}}
=[\eta_r(C_0)]
\in
\mathcal B_r/P_r(H_r(q)).}
\tag{3.2}
$$

Thus a degree step is not a search through arbitrary $PB_4$ words.  It is
two integral lattice-membership tests, in the displayed order.

The order is essential.  The map $\widetilde P_r$ on an arbitrary
correction need not land in $\mathcal B_r$; it does so after the associated
hexagon residual has been cancelled.  Differences of two hexagon
solutions lie in $H_r(q)$, which is why (3.2) is intrinsic.

## 4. Rational integrability makes both obstructions torsion

Let the preceding choices follow the rational all-degree branch $F_1$ of
v26.  That theorem supplies

$$
C_r^{\mathbf Q}\in M_r(q)\otimes\mathbf Q
\tag{4.1}
$$

which cancels the joint residual in degree $r$.  Consequently

$$
o_r^{\mathrm{hex}}\otimes1=0
\tag{4.2}
$$

in the rationalized quotient of (3.1).  If the integral hexagon class has
already vanished and $C_0$ has been chosen, then

$$
C_r^{\mathbf Q}-C_0\in H_r(q)\otimes\mathbf Q
\tag{4.3}
$$

and its pentagon image is $-\eta_r(C_0)$.  Hence

$$
o_r^{\mathrm{pent}}\otimes1=0.
\tag{4.4}
$$

Both possible failures are therefore finite torsion phenomena.  There is
no missing characteristic-zero direction at any stage.  The all-degree
explicit-lift problem is precisely to show that the two torsion classes
vanish integrally along one compatible recursion.

This assertion persists after an integral choice which is not the
particular coefficient of the initially chosen $F_1$.  Indeed, let
$C_r^{\mathbf Q}$ be the coefficient of a rational branch and let
$C_r$ be any integral joint solution at the same stage.  Their difference

$$
Z_r=C_r-C_r^{\mathbf Q}
\tag{4.5}
$$

satisfies all three homogeneous linearized $GT_1$ relations in degree
$r$.  Thus $Z_r$ is a degree-$r$ element of the rational Lie algebra of
the pro-unipotent group $GT_1$.  Exponentiating $Z_r$ and translating the
rational branch changes its degree-$r$ coefficient by $Z_r$ and changes
no lower degree.  The translated all-degree rational branch therefore
agrees with the chosen integral truncation.  Inductively, every successful
integral prefix may be used as the base of the next torsion test.

## 5. Degree five

In degree five, v15 gives the integral common hexagon lattice

$$
H_5^{\mathbf Z}=\mathbf Z(U+2V)\oplus\mathbf ZW.
\tag{5.1}
$$

V30 replaces the ambient rank-$54$ pentagon target by

$$
\mathcal B_5
=\bigoplus_{i+j+k=5\atop i,j,k\geq1}L_{i,j,k}(A,B,C),
\qquad\operatorname{rank}\mathcal B_5=30.
\tag{5.2}
$$

The actual varying pentagon direction is much smaller still.  V16 proves

$$
[AABAC]P_5(W)=2,
\tag{5.3}
$$

so $P_5(W)$ is nonzero modulo $3$ in the full-support lattice.  Together
with the scalar gauge and the marked-lattice lemma of v13--v16, this makes
both classes (3.1)--(3.2) vanish at the first live stage and yields a
literal

$$
c_5\in N\cap\gamma_5F
\tag{5.4}
$$

lifting R07 through class five.

This also explains why "the Brunnian layer has rank $30$" is not a demand
for thirty independent correction parameters.  After the two hexagons,
the degree-five correction domain has rank two, and the pentagon variation
used by R07 is the one line detected by (5.3).  Rational integrability says
the branch defect lies on the available image; integrality asks whether it
lies on the marked integral image.

## 6. Recursive construction and its boundary

Starting from the explicit class-five word, repeat Theorem 2.1 at
$r=6,7,\ldots$.  At each stage:

1. compute the two residual classes $h_r$ and the Brunnian class $p_r$;
2. solve the affine marked hexagon lattice (2.4);
3. reduce the remaining pentagon defect to the full-support coordinates
   of v30;
4. solve the membership problem (2.9);
5. choose an actual representative in $N\cap\gamma_rF$.

If both obstruction classes vanish at every degree, the resulting partial
words are compatible and give an exact all-degree lift in the marked
lower-central completion.  V26 proves that no rational obstruction can
stop this recursion; v16 proves the first nontrivial integral step.

This conclusion is deliberately not promoted to an original
$\widehat{GT}$ lift.  The lower-central windows are not cofinal among all
finite $PB_4$ windows, and v24 gives an explicit reason.  Arbitrary finite
Brunnian chief layers remain governed by v25 and v27.  Therefore the road
to an Ihara witness has two distinct remaining gates:

$$
\boxed{
\begin{array}{l}
\text{(integral explicit branch)}\quad
o_r^{\mathrm{hex}}=o_r^{\mathrm{pent}}=0\text{ for every }r,\\
\text{(finite cofinal branch)}\quad
\text{absorption in every coupled finite Brunnian chief layer.}
\end{array}}
\tag{6.1}
$$

The first is now an explicit pair of integer-lattice tests in each degree;
the second cannot be replaced by the first.

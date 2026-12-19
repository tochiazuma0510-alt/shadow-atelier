# R07 filtered-affine degree-five repair v34

Author: Sol / 2026-08-25

Status: paper-proof candidate.  The homogeneous rank data have independent
machine replays in progress; verified=false.

This note repairs one formula in v13 without losing the class-five
existence theorem of v14--v16.

The error is precise.  A coface or the five-cycle automorphism is filtered,
but need not be homogeneous in Malcev coordinates.  Consequently the
degree-five residual of a word whose logarithm begins in degree three is
not obtained by applying the associated-graded map only to its
degree-five logarithmic component.  There is an affine contribution from
the degree-three component.

Thus v13 (3.3) and the displayed particular solution v13 (3.7) are
withdrawn.  The scaling identity v13 (3.4), rational consistency v13
(3.8), the scalar absorption criterion, and the class-five existence
conclusion remain true, for the corrected reasons below.

## 1. Filtered relation maps

Let

$$
\log f=h_3+F_5+O(6),
\qquad h_3=[X+Y,[X,Y]],
\tag{1.1}
$$

with zero degree-two and degree-four parts.  Each factor in either
hexagon or the ordered pentagon is obtained from $f$ by a filtered
homomorphism.  For such a homomorphism $\phi$, write

$$
\bigl(\log\phi(f)\bigr)_5
=
\phi_{3,5}(h_3)+\phi_{5,5}(F_5).
\tag{1.2}
$$

Here $\phi_{5,5}$ is the ordinary associated-graded action in degree five,
whereas $\phi_{3,5}$ records the degree-raising part of the filtered map.
The latter need not vanish.  For example, substitutions involving
$z=y^{-1}x^{-1}$ contain higher BCH terms, and the pure-braid rotation is
also represented by filtered group words rather than by only its
degree-one matrix.

All relation factors start in degree three.  Hence every BCH bracket
between two distinct factors starts in degree six.  Summing (1.2) over
the relevant ordered factors gives, in the rationalization of the
integral residual lattice,

$$
\boxed{
\beta_5(f)=\mathcal A_5(h_3)+\mathcal D_5(F_5).}
\tag{1.3}
$$

The linear map $\mathcal D_5$ is exactly the homogeneous correction map
used in v12 and v14--v16:

$$
\mathcal D_5(C)=
\left(
(1+\theta_*)C,\,
(1+\tau_*+\tau_*^2)C,\,
\nu_5(jC)
\right).
\tag{1.4}
$$

Only the affine base term $\mathcal A_5(h_3)$ was omitted in v13 (3.3).
In particular the omission does not alter the matrix, its rank, its
kernel, or the effect of multiplying by a genuine degree-five
correction.

## 2. The two covariance identities survive

Retain the literal words $f_b$ of v12 and put

$$
F_{n,b}=f_b^n,\qquad n\equiv1\pmod 9.
\tag{2.1}
$$

Since $\log(f_b^n)=n\log f_b$, both inputs in the right side of (1.3)
scale by $n$.  The degree-six lower bound on cross-factor BCH brackets
therefore proves the corrected scaling identity

$$
\boxed{\beta_5(n,b)=n\beta_5(1,b).}
\tag{2.2}
$$

This is v13 (3.4), now proved without the false assertion that the affine
term is zero.

Likewise

$$
d_b=f_0^{-1}f_b\in\gamma_5F_2\cap\ker q.
\tag{2.3}
$$

If $\Delta_b$ is its class in the marked correction lattice
$M_5(q)$, multiplication by $d_b$ changes the first residual by the
homogeneous derivative (1.4).  Therefore

$$
\boxed{
\beta_5(1,b)=\beta_5(1,0)+\mathcal D_5(\Delta_b).}
\tag{2.4}
$$

Thus the normalizer parameter still changes only the representative of
the same obstruction class.

## 3. Rational consistency comes from the torsor

Let $F^{\mathrm{rat}}$ be the all-degree rational $GT_1$ point supplied by
v26, normalized by

$$
\log F^{\mathrm{rat}}=h_3+G_5+O(6).
\tag{3.1}
$$

Because its exact relation residual is zero, (1.3) gives

$$
\mathcal A_5(h_3)+\mathcal D_5(G_5)=0.
\tag{3.2}
$$

For the literal base $f_0$, subtracting (3.2) from (1.3) yields

$$
\boxed{
\beta_5(1,0)
=-\mathcal D_5(G_5-F_5(0)).}
\tag{3.3}
$$

Hence the affine equation is consistent over $\mathbf Q$.  The particular
solution is the difference between the rational torsor branch and the
literal base; it is not, in general, $-F_5(0)$.  This replaces v13
(3.7) and proves v13 (3.8) by a correct route.

## 4. The mod-three gate still proves integral existence

Put

$$
\Lambda_5=\operatorname{gr}_5F_2,\qquad
M_5(q)=
\operatorname{im}\left(
\ker q\cap\gamma_5F_2\longrightarrow\Lambda_5
\right).
\tag{4.1}
$$

V14, strengthened in v32, proves

$$
M_5(q)\otimes\mathbf Z_3
=\Lambda_5\otimes\mathbf Z_3.
\tag{4.2}
$$

V15--v16, using the pinned two-implementation E-DIM rational-rank
calibration, establish that $\mathcal D_5$ has rational rank five and
possesses a rank-five minor which is a $3$-adic unit; equivalently,

$$
\operatorname{rank}_{\mathbf F_3}(\mathcal D_5\bmod3)=5.
\tag{4.3}
$$

For completeness, an integral matrix of rational rank $k$ with a
$k$-minor which is a $p$-adic unit has

$$
D(\mathbf Z_p^d)
=
\operatorname{im}(D\otimes\mathbf Q_p)
\cap\mathbf Z_p^m.
\tag{4.4}
$$

Indeed, the selected $k$ columns form a basis of the rational column
space, and the selected $k$ rows recover their coefficients over
$\mathbf Z_p$.  All remaining rows then agree by rational consistency.

Apply (4.4) to (3.3), using (4.2)--(4.3).  The degree-five obstruction
class has zero $3$-primary component:

$$
\boxed{(\alpha_5)_{(3)}=0.}
\tag{4.5}
$$

More explicitly, let $J_5$ be the integral joint residual lattice, put

$$
I_5=\mathcal D_5(M_5(q)),\qquad
I_5^{\mathrm{sat}}
=
(\operatorname{im}(\mathcal D_5\otimes\mathbf Q))\cap J_5,
\tag{4.6}
$$

and let $\alpha_5=[\beta_5(1,0)]\in I_5^{\mathrm{sat}}/I_5$.
Let $t$ be its finite order.  Equation (4.5) says $\gcd(t,9)=1$.  Choose

$$
n\equiv0\pmod t,\qquad n\equiv1\pmod9
\tag{4.7}
$$

by the Chinese remainder theorem.  Equations (2.2), (2.4), and the
definition of $t$ then give an integral class
$C_5\in M_5(q)$ satisfying

$$
\mathcal D_5(C_5)=-\beta_5(n,b).
\tag{4.8}
$$

Choose a word
$c_5\in\ker q\cap\gamma_5F_2$ representing $C_5$.  The valid
homogeneous correction formula v12 (6.4) proves:

### Theorem 4.1 (AFFINE-REPAIRED CLASS-FIVE LIFT)

There exist $n\equiv1\pmod9$, an integer $b$, and
$c_5\in\ker q\cap\gamma_5F_2$ such that

$$
f_b^n c_5
\tag{4.9}
$$

has the exact R07 marked value and satisfies the two canonical hexagons
and the ordered pentagon modulo degree six.

Thus the class-five existence conclusions of v14 Theorem 3.1 and v16
Theorem 6.1 survive the filtered-affine correction.

## 5. What the incident changes

The repair separates existence from reconstruction:

$$
\begin{array}{c|c}
\text{statement}&\text{status after the repair}\\ \hline
\text{class-four literal base}&\text{unchanged}\\
\text{homogeneous map }\mathcal D_5&\text{unchanged}\\
\operatorname{rank}_{\mathbf F_3}\mathcal D_5=5&\text{unchanged}\\
\text{rational affine consistency}&\text{v26 torsor proof}\\
\text{integral marked class-five existence}&\text{Theorem 4.1}\\
\beta_5=\mathcal D_5(F_5)&\text{withdrawn}\\
\text{literal shortest }(n,b,c_5)&\text{still to be reconstructed.}
\end{array}
\tag{5.1}
$$

A machine producer must therefore evaluate the ordered group-level
hexagons and pentagon and collect their actual classes in
$\gamma_5/\gamma_6$.  Rational BCH coordinates alone are not integral
Hall coordinates.  This reconstruction is needed to print a witness word,
but it is not needed for the existence theorem above.

Nothing here supplies the higher-degree compatible sequence, the
cofinal finite Brunnian corrections, or an Ihara witness.

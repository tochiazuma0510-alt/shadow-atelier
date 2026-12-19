# R07 odd-adic marked fullness and the degree-six gate v32

Author: Sol / 2026-08-25

Status: paper-proof candidate for the lattice theorem; the quoted
degree-six rank over $\mathbf Q$ is an existing two-implementation
cross-checked calibration, not a Lean verification.

The degree-five argument in v14 used only the prime $3$, because that was
the live scalar obstruction.  The same proof actually determines the
marked correction lattice at every odd prime and in every degree.

Let

$$
F=F(x,y),\qquad
q:F\twoheadrightarrow
\bigl(G_{36}\times PSL(2,8)\bigr)\times C_3,
\qquad N=\ker q,
\tag{0.1}
$$

and put

$$
\Lambda_r=\gamma_rF/\gamma_{r+1}F,
\qquad
M_r(q)=\operatorname{im}\left(
N\cap\gamma_rF\longrightarrow\Lambda_r\right).
\tag{0.2}
$$

Then

$$
\boxed{\Lambda_r/M_r(q)\text{ is a finite }2\text{-group for every }
r\geq2.}
\tag{0.3}
$$

Thus the finite R07 marking creates no odd-primary denominator at any
lower-central stage.  Odd-primary failure, if present, belongs to the
relation matrix itself.

## 1. All odd primes at once

Set

$$
A=G_{36}\times PSL(2,8)
\tag{1.1}
$$

and let $q_A$ be the projection of $q$ to $A$.  The pinned finite-group
data used in v14 give

$$
|A^{\mathrm{ab}}|=16.
\tag{1.2}
$$

Consequently $A$ has no nontrivial $C_p$ quotient for any odd prime $p$.
The last $C_3$ coordinate of (0.1) is abelian, so

$$
N\cap\gamma_rF
=\ker(q_A)\cap\gamma_rF
\qquad(r\geq2).
\tag{1.3}
$$

Apply v14 Lemma 1.1 to $q_A$ for every odd $p$.  It gives

$$
M_r(q)\otimes\mathbf Z_p
=\Lambda_r\otimes\mathbf Z_p
\qquad(r\geq2,\ p\text{ odd}).
\tag{1.4}
$$

The quotient $\Lambda_r/M_r(q)$ is finite: if $E=\exp A$, then
$E\Lambda_r\subseteq M_r(q)$.  Equation (1.4) says that no odd prime
divides its order.  This proves (0.3).

### Corollary 1.1

For every integral homogeneous relation map

$$
\mathcal D_r:\Lambda_r\longrightarrow J_r
\tag{1.5}
$$

and every odd prime $p$,

$$
\boxed{
\mathcal D_r(M_r(q))\otimes\mathbf Z_p
=
\mathcal D_r(\Lambda_r)\otimes\mathbf Z_p.}
\tag{1.6}
$$

Hence the odd-primary part of the marked obstruction cokernel is exactly
the odd-primary part already visible in the unrestricted integral matrix
$\mathcal D_r$.  Computing a full Reidemeister--Schreier basis for
$M_r(q)$ is unnecessary for an odd-primary verdict.

This does not say that the marked lattice equals $\Lambda_r$ integrally.
Its possible discrepancy is entirely $2$-primary and must be retained in a
literal all-prime correction.

## 2. A general full-column local criterion

Let $D:\mathbf Z^d\to J$ be an integral map of rational rank $d$, and let
$p$ be a prime.  If

$$
\operatorname{rank}_{\mathbf F_p}(D\bmod p)=d,
\tag{2.1}
$$

then some $d\times d$ minor is a $p$-adic unit.  Therefore

$$
D(\mathbf Z_p^d)
=
\bigl(D(\mathbf Q_p^d)\bigr)\cap(J\otimes\mathbf Z_p).
\tag{2.2}
$$

In words: every integral residual which is rationally consistent has a
unique $p$-integral preimage.

Indeed, select the rows of a unit minor.  Their square matrix is invertible
over $\mathbf Z_p$, so those coordinates determine a unique element of
$\mathbf Z_p^d$.  Rational consistency then forces all remaining rows as
well.  This proves (2.2).

Combining (1.6) and (2.2) gives:

### Theorem 2.1 (ODD-FULL-COLUMN)

Suppose $\mathcal D_r$ has full rational column rank and full column rank
modulo an odd prime $p$.  Then every integral degree-$r$ R07 residual which
is consistent over $\mathbf Q$ has a correction in

$$
M_r(q)\otimes\mathbf Z_p.
\tag{2.3}
$$

Thus its marked degree-$r$ obstruction has zero $p$-primary part.

## 3. Degree six

The existing independent ideal-quotient and semidirect-model computations
give

$$
\operatorname{rank}\Lambda_6=9,\qquad
\dim_{\mathbf Q}\ker\mathcal D_6=0,
\qquad
\operatorname{rank}_{\mathbf Q}\mathcal D_6=9.
\tag{3.1}
$$

The durable records are
search/certs/edim56_20260806.json,
search/certs/edim_semidirect_c1c4_v1_20260806.json, and their independent
comparison
search/certs/edim_c4_crosscheck_v1_20260806.json.
This is cross-checked machine evidence for the homogeneous rank, not a
calculation of the affine R07 residual.

V26 and v31 prove that after any successful integral class-five prefix, an
all-degree rational branch can be retargeted to that prefix.  Its
degree-six affine equation is therefore rationally consistent.  Equation
(3.1) makes its rational correction unique.

The $3$-primary part of the next step is consequently reduced to one small
gate:

$$
\boxed{
\operatorname{rank}_{\mathbf F_3}(\mathcal D_6\bmod3)=9.}
\tag{3.2}
$$

If (3.2) holds, Theorem 2.1 gives a unique correction in
$M_6(q)\otimes\mathbf Z_3$ and proves that the degree-six marked obstruction
has no $3$-primary part.  If the rank drops, no negative conclusion follows;
one must test the actual affine residual in the enlarged mod-$3$ cokernel.

The exact Brunnian compression of v30 reduces the pentagon rows used in this
gate from the full

$$
\operatorname{rank}\operatorname{gr}_6PB_4
=W_3(6)+W_2(6)=116+9=125
\tag{3.3}
$$

to

$$
\operatorname{rank}\mathcal B_6
=W_3(6)-3W_2(6)=116-27=89.
\tag{3.4}
$$

Together with the two hexagon blocks, the matrix still has only nine
columns.  A canonical nonzero $9\times9$ minor modulo $3$ is therefore a
complete positive certificate for the $3$-adic degree-six gate.

## 4. What remains after the gate

Even a positive (3.2) is not yet a literal degree-six word.  The following
data remain necessary:

1. an actual class-five word, not only its existence class;
2. its exact degree-six affine residual;
3. the $2$-primary part of the marked lattice and relation cokernel;
4. an integral correction representative in $N\cap\gamma_6F$.

The first and fourth items are mechanical source-word reconstruction; the
mathematical reduction above shows that no odd-primary full-kernel
enumeration is needed.  After a literal class-six lift is obtained, v31
repeats the same test in degree seven.

None of these lower-central statements removes the separate cofinal finite
Brunnian-chief gate of v25.  They advance the explicit integral branch, not
yet the original $\widehat{GT}$ witness.

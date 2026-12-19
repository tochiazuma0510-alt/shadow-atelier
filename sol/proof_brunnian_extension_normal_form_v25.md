# Brunnian extension normal form for every finite $B_4$ window v25

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

V24 proves that four-forget kernels are not cofinal.  Nevertheless every
finite original $B_4$ window has a canonical two-layer decomposition: a
deletion-visible quotient on which the pentagon is automatic, followed by
a finite image of the Brunnian subgroup.  This note records that
decomposition and the exact remaining lifting statement.

## 1. Canonical exact sequence

Put

$$
G=PB_4,
\qquad
B=\operatorname{Brun}_4=\bigcap_{i=1}^4\ker(d_i:G\to PB_3).
\tag{1.1}
$$

The $B_4$ action permutes the four deletion maps, so

$$
B\triangleleft B_4.
\tag{1.2}
$$

Let $J\triangleleft B_4$ be any finite-index subgroup of $G$.  Define

$$
R_J=G/J,
\qquad
B_J=BJ/J\cong B/(B\cap J),
\qquad
V_J=G/BJ.
\tag{1.3}
$$

### Theorem 1.1 (BRUN-NF)

There is a canonical exact sequence of finite $B_4$-groups

$$
\boxed{
1\longrightarrow B_J\longrightarrow R_J
\longrightarrow V_J\longrightarrow1.}
\tag{1.4}
$$

Moreover $V_J$ is a finite quotient of the deletion image

$$
G/B\cong
\operatorname{im}\left(G\stackrel{(d_1,d_2,d_3,d_4)}
{\longrightarrow}PB_3^4\right).
\tag{1.5}
$$

#### Proof

Since both $B$ and $J$ are normal in $B_4$, so is $BJ$.  The third
isomorphism theorem gives (1.4), and the second isomorphism theorem gives
$BJ/J\cong B/(B\cap J)$.  The group $V_J=G/BJ$ is a quotient of $G/B$.
The first isomorphism theorem applied to the product deletion map gives
(1.5). $\square$

No choice of a four-forget quotient $Q^4$ occurs in (1.4).  The normal form
therefore applies to every finite $B_4$ window, including the coupled ones
excluded from v19--v23.

## 2. Pentagon support

For $f\in[F_2,F_2]$, let $D(f)$ be the ordered pentagon defect.  BRUN-DEF
states

$$
D(f)\in B.
\tag{2.1}
$$

Consequently

$$
D(f)=1\quad\text{in }V_J
\tag{2.2}
$$

for every $J$ and every commutator word $f$.  At the full window $R_J$,
the defect has the more precise type

$$
\overline{D(f)}\in B_J.
\tag{2.3}
$$

### Corollary 2.1

The pentagon part of the passage from the coarse quotient $V_J$ to the
actual quotient $R_J$ is exactly a lifting problem in the finite normal
group $B_J$.  There is no pentagon obstruction in the quotient $V_J$.

This does not separate the other gates: changing $f$ by a word $w$ also
changes the two hexagons and the induced automorphism.  Hence the correct
one-step equation is still the joint ONE-STEP-REL equation, with its
pentagon coordinate now known to take values in $B_J$.

## 3. Cofinal form of the remaining problem

Choose a nested cofinal sequence of isolated windows

$$
J_1\geq J_2\geq\cdots.
\tag{3.1}
$$

For each $n$, (1.4) gives

$$
1\longrightarrow B_n\longrightarrow R_n
\longrightarrow V_n\longrightarrow1,
\qquad
B_n=B/(B\cap J_n).
\tag{3.2}
$$

The transition maps preserve these exact sequences.  Let
$f_n$ be a compatible coarse R07 component through the deletion-visible
quotients.  A correction $w_{n+1}$ at the next stage must satisfy

$$
\rho_1(f_nw_{n+1})=1,
\qquad
\rho_2(f_nw_{n+1})=1,
\qquad
\overline{D(f_nw_{n+1})}=1\text{ in }B_{n+1},
\tag{3.3}
$$

together with the unit, charming, onto, and automorphism gates.

### Theorem 3.1 (Brunnian completion criterion)

Fix the R07 component at the initial window.  It extends to an original
$\widehat{GT}$ element if and only if, for every finite depth $n$, there is
a compatible sequence of admissible corrections satisfying (3.3) through
level $n$.

#### Proof

For each level, ONE-STEP-REL identifies admissible solutions of (3.3) with
the exact reduction fibre.  The fibres form a finite-branching tree.  A
solution to every finite depth gives an infinite branch by Koenig's lemma;
the inverse-limit/Main-Line theorem turns that branch into an original
$\widehat{GT}$ element.  Conversely, the reductions of any such element
give solutions at every finite depth. $\square$

The point of Theorem 3.1 is not the compactness argument, which was already
in v3.  It identifies the one group which has to be controlled at every
stage: the finite Brunnian image $B_n$.  Work on further independent
$B_3$ factors changes the deletion-visible quotient $V_n$ but cannot by
itself solve (3.3).

## 4. Abelian and nonabelian Brunnian chief layers

Refine (3.2) by a relative chief series of $B_4$-stable normal subgroups in
the finite group $B_n$.  Each elementary abelian chief factor is a finite
$B_4$-module.  At such a factor, the third coordinate of (3.3), together
with the two hexagons, is the affine linear map of v3, Theorem 5.1.  Under actual
typing, FC-13', FC-14, and admissibility, the UU inverse

$$
\gamma=-(\sigma\mathbf D_3)^{-1}\sigma\beta
\tag{4.1}
$$

is a closed-form correction.  V15--v16 prove the first degree-five
three-primary instance of the joint rank gate.

At a nonabelian chief factor, v3, Theorem 6.2 gives the exact finite
nonlinear test; no general torsor or averaging argument is available.

Thus the remaining proof obligation is now stated without a hidden
cofinality gap:

$$
\boxed{
\begin{array}{l}
\text{construct the compatible deletion-visible R07 components, and}\
\text{prove actual-residual absorption in every finite Brunnian chief
layer of (3.2).}
\end{array}}
\tag{4.2}
$$

Success gives the Ihara witness.  Failure at one complete typed fibre gives
a fake certificate.  The current papers establish the normal form and the
first linear gate, not the universal absorption assertion in (4.2).

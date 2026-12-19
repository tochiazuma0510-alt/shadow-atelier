# Relative dihedral formation lift v18

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

This note gives a positive all-stage theorem between the pure dihedral lift
and the still-open cofinal $B_4$ lift. For R07, one can choose a single
profinite representative which agrees with an arithmetic dihedral lift in
every finite quotient not containing $PSL(2,8)$ as a composition factor.
Thus all GT equations and the automorphism gate hold simultaneously in
every such finite window.

The result is stronger than prosolvable or pronilpotent compatibility. It
does not solve the remaining $PSL(2,8)$-bearing formation.

## 1. Formation separation

Put

$$
S=PSL(2,8),
\tag{1.1}
$$

and let $\mathcal C_S$ be the class of finite groups with no composition
factor isomorphic to $S$. This class is closed under quotients, finite
subdirect products, and extensions. Write $F^{\mathcal C_S}$ for the
pro-$\mathcal C_S$ completion of $F=F(x,y)$.

### Lemma 1.1

For every epimorphism $q_S:\widehat F\twoheadrightarrow S$, the map

$$
(q_S,\pi_{\mathcal C}):
\widehat F\longrightarrow S\times F^{\mathcal C_S}
\tag{1.2}
$$

is onto.

#### Proof

Let $Q\in\mathcal C_S$ be a finite quotient of $F$. The image of
$F\to S\times Q$ is subdirect. If it were proper, Goursat's lemma would
give a common nontrivial quotient of $S$ and $Q$. Since $S$ is simple, that
quotient would be $S$, contradicting the definition of $\mathcal C_S$.
Thus $F\to S\times Q$ is onto for every $Q$.

The image of $\ker q_S$ in $F^{\mathcal C_S}$ is compact and hence closed;
the finite statement makes it dense. Therefore it is the whole completion,
which is equivalent to (1.2). $\square$

### Corollary 1.2

For each $\delta\in S$ there exists $d_\delta\in\widehat F$ such that

$$
q_S(d_\delta)=\delta, \qquad
\pi_{\mathcal C}(d_\delta)=1.
\tag{1.3}
$$

Every homomorphism from $F$ to a finite group in $\mathcal C_S$ kills
$d_\delta$. Moreover
$d_\delta\in[\widehat F,\widehat F]$, because every finite abelian group
belongs to $\mathcal C_S$.

The choice can be made recursively and compatibly: on a nested cofinal
sequence of finite $\mathcal C_S$ quotients, choose the least extension of
the previous word in the nonempty fibre over $(\delta,1)$. The same Goursat
argument applied to each transition kernel proves that every prefix extends.

## 2. Arithmetic dihedral basepoint

Let $a_e$, with $e\in\{07,40\}$, be one of the two marked rows. Its marked
word quotient has the direct-product form

$$
q=(q_D,q_S):\widehat F\longrightarrow D\times S,
\tag{2.1}
$$

where $D$ contains the $G_{36}$ coordinates and the auxiliary abelian
$C_3$ coordinate. In particular $D$ is solvable, so
$D\in\mathcal C_S$.

Let $d_e$ be the pure dihedral reduction of $a_e$. The workshop theorem
DIH-ARITH, used in relative theorem v3, supplies

$$
\sigma_e\in G_{\mathbf Q}, \qquad
(\widehat m_e,F_e):=\operatorname{Ih}(\sigma_e)\in\widehat{GT},
\tag{2.2}
$$

whose dihedral reduction is $d_e$. Hence the $D$ coordinates of $q(F_e)$
and $a_e$ agree. Define

$$
\delta_e=q_S(F_e)^{-1}q_S(a_e)\in S.
\tag{2.3}
$$

Choose $d_{\delta_e}$ by Corollary 1.2 and put

$$
\boxed{
F_e^{\mathcal C}=F_e d_{\delta_e}, \qquad
G_e^{\mathcal C}=(\widehat m_e,F_e^{\mathcal C}).}
\tag{2.4}
$$

Because $D$ is a $\mathcal C_S$ quotient,
$q_D(d_{\delta_e})=1$. Therefore

$$
q(F_e^{\mathcal C})=q(a_e).
\tag{2.5}
$$

The global cyclotomic coordinate remains $\widehat m_e$; it need only
reduce to the displayed finite coordinate $m=0$.

## 3. The formation lift theorem

### Theorem 3.1

For $e=07$ or $40$, the single profinite pair
$G_e^{\mathcal C}$ has exact marked value $a_e$ and satisfies

1. both canonical hexagons;
2. the ordered five-coface pentagon; and
3. the induced-automorphism side gate

in every finite window whose ambient group belongs to $\mathcal C_S$.
These components are compatible under every reduction between such
windows.

#### Proof

Let $\varphi:F\to Q$ with finite $Q\in\mathcal C_S$. Then
$\varphi(d_{\delta_e})=1$, so

$$
\varphi(F_e^{\mathcal C})=\varphi(F_e).
\tag{3.1}
$$

For a pentagon coface, compose the relevant map $F_2\to PB_4$ with a
finite quotient $PB_4\to Q$. Equation (3.1) applies to all five cofaces,
so the pentagon for $F_e^{\mathcal C}$ is literally the pentagon for the
arithmetic element $F_e$. The two hexagons are identical for the same
reason. On a finite $\mathcal C_S$ quotient of $F_2$, the induced
endomorphism is also identical to that of the arithmetic pair and is
therefore an automorphism.

All components are images of the single pair (2.4), hence are
reduction-compatible. $\square$

### Corollary 3.2

If (2.4) fails a GT relation in a finite typed $B_4$ window, the ambient
finite $PB_4$ quotient has $PSL(2,8)$ as a composition factor. In
particular, all finite solvable and nilpotent windows pass simultaneously.

## 4. Effect on the witness/fake problem

This is the useful generalization of the pure dihedral theorem:

$$
\text{arithmetic dihedral basepoint}
+
\text{relative simple-factor correction invisible off }PSL(2,8).
\tag{4.1}
$$

It makes searches over unrelated simple types redundant for this
representative. A decisive negative window must carry the same
$PSL(2,8)$ factor that creates the index-three arithmetic correlation in
the 972 roof.

There is an important limitation. A deeper extension may have an abelian
chief factor while its total ambient quotient already contains
$PSL(2,8)$. Such an ambient group is not in $\mathcal C_S$, so Theorem 3.1
does not automatically absorb that step. The remaining problem is

$$
\boxed{\text{the full relative }B_4\text{ obstruction tree inside finite
groups carrying a }PSL(2,8)\text{ composition factor}.}
\tag{4.2}
$$

An infinite compatible branch in (4.2) would give an original
$\widehat{GT}$ lift and hence, for the pinned nonarithmetic row, an Ihara
witness. One complete empty typed fibre would give a finite fake
certificate. Neither terminal is asserted here.

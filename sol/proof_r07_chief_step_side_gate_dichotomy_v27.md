# R07 chief-step side-gate dichotomy v27

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

The Brunnian completion criterion v25 leaves relation absorption and several
side gates at each chief layer.  Two of those side gates have a much simpler
form than a general search suggests.

At a minimal normal layer:

1. the commutator-representative part of charming is either available for
   every correction or only for the identity correction;
2. an endomorphism which is already an automorphism below the layer is
   either an automorphism upstairs or kills the whole layer and lands in a
   complement.

In particular every nonabelian chief layer has the full
commutator-correction domain.  At a nonsplit chief extension, onto is
automatic once descent and the lower automorphism are established.

These statements do not solve the three relation equations.  They remove
two independent side-gate uncertainties from the nonlinear chief problem.

## 1. Setup

Let

$$
1\longrightarrow V\longrightarrow G
\stackrel{\pi}{\longrightarrow}\overline G\longrightarrow1
\tag{1.1}
$$

be an exact sequence of finite groups in which $V$ is a minimal nontrivial
normal subgroup of $G$.  Thus

$$
V\cong C_p^d
\quad\text{or}\quad
V\cong S^t
\tag{1.2}
$$

for a nonabelian finite simple group $S$.

Let $F=F(x,y)\twoheadrightarrow G$ be a marked epimorphism.  Corrections at
this layer are represented by elements of $V$; they do not alter the
marked point in $\overline G$.

## 2. The charming correction domain

### Theorem 2.1 (CHARM-CHIEF)

An element $v\in V$ has a representative in $[F,F]$ if and only if

$$
v\in V\cap G'.
\tag{2.1}
$$

Moreover

$$
\boxed{V\cap G'=1\quad\text{or}\quad V\cap G'=V.}
\tag{2.2}
$$

The second alternative always holds when $V$ is nonabelian.  If the first
alternative holds, then $V$ is central of prime order.

#### Proof

The image of $[F,F]$ under an epimorphism $F\twoheadrightarrow G$ is
exactly $G'$, proving (2.1).  The intersection $V\cap G'$ is normal in
$G$.  Minimal normality of $V$ therefore gives (2.2).

If $V$ is nonabelian, then it is a direct product of isomorphic
nonabelian simple groups and is perfect.  Hence

$$
V=V'\leq G',
\tag{2.3}
$$

so the second alternative holds.

If $V\cap G'=1$, then

$$
[G,V]\leq V\cap G'=1.
\tag{2.4}
$$

Thus $V\leq Z(G)$.  Every subgroup of a central subgroup is normal in
$G$; minimal normality consequently forces $V$ to have no nontrivial
proper subgroup, so $V\cong C_p$. $\square$

### Corollary 2.2

Let a current representative $f$ already lie in $[F,F]$.  At a
nonabelian chief layer, every correction value $v\in V$ can be represented
by a word $w\in[F,F]$, and $fw$ is again a commutator representative.
Thus charming imposes no further restriction on the nonlinear correction
variable.

At an abelian chief layer, the same is true exactly when $V\leq G'$.  In
the exceptional case $V\cap G'=1$, the only correction which preserves the
commutator representative is $v=1$.

This is a statement about the correction value in the actual marked
quotient.  If a typed PB3 correction group $W$ embeds in several copies of
a PB4 chief factor, Theorem 2.1 is applied to $W$ (or to a relative chief
factor of $W$), not by replacing $W$ with the ambient PB4 factor.

## 3. The onto/automorphism dichotomy

Let $T:G\to G$ be an endomorphism which preserves $V$ and induces

$$
\overline T:\overline G\longrightarrow\overline G.
\tag{3.1}
$$

This is the situation after the word formula has been proved to descend at
the finer level.

### Theorem 3.1 (ONTO-CHIEF)

Assume $\overline T$ is an automorphism.  Then exactly one of the following
holds:

$$
\boxed{
\begin{array}{ll}
\text{(A)}&\ker T=1,\quad T\in\operatorname{Aut}(G);\\
\text{(B)}&\ker T=V,\quad T(G)\text{ is a complement to }V\text{ in }G.
\end{array}}
\tag{3.2}
$$

Equivalently,

$$
\boxed{T\text{ is onto}\iff T|_V\text{ is nontrivial}.}
\tag{3.3}
$$

#### Proof

If $g\in\ker T$, then

$$
\overline T(\pi(g))=\pi(T(g))=1.
\tag{3.4}
$$

Since $\overline T$ is injective, $g\in V$.  Thus $\ker T\leq V$.
The kernel is normal in $G$, so minimal normality gives

$$
\ker T=1\quad\text{or}\quad\ker T=V.
\tag{3.5}
$$

In the first case $T$ is injective and hence bijective because $G$ is
finite.

In the second case $T(G)\cong G/V$.  It maps onto $\overline G$.  If
$T(g)\in T(G)\cap V$, then

$$
1=\pi(T(g))=\overline T(\pi(g)),
\tag{3.6}
$$

so $g\in V$ and hence $T(g)=1$.  Therefore

$$
T(G)\cap V=1,\qquad T(G)V=G,
\tag{3.7}
$$

which says that $T(G)$ is a complement.  Formula (3.3) is the same
dichotomy restricted to $V$. $\square$

### Corollary 3.2 (nonsplit layers)

If the extension (1.1) has no complement, every endomorphism $T$ which
induces an automorphism of $\overline G$ is automatically an automorphism
of $G$.

Thus at a nonsplit chief step the onto gate requires no search after:

1. the candidate word map has been proved to descend to $G$; and
2. its reduction is the settled automorphism already chosen below.

### Corollary 3.3 (one-bit split test)

At a split chief step, onto can fail only through alternative (B).  A
single certificate

$$
v\in V,\qquad T(v)\ne1
\tag{3.8}
$$

proves that $T$ is an automorphism.  Conversely, to certify failure one
must prove that $T$ kills all of $V$; it is not enough to find one element
whose image is trivial.

The familiar Frattini sufficient condition is recovered immediately.  If
$V\leq\Phi(G)$, then $G$ has no complement to $V$, so Corollary 3.2
applies.

## 4. R07 specialization

On the constant R07 branch one keeps

$$
m=0,\qquad 2m+1=1.
\tag{4.1}
$$

Hence the integer/unit gate is automatic at every refinement.  For a
relative chief step on which the actual correction group is a minimal
normal subgroup $V$ of the relevant finite marked $F_2$ quotient, the
side-gate ledger becomes

$$
\begin{array}{c|c}
\text{gate}&\text{chief-step reduction}\\ \hline
\text{exact lower marking}&\text{automatic for }v\in V\\
\text{unit}&\text{automatic by (4.1)}\\
\text{commutator representative}&
V\leq G'\text{ gives every }v;\ V\cap G'=1\text{ gives only }1\\
\text{onto/automorphism}&
\text{automatic if nonsplit; otherwise the one bit }T|_V\ne1.
\end{array}
\tag{4.2}
$$

In particular, for a nonabelian chief factor $S^t$, marking, unit, and the
commutator-representative gate impose no restriction on the correction
value.  Once descent is proved, onto is automatic unless the chief
extension is split, and in the split case it is exactly the one-bit test
(3.8).

## 5. What remains at a nonabelian Brunnian layer

The nonlinear residual formulas of NA-1 still have to be solved:

$$
\rho_1(fw)=1,\qquad
\rho_2(fw)=1,\qquad
\rho_3(fw)=1.
\tag{5.1}
$$

The present theorem does not make the map
$w\mapsto(\rho_1,\rho_2,\rho_3)$ surjective and does not identify the
typed PB3 correction group with the whole PB4 chief factor.  It does,
however, remove the following false sources of extra complexity:

1. there is no separate charming restriction on a nonabelian chief
   correction;
2. there is no onto search at a nonsplit chief extension;
3. at a split extension, onto is one restriction test, not another
   enumeration of the full relation fibre.

Therefore the remaining load-bearing nonabelian question is the literal
three-relation fibre (5.1), together with the exact PB3-to-PB4 correction
domain and, only in the split case, the test $T|_V\ne1$.

# R07 perfect-factor decoupling v21

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

V20 used scalar powers to cross every prime-to-$3$ marked extension of the
$PSL(2,8)$ factor. There is a second, complementary theorem: if the refined
factor itself is perfect, then no restriction on the prime divisors of its
kernel is needed. Goursat separates it completely from the solvable
dihedral factor.

Combined with the four-forget identity v19, every compatible tower of
perfect marked factors has a coherent $B_4$ component. Therefore a
$3$-primary obstruction can be genuine only after either perfectness or the
four-forget product form is lost.

## 1. Finite perfect-factor separation

Throughout this note, $[\widehat F,\widehat F]$ denotes the closed
topological derived subgroup. Let

$$
D=G_{36}\times C_3
\tag{1.1}
$$

be the solvable marked factor, and let $g_{07}\in D$ be the R07
$f$-coordinate. Since R07 is charming,

$$
g_{07}\in D'.
\tag{1.2}
$$

Let
$T$ be any finite perfect marked quotient of $F=F(x,y)$:

$$
q_T:F\twoheadrightarrow T, \qquad T'=T.
\tag{1.3}
$$

Assume the marked dihedral map $q_D:F\twoheadrightarrow D$ is the pinned
one.

### Lemma 1.1

The joint map

$$
(q_D,q_T):F\longrightarrow D\times T
\tag{1.4}
$$

is onto.

#### Proof

Its image is subdirect. A proper subdirect product would, by Goursat's
lemma, give a common nontrivial quotient $U$ of $D$ and $T$. Since $D$ is
solvable, $U$ is solvable. Since $T$ is perfect, every quotient of $T$ is
perfect. A finite solvable perfect group is trivial, a contradiction.
$\square$

### Lemma 1.2

There exists $f_T\in[F,F]$ such that

$$
q_D(f_T)=g_{07}, \qquad q_T(f_T)=1.
\tag{1.5}
$$

#### Proof

By Lemma 1.1 the joint quotient is $D\times T$, whose derived subgroup is
$D'\times T$. The tuple $(g_{07},1)$ belongs to this derived subgroup by
(1.2). For every epimorphism $F\twoheadrightarrow Q$, the image of
$[F,F]$ is $Q'$. Hence a preimage $f_T\in[F,F]$ exists. $\square$

### Theorem 1.3

The pair $(m,f)=(0,f_T)$ is a settled $B_3$ lift of R07 to $D\times T$.
The same word gives a $B_4$ component in $(D\times T)^4$.

#### Proof

In the $D$ coordinate, the pair is exactly the R07 shadow. In the $T$
coordinate it is the identity shadow. Both hexagons and the induced
automorphism gate therefore hold coordinatewise. The $B_4$ pentagon and
the four-forget automorphism gate follow from v19, Theorem 3.1.
$\square$

The proof is constructive in the finite sense: enumerate words in
$[F,F]$ in a fixed order and stop at the first one with image
$(g_{07},1)$. It does not require enumerating candidate pentagon
corrections.

## 2. A compatible inverse-limit word

Let

$$
T_1\longleftarrow T_2\longleftarrow T_3\longleftarrow\cdots
\tag{2.1}
$$

be an inverse system of finite perfect marked quotients. For each $n$, set

$$
\mathcal F_n=
\{f\in[\widehat F,\widehat F]:
q_D(f)=g_{07},\ q_{T_n}(f)=1\}.
\tag{2.2}
$$

Every $\mathcal F_n$ is nonempty by Lemma 1.2 and is closed in the compact
group $[\widehat F,\widehat F]$. Any finite collection has nonempty
intersection: choose a common finer stage and apply Lemma 1.2 there.
Therefore compactness gives

$$
\bigcap_n\mathcal F_n\ne\varnothing.
\tag{2.3}
$$

### Theorem 2.1

There is one profinite commutator word $f_{\mathrm{perf}}$ which has exact
R07 dihedral mark and is the identity in every $T_n$. Consequently it gives
compatible settled $B_3$ lifts and compatible four-forget $B_4$ components
through the whole tower.

A literal recursive representative can be obtained by choosing, at each
finite stage, the least extension of the previous word. Nonemptiness of
every extension fibre follows from the same direct-product argument applied
at the common finer stage.

## 3. Consequence for the remaining obstruction

V20 and v21 cover two overlapping regions:

$$
\begin{array}{c|c}
\text{kernel of the marked }PSL(2,8)\text{ extension}&\text{reason it lifts}\\
3'\text{ kernel}&\widehat{\mathbf Z}\text{-idempotent/CRT (v20)}\\
\text{arbitrary kernel but perfect total factor}&\text{Goursat decoupling (v21)}.
\end{array}
\tag{3.1}
$$

Hence a remaining four-forget obstruction must involve a marked factor
whose kernel has nontrivial $3$-part and whose total group is not perfect.
Even this is only a necessary location, not a proof of obstruction.

The full cofinal $B_4$ problem is still broader: refinements below a
four-forget product need not themselves be four-forget products of a single
$B_3$ factor. Those coupled PB4 extensions are the present terminal.

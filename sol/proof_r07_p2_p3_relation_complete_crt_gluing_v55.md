# R07 relation-complete p=2/p=3 CRT gluing v55

Author: Sol / 2026-08-25

Status: paper-proof repair; `verified=false`, `cross_checked=false` for the
combined word.  The two prime-local input rows are independently
cross-checked.  This note supersedes the source-only gluing argument in v54:
equality in the source quotient alone does not determine the five $Q_4$
coface values.

Let

$$
A=G_{36}\times PSL(2,8)
$$

with its fixed marked generators, and let

$$
\alpha:F_2\longrightarrow A
\tag{0.1}
$$

be the coarse evaluation map.  For $p=2,3$, let $Q_p$ be the source
$p$-group and let $Q_{4,p}$ be the frozen PB4 $p$-group used by the row-36
literal canary.  The five printed coface substitutions define
homomorphisms

$$
c_{p,j}:F_2\longrightarrow Q_{4,p}\qquad(1\le j\le5).
\tag{0.2}
$$

Put

$$
\Phi_p(w)=
\bigl(w|_{Q_p},c_{p,1}(w),\ldots,c_{p,5}(w)\bigr)
\in E_p:=Q_p\times Q_{4,p}^{5}.
\tag{0.3}
$$

Each $\Phi_p$ is a homomorphism and $E_p$ is a finite $p$-group.

The independently replayed rows `P2R00004` and `P3R00023` supply signed
words $w_2,w_3\in F_2$ with

$$
\alpha(w_2)=\alpha(w_3)=g_{07},
\qquad
\Phi_2(w_2)=1,
\qquad
\Phi_3(w_3)=1.
\tag{0.4}
$$

Here (0.4) uses the final `jstar_z_joint_coords.Qp_coords`, not the raw
kernel-row field `q_coords`.  It also uses all five recorded
`coface_factor_coords`, which are zero for these two survivors.

Then there is one ordinary signed word $w_{23}\in F_2$ such that

$$
\boxed{
\alpha(w_{23})=g_{07},\qquad
\Phi_2(w_{23})=1,\qquad
\Phi_3(w_{23})=1.}
\tag{0.5}
$$

Consequently the same word passes both corrected prime-local row-36
literal canaries: both gentle hexagons, all five coface factors and hence
the printed ordered A.18 product, charming, and onto.  This is still a
fixed-row finite canary, not a named cofinal rung or a typed B4-shadow
witness.

## 1. Relative coprime gluing

We use the following elementary lemma.

### Lemma 1.1 (RELATIVE-CRT-WORD)

Let $F$ be a group, $\alpha:F\to A$ a homomorphism, and
$\phi_p:F\to E_p$ homomorphisms to finite $p$-groups for distinct primes
$p$ in a finite set $P$.  Suppose that, for a fixed $g\in A$ and fixed
$t_p\in E_p$, there is a word $w_p\in F$ with

$$
\alpha(w_p)=g,\qquad \phi_p(w_p)=t_p
\tag{1.1}
$$

for every $p\in P$.  Then there is one $w\in F$ satisfying all equations
(1.1) simultaneously.

#### Proof

Choose $w_0\in F$ with $\alpha(w_0)=g$ and put $K=\ker\alpha$.  For each
$p$ set

$$
K_p=\phi_p(K)\le E_p,
\qquad
d_p=\phi_p(w_0)^{-1}t_p\in K_p.
\tag{1.2}
$$

The membership $d_p\in K_p$ follows from
$w_0^{-1}w_p\in K$.  The image

$$
J=\operatorname{im}\left(K\longrightarrow\prod_{p\in P}K_p\right)
\tag{1.3}
$$

projects onto every factor by the definition of $K_p$.

For two distinct primes, Goursat's lemma says that a proper subdirect
product would give a common nontrivial quotient of the two factor groups.
A nontrivial quotient of a finite $p$-group is a nontrivial $p$-group, so
two factors of coprime order have no such quotient.  Hence the two-factor
image is the full product.  Induction on $|P|$ gives

$$
J=\prod_{p\in P}K_p.
\tag{1.4}
$$

Choose $k\in K$ mapping to $(d_p)_p$ and set $w=w_0k$.  Then
$\alpha(w)=g$ and $\phi_p(w)=t_p$ for every $p$. $\square$

The lemma is constructive in a finite instance.  In the present two-prime
identity-target case there is a much shorter construction (v56).  Put

$$
d=w_2^{-1}w_3,\qquad
o_p=|\langle\Phi_p(d)\rangle|.
\tag{1.5}
$$

Choose a balanced CRT integer

$$
a\equiv0\pmod{o_2},\qquad a\equiv1\pmod{o_3}.
\tag{1.6}
$$

Then one may take explicitly

$$
\boxed{w_{23}=w_2d^a.}
\tag{1.7}
$$

Indeed the $2$-coordinate of $d^a$ is killed, while its $3$-coordinate is
unchanged and converts that of $w_2$ into that of $w_3$.  Thus no product
BFS is required and no inverse-limit choice is involved.

## 2. Application to the frozen survivor rows

Apply Lemma 1.1 with

$$
F=F_2,\quad P=\{2,3\},\quad
\phi_p=\Phi_p,\quad t_2=t_3=1,\quad g=g_{07}.
\tag{2.1}
$$

Premise (1.1) is exactly (0.4).  Thus (0.5) follows.

This repairs the precise gap in v54.  Its source-image equality

$$
\operatorname{im}(F_2\to\Gamma_2\times Q_3)
=\Gamma_2\times Q_3
\tag{2.2}
$$

is useful but, by itself, allows an arbitrary preimage of the desired
source tuple.  Such a preimage need not have the same five $Q_{4,p}$
coface values as either survivor.  Lemma 1.1 instead performs Goursat on
the kernel of the common coarse map after adjoining every load-bearing
$p$-primary evaluation coordinate.

## 3. Preservation of every recorded gate

The word $w_{23}$ has the same $A\times Q_p$ source value as the selected
$p$-row.  The frozen theta and tau substitutions descend to automorphisms
of these source quotients.  Therefore both gentle hexagon residuals for
$w_{23}$ agree with the corresponding positive row.

Equation (0.5) is stronger than equality of the final pentagon residual:
each of the five ordered coface factors is individually the identity in
both $Q_{4,2}$ and $Q_{4,3}$.  Hence the literal product

$$
F E C B^{-1}A^{-1}
\tag{3.1}
$$

is the identity in both prime-local targets without reordering factors.

For the source image, retain the valid part of v54's Goursat calculation.
The frozen data give $|\Gamma_2^{\rm ab}|=16$, while $Q_3$ is a 3-group of
order $2187$.  Thus

$$
\Gamma_{23}=\Gamma_2\times Q_3.
\tag{3.2}
$$

The target source value is the product of the charming p=2 value and the
identity of $Q_3$, so it lies in $\Gamma_{23}'$.  Hence the combined
charming gate holds.  The induced endomorphism is onto on $\Gamma_2$ and
on $Q_3$ by the two frozen survivor tests; on their direct product it is
therefore onto.  The unit gate is common because $m=0$.

## 4. Exact computational successor and boundary

The shortest independent replay should not enumerate arbitrary words.
It should:

1. freeze the exact two survivor words and the common coarse map $\alpha$;
2. evaluate $d=w_2^{-1}w_3$ and its element orders $o_2,o_3$ in the two
   relation-complete targets;
3. solve the two scalar congruences (1.6) and output $w_{23}=w_2d^a$;
4. freely reduce the printed signed word without changing its value;
5. directly replay its coarse mark, both source $Q_p$ values, all ten
   coface values, both hexagons, charming, onto, and literal A.18.

A producer/checker replay of those five items can promote the combined
finite statement to `cross_checked`.  The theorem already proves
existence on the frozen canary semantics, but it does not prove
representative independence for a new B4-normal subgroup, does not name
`K2`, and supplies no cofinal ladder.  Therefore it proves neither a fake
certificate nor an Ihara witness.

# R07 three-kernel decoupling and nilpotent-kernel lift v22

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

This note closes the pure three-kernel part of the four-forget direction
left open in v20.
The prime-to-three scalar argument was not needed at a pure three-kernel
stage: Goursat's common quotient is then at most the auxiliary $C_3$, and
the R07 value is trivial in that quotient.  The derived-subgroup condition
can be imposed at the same time.

Consequently every compatible tower of marked
$PSL(2,8)$-extensions with three-group kernels has one coherent R07 word.
Combining this with a final CRT power also covers every kernel which is
$3'$-by-$3$; in particular it covers every nilpotent kernel.

The theorem concerns a marked $B_3$ factor and its four-forget $B_4$
product.  It does not identify arbitrary coupled refinements of that
$B_4$ product with four-forget products.

## 1. Fixed marked data

Put

$$
S=PSL(2,8),
\qquad
D=G_{36}\times C_3.
\tag{1.1}
$$

Let

$$
q_D:F=F(x,y)\twoheadrightarrow D
\tag{1.2}
$$

be the pinned marked quotient.  Write

$$
\bar g=(g_{07},1)\in G_{36}\times C_3
\tag{1.3}
$$

for the R07 word coordinate.  The recorded structure and the charming
condition give

$$
|G_{36}^{\mathrm{ab}}|=16,
\qquad
\bar g\in G_{36}'\times1,
\qquad
\operatorname{ord}(\bar g)=9.
\tag{1.4}
$$

In particular $G_{36}$ has no nontrivial three-group quotient.  Indeed,
every nontrivial finite three-group has a nontrivial $C_3$ quotient.

## 2. A finite three-kernel theorem

Let $T$ be a finite marked quotient of $F$ fitting into an exact sequence

$$
1\longrightarrow K\longrightarrow T
\stackrel{\rho}{\longrightarrow}S\longrightarrow1,
\qquad K\text{ a three-group},
\tag{2.1}
$$

where the marked generators of $T$ map to the pinned marked generators of
$S$.  Let

$$
H=\operatorname{im}\bigl(F\longrightarrow D\times T\bigr).
\tag{2.2}
$$

### Lemma 2.1 (the common quotient is at most $C_3$)

There are epimorphisms

$$
\alpha:D\twoheadrightarrow U,
\qquad
\beta:T\twoheadrightarrow U
\tag{2.3}
$$

such that

$$
H=\{(d,t):\alpha(d)=\beta(t)\},
\tag{2.4}
$$

and $U$ is either trivial or $C_3$.  Moreover

$$
G_{36}\times1\leq\ker\alpha.
\tag{2.5}
$$

#### Proof

The two coordinate projections of $H$ are onto, so Goursat's lemma gives
(2.3)--(2.4), allowing $U=1$ in the direct-product case.  Since $D$ is
solvable, $U$ is solvable.  The composition factors of $T$ consist of one
copy of $S$ and copies of $C_3$.  A solvable quotient cannot retain the
nonabelian simple factor $S$, hence every composition factor of $U$ is
$C_3$.  Thus $U$ is a three-group.

The image of $G_{36}$ in $U$ must be trivial: otherwise it would be a
nontrivial three-group quotient of $G_{36}$, contradicting (1.4).  Hence
$\alpha$ factors through the auxiliary $C_3$ in $D$.  It follows that
$U$ is a quotient of $C_3$, proving both assertions. $\square$

### Lemma 2.2 (commutator fibre)

The element $(\bar g,1)$ belongs to $H'$.  Consequently there is

$$
f_T\in[F,F]
\quad\text{with}\quad
q_D(f_T)=\bar g,
\qquad
q_T(f_T)=1.
\tag{2.6}
$$

#### Proof

By (2.5), every $(a,1)$ with $a\in G_{36}\times1$ belongs to the fibre
product (2.4).  Therefore

$$
(G_{36}'\times1,1)
\leq
\bigl((G_{36}\times1,1)\bigr)'
\leq H'.
\tag{2.7}
$$

Equation (1.4) puts $(\bar g,1)$ in the left side.  Since $F\twoheadrightarrow
H$, the image of $[F,F]$ is $H'$, giving (2.6). $\square$

### Theorem 2.3 (three-kernel R07 lift)

For every extension (2.1), the pair $(m,f)=(0,f_T)$ is a settled R07
$B_3$ shadow in the marked joint quotient $H$.  The same word gives an
exact $B_4$ component in the four-forget quotient $H^4$.

#### Proof

In the $D$ coordinate the pair is exactly R07.  In the $T$ coordinate it
is the identity pair.  Thus both canonical hexagons hold coordinatewise.

For completeness, the side gate also descends to the possibly proper
subdirect product $H$.  The product automorphism is the R07 automorphism
on $D$ and the identity on $T$.  Its images of the two marked generators
are evaluations of the corresponding free words in $H$, so it maps $H$
into $H$.  Its restriction is injective, being the restriction of a
product automorphism; finiteness of $H$ makes it bijective.  Hence the
$B_3$ shadow is settled.

The four-forget assertion is v19, Theorem 3.1. $\square$

This proof is existential but finite and deterministic: enumerate
commutator words in a fixed order and stop at the first word with the two
values in (2.6).  No pentagon search is required.

## 3. One word through a whole three-kernel tower

Let $\{T_i\}_{i\in I}$ be a cofiltered inverse system of finite compatible
marked extensions (2.1).  In the compact group
$[\widehat F,\widehat F]$, set

$$
\mathcal F_i=
\{f:q_D(f)=\bar g,\ q_{T_i}(f)=1\}.
\tag{3.1}
$$

Each $\mathcal F_i$ is nonempty by Lemma 2.2 and is closed.  Every finite
collection has nonempty intersection: take a common finer marked stage and
apply Lemma 2.2 there.  Compactness therefore gives

$$
\bigcap_{i\in I}\mathcal F_i\ne\varnothing.
\tag{3.2}
$$

### Theorem 3.1 (coherent three-kernel lift)

There is one profinite commutator word $f_{(3)}$ with exact R07 marked
value which is the identity in every $T_i$.  It gives compatible settled
$B_3$ shadows and compatible four-forget $B_4$ components throughout the
inverse system.

The compatibility is literal: all finite coordinates are evaluations of
the same element $f_{(3)}$.  A recursive representative system may be
chosen by fixing a word order and, at every finite stage, choosing the
least representative of a point in the nonempty common finer fibre.

### Corollary 3.2 (simultaneous lift over the whole class)

One may take the inverse system in Theorem 3.1 to be the class of **all**
finite compatible marked extensions of $S$ with three-group kernel.
Consequently one word $f_{(3)}$ works simultaneously in every such marked
quotient.

#### Proof

The class is cofiltered.  Given two marked extensions $T_1,T_2$, take the
joint marked image

$$
T_{12}=\operatorname{im}\bigl(F\longrightarrow T_1\times_S T_2\bigr).
\tag{3.3}
$$

It projects onto both $T_i$.  Its kernel over $S$ is a subgroup of
$K_1\times K_2$, hence is again a three-group.  The same construction works
for every finite collection.  The finite-intersection argument of Section
3 now applies to the entire class. $\square$

## 4. $3'$-by-$3$ kernels

The preceding theorem combines with the scalar idea of v20 in the useful
opposite order.  Suppose

$$
1\longrightarrow K\longrightarrow T\longrightarrow S\longrightarrow1
\tag{4.1}
$$

has a subgroup $N\triangleleft T$ such that

$$
|N|\text{ is prime to }3,
\qquad
K/N\text{ is a three-group}.
\tag{4.2}
$$

Apply Theorem 2.3 to $T/N$.  It gives $f_0\in[F,F]$ with

$$
q_D(f_0)=\bar g,
\qquad
q_{T/N}(f_0)=1.
\tag{4.3}
$$

Thus $h=q_T(f_0)$ lies in $N$.  If $e=\exp N$, choose

$$
n\equiv1\pmod9,
\qquad
n\equiv0\pmod e.
\tag{4.4}
$$

The congruences are compatible because $(e,3)=1$.  Then

$$
q_D(f_0^n)=\bar g,
\qquad
q_T(f_0^n)=h^n=1.
\tag{4.5}
$$

### Corollary 4.1 ($3'$-by-$3$ lift)

Every extension (4.1)--(4.2) has a settled R07 $B_3$ lift and a
four-forget $B_4$ component.  Any cofiltered inverse system of such marked
extensions has one compatible profinite word, by applying the compactness
argument of Section 3 to the nonempty finite fibres.

In particular this applies whenever $K$ is nilpotent: take $N$ to be the
product of the Sylow subgroups of $K$ for primes different from three.
It also includes the prime-to-three case of v20 and the pure three-group
case of Theorem 3.1.

The whole class of compatible marked extensions satisfying (4.2) is also
cofiltered.  Indeed, for two such extensions, let $T_{12}$ be their joint
marked image, let $K_{12}$ be its kernel over $S$, and put

$$
N_{12}=K_{12}\cap(N_1\times N_2).
\tag{4.6}
$$

Then $N_{12}\triangleleft T_{12}$ is a $3'$-group and
$K_{12}/N_{12}$ embeds in
$(K_1/N_1)\times(K_2/N_2)$, hence is a three-group.  Therefore compactness
gives one profinite commutator word which works simultaneously in **every**
finite compatible marked $3'$-by-$3$ extension of $S$.

## 5. New boundary

Within the subclass of four-forget components obtained from one marked
$B_3$ extension of $PSL(2,8)$, the positive regions are now

$$
\begin{array}{c|c}
\text{marked factor}&\text{reason}\cr
\text{perfect total group}&\text{perfect-factor separation (v21)}\cr
3'\text{-by-}3\text{ kernel}&\text{Goursat plus CRT (this note).}
\end{array}
\tag{5.1}
$$

Therefore a first bad factor inside this subclass must have a nonperfect
total group and a kernel not admitting (4.2).  This is a much smaller
location than the undifferentiated three-primary tower left in v20.

The full original problem is still wider.  A finite-index refinement below
$H^4$ can couple the four deletion coordinates and need not equal the
four-forget product of any single $B_3$ factor.  None of the arguments
above proves cofinality of the product subclass.  The remaining terminal is

$$
\boxed{\text{genuinely coupled }PB_4\text{ refinements, together with the
non-three-nilpotent nonperfect }B_3\text{ factors they may expose}.}
\tag{5.2}
$$

An infinite compatible branch through those refinements would give the
Ihara witness.  A complete empty typed fibre would give a fake certificate;
neither terminal is declared here.

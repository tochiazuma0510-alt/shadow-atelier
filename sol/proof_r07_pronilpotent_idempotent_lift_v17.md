# R07 coherent pronilpotent relative lift v17

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

This note separates two questions:

1. compatibility through all finite nilpotent/lower-central windows;
2. compatibility through a cofinal family of arbitrary finite $B_4$ windows.

For the exact R07 mark, the first question has an unconditional positive
answer. One can choose a single profinite word which is trivial in the full
pronilpotent completion while retaining the prescribed R07 mark. This does
not solve the second question, because nonnilpotent finite $B_4$ quotients
can still detect the word.

## 1. The 3-primary idempotent

Let

$$
F=F(x,y), \qquad \widehat F=\widehat{F(x,y)},
$$

and let $\pi_3:\widehat F\to F^{(3)}$ be the free pro-$3$ quotient. The
complete marked quotient of v8--v16 is

$$
q=(q_A,\varepsilon):\widehat F\longrightarrow A\times C_3,
\qquad A=G_{36}\times PSL(2,8).
\tag{1.1}
$$

By v14, $|A^{\mathrm{ab}}|=16$. Hence $A$ has no nontrivial $3$-group
quotient.

Write $\widehat{\mathbf Z}=\prod_p \mathbf Z_p$ and let

$$
e_3=(\ldots,0,0,1,0,\ldots)\in\widehat{\mathbf Z}
\tag{1.2}
$$

be the idempotent whose $3$-adic coordinate is $1$ and whose
$\ell$-adic coordinate is $0$ for $\ell\ne3$. For an element $g$ of a
profinite group, $g^{e_3}$ is defined in the procyclic closure of
$\langle g\rangle$. Continuous homomorphisms commute with this exponent,
and

$$
h^{e_3}=h \quad\text{in a pro-3 group}, \qquad
h^{e_3}=1 \quad\text{in a pro-\ell group }(\ell\ne3).
\tag{1.3}
$$

## 2. Relative pro-3 surjectivity

### Lemma 2.1

The map

$$
\pi_3:\ker q_A\longrightarrow F^{(3)}
\tag{2.1}
$$

is onto.

#### Proof

Let $P$ be a finite $3$-group quotient of $F$. The image of
$F\to A\times P$ is subdirect. If it were proper, Goursat's lemma would
give a common nontrivial quotient of $A$ and $P$, hence a nontrivial
$3$-group quotient of $A$. This is impossible. Thus $F\to A\times P$
is onto, and $\ker q_A\to P$ is onto.

The image of the compact group $\ker q_A$ in $F^{(3)}$ is closed, and the
finite-quotient statement makes it dense. It is therefore all of
$F^{(3)}$. $\square$

### Corollary 2.2

For every $u\in[F^{(3)},F^{(3)}]$ there is $c\in\ker q$ with
$\pi_3(c)=u$.

#### Proof

Choose $c\in\ker q_A$ by Lemma 2.1. The auxiliary map
$\varepsilon:\widehat F\to C_3$ factors through the pro-$3$
abelianization. Since $u$ is a commutator, $\varepsilon(c)=0$. Hence
$c\in\ker(q_A,\varepsilon)=\ker q$. $\square$

This is the inverse-limit form of the degreewise $3$-full lattice lemma in
v14.

## 3. One nilpotent-null representative

Let $f_b\in[F,F]$ be any explicit class-four representative from v12--v13:

$$
f_b=\chi[A_b,S], \qquad q(f_b)=\bar g_{07}.
\tag{3.1}
$$

The marked value $\bar g_{07}$ has order $9$. Therefore

$$
q(f_b^{e_3})=q(f_b)^{e_3}=q(f_b),
\tag{3.2}
$$

because $e_3\equiv1\pmod 9$.

Apply Corollary 2.2 to $\pi_3(f_b)^{-1}$ and choose

$$
c\in\ker q, \qquad \pi_3(c)=\pi_3(f_b)^{-1}.
\tag{3.3}
$$

Define

$$
\boxed{f_{\mathrm{nil}}:=f_b^{e_3}c^{e_3}.}
\tag{3.4}
$$

Its marked value is exactly $\bar g_{07}$. Its pro-$3$ image is
$\pi_3(f_b)\pi_3(c)=1$, while every pro-$\ell$ image for
$\ell\ne3$ is trivial by (1.3). Hence

$$
\boxed{f_{\mathrm{nil}}\mapsto1
\text{ in the full pronilpotent completion of }F.}
\tag{3.5}
$$

### Theorem 3.1

There exists one $f_{\mathrm{nil}}\in[\widehat F,\widehat F]$ with exact
R07 marked value whose image in every finite nilpotent quotient of $F$ is
the identity. Consequently $(m,f)=(0,f_{\mathrm{nil}})$ satisfies both
canonical hexagons, the ordered pentagon, and the automorphism side gate in
every finite nilpotent quotient, compatibly through all reductions.

#### Proof

Equations (3.2)--(3.5) prove the marked value and pronilpotent triviality.
Every relation becomes the identity when $m=0$ and $f=1$. The induced map
$x\mapsto x$, $y\mapsto f^{-1}yf$ is also the identity in each such
quotient. Finally, the $3$-adic abelianization is zero by (3.3), and all
other primary abelianizations are killed by $e_3$; hence
$f_{\mathrm{nil}}\in[\widehat F,\widehat F]$. $\square$

## 4. A literal compatible recursion for $c$

Compactness in (3.3) can be made into a deterministic compatible recipe.
Choose a nested characteristic cofinal sequence

$$
P_1\leftarrow P_2\leftarrow\cdots
$$

of finite quotients of $F^{(3)}$. At level $n$, choose a lift of
$(1,\pi_n(f_b)^{-1})$ under $F\to A\times P_n$. Given a level-$n$
choice, the difference required at level $n+1$ lies in
$\ker(P_{n+1}\to P_n)$. Surjectivity of
$F\to A\times P_{n+1}$ supplies a correction with trivial $A$-coordinate
and trivial $P_n$-coordinate. Thus every chosen prefix extends.

Fixing a word order and taking the least extension at each stage produces a
canonical branch $c_n$ and its inverse limit $c$. So the theorem does not
hide incompatible degreewise choices.

## 5. Boundary of the result

Theorem 3.1 closes the choice of compatible corrections along the entire
lower-central/finite-nilpotent ladder. It does not prove that
$f_{\mathrm{nil}}$ belongs to original $\widehat{GT}$. Finite nilpotent
quotients are not cofinal among all finite quotients of $PB_4$.

The remaining question is precisely:

$$
\boxed{\text{Can the relative kernel choice be made so that every
nonnilpotent finite }B_4\text{ residual vanishes?}}
\tag{5.1}
$$

The relative-dihedral theorem v3 gives the exact one-step obstruction tree
for (5.1). An infinite compatible branch would yield the Ihara witness; one
complete empty typed fibre would give a finite fake certificate. Neither
terminal is asserted here.

The integral class-five theorem v16 is not superseded. It gives a discrete
class-five correction in the scalar family; v17 instead uses a profinite
idempotent and an inverse-limit kernel choice.

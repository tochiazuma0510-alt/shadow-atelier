# R07 core-matched simultaneous odd-adic lift v45

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
The arithmetic input is the repaired BH-BRIDGE paper chain in
`docs/notes/bhunt_l1_bridge_v1_1_erratum.md`.  No Lean certificate is
claimed.

Let

$$
q:\widehat F_2\twoheadrightarrow
Q=(G_{36}\times PSL(2,8))\times C_3
\tag{0.1}
$$

be the exact R07 marked quotient, and let

$$
f_0=f_{07}^{(4)}\in[F_2,F_2],
\qquad
q(f_0)=R07,
\qquad
\log f_0=h_3+O(5),
\tag{0.2}
$$

where $h_3=[X+Y,[X,Y]]$.  There is one profinite commutator word
$f_{\rm odd}$, with the same exact finite mark, whose projection at every
odd prime is an original all-degree $GT_1$ solution with this same cubic
jet:

$$
\boxed{
q(f_{\rm odd})=R07,
\qquad
\pi_p(f_{\rm odd})\in GT_1^{(p)},
\qquad
\log\pi_p(f_{\rm odd})=h_3+O(5)
\quad(p\text{ odd}).}
\tag{0.3}
$$

Thus all odd-primary lower-central relation obstructions vanish, on one
simultaneously compatible branch, in every degree.  This is stronger than
the separate pro-$3$ statement v41.  It is not a solution in arbitrary
finite groups of odd order, and it does not control the nonnilpotent
$PSL(2,8)$-bearing B4 axis.

## 1. The normalized arithmetic branch at every odd prime

Fix an odd prime $p$.  The repaired BH-BRIDGE chain consists of the
following two paper statements.

1. BR-5 and BR-5-prime say that the degree-three Soul\'e character
   restricted to $G_{\mathbf Q(\mu_{p^\infty})}$ is onto $\mathbf Z_p$.
2. BR-6-prime identifies its Kummer class with the Deligne--Soul\'e
   cyclotomic generator, up to a $p$-adic unit.

Consequently one may choose

$$
\sigma_p\in G_{\mathbf Q(\mu_{p^\infty})}
\quad\text{with}\quad
\kappa_3^{(p)}(\sigma_p)\in\mathbf Z_p^\times.
\tag{1.1}
$$

Its pro-$p$ Ihara action has cyclotomic coordinate one and gives

$$
g_p=(1,F_p)\in GT_1^{(p)}.
\tag{1.2}
$$

With the convention pin of Sol 109,

$$
\log F_p=a_p h_3+O(4),
\qquad
a_p=-\frac{\kappa_3^*(\sigma_p)}2\in\mathbf Z_p^\times.
\tag{1.3}
$$

The factor $2$ is a unit because $p$ is odd, and BR-6-prime shows that
the normalization from $\kappa_3^{(p)}$ to $\kappa_3^*$ is also a unit.

The kernel of

$$
\operatorname{Aut}(F_2^{(p)})
\longrightarrow GL_2(\mathbf F_p)
\tag{1.4}
$$

is pro-$p$: this follows on every finite characteristic $p$-group quotient
from the Burnside basis theorem and then by inverse limit.  The
$GT_1^{(p)}$ action is faithful.  Indeed, if the automorphism attached to
$(1,F)$ is the identity, then $F$ centralizes the free generator $y$;
the centralizer of $y$ in a free pro-$p$ group is
$\overline{\langle y\rangle}$, whose intersection with the commutator
subgroup is trivial.  Hence $F=1$.

It follows that the procyclic closure of $g_p$ admits $\mathbf Z_p$-powers.
Define

$$
H_p=(1,F_{H,p}):=g_p^{\,a_p^{-1}}\in GT_1^{(p)}.
\tag{1.5}
$$

The first nonzero lower-central class is additive for the $GT$ group law,
so

$$
\log F_{H,p}=h_3+O(4).
\tag{1.6}
$$

This normalization need not remain a literal Galois element; it is a
$\mathbf Z_p$-power limit of one, and remains an original pro-$p$ GT
element.

## 2. Degree-four rigidity, uniformly in odd $p$

V26 supplies a rational original $GT_1$ point $F^{\rm rat}$ with

$$
\log F^{\rm rat}=h_3+O(5).
\tag{2.1}
$$

View it over $\mathbf Q_p$.  The quotient of $H_p$ and this rational point
has no component below degree four.  If its degree-four component were
nonzero, that first component would lie in the degree-four tangent space.
The pinned stable-derivation table gives

$$
\mathfrak{grt}_{1,4}(\mathbf Q_p)=0.
\tag{2.2}
$$

The $GRT_1$--$GT_1$ associator torsor identifies the two tangent spaces.
Therefore the quotient begins in degree five.  The lower-central factors
of a free pro-$p$ group are torsion-free $\mathbf Z_p$-modules, so
vanishing after scalar extension to $\mathbf Q_p$ descends integrally:

$$
\boxed{\log F_{H,p}=h_3+O(5).}
\tag{2.3}
$$

Put

$$
u_p:=\pi_p(f_0)^{-1}F_{H,p}\in\gamma_5F_2^{(p)}.
\tag{2.4}
$$

In particular $u_p$ is a commutator.

## 3. Restore the exact R07 mark at each odd prime

V44 gives

$$
|Q^{\rm ab}|=|Q/\gamma_2Q|=48.
\tag{3.1}
$$

For $p\geq5$, $Q$ has no nontrivial $p$-group quotient.  Indeed, a
nontrivial finite $p$-group has a $C_p$ quotient, whereas every abelian
quotient of $Q$ has order dividing $48$.  The Goursat argument of v17 then
gives

$$
\ker q\twoheadrightarrow F_2^{(p)}
\qquad(p\geq5).
\tag{3.2}
$$

For $p=3$, $Q$ has its displayed $C_3$ quotient.  V17 Corollary 2.2
nevertheless gives the needed refinement for commutators: the factor
$G_{36}\times PSL(2,8)$ has abelianization of order $16$, and the $C_3$
mark factors through pro-$3$ abelianization.  Thus (2.4) has a lift in the
full marked kernel.  Combining the two cases, choose

$$
c_p\in\ker q,
\qquad
\pi_p(c_p)=u_p
\quad(p\text{ odd}).
\tag{3.3}
$$

Let $e_p\in\widehat{\mathbf Z}=\prod_\ell\mathbf Z_\ell$ be the primary
idempotent with $p$-coordinate one and all other coordinates zero, and put

$$
d_p:=c_p^{e_p}.
\tag{3.4}
$$

Then

$$
q(d_p)=1,
\qquad
\pi_p(d_p)=u_p,
\qquad
\pi_\ell(d_p)=1\quad(\ell\ne p).
\tag{3.5}
$$

Moreover $d_p\in[\widehat F_2,\widehat F_2]$.  Its abelianization has only
a possible $p$-coordinate, and that coordinate is the abelianization of
the commutator $u_p$, hence is zero.

The choices in (3.3) can be made as a literal compatible inverse-limit
recipe.  For each $p$, fix a nested characteristic cofinal chain of finite
$p$-group quotients and a word ordering.  Goursat surjectivity supplies an
extension at every level; choose the least extension.  For $p=3$, impose
the additional $C_3$ coordinate as in v17.  This defines one deterministic
branch $c_p$, rather than unrelated degreewise choices.

## 4. Assemble all odd primes into one profinite word

Order the odd primes increasingly and form the partial products

$$
D_n=d_3d_5\cdots d_{p_n}.
\tag{4.1}
$$

These products converge in $\widehat F_2$.  To see this directly, map to
an arbitrary finite quotient $H$.  The image of $d_p=c_p^{e_p}$ lies in
the $p$-primary subgroup of the cyclic group generated by the image of
$c_p$.  It is therefore trivial unless $p$ divides $|H|$.  Only finitely
many factors survive in $H$, so (4.1) is eventually constant in every
finite quotient.  The fixed increasing order removes any commutativity
assumption.  Write

$$
d_{\rm odd}:=\lim_nD_n.
\tag{4.2}
$$

The marked kernel and the profinite commutator subgroup are closed, hence

$$
d_{\rm odd}\in\ker q\cap[\widehat F_2,\widehat F_2].
\tag{4.3}
$$

For each odd prime $\ell$, every factor except $d_\ell$ dies after
projection to the free pro-$\ell$ group.  Thus

$$
\pi_\ell(d_{\rm odd})=u_\ell.
\tag{4.4}
$$

Define the promised single word

$$
\boxed{f_{\rm odd}:=f_0d_{\rm odd}.}
\tag{4.5}
$$

Equations (2.4), (3.5), and (4.4) give

$$
q(f_{\rm odd})=R07,
\qquad
\pi_p(f_{\rm odd})=F_{H,p}\in GT_1^{(p)}
\quad(p\text{ odd}),
\tag{4.6}
$$

which proves (0.3).

### Corollary 4.1 (odd-pronilpotent solution)

The pair $(0,f_{\rm odd})$ satisfies the original two hexagons, ordered
pentagon, and automorphism side gate in every finite nilpotent group of odd
order, compatibly under all reductions.

Indeed, such a group is the direct product of its Sylow subgroups, and
the relations hold in every coordinate by (4.6).  This corollary is about
the odd-pronilpotent completion, not the maximal pro-odd completion: a
finite group of odd order need not be nilpotent.

## 5. Exact remaining local gate

The construction preserves the R07 cubic jet at every odd prime.  Its
pro-$2$ projection is still

$$
\pi_2(f_{\rm odd})=\pi_2(f_0),
\tag{5.1}
$$

because all $d_p$ with $p$ odd die in the free pro-$2$ quotient.  Thus the
only primary lower-central relation gate left by (0.3) is the existence of

$$
(1,F_{H,2})\in GT_1^{(2)},
\qquad
\log F_{H,2}=h_3+O(5).
\tag{5.2}
$$

The exact finite mark would not create an additional obstruction once
(5.2) is known.  Let $N=\ker q$.  For any prime $p$, the closed image
$\pi_p(N)$ is the kernel of the map from $F_2^{(p)}$ to the maximal
$p$-group quotient $Q^{(p)}_{\rm fin}$ of $Q$.  This follows because
$F_2^{(p)}/\pi_p(N)$ is itself a $p$-group quotient of $Q$, and maximality
gives both kernel inclusions.

Every map from $Q$ to a finite $2$-group kills $PSL(2,8)$, since a perfect
group has no nontrivial solvable quotient, and kills the odd group
$4A\cong C_9^3$.  V44 proves $\gamma_3G_{36}=4A$.  Hence

$$
\gamma_3Q^{(2)}_{\rm fin}=1,
\qquad
\gamma_3F_2^{(2)}\leq\pi_2(N).
\tag{5.3}
$$

If (5.2) exists, then
$u_2=\pi_2(f_0)^{-1}F_{H,2}\in\gamma_5F_2^{(2)}$ and (5.3) supplies
$c_2\in N$ with $\pi_2(c_2)=u_2$.  The same idempotent construction would
therefore add the $2$-component and produce one all-prime pronilpotent
core-matched word.

What is currently missing is (5.2), not exact-mark restoration.  The
stored Ihara pin only states Soul\'e nonvanishing for primes greater than
two, so it cannot be cited as a $2$-adic unit theorem.  Alternatively,
one may continue the literal filtered recursion and settle its actual
$2$-primary affine residuals degree by degree.

## 6. Cofinal boundary

Even an all-prime pronilpotent core-matched word would not settle the
original profinite problem.  V42 proves that the relative kernel
$\Pi_S$ is invisible in every pro-$p$ quotient, while v39 identifies the
remaining global gate as

$$
\rho_{K2}(g_{07})^{-1}R07
\in\rho_{K2}(\mathcal K_S^{GT}).
\tag{6.1}
$$

That is a genuinely nonnilpotent, $S=PSL(2,8)$-bearing B4 condition.
Accordingly v45 proves a simultaneous explicit odd-adic lift and isolates
the $2$-adic core-matching gate, but declares neither a fake certificate
nor an Ihara witness.

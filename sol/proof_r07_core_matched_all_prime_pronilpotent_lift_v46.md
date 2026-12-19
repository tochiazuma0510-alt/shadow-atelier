# R07 core-matched all-prime pronilpotent lift v46

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
No Lean certificate is claimed.  This note supersedes only the open
2-primary gate in v45 Section 5; it does not supersede the nonnilpotent
$PSL(2,8)$-bearing boundary in v45 Section 6.

Let

$$
q:\widehat F_2\twoheadrightarrow
Q=(G_{36}\times PSL(2,8))\times C_3
\tag{0.1}
$$

be the exact R07 marked quotient.  Let $f_0=f_{07}^{(4)}$ be the marked
base of v11, so that

$$
q(f_0)=R07,
\qquad
\log f_0=h_3+O(5),
\qquad
h_3=[X+Y,[X,Y]].
\tag{0.2}
$$

Then there is one profinite commutator $f_{\rm nil}\in[\widehat
F_2,\widehat F_2]$ such that

$$
\boxed{
q(f_{\rm nil})=R07,
\qquad
\pi_p(f_{\rm nil})\in GT_1^{(p)},
\qquad
\log\pi_p(f_{\rm nil})=h_3+O(5)
\quad\text{for every prime }p.}
\tag{0.3}
$$

Consequently $(0,f_{\rm nil})$ satisfies the original two hexagons,
ordered pentagon, and automorphism side gate in every finite nilpotent
quotient, compatibly under all reductions.  The word is simultaneously
core-matched: its exact finite mark remains R07.

## 1. The exact 2-adic Soul\'e image

Put

$$
L=\mathbf Q(\mu_{2^\infty}),
\qquad
\Gamma=\operatorname{Gal}(\overline{\mathbf Q}/L).
\tag{1.1}
$$

We use Marin, *Caract\`eres de rigidit\'e du groupe de
Grothendieck--Teichm\"uller*, printed pp. 10--12, in particular Section
2.6, Proposition 2.2, and Lemma 3:

<https://www.lamfa.u-picardie.fr/marin/arts/GT2.pdf>

The PDF inspected by page image has SHA-256
`15cedce4d89666ff53ed6fa9bc435f40472ab4ad629c73d18dea33bcd86d0be5`.
Marin defines a continuous additive character

$$
\kappa_3:\Gamma\longrightarrow\mathbf Z_2
\tag{1.2}
$$

by the Kummer action on coherent $2^n$-th roots of the cyclotomic units
$\epsilon_{3,n}$.  At $n=2$ his displayed computation gives

$$
\epsilon_{3,2}=2.
\tag{1.3}
$$

Let $\alpha=\sqrt[4]{2}$ and choose $\zeta_4=i$.  The defining equation
at $n=2$ is

$$
\sigma(\alpha)=\alpha\,\zeta_4^{\kappa_3(\sigma)}.
\tag{1.4}
$$

Marin records $\sqrt2\in\mathbf Q(\mu_8)\subset L$.  Since every
$\sigma\in\Gamma$ fixes $\alpha^2=\sqrt2$, equation (1.4) implies

$$
\kappa_3(\Gamma)\subseteq2\mathbf Z_2.
\tag{1.5}
$$

He also proves $\alpha\notin L$: otherwise the real field
$\mathbf Q(\sqrt[4]2)$ would be Galois over $\mathbf Q$, or equivalently
its normal closure $\mathbf Q(\sqrt[4]2,i)$, which is nonabelian over
$\mathbf Q$, would lie in the abelian extension $L/\mathbf Q$.
Therefore some $\sigma_2\in\Gamma$ does not fix $\alpha$.  As it fixes
$\alpha^2$, necessarily $\sigma_2(\alpha)=-\alpha$, and (1.4) gives

$$
\kappa_3(\sigma_2)\equiv2\pmod4.
\tag{1.6}
$$

Thus $v_2(\kappa_3(\sigma_2))=1$.  Since the image of the continuous
character (1.2) is a closed additive subgroup of $\mathbf Z_2$,
(1.5)--(1.6) give the stronger exact statement

$$
\boxed{\kappa_3(\Gamma)=2\mathbf Z_2.}
\tag{1.7}
$$

This is the missing valuation-one assertion.  Mere nonvanishing would
not have been enough.

## 2. Normalize the pro-2 Galois GT element

The Galois action on the free pro-$2$ fundamental group sends
$\sigma_2$ to

$$
g_2=(1,F_2)\in GT_1^{(2)}.
\tag{2.1}
$$

Marin uses

$$
\kappa_3^*=\frac{\kappa_3}{2^{3-1}-1}=\frac{\kappa_3}{3}
\tag{2.2}
$$

and proves in Lemma 3 that the cubic term is

$$
\log F_2=a_2h_3+O(4),
\qquad
a_2=-\frac{\kappa_3^*(\sigma_2)}2.
\tag{2.3}
$$

Here Marin's
$[X,[X,Y]]-[Y,[Y,X]]$ equals $[X+Y,[X,Y]]=h_3$.
Equations (1.6) and (2.2) show

$$
a_2\in\mathbf Z_2^\times.
\tag{2.4}
$$

The $GT_1^{(2)}$ action lies in the kernel of
$\operatorname{Aut}(F_2^{(2)})\to GL_2(\mathbf F_2)$, a pro-$2$ group.
It is faithful: if $(1,F)$ acts trivially, then $F$ centralizes a free
generator; the pro-$2$ centralizer theorem and
$F\in[F_2^{(2)},F_2^{(2)}]$ force $F=1$.  The nonzero cubic class in
(2.3) also shows that $g_2$ has infinite order.  Hence its procyclic
closure is isomorphic to $\mathbf Z_2$, so the $\mathbf Z_2$-power

$$
H_2=(1,F_{H,2}):=g_2^{\,a_2^{-1}}
\tag{2.5}
$$

is defined and remains an original pro-$2$ GT element.  The first
nonzero lower-central class is additive for the GT group law, whence

$$
\log F_{H,2}=h_3+O(4).
\tag{2.6}
$$

## 3. Remove degree four

V26 supplies a rational original $GT_1$ point $F^{\rm rat}$ with
$\log F^{\rm rat}=h_3+O(5)$.  Compare it with $F_{H,2}$ over
$\mathbf Q_2$.  Their quotient begins in degree at least four.  If the
degree-four class were nonzero, its first class would lie in
$\mathfrak{grt}_{1,4}(\mathbf Q_2)$, but the pinned stable-derivation
calculation gives

$$
\mathfrak{grt}_{1,4}(\mathbf Q_2)=0.
\tag{3.1}
$$

The degree-four lower-central factor of the free pro-$2$ group is a
torsion-free $\mathbf Z_2$-module, so rational vanishing descends
integrally.  Therefore

$$
\boxed{\log F_{H,2}=h_3+O(5).}
\tag{3.2}
$$

This proves the local statement left open in v45 (5.2).

## 4. Restore the exact R07 mark at $p=2$

Let $N=\ker q$.  As proved in v45 Section 5, $\pi_2(N)$ is the kernel
of the map from $F_2^{(2)}$ to the maximal finite $2$-group quotient of
$Q$.  Every $2$-group quotient of $Q$ kills the perfect factor
$PSL(2,8)$, the displayed $C_3$, and the odd subgroup
$4A\cong C_9^3$ of $G_{36}$.  V44 gives
$\gamma_3G_{36}=4A$.  Hence

$$
\gamma_3F_2^{(2)}\leq\pi_2(N).
\tag{4.1}
$$

Set

$$
u_2:=\pi_2(f_0)^{-1}F_{H,2}.
\tag{4.2}
$$

Equations (0.2) and (3.2) give $u_2\in\gamma_5F_2^{(2)}$, so (4.1)
supplies $c_2\in N$ with $\pi_2(c_2)=u_2$.  Let
$e_2\in\widehat{\mathbf Z}=\prod_p\mathbf Z_p$ be the primary
idempotent with $2$-coordinate one and all odd coordinates zero, and put

$$
d_2:=c_2^{e_2}.
\tag{4.3}
$$

Then

$$
q(d_2)=1,
\qquad
\pi_2(d_2)=u_2,
\qquad
\pi_p(d_2)=1\quad(p\text{ odd}),
\tag{4.4}
$$

and $d_2$ lies in the profinite commutator subgroup.  The last assertion
follows exactly as in v45: all odd primary abelianization coordinates
are killed by $e_2$, while the 2-primary coordinate is the
abelianization of the commutator $u_2$.

## 5. Assemble every prime in one word

Let $f_{\rm odd}$ be the simultaneous odd-adic word of v45 and define

$$
\boxed{f_{\rm nil}:=f_{\rm odd}d_2.}
\tag{5.1}
$$

For odd $p$, the factor $d_2$ dies under $\pi_p$, while at $p=2$ all
odd-primary factors used in $f_{\rm odd}$ die.  Equations (4.2)--(4.4)
and v45 (4.6) therefore give

$$
q(f_{\rm nil})=R07,
\qquad
\pi_p(f_{\rm nil})=F_{H,p}\in GT_1^{(p)}
\quad\text{for every prime }p,
\tag{5.2}
$$

with cubic jet $h_3+O(5)$ in every component.  Both factors in (5.1)
are commutators, proving (0.3).

If $H$ is any finite nilpotent quotient, then
$H=\prod_{p\mid |H|}H_p$ is the direct product of its Sylow subgroups.
The original GT relations and side gate hold in each $H_p$ by (5.2),
hence in $H$.  Since (5.1) is one profinite word, this is compatible
under every reduction map; it is not a collection of unrelated
degreewise choices.

## 6. Exact boundary toward an Ihara witness

The 2-primary core-matching gate is now closed.  In particular, no
pro-$p$ or finite nilpotent quotient can distinguish this R07-marked
word from an original GT solution.

This still does **not** produce an Ihara counterexample.  V42 proves
that the relative correction kernel $\Pi_S$ is invisible in every
pro-$p$ quotient, and v39 identifies the remaining global condition as

$$
\rho_{K2}(g_{07})^{-1}R07
\in\rho_{K2}(\mathcal K_S^{GT}).
\tag{6.1}
$$

That condition lives on the genuinely nonnilpotent
$S=PSL(2,8)$-bearing B4 axis.  Thus v46 removes the entire
pronilpotent obstruction, including the exceptional prime $2$, but
declares neither a fake certificate nor a witness until the literal
five-coface B4 gate is closed.

## 7. Dependency and claim ledger for this note

1. The new arithmetic input is only the page-image-checked argument in
   Marin pp. 10--12, strengthened in (1.4)--(1.7) by reading his
   fourth-root argument modulo $4$.
2. Odd-prime simultaneous assembly is v45.
3. The rational degree-four comparison is v26 plus the pinned equality
   $\mathfrak{grt}_{1,4}=0$ used already in v41/v45.
4. Exact 2-primary mark restoration is v44 plus v45 Section 5.
5. No finite class-five affine certificate and no $\rho$-norm surrogate
   is used in this proof.  The literal A.18 five-coface audit remains a
   separate gate.


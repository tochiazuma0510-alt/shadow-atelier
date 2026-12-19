# R07 relative C9 permutation-orbit selector v69

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This note proves an explicit correction-only theorem for every nontrivial
factor orbit in a relative $C_9/C_3$ cocycle problem.  Combined with v68, it
reduces a typed $PSL(2,8)^u$ obstruction to the factors fixed by the marked
$C_9$ action.  The actual theta/tau/A.18-to-cocycle comparison remains open.

## 1. Cyclic action on a direct power

Let $T$ be a finite group and put

$$
P=C_9=\langle g\rangle,qquad H=\langle g^3\rangle.
\tag{1.1}
$$

Suppose $P$ acts on $N=T^r$ by automorphisms and acts transitively on the
$r$ simple direct factors.  Since a $C_9$-orbit has size

$$
r\in\{1,3,9\},
\tag{1.2}
$$

the action of $g$ on factor labels is an $r$-cycle.

Write $\alpha$ for the automorphism induced by $g$.  By changing the fixed
identifications of the $r$ factors with $T$, all edge automorphisms around
the cycle may be absorbed except the holonomy at one edge.  Thus one may use
coordinates in which

$$
\alpha(t_0,\ldots,t_{r-1})
=(\theta(t_{r-1}),t_0,\ldots,t_{r-2})
\tag{1.3}
$$

for one $\theta\in\operatorname{Aut}(T)$.  Since $\alpha^9=1$,

$$
\theta^{9/r}=1.
\tag{1.4}
$$

In particular $\theta=1$ for $r=9$, while $\theta^3=1$ for $r=3$.

The coordinate normalization is only a relabelling of the direct factors;
it neither assumes innerness nor changes the cocycle problem.

## 2. Relative cocycles on a three-factor orbit

Use the cocycle and gauge conventions of v68:

$$
z(ab)=z(a)a(z(b)),qquad
z^n(a)=n^{-1}z(a)a(n).
\tag{2.1}
$$

Let

$$
a=z(g)=(a_0,a_1,a_2)\in T^3.
\tag{2.2}
$$

The relative condition $z(g^3)=1$ is

$$
a\,\alpha(a)\,\alpha^2(a)=1.
\tag{2.3}
$$

Using (1.3), its three coordinates are

$$
\begin{aligned}
a_0\theta(a_2)\theta(a_1)&=1,\\
a_1a_0\theta(a_2)&=1,\\
a_2a_1a_0&=1.
\end{aligned}
\tag{2.4}
$$

The last two equations imply $\theta(a_2)=a_2$.  The first and last then
give $\theta(a_1)=a_1$, and applying $\theta$ to the last gives
$\theta(a_0)=a_0$.  Hence every $a_i$ belongs to $T^\theta$.

Define

$$
n_0=1,qquad n_1=a_1,qquad n_2=a_2a_1.
\tag{2.5}
$$

All $n_i$ are fixed by $\theta$, so $n=(n_0,n_1,n_2)$ is fixed by
$\alpha^3$, equivalently $n\in N^H$.  Moreover (2.4) gives

$$
\begin{aligned}
a_0&=n_0n_2^{-1},\\
a_1&=n_1n_0^{-1},\\
a_2&=n_2n_1^{-1},
\end{aligned}
\tag{2.6}
$$

which is exactly

$$
a=n\alpha(n)^{-1}.
\tag{2.7}
$$

Thus the relative gauge $n$ kills $z(g)$.

## 3. Relative cocycles on a nine-factor orbit

For $r=9$, equation (1.4) gives $\theta=1$, so $\alpha$ is the pure cyclic
shift.  Write

$$
a=z(g)=(a_i)_{i\in\mathbf Z/9}.
\tag{3.1}
$$

The $i$-th coordinate of $z(g^3)=1$ is

$$
a_i a_{i-1}a_{i-2}=1.
\tag{3.2}
$$

Comparing (3.2) at $i$ and $i-1$ gives

$$
a_i=a_{i-3}.
\tag{3.3}
$$

Thus $a$ is already three-periodic.  Define $n_0,n_1,n_2$ by (2.5) and
extend them three-periodically:

$$
n_{i+3}=n_i.
\tag{3.4}
$$

Then $n\in N^H$, and the same coordinate calculation (2.6), repeated
periodically, proves $a=n\alpha(n)^{-1}$.  Hence the relative cocycle is
again killed by an explicit permitted gauge.

## 4. Orbit cancellation theorem

### Theorem 4.1 (C9-ORBIT-REL-CANCEL)

Let $C_9$ act transitively by automorphisms on the factors of $T^r$, and
let $C_3\le C_9$ be the cube subgroup.  If $r=3$ or $9$, then

$$
\boxed{H^1(C_9,C_3;T^r)=1.}
\tag{4.1}
$$

More precisely, every literal relative cocycle is killed by the explicit
$C_3$-fixed gauge (2.5) or (3.4).

#### Proof

Sections 2 and 3 give the two possible nontrivial orbit sizes and construct
the required relative gauge. $\square$

For a general $C_9$-action on $T^u$, decompose the direct factors into
orbits.  Cocycle equations and relative gauges split over this product.
Theorem 4.1 kills every orbit of size three or nine.  Therefore:

### Corollary 4.2 (FIXED-FACTOR-SUPPORT)

The relative pointed set for $T^u$ is supported entirely on the factors
fixed by $C_9$:

$$
\boxed{
H^1(C_9,C_3;T^u)
\cong
H^1(C_9,C_3;T^{\Omega^{C_9}}),}
\tag{4.2}
$$

where the right side retains the actual automorphism action on each fixed
factor.  The displayed bijection is constructive after the factor orbit and
edge-automorphism labels have been serialized.

No commutativity of $T$ is used in Theorem 4.1.

## 5. Combination with the PSL torus theorem

Take $T=PSL(2,8)$.  On every moving factor orbit, Theorem 4.1 supplies the
correction directly.  On the fixed factors, apply v68:

1. preserve the relative $C_3$ restriction by working in $C_N(C_3)$;
2. move every remaining cocycle class into a $C_9$-stable subgroup of a
   Sylow $3$-torus;
3. solve

   $$
   \ker(I+A+A^2)/(A-I)T;
   \tag{5.1}
   $$

4. use the scalar formula when the action is $4$ or $7$.

Consequently, under the `RC-TYPED` comparison of v68, the nonlinear
$PSL(2,8)^u$ cocycle problem has the deterministic decomposition

$$
\boxed{
\begin{array}{c}
\text{factor orbit size }3\text{ or }9:
\text{ explicit correction (always)},\\
\text{factor orbit size }1:
\text{ exact torus/Smith obstruction}.
\end{array}}
\tag{5.2}
$$

Thus multiplicity by itself is no longer a search exponent: only the number
of fixed factors enters the residual solve.

## 6. Abelian H2 obstruction on moving orbits

The actual PaB existence obstruction, when it is compared with ordinary
group cohomology at an abelian chief layer, belongs on the $H^2$ side rather
than the $H^1$ side.  The moving-orbit cancellation still has an exact
cohomological form there.

Let $A$ be a finite abelian group with an action of a factor stabilizer, and
let $M=A^r$ carry a transitive monomial $P=C_9$ action on its $r$ factors.
If $Q\le P$ is the stabilizer of one factor, then

$$
M\cong\operatorname{Ind}_Q^P A
\tag{6.1}
$$

as a $P$-module, with the holonomy action recorded on $A$.  The orbit sizes
$r=9,3,1$ correspond respectively to $Q=1,H,P$.

### Theorem 6.1 (C9-MOVING-ORBIT-REL-Hn)

For every $j>0$ and every transitive factor orbit of size $3$ or $9$,

$$
\boxed{
\ker\left(H^j(P,M)\longrightarrow H^j(H,M)\right)=0.}
\tag{6.2}
$$

Hence an ordinary cohomology obstruction which vanishes after restriction to
the arithmetic cube subgroup is already zero on every moving factor orbit.

#### Proof

If $r=9$, then $Q=1$.  Shapiro gives

$$
H^j(P,\operatorname{Ind}_1^P A)\cong H^j(1,A)=0
\qquad(j>0),
\tag{6.3}
$$

so (6.2) is immediate.

If $r=3$, then $Q=H$.  Shapiro gives

$$
H^j(P,\operatorname{Ind}_H^P A)\cong H^j(H,A).
\tag{6.4}
$$

Because $P$ is abelian and $H$ is normal, Mackey restriction decomposes

$$
\operatorname{Res}_H^P\operatorname{Ind}_H^P A
\cong A\oplus A\oplus A.
\tag{6.5}
$$

Under (6.4), restriction followed by projection to the identity-coset
summand in (6.5) is the identity of $H^j(H,A)$.  Thus restriction is
injective, proving (6.2). $\square$

For a finite product of factor orbits, group cohomology and restriction split
over the product.  Therefore the kernel in (6.2) is supported only on the
$P$-fixed factors, exactly as in Corollary 4.2.

This theorem does not identify the PaB relation/deformation $H^2$ with an
ordinary $H^2(P,M)$.  It says that once such a typed comparison exists, no
relative $H^2$ obstruction can hide on a moving three- or nine-factor orbit.
Thus v69 is useful on the existence side as well as on the gauge side without
calling the PaB obstruction an ordinary $H^1$ class.

## 7. Effect on other simple types

Let an active nonabelian chief factor be $T^u$ with $T\not\cong PSL(2,8)$.
V35 shows that the marked $PSL(2,8)$ composition factor can then enter only
through the permutation action on at least seven copies.  Restricting a
marked order-nine subgroup to those factor labels decomposes them into
orbits of sizes $1,3,9$.

Theorem 4.1 removes every moving orbit without knowing the multiplication
table of $T$.  Only labels fixed by that particular $C_9$ can contribute to
the relative cocycle obstruction.  This does not prove that no such fixed
labels occur: a transitive $PSL(2,8)$-set can have points fixed by a chosen
Sylow $3$-subgroup when its stabilizer contains that subgroup.  Hence v35's
large-multiplicity branch is reduced, not deleted.

## 8. Boundary for the uniform selector

At a typed edge, combine the gauges orbit by orbit in the fixed factor order.
They have disjoint direct-product support, so their product is unambiguous.
Transport the result through the `RC-TYPED` bijection to the shortlex-first
literal old-level-kernel word and replay all B4 gates.  This gives an explicit
edge selector

$$
\kappa^{\rm orb}_{n+1}
\tag{7.1}
$$

on every moving-orbit component, with no search and no obstruction outcome.

The theorem still does not provide `RC-TYPED`, does not remove the fixed-factor
class (5.1), and does not prove that the same typed condition is preserved at
all later edges.  It is therefore a genuine new correction-only piece of the
uniform selector, not the completed all-stage safe class.

CAMPAIGN_STATUS: C9 MOVING-FACTOR RELATIVE CORRECTION PAPER_PROOF

CAMPAIGN_STATUS: FIXED-FACTOR RELATIVE CLASS OPEN

CAMPAIGN_STATUS: ACTUAL A18 JOINT-COCYCLE COMPARISON OPEN

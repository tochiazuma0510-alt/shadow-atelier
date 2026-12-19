# Relative axis versus pronilpotent axis v42

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Put

$$
S=PSL(2,8),
\qquad
\Pi_S=\ker\left(\widehat F_2\longrightarrow
F_2^{\mathcal C_S}\right),
\tag{0.1}
$$

where $\mathcal C_S$ is the class of finite groups with no composition
factor isomorphic to $S$.  The relative-formation construction and the
explicit lower-central construction are complementary, but they are not
the same correction axis.  Precisely,

$$
\boxed{
\Pi_S\leq
\ker\left(\widehat F_2\longrightarrow F_2^{\rm sol}\right)
\leq
\ker\left(\widehat F_2\longrightarrow F_2^{\rm nil}\right),}
\tag{0.2}
$$

and hence

$$
\boxed{\pi_p(\Pi_S)=1\quad\text{for every prime }p.}
\tag{0.3}
$$

Thus a relative correction $u\in\Pi_S$ cannot change any pro-$p$ jet of
the arithmetic base point.  Conversely, a correction constructed only to
alter a pro-$p$ lower-central branch need not belong to $\Pi_S$ and need
not preserve the other finite solvable quotients.

This gives a sharp strategy boundary: the pro-$3$ all-degree lift v41
closes the $3$-primary filtered recursion, but it cannot by itself supply
the relative GT-kernel element required in v39.  That element, if it gives
the outside R07 coordinate, is intrinsically non-pronilpotent.

## 1. Solvable and pro-$p$ invisibility

Every finite solvable group belongs to $\mathcal C_S$, because all of its
composition factors are cyclic of prime order.  Therefore the canonical
map to the maximal prosolvable quotient factors through the maximal
pro-$\mathcal C_S$ quotient:

$$
\widehat F_2\longrightarrow F_2^{\mathcal C_S}
\longrightarrow F_2^{\rm sol}.
\tag{1.1}
$$

Taking kernels proves the first inclusion in (0.2).  Every finite
nilpotent group is solvable, and every finite $p$-group is nilpotent, so
the remaining assertions follow.  Equivalently, for every
$u\in\Pi_S$,

$$
u=1\quad\text{in every finite solvable quotient of }F_2.
\tag{1.2}
$$

Since a free pro-$p$ group is the inverse limit of its finite $p$-group
quotients, (1.2) gives (0.3).

### Corollary 1.1 (jet rigidity of a relative coset)

For every $F\in\widehat F_2$, $u\in\Pi_S$, and prime $p$,

$$
\boxed{\pi_p(Fu)=\pi_p(F).}
\tag{1.3}
$$

In particular every point of the relative word fibre $F\Pi_S$ has exactly
the same complete pro-$p$ lower-central expansion, not merely the same
first few degrees.

## 2. Consequence for the relative GT kernel

Recall v39:

$$
\mathcal K_S^{GT}
=
\{(0,w)\in\widehat{GT}:w\in\Pi_S\}.
\tag{2.1}
$$

Projecting an element of (2.1) to any pro-$p$ realization of the original
GT equations gives the identity pair:

$$
\boxed{
\mathcal K_S^{GT}\longrightarrow GT_1^{(p)}
\text{ is trivial for every }p.}
\tag{2.2}
$$

The same holds in every finite solvable GT window.  The R07 relative
difference below already has trivial pro-$\mathcal C_S$, and therefore
trivial pro-$p$, coordinate by its construction in v18.  Consequently
separate pro-$p$ tests give the same necessary identity on both sides and
cannot decide whether

$$
\rho_{K2}(g_{07})^{-1}R07
\in\rho_{K2}(\mathcal K_S^{GT}).
\tag{2.3}
$$

This is not a weakness of a particular lower-central truncation: it is an
exact vanishing statement at every prime and every depth.

## 3. Comparison of the two existing all-degree representatives

V18 constructs

$$
F_e^{\mathcal C}=F_eu_e,
\qquad u_e\in\Pi_S,
\tag{3.1}
$$

with the exact R07 or R40 mark and with all original GT relations valid in
every $\mathcal C_S$ window.  Corollary 1.1 gives

$$
\pi_p(F_e^{\mathcal C})=\pi_p(F_e)
\qquad(\text{every }p).
\tag{3.2}
$$

V41 constructs a different kind of representative,

$$
f_{(3)}=f_0c^{e_3},
\qquad
q(f_{(3)})=R07,
\qquad
\pi_3(f_{(3)})=F_H\in GT_1^{(3)},
\tag{3.3}
$$

whose purpose is to pin the desired cubic jet and integrate it in all
$3$-adic degrees.  The correction $c^{e_3}$ lies in the exact marked
kernel, but no claim that it lies in $\Pi_S$ is made.

The following elementary test prevents the two constructions from being
silently conflated.

### Proposition 3.1 (axis-separation test)

If

$$
(F_e^{\mathcal C})^{-1}f_{(3)}\in\Pi_S,
\tag{3.4}
$$

then necessarily

$$
\pi_p(f_{(3)})=\pi_p(F_e)
\qquad(\text{every }p).
\tag{3.5}
$$

Therefore a mismatch in even one pro-$p$ jet proves that the two words lie
on different correction axes.

#### Proof

Apply Corollary 1.1 to (3.4), and then use (3.2). $\square$

## 4. What the explicit lift does and does not buy

The explicit filtered lift remains useful in three exact ways.

1. It proves that the chosen R07 cubic jet has no $3$-primary obstruction
   in any lower-central degree.
2. It supplies compatible affine residuals and concrete correction words
   for finite nilpotent certificates.
3. It separates an implementation failure in a nilpotent window from the
   genuinely relative $S$-bearing obstruction.

It does not alter the remaining global target.  To obtain an Ihara witness
one must still construct an element of $\mathcal K_S^{GT}$ with the
prescribed outside roof coordinate, equivalently solve the coupled
nonsolvable B4 obstruction tree of v25, v33, and v39.  Because of (2.2), a
decisive new calculation should contain an $S$-bearing finite quotient;
running deeper only in pro-$p$ or nilpotent quotients cannot decide the
fake/witness dichotomy.

No fake certificate or Ihara witness is asserted here.

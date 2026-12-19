# R07 active nonabelian chief-factor classification v35

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Let

$$
S=PSL(2,8),\qquad
R_S(G)=
\bigcap_{\substack{K\triangleleft G\\G/K\text{ has no }S
\text{ composition factor}}}K.
\tag{0.1}
$$

V33 shows that the literal relative-dihedral defect is supported only in
the Brunnian image intersected with $R_S(G)$.  This note classifies the
nonabelian minimal normal groups which can occur in that residual.

The conclusion is:

$$
\boxed{
V=T^t\leq R_S(G),\quad t\leq6
\quad\Longrightarrow\quad T\cong PSL(2,8).}
\tag{0.2}
$$

In particular, a single active nonabelian simple chief factor must be the
same simple group which created the relative arithmetic correlation.  A
different simple type can be dragged into the residual only through a
permutation coupling of at least seven isomorphic factors.

## 1. The centralizer quotient

Let $G$ be finite and let

$$
V=T^t\triangleleft G
\tag{1.1}
$$

be a minimal nontrivial normal subgroup, where $T$ is nonabelian simple.
Put

$$
C=C_G(V).
\tag{1.2}
$$

Then $C\triangleleft G$ and

$$
V\cap C=Z(V)=1.
\tag{1.3}
$$

Conjugation gives embeddings

$$
G/C\hookrightarrow\operatorname{Aut}(V),
\qquad
G/VC\hookrightarrow\operatorname{Out}(V).
\tag{1.4}
$$

Moreover

$$
VC/C\cong V.
\tag{1.5}
$$

### Lemma 1.1 (residual action alternative)

Assume

$$
V\leq R_S(G).
\tag{1.6}
$$

Then either $T\cong S$, or $G/VC$ has $S$ as a composition factor.

#### Proof

Suppose $T\not\cong S$ and $G/VC$ has no $S$ composition factor.  The
kernel $VC/C\cong T^t$ also has no $S$ composition factor.  Since the
class of finite groups without an $S$ composition factor is closed under
extensions, the exact sequence

$$
1\longrightarrow VC/C
\longrightarrow G/C
\longrightarrow G/VC
\longrightarrow1
\tag{1.7}
$$

shows that $G/C$ has no $S$ composition factor.  Thus $C$ occurs among
the normal subgroups in the intersection (0.1), and

$$
R_S(G)\leq C.
\tag{1.8}
$$

Equations (1.6) and (1.8) give $V\leq C$, contradicting (1.3).
$\square$

## 2. A different simple type needs many factors

The automorphism group of a direct power has the standard form

$$
\operatorname{Out}(T^t)
\cong
\operatorname{Out}(T)^t\rtimes\mathfrak S_t.
\tag{2.1}
$$

By the Schreier theorem, $\operatorname{Out}(T)$ is solvable for every
finite simple group $T$.  Hence
$\operatorname{Out}(T)^t$ has no nonabelian simple composition factor.

Suppose $T\not\cong S$.  Lemma 1.1 and (1.4) put an $S$ composition
factor in a subgroup of (2.1).  It cannot come from the solvable normal
subgroup $\operatorname{Out}(T)^t$, so it must occur in the permutation
image in $\mathfrak S_t$.  Since

$$
|S|=504=2^3\,3^2\,7,
\tag{2.2}
$$

the order of that permutation image is divisible by $7$.  But a subgroup
of $\mathfrak S_t$ has order dividing $t!$.  Therefore

$$
\boxed{T\not\cong S\quad\Longrightarrow\quad t\geq7.}
\tag{2.3}
$$

This proves (0.2).

The bound uses only the prime $7$ and is deliberately conservative.  It
does not assume that a composition-factor occurrence already gives a
faithful degree-$t$ action of $S$.

### Corollary 2.1 (size cutoff)

Every nonabelian finite simple group has order at least $60$.  Hence an
active chief factor of a different simple type has

$$
|V|=|T|^t\geq60^7
=2\,799\,360\,000\,000.
\tag{2.4}
$$

Consequently, in every finite window of order below $60^7$, all active
nonabelian chief factors are powers of $PSL(2,8)$.

This is a structural cutoff, not an authorization to restrict the
cofinal universe to groups below that order.

## 3. The small active nonlinear problem

For

$$
V=S^t,\qquad S=PSL(2,8),
\tag{3.1}
$$

one has

$$
\operatorname{Out}(S)\cong C_3,
\qquad
\operatorname{Out}(V)\cong C_3^t\rtimes\mathfrak S_t.
\tag{3.2}
$$

Thus the outer twisting at every small active nonabelian layer consists
only of field automorphisms of order three and permutations of the
isomorphic factors.  The inner part is coordinatewise $S$.

This does not solve the nonlinear three-relation fibre.  It changes its
type from an arbitrary finite simple search to a pinned problem:

$$
\boxed{
\text{correction variables in }PSL(2,8)^t,\quad
\text{twists in }C_3^t\rtimes\mathfrak S_t.}
\tag{3.3}
$$

At $t=1$, the correction search has at most $504$ raw values before the
two hexagons, pentagon, and v27 side gates are imposed.  At larger $t$,
the five coface image is a subgroup of $S^{5t}$; its exact diagonal-strip
decomposition must be computed rather than replaced by five independent
choices.

## 4. Consequence and boundary

Combining v33 and (0.2), the first nonabelian part of the relative
obstruction tree has only two forms:

1. a $PSL(2,8)^t$ Brunnian chief layer, with the explicit field/permutation
   action (3.2); or
2. a different simple type repeated at least seven times, hence a chief
   factor of order at least $60^7$.

The first form is the immediate finite target for a literal nonlinear
solver.  The second form cannot be deleted from a cofinal proof, but it
cannot occur in any smaller finite window.

Abelian chief factors are not covered by this classification.  They may
be contained in $R_S(G)$ through nonsplit extension data even though the
factor itself is not $S$.  V27 supplies their charming/onto side-gate
dichotomy, but their relation equation still has to be solved.

No fake certificate, cofinal lift, or Ihara witness is asserted here.

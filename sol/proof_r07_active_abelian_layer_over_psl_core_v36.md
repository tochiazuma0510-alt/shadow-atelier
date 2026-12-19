# R07 active abelian layer over a pure PSL core v36

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

V35 shows that every small active nonabelian chief factor is a power of

$$
S=PSL(2,8).
\tag{0.1}
$$

This note treats an elementary-abelian chief layer immediately above a
pure $S$-core.  A central layer is forced to split and is outside the
$S$-formation residual.  Therefore every active abelian layer in this
setting has nontrivial module action and lies in the derived subgroup.
Its charming correction domain is the whole layer.

## 1. Vanishing of central extensions

The group $S$ is perfect and has trivial Schur multiplier:

$$
H_1(S,\mathbf Z)=0,\qquad H_2(S,\mathbf Z)=0.
\tag{1.1}
$$

For

$$
P=S^t
\tag{1.2}
$$

the product formula for integral homology gives

$$
H_1(P,\mathbf Z)=0,\qquad H_2(P,\mathbf Z)=0.
\tag{1.3}
$$

Indeed, all factor multipliers vanish and the cross terms
$H_1(S,\mathbf Z)\otimes H_1(S,\mathbf Z)$ vanish as well.

Let $V$ be a finite abelian group with trivial $P$-action.  The universal
coefficient sequence for group cohomology has

$$
0\longrightarrow
\operatorname{Ext}^1_{\mathbf Z}(H_1(P,\mathbf Z),V)
\longrightarrow H^2(P,V)
\longrightarrow
\operatorname{Hom}(H_2(P,\mathbf Z),V)
\longrightarrow0.
\tag{1.4}
$$

Equations (1.3)--(1.4) give

$$
\boxed{H^2(P,V)=0.}
\tag{1.5}
$$

Thus every central extension

$$
1\longrightarrow V\longrightarrow G\longrightarrow P\longrightarrow1
\tag{1.6}
$$

splits.  Because the action is trivial, the split extension is a direct
product:

$$
G\cong V\times P.
\tag{1.7}
$$

## 2. Central layers are residual-inactive

Let $R_S(G)$ be the formation residual of v33.  In (1.7), the normal
subgroup $P$ has quotient

$$
G/P\cong V,
\tag{2.1}
$$

which has no $S$ composition factor.  Hence $P$ is one of the normal
subgroups occurring in the defining intersection for $R_S(G)$, and

$$
R_S(G)\leq P.
\tag{2.2}
$$

Consequently

$$
\boxed{V\cap R_S(G)=1.}
\tag{2.3}
$$

By v33, a central elementary-abelian chief layer immediately above
$S^t$ cannot support the literal relative-dihedral defect.

## 3. Every active layer has full commutator domain

Now let

$$
1\longrightarrow V\longrightarrow G\longrightarrow S^t
\longrightarrow1
\tag{3.1}
$$

be any chief extension with

$$
V\cong C_p^d
\tag{3.2}
$$

a minimal nontrivial normal subgroup of $G$.  If the conjugation action
on $V$ is trivial, then $V\leq Z(G)$ and Section 1 applies; the layer is
inactive by (2.3).

If the action is nontrivial, then

$$
[V,G]\ne1.
\tag{3.3}
$$

The subgroup $[V,G]$ is normal in $G$ and contained in the minimal normal
group $V$.  Therefore

$$
\boxed{[V,G]=V,\qquad V\leq G'.}
\tag{3.4}
$$

V27 now implies that every value $v\in V$ has a commutator-word
representative.  Hence the commutator part of the charming condition
places no restriction on an active abelian correction at this layer.

### Theorem 3.1 (ACTIVE-ABELIAN-PSL-CORE)

For a chief extension (3.1), exactly the following alternatives occur:

1. $V$ is central; the extension splits as $V\times S^t$ and
   $V\cap R_S(G)=1$, so the relative defect is automatically trivial on
   this chief layer;
2. the $S^t$-action on $V$ is nontrivial; then $V=[V,G]\leq G'$, so
   every element of $V$ is available as a charming correction value.

In the second case the remaining relation problem is linear over
$\mathbf F_p$: it is the ONE-STEP-REL equation with the actual
$S^t$-module and five coface maps.  If the extension is nonsplit, v27
makes onto automatic after descent; if it is split, only the one-bit test
that the induced endomorphism is nonzero on $V$ remains.

## 4. Scope

The theorem removes a possible but spurious obstruction type: there is no
active central $C_p$ layer directly over a pure $PSL(2,8)^t$ core.
Every genuinely active abelian layer there is a nontrivial module and has
the full commutator correction domain.

The theorem does not classify the irreducible
$\mathbf F_p[PSL(2,8)^t]$-modules, compute the ONE-STEP-REL matrix, or
treat a lower quotient which also contains solvable outer/permutation
layers.  Those are separate finite stages.  No cofinal or Ihara conclusion
is asserted.

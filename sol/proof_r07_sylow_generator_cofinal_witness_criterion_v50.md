# R07 Sylow-generator cofinal witness criterion v50

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`,
`cross_checked=false`.

This note turns the stagewise Sylow-generator lemma `NA-5` into a cofinal
positive theorem.  It explains why one need not preserve the same R07 word,
or even the same Sylow generators, while solving successive chief steps.

Let $M$ be the pinned roof and put

$$
X=\mathcal{ML}(M),\qquad
A=\operatorname{Im}(G_{\mathbf Q}\to X),\qquad
[X:A]=3.
\tag{0.1}
$$

Use the pinned facts that $A$ is contained in every arithmetic image
$I_K$, that every $I_K$ is a subgroup of $X$, and that

$$
I_K=A\quad\text{or}\quad I_K=X.
\tag{0.2}
$$

The unique Sylow $3$-subgroup of $X$ is

$$
X^2,\qquad |X^2|=243,qquad X^2\not\le A.
\tag{0.3}
$$

The main criterion is:

$$
\boxed{
\begin{array}{c}
\text{at every chief edge, lift a generating set of one Sylow }3
\text{-subgroup}\\[1mm]
\Longrightarrow I_K=X\text{ at every cofinal level}\\[1mm]
\Longrightarrow\text{one fixed outside roof point, in particular row 36,
has a compatible profinite lift.}
\end{array}}
\tag{0.4}
$$

This is a sufficient theorem.  The local generator lifts are still the
joint ONE-STEP-REL problems.

## 1. One chief edge

Let $L\le H\le M$ be isolated B4 windows and suppose

$$
I_H:=\operatorname{Im}\bigl(\mathcal{ML}(H)\to X\bigr)=X.
\tag{1.1}
$$

Put

$$
J_{L,H}:=\operatorname{Im}\bigl(
\mathcal{ML}(L)\longrightarrow\mathcal{ML}(H)\bigr).
\tag{1.2}
$$

The image is a subgroup.  Let $P_H$ be a Sylow $3$-subgroup of
$\mathcal{ML}(H)$ and choose a finite generating set

$$
P_H=\langle g_{H,1},\ldots,g_{H,r_H}\rangle.
\tag{1.3}
$$

### Lemma 1.1 (SYL-GEN-EDGE)

If every $g_{H,j}$ belongs to $J_{L,H}$, then

$$
\boxed{I_L=X.}
\tag{1.4}
$$

#### Proof

The hypothesis and subgroup closure give $P_H\le J_{L,H}$.  The roof map

$$
\rho_H:\mathcal{ML}(H)\twoheadrightarrow X
\tag{1.5}
$$

is onto by (1.1).  Under a finite-group epimorphism the image of a Sylow
$3$-subgroup is a Sylow $3$-subgroup: $P_H\cap\ker\rho_H$ is a Sylow
$3$-subgroup of the normal kernel, so the $3$-part of the quotient order
is exactly $|\rho_H(P_H)|$.  By uniqueness in (0.3),

$$
\rho_H(P_H)=X^2.
\tag{1.6}
$$

Therefore

$$
X^2\le\rho_H(J_{L,H})=I_L.
\tag{1.7}
$$

Since $X^2\not\le A$, equation (0.2) excludes $I_L=A$, proving
(1.4). $\square$

Neither the generators $g_{H,j}$ nor their individual roof images need to
lie outside $A$.  Only their generated Sylow subgroup matters.

## 2. Propagation down an arbitrary finite refinement

Let

$$
K=H_s\le H_{s-1}\le\cdots\le H_1\le H_0=M
\tag{2.1}
$$

be a finite isolated refinement, subdivided so that every consecutive
kernel is a chief factor.  The existence of such an **isolated** chief
subdivision is an explicit hypothesis; an arbitrary normal chief series
need not consist of isolated windows.  At the edge
$H_i\le H_{i-1}$, choose any one
Sylow $3$-subgroup $P_{i-1}\le\mathcal{ML}(H_{i-1})$ and a generating set
of it.

### Theorem 2.1 (FINITE-SYL-PROP)

Assume that, for every $i=1,\ldots,s$, each chosen generator of
$P_{i-1}$ has some lift to $\mathcal{ML}(H_i)$.  Then

$$
\boxed{I_K=X.}
\tag{2.2}
$$

#### Proof

At $H_0=M$ the image is $X$ by definition.  Apply Lemma 1.1 successively
to the edges in (2.1). $\square$

The choices may be completely different at different edges.  No
compatibility between a lift used at edge $i$ and one used at edge $i+1$
is required for the conclusion (2.2).

## 3. Cofinal passage and recovery of one fixed outside point

Let

$$
M=K_0\ge K_1\ge K_2\ge\cdots
\tag{3.1}
$$

be a nested cofinal ladder of finite isolated B4 windows.  Insert a finite
isolated chief series between $K_{n-1}$ and $K_n$ whenever one has been
typed and proved to exist, and assume the generator-lift hypothesis of
Theorem 2.1 at every inserted edge.  More generally, no subdivision is
needed: it is enough to assume the hypothesis of Lemma 1.1 directly for
the edge $K_n\le K_{n-1}$.  Under either version,

$$
I_{K_n}=X\qquad(n\ge0).
\tag{3.2}
$$

Fix one roof point

$$
x_*\in X\setminus A;
\tag{3.3}
$$

for the present application take the pinned outside roof row 36.  Define

$$
L_n(x_*):=
\{b\in\mathcal{ML}(K_n):R_{K_n,M}(b)=x_*\}.
\tag{3.4}
$$

Equation (3.2) says that every finite set $L_n(x_*)$ is nonempty.

### Theorem 3.1 (COFINAL-SYL-WITNESS)

Under the hypotheses above, there is a compatible sequence

$$
b_n\in L_n(x_*),\qquad
R_{K_{n+1},K_n}(b_{n+1})=b_n
\quad(n\ge0).
\tag{3.5}
$$

It defines an element of original $\widehat{GT}$ with roof coordinate
$x_*$.  Hence the Ihara map is not surjective.

#### Proof

Make a rooted tree whose level-$n$ vertices are $L_n(x_*)$ and whose
edges are the reduction maps.  Every level is finite.  For every $n$, a
point of the nonempty set $L_n(x_*)$ reduces through all earlier levels
and therefore supplies a path of length $n$.  The tree has paths of
arbitrary finite length, so Koenig's lemma gives an infinite path, which
is (3.5).

Cofinality of (3.1) and the finite-shadow inverse-limit theorem identify
the compatible path with an original profinite GT element.  Its roof
coordinate is $x_*\notin A$, whereas every arithmetic GT element has roof
coordinate in $A$.  Thus it is not in the arithmetic image. $\square$

This argument is stronger than merely producing a possibly different
outside point at every level: it recovers the same prescribed $x_*$ after
stagewise image fullness has been proved.

At the $K2$ level the compatible branch therefore selects a point in the
row-36 fibre, namely one of the two pinned lifts R07/R40.  The argument does
not distinguish which of those two lifts survives.  Either choice is enough
for Ihara non-surjectivity because their common roof point is outside $A$.
Forcing R07 rather than R40 would require the stronger statement that the
R07 point itself, not merely its roof row, lies in every deeper image.

### Corollary 3.2 (canonical branch once the local theorem is known)

Fix total orders on all finite sets $\mathcal{ML}(K_n)$.  Among the
vertices at level one which have descendants at arbitrary depth, choose
the least; then repeat inside its descendant subtree.  This defines a
canonical lexicographically least sequence (3.5).

The definition is mathematically explicit.  A finite computation can
approximate it by increasing-depth backtracking.  It is not a claim that
finite data decide which vertex survives all future levels.

## 4. What must be solved locally

The criterion changes the local target from all outside points, or from a
single greedily fixed R07 representative, to a generating set of one
Sylow $3$-subgroup at each chief edge.

The results v36, v48, and v49 organize those local solves.

1. The marked $S$-head is fixed and its four-forget component is already
   supplied by v19.
2. A central elementary-abelian first kernel is inactive.
3. An active elementary-abelian kernel has its full commutator domain; one
   solves the joint linear ONE-STEP-REL equation for the selected Sylow
   generators.
4. An $S^t$ kernel is the labelled bounded-arity strip system of v48,
   again only for the selected generators.
5. A different active simple type immediately below the marked head has
   multiplicity at least nine by v49.

These are exact reductions.  They do not establish the required generator
lifts at every chief edge.  In particular, one failed chosen generator
does not imply $I_L=A$: another Sylow generating set may work, or $I_L=X$
may hold without the sufficient hypothesis.  A complete typed empty fibre
can still certify a dead finite component.

They also do not prove that an arbitrary chief series inserted between two
isolated windows remains isolated.  One must either prove that typing for
the chosen series (including any required isolatedization) or apply Lemma
1.1 directly to the original isolated edge.

## 5. Present claim boundary

Theorem 3.1 proves that the Sylow-generator programme, if completed at all
chief edges of one cofinal ladder, yields a row-36 Ihara witness (through
R07 or R40) without a separate compatibility hypothesis.  What remains is
local relation solvability, not inverse-limit selection.

The local hypothesis has not yet been proved for every active abelian and
nonabelian kernel.  Therefore this note itself declares neither a fake
certificate nor an Ihara witness.

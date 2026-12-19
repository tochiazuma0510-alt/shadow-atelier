# R07 arithmetic double orbit and relative-dihedral sign absorber v75

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false` except
for the explicitly cited finite index-three census.  No Ihara witness is
declared in this note.

This note starts from the fixed v74 checkpoint and does not reopen the
relative-dihedral seed, the v64 nested product, the v66 finite decision
selector, or the v73 compactness theorem.

It proves four precise improvements.

1. For a nonnormal arithmetic subgroup of index three, all nonarithmetic
   roof values form one arithmetic double orbit.  At every finite original
   stage the outside roof support is therefore either empty or the entire
   648-point orbit.
2. At an abelian diagram-chief step, the v72 hexagon and normalized Brunnian
   obstruction classes are fixed by a canonical **arithmetic two-sided
   stabilizer**.  This action uses only genuine arithmetic lifts and is not
   circular in the desired outside lift.
3. The remaining characteristic-three sign block has an explicit
   relative-dihedral absorber: if the involution difference is realized by
   a common-word hexagon-kernel correction, then the normalized sign
   obstruction is zero and the correction is a closed formula.
4. Combining these statements with v27, v38, v48--v52, v64, and v73 gives
   an exact local-to-global witness theorem and an exact list of the inputs
   which are still missing.

The third statement is the rigorous sense in which the explicit formula
behind

$$
 [Y^4,s_0]=Y^{-1}
\tag{0.1}
$$

can guide the all-stage lift.  Formula (0.1) alone does not establish the
required A.18 comparison at an arbitrary diagram-chief factor.

## 1. The outside 648 points are one arithmetic double orbit

Let $X$ be a finite group and let $A<X$ be nonnormal of index three.  Put

$$
 B=\operatorname{core}_X(A)=\bigcap_{x\in X}xAx^{-1}.
\tag{1.1}
$$

### Lemma 1.1 (INDEX3-DOUBLE-ORBIT)

The coset action gives

$$
 X/B\cong S_3,
 \qquad A/B\cong C_2.
\tag{1.2}
$$

For every $x\in X\setminus A$,

$$
 \boxed{X=A\sqcup AxA},
 \qquad
 \boxed{A\cap x^{-1}Ax=B}.
\tag{1.3}
$$

In particular,

$$
 |B|=|X|/6,
 \qquad |AxA|=2|A|.
\tag{1.4}
$$

For $|X|=972$ and $|A|=324$, these orders are $162$ and $648$.

#### Proof

The transitive image of $X$ on the three left cosets of $A$ is either
$C_3$ or $S_3$.  The first case makes $A$ normal, so nonnormality gives
$S_3$.  Its kernel is (1.1), proving (1.2).

In $S_3$, a point stabilizer $C_2$ has exactly two double cosets: itself
and its four-element complement.  Pulling them back proves the first
formula in (1.3).  Two distinct point stabilizers in $S_3$ intersect
trivially.  Since $x\notin A$, the images of $A$ and $x^{-1}Ax$ are
distinct point stabilizers, so their intersection pulls back to $B$.
The order formulas follow. $\square$

Equivalently, let $A\times A$ act on $X$ by

$$
 (a_L,a_R)\cdot y=a_Lya_R^{-1}.
\tag{1.5}
$$

The outside set $X\setminus A$ is one orbit.  The stabilizer of
$x\notin A$ is

$$
 \Delta_xB
 =\{(xbx^{-1},b):b\in B\}\cong B.
\tag{1.6}
$$

The v67 finite census independently reports (at finite-census grade) that
both surviving candidates `IDX3-NN-09` and `IDX3-NN-12` have order $324$
and core order $162$.  This numerical agreement does not itself select the
actual arithmetic subgroup.

## 2. One outside roof at a finite stage gives every outside roof

Let $K\le M$ be an original isolated refinement and write

$$
 r_K:ML(K)\longrightarrow X=ML(M).
\tag{2.1}
$$

Let $A_K$ be the arithmetic image in $ML(K)$.  Arithmetic naturality gives

$$
 r_K(A_K)=A.
\tag{2.2}
$$

### Proposition 2.1 (OUTSIDE-ORBIT-SATURATION)

If one element $g\in ML(K)$ has $r_K(g)\notin A$, then

$$
 \boxed{r_K(ML(K))=X.}
\tag{2.3}
$$

More explicitly, every one of the 648 elements of $X\setminus A$ has a
lift in $ML(K)$.

#### Proof

Put $x=r_K(g)$.  For $y\in X\setminus A$, Lemma 1.1 gives
$y=a_Lxa_R^{-1}$ with $a_L,a_R\in A$.  By (2.2), choose
$\widetilde a_L,\widetilde a_R\in A_K$ above them.  Since $ML(K)$ is a
group,

$$
 \widetilde a_Lg\widetilde a_R^{-1}\in ML(K)
\tag{2.4}
$$

and its roof value is $y$.  Arithmetic elements already supply every roof
in $A$, proving (2.3). $\square$

This is the two-sided orbit form of the already-fixed one-outside lemma.
It has two useful consequences.

1. At one finite stage, outside support cannot consist of 216 or 432 roof
   values: it is either zero or all 648 actual outside values.
2. To prove stagewise outside nonemptiness, one outside roof may be used as
   a representative.  To prove emptiness, all branches above that roof
   must still be covered; the death of one chosen prefix is not enough.

The second warning is the same fixed-branch/full-fibre distinction as v3
Section 8.1.

## 3. The canonical noncircular stabilizer at one chief step

Consider a diagram-chief edge $K<H$ and a complete coarse shadow
$g\in ML(H)$.  Let $A_H$ and $A_K$ be the arithmetic images at the two
levels.  Define the two-sided arithmetic stabilizer

$$
 \operatorname{St}^{\rm ar}_H(g)
 =\{(a_L,a_R)\in A_H\times A_H:
       a_Lga_R^{-1}=g\}.
\tag{3.1}
$$

At the roof level $H=M$ and $g=x\notin A$, (1.6) identifies this group
with $B$ of order $162$.  At a deeper prefix its image in $B$ may be
proper.  No persistence of the full order-$162$ stabilizer is assumed.

Let

$$
 \widetilde{\operatorname{St}}^{\rm ar}_{K/H}(g)
 =\{(u_L,u_R)\in A_K\times A_K:
 r_{K,H}(u_L)g r_{K,H}(u_R)^{-1}=g\}.
\tag{3.2}
$$

This group is defined before a desired fine outside lift exists.  It uses
only arithmetic elements, which exist at every original level.  It acts on
the raw fine fibre above $g$ by

$$
 (u_L,u_R)\cdot z=u_Lzu_R^{-1}.
\tag{3.3}
$$

The v72 space $C$ can be one component of that raw fibre (for example one
fixed scalar slot).  Let

$$
 \widetilde{\operatorname{St}}^{\rm ar,C}_{K/H}(g)
 \le \widetilde{\operatorname{St}}^{\rm ar}_{K/H}(g)
\tag{3.3a}
$$

be the subgroup whose transport preserves the selected component $C$ and
the matched diagram-chief data.  If the full stabilizer permutes several
components, one must either use (3.3a) or form the direct sum of the
obstruction problems over the whole component orbit.  Projecting a
transported point back to one component without this typing is not allowed.
In particular, the order-$162$ roof stabilizer need not survive unchanged
as an action on one deeper fixed-$m$ component.

### Proposition 3.1 (ARITHMETIC-TRANSPORT-NATURALITY)

At an abelian diagram-chief edge, form the v72 data

$$
 E:C\to Y,
 \qquad \mathscr P:C\to Z_3^{\rm rel},
 \qquad H_0=\ker E.
\tag{3.4}
$$

Put

$$
 \mathcal O_{\rm hex}=Y/E(C),
 \qquad
 \mathcal O_{\rm Br}=Z_3^{\rm rel}/\mathscr P(H_0).
\tag{3.5}
$$

The typed action (3.3a) transports the complete affine relation-lifting
problem and induces linear actions on the two quotients in (3.5).  The canonical
classes

$$
 \bar h=[h]\in\mathcal O_{\rm hex},
 \qquad
 o=[\beta+\mathscr P(c_0)]\in\mathcal O_{\rm Br}
\tag{3.6}
$$

are fixed by
$\widetilde{\operatorname{St}}^{\rm ar,C}_{K/H}(g)$.  The second class is
formed after $\bar h=0$ and is independent of the chosen hexagon solution
$c_0$.

#### Proof

Multiplication on the left and right by genuine fine shadows preserves the
fine shadow group, all printed relations, and the reduction to $g$ because
of (3.2).  Hence (3.3) is an automorphism of the complete affine lifting
problem.  On an abelian chief factor, differences of raw lifts are linear,
so the affine transport has a linear part on correction and residual
spaces.  The Fox formula of v71 is natural under multiplication by exact
solutions; therefore it intertwines $E$ and $\mathscr P$ and descends to
(3.5).

Changing a raw section changes $h$ by $E(C)$, so $\bar h$ is fixed.  Once
$\bar h=0$, transport sends $c_0$ to another hexagon solution.  Their
difference lies in $H_0$, and the proof of v72 Lemma 4.1 gives

$$
 u\bigl(\beta+\mathscr P(c_0)\bigr)
 -\bigl(\beta+\mathscr P(c_0)\bigr)
 \in\mathscr P(H_0).
\tag{3.7}
$$

Thus $o$ is fixed.  Using the typed subgroup of the lifted stabilizer,
rather than a chosen section onto its coarse image, removes every
lift-choice ambiguity.  The restriction to (3.3a) is exactly what prevents
a scalar/component permutation from being mistaken for an endomorphism of
one v72 obstruction quotient.
$\square$

### Corollary 3.2 (STABILIZER-FIXED-SPACE TEST)

At an abelian step, the two conditions

$$
 \mathcal O_{\rm hex}^{\widetilde{\operatorname{St}}^{\rm ar,C}}=0,
 \qquad
 \mathcal O_{\rm Br}^{\widetilde{\operatorname{St}}^{\rm ar,C}}=0
\tag{3.8}
$$

imply that the relation fibre is nonempty.  A relation correction is then
given by v72 formula

$$
 c=c_0-S\bigl(\beta+\mathscr P(c_0)\bigr).
\tag{3.9}
$$

With matrices for generators $s$ of the finite stabilizer, (3.8) is the
finite rank test

$$
 \bigcap_s\ker(s-1)=0.
\tag{3.10}
$$

This is a sufficient test, not a necessary one: the particular canonical
class may be zero even if the fixed space is nonzero.

The construction is noncircular, but it does not by itself kill the known
characteristic-three sign survivor.  A sign module which factors through
$X/B\cong S_3$ is trivial on the core $B$, so its $B$-fixed space can be
the whole module.  The next section treats precisely this residual case.

## 4. Relative-dihedral absorption of the characteristic-three sign block

Let $k$ be a field of odd characteristic.  Keep the abelian local data of
(3.4), and suppose $W\le Z_3^{\rm rel}$ is a subspace preserved by an
involution $\theta$.  Assume

$$
 \theta|_W=-1.
\tag{4.1}
$$

The decisive extra datum is not the abstract existence of an involution.
It is a typed common-word map

$$
 \iota:W\longrightarrow H_0=\ker E
\tag{4.2}
$$

such that

$$
 \boxed{\mathscr P\iota=1-\theta\quad\text{on }W.}
\tag{4.3}
$$

Condition (4.2) says the correction preserves both hexagons.  Condition
(4.3) is the literal A.18 comparison; it may not be replaced by an abstract
isomorphism of two sign modules.

### Theorem 4.1 (REL-DIH-SIGN-ABSORB)

Under (4.1)--(4.3),

$$
 \boxed{W\subseteq\mathscr P(H_0).}
\tag{4.4}
$$

More precisely,

$$
 S_{\rm dih}=2^{-1}\iota:W\longrightarrow H_0
\tag{4.5}
$$

is a right inverse to $\mathscr P$ on $W$.  Over $\mathbf F_3$ one has
$2^{-1}=2$, so

$$
 \boxed{S_{\rm dih}=2\iota.}
\tag{4.6}
$$

Consequently a normalized Brunnian obstruction supported on $W$ is zero,
and its explicit correction component is

$$
 \boxed{c_{\rm dih}=-2\iota(\eta_W)}
 \qquad (k=\mathbf F_3).
\tag{4.7}
$$

#### Proof

Equation (4.1) gives $(1-\theta)|_W=2$.  Since $2$ is invertible,

$$
 \mathscr P(2^{-1}\iota(w))
 =2^{-1}(1-\theta)w=w.
\tag{4.8}
$$

This proves (4.4)--(4.6).  Subtracting the displayed preimage of the
$W$-component of the residual gives (4.7), exactly as in v72 (3.6).
$\square$

The map $\iota$ in Theorem 4.1 can itself be constructed by dihedral
antisymmetrization.  This is the main new algebraic step.

### Theorem 4.2 (DIHEDRAL-ANTISYMMETRIZATION)

Suppose there are involutions

$$
 \theta_C:C\to C,
 \qquad \theta_Y:Y\to Y,
 \qquad \theta_Z:Z_3^{\rm rel}\to Z_3^{\rm rel}
\tag{4.8a}
$$

such that

$$
 E\theta_C=\theta_YE,
 \qquad
 \mathscr P\theta_C=\theta_Z\mathscr P.
\tag{4.8b}
$$

Let $W\le Z_3^{\rm rel}$ satisfy

$$
 \theta_Z|_W=-1,
 \qquad
 W\subseteq\mathscr P(C).
\tag{4.8c}
$$

Assume also that $\theta_Y=1$ on $E(j(W))$, where
$j:W\to C$ is any linear section of $\mathscr P$ over $W$.  Then

$$
 \boxed{\iota=(1-\theta_C)j:W\longrightarrow\ker E}
\tag{4.8d}
$$

satisfies (4.3).  Hence Theorem 4.1 kills the whole $W$-part of the
normalized obstruction.

It is enough, and easier to certify, that $\theta_Y=1$ on all of $Y$.

#### Proof

For $w\in W$, equivariance and the evenness assumption give

$$
 E\iota(w)
 =E j(w)-\theta_YE j(w)=0.
\tag{4.8e}
$$

Similarly,

$$
 \mathscr P\iota(w)
 =w-\theta_Zw=(1-\theta_Z)w.
\tag{4.8f}
$$

This is (4.2)--(4.3). $\square$

There is also a class-specific version.  To kill one canonical residual
$w=\eta_W$, it is enough to exhibit one $c\in C$ with
$\mathscr P(c)=w$ and $\theta_YE(c)=E(c)$; then
$(1-\theta_C)c\in\ker E$ has pentagon image $2w$.  Thus full
surjectivity onto $W$ is not necessary for the particular R07 class.

Theorem 4.2 separates the former joint problem into two smaller tests:

1. typed involution equivariance and the even/odd parity
   $(\theta_Y,\theta_Z)=(+1,-1)$;
2. the pentagon-only inclusion $W\subseteq\mathscr P(C)$, or just
   $\eta_W\in\mathscr P(C)$.

The difficult condition is no longer that a chosen pentagon preimage also
happen to satisfy both hexagons; antisymmetrization enforces the hexagons.

There is a still stronger version when the explicit raw lift itself has a
dihedral partner in the same coarse fibre.

### Theorem 4.3 (ODD-BASE-DIHEDRAL-CORRECTION)

Keep (4.8a)--(4.8b).  Let $f_0$ be the chosen raw lift with residuals
$h\in Y$ and $\beta\in Z_3^{\rm rel}$.  Suppose:

1. $\theta f_0$ lies in the same marked coarse fibre as $f_0$, and their
   difference is $d_\theta\in C$;
2. $\theta_Yh=h$;
3. $W$ is equipped with a $\theta_Z$-equivariant projection
   $\operatorname{pr}_W$ (automatic for the full $(-1)$-eigenspace), the
   relevant pentagon survivor lies in $W$, and
   $\theta_Z\beta_W=-\beta_W$.

Then

$$
 E(d_\theta)=0,
 \qquad
 \operatorname{pr}_W\mathscr P(d_\theta)=-2\beta_W.
\tag{4.8g}
$$

Choose any hexagon solution $c_0$, and put

$$
 c_+=\frac12(c_0+\theta_Cc_0).
\tag{4.8h}
$$

Then $c_+$ is again a hexagon solution and

$$
 \operatorname{pr}_W\mathscr P(c_+)=0.
\tag{4.8i}
$$

Consequently the explicit correction

$$
 \boxed{c_{\rm odd}=c_++\frac12d_\theta}
\tag{4.8j}
$$

kills both hexagons and the entire $W$-component of the pentagon defect.
Over $\mathbf F_3$ this is

$$
 \boxed{c_{\rm odd}=2(c_0+\theta_Cc_0)+2d_\theta.}
\tag{4.8k}
$$

Any complementary normalized component must still be killed by v72
detection or a separate section.

#### Proof

The two raw lifts are related by $d_\theta$, so affine naturality gives

$$
 E(d_\theta)=\theta_Yh-h=0,
\tag{4.8l}
$$

and

$$
 \mathscr P(d_\theta)=\theta_Z\beta-\beta.
\tag{4.8m}
$$

Projection to the $(-1)$-space $W$ proves (4.8g).  Equivariance and
$\theta_Yh=h$ give

$$
 E(c_+)=-h.
\tag{4.8n}
$$

The vector $c_+$ is $\theta_C$-fixed, so $\mathscr P(c_+)$ is
$\theta_Z$-fixed.  Its projection to the $(-1)$-space is zero because $2$
is invertible.  Finally, $(1/2)d_\theta\in\ker E$ and its $W$-pentagon
image is $-\beta_W$.  This proves (4.8j); in $\mathbf F_3$,
$1/2=2$ and (4.8h) becomes $2(c_0+\theta_Cc_0)$, giving (4.8k).
$\square$

Theorem 4.3 is the most direct use of an explicit lift: one does not first
classify the whole sign module or find a global section.  One displays the
involutive partner of the actual raw word and substitutes its difference in
(4.8j).

### 4.4 Connection with the explicit dihedral word

V8 constructs a literal word $S$ whose finite marked image is an
involution $s_0$ satisfying

$$
 s_0Ys_0=Y^{-1},
 \qquad [Y^4,s_0]=Y^{-1}.
\tag{4.9}
$$

Thus (4.9) is a concrete base instance of the operator $1-\theta$.
For an arbitrary actual diagram-chief factor it proves Theorem 4.2's
hypotheses only
after all of the following are shown:

1. the word-induced involution descends to the matched arity-$3/4/5$
   factor and preserves the relative common-word correction domain;
2. $E$ and the **literal five-coface** map $\mathscr P$ are equivariant;
3. its action is $+1$ on the relevant hexagon residual and $-1$ on the
   surviving pentagon block $W$;
4. $W\subseteq\mathscr P(C)$, or the particular canonical residual lies
   in $\mathscr P(C)$.

Call these four statements together `DIH-A18-COMP`.  They are strictly
stronger than the pure dihedral theorem and strictly weaker than demanding
that the whole A.13--A.18 complex be induced or contractible.

If the normalized obstruction quotient consists only of moving/induced
blocks already killed by v72 and a sign block satisfying `DIH-A18-COMP`,
then the entire abelian relation obstruction vanishes.  This is the exact
relative-dihedral generalization sought by the explicit-lift programme.

### 4.5 The balanced commutator core has not disappeared

The two cores emphasized by the researcher are

$$
 \chi_{07}=[x,y][y,z]^{-1},
 \qquad
 \chi_{40}=[x,y]^{10}[y,z]^{-1},
 \qquad z=y^{-1}x^{-1}.
\tag{4.10}
$$

More generally, in $\gamma _2F_2/\gamma _3F_2$ one has

$$
 [x,y]^A[y,z]^B\equiv(A+B)[X,Y].
\tag{4.11}
$$

Indeed $Z=-Y-X$ in degree one, and hence
$[Y,Z]=[Y,-Y-X]=[X,Y]$.  Therefore

$$
 \chi_{07}\in\gamma _3F_2,
 \qquad
 \chi_{40}\equiv9[X,Y]\pmod{\gamma _3F_2}.
\tag{4.12}
$$

This is the first, genuinely useful cancellation built into R07: the
balanced coefficients $(A,B)=(1,-1)$ remove the degree-two commutator
coordinate which is present in the Cohen--Wu canary $f_0=[x,y]$.  It is
also why the lower-central recursion can start deeper than a generic
commutator word.

Equation (4.12) must not be overextended.  It does not say that the literal
pentagon defect of $\chi_{07}$ is trivial, and it does not imply (4.3) on an
arbitrary nonnilpotent chief factor.  The all-stage role of the balanced
core is exactly to provide the explicit involution/difference operator
whose typed A.18 realization is demanded by `DIH-A18-COMP`.

On the lower-central and all-prime pronilpotent factors, v31 and
v41--v46 already construct the required correction by their graded
recursion.  Those factors do not need to be reopened in order to apply this
note.  The new comparison is required only for actual nonpronilpotent
diagram-chief factors, in particular a characteristic-three abelian layer
lying below an active $PSL(2,8)$ residual head.

There is no unconditional theorem with (4.3) deleted.  The
one-dimensional $\mathbf F_3$ sign module is an explicit abstract survivor
of the index-three relative obstruction calculation in T-29.  Hence a proof
which uses only the orders $3$ and $2$, or only the abstract sign action,
cannot establish (4.4).

## 5. Side gates after the relation correction

The relation solve is not yet a complete finite shadow.  The existing
side-gate theorems reduce the remaining audit as follows.

1. The correction domain $C$ fixes the old marking and roof value by
   definition.
2. On the R07 branch $m=0$, so the unit value is $2m+1=1$.
3. V38 gives
   $R_{PSL(2,8)}(G)=[R_{PSL(2,8)}(G),G]\le G'$, so the commutator part of
   charmingness is automatic on the exact relative domain.
4. Diagram-chief typing from v71 gives all coface/deletion and
   representative-independence maps at the factor.
5. By v27, onto is automatic at a nonsplit chief extension.  At a split
   extension the only remaining gate is

   $$
   T|_V\ne1.
   \tag{5.1}
   $$

6. By v73, a future-safe local class is not required for the existence of
   some witness.  It is required only for a backtracking-free explicit
   branch.

Thus, after Theorem 4.1, no unlisted nonlinear ``charming correction'' is
still hidden in the abelian step.  The only possible post-relation failure
is the split onto bit (5.1).

## 6. Nonabelian first-death certificates

At a nonabelian diagram-chief factor the additive argument of Sections 3--4
does not apply.  V48 writes a $PSL(2,8)^u\to PSL(2,8)^t$ step as a labelled
bounded-arity factor graph; v52 peels every variable leaf, leaving only its
incidence 2-core.  More generally, v66's finite selector gives an exact
full-domain decision for any supplied finite simple type.

Therefore a nonabelian branch dies at one step exactly when

$$
 \mathcal T_g^{-1}(1,1,1)
 \cap\operatorname{Adm}(g)=\varnothing,
\tag{6.1}
$$

with complete common-word occurrence coverage and the split onto bit
included.  For a PSL strip, (6.1) may be certified by an empty labelled
2-core solve after v52 back-substitution.  Leaf peeling alone is not an
existence theorem when a core remains.

The current repository census records no serialized actual isolated B4 PSL
strip occurrence roster.  Thus (6.1) cannot presently be evaluated
uniformly from the existing PSL model assets.  This is a data boundary, not
a mathematical nonexistence result.

## 7. Exact local-to-global witness theorem

Let $\mathcal I$ be a cofinal intersection-closed family of original
isolated refinements below $M$.  Assume the actual arithmetic roof image
$A<X$ is nonnormal of index three.

### Theorem 7.1 (R07-LOCAL-TO-WITNESS)

Suppose that for every $K\in\mathcal I$ one can choose a finite
diagram-chief chain from the roof to $K$ and an outside branch along that
chain such that every edge passes the following complete test.

1. At an abelian edge, the hexagon class in $\mathcal O_{\rm hex}$ is zero.
2. The normalized Brunnian residual splits into parts for which either
   v72 identity-coset detection applies, the canonical class is directly
   zero, or Theorem 4.1 applies through an authenticated
   `DIH-A18-COMP` map.
3. The relation correction passes the v27 split onto bit when the extension
   is split.
4. At a nonabelian edge, the exact common-word finite system (6.1), including
   its side gate, has a solution.

Then

$$
 ML(K)\cap r_K^{-1}(X\setminus A)\ne\varnothing
 \qquad(K\in\mathcal I).
\tag{7.1}
$$

Consequently v73 gives a compatible profinite GT element whose roof value
is outside $A$.  Hence an Ihara non-surjectivity witness exists.

If the local choices are made compatibly along one nested cofinal chain,
v64 gives the stronger explicit product

$$
 f_\infty=f_0c_0c_1c_2\cdots.
\tag{7.2}
$$

If they are not compatible, (7.1) is still enough for the existential
witness by v73; no future-safe selector is needed.

#### Proof

V72 Theorem 3.1 and Theorem 4.1 solve every listed abelian relation edge;
Section 5 supplies its remaining side gates.  Condition 4 solves every
nonabelian edge by the exact finite equivalence of v3/v48/v66.  Induction
along the chosen finite chain therefore produces one complete typed outside
shadow at $K$, proving (7.1).  Apply v73 Theorem 2.1.  For compatible
choices, apply the convergence and relation-replay theorem of v64. $\square$

This theorem is not tautological: it replaces ``a fine shadow exists'' by
two displayed linear obstruction classes, one typed dihedral comparison,
one finite nonabelian core solve, and one possible onto bit.  It is still a
conditional theorem because those local conditions have not been proved at
every actual edge.

## 8. Arithmetic row typing: the exact unordered-pair shortcut

Let the frozen finite component maps be the order-$108$ K9 component and
the order-$54$ NS4 component, and let $c_{\infty}$ be the exact
complex-conjugation row (zero-based row 891 in the v67 census).

### Proposition 8.1 (PAIR-FROM-THREE-FINITE-GATES)

If the actual marked subgroup $A\le X$ satisfies

$$
 |A|=324,quad A\text{ nonnormal},quad
 \operatorname{pr}_{K9}(A)=K9,quad
 \operatorname{pr}_{NS4}(A)=NS4,quad
 c_{\infty}\in A,
\tag{8.1}
$$

then

$$
 \boxed{A\in\{A_9,A_{12}\}.}
\tag{8.2}
$$

#### Proof

The cross-checked exhaustive index-three census has twelve nonnormal
subgroups.  The two component-surjectivity gates leave exactly six, and
the exact complex-conjugation row leaves exactly `IDX3-NN-09` and
`IDX3-NN-12`. $\square$

Thus joint Frobenius data are needed to select the **orientation** between
$A_9$ and $A_{12}$, but not to prove the unordered-pair statement once all
five predicates in (8.1) have been authenticated for the actual marked
image.  The present note does not authenticate those arithmetic predicates;
therefore it does not upgrade v67's `BLOCKED_UNKNOWN` arithmetic payload.

Under (8.2), the common 432-point pool, including rows 9 and 36, is outside
the actual arithmetic image.  A row-9 lift produced by Theorem 7.1 is then a
named witness without choosing the orientation.

## 9. First-death form and fixed restart point

Suppose the witness conclusion of Theorem 7.1 fails.  At some finite $K$,
the outside fibre is empty.  Along every candidate outside branch in a
finite diagram-chief chain there is a first dead edge.  V66 makes this a
finite complete certificate.  Its terminal type is exactly one of:

1. nonzero hexagon cokernel class $\bar h$;
2. nonzero normalized Brunnian class $o$, whose surviving fixed/sign part
   fails both v72 detection and `DIH-A18-COMP` absorption;
3. an empty nonabelian common-word core solve;
4. a relation solution fibre on which the split onto bit always fails.

For a **fixed branch**, one such certificate kills only that branch.  A
finite-stage fake certificate must cover every coarse component and every
correction in the complete outside fibre.  This quantifier is unchanged.

The restart point after v75 is therefore not the relative-dihedral theorem,
the B3 seed, compactness, future safety, or the definition of the
obstruction.  It is the following actual comparison/exclusion statement:

```text
R07-FIRST-DEATH-EXCLUSION:
  at every actual outside diagram-chief edge,
  no terminal of types 1--4 occurs;
  in the characteristic-three abelian survivor this means
  DIH-A18-COMP (or direct normalized-class zero),
  and at a nonabelian edge it means a complete core solution plus onto.
```

The exact terminal ledger is:

```text
INDEX3_OUTSIDE_DOUBLE_ORBIT:                 COMPLETE_PAPER
FINITE_STAGE_OUTSIDE_ORBIT_SATURATION:       COMPLETE_PAPER
NONCIRCULAR_ARITHMETIC_STABILIZER_ACTION:    COMPLETE_PAPER
RELATIVE_DIHEDRAL_SIGN_ABSORBER:             COMPLETE_PAPER_CONDITIONAL_ON_DIH_A18_COMP
FUTURE_SAFE_REQUIRED_FOR_EXISTENTIAL_WITNESS:NO
ALL_ACTUAL_DIH_A18_COMPARISONS:              OPEN
ALL_ACTUAL_NONABELIAN_CORE_SOLVES:            OPEN
ALL_SPLIT_ONTO_BITS:                          OPEN
ARITHMETIC_H_PAIR:                            BLOCKED_UNKNOWN
ORIGINAL_COFINAL_EXPLICIT_LIFT:               NOT_YET_CONSTRUCTED
IHARA_COUNTEREXAMPLE_WITNESS:                 NOT_DECLARED
RESTART_POINT:                                R07-FIRST-DEATH-EXCLUSION
```

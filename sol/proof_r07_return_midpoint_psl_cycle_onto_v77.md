# R07 return midpoint and PSL-cycle onto solver v77

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This note advances two previously open parts of
`R07-FIRST-DEATH-EXCLUSION` without declaring an all-stage lift or an
Ihara witness.

The two new conclusions are:

1. complex conjugation gives an exact return reflection of the R07 fibre,
   and its affine midpoint kills the whole odd part of the **joint**
   hexagon/A.18 residual; and
2. every connected simple-cycle core in a $PSL(2,8)$ strip is an exact
   fixed-point problem on at most 504 roots, with the split-onto test
   evaluated on the same roots.

The actual all-edge return typing/parity and the actual labelled core
roster are not yet serialized.  Those are retained as explicit premises
below.

## 1. The named outside point and its exact return

Put

$$
 X=GT(M),\qquad |X|=972,
$$

and write $c_\infty\in X$ for the exact complex-conjugation row.  In the
frozen canonical artifact it is zero-based row 891, with

$$
 m=17,\qquad f=1.
\tag{1.1}
$$

The rows 9 and 36 have $m=0$, identity $PSL$ key, and dihedral rotation
keys respectively

$$
 (1,8,0),\qquad (4,5,0).
\tag{1.2}
$$

Equivalently their affine dihedral coordinates have $u=2m+1=1$ and some
$k\in\mathbf Z/9$, while $c_\infty$ has $(u,k)=(-1,0)$.  The exact key
law is

$$
 (u_1,k_1)(u_2,k_2)
   =(u_1u_2,k_1+u_1k_2).
\tag{1.3}
$$

### Proposition 1.1 (ROOF-RETURN)

For $x$ equal to row 9 or row 36,

$$
 \boxed{c_\infty x c_\infty^{-1}=x^{-1}.}
\tag{1.4}
$$

#### Proof

On the dihedral coordinate, (1.3) gives

$$
 (-1,0)(1,k)(-1,0)=(1,-k)=(1,k)^{-1}.
\tag{1.5}
$$

The other frozen component is the identity for both rows in (1.2), and
$c_\infty$ has empty word, so conjugation and inversion both retain that
identity component.  The canonical $(m;\delta;\pi)$ key is injective on the
972 rows.  Thus the equality of the complete keys proves (1.4) in $X$,
not merely in its dihedral quotient. $\square$

By v76, relative to the accepted marked arithmetic-field package,

$$
 \boxed{\text{rows 9 and 36 are actually nonarithmetic}.}
\tag{1.6}
$$

No choice between `IDX3-NN-09` and `IDX3-NN-12` is needed for (1.6).

Now let

$$
 \rho:G_2:=GT_3(K2)\longrightarrow X.
\tag{1.7}
$$

V60 Proposition 1.2 proves that $G_2$ has a unique Sylow 3-subgroup
$P_0$, that

$$
 \rho|_{P_0}:P_0\xrightarrow{\sim}X^2,
\tag{1.8}
$$

and that R07 is the unique 3-element over row 36.  Let
$c_2\in G_2$ be the genuine complex-conjugation point.  It has order two
and reduces to $c_\infty$.

### Proposition 1.2 (R07-ARITHMETIC-REVERSAL)

$$
 \boxed{c_2\,R07\,c_2^{-1}=R07^{-1}.}
\tag{1.9}
$$

#### Proof

Uniqueness makes $P_0$ characteristic in $G_2$, hence $c_2$ normalizes
$P_0$.  The left side of (1.9) is therefore a 3-element in $P_0$ and, by
Proposition 1.1, its roof image is row $36^{-1}$.  The element $R07^{-1}$
is another element of $P_0$ with the same image.  Injectivity of (1.8)
forces equality. $\square$

Define

$$
 \mathfrak R(g)=c_2g^{-1}c_2^{-1}.
\tag{1.10}
$$

It is an involutive anti-automorphism and Proposition 1.2 says

$$
 \mathfrak R(R07)=R07.
\tag{1.11}
$$

At every finer genuine shadow group $G$ carrying its compatible
complex-conjugation point $c_G$, put
$\mathfrak R_G(g)=c_Gg^{-1}c_G^{-1}$.  This preserves the fibre over R07.
Indeed, if $q:G\to G_2$ and $q(g)=R07$, then

$$
 q(\mathfrak R_G(g))
 =c_2R07^{-1}c_2^{-1}=R07.
\tag{1.12}
$$

Thus the return is canonical; it is not an arbitrary transport by an
$A\times A$ lift.

## 2. Joint affine midpoint correction

Let $k$ be a field of characteristic different from two.  Let

$$
 \mathcal A=a_0+C
\tag{2.1}
$$

be the affine torsor of typed lifts of a fixed coarse point across one
abelian diagram-chief edge.  The target $Q$ below is the direct sum of all
registered residual coordinates in the **full relator orbit**: both
hexagons and the ordered five-term A.18 residual, with any normalization
quotients already applied.  Write the affine joint residual as

$$
 \Omega(a_0+c)=\beta+L(c),
 \qquad L:C\longrightarrow Q.
\tag{2.2}
$$

The typed predicate needed at the edge is the following.

```text
REV-A18-TYPED:
  the return anti-involution preserves the old marking, unit, coarse
  R07 fibre, correction domain, and complete coface/deletion diagram;
  it permutes/reverses the registered relator orbit and hence induces
  affine/linear involutions R on A and sigma on Q for which
  Omega(Ra)=sigma Omega(a).
```

This predicate is deliberately imposed on the complete relator orbit.
It does not identify the five cofaces with independent variables and it
does not silently replace roof $S_3$ by strand $S_3$.

Write

$$
 R(a_0+c)=a_0+\delta+\theta(c),
 \qquad \delta=R(a_0)-a_0.
\tag{2.3}
$$

Involutivity and equivariance give

$$
 \theta^2=1,\qquad \theta\delta=-\delta,
 \qquad L\theta=\sigma L,
 \qquad \beta+L\delta=\sigma\beta.
\tag{2.4}
$$

### Theorem 2.1 (RETURN-MIDPOINT)

The element

$$
 a_+=a_0+\frac12\delta=\frac12(a_0+R(a_0))
\tag{2.5}
$$

is fixed by $R$, and

$$
 \boxed{\Omega(a_+)=\frac12(1+\sigma)\Omega(a_0).}
\tag{2.6}
$$

Consequently the entire $(-1)$-eigenspace component of the joint
hexagon/A.18 residual vanishes at $a_+$.

#### Proof

Using $\theta\delta=-\delta$,

$$
 R(a_+)=a_0+\delta+\tfrac12\theta\delta
       =a_0+\tfrac12\delta=a_+.
$$

Using the last equality of (2.4),

$$
 \Omega(a_+)
 =\beta+\tfrac12L\delta
 =\beta+\tfrac12(\sigma\beta-\beta)
 =\tfrac12(1+\sigma)\beta.
$$

This is (2.6), and applying $(1-\sigma)/2$ gives zero. $\square$

### Corollary 2.2 (the explicit characteristic-three selector)

Over $\mathbf F_3$, $1/2=2$.  Hence the correction is the closed formula

$$
 \boxed{c_{\rm mid}=2\bigl(R(a_0)-a_0\bigr),
 \qquad a_+=a_0+c_{\rm mid}.}
\tag{2.7}
$$

No section $\iota$ with $\mathscr P\iota=1-\theta$, no prior hexagon
solution, and no pentagon-only image-membership test is needed to kill the
odd joint residual.  If the remaining $(+1)$-part is zero directly or is
killed by the already proved v70/v72 induced/identity-coset lane, (2.7)
solves all registered relations at that edge.

This improves v75 Theorem 4.3.  The formula alone does **not** prove that
every actual survivor is odd.  A missing pre-existing
`REV-A18-TYPED` record is handled separately by the cofinal replacement in
Theorem 2.5 below.

### Lemma 2.3 (why literal A.18 needs no second linearization)

Suppose a typed presentation is cut out by a finite registered list of
word relators, that list is closed under an automorphism or
anti-automorphism $R$, and an abelian chief factor is used for first-order
lifting.  Then the joint Fox-linear residual is $R$-equivariant.

#### Proof

Evaluation of a word commutes with an automorphism.  For an
anti-automorphism it commutes after reversing the ordered word; the
registered relator-orbit permutation records precisely this reversal.
The Fox product rule linearizes multiplication, inversion, conjugation,
and the permutation of relators.  Passing to an abelian chief factor makes
all conjugating coarse coefficients linear module actions.  Therefore the
linearized correction map intertwines the induced maps on correction and
residual modules. $\square$

In particular, once the finite diagram record authenticates
`REV-A18-TYPED`, Lemma 2.3 supplies the A.18 comparison structurally.  A
separate replay attempting to guess a matrix for the five-term word is not
part of the proof obligation.

### Proposition 2.4 (the literal A.18 reversal)

Use the v71 order

$$
 b_1=\phi_{234}(f),\quad
 b_2=\phi_{1,23,4}(f),\quad
 b_3=\phi_{123}(f),\quad
 b_4=\phi_{1,2,34}(f),\quad
 b_5=\phi_{12,3,4}(f),
\tag{2.8}
$$

so that the registered word is

$$
 W=b_1b_2b_3b_5^{-1}b_4^{-1}.
\tag{2.9}
$$

If $b_i^R=\phi_i(\mathfrak R_3(f))$ and
$\mathfrak R_4\phi_i=\phi_i\mathfrak R_3$, then

$$
 \boxed{
 \mathfrak R_4(W)
 =(b_4^R)^{-1}(b_5^R)^{-1}b_3^Rb_2^Rb_1^R.}
\tag{2.10}
$$

Equivalently, the literal ordered factor list transforms as

```text
(b1, b2, b3, b5^-1, b4^-1)
  -> ((b4^R)^-1, (b5^R)^-1, b3^R, b2^R, b1^R).
```

#### Proof

An anti-automorphism reverses the order of all five factors and commutes
with inversion.  Coface naturality replaces each image by $b_i^R$, giving
(2.10). $\square$

This is a reversal, not a cyclic rotation and not an identification of
the five coface maps.  Therefore the actual finite record must serialize
the corresponding relator-row permutation together with the two
hexagons, normalization/syzygy rows, quotient descent, and the induced
actions on the chosen correction and residual bases.  The independent
type audit `luna_reply_162_return_a18_type_v1.md` finds those actual
matrices absent.  Thus the structural reversal is paper-closed, while
`REV-A18-TYPED` remains `NOT AUTHENTICATED`, not `FAIL`.

The missing pre-existing record does not force the proof to use a
non-equivariant ladder.  It can be replaced cofinally as follows.

### Theorem 2.5 (RETURN-CLOSED-DIAGRAM-REFINEMENT)

Let $\mathcal G$ be a finite matched arity-$3/4/5$ group diagram as in v71,
and suppose its structural maps $\phi:r\to s$ are natural for involutive
anti-automorphisms $R_r$:

$$
 R_s\phi=\phi R_r.
\tag{2.11}
$$

Assume also that every $R_r$ preserves the admissible ambient/window
structure, marking, unit, and full GT relation system.  Thus it acts on the
same window poset and carries isolated windows to isolated windows.

For a normal subdiagram $\mathcal N=(N_r)$ put

$$
 N_r^R=N_r\cap R_r(N_r).
\tag{2.12}
$$

Then $\mathcal N^R$ is a normal $R$-stable subdiagram and
$\mathcal N^R\le\mathcal N$.  Return-closed normal subdiagrams are
therefore cofinal.  Return-closed **isolated** subdiagrams are cofinal as
well.

#### Proof

An anti-isomorphism sends subgroups to subgroups and normal subgroups to
normal subgroups.  Involutivity gives

$$
 R_r(N_r^R)=R_r(N_r)\cap N_r=N_r^R.
$$

For a structural map, (2.11) gives

$$
 \phi(N_r^R)
 \le \phi(N_r)\cap\phi(R_r(N_r))
 \le N_s\cap R_s(N_s)=N_s^R.
$$

Thus (2.12) is a normal subdiagram and lies below the original one.

For the isolated assertion, start with an arbitrary admissible window
$\mathcal N$.  Primary isolated cofinality first gives an isolated
$\mathcal I\le\mathcal N$.  The ambient-preservation hypothesis makes
$R(\mathcal I)$ an isolated window in the same poset.  Hence

$$
 \mathcal J=\mathcal I\cap R(\mathcal I)
\tag{2.13}
$$

is isolated by the primary isolated-intersection theorem, is $R$-stable,
and lies below $\mathcal N$. $\square$

Include every $R_r$ among the operators of the finite diagram and apply
v71 Theorem 2.1 **inside the category of $R$-stable normal subdiagrams**.
Every chief factor and every induced coface/deletion map is then
$R$-stable by construction.

The relator closure must be made as a **pullback orbit**, not by declaring
an arbitrary reversed word redundant at the same variable.  Let
$F:\mathcal A\to Q_0$ be the complete original relation map on one affine
correction domain and let

$$
 \mathcal S=F^{-1}(0).
$$

The full-relation preservation hypothesis says $R(\mathcal S)=\mathcal S$.
Define the orbit-doubled map

$$
 \boxed{F^{\rm orb}(a)=\bigl(F(a),F(Ra)\bigr)
        \in Q_0\oplus Q_0.}
\tag{2.14}
$$

Then

$$
 (F^{\rm orb})^{-1}(0)=\mathcal S,
 \qquad
 F^{\rm orb}(Ra)=\operatorname{swap}\bigl(F^{\rm orb}(a)\bigr).
\tag{2.15}
$$

Thus the zero locus is unchanged and equivariance is literal, with
$\sigma=\operatorname{swap}$.  Formula (2.10) is the word-level
description of the second component.  Lemma 2.3 supplies its affine Fox
linearization on every abelian factor.

For the present return, (2.11) holds already on the full PaB diagram:
every group homomorphism commutes with inversion, and genuine complex
conjugation is a natural automorphism of the marked braid operad.  On the
five A.18 maps this is also checked directly from their standard-generator
records; products such as $X_{13}X_{23}$ are sent to the inverse product in
the required reversed order.

Consequently the structural part of `REV-A18-TYPED` can be enforced on a
cofinal isolated ladder and is no longer an existential mathematical
premise.  What remains open is the serialized finite basis/action receipt
needed to read the actual $+/-$ sectors and to execute (2.7) mechanically.

## 3. Exact parity on the only fixed $C_9/C_3$ Jordan lengths

V70 proves, for $J=g-1$ on an $\mathbf F_3C_9$-module $V$,

$$
 \ker\bigl(H^2(C_9,V)\to H^2(C_3,V)\bigr)
 =\frac{\ker J\cap J^6V}{J^8V},
\tag{3.1}
$$

and that only Jordan lengths 7 and 8 contribute.  The return reflection
determines their parity without constructing a Jordan basis.

Let

$$
 D_{18}=\langle g,s\mid g^9=s^2=1,\ sgs=g^{-1}\rangle.
\tag{3.2}
$$

Assume a Jordan block $J_\ell$ is $s$-stable and that $s$ acts by
$\varepsilon\in\{1,-1\}$ on its head $J_\ell/JJ_\ell$.

### Proposition 3.1 (JORDAN-RETURN-PARITY)

On the one-dimensional relative line contributed by $J_\ell$,

$$
 \boxed{s=\varepsilon(-1)^{\ell-1}.}
\tag{3.3}
$$

Thus

$$
 \begin{array}{c|c|c}
 \ell&\text{return scalar}&\text{odd exactly when}\cr
 7&\varepsilon&\varepsilon=-1\cr
 8&-\varepsilon&\varepsilon=+1.
 \end{array}
\tag{3.4}
$$

#### Proof

In characteristic three,

$$
 sJs^{-1}=g^{-1}-1=-J+J^2-\cdots+J^8.
\tag{3.5}
$$

Choose a head vector $v$ with $sv\equiv\varepsilon v\pmod{JV}$.
On the bottom vector $J^{\ell-1}v$, every higher term in (3.5), and every
term from $sv-\varepsilon v\in JV$, lands in $J^\ell V=0$.  Therefore

$$
 sJ^{\ell-1}v
 =\varepsilon(-1)^{\ell-1}J^{\ell-1}v.
$$

The bottom line is exactly the line surviving (3.1) for
$\ell=7,8$. $\square$

Hence (2.7) kills every stable $J_7$ sign-head block and every stable
$J_8$ trivial-head block.  Blocks exchanged by the reflection belong to
the moving/induced lane of v70.  The abstract one-dimensional sign model
recorded in T-29 is not, by itself, an authenticated actual chief block;
(3.4) is the finite parity test that must be applied to the actual record.

In particular, the geometric statement "a reflection reverses the
orientation of the pentagon cell" is not by itself a proof that the whole
normalized A.18 obstruction is odd.  The cellular orientation sign is
multiplied by the coefficient-head transport $\varepsilon$ (including the
coarse prefix conjugations).  The even possibilities $J_7$ with trivial
head and $J_8$ with sign head are genuine abstract possibilities.  They
must be killed by the direct/induced lane or excluded by the actual head
record; polygon orientation alone may not be used to delete them.

## 4. A complete simple-cycle solver for the nonabelian core

Put

$$
 S=PSL(2,8),\qquad |S|=504.
\tag{4.1}
$$

Apply v52 leaf peeling to the labelled incidence multigraph of v48.
Consider one connected component of the remaining core which is a simple
alternating cycle.  Thus every retained variable and constraint vertex
has degree two and there are no repeated/parallel occurrences.  Each
constraint contains each of its two core variables exactly once; all
peeled variables have already been absorbed into fixed coefficients.

### Lemma 4.1 (one cycle edge is a permutation)

After orienting the cycle, its $i$-th constraint is uniquely soluble for
the next variable and has the form

$$
 v_{i+1}=F_i(v_i)
 =A_i\,\alpha_i(v_i)^{\epsilon_i}B_i,
\tag{4.2}
$$

where $A_i,B_i\in S$, $\alpha_i\in\operatorname{Aut}(S)$, and
$\epsilon_i\in\{1,-1\}$.  Each $F_i$ is a permutation of the set $S$.

#### Proof

Cut the ordered constraint word at the unique occurrence of $v_{i+1}$.
All other factors contain only the fixed value $v_i$ and fixed
coefficients.  Multiplication, an automorphism, and inversion are
bijective, so isolating $v_{i+1}$ gives (4.2), uniquely. $\square$

Maps of the form (4.2) are closed under composition.  Therefore the
holonomy around the component has the form

$$
 F_C(v)=A\,\alpha(v)^\epsilon B.
\tag{4.3}
$$

### Theorem 4.2 (PSL-CYCLE-FIX)

Restriction to a chosen root variable gives a bijection

$$
 \boxed{\operatorname{Sol}(C)\xrightarrow{\sim}
        \operatorname{Fix}(F_C).}
\tag{4.4}
$$

Every satisfying assignment is recovered by forward propagation around
the cycle and then by v52 reverse leaf substitution.  Consequently a
connected simple-cycle component is decided by at most 504 root tests,
not $504^{u_{\rm core}}$ tests.

#### Proof

Starting from $v_1$, Lemma 4.1 forces successively
$v_2,\ldots,v_n$.  The final constraint is satisfied exactly when the
forced return equals $v_1$, namely $F_C(v_1)=v_1$.  All choices and all
back-substitutions are unique. $\square$

For an orientation-preserving holonomy, $\epsilon=1$, put

$$
 \beta(v)=A\alpha(v)A^{-1},\qquad d=(AB)^{-1}=B^{-1}A^{-1}.
\tag{4.5}
$$

Then the fixed-point equation is the twisted Lang equation

$$
 \boxed{v^{-1}\beta(v)=d.}
\tag{4.6}
$$

This gives two useful closed lanes.

1. If $\beta=\operatorname{Int}(a)$ with
   $\beta(v)=a^{-1}va$, (4.6) is soluble exactly when

   $$
   da^{-1}\text{ is conjugate in }S\text{ to }a^{-1}.
   \tag{4.7}
   $$

   If $v_0$ is one solution, all solutions are
   $\operatorname{Fix}(\beta)v_0=C_S(a)v_0$.

2. If $\beta$ has order three and nontrivial field-automorphism part,
   then

   $$
   \operatorname{Fix}(F_C)\ne\varnothing
   \quad\Longleftrightarrow\quad
   d\,\beta(d)\,\beta^2(d)=1.
   \tag{4.8}
   $$

   When nonempty it has exactly six elements.

For (4.8), necessity follows by telescoping (4.6).  Conversely
$H^1(\langle\beta\rangle,S)=1$: here
$S=PGL(2,8)=PSL(2,8)$, and nonabelian Hilbert 90 for $GL_2$ together with
the vanishing of the Brauer group of a finite field gives the $PGL_2$
statement.  Thus every norm-one cocycle is a Lang coboundary.  The fixed
group is conjugate to $PGL(2,2)=PSL(2,2)\cong S_3$, of order six.

If $\epsilon=-1$, or if the automorphism in (4.6) is outside these two
closed lanes, Theorem 4.2 still gives the exact 504-value decision.

For several disjoint simple-cycle components, take the product of their
fixed-point sets.  A frozen total order makes "choose the least fixed root
in every nonempty component" a deterministic selector.

## 5. The split-onto bit belongs to the same solve

At a split chief edge, v27 reduces surjectivity to

$$
 T|_V\ne1.
\tag{5.1}
$$

Fix a finite detector roster $s_1,\ldots,s_r$ for $V$ and let
$\Delta_j(v)$ be the value of the induced map on $s_j$ after the cycle
assignment and all peeled variables have been reconstructed from the root
$v$.

### Theorem 5.1 (CYCLE-ONTO-FILTER)

For a connected functional cycle, the exact accepted root set is

$$
 \boxed{
 \operatorname{Fix}^{\rm onto}(F_C)
 =\{v\in\operatorname{Fix}(F_C):
       \Delta_j(v)\ne1\text{ for some }j\}.}
\tag{5.2}
$$

It is enough to replay the onto detector on at most 504 roots, or on six
roots in the order-three Lang lane.  The least accepted root is a
deterministic relation-plus-onto selector.

#### Proof

Theorem 4.2 is a bijection between roots and complete relation
assignments.  Condition (5.1) says exactly that at least one member of a
generating detector roster has nonidentity image.  Intersecting the two
conditions gives (5.2). $\square$

For components $C_1,\ldots,C_h$, the complete relation-root set is

$$
 \mathcal F=\prod_{i=1}^h\operatorname{Fix}(F_{C_i}),
\tag{5.3}
$$

and the exact accepted set is

$$
 \mathcal F^{\rm onto}
 =\{\mathbf v\in\mathcal F:
       \Delta_j(\mathbf v)\ne1\text{ for some }j\}.
\tag{5.4}
$$

No independence of the detector across components is assumed.  If the
detector is componentwise, one accepted component and nonempty relation
sets on the others suffice; otherwise (5.4), not separate component
tests, is the required finite replay.

There is an analogous no-search statement in the torus-linear lane of
v57/v59.  If the relation solutions are

$$
 e_0+\ker M
\tag{5.5}
$$

in a finite abelian module and an onto detector is affine,
$D(e)=d_0+L(e)$, then the detector vanishes on the whole relation fibre
exactly when

$$
 D(e_0)=0\quad\text{and}\quad L(\ker M)=0.
\tag{5.6}
$$

Thus one Smith/RREF kernel basis and the detector rows decide the split
side gate.  This is a decision on the typed torus lane only, not a claim
that failure there empties the complete fibre.

### 5.2 Serialized boundary

The independent asset audit
`luna_reply_162_psl_cycle_roster_v1.md` finds no serialized actual isolated
B4 $PSL(2,8)$ occurrence roster, peeled core, split/nonsplit certificate,
or onto detector table.  Therefore the actual counts of empty, forest,
simple-cycle, and higher-core components are all `UNKNOWN`, not zero.

The first missing datum is one object, not three unrelated searches:

```text
ACTUAL_ISOLATED_B4_PSL_STRIP_OCCURRENCE_ROSTER_V1
```

It must bind one preregistered isolated edge above R07, the factor
coordinates $V\cong S^u$ and $N\cong S^t$, every ordered
theta/tau/A.18 occurrence (including parallel occurrences), its
source/target index, sign, inner conjugator, field exponent, and the fixed
defect.  Canonical v52 peeling, cycle holonomy, the 504-root replay, and
the global split detector table are deterministic derivatives of that
single roster.

For the detector, the fixed PSL generating pair must be the pair pinned in
`certificates/S4.v2.json`, which generates the 504-element group.  The
lexicographic pair in the independent $P\Gamma L$ window generates the
1512-element semilinear group and is not a typed substitute.

## 6. Updated local-to-witness criterion

The following is the exact strengthened version of the remaining positive
route for the named R07 branch.

### Theorem 6.1 (R07-RETURN-CYCLE-WITNESS-CRITERION)

Assume that along a cofinal diagram-chief ladder above the exact K2 point
R07:

1. the ladder is replaced by the return-closed diagram refinement of
   Theorem 2.5; every abelian edge outside the active characteristic-three lane is
   solved by the already proved pronilpotent/direct/induced selectors, and
   at every active characteristic-three edge,
   the actual fixed $J_7/J_8$ heads pass the parity
   test (3.4), and every remaining even residual is killed by a previously
   proved direct or induced/identity-coset lane;
2. every nonabelian incidence core left by v52 is empty, forest-soluble,
   or a disjoint union of simple cycles with nonempty fixed-point sets;
3. at every split edge the corresponding affine accepted set, connected
   cycle set (5.2), or multi-component set (5.4) is nonempty.

Then R07 has a compatible cofinal lift.  Its roof row is 36, hence by
(1.6) it is an Ihara non-surjectivity witness.

#### Proof

At an abelian edge, Theorem 2.1 kills the whole odd joint residual, while
the hypothesis kills the even complement.  At a nonabelian edge, v52 and
Theorem 4.2 give a complete assignment.  Theorem 5.1, (5.4), or (5.6)
supplies the only split side gate; nonsplit onto is automatic by v27.
Induction lifts the pointed element through every edge and produces compatible points on
the nested cofinal ladder.  Their inverse-limit point has exact K2
coordinate R07 (equivalently apply the compatible-product/compactness
theorems v64/v73).  Finally use (1.6). $\square$

The hypotheses have not all been authenticated on the actual cofinal
ladder, so the final sentence is a criterion, not a witness declaration.

## 7. Fixed boundary and non-repetition rule

The new ledger is:

```text
ROW36_ACTUALLY_NONARITHMETIC:                 PAPER_PASS_RELATIVE (v76)
ROOF_COMPLEX_CONJUGATION_RETURN:              COMPLETE_PAPER
K2_R07_RETURN_REFLECTION:                     COMPLETE_PAPER
ODD_JOINT_HEXAGON_A18_MIDPOINT_SELECTOR:       COMPLETE_PAPER
PENTAGON_ONLY_PREIMAGE_IOTA_NEEDED_ODD_LANE:  NO
J7_J8_RETURN_PARITY_FORMULA:                  COMPLETE_PAPER
PREEXISTING_ACTUAL_REV_A18_ACTION_RECEIPTS:     OPEN_EXECUTION_DATUM
RETURN_CLOSED_COFINAL_DIAGRAM_REFINEMENT:      COMPLETE_PAPER_UNDER_MARKED_WINDOW_PRESERVATION
ALL_ACTUAL_J7_J8_HEAD_SIGNS:                   OPEN
PSL_SIMPLE_CYCLE_CORE_SOLVER:                  COMPLETE_PAPER
SPLIT_ONTO_INTEGRATED_WITH_CYCLE_SOLVE:        COMPLETE_PAPER
ACTUAL_ALL_EDGE_CORE_TOPOLOGY_AND_LABELS:      OPEN
ACTUAL_ALL_EDGE_ONTO_DETECTOR_RESULTS:          OPEN
ACTUAL_PSL_CORE_CLASS_COUNTS:                   UNKNOWN_NOT_ZERO
FIRST_PSL_MACHINE_DATUM:                        ACTUAL_ISOLATED_B4_PSL_STRIP_OCCURRENCE_ROSTER_V1
ORIGINAL_COFINAL_EXPLICIT_R07_LIFT:             NOT_YET_CONSTRUCTED
IHARA_COUNTEREXAMPLE_WITNESS:                   NOT_DECLARED
```

The next actual data request is therefore exactly three records per active
edge:

1. the return action on the registered correction/residual bases and the
   $J_7/J_8$ head signs;
2. the peeled labelled core, or its cycle holonomies
   $(A,\alpha,\epsilon,B)$; and
3. the split detector values on the finite accepted-root set.

The programme must not restart from a search for an abstract dihedral
theorem, a pentagon-only section, leaf elimination, torus holonomy, or the
arithmetic identity of row 36.  Those pieces are now fixed.  A failure of
one of the three records above is a finite first-death certificate; their
uniform success supplies the explicit selector required by Theorem 6.1.

## 8. Load-bearing sources

1. `sol/proof_r07_arithmetic_named_rows_v76.md`: actual nonarithmetic
   status of rows 9 and 36, accepted-package-relative.
2. `search/certs/d972_b4_word_key_artifact_v1_20260816.json`: exact rows
   9, 36, and 891.
3. `scratchpad/d972_idx3_arith_datum_independent_v1.md` §2.3 and §6.2:
   the affine dihedral group law and exact complex-conjugation marking.
4. `sol/proof_r07_pointed_sylow3_cofinal_lift_v60.md` Proposition 1.2:
   unique $P_0$ and the exact pointed K2 element R07.
5. `sol/proof_r07_arithmetic_double_orbit_dihedral_absorber_v75.md` §4:
   the earlier conditional sign absorber superseded on the odd lane by
   Theorem 2.1 here.
6. `sol/proof_r07_induced_block_dovetail_selector_v70.md` §4: the exact
   $C_9/C_3$ relative kernel and $J_7/J_8$ support.
7. `sol/proof_r07_psl_strip_normal_form_v48.md` and
   `sol/proof_r07_psl_strip_leaf_elimination_v52.md`: common-word strip
   normal form and exact leaf peeling.
8. v27: the split onto criterion $T|_V\ne1$.
9. `sol/luna_reply_162_return_a18_type_v1.md`: independent audit of the
   literal reversal and the still-missing actual quotient/action record.
10. `sol/luna_reply_162_return_closed_refinement_audit_v1.md`: adversarial
    correction of same-variable redundancy to the pullback-orbit formula
    (2.14), and the two-step isolated cofinality audit.
11. `sol/luna_reply_162_psl_cycle_roster_v1.md`: nonduplicating asset
    audit and the minimal occurrence/peel/holonomy/onto schema.

No GAP, GHA, finite census, git, or Lean run was used for this note.

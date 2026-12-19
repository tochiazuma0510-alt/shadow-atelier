# R07 stagewise-one-outside compactness theorem v73

Author: Sol / 2026-08-25

Status: consolidation/corollary note; the compactness core is not new;
`verified=false`, `cross_checked=false`.

The compactness theorem in Sections 2--3 was already recorded in
`sol/luna_reply_157co_axis_chief_selector.md` Section 6 and in the
v62/v64/v66 line.  It must not be counted as a new result of this note.
This version only consolidates that theorem with the v67 two-candidate
arithmetic audit and the v72 normalized local correction formula.

The useful simplification, recalled by the researcher, is the following.  To prove
the existence of an Ihara witness, one need not choose the same outside roof
row at every finite stage and need not construct a correction which is known
in advance to stay in one locally recognizable safe class forever.

It is enough to prove that every finite isolated refinement has **some**
fully typed shadow outside the arithmetic roof image.  Finite-intersection
compactness then selects a compatible outside branch.  Under the additional
index-three hypothesis, one outside point at a stage makes the whole roof
image surjective, so the compact branch may be required to reduce to a fixed
row such as row 9 or row 36.

The theorem is existential.  It does not by itself print a closed-form
profinite word, and it does not manufacture the required finite outside
points.

## 1. Directed finite-shadow system

Fix an isolated roof $M$ and put

$$
X=ML(M).
\tag{1.1}
$$

Let $\mathcal I$ be a cofinal directed family of isolated subobjects
$K\le M$, closed under finite intersections.  For $K\le H\le M$, write

$$
r_{K,H}:ML(K)\longrightarrow ML(H)
\tag{1.2}
$$

for the canonical reduction.  These are homomorphisms and satisfy

$$
r_{H,M}r_{K,H}=r_{K,M}.
\tag{1.3}
$$

Let

$$
A=\operatorname{Im}
\bigl(G_{\mathbf Q}\longrightarrow X\bigr)
\tag{1.4}
$$

be the actual arithmetic roof image.  Define the finite outside fibre

$$
\Omega_K
=\{z\in ML(K):r_{K,M}(z)\in X\setminus A\}.
\tag{1.5}
$$

Membership in $ML(K)$ in (1.5) means that all relations, cofaces,
representative-independence conditions, marking, charming/heart, and onto
gates of that finite original shadow have passed.  A B3-only pair, a norm
zero, or a partial pentagon solution is not an element of $\Omega_K$.

## 2. One arbitrary outside point at every stage is enough

### Theorem 2.1 (STAGEWISE-OUTSIDE-COMPACTNESS)

Assume

$$
\boxed{\Omega_K\ne\varnothing\quad(K\in\mathcal I).}
\tag{2.1}
$$

Then there is a compatible family

$$
(z_K)_{K\in\mathcal I}
\in\varprojlim_{K\in\mathcal I}ML(K)
\tag{2.2}
$$

whose common roof value lies in $X\setminus A$.  Consequently, under the
standard inverse-limit identification for original GT-shadows, there is an
element of $\widehat{GT}$ with nonarithmetic roof reduction.

The outside element initially supplied at one $K$ need not have the same
roof row as the one supplied at another $H$.

#### Proof

For $K\le H$, equation (1.3) shows that reduction sends $\Omega_K$ into
$\Omega_H$: its roof value is unchanged.  Consider the compact product

$$
\prod_{K\in\mathcal I}\Omega_K
\tag{2.3}
$$

of finite discrete spaces.  Compatibility under every map (1.2) is a
closed condition.

Any finite list of these compatibility conditions involves finitely many
indices $K_1,\ldots,K_r$.  Their intersection

$$
J=K_1\cap\cdots\cap K_r
\tag{2.4}
$$

is again isolated and belongs, after passing to a cofinal refinement, to
$\mathcal I$.  By (2.1), choose $z_J\in\Omega_J$.  Its reductions supply a
simultaneous compatible solution for all the listed conditions.  Thus the
closed compatibility conditions have the finite-intersection property.
Compactness gives a point of their total intersection, which is (2.2).
Every component has the same roof value by (1.3), and that value is outside
$A$ by (1.5). $\square$

For a nested cofinal chain $K_1\ge K_2\ge\cdots$, the same proof is simply
Koenig's lemma applied to the finite tree with level $n$ equal to
$\Omega_{K_n}$.  Nonemptiness at every level is enough; transition
surjectivity is not required.

### Corollary 2.2

For the existence of **some** Ihara witness, the former future-safe-class
condition

$$
c_n\in E_n\Longrightarrow c_{n+1}\in E_{n+1}
\tag{2.5}
$$

may be replaced by the stagewise statement (2.1).  What remains universal
is the quantifier over every isolated stage or every member of a genuinely
cofinal nested chain.

This does not make the local problem vacuous: each nonemptiness assertion in
(2.1) must concern the complete finite typed fibre.

## 3. Index three fixes the desired roof row

Arithmetic compatibility supplies

$$
A\le I_K:=\operatorname{im}(r_{K,M})\le X
\tag{3.1}
$$

for every isolated $K$: an arithmetic Galois element can be evaluated at
every refinement and then reduced to $M$.

### Lemma 3.1 (ONE-OUTSIDE-FULLNESS)

Assume

$$
[X:A]=3.
\tag{3.2}
$$

If $\Omega_K\ne\varnothing$, then

$$
\boxed{I_K=X.}
\tag{3.3}
$$

#### Proof

Choose $z\in\Omega_K$.  Its roof value belongs to $I_K\setminus A$, so
$I_K\ne A$.  From (3.1),

$$
[X:A]=[X:I_K][I_K:A]=3.
\tag{3.4}
$$

Primality leaves only $I_K=A$ or $I_K=X$.  The first was excluded.
$\square$

### Theorem 3.2 (FIXED-ROW-COMPACTNESS)

Assume (2.1), (3.1), and (3.2).  Then for every fixed $x\in X$ the fibres

$$
F_K(x)=\{z\in ML(K):r_{K,M}(z)=x\}
\tag{3.5}
$$

are nonempty at every $K$, and

$$
\boxed{\varprojlim_KF_K(x)\ne\varnothing.}
\tag{3.6}
$$

In particular one may choose $x$ to be the pinned R07 row, row 9, or row
36, rather than accepting the roof row selected abstractly by Theorem 2.1.

#### Proof

Lemma 3.1 gives $I_K=X$, hence (3.5) is nonempty.  Apply the finite-
intersection proof of Theorem 2.1 to the fixed fibres $F_K(x)$. $\square$

Thus one arbitrary outside finite shadow at each stage proves much more
than survival of that particular point: it proves every roof row has a
compatible original lift.

## 4. The two-candidate arithmetic audit

The finite census of v67 leaves two order-$324$ candidates

$$
A_9,A_{12}\le X,
\qquad
|A_9\cap A_{12}|=108.
\tag{4.1}
$$

Put the orientation-independent common outside pool

$$
O=X\setminus(A_9\cup A_{12}),
\qquad |O|=432.
\tag{4.2}
$$

Rows 9 and 36 belong to $O$.  Let

$$
(H_{\rm pair})\qquad A\in\{A_9,A_{12}\}
\tag{4.3}
$$

be the still-missing arithmetic typing premise.

### Corollary 4.1 (ORIENTATION-FREE-STAGEWISE-CRITERION)

Assume $(H_{\rm pair})$.  If every $K\in\mathcal I$ has one fully typed
$z_K\in ML(K)$ with

$$
r_{K,M}(z_K)\in O,
\tag{4.4}
$$

then an Ihara witness exists.  Under $[X:A]=3$, every $x\in X$, in
particular row 9 and row 36, has an original profinite lift.

No choice between $A_9$ and $A_{12}$ is needed for this conclusion.

#### Proof

Equation (4.3) makes every point of $O$ lie outside the actual $A$.
Apply Theorems 2.1 and 3.2. $\square$

Selecting the complete explicit roster of the nonarithmetic $648$ still
requires choosing between $A_9$ and $A_{12}$.  Producing one robust witness
does not: the common $432$-point pool already suffices once (4.3) is proved.

## 5. Effect on the explicit correction programme

V72 gives, at a supplied abelian diagram-chief stage, the explicit relation
correction

$$
c=c_0-S\bigl(\beta+D_{A.18}(c_0)\bigr)
\tag{5.1}
$$

whenever the normalized Brunnian obstruction class vanishes.  V48--v52 give
the corresponding exact finite solve for nonabelian $PSL(2,8)$ strips.

For the stagewise criterion one may use these solvers with a larger freedom:

1. at stage $K$, enumerate or construct any complete typed candidate whose
   roof reduction lies in $O$;
2. do not require it to reduce to the candidate chosen at a different stage;
3. prove nonemptiness for every isolated $K$ (or a cofinal nested family);
4. invoke Corollary 4.1.

Therefore the positive witness route no longer needs a locally recognizable
class preserved by one backtracking-free correction formula.  The hard local
assertion is now

$$
\boxed{
ML(K)\cap r_{K,M}^{-1}(O)\ne\varnothing
\quad\text{for every cofinal isolated }K.}
\tag{5.2}
$$

This is weaker than constructing one explicit compatible correction sequence.
It is still stronger than passing finitely many named windows or one noncofinal
power ladder.

## 6. Explicitness boundary

Theorems 2.1 and 3.2 prove existence by compactness.  They do not output one
closed-form profinite word.  If a nested cofinal sequence and complete finite
fibres are serialized, an increasingly long compatible branch can be extracted
by finite-tree pruning/dovetailing.  A closed formula for that branch remains a
stronger constructive result.

For the Ihara non-surjectivity theorem, existential compactness is sufficient.
For the researcher's additional goal of learning from one coherent explicit
lift, v72's correction formula remains valuable and should be continued in
parallel.

The current unresolved inputs are:

1. arithmetic typing $(H_{\rm pair})$;
2. the universal local nonemptiness statement (5.2), including the actual
   fixed normalized Brunnian part and nonabelian coupled factors;
3. complete finite side-gate typing at every stage.

No witness, fake certificate, GHA result, or numerical census is declared by
this paper proof alone.

## 7. Provenance and exact delta

The stagewise-one-outside, index-three fullness, finite-intersection, and
compactness argument is prior work, with the most explicit existing statement
in `sol/luna_reply_157co_axis_chief_selector.md` Section 6.  The only delta in
this note is:

1. after v67, the orientation-independent pool
   $O=X\setminus(A_9\cup A_{12})$ is the correct robust stagewise target under
   $(H_{\rm pair})$;
2. v72 supplies the explicit normalized Brunnian correction formula which may
   be used to produce a point of that pool at an actual abelian stage;
3. consequently the remaining positive task is local nonemptiness (5.2), not
   reproving compactness or a future-safe selector.

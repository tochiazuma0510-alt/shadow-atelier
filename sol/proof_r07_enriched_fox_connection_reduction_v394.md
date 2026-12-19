# R07 enriched Fox connection reduction v394

> **REJECTED / DO NOT CITE.**  The exact formulas in Sections 1--2 and
> Lemma 3.1 survived audit.  Theorem 3.2 omitted occurrence-wise
> semilinearity, and Corollary 4.1 incorrectly inferred the reversed
> connection factor \((a-1)\delta(p)\) from v392's
> \((p-1)\delta(a)\)-type source.  V395 retains literal instruction paths
> and replaces this invalid factor exchange by an exact relative-layer
> lifting criterion.

Author: Sol / 2026-08-30

Status: corrected successor to the rejected v393.  The exact crossed-Fox
commutator formula and its all-depth recurrence are proved.  The reduction of
its same-depth connection term is made only after retaining the full enriched
relative actor, authenticated actor paths, the full-actor orbit of the
correction conormal, and the literal occurrence transports.  A finite endpoint
kernel basis is explicitly not substituted for those data.  The note also
types the homotopy which would absorb the resulting closed connection module
and gives an exact finite-prefix compactness criterion.  It does not construct
that homotopy, authenticate the v392 aggregation gate, or declare a compatible
lift, fake certificate, or Ihara witness.  `verified=false`.

## 1. Exact crossed-Fox connection

Let (k=\mathbf F_3), let \(\Gamma\) be a finite group or a profinite group,
let \(\Xi=k[\Gamma]\) or \(k[[\Gamma]]\), and let \(M\) be a complete filtered
left \(\Xi\)-module.  Let

\[
 \delta:\Gamma\longrightarrow M,
 \qquad \delta(ab)=\delta(a)+a\delta(b)
\tag{1.1}
\]

be a continuous crossed Fox path.  For \(p,u\in\Gamma\), put
\(\partial_p(u)=[p,u]=pup^{-1}u^{-1}\).

### Theorem 1.1 (EXACT COMMUTATOR FOX CONNECTION)

For every \(p,u\),

\[
 \boxed{
 \delta([p,u])=(p-1)\delta(u)+\mathcal C(p,u),}
\tag{1.2}
\]

where

\[
 \boxed{
 \mathcal C(p,u)
 =(1-pup^{-1})\delta(p)+(1-[p,u])\delta(u).}
\tag{1.3}
\]

#### Proof

The inverse rule following from (1.1) is
\(\delta(a^{-1})=-a^{-1}\delta(a)\).  Therefore

\[
 \begin{aligned}
 \delta(pup^{-1}u^{-1})
 &=\delta(p)+p\delta(u)-pup^{-1}\delta(p)-[p,u]\delta(u)\\
 &=(1-pup^{-1})\delta(p)+(p-[p,u])\delta(u).
 \end{aligned}
\tag{1.4}
\]

Subtracting \((p-1)\delta(u)\) gives (1.3). \(\square\)

The value identity
\([\partial_p(u)]=(p-1)[u]\) from v369 does not contain the first
summand of (1.3).  Thus endpoint values alone cannot determine the retained
Fox path.

## 2. Same-depth term and the iterated formula

Let \(J\) be the registered relative augmentation ideal.  Suppose

\[
 p-1\in J,\qquad u-1\in J^r,\qquad [p,u]-1\in J^{r+1},
 \qquad \delta(u)\in J^{r-1}M.
\tag{2.1}
\]

### Corollary 2.1 (THE UNIQUE SAME-DEPTH CONNECTION SYMBOL)

Modulo \(J^{r+1}M\),

\[
 \boxed{
 \delta([p,u])\equiv
 (p-1)\delta(u)-p(u-1)p^{-1}\delta(p).}
\tag{2.2}
\]

In degree \(r\), conjugation by \(p\in1+J\) is trivial, and hence

\[
 \boxed{[\mathcal C(p,u)]_r=-[(u-1)\delta(p)]_r.}
\tag{2.3}
\]

#### Proof

The second term of (1.3) has coefficient in \(J^{r+1}\).  The first is
\(-p(u-1)p^{-1}\delta(p)\).  Finally
\(p(u-1)p^{-1}-(u-1)\in J^{r+1}\), which proves (2.2)--(2.3).
\(\square\)

Let \(u_0\) be a correction seed, choose actor elements
\(p_1,\ldots,p_d\), and recursively put

\[
 u_j=[p_j,u_{j-1}],\qquad q_j=p_j-1.
\tag{2.4}
\]

Assume \(u_j-1\in J^{j+1}\) and \(\delta(u_j)\in J^jM\).

### Theorem 2.2 (ALL-DEPTH CONNECTION RECURRENCE)

In \(J^dM/J^{d+1}M\),

\[
 \boxed{
 \begin{aligned}
 \delta(u_d)\equiv{}&q_dq_{d-1}\cdots q_1\delta(u_0)\\
 &-\sum_{r=1}^d q_d\cdots q_{r+1}
 p_r(u_{r-1}-1)p_r^{-1}\delta(p_r).
 \end{aligned}}
\tag{2.5}
\]

The empty product in the \(r=d\) term is one.

#### Proof

At the \(r\)-th step, Corollary 2.1 gives

\[
 \delta(u_r)\equiv q_r\delta(u_{r-1})
 -p_r(u_{r-1}-1)p_r^{-1}\delta(p_r)
 \pmod {J^{r+1}M}.
\tag{2.6}
\]

Recursive substitution gives (2.5).  An error in \(J^{r+1}M\) is
multiplied by the remaining \(d-r\) elements of \(J\), and therefore lands
in \(J^{d+1}M\). \(\square\)

The first line of (2.5) is the value-module monomial used in v369.  The
second line is the entire same-depth path correction; it must not be
discarded as a higher-order Newton remainder.

## 3. The enriched actor-path roster

Retain the full registered relative actor

\[
 1\longrightarrow \widehat P\longrightarrow\widehat\Gamma
 \longrightarrow\overline\Gamma\longrightarrow1,
 \qquad \widehat\Xi=k[[\widehat\Gamma]].
\tag{3.1}
\]

This is the joint path-bearing actor of v369 and v392, not the endpoint
elementary-abelian kernel at one edge.  Suppose that \(\widehat P\) has
authenticated profinite source lifts

\[
 p_1^*,\ldots,p_s^*
\tag{3.2}
\]

which topologically generate \(\widehat P\), and that the paths
\(\delta(p_j^*)\) are evaluated by the same owner as the eleven literal
occurrences.

### Lemma 3.1 (ACTOR PATHS FROM TOPOLOGICAL GENERATORS)

Every \(\delta(p)\), \(p\in\widehat P\), lies in

\[
 \boxed{
 \overline{\sum_{j=1}^s\widehat\Xi\,\delta(p_j^*)}.}
\tag{3.3}
\]

At a finite coordinate the closure is unnecessary and (3.3) is a finite
group-algebra span.

#### Proof

For a finite word \(p=x_1\cdots x_m\) in
\((p_j^*)^{\pm1}\), repeated use of (1.1) gives

\[
 \delta(p)=\sum_{a=1}^m x_1\cdots x_{a-1}\delta(x_a),
 \qquad
 \delta((p_j^*)^{-1})=-(p_j^*)^{-1}\delta(p_j^*).
\tag{3.4}
\]

Thus its path belongs to the displayed span.  Finite words are dense in
\(\widehat P\); continuity of \(\delta\) and completeness give (3.3).
\(\square\)

The second required datum is independent of Lemma 3.1.  Let
\(\mathcal N_Q\) denote the associated-graded correction conormal actually
used by the registered lane.  Fix word-bearing seed corrections
\(a_1,\ldots,a_t\).  The needed **free-seed/full-orbit ABI** is

\[
 \boxed{
 \mathcal N_Q=
 \overline{
 \operatorname {gr}(\widehat\Xi)\cdot
 \{[{}^g a_b-1]:g\in\widehat\Gamma, 1\leq b\leq t\}}.}
\tag{3.5}
\]

Equation (3.5) is a hypothesis about the actual correction conormal and its
path-bearing full-actor action.  It does not follow from primitive generation
of the coefficient ideal in v388, and it is not implied by a basis of
\(\ker(\Gamma_i\to\overline\Gamma_i)\).

For every literal occurrence transport \(T_o\) from v392, define the closed
enriched connection module

\[
 \boxed{
 \mathcal C_{\rm conn}:=
 \overline{\operatorname {gr}(\widehat\Xi)\cdot
 \left\{
 T_o\bigl([({}^g a_b-1)\delta(p_j^*)]\bigr):
 \begin{matrix}1\leq o\leq11,\ g\in\widehat\Gamma,\\
 1\leq b\leq t,\ 1\leq j\leq s
 \end{matrix}
 \right\}}.}
\tag{3.6}
\]

The transports in (3.6) include their actual prefixes, inverse convention,
sign and path owner.  They are not endpoint substitutions.

### Theorem 3.2 (CONDITIONAL ENRICHED CONNECTION REDUCTION)

Assume (3.2), (3.5), and the literal occurrence ABI in (3.6).  Then every
same-depth connection summand in (2.5), after every one of the eleven actual
occurrence transports, belongs to \(\mathcal C_{\rm conn}\).

#### Proof

Lemma 3.1 expands each \(\delta(p_r)\), in the completed sense, through the
paths \(\delta(p_j^*)\).  Equation (3.5) expands the leading class of
\(u_{r-1}-1\) through full-actor conjugates of the named correction seeds.
When a group coefficient \(h\) occurs between those two factors, the exact
identity

\[
 (v-1)h=h(h^{-1}vh-1)
\tag{3.7}
\]

moves it to the left and changes only the full-actor conjugate of the seed.
Linear extension handles group-algebra coefficients, and continuity handles
their completed limits.  The remaining left factors
\(q_d\cdots q_{r+1}\) are coefficients in
\(\operatorname {gr}(\widehat\Xi)\).  Finally apply the literal transports
already included in (3.6). \(\square\)

At a finite coordinate \(i\), the full actor is finite, so (3.6) is a
finite-dimensional orbit calculation.  The theorem gives finitely many
seed-pair **orbit types** \((a_b,p_j^*)\); it does not claim that one endpoint
kernel basis supplies all actor paths, nor that the inverse-limit orbit is a
finite list of columns.

## 4. Relation with the v392 actual square

On the fine tagged presentation, (2.5) says that the literal derivative of
a v369 commutator materialization is

\[
 \boxed{
 B_{\rm tagged}^{\rm actual}
 =B_{\rm value}+K_{\rm conn}}
\tag{4.1}
\]

on each displayed monomial, where \(K_{\rm conn}\) is the sum in the second
line of (2.5), with the eleven transports retained.  Formula (4.1) is an
identity on the fine word-bearing presentation.  It does **not** by itself
descend through relations in the full source.

The descent is exactly the v392 gate:

1. the full aggregation kills the kernel of the fine-to-full presentation;
2. the induced map is full-actor linear (v392 (2.4)--(2.5)); and
3. materialization and aggregation have the same path owner (v392 (3.1)).

### Corollary 4.1 (NO SECOND CONNECTION OPERATOR AFTER DESCENT)

If those three clauses hold, the descended operator
\(B_C=D_{\rm act}\tau\) already contains \(K_{\rm conn}\).  The connection
columns are restrictions of this actual operator, as in v392 (4.4)--(4.5);
they must not be appended a second time and need no independently owned
\(\Sigma\)-matrix.

#### Proof

Theorem 2.2 computes the derivative before aggregation.  V392 Theorems
1.2 and 2.1 identify its aggregated descent with \(B_C\), and v392
Corollary 4.1 identifies every relative-ideal divisor column with the
restriction of the same map.  Hence both the value and connection summands
in (4.1) already have that single owner. \(\square\)

This removes a duplicate search, but it does not prove that \(B_C\) is onto
the actual defect or that it has a legal compatible right lift.  Those are
the A0/A4/A9 gates.

## 5. Correctly typed connection homotopy

Let

\[
 \mathcal D=\operatorname {gr}_J(D_{\rm legal}),
 \qquad
 \mathcal L=\operatorname {gr}_J(L_{\rm amb})
\tag{5.1}
\]

be respectively the full legal correction source and the actual residual
target.  Let

\[
 \overline B:\mathcal D\longrightarrow\mathcal L,
 \qquad
 \overline E:\mathcal D\longrightarrow\mathcal S
\tag{5.2}
\]

be the associated-graded actual leading residual operator and the
associated-graded side/boundary operator.  Here \(\overline B\) is the
linear leading operator furnished by the v392 descent; it is not the
nonlinear physical pentagon map.

### Definition 5.1

A full connection homotopy is a continuous degree-preserving
\(\operatorname {gr}(\widehat\Xi)\)-linear map

\[
 h_{\rm conn}:\mathcal C_{\rm conn}\longrightarrow\mathcal D
\tag{5.3}
\]

compatible with every registered reduction and satisfying

\[
 \boxed{
 \overline E h_{\rm conn}=0,
 \qquad
 \overline B h_{\rm conn}=\operatorname{id}_{\mathcal C_{\rm conn}}.}
\tag{5.4}
\]

Thus \(-h_{\rm conn}(\beta)\) cancels a connection residual \(\beta\) at
its current graded depth.  A \(k\)-linear assignment on the primitive
columns alone is insufficient: it may fail their full-actor relations and
therefore fail to define (5.3).

For one actual class it is enough to replace \(\mathcal C_{\rm conn}\) by
the closed full-actor submodule generated by that class, but (5.3)--(5.4)
remain the required types on that entire submodule.

### Theorem 5.2 (FINITE-PREFIX COMPACTNESS CRITERION)

At registered prefix \(0,\ldots,n\), let \(X_n\) be the set of all tuples
\((h_0,\ldots,h_n)\) satisfying the finite reductions of (5.3)--(5.4), all
full-actor intertwining equations, and all transition equations.  Once the
A4 matrices and word owners are fixed, \(X_n\) is a finite set cut out by a
finite linear system over \(\mathbf F_3\).  There exists a compatible
inverse-limit homotopy (5.3) if and only if

\[
 \boxed{X_n\ne\varnothing\quad\text{for every }n.}
\tag{5.5}
\]

#### Proof

A compatible homotopy reduces to a member of every \(X_n\), proving
necessity.  Conversely, restriction gives a finitely branching tree whose
level \(n\) is \(X_n\).  If (5.5) holds, the tree has nodes at arbitrary
depth; Koenig's lemma gives an infinite compatible branch.  The resulting
coordinate maps define a continuous degree-preserving inverse-limit map,
and all equations in (5.4) hold coordinatewise. \(\square\)

For a single compatible defect \(\beta=(\beta_n)\), the weaker class-specific
criterion replaces \(X_n\) by the finite set of compatible correction
prefixes

\[
 (c_0,\ldots,c_n),\qquad
 \overline E_i c_i=0,quad
 \overline B_i c_i=\beta_i,quad
 c_{i+1}\mapsto c_i.
\tag{5.6}
\]

Nonemptiness of (5.6) for every \(n\) likewise gives one compatible
\(c_\infty\).  This compactness criterion is exact, but it is not yet the
requested closed-form selector: extendibility at every prefix still has to
be proved from the actual matrices or from additional structure.

## 6. Exact frontier

Theorems 1.1, 2.2, 3.2 and 5.2 isolate the additional data which a genuine
infinite relative-dihedral theorem must carry.  They do not replace the
remaining physical hypotheses:

```text
EXACT CROSSED-FOX COMMUTATOR IDENTITY:              PAPER PROOF
ALL-DEPTH SAME-LAYER CONNECTION FORMULA:            PAPER PROOF
FULL-ACTOR PATH REDUCTION:                          PAPER / (3.2),(3.5) CONDITIONAL
ENDPOINT K-BASIS AS ALL-PATH ROSTER:                REJECTED
TAGGED-TO-FULL AGGREGATION AND SAME OWNER:          OPEN v392 GATE
ACTUAL CONNECTION OPERATOR OWNED BY B_C:            PAPER / v392 CONDITIONAL
TYPED FULL CONNECTION HOMOTOPY:                     OPEN; EXACT ABI (5.3)-(5.4)
FINITE-PREFIX <-> INVERSE-LIMIT HOMOTOPY:           PAPER PROOF
STRICT/BASED LEADING RIGHT LIFT:                    OPEN v369 GATE
FULL ONE-DEPTH AFFINE AND NONLINEAR ESTIMATE:       OPEN v369 GATE
INITIAL ACTUAL PATH-BEARING CLASS:                  OPEN (A0 RUNNING)
POSITIVE A4 WORD/ACTOR/LEGAL-CLOSURE MATRICES:      UNKNOWN_RESOURCE
REGISTERED RELATIVE PRO-3 LIFT (A9):                CONDITIONAL / 0 OF 3 ACTUAL
FAKE / IHARA WITNESS:                               NOT CONSTRUCTED
```

`R07_ENRICHED_FOX_CONNECTION_REDUCTION_V394_AUDIT_CANDIDATE`

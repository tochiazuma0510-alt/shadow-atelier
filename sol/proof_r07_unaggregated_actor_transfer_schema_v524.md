# R07 unaggregated actor-transfer schema v524

Author: root Sol / 2026-09-04

Status: audited repair of v523.  This note is a conditional paper theorem
and an exact positive-certificate ABI.  It does not assert that the required
R07 tables have been found.  In particular it does not declare an actual
compatible lift, fake certificate, or Ihara witness.  `verified=false`.

## 0. What is repaired

The rejected v522 treated an abstract target translate as though it already
had a literal source-word lift.  V523 replaced that step by a selected
word-bearing transfer, but its target notation still aggregated the eleven
Fox occurrences too early and allowed a connection map to appear as if it
were a target endomorphism.  Task 817 found the strategy sound after four
precise repairs:

1. keep the eleven occurrence/path states unaggregated;
2. compose connection terms in a two-sorted source/target syntax;
3. emit all six v504 constructor-factorization families; and
4. require the entire table to be natural under every refinement reduction.

Those repairs are built into the definitions below.  Nothing in this note
assumes that one isolated finite-level matrix propagates by itself.

## 1. The unaggregated owner

Put (k=\mathbf F_3).  For every registered refinement owner (n), let

\[
 e_n:U_n\longrightarrow D_n^{\rm rel}
\]

be literal evaluation of typed instruction records.  The finite free
(k)-space (U_n) retains the correction leaves, chronological actor paths,
occurrence ids, moving prefixes, inverse convention, side, boundary and
localization owners, filtration degree, and literal word/DAG ancestry.
Equal endpoint vectors do not identify records in (U_n).

Before printed aggregation, retain the direct sum of the eleven tagged Fox
states

\[
 \widetilde E_n=\bigoplus_{o=1}^{11}E_{n,o}^{\rm tag}.
\]

Each summand retains the occurrence id, actor/path derivative state, moving
prefix, sign/inverse convention, filtration degree, and the same side,
boundary and localization owner as its source record.  There are maps

\[
 \widetilde q_n:U_n\longrightarrow\widetilde E_n,
 \qquad
 \alpha_n:\widetilde E_n\longrightarrow L_n,
 \qquad
 q_n:=\alpha_n\widetilde q_n=B_ne_n.                    \tag{1.1}
\]

Thus specialization into all eleven slots occurs before (alpha_n).  No
common action on the printed aggregate (L_n) is assumed.

For each primitive actor/path sort (j), direct occurrencewise evaluation
gives an (k)-linear block operator

\[
 \widetilde A_{j,n}:\widetilde E_n\longrightarrow
 \widetilde E_n.                                        \tag{1.2}
\]

An individual block may be semilinear over an auxiliary coefficient field;
the tagged direct-sum map (1.2) is (\mathbf F_3)-linear.  The actor and path
labels are part of the block index, so (1.2) does not descend through an
unproved quotient of the eleven states.

Let

\[
 \widehat C_{j,n}:U_n\longrightarrow U_n
\]

be the registered literal relative-commutator constructor.  Direct
occurrencewise word/Fox replay defines, on the retained source record, a
connection map

\[
 \widetilde K_{j,n}:U_n\longrightarrow\widetilde E_n
\]

and must establish the typed split

\[
 \boxed{
 \widetilde q_n\widehat C_{j,n}
 =\widetilde A_{j,n}\widetilde q_n+\widetilde K_{j,n}.}
                                                               \tag{1.3}
\]

Equation (1.3) is the unaggregated form of the v398 subtraction identity.
It is an emitted literal replay, not a consequence of an abstract group-ring
action.

## 2. Physical pure transfers and paired connections

Fix a preregistered finite subspace (U_{*,n}\subseteq U_n), independent of
the inspected A0 residual.  It includes its typed basis, grading, owners and
ancestry.  A **physical pure-transfer table** consists of selected
word-bearing (k)-linear maps

\[
 T_{j,n}:U_{*,n}\longrightarrow U_{*,n}                 \tag{2.1}
\]

such that every selected basis column is legal and a direct replay proves

\[
 \boxed{
 \widetilde q_nT_{j,n}
 =\widetilde A_{j,n}\widetilde q_n|_{U_{*,n}}.}          \tag{2.2}
\]

The selected record itself may use legal commutator constructors, but (2.2)
must be checked from its complete physical Fox value.  It may not be derived
by first choosing a connection preimage and rearranging (1.3).  Coefficient
(2=-1\in k) is represented by the literal inverse in the displayed order.

Assume also

\[
 \widehat C_{j,n}(U_{*,n})\subseteq U_{*,n}.
\]

Define the source operator

\[
 H_{j,n}:=\widehat C_{j,n}-T_{j,n}:U_{*,n}\longrightarrow U_{*,n}.
                                                               \tag{2.3}
\]

### Lemma 2.1 (paired subtraction)

For every primitive actor/path sort,

\[
 \boxed{
 \widetilde q_nH_{j,n}=\widetilde K_{j,n}|_{U_{*,n}}.}   \tag{2.4}
\]

#### Proof

Subtract (2.2) from (1.3).  All terms lie in the same unaggregated owner.
The literal source spelling is the commutator record followed by the inverse
of the selected transfer record; no factor is commuted.  \(\square\)

The importance of (2.4) is composability: both (T_{j,n}) and (H_{j,n})
return legal source records which can be fed to the next source constructor.

## 3. Pure polynomials and mixed connection trees

For a fixed ordered noncommutative polynomial
(f\in k\langle X_1,\ldots,X_t\rangle), write (f(T_n)) and
(f(\widetilde A_n)) for the source and target substitutions in exactly the
same factor order.

### Proposition 3.1 (pure materialization)

For every (u\in U_{*,n}),

\[
 \boxed{
 \widetilde q_n(f(T_n)u)
 =f(\widetilde A_n)\widetilde q_n(u).}                  \tag{3.1}
\]

#### Proof

Use linearity and structural induction on the ordered syntax of (f), with
(2.2) as the operator step.  Scalar two is materialized by inverse and a
constant term by the appropriate scalar multiple of the unchanged source
record.  \(\square\)

Connection terms require a different type.  Define a finite **mixed source
tree** recursively from legal source leaves using addition, scalar multiple,
(T_{j,n}), and (H_{j,n}).  Its source evaluation is denoted
(\llbracket S\rrbracket_U\in U_{*,n}).  Define its target replay (Q_n(S))
recursively by

\[
\begin{aligned}
 Q_n(u)&=\widetilde q_n(u),\\
 Q_n(S_1+S_2)&=Q_n(S_1)+Q_n(S_2),\\
 Q_n(aS)&=aQ_n(S),\\
 Q_n(T_{j,n}S)&=\widetilde A_{j,n}Q_n(S),\\
 Q_n(H_{j,n}S)&=\widetilde K_{j,n}
                    (\llbracket S\rrbracket_U).          \tag{3.2}
\end{aligned}
\]

The last line intentionally evaluates (widetilde K_{j,n}) on the retained
source prefix.  It does not pretend that (widetilde K_{j,n}) descends to an
endomorphism of (widetilde E_n).

### Proposition 3.2 (mixed-tree replay)

Every registered mixed source tree satisfies

\[
 \boxed{
 \widetilde q_n\llbracket S\rrbracket_U=Q_n(S).}         \tag{3.3}
\]

#### Proof

Induct on the source tree.  The (T)-case is (2.2), the (H)-case is
(2.4), and the linear cases are immediate.  Since both operators preserve
(U_{*,n}), every recursive call is typed.  \(\square\)

There is no statement in this note about an arbitrary target polynomial in
symbols (widetilde K_j).  Such a statement would additionally require the
unproved descent
(widetilde K_j=\overline K_j\widetilde q).

## 4. The complete constructor-factorization table

A positive certificate must emit actual selected coordinates and direct
replays for every registered instance in the following six families.  Merely
naming a “remainder preimage” does not satisfy this condition.

| constructor family | complete physical terms that the mixed source tree must replay |
|---|---|
| relative commutator, v504 (3.5) | ((p-1)r_x) and ((1-[p,x])d x); retain the leading actor connection and express every later connection through the typed (T/H) tree |
| fixed conjugation, v504 (3.6) | the fixed (g)-transport and ((1-gxg^{-1})d g); the path term (d g) may not be erased |
| cube, v504 (3.7) | the ordered twice-augmented ((x-1)^2d x) record, with its exact characteristic-three degree gain |
| product, v504 (3.8) | every child remainder and every chronological prefix term ((x_1\cdots x_{i-1}-1)d x_i) |
| inverse, v504 (3.9) | (-x^{-1}r_x+(1-x^{-1})\ell(x)), preserving inverse side, order and coefficient two |
| moving prefix | the literal fixed-to-moving prefix difference, its derivative/path term, its one-step gain, and all eleven occurrence-specific prefixes |

For every emitted row the certificate contains:

1. constructor id and input/output sorts;
2. exact filtered degree and declared gain;
3. selected output coordinates in (U_{*,n});
4. complete literal word/DAG ancestry, order, signs and inverse convention;
5. the eleven unaggregated direct replays and their final aggregation;
6. side, boundary and localization values; and
7. every registered reduction square.

The left side of each identity is independently evaluated from the literal
constructor.  The right side is independently evaluated from the selected
mixed source tree via (3.2).  This table is the explicit finite
constructor-factorization part of the v504 ABI; it is not implied by the
pure-transfer table alone.

## 5. Naturality over all refinements

For registered owners (m\succeq n), write

\[
 r^U_{m,n}:U_{*,m}\to U_{*,n},\qquad
 r^E_{m,n}:\widetilde E_m\to\widetilde E_n,\qquad
 r^L_{m,n}:L_m\to L_n
\]

for the source, unaggregated-target and printed-target reductions.  A
**reduction-natural actor-transfer schema** is either the whole compatible
family or one finite functorial generator schema whose specialization gives
that family and directly replays

\[
\begin{aligned}
 r^E_{m,n}\widetilde q_m&=\widetilde q_n r^U_{m,n},\\
 r^L_{m,n}\alpha_m&=\alpha_n r^E_{m,n},\\
 r^E_{m,n}\widetilde A_{j,m}
   &=\widetilde A_{j,n}r^E_{m,n},\\
 r^U_{m,n}T_{j,m}&=T_{j,n}r^U_{m,n},\\
 r^U_{m,n}\widehat C_{j,m}
   &=\widehat C_{j,n}r^U_{m,n},\\
 r^E_{m,n}\widetilde K_{j,m}
   &=\widetilde K_{j,n}r^U_{m,n}.                       \tag{5.1}
\end{aligned}
\]

It follows from (2.3) that

\[
 r^U_{m,n}H_{j,m}=H_{j,n}r^U_{m,n}.                    \tag{5.2}
\]

Every selected column, mixed source tree, constructor row, degree, owner and
ancestry field must obey these same reductions.  Success at one isolated
owner proves none of (5.1).  “One finite certificate” therefore means a
finite universal schema carrying these identities, not one isolated finite
matrix.

## 6. Conditional saturation theorem

### Theorem 6.1 (unaggregated physical transfer criterion)

Assume at every registered refinement:

1. the unaggregated owner and directly replayed split (1.1)--(1.3);
2. a physical pure-transfer table (2.1)--(2.2), closed together with the
   literal commutator, paired (H), and all fixed transports on (U_*);
3. the complete six-family constructor table of Section 4; and
4. the reduction-natural schema (5.1), including all sort, degree, owner and
   ancestry reductions.

Then the resulting inverse-system source is `PHYSICAL-JET-SATURATED` in the
sense of v504 Definition 3.1.

#### Proof

Use structural induction on a registered instruction tree.  At a relative
commutator node, Proposition 3.1 supplies every ordered pure-value factor and
Lemma 2.1 supplies the paired connection on the actual retained source
prefix.  Proposition 3.2 permits these steps to be interleaved without ever
turning a connection map into a target endomorphism.

At relative commutator, fixed conjugation, cube, product, inverse and moving-
prefix nodes, select the corresponding emitted row of Section 4.  Direct
replay of that row identifies the literal constructor remainder with the
mixed source tree, in the declared next filtration grade.  Since all eleven
specializations are taken before (alpha), the result is one common source
word with eleven specializations, not eleven independently chosen endpoint
preimages.

Finally (5.1)--(5.2) make every induction step commute with refinement.
Thus the source supplies exactly the physical lifting, strictness, common-
word, side/owner and reduction clauses of v504 Definition 3.1.  \(\square\)

This theorem is deliberately a finite structured refactoring of the v504
ABI.  It does not claim that transfer columns alone imply the constructor
rows.  Combined with the hypotheses of v504 Theorem 6.1, including one
accepted full path-bearing initial member, it yields the coherent pro-(3)
lift asserted there.

## 7. When one A0 member is enough

Let (u_{0,n}\in U_{*,n}) be a full path-bearing source member and
(\widetilde\rho_n=\widetilde q_nu_{0,n}).  At any owner where one wants to
generate a finite target basis (b_{a,n}), a **typed physical cyclic
receipt** consists of fixed ordered homogeneous polynomials (f_{a,n}) and
direct replays

\[
 b_{a,n}=f_{a,n}(\widetilde A_n)\widetilde\rho_n.        \tag{7.1}
\]

The basis, polynomials and source realizations must carry the required sorts,
degrees, constant terms and reduction squares.  Then

\[
 s_n(b_{a,n})=f_{a,n}(T_n)u_{0,n}                       \tag{7.2}
\]

satisfies (\widetilde q_ns_n(b_{a,n})=b_{a,n}) by
Proposition 3.1.  Connections reached from those records are supplied by
the mixed (H)-steps of Proposition 3.2; they are not separate target
polynomials in (widetilde K).

If (7.1) fails, one A0 member is insufficient.  The finite fallback is to
provide full path-bearing members (u_{s,n}) for module generators
(\rho_{s,n}) and typed identities

\[
 b_{a,n}=\sum_s f_{a,s,n}(\widetilde A_n)\rho_{s,n},
\]

then use (sum_s f_{a,s,n}(T_n)u_{s,n}).  Dimension equality or cyclicity
in a collapsed abstract module does not establish (7.1).

For the Newton construction, a single accepted starting A0 member propagates
only after Theorem 6.1's all-refinement schema and the actual typed cyclic or
finite-generator receipts have been supplied.  This statement does not
promote an isolated A0 MEMBER into an all-depth lift by itself.

## 8. Exact positive-certificate handoff

A4/P1 must ultimately emit, and an independent checker must replay:

1. immutable pins and bases for (U_{*,n}), all eleven summands of
   (\widetilde E_n), (alpha_n), filtrations, sides, boundaries,
   localization and reductions;
2. every primitive block (widetilde A_{j,n}) and the direct commutator
   split (1.3);
3. selected word-bearing columns for every (T_{j,n}) basis input, including
   inverse realization of coefficient two, with legality, degree, (2.2) and
   all reduction squares;
4. literal (H_{j,n}=\widehat C_{j,n}-T_{j,n}) columns and direct replay of
   (2.4), together with closure of the registered source basis;
5. every actual row and field of the six-family constructor table in
   Section 4, with no formal remainder-preimage placeholder;
6. an immutable binding to the separately accepted full path-bearing A0
   member and either actual typed cyclic identities (7.1) or additional
   accepted generator members; and
7. a functorial all-refinement schema satisfying (5.1), followed by
   independent replay of every selected positive column.

Producer output is a candidate.  Independent same-owner replay makes its
exact finite claim cross-checked.  No Lean certificate is present, so the
word `verified` is not used for any mathematical conclusion here.

```text
V522 ABSTRACT TRANSLATE STEP:                         REJECTED
V523 AGGREGATED/TARGET-K NOTATION:                    SUPERSEDED BY V524
UNAGGREGATED COMMUTATOR SUBTRACTION:                  PAPER-CLOSED, CONDITIONAL
PURE TRANSFER COMPOSITION:                            PAPER-CLOSED, CONDITIONAL
MIXED T/H SOURCE-TREE COMPOSITION:                    PAPER-CLOSED, CONDITIONAL
SIX-FAMILY TABLE + NATURAL SCHEMA => V504 ABI:        PAPER-CLOSED, CONDITIONAL
ONE A0 MEMBER => WHOLE REQUIRED STATE:                ONLY WITH TYPED (7.1)
ACTUAL ACCEPTED A0 FULL MEMBER:                       RUNNING / OPEN
ACTUAL T/H AND CONSTRUCTOR TABLES:                    OPEN A4/P1 GATE
ALL-REFINEMENT NATURALITY RECEIPT:                    OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:                   NOT DECLARED
verified=false
```

`R07_UNAGGREGATED_ACTOR_TRANSFER_SCHEMA_V524_PAPER_CANDIDATE`

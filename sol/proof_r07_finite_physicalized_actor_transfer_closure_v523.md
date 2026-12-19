# R07 finite physicalized actor-transfer closure v523

Author: root Sol / 2026-09-04

Status: corrective replacement for the rejected v522.  This note separates
the abstract value action from literal commutator materialization.  It gives
a finite, word-bearing transfer-table criterion under which the value and
connection terms can both be iterated at every relative depth.  The
criterion is an exact finite target for A4/P1; it is not inferred from one
A0 member, and the actual R07 table has not yet passed replay.  Hence no
compatible lift, fake certificate, or Ihara witness is declared.
`verified=false`.

## 0. The correction to v522

For a literal relative commutator instruction, v398 proves

\[
 B\widehat C_j u=A_j(Bu)+K_j u.                       \tag{0.1}
\]

Here \(A_j\) is the desired pure value action and \(K_j\) is the
same-depth actor-path connection.  V369 proves that a value-module
coefficient \((p_j-1)[a]\) has a commutator word, but the physical Fox
evaluation of that word is the whole right side of (0.1), not \(V_j u\)
alone.  Consequently neither

\[
 B(\lambda q)=\lambda Bq                              \tag{0.2}
\]

nor a literal spelling of its left side is available merely from an
abstract \(\Lambda\)-module formula.  Using (0.2) to translate a chosen
connection preimage repeats exactly the connection one is trying to remove.
This invalidates v522 (2.4), the corresponding induction in Theorem 4.1,
and its abstract cyclic condition (6.2).

The missing datum is not another infinite tower of membership searches.  It
is one finite table which materializes the **pure value operator** before it
is iterated.  Once that table exists, subtraction in (0.1) materializes the
connection operator as well.

## 1. One finite typed owner

Put \(k=\mathbf F_3\).  At a registered finite owner let

\[
 e:U\longrightarrow D^{\rm rel},\qquad
 q:=Be:U\longrightarrow L                              \tag{1.1}
\]

be respectively literal evaluation of typed instruction records and the
actual eleven-occurrence residual evaluation.  Shrink the codomain to the
finite typed state space \(E:=q(U)\), enlarged if necessary by the fixed
primitive value and connection states below; all equalities are in this
same actual owner.  The free finite
\(k\)-space \(U\) retains correction leaves, actor paths, occurrence tags,
prefixes, inverse conventions, aggregation order, boundaries,
localization, side conditions and filtration degree.  Equal endpoint
vectors do not identify records in \(U\).

Fix the finite primitive actor-path sorts \(p_1,\ldots,p_t\) in the
registered grammar.  Their pure, occurrencewise value operators are

\[
 A_j:E\longrightarrow E.                               \tag{1.2}
\]

Thus \(A_jq(u)\) is the physical aggregation of the ordered
\((p_j-1)\delta(eu)\) term, with no exchange of Fox factors and no common
action imposed on the eleven slots.  Let

\[
 \widehat C_j:U\longrightarrow U                         \tag{1.3}
\]

be the registered literal commutator constructor.  Direct word/Fox replay
defines the connection map \(K_j:U\to E\) and proves

\[
 \boxed{q\widehat C_j=A_jq+K_j.}                        \tag{1.4}
\]

All maps may carry declared degree shifts.  The notation suppresses them,
but every equality is required in the same filtered grade and same owner.

### Definition 1.1 (PHYSICALIZED ACTOR-TRANSFER TABLE)

A physicalized actor-transfer table on a registered subspace
\(U_*\subseteq U\) is a family of \(k\)-linear maps

\[
 T_j:U_*\longrightarrow U_*\qquad(1\le j\le t)          \tag{1.5}
\]

such that

\[
 \boxed{qT_j=A_jq|_{U_*}.}                              \tag{1.6}
\]

For every basis record \(u\), the coordinate expression \(T_j u\) must
retain selected literal instruction ancestry.  Coefficient \(2\) is
materialized by inverse, not by an unsigned formal column.  The maps must
preserve the legal relative source, have the registered degree shift, and
commute with every registered reduction.

Equation (1.6) is a finite matrix equality, but it is stronger than an
endpoint equality: both sides use the same occurrence owner as (1.4).
Neither v369 nor an abstract group-ring action proves it.

## 2. The paired connection operator is then automatic

Assume Definition 1.1 and that \(\widehat C_j(U_*)\subseteq U_*\).  Put

\[
 H_j:=\widehat C_j-T_j:U_*\longrightarrow U_*.           \tag{2.1}
\]

### Lemma 2.1 (WORD-BEARING PAIRED SUBTRACTION)

For every primitive actor sort,

\[
 \boxed{qH_j=K_j|_{U_*}.}                               \tag{2.2}
\]

Both \(T_j\) and \(H_j\) are composable word-bearing instruction
operators.  In particular, for an ordered word
\(j_1\cdots j_d\),

\[
 qT_{j_d}\cdots T_{j_1}u
 =A_{j_d}\cdots A_{j_1}q(u),                            \tag{2.3}
\]

where every \(A_j\) is the typed pure-value operator on \(E\), not
multiplication in a prematurely collapsed common group ring.

#### Proof

Subtract (1.6) from (1.4) to obtain (2.2).  Formula (2.3) follows by
induction, applying (1.6) to the actual instruction record produced at the
preceding step.  This is why invariance of \(U_*\) and literal ancestry are
load-bearing.  No action is applied directly to an arbitrarily chosen
preimage. \(\square\)

The source record for \(K_j u\) is literally the commutator record followed
by the inverse of the selected value record.  This is v398 subtraction, now
packaged as an operator which can itself be fed to the next actor.  It
removes the circular step in v522.

## 3. Finite transfer closure gives every ordered relative coefficient

Let \(\mathcal A\leq\operatorname{End}_k(E)\) be the noncommutative algebra
of typed pure-value operators generated by the \(A_j\).  A registered relative group-ring
coefficient has, by

\[
 ab-1=(a-1)+a(b-1),\qquad
 a^{-1}-1=-a^{-1}(a-1),                                 \tag{3.1}
\]

an ordered expression in the primitive differences.  The occurrence tag is
retained while (3.1) is expanded, so this assertion does not identify the
eleven semilinear actions.

### Proposition 3.1 (PHYSICAL POLYNOMIAL MATERIALIZATION)

For every fixed ordered typed polynomial
\(f\in k\langle A_1,\ldots,A_t\rangle\) and every
\(u\in U_*\), replacing \(A_j\) by \(T_j\) produces a literal instruction
\(f(T)u\in U_*\) satisfying

\[
 \boxed{q(f(T)u)=f(A)q(u).}                             \tag{3.2}
\]

The analogous statement with any selected occurrences of \(K_j\) is
obtained by replacing those occurrences by \(H_j\).

#### Proof

Use linearity, the fixed factor order, and induction on the syntax tree of
\(f\).  Equations (1.6) and (2.2) are the two induction steps.  Literal
product and inverse materialize addition and negative coefficients.  Since
the calculation is performed on typed instruction states, the output of
one operator is a legal input to the next. \(\square\)

This proposition is the valid replacement for v522 (2.4).  Primitive
connection membership by itself is insufficient; a composable lift of the
pure operator, (1.6), is what permits arbitrary further translates.

## 4. Exact finite criterion for the v504 physical-jet ABI

Call \(U_*\) **constructor complete** if the following finite data are
registered and directly replayed.

1. It contains every primitive correction and actor-path derivative state
   reached by the fixed R07 grammar.
2. It is invariant under all \(T_j,H_j\), the literal commutator
   constructors, and the finitely many fixed transport maps.
3. The product, inverse, cube, fixed-conjugation and moving-prefix
   remainders of v504 (3.5)--(3.9) have ordered typed-polynomial
   factorizations in those operators.  Each factorization has the stated
   one-step filtration gain and a literal source record.
4. Those generator identities and all selected ancestry commute with the
   registered reductions.

Condition 3 is a finite generator replay.  It is not a declaration that a
formal remainder symbol has a preimage.  Its left side is evaluated from
the literal word and its right side is evaluated from the selected
\(T/H\)-instruction tree through the independent physical owner.

### Theorem 4.1 (FINITE PHYSICAL TRANSFER CLOSURE)

If a constructor-complete \(U_*\) has a physicalized actor-transfer table,
then the associated inverse-system owner is
`PHYSICAL-JET-SATURATED` in the sense of v504 Definition 3.1.

#### Proof

Proceed by structural induction on the registered instruction tree.  At a
relative commutator node, \(T_j\) materializes the pure value term and
\(H_j\) materializes the paired connection term by Lemma 2.1.  Proposition
3.1 materializes every ordered primitive-difference coefficient occurring
in v504 (3.5).  At product, inverse, cube, fixed-conjugation and moving-
prefix nodes, constructor completeness gives the corresponding replayed
factorization of v504 (3.5)--(3.9), and Proposition 3.1 replaces each typed
factor by a literal source instruction.  The declared shifts place the
result in the next source grade.

All constructions occur in one instruction state before the eleven
specializations.  Thus their specializations are the eleven remainders of
one common word rather than eleven chosen preimages.  Reduction naturality
makes the induction simultaneous over the registered inverse system.  These
are exactly the five clauses of v504 Definition 3.1. \(\square\)

Combining Theorem 4.1 with v504 Theorem 6.1 gives

\[
 \boxed{
 \text{one full path-bearing initial member}
 +\text{one finite physical transfer table}
 +\text{constructor replay}
 \Longrightarrow
 \text{one coherent pro-3 lift}.}                        \tag{4.1}
\]

The theorem does not say that any one finite level forces the table at all
later levels.  Uniformity comes from the reduction-natural typed generator
formulas in Definition 1.1 and constructor completeness, which are part of
the finite certificate.

## 5. Precisely when one A0 member generates the whole table

Let \(\rho\in L\) be the accepted initial residual and let
\(u_0\in U_*\) be its full path-bearing member:

\[
 qu_0=\rho.                                               \tag{5.1}
\]

Let \(E_*\) be the finite typed target-state space needed by the
constructor table.  A **physical cyclic receipt** is a list of fixed
ordered polynomials \(f_a\) such that, for a registered basis \(b_a\) of
\(E_*\),

\[
 \boxed{b_a=f_a(A)\rho}                                  \tag{5.2}
\]

through the actual occurrence owner.  This is stronger than the rejected
abstract inclusion \(E_*\subseteq\Lambda\rho\) of v522.

### Corollary 5.1 (ONE MEMBER TO ALL FINITE STATES)

Under (5.1), a physicalized actor-transfer table, and the independently
replayed cyclic identities (5.2),

\[
 s(b_a):=f_a(T)u_0                                      \tag{5.3}
\]

extends linearly to a word-bearing section
\(s:E_*\to U_*\) with \(qs=1_{E_*}\).  Hence no separate membership solve
is needed for any primitive value or paired connection state.

#### Proof

Proposition 3.1 and (5.1)--(5.2) give
\(qf_a(T)u_0=f_a(A)\rho=b_a\).  Linear extension gives the section;
Lemma 2.1 supplies the paired connections. \(\square\)

If (5.2) fails, one A0 member does not suffice.  The correct finite fallback
is one accepted member for each generator of the finite \(\mathcal A\)-
module \(E_*\), followed by the same transfer table.  This remains a finite
first-owner computation, not a new search at every depth.

## 6. Minimal actual certificate and computational handoff

The finite certificate required by this theorem is:

1. the exact A0 full path-bearing member \((u_0,\rho)\);
2. the finite basis of the reached typed state space \(U_*\) and its
   filtration/reduction tags;
3. for every primitive actor sort, selected-support columns for \(T_j\),
   with direct replay of \(qT_j=A_jq\);
4. direct literal replay of
   \(q\widehat C_j=A_jq+K_j\) and therefore
   \(q(\widehat C_j-T_j)=K_j\);
5. the finite constructor-factorization table of Section 4; and
6. either the cyclic expressions (5.2), or a finite list of additional
   accepted module generators.

This says exactly what A4/P1 must emit.  A dual separator may guide column
generation, but only selected positive columns and their independent replay
enter a positive certificate.  No dense closure, all-word enumeration, or
per-depth membership search is required.

```text
V522 ABSTRACT TRANSLATE STEP:                         REJECTED
EXACT COMMUTATOR SPLIT q C_j = A_j q + K_j:          v398 PAPER PROOF
TRANSFER q T_j = A_j q => q(C_j-T_j)=K_j:            PAPER-CLOSED HERE
COMPOSITION OF PHYSICALIZED TRANSFERS:                PAPER-CLOSED HERE
FINITE TRANSFER + CONSTRUCTOR REPLAY => v504 ABI:     PAPER-CLOSED, CONDITIONAL
ONE MEMBER => WHOLE REACHED STATE:                    ONLY WITH (5.2)
ACTUAL A0 FULL MEMBER:                                RUNNING / OPEN
ACTUAL T_j SELECTED-SUPPORT TABLE AND REPLAY:          OPEN A4/P1 GATE
ACTUAL CONSTRUCTOR TABLE / REDUCTION NATURALITY:       OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:                   NOT DECLARED
verified=false
```

`R07_FINITE_PHYSICALIZED_ACTOR_TRANSFER_CLOSURE_V523_PAPER_CANDIDATE`

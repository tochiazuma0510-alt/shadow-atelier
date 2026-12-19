# R07 relative-kernel image lifts one stage to a cofinal family v526

Author: root Sol / 2026-09-04

Status: paper theorem isolating the exact extra hypothesis which turns one
finite successful member into a compatible all-refinement member.  It
complements the conditional v504/v524 Newton and actor-transfer theorems; it
does not assert that the R07 relative-kernel tables have been emitted.  No
actual compatible lift, fake certificate, or Ihara witness is declared.
`verified=false`.

## 0. The missing implication

A natural actor-transfer table transports an instruction which already
exists at a finer owner.  By itself it does not lift a coarse instruction
against the direction of reduction.  The exact additional statement is the
relative image equality

\[
 \boxed{
 \widetilde q_{n+1}igl(\ker r^U_{n+1,n}\bigr)
   =\ker r^E_{n+1,n}.}                                  \tag{0.1}
\]

Equation (0.1) says that every new target direction appearing at the next
refinement has a correction which is invisible at the preceding refinement.
This note proves three facts:

1. (0.1) is exactly the fibre-surjectivity condition needed to lift a
   solution;
2. a finite word-bearing instruction-tree cover of a target-kernel basis
   proves (0.1); and
3. on a registered cofinal ladder, one coarse solution then produces one
   compatible inverse-limit solution by a closed step selector.

## 1. One relative edge

Let (k=\mathbf F_3).  Consider one commutative square of finite typed
(k)-spaces

\[
\begin{CD}
 U' @>{\widetilde q'}>> E'\\
 @V{r^U}VV                    @VV{r^E}V\\
 U  @>{\widetilde q}>> E,
\end{CD}                                                   \tag{1.1}
\]

where (r^U) is surjective.  All maps preserve the declared source sort,
side, boundary, localization and filtration owner.  Put

\[
 K_U:=\ker r^U,
 \qquad K_E:=\ker r^E.                                  \tag{1.2}
\]

Commutativity always gives

\[
 \widetilde q'(K_U)\subseteq K_E.                       \tag{1.3}
\]

Let (ho'\in E') and (ho=r^Eho').  Define the affine solution fibres

\[
 S'=\{u'\in U':\widetilde q'u'=\rho'\},
 \qquad
 S =\{u\in U :\widetilde q u =\rho\}.                  \tag{1.4}
\]

### Theorem 1.1 (relative image equals solution-fibre lifting)

If

\[
 \widetilde q'(K_U)=K_E,                                \tag{1.5}
\]

then every (u\in S) has a lift (u'\in S') with
(r^Uu'=u).  Equivalently, the induced reduction (S'\to S) is
surjective whenever the compatible fine target (ho') is fixed.

Conversely, if this fibre-surjectivity statement holds for every compatible
target pair, then (1.5) holds.

#### Proof

Choose any (sigma(u)\in U') with (r^U\sigma(u)=u).  Its defect is

\[
 d:=\rho'-\widetilde q'\sigma(u).
\]

By (1.1),

\[
 r^E d=\rho-\widetilde q u=0,
\]

so (d\in K_E).  Under (1.5), choose (c\in K_U) with
(widetilde q'c=d).  Then

\[
 u':=\sigma(u)+c                                         \tag{1.6}
\]

satisfies (r^Uu'=u) and (widetilde q'u'=\rho').

For the converse, take any (d\in K_E), use the compatible target pair
((\rho',\rho)=(d,0)), and lift the coarse solution (0\in U).  The
result lies in (K_U) and maps to (d).  Combine with (1.3).  \(\square\)

Thus (1.5) is not a sufficient condition chosen for convenience; it is the
exact linear condition for uniform lifting of all compatible solution
fibres across this edge.

## 2. An explicit finite selector

Choose once, before inspecting a target defect, a word-bearing linear section

\[
 \sigma:U\longrightarrow U',
 \qquad r^U\sigma=1_U.                                  \tag{2.1}
\]

Let (b_1,\ldots,b_s) be a registered basis of (K_E).  Suppose selected
legal source records (C_1,\ldots,C_s\in K_U) have direct unaggregated
replays

\[
 \widetilde q'C_a=b_a.                                  \tag{2.2}
\]

Writing (d=\sum_a d_ab_a), define

\[
 h(d):=\sum_a d_aC_a\in K_U.                            \tag{2.3}
\]

Coefficient two in (2.3) is materialized by literal inverse, and the sum is
an ordered source product in the registered basis order.  Equations (2.2)
give

\[
 r^Uh=0,
 \qquad
 \widetilde q'h=1_{K_E}.                                \tag{2.4}
\]

Consequently the closed step selector is

\[
 \boxed{
 \operatorname{Lift}_{\rho'}(u)
  :=\sigma(u)+h\!left(\rho'-\widetilde q'\sigma(u)\right).}
                                                               \tag{2.5}
\]

### Corollary 2.1 (finite basis certificate)

The finite data (2.1)--(2.2) prove (1.5), and (2.5) lifts every coarse
solution without a membership search.

#### Proof

Equation (2.2) puts the basis of (K_E) in
(widetilde q'(K_U)); (1.3) gives the reverse inclusion.  Equation (2.5)
is the construction in Theorem 1.1 with the selected right inverse (2.3).
\(\square\)

The certificate is positive: it consists of selected columns and direct
replay.  Failure to find all (C_a) is `UNKNOWN`, not a nonexistence result.

## 3. Producing the basis columns from the v524 instruction tree

Retain the unaggregated eleven-slot state and the source operators of v524 at
the fine owner.  Naturality gives, for every pure transfer, paired connection
and registered constructor (O'), a corresponding coarse operator (O)
with

\[
 r^UO'=Or^U.                                             \tag{3.1}
\]

Hence every such (O') preserves (K_U).  In particular, if
(s\in K_U), every well-sorted mixed (T/H) source tree built from (s)
remains in (K_U).

Let (Q') be the two-sorted target replay of v524 Proposition 3.2.  Suppose
that for every registered basis vector (b_a\in K_E), A4/P1 emits a finite
mixed source tree (S_a) such that

\[
 C_a:=\llbracket S_a\rrbracket_U\in K_U,
 \qquad
 Q'(S_a)=b_a.                                            \tag{3.2}
\]

The direct mixed-tree theorem gives

\[
 \widetilde q'C_a=b_a.                                  \tag{3.3}
\]

Thus (3.2) is exactly the finite instruction-tree implementation of (2.2).
It must retain homogeneous sorts, literal ancestry, all eleven occurrence
replays before aggregation, side/boundary/localization data, and the
reduction-to-zero check (r^UC_a=0).

### Proposition 3.1 (instruction cover implies relative image equality)

Under the v524 transfer, mixed-tree, constructor and naturality hypotheses,
the basis cover (3.2) implies

\[
 \boxed{\widetilde q'(\ker r^U)=\ker r^E.}               \tag{3.4}
\]

#### Proof

Equation (3.1) keeps every tree in the source kernel, and (3.3) supplies the
basis columns required by Corollary 2.1.  \(\square\)

This proposition does not say that the transfer table alone spans (K_E).
The basis cover (3.2) is the substantive finite relative-lift gate.

### Corollary 3.2 (one cyclic seed special case)

Suppose there is one selected source seed (s\in K_U), with

\[
 \widetilde\rho=\widetilde q's,
\]

and fixed ordered, homogeneous, sort-correct polynomials (f_a) satisfy

\[
 b_a=f_a(\widetilde A')\widetilde\rho                  \tag{3.5}
\]

for the whole registered basis of (K_E).  Then

\[
 C_a=f_a(T')s                                             \tag{3.6}
\]

satisfies (2.2), so (3.4) follows.  If connections or constructor states are
needed in the target basis, replace (3.5)--(3.6) by the corresponding mixed
(T/H) trees of (3.2).

The source seed must genuinely lie in (ker r^U).  An arbitrary successful
coarse solution is not such a seed.  Therefore “one A0 member generates all
relative kernels” is valid only when that member is explicitly bound to a
functorial relative seed and the actual cyclic identities (3.5) are replayed.

If cyclicity fails, finitely many source seeds and typed spanning identities
give the same conclusion.

## 4. From one stage to a cofinal compatible family

Let

\[
 0<1<2<\cdots
\]

be the registered cofinal refinement ladder.  At level (n) let

\[
 \widetilde q_n:U_n\to\widetilde E_n,
 \qquad
 \rho_n\in\widetilde E_n,
 \qquad
 r^E_{n+1,n}\rho_{n+1}=\rho_n                          \tag{4.1}
\]

be a compatible target family.  Assume all source reductions are surjective
and every adjacent square commutes.

### Theorem 4.1 (one-stage-to-cofinal relative lift)

Assume that for every adjacent edge the finite instruction-tree certificate
of Proposition 3.1 proves

\[
 \widetilde q_{n+1}(\ker r^U_{n+1,n})
 =\ker r^E_{n+1,n}.                                     \tag{4.2}
\]

If one starting fibre is nonempty,

\[
 u_0\in U_0,
 \qquad \widetilde q_0u_0=\rho_0,                       \tag{4.3}
\]

then there is a compatible family

\[
 u=(u_n)_n\in\varprojlim_nU_n,
 \qquad
 \widetilde q_nu_n=\rho_n\quad\text{for every }n.       \tag{4.4}
\]

With fixed finite sections and basis columns, it is produced recursively by
the closed formula (2.5), not by fresh membership searches.

#### Proof

Given (u_n), apply Theorem 1.1 to the edge (n+1\to n), target pair
((\rho_{n+1},\rho_n)), and the fixed selector (2.5).  This produces
(u_{n+1}) with

\[
 r^U_{n+1,n}u_{n+1}=u_n,
 \qquad
 \widetilde q_{n+1}u_{n+1}=\rho_{n+1}.
\]

Induction gives (4.4).  Since the ladder is cofinal, all other registered
owners are obtained by reduction from a sufficiently fine ladder owner.  The
commuting squares make this independent of the chosen later representative.
\(\square\)

For a general directed finite-owner system, the same conclusion follows from
surjective bonding maps on the nonempty finite fibres and the finite-
intersection property.  The cofinal ladder formulation is already sufficient
for the registered R07 tower.

## 5. Exact interaction with v504

V504 Theorem 6.1 requires the complete initial residual to have one member in
the completed inverse-limit source (P).  One isolated finite A0 success
does not meet that premise.  Theorem 4.1 supplies the missing bridge:

\[
\begin{aligned}
 &\text{one coarse full path-bearing A0 member}\\
 &\quad+\text{all-edge relative-kernel instruction cover (4.2)}\\
 &\qquad\Longrightarrow
 \text{one compatible initial member in }P.             \tag{5.1}
\end{aligned}
\]

After (5.1), the v504 Newton theorem may be applied, provided its separate
`PHYSICAL-JET-SATURATION`, compactness, strictness, Cauchy, side and
continuity hypotheses hold.  The two finite gates have distinct jobs:

- the relative-kernel image table lifts the **initial member across owner
  refinements**;
- the physical-jet constructor table lifts **Newton remainders through
  filtration depth**.

They may share the same v524 (T/H) columns and literal constructor trees,
but neither equality follows merely from the name of the other.

Combining the two conditional theorems gives the precise route sought by the
relative-dihedral program:

\[
\boxed{
 \begin{array}{c}
 \text{one coarse A0 member}\;+
 \text{functorial relative-kernel basis cover}\;+\\
 \text{physical-jet constructor saturation}
 \end{array}
 \Longrightarrow
 \text{one coherent relative pro-3 lift}.}               \tag{5.2}
\]

## 6. Exact finite A4/P1 receipt

For each universal adjacent-edge type, or for one functorial schema which
specializes to every edge, emit:

1. immutable bases and dimensions of (U',U,E',E,K_U,K_E), with the
   unaggregated eleven-slot owners and exact reduction matrices;
2. direct replay of the square (1.1), surjectivity of (r^U), and the
   computed bases of both kernels;
3. a word-bearing source section (sigma) for (r^U);
4. for every target-kernel basis vector (b_a), one selected homogeneous
   mixed source tree (S_a), its literal word/DAG ancestry, and the checks
   (r^U\llbracket S_a\rrbracket=0) and
   (widetilde q'\llbracket S_a\rrbracket=b_a);
5. all eleven occurrence replays, aggregation, filtration, side, boundary,
   localization and reduction tags;
6. the coordinate map (d\mapsto(d_a)), the ordered materialization (2.3),
   and noncommuting/order/foreign-owner mutations; and
7. either a direct row for every (b_a), or actual cyclic/multiseed spanning
   identities together with the v524 (T/H) realization.

The checker must reconstruct the two kernels and replay the selected columns
independently.  A rank count without the columns, an empty search, or a cap
does not prove (4.2).  Once these positive rows pass independent replay, the
step selector (2.5) is uniform and no per-refinement search remains.

```text
RELATIVE IMAGE EQUALITY <=> FIBRE SURJECTIVITY:       PAPER-CLOSED
FINITE TARGET-KERNEL BASIS COVER => IMAGE EQUALITY:  PAPER-CLOSED
EXPLICIT ONE-EDGE SELECTOR (2.5):                    PAPER-CLOSED
ALL ADJACENT EDGES + ONE COARSE MEMBER => LIMIT:     PAPER-CLOSED
ONE CYCLIC SEED SUFFICES:                            ONLY WITH (3.5) AND KERNEL TYPING
ACTUAL R07 RELATIVE-KERNEL BASIS COVER:              OPEN A4/P1 GATE
ACTUAL FULL COARSE A0 MEMBER:                        RUNNING / OPEN
ACTUAL PHYSICAL-JET SATURATION:                      OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:                 NOT DECLARED
verified=false
```

`R07_RELATIVE_KERNEL_IMAGE_ONE_STAGE_TO_COFINAL_V526_PAPER_CANDIDATE`

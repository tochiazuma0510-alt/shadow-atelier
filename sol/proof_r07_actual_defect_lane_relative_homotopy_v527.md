# R07 actual-defect-lane relative homotopy v527

Author: root Sol / 2026-09-04

Status: paper reduction of the all-target relative-kernel condition in v526
to the one actual R07 defect lane needed for a witness. It gives a conditional
closed selector when the actual defects have word-bearing mixed instruction
trees. It does not assert that those R07 trees or their finite receipts have
already been emitted. No compatible R07 lift, fake certificate, or Ihara
witness is declared. \(\mathrm{verified}=\mathrm{false}\).

## 0. Why the full relative kernel is stronger than the witness needs

For one refinement edge, v526 uses

\[
 q'(\ker r^U)=\ker r^E.                                  \tag{0.1}
\]

This is the exact condition for lifting every compatible target and every
coarse solution. A single pointed R07 witness does not require that universal
statement. Once a coarse point \(u\) and its prescribed fine target
\(\rho'\) are fixed, only one defect

\[
 \beta(u)=\rho'-q'\sigma(u)                              \tag{0.2}
\]

has to be lifted inside \(\ker r^U\). The exact pointed condition is

\[
 \boxed{\beta(u)\in q'(\ker r^U).}                       \tag{0.3}
\]

The purpose of this note is to make (0.3) uniform without replacing it by a
new finite membership search at every refinement. The uniform object is a
word-bearing relative homotopy on the actual defect grammar, not necessarily
a splitting of the whole target kernel.

## 1. The pointed one-edge criterion

Let \(k=\mathbf F_3\), and let

\[
\begin{CD}
 U' @>{q'}>> E'\\
 @V{r^U}VV       @VV{r^E}V\\
 U  @>{q}>> E
\end{CD}                                                   \tag{1.1}
\]

be a commutative square of typed finite \(k\)-spaces. Assume that \(r^U\)
is surjective. Fix a compatible target pair

\[
 r^E\rho'=\rho                                             \tag{1.2}
\]

and a coarse solution \(u\in U\) with \(qu=\rho\). Choose a linear section

\[
 \sigma:U\longrightarrow U',\qquad r^U\sigma=1_U.          \tag{1.3}
\]

Here \(U,U'\) are linear instruction modules. A selected basis lift in
(1.3) retains a literal realization for each basis record; addition is
materialized in the registered order only after the linear calculation.

Define

\[
 K_U=\ker r^U,\qquad K_E=\ker r^E,\qquad
 \beta_\sigma(u)=\rho'-q'\sigma(u).                        \tag{1.4}
\]

Commutativity gives \(\beta_\sigma(u)\in K_E\).

### Theorem 1.1 (pointed relative lift)

There is a fine solution \(u'\) satisfying

\[
 r^Uu'=u,\qquad q'u'=\rho'                                \tag{1.5}
\]

if and only if

\[
 \beta_\sigma(u)\in q'(K_U).                              \tag{1.6}
\]

If \(c\in K_U\) satisfies \(q'c=\beta_\sigma(u)\), then the lift is the
closed formula

\[
 \boxed{u'=\sigma(u)+c.}                                  \tag{1.7}
\]

#### Proof

If \(c\) exists, (1.7), (1.3), and (1.4) give (1.5). Conversely, from a
fine solution put \(c=u'-\sigma(u)\). Then \(r^Uc=0\), and

\[
 q'c=\rho'-q'\sigma(u)=\beta_\sigma(u).
\]

Thus \(c\in K_U\) proves (1.6). \(\square\)

The condition is independent of the chosen section. If
\(\sigma_1-\sigma_2\) takes values in \(K_U\), then the two defects differ
by an element of \(q'(K_U)\).

## 2. A class-specific partial right inverse

Let \(D\subseteq K_E\) be a registered defect subspace. Suppose there is a
selected linear map

\[
 h:D\longrightarrow K_U,\qquad q'h=1_D.                  \tag{2.1}
\]

For every coarse solution in a declared lane \(L\subseteq q^{-1}(\rho)\),
assume

\[
 \beta_\sigma(L)\subseteq D.                              \tag{2.2}
\]

Then

\[
 \operatorname{Lift}_{\rho',D}(u)
 =\sigma(u)+h\!\left(\beta_\sigma(u)\right)               \tag{2.3}
\]

lifts every \(u\in L\). This is a partial relative homotopy: it is defined
on the actual defect class \(D\), not on all of \(K_E\).

For a single deterministic lane, \(D\) may be the span of the finitely many
defect sorts produced by its grammar. It need not contain target-kernel
directions that can never occur on that lane.

### Proposition 2.1 (comparison with v526)

The following conditions have strictly decreasing strength:

1. \(q'(K_U)=K_E\);
2. a right inverse (2.1) on a subspace \(D\) satisfying (2.2);
3. one selected \(c\in K_U\) with
   \(q'c=\beta_\sigma(u)\) for the current \(u\).

Condition 1 is equivalent to uniform lifting of all compatible solution
fibres, as in v526. Condition 2 is sufficient for a declared family of
actual lanes. Condition 3 is necessary and sufficient for one pointed
edge by Theorem 1.1.

No negative conclusion follows when a search for condition 1 or 2 is
unfinished.

## 3. The optional syzygy criterion

There is a second useful test for the full condition. Assume additionally
that \(q'\), \(q\), \(r^U\), and \(r^E\) are surjective. Put

\[
 Z'=\ker q',\qquad Z=\ker q.
\]

### Lemma 3.1 (relative image versus syzygy lifting)

Under these hypotheses,

\[
 q'(K_U)=K_E
 \quad\Longleftrightarrow\quad
 r^U(Z')=Z.                                               \tag{3.1}
\]

#### Proof

First suppose \(r^U(Z')=Z\). Given \(e'\in K_E\), choose
\(v'\in U'\) with \(q'v'=e'\). Then \(r^Uv'\in Z\), so choose
\(z'\in Z'\) with \(r^Uz'=r^Uv'\). The element \(v'-z'\) lies in
\(K_U\) and maps to \(e'\).

Conversely, given \(z\in Z\), choose \(v'\in U'\) with \(r^Uv'=z\).
Then \(q'v'\in K_E\). By the left side choose \(c\in K_U\) with
\(q'c=q'v'\). Now \(v'-c\in Z'\) and
\(r^U(v'-c)=z\). \(\square\)

Thus presentation or source-complex exactness can replace a target-kernel
cover only when it proves the actual surjectivity
\(r^U(\ker q')=\ker q\). Ordinary cellular exactness at \(C_1\) does not
automatically prove this syzygy statement; identities among relators or a
relative \(H_2\) obstruction can remain. This lemma is therefore a possible
paper shortcut, not permission to delete A4/P1 without a proof.

The pointed condition is still weaker. It only asks that the one coarse
syzygy induced by the actual defect have a fine relation lift.

## 4. Mixed instruction trees give the partial homotopy

Use the unaggregated source and target of v524 at the fine owner:

\[
 \widetilde q':U'_*\longrightarrow
 \widetilde E'=\bigoplus_{o=1}^{11}E'_o{}^{\mathrm{tag}}.
                                                               \tag{4.1}
\]

Every source operator used below has an explicitly typed coarse partner and
commutes with reduction. Therefore it preserves \(K_U\). In particular:

- a selected pure transfer \(T_j\) satisfies
  \(\widetilde q'T_j=\widetilde A_j\widetilde q'\);
- the paired source connection
  \(H_j=\widehat C_j-T_j\) satisfies
  \(\widetilde q'H_j=\widetilde K_j\) on the retained source;
- product, inverse, cube, fixed conjugation, relative commutator, and moving
  prefix use the exact v504/v524 constructor rows.

Connection nodes are two-sorted. The expression
\(\widetilde K_j(S)\) is evaluated on the retained source value of the child
tree \(S\); it is not treated as an endomorphism of the target quotient.

Let \(\mathcal G\) be a finite typed grammar whose source interpreter is
\(\llbracket-\rrbracket_U\) and whose target interpreter is \(Q\).
Assume:

1. every leaf \(s_a\) used by the actual defect grammar lies in \(K_U\);
2. its target leaf is replayed as
   \(Q(s_a)=\widetilde q's_a\);
3. every constructor preserves \(K_U\), has the v524 direct replay, and
   commutes with every registered reduction; and
4. every actual defect has a grammar tree \(S\) with
   \(\beta_\sigma(u)=Q(S)\).

### Theorem 4.1 (actual-tree relative homotopy)

Under these hypotheses,

\[
 c(S):=\llbracket S\rrbracket_U\in K_U,\qquad
 \widetilde q'c(S)=\beta_\sigma(u).                       \tag{4.2}
\]

Consequently

\[
 u'=\sigma(u)+c(S)                                       \tag{4.3}
\]

is a fine solution reducing to \(u\).

#### Proof

Structural induction on \(S\). Kernel preservation keeps the source
evaluation in \(K_U\). Pure \(T\)-nodes use the transfer identity; \(H\)-nodes
use the paired subtraction identity while retaining their source child;
the remaining six constructor families use their exact v504/v524 rows.
The mixed-tree replay theorem gives
\(\widetilde q'\llbracket S\rrbracket_U=Q(S)\). Hypothesis 4 and
Theorem 1.1 finish the proof. \(\square\)

This theorem is noncircular only when the grammar, leaves, and constructor
rows are registered independently of the target defect. Merely adding a
formal leaf whose declared image is the desired \(\beta\) would be circular.

## 5. One finite schema for a cofinal ladder

Let the registered ladder be

\[
 0<1<2<\cdots,
\]

with commuting edge squares and compatible targets
\(r^E_{n+1,n}\rho_{n+1}=\rho_n\). For each edge choose, before evaluating
the current defect:

1. a typed section
   \(\sigma_n:U_n\to U_{n+1}\);
2. a finite list of kernel source-leaf sorts;
3. the same finite constructor sorts as in Section 4; and
4. a deterministic grammar rule \(G_n\) which, from the retained current
   source record, returns the actual defect tree.

The word “same” means a functorial schema whose specialization commutes with
reduction. It does not mean that unrelated finite matrices at different
owners are silently identified.

Assume one coarse solution \(u_0\) is given and that for every recursively
constructed \(u_n\),

\[
 \beta_n(u_n)
 :=\rho_{n+1}-q_{n+1}\sigma_n(u_n)
 =Q_{n+1}\!\left(G_n(u_n)\right),                         \tag{5.1}
\]

where the source interpretation of \(G_n(u_n)\) belongs to
\(\ker r^U_{n+1,n}\).

### Theorem 5.1 (one pointed stage to a cofinal family)

Define recursively

\[
\begin{aligned}
 c_n&=\llbracket G_n(u_n)\rrbracket_U,\\
 u_{n+1}&=\sigma_n(u_n)+c_n.
\end{aligned}                                             \tag{5.2}
\]

Then

\[
 r^U_{n+1,n}u_{n+1}=u_n,\qquad
 q_nu_n=\rho_n
 \quad\text{for every }n.                                \tag{5.3}
\]

Hence \((u_n)\) is a compatible point of the inverse limit.

#### Proof

Theorem 4.1 applied to (5.1) proves the two identities in (5.3) at each
inductive step. Starting from \(u_0\), ordinary induction constructs the
whole ladder. A cofinal ladder point determines the corresponding point of
the full directed inverse system by reduction, provided the registered
bonding maps commute; two choices of a later ladder owner agree after
passing to a common still later owner. \(\square\)

There is no fresh membership search in (5.2). All mathematical work is in
the finite leaf/constructor/naturality schema and the identity (5.1).

## 6. R07: the two axes must not be conflated

The R07 construction has two different recursive directions.

1. **Owner refinement \(n\).** This is the cofinal finite-shadow direction.
   Sections 1--5 lift an initial member from one owner to a compatible family
   over all owners.
2. **Correction depth \(r\).** This is the Newton/Frattini filtration
   direction. V504 raises the nonlinear physical remainder from depth
   \(r\) to \(r+1\); v519 constructs the return-fixed affine partner and
   retypes its next return discrepancy.

Write the initial compatible member as \(u_{0,n}\). The correct order of
implications is

\[
\begin{aligned}
 &u_{0,0}\text{ is a full coarse path-bearing A0 member}\\
 &\quad+\text{actual-defect owner-refinement trees (5.1)}\\
 &\qquad\Longrightarrow (u_{0,n})_n
       \text{ is a compatible initial member};             \tag{6.1}\\
 &(u_{0,n})_n
 \quad+\text{v504 physical-jet saturation}\\
 &\quad+\text{v519 base return record and source-grade exactness}\\
 &\qquad\Longrightarrow
       \text{one return-fixed coherent pro-3 correction}.   \tag{6.2}
\end{aligned}
\]

The dihedral antisymmetrizer accounts for the return-odd component. V519's
explicit affine midpoint/next-discrepancy tree handles the actual return-even
component. V524's paired \(T/H\) tree retains the field-outer connection.
Together these form the intended class-specific relative A.18 homotopy.
They do not imply a splitting on every abstract module class.

## 7. What A4/P1 now has to emit

The strong route remains the full v526 basis cover. The smaller witness-first
route may instead emit, for each universal edge sort:

1. the exact section \(\sigma_n\) on the reached source sorts;
2. the actual compatible target and direct defect (5.1);
3. the source tree \(G_n(u_n)\), with every leaf already typed in
   \(\ker r^U\);
4. direct checks

   \[
   r^U c_n=0,\qquad q_{n+1}c_n=\beta_n(u_n);
   \]

5. all eleven occurrence replays before aggregation;
6. literal DAG, chronological actor path, inverse/order, side, boundary,
   localization, filtration, and reduction tags; and
7. constructor naturality showing that the same finite schema specializes at
   every later owner.

The checker reconstructs \(\beta_n\), reduction-to-zero, and the source image
independently. A rank-only statement, endpoint-only equality, or a tree leaf
created after seeing \(\beta_n\) is insufficient.

If the actual-defect grammar cannot be proved closed, the fallback is the
full target-kernel basis table of v526. If the source syzygy reduction in
Lemma 3.1 is provably surjective, that is a second possible shortcut. These
are alternatives, not cumulative mandatory computations.

## 8. Current boundary

\[
\boxed{
\begin{array}{c}
\text{one coarse A0 member}\\
+\ \text{actual-defect relative instruction homotopy}\\
+\ \text{physical/source depth constructors}
\end{array}
\Longrightarrow
\text{one coherent return-fixed pro-3 lift}.}
\]

The implication is conditional until the actual receipts are present.

~~~text
POINTED ONE-EDGE CRITERION:                 PAPER-CLOSED
PARTIAL DEFECT-CLASS SELECTOR:              PAPER-CLOSED
MIXED TREE PREIMAGE OF ACTUAL DEFECT:       PAPER-CLOSED, CONDITIONAL
COFINAL RECURSION FROM ONE COARSE POINT:     PAPER-CLOSED, CONDITIONAL
FULL TARGET-KERNEL COVER REQUIRED:          NO; SUFFICIENT FALLBACK
ACTUAL R07 DEFECT GRAMMAR/CLOSURE:           OPEN A4/P1 GATE
ACTUAL FULL COARSE A0 MEMBER:               OPEN
ACTUAL PHYSICAL/SOURCE DEPTH RECEIPTS:       OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:         NOT DECLARED
verified=false
~~~

R07_ACTUAL_DEFECT_LANE_RELATIVE_HOMOTOPY_V527_PAPER_CANDIDATE

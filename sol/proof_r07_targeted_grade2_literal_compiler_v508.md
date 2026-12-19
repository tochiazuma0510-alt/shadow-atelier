# R07 targeted grade-two literal compiler v508

Author: root Sol / 2026-09-04

Status: constructive paper candidate.  This note compiles an accepted
canonical P1 instruction DAG and an accepted targeted grade-two MEMBER
ancestry into one ordered literal correction SLP.  It is a finite first-rung
statement.  It neither supplies the pending GHA parents nor proves the
all-refinement `PHYSICAL-JET-SATURATION` premise of v504.  No A0, compatible
lift, fake, or Ihara terminal is declared.  `verified=false`.

## 1. One literal owner and coefficient convention

Let \(F=F(x,y)\), and let \(r_1,\ldots,r_{44}\in F\) be the exact relator
words in the authenticated R07 literal dictionary.  Put \(k=\mathbf F_3\).
For an endpoint-one word \(W\), define

\[
 W^{[0]}=1,\qquad W^{[1]}=W,\qquad W^{[2]}=W^{-1}.       \tag{1.1}
\]

Thus coefficient two is represented by a literal inverse, not by duplicating
or deleting a source row.  For a fixed marked quotient \(\eta:F\to Q\), the
Fox rules on \(\ker\eta\) give

\[
 D_\eta(UV)=D_\eta(U)+D_\eta(V),\qquad
 D_\eta(U^{-1})=-D_\eta(U).                              \tag{1.2}
\]

Let \(A_t\in F\), \(t\in(1,-1,2,-2)\), be the fixed literal actor words.
Write

\[
 \operatorname{Act}_t(W)=A_tWA_t^{-1}.                  \tag{1.3}
\]

For a character \(a\), the v447 pure-Q1 table is a fixed ordered list of
actor words \(P_e\) and coefficients \(c_a(e)\in k\).  Define the literal
projector

\[
 \operatorname{Proj}_a(W)=
 \prod_e^{\longrightarrow}
   \left(P_eWP_e^{-1}\right)^{[c_a(e)]}.                 \tag{1.4}
\]

The order in (1.4) is the authenticated `PURE_Q1_WORDS` order.  If
\(\eta(W)=1\), every factor is endpoint one and (1.2) proves that its Fox row
is exactly the linear character projector used by the P1 producer.  No
commutation of the literal factors is asserted.

All words below lie in the single normal closure

\[
 \mathcal N=\langle\!\langle r_1,\ldots,r_{44}
                \rangle\!\rangle_F.                     \tag{1.5}
\]

This is the finite common literal owner.  Eleven occurrence evaluators act on
the same word in \(\mathcal N\); eleven source preimages are never selected.

## 2. Canonical P1 node compiler

The canonical P1 stream has the prior-only recurrence

\[
 b_j=\sigma_j\left(z_j-
       \sum_{(p,q)\in E_j}^{\longrightarrow}q b_p\right),
 \qquad p<j,\quad \sigma_j\in\{1,2\}.                   \tag{2.1}
\]

Compile its raw origin \(z_j\) as follows.

1. A projected-seed origin \((s,a)\) is
   \(Z_j=\operatorname{Proj}_a(r_s)\).
2. An actor origin with parent \(p\) and letter \(t\) is
   \(Z_j=\operatorname{Act}_t(W_p)\).
3. A seed old-defect with recorded old reduction
   \(((p,q))\) is the ordered word

   \[
    D_o=\operatorname{Proj}_a(r_s)
       \prod_{(p,q)}^{\longrightarrow}W_p^{[-q]},        \tag{2.2}
   \]

   and a transition old-defect is obtained by replacing the first term by
   \(\operatorname{Act}_t(W_i)\).  A new block's defect origin in character
   \(a'\) is \(Z_j=\operatorname{Proj}_{a'}(D_o)\).

Here and below exponents are reduced in \(k\) before applying (1.1).  Now
define, in the exact recorded reduction order,

\[
 \boxed{
 W_j=\left(
       Z_j\prod_{(p,q)\in E_j}^{\longrightarrow}W_p^{[-q]}
      \right)^{[\sigma_j]}.}                            \tag{2.3}
\]

Because every dependency is prior-only, (2.3) terminates and determines a
finite ordered SLP without flat word expansion.  The global row id determines
the old/new character block; the node record determines origin, ordered
reductions and scale; the authenticated prepare/block data determine the
seed or transition expression.  Consequently the literal objects whose
hashes appear as `literal_input_sha256` are reconstructed data, not new
choices.

### Proposition 2.1 (P1 LITERAL REPLAY)

Assume the parent endpoint gates and the complete canonical P1 recurrence
receipt pass.  Then for every node \(j\), the single word \(W_j\) has the
same complete precision-two source row as the cached row \(b_j\), and its
images under all eleven typed occurrences have the producer's registered
prefixes, signs and inverse conventions.

#### Proof

For a projected seed, (1.4) and v447 give the raw origin row.  Actor origins
use the exact conjugation/Fox action (1.3).  Equations (2.2) and (1.2) give
the recorded old-defect reductions.  Applying (1.4) once to that one defect
word gives the new character packet; it does not choose separate occurrence
words.  Finally (1.2) applied to (2.3) gives exactly (2.1), including scale
two.  Induction on \(j\) proves the claim.  The eleven evaluators are applied
only after this source construction, so all typed paths specialize the same
\(W_j\). \(\square\)

## 3. Targeted grade-two row compiler

The v474/Task647 decision contains two generator types.

### 3.1 Lower-dependent connections

For every accepted lower pivot,

\[
 u_j=\sigma_i\left(e_i-sum_pq_{ip}u_p\right).           \tag{3.1}
\]

Compile \(U_j\) from the corresponding \(W_i\) by the identical ordered
product/inverse/scale rule.  For a dependent offer,

\[
 k_i=e_i-\sum_pq_{ip}u_p                                \tag{3.2}
\]

is compiled as

\[
 K_i=W_i\prod_p^{\longrightarrow}U_p^{[-q_{ip}]}.       \tag{3.3}
\]

The physical top row of (3.3) is the registered connection
\(g_2(k_i)\), while its complete lower/auxiliary row is zero.  This follows
from the same coefficient vector being applied to both row blocks.

### 3.2 Pure orbit rows

For a seed or transition defect \(d_o\), use the word \(D_o\) of (2.2),
apply the requested character projector, and then apply the exact actor tuple
\(w=(t_1,\ldots,t_m)\):

\[
 G_{a,o,w}=
 \operatorname{Act}_{t_m}\cdots\operatorname{Act}_{t_1}
 \bigl(\operatorname{Proj}_a(D_o)\bigr).                 \tag{3.4}
\]

The nesting order in (3.4) is the literal form of the fixed source convention
\(T[a,w]=T[a,t_1]\cdots T[a,t_m]\); it must be checked against the
producer's right-extension receipt and never inferred from a sorted path.
Its physical top row is the raw orbit generator paired by v474, and its
complete lower/auxiliary row is zero by the defect-slice gate.

When the targeted physical echelon normalizes a raw generator \(G_j\) by
prior rows \(S_p\), compile its stored pivot as

\[
 S_j=\left(
   G_j\prod_p^{\longrightarrow}S_p^{[-q_{jp}]}
      \right)^{[\sigma_j]}.                             \tag{3.5}
\]

Raw word-bearing descriptors remain separate from normalized pivot rows, as
required by v474.  The final MEMBER coefficients \(a_j\) give

\[
 \boxed{
 \Delta C_2=prod_j^{\longrightarrow}S_j^{[a_j]}.}       \tag{3.6}

The order in (3.6) is the emitted canonical selected-pivot order.

### Theorem 3.1 (FINITE TARGETED MEMBER COMPILER)

Assume:

1. an accepted P1 producer/checker pair with all 8,059 cache and instruction
   rows, EOF, prior-only edges and endpoint gates;
2. an accepted fresh \(\rho_2\) parent with all eleven occurrence receipts
   and zero complete lower/auxiliary row;
3. an accepted v474 MEMBER transcript whose connection/orbit/raw-reduction
   ancestries and normalization scales are complete; and
4. independent replay of (2.3), (3.1)--(3.6) in the registered physical
   evaluator.

Then \(\Delta C_2\in\mathcal N\) is one explicit ordered literal correction
with

\[
 \mathcal E^{\rm phys}_{<2}(\Delta C_2)=0,
 \qquad
 \mathcal E^{\rm phys}_{2}(\Delta C_2)=\rho_2.           \tag{3.7}
\]

Consequently

\[
 C_2=\operatorname{Compose}(C_1,\Delta C_2)              \tag{3.8}
\]

is an explicit first-rung witness through grade two.

#### Proof

Proposition 2.1 gives literal words for every P1 basis row.  Equations
(3.1)--(3.3) use identical coefficient ancestries in lower and top blocks,
so the compiled connections are lower zero and have their advertised top
rows.  Equation (3.4) compiles the other generator family from the actual
defect origin and actor path.  Equations (1.2) and (3.5) identify every
physical pivot row with its literal SLP.  Applying them once more to (3.6)
gives the independently replayed MEMBER equality (3.7).  Every construction
is an ordered product, inverse or conjugate of the 44 relators, hence all
terms lie in the one owner (1.5).  \(\square\)

## 4. Receipt ABI and exact limitation

The finite compiler receipt must bind:

1. every P1 global node id to its character block, literal origin input,
   ordered reductions, scale, parent-row hashes and rolling ancestry head;
2. every connection to the exact old-offer vector and identical lower/top
   reductions;
3. every orbit row to character, seed/transition defect id and unreduced actor
   tuple, with the right-extension convention checked;
4. every physical reduction and normalization scale in (3.5);
5. every final coefficient in (3.6), including literal inverse for two;
6. the same source DAG evaluated in all eleven typed occurrences before
   physical aggregation; and
7. direct equality of all lower/auxiliary and 48,384 top coordinates.

This is an independently replayable finite receipt.  Full-signature bucket
representatives do not occur in it.  A Task640 parent is used only to supply
the independently accepted target \(\rho_2\) and its exact source ancestry;
bucket compression remains on the computation track of v507.

The construction is syntactically natural under quotient reduction: reduce
the 44 leaves and actor words and the same SLP reduces.  It does **not** prove
that the grade-two coefficient choice is a legal correction at every finer
level, nor that the universal Taylor remainders have same-owner preimages.
Those are exactly the separate A4 `PHYSICAL-JET-SATURATION` hypotheses in
v504.  V508 closes only the finite MEMBER source-to-literal compiler after
its three actual parent receipts exist.

```text
P1 NODE TO ORDERED LITERAL SLP:                 PAPER CONSTRUCTION
COEFFICIENT TWO AS LITERAL INVERSE:             PAPER CONSTRUCTION
CONNECTION/ORBIT ROW TO SAME OWNER WORD:         PAPER CONSTRUCTION
TARGETED MEMBER TO EXPLICIT DELTA_C2:            CONDITIONAL PAPER THEOREM
BUCKET REPRESENTATIVE USED AS SOURCE:            NO
ACTUAL P1 PARENT:                                RUNNING
ACTUAL FRESH RHO2 PARENT:                        RUNNING
ACTUAL TARGETED GRADE2 MEMBER:                   NOT RUN
ALL-REFINEMENT SAME-OWNER SATURATION:            OPEN A4 GATE
GRADE 3--6 / ORDER 54432 / A0:                   OPEN
COMPATIBLE R07 LIFT / FAKE / IHARA:              NOT CLAIMED
verified=false
```

`R07_TARGETED_GRADE2_LITERAL_COMPILER_V508_PAPER_CANDIDATE`

# R07 targeted grade-two direct-relative literal compiler v518

Author: root Sol / 2026-09-04

Status: versioned repair of v508 under the Task785 audit, using v511 and
v516.  It gives a forward compiler from an accepted canonical P1 DAG and an
accepted targeted grade-two MEMBER ancestry to one ordered literal word in
the accumulated relative kernel.  It fixes the actor nesting order, fixes the
projector iteration order, separates the six source tags from the eleven
physical occurrence replays, and does not rename an ambient normal closure as
a preferred legal/formation owner.

The actual P1, fresh-rho2 and targeted MEMBER terminals remain pending.  The
normalized pair, eleven physical replays and any preferred formation/source
lane remain explicit acceptance gates.  This theorem does not prove
`PHYSICAL-JET-SATURATION`, a compatible R07 lift, fake or Ihara.
`verified=false`.

## 1. Fixed literal source and projector order

Let `F=F(x,y)` and let

\[
 \mathcal R=(r_1,\ldots,r_{44})
\]

be the exact compact-relator words in the authenticated literal dictionary.
At the marked first-rung quotient `F -> H`, put

\[
 U=\ker(F\to H)
   =\langle\!\langle r_1,\ldots,r_{44}\rangle\!\rangle_F. \tag{1.1}
\]

The equality in (1.1) is the Task540/580/v397 input used by v511.  For every
endpoint-one word `W`, define

\[
 W^{[0]}=1,
 \qquad W^{[1]}=W,
 \qquad W^{[2]}=W^{-1}.                                 \tag{1.2}
\]

Thus coefficient two in `F_3` is always a literal inverse.

The projector iteration order is the explicit array

```text
CHARACTER_LABELS = ((0,0),(0,1),(1,0),(1,1)).
```

For `e` in that order, let

```text
P_e       = PURE_Q1_WORDS[e],
c_a(e)    = source_character_sign(a,e).
```

With `Act_P(W)=P W P^{-1}`, define

\[
 \boxed{
 \operatorname {Proj}_a(W)
 =\prod_{e\in\mathrm{CHARACTER\_LABELS}}^{\longrightarrow}
   \operatorname {Act}_{P_e}(W)^{[c_a(e)]}.}            \tag{1.3}
\]

No dictionary iteration or sorted character list may replace this order.
Every factor in (1.3) is in `U` when `W` is, and the evaluated Fox row is the
registered full filtered character word-sum.  The literal factors themselves
are not declared to commute.

## 2. Forward P1 word recursion

For a canonical P1 node `j`, the authenticated recurrence is

\[
 b_j=\sigma_j\left(z_j-
       \sum_{(p,q)\in E_j}^{\longrightarrow}q b_p\right),
 \qquad p<j,
 \quad \sigma_j\in\{1,2\}.                             \tag{2.1}
\]

Construct its raw literal origin `Z_j` as follows.

1. A projected seed with seed `s` and character `a` is
   `Proj_a(r_s)`.
2. An actor origin with parent `p` and letter `t` is
   `Act_t(W_p)`.
3. A seed old-defect uses the projector belonging to the defect's recorded
   `lower_character`, followed by the recorded old reduction in its stored
   order.  A transition old-defect replaces the seed term by the recorded
   `Act_t(W_i)`.  If the new-block origin has character `a`, apply
   `Proj_a` once to that entire old-defect word.

Now put

\[
 \boxed{
 W_j=\left(
   Z_j\prod_{(p,q)\in E_j}^{\longrightarrow}W_p^{[-q]}
       \right)^{[\sigma_j]}.}                           \tag{2.2}
\]

All dependencies are prior-only, so (2.2) is one finite ordered SLP.  Its
source precision-one record is reconstructed from Task554.  Its source
degree-two record is the distinct 145,152-trit row in the canonical P1 cache.
Neither is inferred from a physical row.

### Proposition 2.1 (SIX-TAG SOURCE REPLAY)

Assume the Task554 parents and all 8,059 P1 instruction/cache records are
authenticated and the v483 precision-two raw-origin arithmetic is replayed.
Then the homogeneous source degree-two component of `W_j` is exactly the
145,152-trit P1 cache record paired with node `j`, and its filtered
precision-one truncation is exactly the distinct 96,776-trit Task554 row.
That ordered pair is the authenticated precision-two lift; neither component
is silently substituted for the other.

This proposition authenticates the four character blocks with six source
tags in each block.  It does **not** claim that the P1 cache contains the five
additional pentagon occurrence receipts.

#### Proof

Formula (1.3) gives the exact fixed-order projected seed and packet words;
literal conjugation gives the registered source actor.  The old-defect and
new-packet clauses keep every recorded reduction in order.  Applying the Fox
product, inverse and conjugation rules to (2.2) gives (2.1).  Induction on
`j` proves equality with the authenticated precision-two row, and truncation
commutes with every listed operation by v483.  QED.

By v511, every `W_j` lies in the same accumulated kernel `U`.  This is direct
relative source membership, not preferred formation membership.

## 3. Correct actor-word nesting

V474 registers, for an actor tuple

\[
 w=(t_1,\ldots,t_m),
 \qquad T[a,w]=T[a,t_1]\cdots T[a,t_m].                 \tag{3.1}
\]

If `Act_t` realizes `T[a,t]`, the literal action on a defect word `D` is

\[
 \boxed{
 \operatorname {Orb}_{a,o,w}
 =\operatorname {Act}_{t_1}\bigl(
   \operatorname {Act}_{t_2}(\cdots
   \operatorname {Act}_{t_m}(\operatorname {Proj}_a(D_o))
   \cdots)\bigr).}                                      \tag{3.2}
\]

Thus right extension `w -> w+t` appends `Act_t` at the **innermost** end.
For two noncommuting letters, (3.2) evaluates as `T[t_1]T[t_2]D`, whereas the
reversed nesting printed in v508 would evaluate as `T[t_2]T[t_1]D`.

Every implementation and checker must test one fixed noncommuting two-letter
path; equality on one-letter or commuting fixtures is insufficient.

## 4. Literal generators of the targeted physical image

The v474 image has two generator families.

### 4.1 Lower-dependent connection generators

For every accepted lower pivot, copy its exact offer, prior reductions and
normalizing scale to a word recurrence

\[
 U_j=\left(W_i
       \prod_p^{\longrightarrow}U_p^{[-q_{ip}]}
      \right)^{[\sigma_i]}.                             \tag{4.1}
\]

For a dependent offer, put

\[
 K_i=W_i\prod_p^{\longrightarrow}U_p^{[-q_{ip}]}.       \tag{4.2}
\]

The identical coefficient vector is used in the lower/auxiliary and
degree-two blocks.  Consequently the complete lower/auxiliary evaluation of
`K_i` is zero and its top physical evaluation is the registered connection
row, once the direct evaluator has replayed those equalities.

### 4.2 Orbit generators and physical pivots

Compile every raw orbit generator by (3.2), using the exact seed/transition
defect and actor tuple.  If a raw physical generator `G_j` is inserted after
ordered reductions against earlier physical pivots `S_p`, define

\[
 S_j=\left(G_j
       \prod_p^{\longrightarrow}S_p^{[-q_{jp}]}
      \right)^{[\sigma_j]}.                             \tag{4.3}
\]

Raw word descriptors remain distinct from normalized pivots.  If MEMBER
back-substitution returns canonical selected-pivot coefficients `a_j`, set

\[
 \boxed{
 \Delta C_2=prod_j^{\longrightarrow}S_j^{[a_j]}.}      \tag{4.4}
\]

All products use the emitted order; no coefficient collection is allowed at
the nonabelian word level.

## 5. From one MEMBER transcript to one common word

### Theorem 5.1 (TARGETED MEMBER DIRECT-RELATIVE COMPILER)

Assume:

1. accepted Task554 and canonical P1 parents, including all rows, literal
   origins, ordered reductions, scales, cache bytes and EOF;
2. an accepted fresh `rho2` with zero complete lower/auxiliary row;
3. an accepted v474 MEMBER transcript containing complete connection, orbit,
   actor-word, physical-reduction and back-substitution ancestry;
4. independent source replay of (1.3), (2.2), (3.2), and (4.1)--(4.4);
5. independent evaluation of the **same** `Delta C_2` word in all eleven
   typed slots, followed by the printed PB/hexagon/A.18 aggregation, giving
   zero lower/auxiliary value and top value `rho2`; and
6. direct replay of the two normalized exponent coordinates and every
   additional side/localization gate required by the selected lane.

Then (4.4) is one explicit ordered word satisfying

\[
 \boxed{
 \Delta C_2\in U,
 \qquad
 \mathcal E^{\rm phys}_{<2}(\Delta C_2)=0,
 \qquad
 \mathcal E^{\rm phys}_{2}(\Delta C_2)=\rho_2.}         \tag{5.1}
\]

At every finer marked quotient reducing to `H`, its value is in the relative
kernel.  If clause 6 returns normalized zero, it is in the direct normalized
source of v511.  A preferred formation-source conclusion requires its own
separate ancestry gate.

#### Proof

Proposition 2.1 assigns one word `W_j in U` to every P1 row.  Normality and
subgroup closure keep (3.2), (4.1), (4.2), (4.3) and (4.4) in `U`.  The
source and physical recurrences use the identical authenticated coefficients,
orders and scales.  Hence the independent eleven-slot replay in clause 5
gives the two physical equalities in (5.1), while clause 6 supplies the
remaining stated gates.  V511 Corollary 3.1 gives the finer relative-kernel
statement.  QED.

There is an equivalent source-cycle description.  Push every primitive
relator/actor coefficient forward through the same DAG to obtain one vector
`z in ker D_1`.  V516 Lemma 2.1 materializes `z` by the same conjugate/product
syntax, and v516 Proposition 3.1 gives a commutator-only exact-zero
materialization when the retained coefficient lies in `I M_H`.  This is a
forward coefficient expansion, never an inverse physical-row map.

## 6. Compatibility and exact limitation

Every constructor above is natural under marked quotient reduction.  A
compatible P1/MEMBER coefficient history therefore gives compatible
relation-module classes, and v516's compact coefficient-fibre argument gives
one compatible instruction history when all finite prefix fibres are
nonempty.  One first-rung MEMBER by itself does not assert those later fibres
are nonempty.  That uniform nonemptiness/constructor-closure premise remains
v504's actual `PHYSICAL-JET-SATURATION` gate.

The corrected receipt must keep separately:

1. 8,059 P1 source degree-two cache rows and Task554 truncations;
2. exact projector labels/order and raw P1 literal DAGs;
3. connection/orbit raw descriptors and the nonreversed actor tuples;
4. physical pivot reductions/scales and final MEMBER coefficients;
5. the direct accumulated-kernel and normalized-pair receipts; and
6. eleven direct evaluations of the one compiled word, of which only six
   source-tag components come from the P1 cache.

The resulting frontier is:

```text
V508 REVERSED ACTOR FORMULA:                    REPAIRED BY (3.2)
PROJECTOR ITERATION ORDER:                      FIXED BY (1.3)
P1 SIX SOURCE TAGS VS ELEVEN PHYSICAL SLOTS:    SEPARATED
AMBIENT NORMAL CLOSURE AS FULL LEGAL OWNER:     NOT CLAIMED
P1/MEMBER COEFFICIENTS -> ONE ORDERED SLP:      CONDITIONAL PAPER-CLOSED
DIRECT ACCUMULATED-RELATIVE SOURCE:             PAPER-CLOSED BY v511
NORMALIZED/SIDE/11-SLOT ACTUAL REPLAYS:         PENDING ACTUAL TERMINALS
PREFERRED FORMATION OWNER:                      SEPARATE GATE
PHYSICAL-JET-SATURATION:                        OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:             NOT CLAIMED
verified=false
```

`R07_TARGETED_GRADE2_DIRECT_RELATIVE_LITERAL_COMPILER_V518_CANDIDATE`

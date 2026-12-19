# R07 filtered source-Fox one-member Newton lift v503

Author: Sol / 2026-09-04

Status: versioned mathematical repair of v501 Theorem 4.1 and v502
Theorem 3.2 after independent Task762.  The missing single-factor term is
controlled by an explicit crossed-Fox induction on every normalized nested
commutator.  Ordered products, inverse coefficients, moving prefixes, and
completed sources are then treated without losing their old (J^d)-factor.
Consequently one compatible filtered same-owner ABI turns one full
path-bearing member into a coherent zero-residual value on every registered
relative pro-(3) refinement.  The ABI and initial member remain actual
finite gates; neither is inferred from an endpoint projection.  No compatible
R07 lift, fake certificate, or Ihara witness is declared.  `verified=false`.

## 1. Closed powers and the intrinsic actual image

Let (k=\mathbf F_3), let (Lambda) be a compact Hausdorff topological
(k)-algebra, and let (J\triangleleft\Lambda) be a closed two-sided ideal.
For every compact linearly topologized (Lambda)-module (M), use the
closed powers

\[
 J^dM=\overline{\operatorname{span}_k
 \{j_1\cdots j_dm:j_i\in J,\ m\in M\}}.                 \tag{1.1}
\]

Let (P) and (L_{\rm amb}) be Hausdorff linearly compact filtered
(k)-spaces with finite-dimensional finite quotients, let (P) carry the
closed (J)-adic filtration, and let

\[
 B:P\longrightarrow L_{\rm amb}                          \tag{1.2}
\]

be continuous and (Lambda)-linear.  Assume the ambient (J)-filtration
is separated:

\[
 \bigcap_{d\ge0}J^dL_{\rm amb}=0.                        \tag{1.3}
\]

Put

\[
 N=B(P),\qquad N_d=B(J^dP).                              \tag{1.4}
\]

### Lemma 1.1 (COMPLETE STRICT ACTUAL IMAGE)

The spaces (N,N_d) are closed,

\[
 \boxed{N_d=J^dN},                                      \tag{1.5}
\]

and (N\cong\varprojlim_dN/N_d).  Every grade
(N_d/N_{d+1}) is finite-dimensional and

\[
 B:J^dP\twoheadrightarrow N_d                            \tag{1.6}
\]

is strict.  Hence there is one continuous filtered (k)-linear section

\[
 s:N\longrightarrow P,\qquad Bs=1_N,
 \qquad s(N_d)\subseteq J^dP.                            \tag{1.7}
\]

#### Proof

Every (J^dP) is closed in compact (P), hence compact.  Its continuous
image in Hausdorff (L_{\rm amb}) is compact and closed.  Continuity and
(Lambda)-linearity give one inclusion in (1.5).  Conversely every
algebraic generator

\[
 j_1\cdots j_dB(p)=B(j_1\cdots j_dp)
\]

lies in the closed set (B(J^dP)), so that set contains the closed span
(1.1).  This proves (1.5).

The natural surjection

\[
 J^dP/J^{d+1}P\twoheadrightarrow N_d/N_{d+1}             \tag{1.8}
\]

gives finite-dimensional grades.  A compatible family of cosets in
(N/N_d) is a nested family of nonempty closed subsets of compact (N), so
it has nonempty intersection; (1.3) makes that intersection a singleton.
Thus (N\to\varprojlim N/N_d) is a continuous bijection from compact to
Hausdorff and hence a homeomorphism.  It is complete and separated for its
intrinsic filtration.  Equation (1.6) is the definition of (N_d), and
v357 Lemma 2.1 applied to this strict surjection gives (1.7).  No
(Lambda)-linear section is asserted.  \(\square\)

## 2. The typed filtered instruction owner

From now on specialize

\[
 P=P_C=\Lambda^r                                         \tag{2.1}
\]

to v369's free common-word source.  Let (P_{\rm tag}) be the completed
free occurrence-tagged instruction source before physical aggregation.  It
contains the entire normalized commutator materialization grammar and the
outer H1/H2/printed-A.18 product grammar, not only the associated-graded
values.  Give it the closed filtration ({\cal F}^dP_{\rm tag}) in which a
depth-(d) correction leaf retains its (J^dP_C) source label.

For every occurrence (o\in\{1,\ldots,11\}), retain a complete actor algebra
(Lambda_o), relative ideal (J_o), source module (P_o), continuous ring
map and semilinear source evaluator

\[
 \alpha_o:\Lambda\longrightarrow\Lambda_o,
 \qquad
 \rho_{o,*}:P_C\longrightarrow P_o,                     \tag{2.2}
\]

with

\[
 \boxed{
 \alpha_o(J)\subseteq J_o,
 \qquad
 \rho_{o,*}(\lambda m)=\alpha_o(\lambda)\rho_{o,*}(m).} \tag{2.3}
\]

Thus

\[
 \rho_{o,*}(J^dP_C)\subseteq J_o^dP_o.                  \tag{2.4}
\]

The underlying group substitution sends the relative lower exponent-(3)
central series into its occurrencewise counterpart.  Every fixed occurrence
prefix acts by a filtered unit.

The full-action same-owner ABI is a continuous filtered quotient

\[
 q:P_{\rm tag}\longrightarrow P_C,
 \qquad q({\cal F}^dP_{\rm tag})\subseteq J^dP_C,        \tag{2.5}
\]

such that, for every registered accumulated base (w), the exact tagged
evaluator, complete block aggregation, PB boundaries and localization factor
as

\[
 \boxed{
 \operatorname{Agg}_w\circ\operatorname{Ev}_{{\rm tag},w}=B_wq.} \tag{2.6}
\]

on positive filtered powers.  All maps commute with every registered
reduction.  On the finite full source this is precisely v392's
full-action descent and same-owner materialization; its relative divisor map
is typed only where it is defined:

\[
 \boxed{
 \Sigma_w|_{J^aP_C}=B_w|_{J^aP_C}\qquad(a\ge1).}        \tag{2.7}
\]

Equations (2.2)--(2.7) are called `FILTERED-SAME-OWNER`.  They retain all
occurrence-specific actions.  No common action on the eleven target
components is assumed.

## 3. One normalized commutator retains its leading Fox source

Let (P_{(1)}\supseteq P_{(2)}\supseteq\cdots) denote the occurrencewise
relative lower exponent-(3) central series.  We first record its group-ring
depth.

### Lemma 3.1 (LOWER-(3)-CENTRAL AUGMENTATION INCLUSION)

For every occurrence and (a\ge1),

\[
 \boxed{x\in P_{(a)}\Longrightarrow x-1\in J_o^a.}       \tag{3.1}
\]

#### Proof

The case (a=1) is the definition of the relative ideal.  If
(x-1\in J_o^a) and (p-1\in J_o), the exact group-ring commutator
expansion puts ([p,x]-1) in
(J_oJ_o^a+J_o^aJ_o\subseteq J_o^{a+1}).  In characteristic three,

\[
 x^3-1=(x-1)^3\in J_o^{3a}\subseteq J_o^{a+1}.           \tag{3.2}
\]

Products and closed generation preserve membership, proving the induction
for (P_{(a+1)}=\overline{P_{(a)}^3[P_{(a)},P_{(1)}]}).  \(\square\)

For a normalized source monomial

\[
 v=(p_d-1)\cdots(p_1-1)g e_i\in J^dP_C,                 \tag{3.3}
\]

let v369 materialize

\[
 m(v)=\partial_{p_d}\cdots\partial_{p_1}({}^g\bar a_i),
 \qquad \partial_p(x)=[p,x].                             \tag{3.4}
\]

The base-seed part of `FILTERED-SAME-OWNER` identifies, before aggregation,

\[
 \delta_o({}^g\bar a_i)=\rho_{o,*}(g e_i)               \tag{3.5}
\]

in the registered correction derivative; fixed actor paths have zero
derivative with respect to the correction leaf.

### Theorem 3.2 (FILTERED SOURCE-FOX CONGRUENCE)

For every normalized monomial (3.3) and every occurrence (o),

\[
 \boxed{
 \delta_o(m(v))-\rho_{o,*}(v)\in J_o^{d+1}P_o,}
 \qquad
 \delta_o(m(v))\in J_o^dP_o.                            \tag{3.6}
\]

#### Proof

For (d=0), (3.5) gives equality, hence (3.6).  Suppose the statement holds
at depth (a), write (x=m(v_a)\in P_{(a+1)}), and append one relative actor
(p).  Put

\[
 y=\partial_{\rho_o(p)}(\rho_o(x)).
\]

The exact crossed-Fox rule, with the actor path held fixed, gives

\[
 \delta_o(\partial_p x)
 -(\rho_o(p)-1)\delta_o(x)
 =(1-y)\delta_o(x).                                     \tag{3.7}
\]

By functoriality of the lower series,
(y\in P_{(a+2)}), so Lemma 3.1 gives
(1-y\in J_o^{a+2}).  The induction hypothesis gives
(delta_o(x)\in J_o^aP_o), and therefore the right side of (3.7) is in
(J_o^{a+2}P_o).  If
(delta_o(x)=\rho_{o,*}(v_a)+r_a) with
(r_a\in J_o^{a+1}P_o), semilinearity gives

\[
 (\rho_o(p)-1)r_a\in J_o^{a+2}P_o                       \tag{3.8}
\]

and

\[
 (\rho_o(p)-1)\rho_{o,*}(v_a)
 =\rho_{o,*}((p-1)v_a).                                  \tag{3.9}
\]

Equations (3.7)--(3.9) prove the depth-(a+1) congruence, while their terms
also put the new Fox value in (J_o^{a+1}P_o).  Induction proves (3.6).
\(\square\)

Coefficient (2=-1\in\mathbf F_3) is materialized by the inverse word.  If
(delta_o(c)-m\in J_o^{d+1}P_o), (delta_o(c)\in J_o^dP_o), and (c) is
relative, then

\[
 \delta_o(c^{-1})-(-m)
 =-c^{-1}(\delta_o(c)-m)+(1-c^{-1})m\in J_o^{d+1}P_o.     \tag{3.10}
\]

Thus the congruence is preserved with the exact inverse-slot order.

## 4. Ordered sums and completion retain one Fox ancestry

Let (t=\sum_{j=1}^sm_j) be a finite normalized expansion with every
(m_j\in J^dP_C), and let (x_j=m(m_j)^{\pm1}) be its coefficient-bearing
materializations in the registered factor order.  Put (c=\prod_jx_j).

### Lemma 4.1 (FINITE MATERIALIZATION REMAINDER)

For each occurrence,

\[
 \boxed{
 \delta_o(c)-\rho_{o,*}(t)\in J_o^{d+1}P_o.}             \tag{4.1}
\]

#### Proof

The exact identity, including the previously omitted single-factor terms,
is

\[
 \begin{aligned}
 \delta_o(x_1\cdots x_s)-\sum_j\rho_{o,*}(m_j)
  ={}&\sum_j\bigl(\delta_o(x_j)-\rho_{o,*}(m_j)\bigr)\\
   &+\sum_j(x_1\cdots x_{j-1}-1)\delta_o(x_j).
 \end{aligned}                                          \tag{4.2}
\]

The first line lies in (J_o^{d+1}P_o) by (3.6) and (3.10).  Every (x_j)
is relative, so every nonempty preceding prefix differs from one by an
element of (J_o); Theorem 3.2 gives
(delta_o(x_j)\in J_o^dP_o).  Hence the second line has the same required
depth.  \(\square\)

For a completed (t\in J^dP_C), do not choose an arbitrary point of v369's
additive-value fibre.  At finite registered prefix (n), let (Y_n(t)) be
the set of pairs

\[
 (c,r_{\rm tag})\in\mathscr D_C^d\times
 {cal F}^{d+1}P_{\rm tag}                               \tag{4.3}
\]

whose common-word value equals (	au(t)) through prefix (n), and whose
full tagged Fox difference from the linear source equals the evaluation of
(r_{\rm tag}) through prefix (n), in all eleven occurrences and the
complete outer grammar.

### Lemma 4.2 (COMPATIBLE JOINT FOX FIBRE)

Every (Y_n(t)) is nonempty and closed,
(Y_{n+1}(t)\subseteq Y_n(t)), and therefore

\[
 \boxed{\bigcap_nY_n(t)\ne\varnothing.}                  \tag{4.4}
\]

Any pair in (4.4) is one depth-(d) materialization together with one
compatible depth-(d+1) tagged source remainder.

#### Proof

Choose a finite normalized monomial expansion with the same source value in
the cumulative coefficient quotient through (n).  V369 supplies its
depth-(d) word, while Theorem 3.2, inverse identity (3.10), and Lemma 4.1
construct the tagged remainder.  Thus (Y_n(t)) is nonempty.  All defining
conditions are equalities in finite Hausdorff quotients, so the fibre is
closed.  Cumulative prefixes give the nesting.  Both factors of (4.3) are
compact, and ({\cal F}^{d+1}P_{\rm tag}) is closed; the finite-intersection
property proves (4.4).  \(\square\)

This construction selects only the pairs requested by the Newton recursion.
It does not construct a continuous nonlinear materialization section.

## 5. Exhaustive literal residual and transported bases

The frozen R07 residual is a finite instruction tree whose constructors are:
multiplication, inverse, conjugation by a fixed tagged actor, replacement of
a fixed prefix by its moving prefix, the normalized nested-commutator
materializer, and the eleven-occurrence H1/H2/printed-A.18 aggregation.

### Lemma 5.1 (NO UNLISTED NONLINEAR TERM)

Before aggregation, the exact residual difference minus its one-leaf linear
part is exhausted by:

1. the single-factor remainders in (3.6)/(3.10);
2. the ordered-prefix terms in the second line of (4.2); and
3. fixed-to-moving prefix terms

   \[
    (k_o(u)-1)\rho_{o,*}(t),\qquad k_o(u)-1\in J_o.       \tag{5.1}
   \]

At the depth-zero exceptional class-two coordinate, the remaining exact
aggregated self term is zero under v356's authenticated exponent-zero and
complete-path hypotheses.  At every positive Newton index all new-new terms
are already terms of (4.2); there is no separate ambient remainder family.

#### Proof

Induct on the displayed instruction tree.  Multiplication gives the crossed
product identity (4.2); inverse gives (3.10); a fixed conjugating actor is a
filtered unit and creates no depth by itself; changing that actor or prefix
subtracts its fixed value and gives (5.1).  The commutator constructor is
exactly (3.7), so its single-factor piece is (3.6).  These cases cover every
constructor before the frozen aggregation.  V356 is the exact registered
rewrite for the sole first class-two exception.  \(\square\)

For comparison with v266, at Newton index (d\ge1) the correction belongs to
(mathscr D_C^d\subseteq P_{(d+1)}).  Its lemma is applied with

\[
 r=d+1\ge2,\qquad 2r=2d+2\ge r+2=d+3.                  \tag{5.2}
\]

This is a consistent ambient check, but intrinsic actual-image membership
comes from Lemmas 4.1--5.1 and the filtered source owner, not from (5.2).

### Theorem 5.2 (INTRINSIC TRANSPORT AND REMAINDER CLOSURE)

Assume `FILTERED-SAME-OWNER` and the exact v356 first-layer hypotheses.  At
every base (w), every accumulated relative correction (u), and every
requested (t\in J^dP_C),

\[
 \boxed{
 T_{w,u}(J^dP_C)\subseteq B_w(J^{d+1}P_C),}              \tag{5.3}
\]

and one may choose the compatible joint materialization of Lemma 4.2 so that

\[
 \boxed{
 \epsilon_d(w,t)
 =\Phi(wc_d(t))-\Phi(w)-B_w(t)
 \in B_w(J^{d+1}P_C).}                                  \tag{5.4}
\]

#### Proof

Semilinearity (2.3)--(2.4) puts the right factor of (5.1) in
(J_o^dP_o); its displayed relative difference puts the product in
(J_o^{d+1}P_o).  The tagged source formula and filtered quotient (2.5),
followed by (2.6)--(2.7), express its aggregate as a value of
(B_w(J^{d+1}P_C)).  This proves (5.3).

For (5.4), use one pair from (4.4).  Lemma 5.1 exhausts the literal residual.
Each of its tagged terms lies in ({\cal F}^{d+1}P_{\rm tag}) by Theorem 3.2,
Lemma 4.1, or the preceding transport calculation.  The first exceptional
aggregate is zero by v356.  Equations (2.5)--(2.7) send the remaining tagged
source remainder to (B_w(J^{d+1}P_C)).  \(\square\)

## 6. One member gives every registered pro-(3) refinement

Fix (B=B_{w_0}) and the actual-image filtration (1.4).  Theorem 5.2 and the
Neumann argument of v501 Theorem 2.1 give, at every accumulated base,

\[
 B_w(J^dP_C)=N_d                                          \tag{6.1}
\]

and a filtered right inverse (s_w:N\to P_C).  Explicitly, if
(B_w=B+T_w), then

\[
 B_w=B(1+sT_w),\qquad
 s_w=(1+sT_w)^{-1}s.                                     \tag{6.2}
\]

### Theorem 6.1 (FILTERED SOURCE-FOX ONE-MEMBER NEWTON LIFT)

Assume:

1. `FILTERED-SAME-OWNER` and the exact v356 first-layer hypotheses;
2. the complete initial path-bearing residual satisfies

   \[
    \Phi(w_0)\in N=B(P_C);                               \tag{6.3}
   \]

3. v369's relative/commutator/side-gate typing and Cauchy conditions; and
4. continuity of the exact residual on the registered lane.

Then one fixed filtered section, its explicit Neumann transports (6.2), and
the compatible joint materializations of Lemma 4.2 construct a Cauchy
product (w_\infty) satisfying

\[
 \boxed{\Phi(w_\infty)=0}                                \tag{6.4}
\]

on every registered relative pro-(3) refinement.  At every finite window
the correction has an ordinary explicit commutator spelling.

#### Proof

Put (z_d=\Phi(w_d)).  From (6.3), (z_0\in N_0).  If
(z_d\in N_d), set

\[
 t_d=-s_{w_d}(z_d)\in J^dP_C.                            \tag{6.5}
\]

Then (B_{w_d}(t_d)=-z_d).  Theorem 5.2 supplies a joint materialization
whose exact remainder is in
(B_{w_d}(J^{d+1}P_C)=N_{d+1}), so
(z_{d+1}\in N_{d+1}).  Induction constructs the sequence.  The typed
depths make its product Cauchy.  For every fixed (e), all later residuals
lie in the closed set (N_e); continuity puts the limit in every (N_e).
Equation (1.3) and (N_e\subseteq J^eL_{\rm amb}) give
(igcap_eN_e=0), proving (6.4).  V369 supplies the finite commutator
spellings.  \(\square\)

Thus, conditional on one physical owner identity, no new membership solve
is required at each refinement:

\[
 \boxed{
 \text{one full path-bearing member}
 +\text{one compatible filtered same-owner ABI}
 \Longrightarrow
 \text{one coherent relative pro-3 lift}.}               \tag{6.6}
\]

## 7. Actual R07 boundary

The theorem has removed the abstract all-depth selector problem.  The actual
remaining pro-(3) gates are finite and distinct:

1. bind the accepted A0 result to one complete path-bearing initial member,
   not only its endpoint (ho_2);
2. replay the 8,059-row P1 canonical lift with its instruction ancestry;
3. authenticate v392's full-action, same-owner, filtered generator square on
   the actual A4 owner, including (2.2)--(2.7) and the exact v356 first layer.

The algebraic congruence (3.6) then supplies every depth automatically.  A
single endpoint computation still cannot authenticate the inverse-limit
owner.  Mixed-prime, perfect-core, settlement and final fake/Ihara steps stay
outside Theorem 6.1.

```text
CLOSED ACTUAL-IMAGE STRICTNESS:                    PAPER PROOF
NORMALIZED COMMUTATOR SOURCE-FOX CONGRUENCE:        PAPER PROOF
ORDERED/INVERSE/COMPLETED FOX ANCESTRY:             PAPER PROOF
TRANSPORT + NONLINEAR INTRINSIC IMAGE CLOSURE:      PAPER / SAME-OWNER CONDITIONAL
ONE MEMBER + SAME OWNER => ALL PRO-3 REFINEMENTS:   PAPER / ACTUAL GATES CONDITIONAL
FULL PATH-BEARING FIRST MEMBER:                     NOT YET ACCEPTED
P1 CANONICAL PATH REPLAY:                           IMPLEMENTATION/AUDIT ACTIVE
A4 FILTERED FULL-ACTION SAME-OWNER ABI:             NOT YET ACCEPTED
COMPATIBLE R07 LIFT / FAKE / IHARA:                 NOT DECLARED
```

`R07_FILTERED_SOURCE_FOX_ONE_MEMBER_NEWTON_LIFT_V503_PAPER_GRADE`

# R07 one-member actual-image Newton lift v501

Author: Sol / 2026-09-04

Status: paper theorem after v266, v356--v357, v369, v377,
v388--v389, v392, and v395--v397.  It isolates the precise route by which
one full path-bearing `MEMBER` can propagate to every relative pro-
\(3\) refinement.  The target is not enlarged to the whole ambient localized
module: it is the closed actual image of the one-common-word derivative.
On that image strictness is automatic, and the moving-base derivative is an
invertible filtration-raising perturbation.  If the same-owner Fox square
places every exact remainder one step deeper in that same image, one fixed
filtered section gives all subsequent corrections.

The theorem does **not** assert that the current endpoint A0 candidate is the
required full path-bearing member, and it does not authenticate the physical
same-owner square.  Those are the remaining finite/ABI gates.  No compatible
R07 lift, fake certificate, or Ihara witness is declared.
\(\mathtt{verified=false}\).

## 1. The actual image carries its own strict filtration

Let \(k=\mathbf F_3\).  Let \(\Lambda\) be a compact Hausdorff topological
\(k\)-algebra and let \(J\triangleleft\Lambda\) be a closed two-sided ideal.
Let \(P\) and \(L_{\rm amb}\) be compact Hausdorff, complete separated
linearly compact filtered \(k\)-spaces, with finite-dimensional graded pieces,
on which \(\Lambda\) acts continuously.  Assume that the filtration on \(P\) is the closed
\(J\)-adic filtration and that

\[
 B:P\longrightarrow L_{\rm amb}                         \tag{1.1}
\]

is continuous and \(\Lambda\)-linear.  Put

\[
 N:=B(P),\qquad N_d:=B(J^dP)\quad(d\geq0).               \tag{1.2}
\]

The symbol \(N\) denotes the actual image, not an independently generated
ambient correction module.

### Lemma 1.1 (CLOSED STRICT ACTUAL IMAGE)

The subspace \(N\) and every \(N_d\) are closed, and

\[
 \boxed{N_d=J^dN.}                                      \tag{1.3}
\]

If \(L_{\rm amb}\) is \(J\)-separated, then \(N\) is separated for this
filtration.  Consequently

\[
 \boxed{B:J^dP\twoheadrightarrow N_d}                   \tag{1.4}
\]

is a strict surjection at every depth by construction.  No leading
all-generator surjectivity test is needed for (1.4).

#### Proof

The image of a compact space in a Hausdorff space is compact and hence
closed, proving the first assertion.  Linearity gives
\(B(J^dP)\subseteq J^dB(P)\).  Conversely every algebraic generator

\[
 j_1\cdots j_d B(p)=B(j_1\cdots j_dp)
\]

belongs to \(B(J^dP)\).  The latter is closed, so it contains the closed
span of those generators, namely \(J^dN\).  This proves (1.3).

Moreover \(N_d\subseteq J^dL_{\rm amb}\).  Hence

\[
 \bigcap_dN_d\subseteq\bigcap_dJ^dL_{\rm amb}=0,
\]

which proves separatedness.  The quotient
\(N_d/N_{d+1}\) is an image of the finite-dimensional quotient
\(J^dP/J^{d+1}P\), so the actual-image filtration also has finite-dimensional
graded pieces.  Completeness follows from compact Hausdorff closedness.
Equation (1.4) is (1.2). \(\square\)

The point of Lemma 1.1 is not the tautological surjectivity at depth zero.
It is the equality of the entire intrinsic image filtration with the images
of the depth-filtered source.  This is exactly the property needed by a
Newton recursion.

### Lemma 1.2 (ONE FILTERED ACTUAL-IMAGE SECTION)

Under the hypotheses above there is a continuous filtered \(k\)-linear map

\[
 s:N\longrightarrow P,
 \qquad Bs=1_N,
 \qquad s(N_d)\subseteq J^dP.                            \tag{1.5}
\]

It need not be \(\Lambda\)-linear.

#### Proof

Lemma 1.1 makes \(B:P\twoheadrightarrow N\) a strict continuous
surjection of complete separated linearly compact filtered \(k\)-spaces
with finite-dimensional graded pieces.  Apply v357 Lemma 2.1. \(\square\)

With fixed ordered bases at the finite graded quotients, the compatible
pivot construction in the proof of v357 makes \(s\) a single reusable
selector.  Thus (1.5) is not a family of unrelated choices made afresh at
each finite window.

## 2. Moving bases do not change the actual image

Let \(B_u=B+T_u\) be the literal derivative after applying an accumulated
relative correction \(u\).  V357 gives the eleven-occurrence formula for
\(T_u\).  Here retain the stronger, actual-image-valued depth condition

\[
 \boxed{T_u(J^dP)\subseteq N_{d+1}\quad(d\geq0).}        \tag{2.1}
\]

This is weaker than identifying the eleven occurrence actions with one
common action.  It asks only that their physical aggregate be a one-step
deeper value of the same actual map.

### Theorem 2.1 (ACTUAL-IMAGE NEUMANN TRANSPORT)

Assume (2.1), and let \(s\) be (1.5).  Put

\[
 K_u=sT_u:P\longrightarrow JP.                           \tag{2.2}
\]

Then \(K_u(J^dP)\subseteq J^{d+1}P\), the Neumann series

\[
 V_u=(1+K_u)^{-1}=\sum_{m\geq0}(-K_u)^m                 \tag{2.3}
\]

converges, and

\[
 \boxed{
 B_u=B(1+K_u),\qquad
 B_u(J^dP)=N_d\quad(d\geq0).}                            \tag{2.4}
\]

with a filtered right inverse

\[
 \boxed{s_u=V_us:N\longrightarrow P,\qquad B_us_u=1_N.}\tag{2.5}
\]

#### Proof

By (2.1) and (1.5), \(K_u\) raises the filtration once.  Completeness and
separatedness therefore give (2.3).  Since \(Bs=1_N\) and
\(T_u(P)\subseteq N\),

\[
 BK_u=BsT_u=T_u.
\]

Thus \(B_u=B+T_u=B(1+K_u)\).  The endomorphism \(1+K_u\) is invertible
and preserves every \(J^dP\), as does its inverse.  Lemma 1.1 therefore
gives \(B_u(J^dP)=B(J^dP)=N_d\), proving (2.4), and right composition
with \(V_us\) proves (2.5).
\(\square\)

Hence a moving arithmetic base does not require another membership search.
Once (2.1) is known, all moving-base derivatives have exactly the same
actual image \(N\), and (2.5) is the relative analogue of the dihedral
homotopy sought in v395.

## 3. One full member implies the cofinal Newton recursion

Let \({\cal W}=w_0\mathscr Q_C\) be the registered relative pro-\(3\) lane,
and let

\[
 \Phi:{\cal W}\longrightarrow L_{\rm amb}               \tag{3.1}
\]

be the complete path-bearing H1/H2/printed-A.18 residual.  For
\(t\in J^dP\), let \(c_d(t)\) be a v369 depth-\(d\) materialization of its
cumulative one-common-word value.  Define the exact nonlinear error

\[
 \epsilon_d(w,t)=
 \Phi(wc_d(t))-\Phi(w)-B_w(t),                            \tag{3.2}
\]

where \(B_w\) is the literal derivative at \(w\).

The class-image closure condition is

\[
 \boxed{
 \epsilon_d(w,t)\in N_{d+1}
 \quad\text{for every pair }(w,t)\text{ requested by the recursion}.}
                                                               \tag{3.3}
\]

### Theorem 3.1 (ONE-MEMBER ACTUAL-IMAGE NEWTON LIFT)

Assume:

1. one complete initial residual, before any endpoint projection, satisfies

   \[
    \boxed{\Phi(w_0)\in N;}                               \tag{3.4}
   \]

2. every accumulated base satisfies the internal transport law (2.1);
3. every requested correction satisfies the exact image-closure law (3.3);
4. the v369 materializations lie at the stated depth, preserve the registered
   relative/commutator/side-gate typing, and their products are Cauchy; and
5. \(\Phi\) is continuous on the registered lane.

Then one fixed family of transported sections (2.5) recursively constructs
depth-\(d\) corrections whose product converges to a single compatible lane
value \(w_\infty\) with

\[
 \boxed{\Phi(w_\infty)=0.}                               \tag{3.5}
\]

At every finite registered window the value has an ordinary explicit
commutator spelling by v58/v98/v369.

#### Proof

Put \(w_0\) as given and \(z_d=\Phi(w_d)\).  We prove inductively that

\[
 z_d\in N_d.                                             \tag{3.6}
\]

For \(d=0\), this is (3.4).  Suppose (3.6) holds.  The filtered right
inverse at the current base gives

\[
 t_d=-s_{w_d}(z_d)\in J^dP,
 \qquad B_{w_d}(t_d)=-z_d.                               \tag{3.7}
\]

Set \(w_{d+1}=w_dc_d(t_d)\).  Equations (3.2), (3.3), and (3.7) give

\[
 z_{d+1}=z_d+B_{w_d}(t_d)+\epsilon_d(w_d,t_d)
          \in N_{d+1},                                  \tag{3.8}
\]

which proves the induction.  The corrections tend to one at their stated
depth, so their ordered product is Cauchy and converges by item 4.  By
continuity,

\[
 \Phi(w_\infty)\in\bigcap_dN_d=0
\]

using Lemma 1.1.  This is (3.5).  The finite spelling statement is the
materialization theorem cited in item 4. \(\square\)

This theorem uses one initial membership, not surjectivity onto all of
\(L_{\rm amb}\), all of \(L_{\rm reach}\), or every class in
\(\ker r_L\).  It also does not ask a fresh finite membership question at
each depth: after (3.3) is established structurally, the same section and
Neumann formula return every next correction.

## 4. The same-owner Fox square is exactly the closure mechanism

Condition (3.3) is not to be assumed from endpoint equality.  It has a
finite literal source.  Retain one path-bearing physical owner and require:

1. **full actual square:** the compatible inverse-limit version of v392
   Corollary 3.1 holds for the same full actor, complete boundaries,
   localization, eleven occurrences, signs, inverse slots, and printed
   factor order;
2. **no duplicate owner:** on every relative ideal power the path-bearing
   divisor evaluator is the restriction of the same map,

   \[
    \Sigma|_{J^aP}=B|_{J^aP};                            \tag{4.1}
   \]

3. **power-retaining Fox factorization:** after literal expansion of
   (3.2), every moving-prefix divisor and ordered-product cross divisor at
   stage \(d\) is represented by an element of \(J^{d+1}P\); and
4. **exceptional first layer:** the depth-one correction has zero exponent
   sums and the exact H1/H2/P class-two term is the one killed by v356;
   from later depths the new-new terms obey v266 Lemma 5.1.

### Theorem 4.1 (SAME-OWNER FOX CLOSURE)

Under clauses 1--4, (2.1) and (3.3) hold.  Consequently Theorem 3.1 applies
as soon as the one full initial membership (3.4) is supplied.

#### Proof

V357 writes every transported derivative difference as a sum of literal
moving-prefix terms.  A prefix ratio is relative, so its coefficient lies
in \(J\); multiplying a depth-\(d\) source value puts the retained source
divisor in \(J^{d+1}P\).  V388 Theorems 2.1 and 4.1 give the ordered
noncommutative factorization without exchanging actor paths.  Clause 2 maps
that divisor by the same \(B\), proving

\[
 T_u(J^dP)\subseteq B(J^{d+1}P)=N_{d+1}.
\]

This is (2.1).

Apply the exact crossed-Fox product rule to (3.2).  Every term with one new
correction and one moving prefix has the same one-extra-\(J\) factor just
used.  Every ordered cross term is primitive-generated by v388 Theorem 3.1.
Clause 3 retains its filtration power, and (4.1) sends it into
\(B(J^{d+1}P)=N_{d+1}\).  At the first exceptional class-two layer, clause
4 and v356 make the possible unaccounted self-quadratic term zero.  At later
layers, v266 gives depth at least \(2d\), which is at least \(d+1\), and
clause 3 retains its path-bearing factorization.  Summing the finitely many
literal occurrence terms proves (3.3). \(\square\)

The algebra in this proof is already supplied by v356, v357, and v388.
The remaining work is physical authentication of clauses 1--3 for one owner.
In particular, one must not replace clause 2 by equality after the endpoint
projection, and one must not silently identify occurrence-specific actions.

## 5. Exact effect on the v220 route

The implication now has the desired form

\[
 \boxed{
 \begin{array}{c}
 \text{one full path-bearing first MEMBER}\\
 +\ \text{one compatible same-owner filtered Fox square}
 \end{array}
 \Longrightarrow
 \text{one coherent relative pro-3 lift on all refinements}.}
                                                               \tag{5.1}
\]

It removes three stronger requirements from the witness-first lane:

1. no onto theorem for the whole ambient/localized target;
2. no independent `MEMBER` solve at every graded depth; and
3. no common coefficient action across the eleven occurrences.

The remaining actual R07 gates are finite and sharply separated:

1. **A0 / first member.**  Produce an accepted first correction and bind it
   to the complete path-bearing residual.  An endpoint-only \(\rho_2\) is a
   candidate input, not yet (3.4).
2. **P1 canonical lift.**  Replay the first member through the retained
   8,059-node occurrence DAG and exact checker provenance, so its path data
   are not reconstructed from an endpoint.
3. **A4 / physical square.**  Authenticate v392 full-action aggregation
   equivariance and materialization for the actual word-bearing seed roster.
4. **filtered no-duplicate-owner replay.**  Check the finite formulas of
   clauses 2--3 on the free seed basis and actor generators.  Module
   linearity and v388 then extend them to every depth; this is not one GHA
   search per refinement.
5. **outside the pro-3 lane.**  Mixed-prime, perfect-core, settlement, and
   final fake/Ihara implications remain separate.

Thus v501 advances the abstract A9 selector, but it does not change the
current actual counters until A0, P1, and the physical square return accepted
artifacts.

```text
CLOSED ACTUAL IMAGE N=B(P):                         PAPER PROOF
B:J^dP -> J^dN STRICT FOR EVERY d:                  PAPER PROOF
ONE FILTERED SECTION / MOVING-BASE NEUMANN FORMULA: PAPER PROOF
ONE MEMBER + IMAGE-CLOSED REMAINDERS => COFINAL:    PAPER PROOF
FOX SQUARE => IMAGE-CLOSED REMAINDERS:              PAPER / PHYSICAL ABI CONDITIONAL
FULL PATH-BEARING FIRST MEMBER:                     NOT YET ACCEPTED
P1 CANONICAL PATH REPLAY:                           GHA / PROVENANCE REPAIR ACTIVE
FULL-ACTION SAME-OWNER SQUARE:                      NOT AUTHENTICATED
COMPATIBLE RELATIVE PRO-3 LIFT:                     CONDITIONAL, NOT DECLARED
FAKE / IHARA WITNESS:                              NOT DECLARED
```

\(\mathtt{R07\_ONE\_MEMBER\_ACTUAL\_IMAGE\_NEWTON\_LIFT\_V501\_PAPER\_GRADE}\)

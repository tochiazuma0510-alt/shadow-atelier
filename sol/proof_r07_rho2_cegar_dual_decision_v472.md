# R07: residual-targeted primal/dual decision at grade two (v472)

Author: Sol / 2026-09-03

Status: candidate paper theorem following v451--v453 and v471.  It gives an
exact finite decision procedure for one accepted fresh grade-two residual
which may terminate before the complete grade-two correction image is
materialized.  It neither supplies the pending residual nor asserts that the
procedure is fast on the actual instance.  No grade, A0, COMMON, compatible
cofinal lift, fake, or Ihara conclusion is made.  `verified=false`.

## 1. Exact grade-two image in generator/action form

Put (k=\mathbf F_3) and let (P=k^{48384}) be the registered physical
grade-two row space.  For each of the four source Fourier characters
(a\in\widehat{C_2^2}), let

\[
 V_a=k^{36288},\qquad
 T_{a,t}:V_a\longrightarrow V_a
 \quad(t=x,x^{-1},y,y^{-1})                         \tag{1.1}
\]

be the exact coupled associated-grade actor maps.  All six monomials and all
occurrence tags remain inside (V_a).  Let (D_a\subset V_a) be the finite
ordered roster obtained by taking the (a)-slice of each of the exact
(44+4\cdot8059=32280) v451 defects.  By v453 these are the legal pure-grade
packets; no word projector is being replaced on a row with a nonzero lower
part.

Write

\[
 H_a=\operatorname{span}_k\{T_{a,w}d:
                  d\in D_a, w\in\{x^{\pm1},y^{\pm1}\}^{*}\}.       \tag{1.2}
\]

Here the word order in (T_{a,w}) is the registered left-action order, not
an abstract commutative monoid.  Let (B_a:V_a\to P) be the exact linear
occurrence/PB3/physical top map after the lower-zero gate.  Finally let
(C\subset P) be the finite ordered set of lower-dependent connection rows.
Each member of (C) retains the v451 lower-reduction coefficients, the scale
of every accepted lower pivot, and its lifted-(B_1) literal ancestry.

The target-independent grade-two correction image is precisely

\[
 M_2=\operatorname{span}_k\left(
       C\ \cup\ \bigcup_a B_a(H_a)\right).          \tag{1.3}
\]

Equation (1.3) is the generator/action form of the v451 lower-first physical
phase: (C) supplies the connections induced by the lifted old rows, and
the four (B_a(H_a)) supply all direct (H^{[2]}) images.  It is an input
contract which a concrete run must reconstruct from the authenticated
grade-one presentation; a declared `module_ready` label is not evidence for
(1.3).

## 2. A finite dual-orbit certificate

For a physical functional \(\lambda\in P^*\), put

\[
 u_a=B_a^*\lambda\in V_a^*,\qquad
 K_a(\lambda)=\operatorname{span}_k\{
            T_{a,w}^*u_a:w\in\{x^{\pm1},y^{\pm1}\}^{*}\}.          \tag{2.1}
\]

The adjoint word uses the order forced by
((T_{a,w}^*u)(d)=u(T_{a,w}d)).  An implementation records that order with
every orbit origin rather than recovering it from prose.

### Theorem 2.1 (dual-orbit annihilator criterion)

The following are equivalent.

1. \(\lambda(M_2)=0\).
2. \(\lambda(c)=0\) for every \(c\in C\), and, for every character (a),

   \[
       q(d)=0\quad\text{for all }q\in K_a(\lambda),\ d\in D_a.     \tag{2.2}
   \]

Moreover (2.2) has a finite certificate: start with (u_a), close a
deterministic echelon basis under the four maps (T_{a,t}^*), and stop when
every translate reduces to zero.  At most (dim V_a=36288) dual pivots are
accepted.

#### Proof

If (1) holds, it kills (C) and every
(B_aT_{a,w}d).  Therefore

\[
 (T_{a,w}^*B_a^*\lambda)(d)
     =\lambda(B_aT_{a,w}d)=0,
\]

and linearity gives (2).  Conversely, every spanning vector in (1.2) has
the form (T_{a,w}d).  Condition (2.2) kills its image under (B_a), and
the separate tests kill (C); equation (1.3) gives (1).

The ascending sequence obtained from (u_a) by adjoining its four adjoint
translates stabilizes in the finite space (V_a^*).  A normalized basis,
the reduction of each of its four translates, and all pairings with the
ordered roster (D_a) are therefore a finite independently replayable
certificate. \(\square\)

This theorem does not invoke a hidden primal-closure oracle.  It constructs
only the adjoint orbit forced by one proposed physical functional.  That
orbit can be much smaller than (H_a), although no uniform strict inequality
is claimed.

## 3. Counterexample-guided exact decision

Let (ho\in P) be the fresh residual supplied by an independently accepted
v471 consumer.  Maintain an explicitly generated list (S\subset M_2),
initially containing any desired subset of the finite connection rows (using
all of (C) first is permitted).  Repeat the following deterministic steps.

1. Solve over (k)

   \[
       \lambda(S)=0,\qquad \lambda(\rho)=1.          \tag{3.1}
   \]

   using the fixed coordinate/pivot order.
2. If (3.1) is inconsistent, extract from the same echelon transcript exact
   coefficients expressing (ho\) as a linear combination of (S), and
   return `MEMBER`.
3. Otherwise choose the canonical solution (lambda).  Test all omitted
   connection rows and construct the four finite adjoint closures
   (K_a(\lambda)) of Theorem 2.1.
4. If every connection and every pairing (2.2) vanishes, return
   `NONMEMBER` with (lambda) and the four closed dual-orbit transcripts.
5. On the first failure, emit the corresponding explicit primal row:

   - an omitted (c\in C), or
   - if (q=T_{a,w}^*B_a^*\lambda) and (q(d)\ne0),

     \[
          g=B_aT_{a,w}d\in M_2.                    \tag{3.2}
     \]

   Append (g), its character/defect/actor-word origin, and its literal
   instruction-tree ancestry to (S), then repeat.

### Theorem 3.1 (termination and exact dichotomy)

In exact arithmetic the procedure terminates after at most
(48384-\dim\operatorname{span}(S_0)+1) passes through step 1 and returns
exactly one of the two valid certificates

```text
MEMBER:    rho is an explicit literal-ancestry combination of rows in M2;
NONMEMBER: lambda(M2)=0 and lambda(rho)=1.
```

#### Proof

Every row appended in step 5 is outside the current span.  Indeed the current
(lambda) kills (S) by (3.1) but does not kill the appended row.  Hence
the rank of (S) rises strictly and can rise at most to (dim P=48384).

If (3.1) becomes inconsistent, elementary finite-dimensional duality gives
(ho\in\operatorname{span}(S)).  The augmented echelon reduction supplies
the coefficients, and every element of (S) has its explicit connection or
(3.2) origin in (M_2).  This is a MEMBER certificate, including a literal
correction instruction tree rather than only row membership.

If step 4 succeeds, Theorem 2.1 says that (lambda) kills (M_2), whereas
(3.1) says (lambda(ho)=1); hence (ho\notin M_2).  If it does not
succeed, step 5 supplies a strict rank increase.  Finite dimension proves
termination and excludes a third mathematical outcome. \(\square\)

Under a wall, memory, transcript, or iteration cap the implementation stops
`UNKNOWN_RESOURCE`.  It may not turn a partially explored dual orbit or an
unsuccessful search for (lambda) into NONMEMBER.

## 4. Why this can be smaller, and its honest worst case

The procedure is result-dependent in two independent ways.

- A MEMBER result stops as soon as a generated subspace contains (ho);
  no unused character orbit is materialized.
- A NONMEMBER result may be certified by one (lambda) whose four adjoint
  orbit dimensions are small, even when the primal (H_a) are large.

Thus it is genuinely different from first constructing all four (H_a) and
their entire physical image.  It generates a primal orbit row only when the
current separating functional exposes that row.

There is no worst-case speedup theorem.  Up to 48,384 outer refinements may
occur, and a failed candidate may have an adjoint orbit of dimension 36,288
in each character.  Naively recomputing those closures can be worse than the
full primal calculation.  A production engine should retain authenticated
counterexample rows, add all independent violations found in a pass, reuse
unchanged action tables, and impose a cap; these improve the result-dependent
case without changing Theorem 3.1.  A claim that the actual instance is fast
must come from measured (S)-ranks and dual-orbit dimensions.

Packed storage of one maximal physical row basis is at most

\[
       48384^2/4=585252864\text{ bytes},             \tag{4.1}
\]

and one maximal source-character dual basis is at most

\[
       36288^2/4=329204736\text{ bytes}.             \tag{4.2}
\]

The four dual closures should be processed one at a time.  Variable
reduction/origin transcripts require explicit durable byte caps; Python
pair lists are not covered by (4.1)--(4.2).

## 5. Exact implementation interface

This route does not consume a completed Task565 character closure or physical
module.  It needs only:

1. the authenticated v451 (B_1) presentation and literal roots;
2. a streaming constructor for every defect slice in the ordered (D_a);
3. exact forward and transpose actions (T_{a,t}), with paired canaries
   proving their adjoint identity on complete coupled rows;
4. exact (B_a) and (B_a^*), again with paired inner-product canaries;
5. the complete finite connection roster (C), reconstructed with every
   lower coefficient and normalization scale; and
6. the independently accepted Task623 (ho), coordinate order, and parent
   digests.

The arithmetic kernels in Task565 describe items 2--5, but its current
`module_ready` artifact is not an admissible shortcut.  Task568's false-rank
and forward-DAG holes concern its stored full closures and are bypassed when
those closures are never trusted.  Its shared-floor checker issue remains a
real independence obligation for items 2--5.  Its old MEMBER-join hole is
bypassed only because Task623 independently supplies and checks (ho).
Producer and checker must each replay (1.3), all action/map adjoint canaries,
and the certificate appropriate to the terminal result.

## 6. Claim boundary

```text
M2 GENERATOR/ACTION DECOMPOSITION:       INHERITED INPUT FROM V451; ACTUAL REPLAY REQUIRED
DUAL-ORBIT ANNIHILATOR CRITERION:        PAPER-CLOSED
TARGETED CEGAR MEMBER/NONMEMBER:         PAPER-CLOSED IN FINITE EXACT ARITHMETIC
UNIFORM SPEEDUP OVER FULL CLOSURE:       NOT CLAIMED
ACTUAL TASK623 RHO2:                     NOT YET PRODUCED
ACTUAL GRADE-TWO DECISION:               NOT RUN
REMAINING FIRST RUNG / ORDER 54432:      NOT COMPLETE
A0 / COMMON / COFINAL / FAKE / IHARA:   NOT DECLARED
verified:                                false
```

`R07_RHO2_CEGAR_DUAL_DECISION_V472_CANDIDATE`


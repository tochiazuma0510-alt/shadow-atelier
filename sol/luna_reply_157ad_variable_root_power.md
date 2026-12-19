# Luna reply 157ad - variable-root power compactness audit

Date: 2026-08-18  
Scope: independent paper-level audit. No implementation, GAP, git, push, or
GHA was used.

## Verdict

```text
VARIABLE-ROOT-KONIG-LEMMA = CONDITIONALLY VALID
MOVING-ROOT-POWER-RESET = CONDITIONAL SAFETY-GAME OPERATION
CHARACTERISTIC-3-REDUCTION = FINITELY DECIDABLE ONLY AFTER AUTHENTICATED TYPING
B4-B = UNKNOWN
```

Allowing the roof to vary does repair one bookkeeping obstruction: a power
need not preserve the previous roof element. It does not by itself provide a
valid child, a full A.18 obstruction law, or a cofinal profinite branch.

## 1. Variable roofs and Konig compactness

Let K_0 >= K_1 >= ... be a descending chain of typed finite-index B4
objects below M. For each j let T_j be the set of actual valid finite paths
through K_0,...,K_j. A path includes its finite shadow-object classes, the
actual reduction edges, and all conditions declared settled by that depth.
Each path has a roof value x(P) in X minus A.

The following is the exact compactness lemma.

> Assume every T_j is finite; truncation maps
> pi_j:T_(j+1) -> T_j are total actual reductions; validity is prefix-stable;
> x(pi_j(P)) = x(P), with x(P) outside A; and T_j is nonempty for every j
> in a cofinal tail. Then the tree of all paths T_j has an infinite branch.
> The branch has one fixed roof x in X minus A.

The proof is the ordinary finitely branching tree argument. A vertex at a
deeper level supplies all of its earlier prefixes, so every level of the
prefix tree is nonempty. Konig's lemma gives a compatible sequence
P_0 <- P_1 <- ... . Since truncation does not change the level-zero object,
the roof of every P_j on the branch is the same x. Thus allowing all outside
roots at each level does not make the eventual branch root vary: the finite
tree chooses one root and keeps it through its prefixes.

The premise in the question is insufficient if “a valid path at every
depth” means only unrelated terminal witnesses. It fails in any of these
forms:

* a deeper witness does not truncate to a valid earlier path;
* the path includes an arbitrary correction word or cochain, making the
  child relation infinite despite finite shadow groups;
* the parent relation is a separately chosen relation rather than the actual
  paper reduction;
* outside-ness or a side condition is imposed only at the terminal and is
  not inherited by prefixes; or
* nonempty levels are merely arbitrarily deep, with intervening empty levels.

The tree must use finite shadow-object classes and existentially quotient any
correction witnesses into a finite edge relation. This is the same distinction
made in the fixed-root compactness audit
(`sol/luna_reply_157n_power_compactness.md`, Verdict and sections 2-4) and
the repowered-prefix audit (`sol/luna_reply_157s_repowered_prefix_tree.md:65-116`).

For a profinite conclusion, the K_j must be typed finite-index normal B4
objects and the chain must be cofinal in the full isolated refinement poset,
not merely a pure-power or selected-prime subchain. The reduction maps must
be functorial, preserve source/object marking, settlement, charmingness and
onto data, and commute with finite intersections and isolatedization. A
branch through a restricted chain is only a restricted inverse-limit point;
Theorem 3.8 and Corollary 3.13 cannot promote it without the full cofinal
bridge. These are conditional hypotheses, not consequences of a finite roof
scan.

## 2. The moving operation on a whole prefix

Write a compatible prefix as P=(y_0,...,y_j), and let a=(a_0,...,a_j) be a
compatible arithmetic prefix at the same objects. The operation

    P  ->  (a P)^n
    (a P)_i = a_i y_i

is defined only when every product is a loop at its stated object and the
actual reduction maps carry a_(i+1) y_(i+1) to a_i y_i. Since reductions are
homomorphisms on settled isolated shadow groups,

    reduction((a_(i+1) y_(i+1))^n) = (a_i y_i)^n.

This algebraic commutation is not enough. The powered prefix must be
re-certified for all marked A.13-A.18 equations, five cofaces, source/target
typing, charming/heart, onto, representative independence, and every
already-settled relation. The arithmetic object a must be a compatible
prefix, not merely an element of A at the roof.

At the roof, a_0 in A and x outside A imply a_0 x outside A before powering:
if a_0 x were in A, then x=a_0^(-1)(a_0 x) would be in A. After powering,

    x' = (a_0 x)^n

must be checked; outside-ness is not generally power-stable.

If A is normal and X/A is C3, the quotient condition is exact:

    x' outside A  iff  n is not divisible by 3.

If A is nonnormal of index three, its faithful coset action has image S3 and
A is the stabilizer of the base coset. For y=a_0 x outside A, its coset
permutation is either a 3-cycle or a transposition moving the base point:

    3-cycle:       y^n outside A iff 3 does not divide n;
    transposition: y^n outside A iff n is odd.

These are only necessary coset tests. They do not certify the actual roof
word, the chief norm, or an A.18 child.

The moving operation removes the requirement n = 1 modulo ord(x) when the
only root condition is “the new roof is outside A.” It therefore avoids the
specific fixed-root calculation in which a crossed cocycle has

    beta(x^n) = beta(x)  for n = 1 modulo ord(x),

so a nonzero class cannot be killed by that power. It does not make the
class vanish automatically. The new element y=a_0 x has a new action and a
new defect beta(y), and the full obstruction must be evaluated there. If the
arithmetic prefix has zero defect, a crossed law may transport beta(x) to
beta(a_0 x), but this transport is an action isomorphism and need not turn a
nonzero class into zero. The subsequent exact power norm is the substantive
step. Reply 157y correctly labels this as an exact-norm safety game, not as a
formal reset theorem.

## 3. The obstruction law still required

At an elementary-abelian chief factor V=H/K, the obstruction cannot be just
the product of two hexagon residuals and one pentagon residual. The required
typed complex contains

    C0_gauge -> C1_generators -> C2_relations -> C3_syzygies,

with

    C2_relations = V_(3,14) + V_(3,15) + V_4.

The five A.18 cofaces must be typed on both H and K, and the pentagon entry
must be the literal five-coface derivative. All relation syzygies are needed
to prove that the defect is closed. Marking, onto/charming, representative
independence, source/object conditions, and compatibility with settled
prefixes must be cells of the same correction problem or be proved invariant
under the correction. This is the missing comparison recorded in
`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-213`.

For the moving reset, the strongest useful elementary statement is a full
cokernel crossed-cocycle law. If beta(y) is the class in the full quotient Q,
there must be an action Gamma_y on all three typed fibers and

    [beta(uv)] = [beta(u)] + Gamma_u [beta(v)],

including the coface and side-condition cells. Consequently

    [beta(y^n)] = (1 + Gamma_y + ... + Gamma_y^(n-1))[beta(y)].

An exact norm-zero edge requires this displayed expression to vanish, or an
explicit replay of the nonlinear correction. The shortcut p divides n is
valid only when the class is Gamma_y-fixed; nonsemisimple Jordan actions and
the literal pentagon cannot be discarded. Vanishing must be equivalent to an
allowed child over the powered terminal. These are precisely the additional
hypotheses isolated in `sol/luna_reply_157q_power_crt_absorption.md:55-168`.

For a finite path construction, the reset must be a safety-game edge:

    (current prefix, chief label) -> (new powered prefix, new outside roof)

with all future path labels retained. A norm candidate that enters A, fails
onto/charming, or has no compatible child is not an edge. The correct finite
fixed-point construction is the moving analogue of the W_r game in
`sol/luna_reply_157y_moving_power_norm.md:39-67`.

## 4. The residual characteristic-three lane

The conditional index-three transfer theorem of reply 157z removes a full
ordinary X-module obstruction whenever p is not 3. It says nothing at p=3:
cor res is multiplication by 3 and may be zero. If the typed comparison is
not established, even this reduction is unavailable.

### 4.1 Normal case: X/A = C3

Assume A is normal, Q=X/A=C3, the obstruction class is genuinely in
ordinary group cohomology, and use the Hochschild-Serre comparison for

    1 -> A -> X -> Q -> 1.

Put W=V^A. A class restricting to zero lies in the relative/kernel part of
the Hochschild-Serre filtration. For H1, the inflation term is exactly

    H1(Q,W) -> H1(X,V),

so H1(Q,W)=0 is a sufficient module condition for the relative H1
obstruction to vanish. For H2, the kernel of restriction also has the
possible H1(Q,H1(A,V)) filtration term. Therefore H2(Q,W)=0 alone is not a
general identification of the H2 kernel. A safe sufficient reduction is:

    H1(A,V)=0,
    H2(Q,W)=0,

plus vanishing of the relevant transgression/comparison kernel. Equivalently,
one may compute the relative cone directly and require its obstruction class
to be zero. Without these conditions, “relative to C3” is only a slogan.

For Q=<sigma> of order 3 in characteristic 3, the periodic resolution gives

    H1(Q,W) = ker(N) / (sigma-1)W,
    H2(Q,W) = W^Q / N W,
    N = 1 + sigma + sigma^2.

Thus the exact module tests are

    ker(N) = (sigma-1)W       for H1 vanishing,
    W^Q = N W                 for H2 vanishing.

In particular, a projective (equivalently free, for the p-group C3) W is a
sufficient condition for positive-degree vanishing. The trivial nonzero
module fails both tests in characteristic 3: N=0, so both H1 and H2 are
nonzero. This is why the index-three transfer result leaves a real residue.

### 4.2 Nonnormal case: coset quotient S3 and stabilizer C2

If A is nonnormal of index three, let B=core_X(A). The coset action gives
X/B ~= S3 and A/B ~= C2. Reduction to the pair (S3,C2) is legitimate only
when the coefficient module and the typed obstruction factor through this
quotient, or when an independent inflation/restriction comparison proves
that the B-kernel contributes no cohomology. An arbitrary X-module with
nontrivial B-action cannot be replaced by an S3-module.

For an authenticated S3-module W over F3, C2 has invertible order, so
H^q(C2,W)=0 for q>0. With C3 normal in S3, Hochschild-Serre gives

    H^r(S3,W) ~= H^r(C3,W)^(C2),

where C2 acts by inversion on C3 and by its given coefficient action. Hence

    H1(S3,W) = (ker(N)/(sigma-1)W)^(C2),
    H2(S3,W) = (W^C3/NW)^(C2).

For the relative pair (S3,C2), the long exact sequence gives, in degrees at
least two,

    H2(S3,C2;W) ~= H2(S3,W),

because H1(C2,W)=0. In degree one it gives

    0 -> coker(W^S3 -> W^C2) -> H1(S3,C2;W)
       -> H1(S3,W) -> 0.

Therefore sufficient and essentially exact module tests for relative H1/H2
vanishing are

    W^C2 = W^S3 and H1(S3,W)=0,
    H2(S3,W)=0,

with the displayed identifications authenticated. Projectivity of W as an
F3S3-module forces the positive-degree H1/H2 terms to vanish, but the
degree-one relative invariant condition W^C2=W^S3 remains necessary.

### 4.3 Finite decidability

Once X, A (or B), V, all action matrices, and the typed comparison are
authenticated, the elementary characteristic-three lane is finite linear
algebra. Compute V^A or V^B, the C3 operator sigma, N, kernels and images,
the C2 fixed spaces, and the relevant transgression/relative-cone matrices
over F3. One can then decide whether the particular obstruction class is
zero even when the whole H1/H2 group is nonzero.

This computation decides only the authenticated elementary module lane. It
does not decide the missing nonlinear S^t factors, the existence of the full
A.18 complex, arithmetic prefix compatibility, cofinality, or B4-B.

## 5. Final impact

The moving-root proposal is a valid conditional repair of the fixed-root
power paradox. It removes the old congruence n = 1 modulo ord(x) as a root
condition, replacing it with an exact outside-membership test for
(a_0 x)^n. A variable-root all-valid-path tree still yields an infinite
branch with one fixed outside root, but only under finite actual path sets,
prefix stability, typed isolated/cofinal reductions, and a reset edge that
replays the full obstruction and side conditions.

The characteristic-three remainder can sometimes be reduced to finite
relative C3 or (S3,C2) module calculations, with the conditions above. No
actual D972 action module, arithmetic subgroup, or full typed comparison is
supplied here. Therefore the exact terminal ruling is:

```text
CONDITIONAL: VARIABLE-ROOT-POWER-COMPACTNESS
CHAR-3: FINITE-MODULE TEST AVAILABLE ONLY AFTER AUTHENTICATION
NONABELIAN/COFINAL/TYPED GATES: OPEN
B4-B: UNKNOWN
```

# Task 157s - repowered-prefix compactness adjudication

## Verdict: CONDITIONAL_PASS

The objection removes the need to freeze every previously settled image, but
only after the prefix tree is made from actual finite-stage shadow objects and
the chief-step absorption statement is quantified over the *repowered*
terminal.  At isolated objects the componentwise power and the reduction
maps are well defined and commute, and an all-valid-path tree is finitely
branching.  What does not follow from the CRT congruence alone is that a
CRT-killed residual produces a valid child over the powered terminal.  That is
the full typed A.18 crossed-cocycle/extension hypothesis already identified in
157q.  The result is therefore a conditional compactness theorem, not a
B4-B conclusion.

## 1. What is valid at an isolated object

The paper's charming GT-shadows form a groupoid: Proposition 2.22, p.27,
proves closure under composition and inverses (local text
`papers/txt/2008.00066-what-are-gt-shadows.txt:2201-2233`).  Definition 3.2,
p.29, says that a settled shadow has source equal to its object and that an
isolated object has every shadow settled (local text `:2312-2324`).  Hence, at
an isolated object K, every element of `GT^heart(K)` is an automorphism of K.
Its nth power is therefore an ordinary groupoid composition, not an attempted
power of a morphism with mismatched source and target.

Moreover, for isolated K <= N, the paper identifies the finite group
`GT^heart(K)` with the Main Line group and constructs a homomorphism
`ML(K) -> ML(N)`; Proposition 3.7, p.31, gives both the homomorphism and the
composition law (3.6)-(3.7), local text `:2445-2474`.  Consequently

    reduction(y^n) = reduction(y)^n.

This is the precise reason the old congruence
`n == 1 mod exponent(all previously settled images)` is not needed for the
compactness construction: one may replace every component of a *whole
compatible prefix* by its nth power, and all its reduction edges remain
edges.  The root remains the same provided its settled image x has order
dividing d and `n == 1 mod d`.

The closure assertions here are genuine finite-stage assertions.  Onto-ness
is preserved by composition, and charmingness is closed under composition and
inverses by Proposition 2.22.  Settlement is automatic at each isolated
stage.  Thus a powered prefix remains settled, charming, and onto, provided
all its components really lie in `GT^heart(K_j)` for fixed isolated objects.

There is an important boundary: a general groupoid arrow from K to K' does
not have a square, so it cannot be powered without first identifying it as a
loop.  Likewise, a settled shadow at a non-isolated target need not reduce to
a settled loop there.  The “fixed isolated object” condition is therefore a
mathematical hypothesis, not presentation terminology.  Without it,
componentwise powering is undefined or leaves the proposed vertex set.

## 2. The repowered-prefix construction

Let a depth-j node be an actual finite compatible path

    P = (y_0 at K_0, y_1 at K_1, ..., y_j at K_j)

whose adjacent edges are the paper reductions, whose root reduction is the
fixed D972 shadow x, and whose every vertex satisfies all declared shadow,
settlement, charming, onto, marking, and A.18 conditions through that depth.
For a positive integer n, define P^n componentwise.  The preceding section
shows that P^n is again a compatible path, and that its root is x whenever
`x^n = x`.

At the next chief step, however, the needed assertion is not merely that a
residual for P can be killed.  It must say:

    for every valid prefix P and every allowed n with
    n == 1 mod d and n == 0 mod p,
    the full typed obstruction of the powered terminal y_j^n vanishes
    in the full correction quotient, and an allowed child z exists with
    reduction(z) = y_j^n.

Call this the repowered extension property.  Under it, P^n followed by z is
an actual valid path of depth j+1 rooted at x.  Thus the construction gives a
node at every finite depth without requiring the depth-(j+1) path to extend
the particular path previously chosen at depth j.

The CRT calculation supports this property only with the hypotheses stated
in 157q.  In the elementary-abelian p case, the full A.18 obstruction must be
an equivariant crossed-cocycle class, fixed in the quotient by the terminal
action, and its vanishing must be equivalent to an allowed lower GT-shadow
lift.  The literal five-coface pentagon, both hexagons, marking, onto/charming
conditions, representative independence, and already-settled relations must
all be in the correction complex.  Then `n == 0 mod p` kills the fixed class,
while `n == 1 mod d` preserves x, provided `p` does not divide d.  These are
exactly the conditions and limitations recorded in
`sol/luna_reply_157q_power_crt_absorption.md:65-168,197-216,249-265`.

Equivariance and fixedness by themselves do not imply the power law.  Nor
does vanishing in an untyped product quotient imply existence of a child.
The 157q audit explicitly says that the actual A.18 residual has not yet been
proved to have the required crossed-cocycle law or to use the full deformation
obstruction (`sol/luna_reply_157q_power_crt_absorption.md:121-168`).  Thus the
repowered extension property must be assumed or separately proved at every
chief step.  Nonabelian chief factors and p dividing d remain outside this
elementary CRT argument.

## 3. The all-valid-path tree

Define T_j to be the set of all valid depth-j paths rooted at x, with paths
identified by their finite sequence of shadow objects (not by arbitrary
representatives or correction certificates).  Connect a depth-(j+1) path to
its length-j prefix.  This tree has the needed properties if the following
finite-stage contract is met:

1. Each K_j is a fixed typed isolated finite-index B4 object.
2. `GT^heart(K_j)` is used as the vertex set, so it is finite; this is the
   finite Main Line group in Proposition 3.7, p.31.
3. Validity is prefix-stable: truncating a valid path leaves all conditions
   whose depth has already been settled true.
4. The child relation is the actual reduction relation together with the
   full A.18/side-condition predicate, and the repowered extension property
   supplies at least one child at each step.

Under (1)-(4), each T_j is a subset of the finite product
`GT^heart(K_0) x ... x GT^heart(K_j)`, hence finite.  The tree is genuinely
finitely branching, and the repowered construction gives T_j nonempty for
every j.  König's lemma gives an infinite branch.  This is a valid repair of
the concern in 157q section 5: paths produced at different depths need not
extend the old selected path, because the tree contains *all* valid paths and
uses only prefix extension when extracting the final branch.  Compare the
earlier compactness criterion in `sol/luna_reply_157n_power_compactness.md`.

The finiteness qualification matters.  If a “path” includes an arbitrary
word, cochain, or correction witness rather than its finite shadow-object
class, there may be infinitely many children even though each shadow group is
finite.  One must existentially quotient the witnesses into a finite edge
relation, or prove the correction spaces finite.  A list of finite terminal
keys alone does not establish finite branching.

## 4. Why only the root congruence is enough here

The old stagewise method selected a new power while insisting that every
previous image remain literally unchanged.  That requires a congruence modulo
the exponent of all previous images and can conflict with the new
`n == 0 mod p` condition.  In the repowered tree, previous intermediate
images are allowed to change: they are replaced by their powers, and the
entire prefix is re-certified as a new path.  Reductions commute with this
replacement by Proposition 3.7, and the root is fixed by `n == 1 mod d`.

Therefore no additional “exponent of all previously settled images” appears
in the compactness theorem, **provided** the repowered extension property is
available for every terminal path encountered.  It is not legitimate to use
only a child certified over the old terminal: after powering, that child must
either be powered as part of the whole path or be newly constructed over the
powered terminal.  In the chief-absorption situation it is the latter
existence that the full power-cocycle/extension hypothesis supplies.

If only the D972 root is fixed but the power theorem is stated for one chosen
terminal, the argument still fails: the repowered prefix may land at a
different terminal for which no corrected child has been proved.  This is the
remaining obstruction, not a need to restore the old exponent congruence.

## 5. Corrected theorem and terminal impact

The economical corrected theorem is:

> Let K_0 >= K_1 >= ... be fixed typed isolated finite-index B4 objects and
> let x be a settled root image of order dividing d.  Suppose the finite
> shadow-object path sets are prefix-stable and use the paper's actual
> reductions.  Assume that at every chief step and for every valid prefix P,
> there is an n with `n == 1 mod d` (and, for an elementary-abelian p step,
> `n == 0 mod p` with p not dividing d) such that componentwise P^n is valid
> and the full typed A.18 crossed-cocycle obstruction at its terminal is
> killed, with vanishing equivalent to an allowed child over that powered
> terminal.  Then the all-valid-path tree has nodes at every depth and has an
> infinite compatible branch.  No congruence modulo the exponent of earlier
> intermediate images is required.

If the objects form a chain cofinal in the full isolated B4 refinement poset,
and the branch maps to a fixed `s` at the base M, Theorem 3.8 (p.33) and the
survival criterion of Corollary 3.13 (p.38) can identify that branch with a
genuine profinite GT lift of s.  The prior 157n audit correctly warns that
typing, cofinality, and all-depth fibers are separate premises
(`sol/luna_reply_157n_power_compactness.md`, Verdict and sections 2-4).

The current 157q record does not prove the full repowered extension property,
nor the nonabelian/p-dividing-d cases, nor the global D972/A-B coverage.
Thus the terminal ruling is:

    REPPOWERED-PREFIX COMPACTNESS = CONDITIONAL;
    B4-B = UNKNOWN.

No claim of a verified profinite element or B4 terminal is made.

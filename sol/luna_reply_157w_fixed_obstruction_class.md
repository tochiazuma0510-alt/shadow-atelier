# Task 157w - fixed obstruction class audit

## Verdict: CONDITIONAL_PASS

General obstruction theory does provide a useful sufficient route to
fixedness: if the shadow action is an inner/gauge action on the *entire typed
PaB deformation complex*, then its induced action on the obstruction
cohomology is the identity.  This is weaker than constructing a contracting
homotopy that makes the obstruction vanish, and could be cheaper.

That innerness is not established for a D972 GT-shadow.  The current action
is only an external action on the chief coefficient/cokernel; a crossed
1-cocycle need not be pointwise fixed, and the A.18 source does not provide
the typed complex, its syzygies, or an inner chain homotopy.  Wells/naturality
arguments help only after an independent automorphism of the whole extension
datum is supplied.  Thus fixedness is a valid conditional improvement for
the CRT game, but it does not currently promote any B4 claim.

## 1. A crossed cocycle is not self-fixed

Let (G=C_2=\{1,s\}), let (Q=\mathbf F_3), and let (s) act on Q by
(s\cdot q=-q).  Define the crossed 1-cocycle

    b(1) = 0,       b(s) = 1.

The only nontrivial cocycle check is

    b(s^2) = 0 = b(s) + s.b(s) = 1 + (-1).

But

    s.b(s) = -1 = 2 != 1 = b(s).

This is the smallest finite countermodel in the relevant sense: the group has
the smallest possible nontrivial order and Q is one-dimensional.  It shows
that the crossed-cocycle identity

    b(gh) = b(g) + g.b(h)

does not imply (g.b(g)=b(g)).  For an element of order r it gives a norm
condition ( (1+g+...+g^{r-1})b(g)=0), not invariance of (b(g)).  The
fixedness required by CRT is therefore an additional class-level hypothesis,
not a formal consequence of equivariance.

The example uses a class representative, but the same warning applies in an
arbitrary cokernel: replacing b by its class does not create invariance unless
the induced action on that quotient fixes the class.  In particular, a
residual triple that looks fixed in chosen coordinates is not enough.

## 2. Exact inner-invariance theorem

### Group cohomology form

Let G be a group, A a left G-module, and (u\in G).  Put

    alpha(g) = u^(-1) g u.

On inhomogeneous cochains use the coefficient-identified conjugation map

    (I_u c)(g_1,...,g_n)
      = u . c(u^(-1)g_1u,...,u^(-1)g_nu).

Then (I_u) is a cochain map and induces the identity on (H^n(G,A)) for
every n.

Proof.  Pullback by alpha gives the twisted module alpha^*A, on which g acts
as (u^(-1) g u).  The map

    eta_u: alpha^*A -> A,       a |-> u.a

is G-linear, since

    eta_u((u^(-1) g u).a) = g.(u.a).

Thus alpha^* is naturally isomorphic to the identity functor on G-modules.
The trivial module Z is fixed by alpha, so the induced endomorphism of

    H^n(G,A) = Ext^n_{Z G}(Z,A)

is the identity.  The same natural isomorphism is the usual bar-resolution
chain homotopy proof.  Notice what this theorem says: it fixes the
cohomology class after the coefficient identification eta_u.  It does not
say that a selected crossed-cocycle value b(u) is fixed; the C2/F3 example
above is consistent with the theorem.

### Typed deformation-complex form

The corresponding exact statement for a typed deformation complex is simpler
and is the one needed here.  Let

    C^0 -> C^1 -> C^2 -> C^3

be a genuine complex, let Phi_y be a chain map induced by y, and suppose
there is a degree-minus-one homotopy h with

    Phi_y - id = d h + h d.

For every closed obstruction omega in C^2,

    Phi_y(omega) - omega = d(h omega),

so ([Phi_y(omega)]=[omega]) in (H^2(C)).  A gauge/inner natural
transformation of the complete deformation problem is a sufficient source
of such an h.  This proves fixedness without constructing a contraction of
the whole complex and without proving that the class vanishes.

The weaker class-specific statement ([Phi_y(omega)]=[omega]) can of course
be assumed or proved directly; a homotopy of all cochains is sufficient, not
necessary.  Neither statement follows from an action on one coefficient
space alone.

## 3. What must be typed for the PaB obstruction

The local joint-cocycle audit gives the minimum shape

    C^0_gauge -> C^1_gen -> C^2_rel -> C^3_syzygy,

with

    C^2_rel = V_{3,14} plus V_{3,15} plus V_4.

The first two fibers are PB3 chief fibers and the last is a PB4 fiber.  The
actual A.13-A.15 words, all five A.18 cofaces, and the marked generator data
must be included.  The five cofaces must preserve both H and K on the PB3 and
PB4 sides before they induce maps on the chief fibers.  These are the exact
requirements in `sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-171`.

The class cannot be declared until the following are present:

1. the full allowed generator/marking correction space and its gauge quotient;
2. the Fox/Jacobian d1 for both hexagons and the literal five-coface
   pentagon, not an assumed order-five norm;
3. all relation syzygies, a genuine d2, and checks d2 d1 = 0 and d2 omega = 0;
4. the action of y on every typed fiber and on every coface, with d0, d1, d2
   and the side-condition cells equivariant; and
5. marking, onto-ness, charming/heart, representative-independence, and
   source/object conditions in both the class and the correction quotient.

The source's Theorem A.1 supplies relation generation, not the syzygies or a
contracting resolution.  The 152 audit therefore correctly says that, until
these data are supplied, the residual triple is only a product element and
not an H2 class (`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:173-213`).
The chief audit likewise records that A.18 and the inverse-image kernel
formula provide no common correction, defect cocycle, or homotopy
(`sol/luna_reply_152_b4_chief_obstruction_v2.md:69-127`).

For fixedness specifically, add one of the following independent gates:

* a typed chain homotopy (Phi_y\simeq id) as above;
* a proof that y is induced by an inner/gauge element of the complete PaB
  deformation object, including the coefficient identification; or
* a direct class-level replay proving ([Phi_y(omega_y)]=[omega_y]) in the
  full quotient.

The third gate is the minimum logically.  A proof that y merely acts on Q is
not a substitute for it.

## 4. Is a settled GT-shadow inner on this complex?

Not from the current definitions.  Definition 2.9 of the 2008 paper calls a
finite quotient pair a GT-shadow when the maps to the B4, B3, and B2 finite
quotients are onto (p.17; local text
`papers/txt/2008.00066-what-are-gt-shadows.txt:1316-1334`).  Settlement at an
isolated object identifies the source kernel with that object (Definition 3.2,
p.29; local text `:2312-2324`), and then the charming shadows form a finite
automorphism group (Proposition 3.7, p.31; local text `:2445-2474`).

This is enough to compose and power a settled shadow at a fixed isolated
object.  It is not enough to call its action inner on the typed PaB
deformation complex.  “Inner” in the cohomology theorem means that the
automorphism of the base group/operad is implemented by an element or a
gauge natural transformation, together with the prescribed action on every
coefficient and relation cell.  A finite GT-shadow is instead an onto
morphism of a truncated quotient; it is not supplied with an element of PaB
implementing conjugation on the full A.13-A.18 complex.

In particular, the action denoted Gamma_y in the CRT audits is presently an
external transport action on the typed chief cokernel.  To promote it to an
inner action one must exhibit a chain map on the PB3 and PB4 fibers, all five
A.18 cofaces, marking, and syzygies, and then an inner/gauge comparison with
the identity.  The A.18 table and homomorphism facts do not provide this
comparison.  The 152 record explicitly says that the source supplies the
five relation maps but no common correction complex or contraction
(`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:39-84,228-240`).

Thus the answer to the central question is:

    general inner-invariance theorem: YES;
    y is proved inner on the required typed PaB complex: NO;
    fixed obstruction class for the current D972 shadows: UNKNOWN.

This is a missing proof obligation, not a counterexample to inner
invariance.  The C2/F3 example only refutes the inference from crossed
cocycle to pointwise self-fixedness.

## 5. Wells and mapping-space naturality

The extension-class theorem often called the Wells map gives a useful exact
conditional statement.  For an abelian extension

    1 -> A -> E -> G -> 1

with class (e\in H^2(G,A)), a compatible pair

    (alpha in Aut(G), beta in Aut(A))

acts on (H^2(G,A)).  The pair is induced by an automorphism of E only if it
stabilizes e; conversely, under the standard compatibility hypotheses,
stabilizing e is the obstruction-theoretic condition for lifting the pair.
This is exactly useful when an automorphism of the *whole extension datum* is
already known: naturality then proves fixedness.

It cannot prove fixedness of the candidate lift without additional input.
In the present use, whether y lifts through the chief extension is what the
obstruction class is supposed to decide.  Saying “y has a lift, therefore it
preserves the extension class” assumes the conclusion.  A non-circular Wells
application would need an independently exhibited extension automorphism,
or an independently proved membership of y in the stabilizer/centralizer of
the full extension, including A.18 cofaces, marking, onto, and charming data.

The same distinction applies to a mapping-space obstruction theorem.  If the
lifting problem is represented by a homotopy fiber and y is an actual
automorphism of the whole source-target diagram, fixing the base map up to a
specified coherent homotopy, naturality sends the obstruction of f to the
obstruction of y.f.  If y.f=f in that diagram, the class is fixed.  An action
on the coefficient fiber Q, without an action on the complete diagram and
its homotopies, gives no such conclusion.  No such coherent PaB/A.18 action
is in the current record.

## 6. CRT impact if fixedness is proved

Suppose the full typed class is now constructed and y supplies the crossed
power law

    [beta(y^n)] = (1 + Gamma_y + ... + Gamma_y^(n-1))[beta(y)].

If the class is fixed by Gamma_y, this becomes

    [beta(y^n)] = n [beta(y)].

For an elementary-abelian p-chief factor, choose

    n == 1 mod d,       n == 0 mod p,

where d is an order multiple of the settled root image and p does not divide
d.  The root image is unchanged and the obstruction class vanishes.  If the
full quotient has the property that class zero is equivalent to an allowed
child, the repowered-prefix tree of 157s no longer needs a congruence modulo
the exponent of all earlier intermediate images.  It still needs the child
extension, prefix, finite-branching, and cofinality gates.

Fixedness alone is not enough: the crossed power law, the full A.18 class, and
the equivalence between vanishing and a marked onto/charming child remain
separate requirements.  Nor does fixedness solve the joint correction problem
unless the class is actually in the full H2 quotient rather than an untyped
triple.

For p=2 or p=3, the same conditional CRT conclusion holds when p does not
divide d and the full linear chief complex exists.  If p divides d, the two
congruences are incompatible and fixedness gives no reset.  The exceptional
norm and joint-image issues in
`sol/luna_reply_152_b4_chief_obstruction_v2.md:129-137,215-230` remain.  For
nonabelian chief factors there is no additive H2 class to multiply by n; one
needs a nonlinear obstruction torsor/collection theorem, power stability, and
the same typed side conditions.

## Corrected conditional lemma and terminal ruling

> **Fixed-class CRT lemma.**  At a fixed typed isolated stage, construct the
> full A.13-A.15/A.18 obstruction class ([omega_y]\in H^2(C_y)), with all
> syzygies, gauge quotient, marking, onto/charming, representative, and
> coface conditions.  If y acts on this complex by a chain map whose induced
> action fixes ([omega_y]) (for example by an inner/gauge chain homotopy),
> and the full obstruction has the crossed power law, then for an
> elementary-abelian p-chief factor with p not dividing the root order d, a
> power satisfying `n == 1 mod d` and `n == 0 mod p` has zero obstruction.
> If zero is equivalent to a valid child over the powered terminal, the
> repowered-prefix tree has a node at the next depth.  No congruence fixing
> earlier intermediate images is needed.

The lemma is strictly weaker than a contracting homotopy: it asks for
class-level invariance, not H2-vanishing.  It is nevertheless not established
by the finite GT-shadow action in the current record.  The sound terminal
label is therefore

    FIXED-OBSTRUCTION-CLASS = CONDITIONAL;
    B4-B = UNKNOWN.

No claim of a verified obstruction class, profinite lift, or B4 terminal is
made.

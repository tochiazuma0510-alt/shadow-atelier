# Luna 152: D972 extra-C3 entanglement audit

Date: 2026-08-17

Scope: the proposed B4-B construction of a profinite GT element whose
K9 and N_S4 reductions violate the arithmetic order-3 relation.  No GAP
calculation or new implementation was used.

## Executive ruling

The construction does not presently go through.

* The roof Goursat count is a conditional PASS: if all three windows are
  isolated, the two reduction maps exist and the asserted factor saturation
  holds, the roof has the stated order 972 and its displayed common quotient
  has order 6.
* The claimed arithmetic order-3 "character" is not currently defined.
  An arithmetic order 324 count would produce an order-18 Goursat quotient,
  but order 18 alone does not make its order-3 kernel central, abelian, or
  a character of either factor.
* No source in the repository supplies a non-arithmetic C3-valued
  character of profinite GT, nor an element with the required finite
  mismatch.  Pro-p, prounipotent, Soule, and factor-local GT1 information
  do not supply such an element of the profinite group.
* A finite pair at the 972 roof would still need a compatible lift through
  every lower isolated refinement.  The primary GT-shadow sources explicitly
  make this an all-refinements condition.  Thus the final B4-B status is
  UNKNOWN, not a construction.

## 1. Exact factor maps and the type obstruction

Use the notation

    K9 = K^(9),       S4 = N_S4,       M = K9 intersection S4,
    G9 = GT(K9),      S  = GT(S4),     P  = GT(M).

When K9, S4, and M are isolated, the two maps needed by the proposed
argument are the reduction homomorphisms

    R9 : P -> G9,       RS : P -> S.

The roof map is

    R = (R9, RS) : P -> G9 x S.

The current canonical-roof record gives, conditionally on these maps and
the stated saturation, a fiber product

    P = G9 x_E S,       E = (Z/18)^x,       |E| = 6,

and hence |P| = 108*54/6 = 972.  The common quotient is the virtual
cyclotomic quotient.  Its map is represented by

    chi_vir(m,f) = 2m+1,

with finite reduction to (Z/18)^x.  Thus the visible order-3 quotient in
(Z/9)^x = C6 is already cyclotomic; it is not the proposed extra bit.

There is a prior type gate that is decisive here.  For an arbitrary window
N, the Ihara assignment a_N is only a set map to GT(N).  It is a group
homomorphism rho_N from G_Q only when N is isolated.  The records certify
K9 as isolated, but leave N_S4 and M unresolved.  Consequently rho_S4,
rho_M, their arithmetic fields, and their arithmetic images are not
defined at present.  In particular, the two arithmetic factor
homomorphisms required for the C3 argument cannot be written as
homomorphisms until ISO-S4 and ISO-M are proved.

If the type gate is later passed, the intended maps are

    rho9 : G_Q -> G9,       rhoS : G_Q -> S,       rhoM : G_Q -> P,

with naturality R9 rhoM = rho9 and RS rhoM = rhoS.  Put

    A9 = Im(rho9),  AS = Im(rhoS),  A = Im(rhoM).

These definitions, and only these definitions, permit an arithmetic
Goursat calculation.

## 2. What the order counts actually imply

Assume, in addition to the type gate, that the factor projections are onto,
that |A9| = 108 and |AS| = 54, and that |A| = 324.  Goursat then gives a
common quotient E_A with

    |E_A| = |A9|*|AS|/|A| = 18.

After fixing the two factor inclusions and the roof quotient, the inclusion
A <= P induces a surjection E_A -> E.  Its kernel has order 3.  This
statement is the complete consequence of the counts.  It does not say that
E_A is cyclic or abelian, and does not say that the kernel is central.
Even the map E_A -> E is not canonical before the factor maps and their
Goursat normal subgroups have been fixed.

Here is an explicit abstract countermodel to the stronger inference.  Let

    D = C3 semidirect C6,

where a generator of C6 acts on C3 by inversion through the parity map
C6 -> C2.  Then |D| = 18, the quotient q : D -> C6 has kernel C3, and
that kernel is noncentral.  Set

    G = D x C6,       S = D x C3.

Use q on the D factor to map both G and S onto C6.  Their roof fiber
product P has order 108*54/6 = 972.  The fiber product A over D, using the
projection to D on each factor, has order 108*54/18 = 324 and is contained
in P because both D-relations have the same q-image.  Thus exactly the
972/324 counts and the roof inclusion can occur with an order-3 kernel
which is noncentral.  There is then no automatic pair of factor characters
whose equality is the arithmetic relation.

If a separate theorem proves that E_A is abelian with central kernel, the
candidate missing data can be named.  Write chi_9 and chi_S for the
factor maps to E (after all choices are fixed).  One needs marked
homomorphisms

    lambda9 : ker(chi_9) -> C3,
    lambdaS : ker(chi_S) -> C3,

and a proof that A is exactly the subgroup in the cyclotomic fiber
satisfying the typed equality of these two values (with the appropriate
choice of lifts outside the kernels).  A roof pair with equal chi-values
but unequal lambda-values would then be a finite non-arithmetic witness.
Without centrality/abelianity and the marked maps, the phrase "extra C3
character" is not a mathematical object.

No such lambda9, lambdaS, or equality is present in the D972 ledger or in
the cited primary sources.

## 3. Why the proposed sources do not construct the mismatch

The virtual cyclotomic character only gives the common C6 quotient.  The
repository contains no theorem of the form

    Hom_cont(GT_hat_1, C3) = 0

and no theorem saying that every C3-valued character of profinite GT
factors through chi_vir.  Therefore it cannot rule out the proposed bit,
but it also cannot produce one.

The cited Guillot result GT_1(PSL(2, 2^s)) = 1 (hence the s=3 factor
case) is a factor-local result.  The records do not identify the full
group GT(N_S4), or its relevant kernel, with that finite PSL GT1 group.
It therefore does not imply that the N_S4 factor has no order-3 quotient.

Soule/Ihara kappa cocycles satisfy the usual cyclotomic-twisted cocycle
identity.  On the kernel of the cyclotomic character they yield arithmetic
Z_3 data, and reduction modulo 3 yields arithmetic C3 data.  The available
source does not extend this to a continuous homomorphism from the full
profinite GT kernel to C3.  In any case, an arithmetic-only character
cannot witness an element outside the arithmetic image: it would have to
be paired with a proof of its factor restriction and of nonzero mismatch.

Known GT/GT1 generators likewise do not provide the required two typed
factor reductions and their joint nonvanishing.  A separate finite
calculation of 972 shadows would establish neither arithmetic
nonmembership nor a global GT lift.

## 4. Profinite lift audit

The decisive primary checks were made against
papers/2405.11725-nonabelian-quotients-gt-elementary.pdf, printed
pages 1--3 (rendered locally as c3-2405p1-01.png, c3-2405-02.png, and
c3-2405-03.png).  They establish the following distinctions.

1. The Ihara map into the generalized profinite group is injective, while
   surjectivity is described as open/challenging.  The original profinite
   GT is a subgroup of the generalized group.
2. A finite shadow is obtained by reduction from a generalized profinite
   pair, but a shadow is called genuine only after it lies in the image of
   every reduction map from every lower finite-index object.
3. On the isolated Main Line, the inverse-limit object is the correct
   global object.  One finite target is only one coordinate of this
   inverse-limit condition.

The older primary source
papers/2008.00066-what-are-gt-shadows.pdf, printed page 43 (rendered
locally as c3-2008-43.png), still lists as Question 4.6 whether a natural
reduction map can fail to be onto, equivalently whether a charming shadow
can also be fake.  This is direct evidence that reduction-lifting through
all lower windows is not a free theorem.

A pro-p or prounipotent construction controls only one p-primary or
characteristic-zero completion.  To obtain an element of the profinite
GT, it must be promoted to compatible integral reductions at every prime,
with a common cyclotomic parameter and all mixed-prime relations.  No such
promotion theorem is cited here.  Even a compatible element of generalized
GT would still require membership in the original profinite GT subgroup
if the task is stated for original GT.

Therefore a finite roof mismatch, if found, is only a candidate until an
all-refinements compatible family (and the original-GT defining
conditions) is supplied.

## 5. Smallest named lemma and falsifiable finite contract

The smallest missing finite statement can be isolated as:

    C3-GOURSAT-CHARACTER.

It consists of the following jointly checkable clauses.

1. Prove ISO-S4 and ISO-M, and publish exact finite presentations/tables
   for G9, S, P together with R9 and RS.
2. Compute A9, AS, and A from explicit typed rho maps, not set-valued
   shadows.  Verify factor saturation and the orders 108, 54, and 324.
3. Compute the two Goursat quotients and the induced map E_A -> E.
   Verify |E_A|=18, surjectivity to E=C6, and centrality/abelianity of
   its order-3 kernel.
4. Publish explicit lambda9 and lambdaS, prove that they are
   homomorphisms, and prove the exact arithmetic graph equality.
5. Enumerate all 972 roof pairs, with chi and lambda labels, and exhibit
   one pair satisfying the roof relation but violating the arithmetic
   lambda equality.  Record its exact coordinates and prove it is outside
   A, rather than merely outside a guessed graph.
6. For a profinite conclusion, add a compatible lift certificate for every
   lower isolated refinement (and, if original GT rather than generalized
   GT is intended, the additional original-GT membership certificate).

Each failure has a falsifiable status:

    TYPE_UNAVAILABLE
    NO_EA_ORDER18
    EA_ORDER18_NONCENTRAL
    NO_MARKED_C3_CHARACTER
    C3_CHARACTER_NO_MISMATCH
    FINITE_MISMATCH_GLOBAL_LIFT_UNKNOWN
    GLOBAL_LIFT_CERTIFIED

The first five are finite/type outcomes.  Only GLOBAL_LIFT_CERTIFIED would
close the requested profinite construction; FINITE_MISMATCH_GLOBAL_LIFT_UNKNOWN
does not close B4-B.

## Final ruling

The current records define only the conditional roof factor maps and the
cyclotomic common quotient C6.  They do not define both arithmetic factor
homomorphisms, do not define the missing C3 character, and do not provide
an outside profinite element.  The 972 versus 324 count is consistent with
an extra order-3 quotient, but also with the explicit noncentral extension
above.  Hence the D972 extra-C3 constructive theorem attack is refuted as
currently stated; the mathematically correct B4-B status remains UNKNOWN.

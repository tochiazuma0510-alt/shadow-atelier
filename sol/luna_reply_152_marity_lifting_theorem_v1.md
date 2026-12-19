# M-arity lifting audit: C_M and the four face maps

Date: 2026-08-17

Scope: whether a finite 972 shadow at

    M = K9 intersection N_S4 normal in PB3,
    C_M = intersection_{i=1}^4 p_i^{-1}(M) normal in PB4

can be characterized by four reductions to GT(M), and whether a
categorical, projective, or cofinality theorem then produces a genuine
profinite GT element.

## Executive ruling

No theorem found eliminates the required compatibility and lifting
conditions.  The closest primary theorem is the Main Line theorem of
Dolgushev--Leschiner--Le, 2008, Theorem 3.8: the profinite generalized GT
group is the inverse limit of finite groups over all isolated PB4 windows.
This is a theorem about a compatible family; it is not a theorem that a
chosen finite shadow has a lift at every lower window.

Moreover, the proposed four reductions are not the reductions used to
define GT(C_M).  For a PB4 window N, the paper first forms the induced
PB3 subgroup

    N_PB3 =
      phi_123^{-1}(N) intersection phi_{12,3,4}^{-1}(N)
      intersection phi_{1,23,4}^{-1}(N)
      intersection phi_{1,2,34}^{-1}(N)
      intersection phi_234^{-1}(N),

using five coface maps (paper (2.4), printed p. 9).  A GT-shadow at N is a
pair modulo N_ord and N_PB3 satisfying the hexagons, pentagon, and technical
conditions.  The four deletion maps p_i: PB4 -> PB3 do not by themselves
give four maps GT(C_M) -> GT(M).

Thus the route from a 972 roof element to genuine profinite B remains
UNKNOWN.  The smallest missing results are a typed four-face descent lemma
and a uniform all-isolated-refinements lifting lemma.

## 1. What is typed, and what is not

Let p_i be the four strand-deletion maps PB4 -> PB3, with the remaining
three strands relabelled in order.  If M is normal in B3 and finite index,
then the core identity

    core_B4(p_4^{-1}(M)) = intersection_i p_i^{-1}(M) = C_M

is valid after the representative and conjugation identities for the p_i
are fixed.  This proves, conditionally on the exact M and p_i typing, that
C_M is normal, finite index, and contained in PB4.  It does not prove that
C_M is isolated in the B4 GT-shadow groupoid.

For an arbitrary N in NFI_PB4(B4), the paper's actual data are:

    N_PB3 = intersection over the five cofaces phi of phi^{-1}(N),
    N_PB2 = intersection over the four lower cofaces of phi^{-1}(N_PB3),
    N_ord = [PB2 : N_PB2].

The finite target set is represented by pairs

    (m modulo N_ord, f modulo N_PB3)

which satisfy the B4 hexagon and pentagon relations and the technical
conditions.  This is the definition of GT(N), not a product of four
copies of GT(M).  If N is isolated, GT(N) is the automorphism group of the
finite truncated operad quotient; otherwise it is only the relevant
shadow set/groupoid component.

For N=C_M, the equality N_PB3=M is an additional assertion.  It does not
follow from C_M=intersection p_i^{-1}(M): the five cofaces
PB3 -> PB4 are different maps from the four deletion maps PB4 -> PB3.
The current ledger has no proof of N_PB3(C_M)=M, and no proof that the
finite marked PB3 quotient used in the 972 scan is the induced subgroup
of a typed PB4 NFI window.

## 2. Why four reductions are not presently maps

The four quotient maps

    PB4/C_M -> PB3/M

exist as group maps because C_M is contained in every p_i^{-1}(M).
However, an element T of GT(C_M) is an automorphism of the truncated
operad quotient, not an arbitrary automorphism known to commute with each
p_i.  To define its i-th reduction, one needs both:

1. T must preserve the normal subgroup p_i^{-1}(M)/C_M in PB4/C_M; and
2. the induced map must descend through p_i to an automorphism of PB3/M
   which is a GT(M) shadow.

Neither condition follows from normality of C_M or from the core identity.
The paper's A.16--A.19 coface formulas prove that the coface maps are
homomorphisms and define the operadic quotient relations.  They do not
state that every finite GT(C_M) automorphism descends through the four
deletion quotients.

If one separately proves the following face-descent hypotheses:

    (FD1) C_M is a typed NFI_PB4(B4) window and is isolated;
    (FD2) N_PB3(C_M)=M and M is isolated;
    (FD3) every T in GT(C_M) preserves each p_i^{-1}(M)/C_M;
    (FD4) p_i T = T_i p_i for a T_i in GT(M),

then four maps delta_i:GT(C_M)->GT(M) are defined.  Their joint map is
injective because the four p_i jointly separate PB4/C_M.  Its image is
not all of GT(M)^4: it is the subgroup of quadruples that preserve the
embedded face system

    J_M = image(PB4/C_M -> (PB3/M)^4)

and satisfy all operadic overlap, coface, hexagon, and pentagon
relations.  A converse, namely that every such quadruple acts on the
truncated operad quotient, is a separate descent theorem.  No such
converse appears in the cited GT-shadow papers.

This is the exact usable form of the proposed characterization:

    GT(C_M) is identified with the operadic descent subgroup
    D_M <= GT(M)^4

only after (FD1)--(FD4) and the stated J_M/A.13--A.15 descent theorem are
proved.  Calling D_M the compatible fiber before proving these clauses is
not a well-typed assertion.

## 3. Primary literature: what it does prove

The decisive page-image checks were made in
papers/2008.00066-what-are-gt-shadows.pdf:

* printed p. 9, equation (2.4) and Proposition 2.2: the induced PB3
  subgroup uses five cofaces; it is finite-index normal in PB3;
* printed pp. 10--12, Proposition 2.4: these induced subgroups define a
  compatible truncated-operad equivalence relation;
* printed pp. 30--32, Corollary 3.5, Proposition 3.6, and Proposition 3.7:
  isolated PB4 windows are cofinal, intersections of isolated windows are
  isolated, and reduction gives a functor ML on isolated windows;
* printed pp. 36--37, Theorem 3.8: the map from profinite GT to
  lim(ML) is an isomorphism, and an element of the inverse limit is a
  family of finite automorphisms satisfying every lower reduction square.

The images used for the checks were the local temporary renders
marity-2008-09.png, marity-2008b-30.png, marity-2008b-31.png,
marity-2008b-36.png, and marity-2008b-37.png.  The page statements above
are the text of the displayed propositions, not an inference from the
finite 972 scan.

The same paper's Corollary 5.4 (and the corresponding Corollary 3.13 in
the B4 formulation) gives the genuine-shadow criterion: a target shadow
must lie in the image of every lower reduction map.  Cofinality permits
checking an appropriately typed isolated cofinal family, but it does not
make any one of those reduction maps onto.

The unresolved nature of this point is explicit in the same paper,
printed p. 43, Question 4.6: it asks whether a natural reduction map can
fail to be onto, equivalently whether a charming shadow can also be fake.
Therefore there is no categorical/projective theorem in that source
which turns a single finite roof element into a compatible family.

The closest independent result in the Desktop literature list is
Harbater--Schneps, Fundamental Groups of Moduli and the
Grothendieck--Teichmuller Group, S0002-9947(00)02347-3:

* printed p. 3141 (PDF p. 25), the maps q_i are defined for automorphisms
  of the full profinite K(0,n) by the equation q_i(F) p_i = p_i F;
* printed p. 3143 (PDF p. 27), Theorem 5, the maps between the full
  moduli outer-automorphism groups are isomorphisms only in the stated
  stable n >= 5 system, and the resulting system is identified with GT.

This is a genuine compatibility theorem for the full profinite moduli
system.  It does not assert that an arbitrary finite quotient PB3/M has
four descended automorphisms, nor that every finite automorphism of a
core quotient C_M lifts through all finite refinements.  In particular,
the n=5-to-n=4 statement has a prescribed image (the GT subgroup inside
the coarser group), not four independently arbitrary GT(M) values.

Fresse's Homotopy of Operads and Grothendieck--Teichmuller Groups concerns
pro-unipotent/rational homotopy automorphisms.  No finite profinite
relative-embedding or projectivity statement for the C_M fibers was found
there or in the Desktop literature list.  A pro-unipotent result would
also not by itself certify integral all-prime profinite compatibility.

## 4. Explicit countermodels to the two missing implications

### 4.1 Core does not imply four face descent

Let Q=C3, let B=Q^4, let p_i:B->Q be the coordinate projections, and
let M=1.  Then

    C_M = intersection_i ker(p_i) = 1,

so C_M is normal and the four quotient maps are perfectly defined.
Nevertheless Aut(B)=GL_4(F3) contains the shear

    (x1,x2,x3,x4) -> (x1+x2,x2,x3,x4).

This automorphism does not descend through p_1: p_1 after the shear
depends on x_2, so there is no map T_1:Q->Q with p_1 T=T_1 p_1.
Thus normality, finite index, a core intersection, and an embedding into
the product of four face quotients do not imply a map
Aut(B)->Aut(Q)^4.  In the GT setting, the missing replacement is exactly
(FD3)--(FD4), which must use the operadic equations and cannot be
inferred from the group-core identity.

### 4.2 Cofinality does not imply a nonempty lift fiber

Take a cofiltered finite system with target group G_0=C2, lower group
G_1=1, and reduction map G_1->G_0 the trivial map.  The nonidentity
element of G_0 has no lower lift.  Repeating G_1 below all later levels
gives a directed/cofinal finite system with a nonempty target and an
empty inverse-limit fiber over that target.

This elementary model is not claimed to be a GT shadow.  Its role is
logical: cofinality is an assertion about where to test, not an
assertion that every finite reduction map is surjective.  Question 4.6
shows that precisely this surjectivity issue is unresolved in the
nonabelian GT-shadow setting.

## 5. Smallest missing lemmas and a falsifiable contract

The face part can be named:

    M-ARITY-FACE-DESCENT.

It must prove (FD1)--(FD4), calculate N_PB3(C_M) and N_PB2(C_M), and
identify the image D_M inside GT(M)^4 by explicit A.13--A.15/A.18
relations.  In particular it must not replace the five coface relations
by four deletion maps without proving that replacement.

The global part can be named:

    M-ARITY-UNIFORM-LIFT.

For every isolated K <= C_M and every target shadow s in the typed
GT(C_M) image, it must provide a nonempty fiber

    X_K(s) = {t in GT(K) : R_{K,C_M}(t)=s},

natural under finite intersections.  A stronger and convenient version
is that every map R_{K,C_M} is onto on the relevant typed shadow class.
Together with the isolated cofinality theorem, compactness then gives a
compatible inverse-limit family and Theorem 3.8 gives a generalized
profinite GT element.  For original profinite GT rather than generalized
GT, the original defining subgroup conditions must also be retained.

A falsifiable finite/global contract is:

1. Publish the exact typed maps M, p_i, and C_M, and prove C_M is an
   NFI_PB4(B4) object.
2. Compute N_PB3(C_M), N_PB2(C_M), and N_ord; certify whether
   N_PB3(C_M)=M and whether C_M is isolated.
3. Enumerate all typed C_M shadows and independently check the four
   face-descent conditions and the five coface/pentagon relations.
4. For every registered isolated K below C_M, enumerate the source fiber
   X_K(s) for every selected 972 target s and record compatibility under
   intersections.
5. Only after steps 1--4 invoke Corollary 5.4/Theorem 3.8 for a global
   lift.

Use the following terminal statuses:

    CM_NOT_TYPED
    NPB3_NOT_M
    FACE_DESCENT_UNDEFINED
    FACE_IMAGE_NOT_SURJ
    CM_NOT_ISOLATED
    FINITE_TARGET_NO_SURVIVAL
    ALL_ISOLATED_SURVIVAL_CERTIFIED
    GLOBAL_B_CERTIFIED

The current evidence is at most CM_NOT_TYPED / FACE_DESCENT_UNDEFINED and
finite-target survival UNKNOWN.  A 972 roof enumeration alone cannot
advance it to GLOBAL_B_CERTIFIED.

## Final ruling

The literature supplies:

    isolated cofinality + Main Line inverse-limit characterization.

It does not supply:

    GT(C_M) -> GT(M)^4,
    surjectivity of those four maps, or
    nonempty compatible fibers through every lower isolated refinement.

The exact B4 construction must use the five coface-induced PB3
relations, and the four p_i route requires the new named lemma
M-ARITY-FACE-DESCENT.  Even after that lemma, M-ARITY-UNIFORM-LIFT is
still required to turn a finite 972 shadow into a genuine profinite
element.  Therefore B4-B remains UNKNOWN.

# Luna reply 152 - U(158) finite/global audit

Date: 2026-08-17
Scope: bounded theorem audit only; no GAP, workflow, or git operation.

## Assumption and verdict

Assume the strongest possible KBMAG receipt for the pinned 158-relator
object:

* U = F6/N is finite;
* the canonical map pi: U -> C2^5 has kernel K = C9^10, hence
  |U| = 32 * 9^10; and
* all 972 recorded roof-norm words are identity in U.

Call this package KB158. It still does not imply either:

1. U is a correctly typed quotient PB4/N for a normal subgroup N of B4,
   with N <= PB4, below the intended M; or
2. every prescribed automorphism/shadow at U lifts through every further
   finite B4 refinement.

The valid implication is only:

    KB158 + Type(U,M) + RoofBridge
      -> the selected 972 typed norm identities hold at this one finite window.

For global B4-B one still needs a typed cofinal/refinement-lifting theorem:

    Type(U,M) + r in GT-heart(M) + UOC(M,r)
      -> r survives every K <= M
      -> B4-B.

Here UOC(M,r) means nonempty compatible fibers and surjective transition maps
through a proved cofinal isolated family. It is not supplied by finiteness,
K = C9^10, or the 972 identities.

Therefore the B4-B-terminal line in
sol/luna_reply_152_b4_theorem_v3.md is semantically too strong. Its valid
replacement under the hypothetical receipt is:

    U_FINITE_C9^10_972_NORMS_ALLPASS (LOCAL CANDIDATE);
    GLOBAL B4-B UNKNOWN.

## (i) Why finite U is not automatically a typed B4-normal refinement

The 158 presentation is a six-generator coface candidate. To identify it with
PB4/N, the following independent gates are required:

1. The six-generator source must be proved to be the intended
   PB4/Z(PB4) presentation, including the center relation and marked Xij
   images.
2. The finite Q0 used in the 28 mapped relators must be the induced
   PB3/M_PB3, not merely a finite marked two-generator quotient.
3. The five rho orbits must be proved equal to the five A.18 coface images,
   with normal-closure equality.
4. The resulting kernel must be normal under the full B4 action, not only
   under the pure presentation or the one cyclic rho operator.
5. The target must satisfy the finite-index, isolated, onto, and marking
   conditions.

The numerical facts K = C9^10, |U| = 32 * 9^10, and 972 rows certify none of
these identifications. An order-five rho action is not invariance under all
braid generators or the full S4 action. An abelian Reidemeister-Schreier
kernel also does not identify the source with a named PB4 quotient.

This is exactly the gap recorded in
sol/luna_reply_152_b4_semantic_bridge.md: L1 (PB4 typing), L2
(finite-window/coface kernel), L3 (row typing), and L4 (norm-to-pentagon
bridge) precede any global conclusion. Even if KBMAG settles presentation
finiteness and all norms, these gates remain separate.

## What the primary finite-quotient results actually give

Dolgushev-Le-Lorenz, What are GT-shadows? (2008.00066), gives a family, not a
terminal finite object:

* Corollary 3.5, printed p.30, gives a cofinal subposet of isolated finite
  B4-normal objects.
* Proposition 3.7, printed pp.31-33, defines Main Line maps by composing an
  onto truncated-operad map at a finer object with the canonical quotient map
  to a coarser object. It does not assert these maps are onto.
* Theorem 3.8, printed p.34 and following proof, identifies profinite GT
  with the inverse limit of the entire Main Line functor, not with one finite
  U.
* Proposition 3.9, printed pp.33-34, constructs a characteristic
  finite-index subgroup by intersecting finitely many conjugates and then
  passes to an isolated subgroup below it. Characteristicness makes
  automorphisms descend to that quotient; it does not make automorphisms
  lift to every finer quotient.
* Question 4.6, printed p.43, explicitly asks whether some K <= N has a
  non-surjective map GT-heart(K) -> GT-heart(N), equivalently a charming fake
  shadow. Universal surjectivity is therefore not a formal consequence of
  the finite presentation.

The special dihedral result in 2405.11725, Theorem 4.4 printed p.19, proves
surjectivity only for explicit dihedral kernels K^(q) <= K^(n), by an
arithmetic parameter calculation. It does not cover arbitrary B4-normal
refinements or the U(158) window.

No local source supplies a characteristic-kernel theorem with the stronger
property requested here. The standard characteristic-core construction can
produce a cofinal family of characteristic finite-index subgroups for a
finitely generated residually finite source. Its conclusion is descent of
source automorphisms and cofinality of the family. It gives neither a single
finite quotient cofinal below M nor surjectivity of marked GT fibers.

## A single finite U cannot be cofinal below M

Let N be the kernel corresponding to finite U. If the singleton {N} were
cofinal among finite-index B4-normal kernels L <= M, kernel ordering would
require N <= L for every such L. Since B4 is residually finite, for every
nontrivial g in N choose a finite-index normal subgroup R of B4 with g not
in R. Then L = R intersect M is finite-index, B4-normal, satisfies L <= M,
and excludes g. Hence

    intersection over all L <= M of L = 1.

The alleged cofinal singleton would force N = 1, impossible for a finite
quotient of the infinite group B4. Thus one finite U cannot replace the
isolated cofinal family even before automorphism lifting is considered.

## Explicit finite counterexample to self-completing automorphism lifts

The following is an abstract finite embedding problem with exactly the stated
U invariants. It is not claimed to be a B4 quotient; it proves that those
invariants alone cannot imply the desired universal lift theorem.

Set

    U = C9^10 x C2^5,       K = C9^10 = ker(U -> C2^5).

Let V = F3^2 and let D = diag(-1,1) in GL2(3). Write e1,...,e5 for the
C2-generators of U. Define an action rho: U -> GL(V) by

    rho(e1) = D,     rho(ei) = I for i=2,...,5,
    rho(C9^10) = I.

Form the finite split extension

    1 -> V -> E = V semidirect_rho U -> U -> 1.

Let alpha in Aut(U) interchange e1 and e2, fixing K and the other C2
factors. There is no automorphism alpha_tilde of E with

    p alpha_tilde = alpha p.

Indeed, any such lift preserves V and induces some B in GL(V), so
equivariance forces

    B rho(e1) B^(-1) = rho(alpha(e1)) = rho(e2) = I,

which is impossible because D != I.

Now declare the 972 roof words to be identity words in U (or impose them as
relators in the fixed finite presentation). Then U is finite, has precisely
the stipulated C9^10 kernel, and all 972 roof norms are trivial, yet the
prescribed automorphism does not lift through the finite extension E. This is
the standard action/extension-class obstruction. Excluding this pattern in
the actual B4 category would require a new B4-specific equivariant extension
theorem.

## Correct semantic bridge

The semantic bridge has the following valid direction:

    typed U = PB4/N
    + r in GT-heart(N)
    + 972 norm identities at N
      -> the selected local pentagon/roof equations at N.

It does not give:

    local identities at N
      -> compatible r_K in GT-heart(K) for every K <= N.

For each refinement K <= N, one needs the nonempty fiber

    X_r(K) = {s in GT-heart(K) : R_KN(s) = r},

compatible transition maps, and either surjectivity of those maps or an
explicit compatible branch. Only then does finite-set compactness together
with Corollary 3.13 yield genuine/global survival.

## Final ruling

Under the hypothetical KBMAG receipt:

* the finite algebraic conclusion K = C9^10 and all 972 identities is
  meaningful and potentially closes a local U-window, after L1-L4;
* it does not prove U is a correctly typed B4-normal refinement;
* it does not make U characteristic, cofinal, or self-completing;
* characteristic-core results give descent and a cofinal family, not ascent
  through all refinements; and
* the explicit semidirect-product extension refutes the inference from finite
  U/all norms to universal automorphism lifting.

Therefore sol/luna_reply_152_b4_theorem_v3.md must not label this receipt
B4-B terminal. The strongest justified label is:

    LOCAL_U_FINITE_C9^10_AND_972_NORMS_ALLPASS;
    TYPING_AND_GLOBAL_UOC_UNKNOWN;
    B4-B UNKNOWN.


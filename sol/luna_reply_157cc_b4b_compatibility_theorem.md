# Luna reply 157cc: B4-B compatibility/cofinality theorem hunt

## Verdict

B4B_COMPATIBILITY_THEOREM_BLOCKED

I found the exact ordinary-B4 inverse-limit theorem and a short conditional
argument for the 325 gate, but not a theorem which supplies the missing
cofinal, typed, compatible family for the present roof. The available
all-972 family is cofinal only in the dihedral subsystem. Therefore a finite
all-pass receipt, or even an infinite all-pass receipt in that subsystem,
cannot yet be promoted to ordinary B4-B.

## 1. The finite 325 implication is valid, with explicit hypotheses

Let

    M       = the accepted isolated B4 object under study
    X       = ML(M),       |X| = 972
    A       = the arithmetic subgroup in X, |A| = 324
    R_K     = ML_{K,M}: ML(K) -> ML(M)  (K <= M isolated)
    I_K     = im(R_K).

The required finite statement is not a consequence of a raw representation
or of a power calculation. It is the following elementary group lemma:

    if A <= I_K <= X, and |I_K| >= 325,
    then I_K = X.

Indeed, I_K is a subgroup because R_K is a homomorphism, and

    [X:A] = 972/324 = 3.

Thus [I_K:A] divides 3. It is greater than 1 when |I_K| >= 325, so it
is 3 and I_K=X. This is the precise sense in which 325 complete finite
typed lifts force all 972 roof shadows into the finite image. The witnesses
must be distinct elements of the actual finite ML(K) object, with the full
ordinary B4 conditions and the canonical reduction R_K; raw Burau tuples,
powers, matrix images, or duplicate representatives do not establish this
premise. It also proves only a finite image assertion, not global
genuineness.

## 2. The primary compatibility theorem and the conditional compactness bridge

I checked the page images of the primary B4 paper
papers/2008.00066-what-are-gt-shadows.pdf (PDF pages 29--38).
The relevant statements are:

* Definition 3.2 and Proposition 3.3 (p.29) define isolated objects and
  produce an isolated refinement.
* Corollary 3.5 and Proposition 3.6 (p.30) say that isolated objects are
  cofinal in the full finite-index B4 poset and are closed under finite
  intersections.
* Proposition 3.7 (pp.31--32) defines the canonical homomorphisms
  ML_{K,N}: ML(K) -> ML(N) for K <= N, and gives the composition law
  ML_{N2,N3} o ML_{N1,N2} = ML_{N1,N3}.
* Theorem 3.8 (statement on p.33) identifies ordinary profinite
  widehat{GT} with the inverse limit of ML over the full isolated B4
  system.
* Proposition 3.11 (pp.36--37) gives the compatible diagram supplied by an
  ordinary widehat{GT} element.
* Definition 3.12 and Corollary 3.13 (p.38) state that a B4 shadow at N
  is genuine exactly when it survives into every finite-index refinement
  K <= N (with the survival map defined there).

These results do give a short self-contained conditional bridge. For a
nested family

    M >= K_1 >= K_2 >= ...

set, for fixed x in X,

    F_j(x) = { h in ML(K_j) : R_{K_j}(h) = x }.

Proposition 3.7 maps F_{j+1}(x) into F_j(x) and makes all finite
prefixes agree. If every F_j(x) is nonempty, the finite rooted tree of
compatible prefixes has a node at every depth; finite branching plus
Konig compactness gives an infinite compatible branch. If the K_j are
cofinal in the full isolated poset, the branch makes x survive into every
isolated K <= M (choose j with K_j <= K and reduce once more).
Corollary 3.13 then makes x genuine. Applying this for every x in X
would give the B4-B conclusion.

This also identifies the exact compatibility requirement. Adjacent
surjectivity of the fiber maps is stronger than necessary; nonempty exact
fibers at every level plus the actual functorial transition maps suffice.
But nonempty fibers at unrelated levels, or a list of different outside
roots at different depths, is not enough.

## 3. Why the current all-972 family does not close the theorem

The later project ledger records the repaired family (notation as accepted
there)

    n_s = lcm(36,1,...,s)
    D_s = K^(n_s) intersect N_{S4}
    X_s = D_s intersect W intersect K_2.

It has an all-972 image and compatible transitions for the dihedral
refinement subsystem. This is useful evidence for the finite gate, but it
does not satisfy the quantifier in Corollary 3.13. The ledger gives an
explicit isolated refinement outside that subsystem:

    N_5^cyc = ker(PB3 -> C5), with c mapped to a generator t,
    L       = M intersect N_5^cyc,
    c^2 notin L, while c^2 in X_s for every s.

Consequently no X_s is contained in L, so the X_s family is not
cofinal in the full isolated B4 refinement poset. This is a concrete
direction-of-inclusion counterexample, not merely an absence of an
enumeration. The accepted dihedral all-pass theorem (including the
accepted Conjecture 5.1 scope) only quantifies over the dihedral poset; it
does not quantify over this L or over arbitrary mixed, coupled, or
non-split B4 refinements.

The q5 finite Burau test does not repair this gap. Its finite image is an
auxiliary continuous quotient: a hypothetical ordinary widehat{GT} lift
would have zero pentagon defect there, so a nonzero defect is a one-way
obstruction, while zero defect merely passes this quotient. It is not a
typed PB4 refinement theorem and does not provide the all-refinement fibers
required for B.

## 4. Adversarial distinctions

* Discrete faithfulness. Faithfulness of a discrete action, or of one
  chosen finite representation, says that that action separates the points
  it sees. It does not say that its kernel family refines every finite-index
  normal subgroup, nor that a typed ML fiber is nonempty below every roof.

* Residual finiteness. Residual finiteness says that the intersection of
  all finite-index normal subgroups is trivial. It separates nonidentity
  elements using some finite quotient, but it does not make a named quotient
  family cofinal and does not produce compatible lifts of a prescribed
  shadow.

* Injectivity of profinite completion. Residual finiteness can make the
  map from a discrete source into its profinite completion injective. This
  is different from identifying widehat{GT} with the inverse limit over
  the present roofs. Theorem 3.8 uses the full isolated B4 ML system,
  not an arbitrary faithful or residually finite subfamily.

* Cofinality. With the subgroup order used here, a family F below
  M is cofinal only if

      for every isolated K <= M, some L in F satisfies L <= K.

  The displayed L and c^2 show that the present X_s family fails this
  condition.

* Surjectivity versus compatibility. I_{K_j}=X at each stage gives
  one preimage for each x at each stage. It becomes a profinite lift only
  after the preimages are in the canonical ML fibers, the transitions are
  the maps of Proposition 3.7, and the family is cofinal (or an equivalent
  full directed-system finite-intersection argument is supplied). A finite
  prefix, and even an infinite noncofinal chain, is not enough.

## 5. Smallest missing theorem/data

There are two equivalent minimal ways to close the B4-B bridge.

### Route A: global typed 325/LiftAbsorb

Prove, for every isolated K <= M, that the canonical exact map satisfies

    A <= im(ML_{K,M}) <= X,
    |im(ML_{K,M})| >= 325,

where the image is computed from complete, ordinary-B4 typed ML(K) data.
The arithmetic inclusion must be the actual arithmetic image (not merely a
324-element label set). The 325 lemma then gives
im(ML_{K,M})=X for every K; Theorem 3.8/Corollary 3.13 gives B immediately.

### Route B: cofinal chain plus uniform typed fibers

Construct a nested family K_j and prove both

    (Cof)   for every isolated K <= M, some j has K_j <= K;

    (Lift)  for every x in X and every j,
            F_{K_j}(x) is nonempty in the exact typed ML system,
            with the Proposition-3.7 transitions.

It is enough to replace Lift by a uniform 325 theorem at every K_j,
provided the hypotheses A <= im(R_{K_j}) are proved there. Then the
compactness argument in Section 2 supplies the compatible branch and
cofinality supplies survival into every refinement.

The smallest current counter-gap is therefore not a missing finite group
calculation. It is the conjunction of Cof for the full ordinary B4
poset and a typed, transition-stable Lift/LiftAbsorb statement for every
extension type that can occur below M (including the non-dihedral cyclic,
mixed, Goursat-coupled, non-split, and multistage types). The already
accepted dihedral all-972 chain proves neither part globally.

## 6. What a sound finite receipt would still have to contain

For any proposed replacement family, a finite receipt should bind, without
lossy relabelling:

1. the exact isolated normal-subgroup manifests for the stages and the
   inclusion maps;
2. complete finite ML(K_j) tables (or a proof-producing generator
   description), including the ordinary B4 pentagon/coface and charming
   conditions;
3. the canonical reduction tables and an independent check of their
   composition;
4. 325 distinct typed witnesses at each claimed stage, plus the fixed-root
   fiber/prefix edges if a particular outside x is being threaded; and
5. either a proof of full cofinality or a uniform extension theorem covering
   every omitted quotient type.

No finite receipt can certify item 5 merely by increasing its depth. Until
Cof plus Lift (or Route A) is proved, the primary theorem supplies a
conditional bridge only, and the correct status remains the marker above.

B4B_COMPATIBILITY_THEOREM_BLOCKED

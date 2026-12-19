# B4 normal-image shortcut: exact audit

Date: 2026-08-17  
Scope: the fixed window M = K^(9) ∩ N_S4, its isolated refinements, and
the conditional 972/324 fibre-product model. No local GAP or heavy
computation was used.

## Verdict

The proposed shortcut is not currently a theorem.

NORMAL_IMAGE_SHORTCUT = UNPROVED  
A_arith_NONNORMAL = UNKNOWN  
A_arith_UNIQUE = UNKNOWN  
P_M_NORMAL = UNKNOWN  
TERMINAL_B = NOT_REACHED

For isolated K ≤ M, the primary source proves that
R_(K,M): GT(K) → GT(M) is a group homomorphism. It does not prove that
Im R_(K,M) is normal, characteristic, or invariant under conjugation by
GT(M). The missing assertion is a lift/equivariance statement for target
automorphisms, and is essentially an additional form of surjectivity. The
same gap applies to the projection

P_M = PR_M(GT_hat_gen) ≤ GT(M).

The finite fibre-product counts do not repair it. They determine the ambient
candidate shape (conditionally), but not the conjugation action on the
arithmetic or reduction image.

There is one precise conditional implication useful for a future certificate:

> If X = GT(M) has order 972, A = A_arith ≤ X has order 324 and is
> nonnormal, A is contained in Im R_(K,M) for every isolated K ≤ M, and every
> such image is normal in X, then every R_(K,M) is onto. On a cofinal isolated
> family, Corollary 3.13 then makes every shadow at M genuine (subject to the
> existing genuine/global GT_hat_gen bridge).

The unproved premises are the normality of the images (and separately the
nonnormality and order of A).

## 1. What the groupoid formula actually gives

The original B4 paper defines isolatedness so that GT(M) is the automorphism
group of the single object M (Definition 3.2, text extract
papers/txt/2008.00066-what-are-gt-shadows.txt:2312-2330). For isolated K ≤ M,
Proposition 3.7 constructs the functor to finite groups and the reduction
homomorphism by

R_(K,M)(T) = P_(K,M) ∘ T,

where P_(K,M) is the canonical quotient of truncated operads. The proof uses
the factorisation of an onto T through the K-quotient and checks the
commutative square (3.9); see
papers/txt/2008.00066-what-are-gt-shadows.txt:2448-2505.

Nothing in that proof supplies, for an arbitrary b ∈ GT(M), an element
b_tilde ∈ GT(K) with

P_(K,M) b_tilde = b P_(K,M),

or even the weaker condition needed to conjugate an image element back into
the image. In fact, for a ∈ GT(K), normality would require

b R_(K,M)(a) b^(-1) ∈ R_(K,M)(GT(K))
for all a ∈ GT(K) and b ∈ GT(M).

This is a target-automorphism lifting/descent assertion. Isolatedness says
that maps with target K have source K; it does not say that every map with
target M lifts through K. This distinction is exactly why the paper defines
“survives into K” as membership in the image and states genuineness as
survival into every refinement (Definition 3.12 and Corollary 3.13,
papers/txt/2008.00066-what-are-gt-shadows.txt:3022-3030).

If M is not isolated, GT(M) has no natural group structure at all, so
“normal image” is not a well-typed assertion. The gentle-version paper makes
the same distinction explicitly: for an isolated target the arithmetic image
is a subgroup, while for a non-isolated target it is merely a subset and the
Ihara map is not a group homomorphism
(papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:235-293).

The original B4 paper also records the relevant empirical boundary rather
than a normality theorem: all selected reduction maps in its Section 4.2
were onto, while Question 4.6 explicitly asks whether a non-onto map exists
(`papers/txt/2008.00066-what-are-gt-shadows.txt:3482-3579`). Thus the
literature does not even supply a general surjectivity result from which
normality could be inferred.

## 2. A concrete fibre-product countermodel to the inference

The conditional roof model in
docs/notes/triad972_canonical_addendum_v2.md:47-105 is

X ≅ G₉ ×_E S,   |G₉| = 108, |S| = 54, |E| = 6,

with E identified there with (Z/18)^×. This uses factor saturation and the
roof count; those hypotheses are conditional, as recorded in
sol/luna_reply_152_b4_global_b.md:1340-1364.

Goursat determines the quotient data in this display, not the conjugacy
behaviour of an intermediate subgroup. The following two exact-order models
show that even the factor orders, common cyclic quotient, saturated
projections, and the 972/324 index data do not decide normality.

### Nonnormal model

Let G₀ = S₃ × C₃ and S₀ = S₃ × C₃. Map both groups to
C₂ × C₃ ≅ C₆ by (g,c) ↦ (sgn(g), c). Then

X₀ = G₀ ×_(C₆) S₀,   |X₀| = 18·18/6 = 54.

The diagonal subgroup
A₀ = { ((g,c),(g,c)) : g ∈ S₃, c ∈ C₃ }
has order 18, index 3, and projects onto both factors. It is not normal:
conjugating the diagonal element ((12,1),(12,1)) by ((1,1),((123),1))
(which belongs to X₀) gives ((12,1),((23),1)), which is not diagonal.

Set G = G₀ × C₆ and S = S₀ × C₃, with the extra factors ignored by the
maps to C₆. Then

X = G ×_(C₆) S ≅ X₀ × C₆ × C₃,
|G| = 108, |S| = 54, |X| = 972,

and A = A₀ × C₆ × C₃ has order 324, is subdirect, and is nonnormal.
Thus the exact numerical/fibre-product pattern used for M admits a
nonnormal order-324 subgroup.

### Normal model with the same numerical data

For contrast, take G₀ = S₀ = C₁₈, map both groups onto C₆ by reduction
modulo 6, and let A₀ be the diagonal C₁₈ in
X₀ = G₀ ×_(C₆) S₀. Here X₀ is abelian of order 54, and A₀ has order 18,
index 3, and is normal. Adding the same ignored C₆ and C₃ factors gives
|G| = 108, |S| = 54, |X| = 972, |A| = 324 with a normal order-324
subgroup.

These are structural countermodels, not claims about the actual two GT
factor groups. They establish the decisive audit point: an additional
calculation with the marked G₉ and S actions (or a theorem about them) is
required. The current Goursat note supplies neither such calculation nor
such theorem.

For an order-324 subgroup that is nonnormal, its normalizer is itself and it
has three distinct conjugates. Conversely, a proof that A_arith is the unique
subgroup of order 324 would make it characteristic, hence normal, and would
leave the P = A_arith branch possible. A unique conjugacy class is weaker
than uniqueness and does not imply normality.

## 3. Arithmetic subgroup and the SINGLE-BIT implication

The arithmetic naturality used by SINGLE-BIT is sound in the isolated setting:
the gentle paper records

R_(H,N)(GT_arith(H)) = GT_arith(N)

(papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:295-304).
Thus, once both objects are known to be isolated, the arithmetic subgroup is
contained in every reduction image. Equation (5) is an image/naturality
statement, not a conjugation-invariance statement. The same paper proves
surjectivity only for its special dihedral family (Theorem 4.4,
papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:976-1009);
it does not promote that result to arbitrary isolated refinements below the
B4 roof.

If the registered numerical assumptions hold,

|X| = 972, |A_arith| = 324, A_arith ≤ I_K := Im R_(K,M),

then the index calculation already gives I_K = A_arith or I_K = X. This is
the ordinary index-3 dichotomy recorded in
docs/notes/ab_instrument_redesign_v2.md:82-88. Normality is only the extra
bit that rules out the first option when A_arith is nonnormal:

A_arith nonnormal, I_K normal in X, A_arith ≤ I_K  ⇒  I_K = X.

Proof: if I_K ≠ X, the prime-index calculation forces I_K = A_arith,
contradicting normality. Equivalently, a nonnormal index-3 subgroup has
transitive coset action X → S₃ with image S₃, so its normal closure is X.

Therefore the proposed route would be valid after proving all of the
following missing facts for the actual marked GT object:

1. M and the chosen K's are isolated and X = GT(M) is the actual group, not
   only a cardinality/fibre candidate.
2. |A_arith| = 324 and A_arith is a subgroup in this B4 setting.
3. A_arith is nonnormal in the actual X.
4. Every I_K in a cofinal isolated family is normal in X.

No current receipt or paper closes (3) or (4). provenance/CLAIMS.md:100-101
explicitly grades the frozen roof result as the scalar count 972 only; it does
not certify the arithmetic subgroup, its order, or its subgroup lattice.

## 4. Projection of the inverse limit

The inverse-limit theorem identifies the global group with a compatible limit
of the finite automorphism groups (Theorem 3.8; see
papers/txt/2008.00066-what-are-gt-shadows.txt:2555-2560,2835-3005). The
coordinate projection at M is a group homomorphism, so P_M is a subgroup.
But an image of a group homomorphism is not automatically normal in its
codomain. There is no ambient X-action on the inverse limit in the theorem,
and no statement that every b ∈ X lifts to an automorphism of the compatible
family so that bP_Mb^(-1) = P_M.

Treating P_M as an intersection of normal images would be a different
definition; the actual P_M is a projection/image. The finite group
countermodel above also applies by taking the source group to be A and the
projection homomorphism to be its inclusion into X: its image can be
nonnormal. Characteristicity is stronger still and has no supplied action or
uniqueness proof.

The 6-generator/158-relator presentation can at most establish the finite
target group and evaluate the fixed roof words after its semantic bridge is
closed. It does not manufacture the missing target-automorphism lifts above,
nor a characteristic action on the inverse limit. Thus an exact 158 all-pass
result cannot by itself upgrade P_M to X through this shortcut.

## Final ruling

FIBRE_PRODUCT_COUNTS = compatible with normal and nonnormal A  
REDUCTION_HOMOMORPHISM = proved for isolated K,M  
REDUCTION_IMAGE_NORMAL/CHARACTERISTIC = no theorem; formal countermodel  
A_arith order 324 = conditional/unclosed in current ledger  
A_arith nonnormal = no proof; uniqueness also unproved  
P_M normal/characteristic = no theorem; projection is only a subgroup  
SINGLE-BIT via normality = valid only under items 3 and 4 above  
B4-B from exact 158 alone = not implied by this shortcut

The shortest decisive next certificate is therefore not another roof count:
it must either (i) replay the actual X = G₉ ×_(C₆) S presentations and exhibit
a conjugate of A_arith outside it (plus the marked arithmetic identification),
and separately prove normality of every I_K, or (ii) produce the missing
lift/equivariance theorem directly. Neither is present in the current
repository.

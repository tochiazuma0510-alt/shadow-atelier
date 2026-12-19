# Luna reply 157am - primary-source closure of the 325 gates

## Verdict

The primary paper closes both conditional gates, provided that M and every
used K are genuinely isolated objects in the paper's PB4 poset and that the
implementation is exactly the paper's ML reduction. Under those hypotheses,
no arithmetic row labels are needed.

```text
PRIMARY_325_GATES_CLOSED_CONDITIONALLY_ON_ISOLATED_TYPING
```

The PDF audited by page image is
`papers/2008.00066-what-are-gt-shadows.pdf`, SHA-256
`C44EBA890F83C1AC84A44A5B52FD5C6849250B242331D7EAAFF9DD983167FB33`.

## 1. Primary statements checked on the page images

### Charming groupoid: Proposition 2.22, printed/PDF p.28

Proposition 2.22 defines the morphism set in equation (2.65) and states that
the charming GT-shadows upgrade the finite-index PB4 poset to a groupoid.
The proof explicitly checks closure under composition and inverses, with the
inverse representative in equations (2.66) and (2.67). Thus a valid charming
shadow is a groupoid arrow with the paper's composition convention.

### Isolated finite groups and reductions: Proposition 3.7, pp.31-32

The paragraph immediately before Proposition 3.7 states that for an isolated
N, `GT^heart(N)` is a finite group, denoted `ML(N)`. Proposition 3.7 states
that `N -> ML(N)` is a functor from the isolated poset to finite groups.
For `K <= N`, equation (3.6) defines

```
ML_(K,N) : ML(K) -> ML(N),
```

and equation (3.7) gives functorial composition for nested isolated objects.
Equation (3.8) identifies this map with the canonical projection applied to
the corresponding truncated-operad morphism. The proof on p.32 establishes
the group-homomorphism identity (3.10), not merely a map of sets.

Therefore, when M and K are isolated and `K <= M`,

```
I_K = image(ML_(K,M))
```

is a subgroup of `ML(M)=GT^heart(M)=X`.

### Compatible profinite shadows: Proposition 3.11 and Theorem 3.8 proof,
printed/PDF p.36

Proposition 3.11 states that for every `T_hat in GT_hat` and every isolated K
the diagram (3.17) commutes. Equation (3.18) is the pointwise commutation
identity. In the proof of Theorem 3.8, equation (3.19) is the induced map

```
GT_hat -> lim(ML).
```

The theorem's conclusion is that `GT_hat` is isomorphic to this inverse
limit. Thus a single profinite/GT element has compatible components in all
isolated ML(K), and the component reductions agree.

### Natural map and survival: p.38

For `K <= N`, equation (3.24) gives the natural map

```
GT^heart(K) -> GT^heart(N)
```

by using the same pair `(m,f)`. Definition 3.12 says that a shadow at N
survives into K exactly when it belongs to the image of (3.24). Corollary
3.13 says that a shadow at N is genuine exactly when it survives into every
K below N in the paper's finite-index poset. These statements identify the
paper's reduction with the compatible finite shadows; they do not license a
different computational reduction with the same cardinality.

## 2. Gate 1: `I_K <= X` is a subgroup

Under the isolated typing hypotheses, this is a theorem, not an extra
experimental assumption. Proposition 3.7 supplies finite groups ML(K) and
ML(M), and supplies the group homomorphism `ML_(K,M)`. The elementary image
theorem then gives

```
I_K = image(ML_(K,M)) <= ML(M) = X.
```

No normality of A is used. The relevant hypotheses are essential:

* M and K must lie in `NFI_PB4^isolated(B4)` as defined in the paper;
* the relation `K <= M` must be the paper's poset relation;
* the implemented roof group must be exactly ML(M), not an unrelated
  permutation group of order 972; and
* the implemented reduction must equal `ML_(K,M)` with the paper's marking,
  composition, and canonical projection.

If `GT^heart(K)` is instead implemented as an arbitrary subset of finite
paths with heart/charming/onto predicates, closure is not inherited merely
from its name. The implementation must establish that this subset is the
paper's ML(K), or use the primary group theorem directly.

## 3. Gate 2: `A <= I_K`

Define A exactly as in the task: the image of the arithmetic map

```
G_Q -> GT_hat -> ML(M)=X.
```

Take `a in A`. By definition, choose `T_hat in GT_hat` whose M-component is
a. Proposition 3.11 gives the K-component `h_K in ML(K)` and its commuting
diagram. Applying the natural map (3.24), or equivalently the ML reduction
from Proposition 3.7, gives

```
ML_(K,M)(h_K) = a.
```

Hence `a in I_K`, and therefore `A <= I_K`. This uses no arithmetic row
labels and no normality of A. The only arithmetic input is that A is the
image of the stated Galois/GT map, rather than a finite set inferred from a
target-key table.

The paper's `GT_hat` element supplies the compatible shadow; the paper does
not say that an arbitrary raw Burau output is such an element. A computed
path must first be identified with an element of ML(K) and its reduction with
ML_(K,M).

## 4. The prime-index conclusion

Assume the primary hypotheses above and the scalar facts

```
|X|=972, |A|=324, A <= X.
```

The index is `[X:A]=3`. For any subgroup I with `A <= I <= X`,

```
3 = [X:A] = [X:I] * [I:A].
```

Thus I is either A or X. If a refinement K supplies 325 distinct fully
valid elements of `I_K`, then `|I_K| >= 325`, so `I_K != A`; Gate 1 and the
prime index force

```
I_K = X.
```

Since `I_K` is the image of the exact reduction map, every x in X has a
preimage in ML(K). Consequently all 972 roof fibres are nonempty at K.
The 325 values need not be identified as arithmetic rows; each must merely
be a genuine valid ML(K) element reducing to its recorded roof value.

## 5. Nested cofinal isolated refinements

Let `K_0 >= K_1 >= ...` be a nested family of isolated objects that is
cofinal in the isolated poset required by the paper. If the 325 gate passes
at every K_j, then `I_(K_j)=X` at every level.

Fix any roof x in X. The finite nonempty fibres

```
F_j(x) = { h in ML(K_j) : ML_(K_j,M)(h)=x }
```

have transition maps `F_(j+1)(x) -> F_j(x)` by Proposition 3.7 and equation
(3.7). These maps preserve the roof x. A finite-fibre tree with actual
prefix maps and nonempty levels has a compatible infinite branch by Konig's
lemma. The branch is a compatible point in the inverse limit. Theorem 3.8
identifies that limit with `GT_hat`; Corollary 3.13 identifies survival at
all levels with genuineness.

For a B4-B conclusion, the following are still required and are not supplied
by a per-level cardinality count alone:

* the family must really be cofinal in the paper's isolated poset, not merely
  a selected computational chain;
* the transition maps must be the functorial ML maps and must preserve all
  settled marking/source/target conditions;
* the finite fibre/path tree must be prefix-stable, with actual finite
  fibres and total reductions; and
* the selected roof must be outside A. Since `|A|<|X|`, such an x exists
  abstractly, but an explicit outside witness still requires a sound A
  membership or complement certificate if the result is to be serialized.

If these conditions are met, choose x in `X \ A`, construct the compatible
branch, and invoke Theorem 3.8 and Corollary 3.13. The resulting genuine
profinite shadow has M-component outside the arithmetic image. This is the
conditional B4-B route. A sequence of unrelated 325 lists does not supply
the branch.

## 6. Dual A certificate at order 324

If a typed isolated refinement has an exact image order

```
|I_K|=324
```

then the primary gates already proved give `A <= I_K`, while `|A|=324`.
Therefore

```
A = I_K.
```

No row labels are required. Equality does not follow from an untyped set of
324 outputs: the outputs must be the image of ML_(K,M), and the arithmetic
inclusion must have been proved. The receipt must distinguish an exact image
order from the stronger equality conclusion.

## 7. Heart, charming, onto, and marking gates

Once K and M are proven isolated and every witness is an element of the
paper's `GT^heart`/ML groups, no additional independent heart/charming/onto
theorem is needed beyond the primary results:

* Proposition 2.22 supplies the charming groupoid and composition/inverse
  closure on p.28;
* Proposition 3.7 supplies the finite ML group and homomorphic reduction on
  pp.31-32; and
* equations (3.8), (3.17), and (3.24) identify the canonical reduction and
  compatible shadow representation.

These gates remain implementation obligations until that identification is
proved. In particular, a permutation key or Burau/power output is not an ML
element by cardinality. The checker must verify the exact PB3/PB4 marking,
source/target loops, onto morphism, charming/heart condition, and canonical
projection before counting it among the 325.

## 8. Current D972 certification boundary

The primary paper supplies the abstract gates conditionally, but it does not
certify the current D972 artifacts. The current implementation must still
provide:

1. an isolated-object certificate for M and every K used;
2. an exact equality between the implementation and ML(M), ML(K), and
   ML_(K,M), including composition orientation and marking;
3. an independent check that each of the 325 counted values is a complete
   valid ML(K) path; and
4. an authenticated arithmetic image with order 324 equal to the A in the
   theorem, rather than a scalar target count or aggregate digest.

After these are closed, the primary proof makes the subgroup and arithmetic
inclusion gates theorem-backed. Before then, the 325 gate remains a
candidate finite computation and cannot be promoted from its count alone.

## Scope

Only this reply was written. The required PDF pages were inspected as page
images; no local GAP, Git, push, or GHA was run. The prior audit being closed
is `sol/luna_reply_157al_prime_index_325_surjectivity.md`, SHA-256
`BB17DAEAA3AEC0505E2022086FB53DA7B48C1BFACEC5A0D1352B7BE29594A57C`.

PRIMARY_325_GATES_CLOSED_CONDITIONALLY_ON_ISOLATED_TYPING

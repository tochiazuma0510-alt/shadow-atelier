# Luna reply 157bi — q5 zero-fiber terminal-promotion audit

## Verdict

`CANDIDATE_B4_A_BURAU_FINITE_ZERO_FIBER` would be a sound finite
Burau-tuple observation after the v4 producer and independent v4 checker
both pass.  It would not, by itself, be a terminal A result.  The current
receipt does not contain a typed finite-index normal PB4 refinement, a
complete `GT^heart` target/source ledger, or the arithmetic 324-subgroup
membership bridge.

## 1. What the q5 computation actually enumerates

For `(q,a)=(5,2)` or `(5,4)`, the code uses the unreduced 4-dimensional
Burau matrices over `F_5`, with

```text
rho_a(s_i) = [[1-a, a], [1, 0]]
```

in the `i,i+1` block.  The six pure-generator matrices are derived from
`s_1,s_2,s_3` in the order

```text
x12=s1^2
x13=s2*s1^2*s2^-1
x14=s3*s2*s1^2*s2^-1*s3^-1
x23=s2^2
x24=s3*s2^2*s3^-1
x34=s3^2.
```

The five A.18 pair substitutions, in the frozen order, are

```text
123       : (x12,              x23)
234       : (x23,              x34)
12,3,4    : (x13*x23,          x34)
1,23,4    : (x12*x13,          x24*x34)
1,2,34    : (x12,              x23*x24).
```

Each matrix block is converted to a permutation of the `5^4=625` vectors.
Together with the 36-point roof permutation, this gives two generators of

```text
H <= Sym(36) x Sym(625)^5 <= Sym(3161).
```

The roof group `R` is the `build_roof()` permutation group with the semantic
label `G9 x PSL(2,8)`, order `1,469,664`; its derived roof image `R'` has
order `367,416`.  The producer starts with the commutator of the two tuple
generators, closes under conjugation by both generators and their inverses,
and performs an exact tuple Schreier computation.  Thus the finite object
actually reconstructed is

```text
H'=[H,H]  --pi-->  R'
K_H = ker(pi) = H' intersect (1 x Sym(625)^5).
```

`K_H` is enumerated exactly by the matrix-only Schreier relators.  Its order
is a receipt value (the q3/q4 calibration pins it to 8); the q5 checker
reconstructs and enumerates the q5 value independently.  This `K_H` is not
yet a subgroup `K in NFI_PB4(B4)`.

For each frozen row `(m,key,word)`, the source word is used to replay the
roof/key only.  The producer deliberately does not require the literal word
to lie in `H'`.  It takes the exact Schreier section element `h0 in H'`
whose roof component is the row's roof image and scans

```text
h0*K_H.
```

The eight elements, when `|K_H|=8`, are therefore the complete finite
right-coset fiber over one fixed roof permutation *inside this constructed
H'*.  They are not all representatives over an arbitrary genuine PB4
normal refinement.  In particular, the receipt does not enumerate all
possible source representatives in `GT^heart(K)`, nor does it prove that
the eight corrections are the full paper-theoretic reduction fiber.

The defect counted for each tuple is the code's exact five-block A.18
permutation defect (`matrix_defect`/`v4_defect`), with the first two A.18
factors combined and inverted according to the paper-product convention.
The candidate status means only that at least one of the 972 rows has
`identity_image_defect_count=0` among these finite `h0*K_H` elements.  It
does not mean that a source fiber is empty: the finite coset itself is
nonempty; it has no identity defect in the tested image.

The v4 checker independently rebuilds the roof, Burau blocks, `H'`, `K_H`,
all eight coset elements, and all 972 defect counts.  It also binds the q3/q4
calibration receipt hashes.  This is a strong finite cross-check, but it is
still a cross-check of the tuple model above.

## 2. Missing PB4 quotient and the literal pentagon bridge

The paper's page-image audit gives the relevant semantic boundary:

* PDF p.13, (2.18)--(2.20) and Definition 2.6 require both hexagons and the
  pentagon for a GT-pair.
* PDF p.17, Definition 2.9 requires an actual finite-index normal subgroup
  `N` of `B4` with `N <= PB4`; the three induced maps must be onto for a
  GT-shadow.
* PDF p.38, Definition 3.12 and Corollary 3.13 identify survival under the
  typed reduction maps as the genuine/fake criterion.

The v4 files check Burau braid relations and matrix invertibility, but they
do not provide a homomorphism

```text
psi : PB4 -> finite group,     N=ker(psi),
```

with `N normal in B4`, finite index, and the correct five A.18 coface
maps.  They also do not replay the 158 relators of the intended `M` window.
The hard-coded semantic digest naming `M=K^(9) intersect N_S4` is metadata,
not a proof that the tuple action has this kernel.

Consequently a zero identity count does not yet prove that the row is a
literal pentagon zero-fiber at an object in `NFI_PB4(B4)`.  The current
receipt has no checked values for the two hexagons, no full `(m,f)` target
typing, no charming/commutator certification, no representative
independence, and no paper onto maps.  `surjective` in the finite generated
tuple group would not substitute for the paper's onto maps.

The algebraic implication that would be valid after the missing map is
supplied is conditional: if the six images factor through the actual typed
PB4 quotient, the evaluated defect is exactly the paper's unconditional
`\widetilde D` (or the condition-(I) norm after proving that condition), and
the target is a valid `GT^heart(M)` shadow, then nonidentity of every element
of a complete source fiber forbids a lift at that refinement.  The present
v4 receipt supplies none of these semantic premises, so this implication
cannot be applied to it.

## 3. Core and isolated refinement: the direction that is valid

For typed `K <= M` in `NFI_PB4(B4)`, the paper has the reduction map

```text
R_{K,M}: GT^heart(K) -> GT^heart(M).
```

If a target `t in GT^heart(M)` has an empty fiber at such a `K`, then the
failure persists downward: for every `L <= K`, an `L`-lift would reduce to a
`K`-lift, contradicting emptiness.  Taking a genuine B4 core, and then a
typed isolated refinement below it, is therefore compatible with a failed
lift **after** the original target, subgroup, and reduction map have been
proved.

That monotonicity cannot repair the current receipt.  `K_H` is a kernel in a
finite tuple action, not a PB4 subgroup.  The receipt does not identify a
target object `M` in `NFI_PB4(B4)`, does not prove B4 normality or finite
index, and does not show that its eight tuple corrections are the complete
fiber of `R_{K,M}`.  There is consequently no typed core map to which the
downward argument applies.  An isolatedization theorem supplies smaller
isolated objects only after the typed starting object and reduction data are
in place; it does not turn a tuple-coset zero into an isolated GT-shadow
fiber.

## 4. The conditional index-3 conclusion

Let `X` denote the *typed* 972-element target shadow group, not merely the
972-row key set.  Let `A_Q` be a marking-compatible arithmetic image at `M`
of order 324, and let `I_M` be the image of the genuine/profinite group
under the typed projection to `X`.  The following are all required:

1. the 972 keys are a complete finite group `X` with a checked multiplication,
   inverses, and row/key binding;
2. the map defining `A_Q` is typed and marking-compatible, its 324-element
   image is completely listed, closed, and independently membership-checked;
3. the arithmetic image is contained in the genuine image,
   `A_Q <= I_M <= X`;
4. `I_M` is known to be a subgroup (from the group-valued projection of the
   genuine/profinite source), and genuine membership is exactly membership in
   `I_M`; and
5. the failed row is independently shown to lie outside `A_Q`, and its
   failed typed reduction fiber proves it is not in `I_M`.

Under precisely those premises,

```text
|X|=972, |A_Q|=324  =>  [X:A_Q]=3.
```

Since `A_Q <= I_M <= X`, Lagrange gives
`[I_M:A_Q] in {1,3}`.  If one outside row is soundly non-genuine, then
`I_M != X`; hence `I_M=A_Q` and every one of the `972-324=648` outside rows
is fake.  This is the valid index-3 promotion.  Normality of `A_Q` is not
needed for this order dichotomy; it is needed only to call the quotient
`X/A_Q` a group `C3`.  Without normality, the index-3 coset action can have
the `S3` branch.

The current v4 `semantic_premises` fields `arithmetic_count=324`,
`outside_count=648`, and `index3_dichotomy=true` are digest-bound premises,
not the required arithmetic subgroup/list or group law.  The receipt has no
row-level arithmetic membership map.  Therefore a q5 candidate cannot be
called an outside-row failure for this dichotomy, and the all-648 conclusion
does not follow from the candidate label.

## 5. Smallest additional closure package

The existing q5 receipt contains enough raw finite data to replay the local
tuple result without another heavy q5 computation: the source/target row
digests, `h0`, the exact kernel elements, fiber digest, and defect counts are
present, and the v4 checker reconstructs the eight elements.  It does not
contain the semantic bridge needed for promotion.

The smallest sound staged package is:

```text
T1  Typed finite PB4 bridge:
    six PB4 generator images, all PB4/158 relators, N=ker(psi),
    N normal in B4 and finite index, Delta4^2/central compatibility,
    the five A.18 maps and their relation-preserving reduction maps.

T2  Target typing:
    complete target (m,f) ledger with both hexagons, charming commutator
    condition, representative independence, and all three paper onto gates;
    prove the target is in GT^heart(M) and M is isolated or use a typed
    isolated-intersection certificate.

T3  Source fiber:
    choose an explicit K<=M in NFI_PB4(B4), enumerate all GT^heart(K)
    source rows, replay R_{K,M}, and independently require the declared
    target key to have an empty exact fiber.

T4  Index-3 promotion (only if desired):
    provide X's group law and the complete 324-row arithmetic subgroup,
    prove A_Q<=I_M<=X, and bind the failed row as an outside row.
```

T1--T3 would justify a typed finite A/fake witness for one row.  T4 then
turns one such outside-row failure into the all-648 conclusion.  The current
v4 receipt can serve as the finite matrix sidecar for T1/T3, but cannot by
itself construct T2--T4; those require a new semantic replay/theorem and
additional typed source data, even though they need not repeat the heavy
3161-point q5 computation.

No GAP, Git, GHA, or implementation change was made in this audit.

Q5_ZERO_FIBER_NEEDS_TYPED_B4_SOURCE_FIBER

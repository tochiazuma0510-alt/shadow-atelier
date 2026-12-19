# Luna reply 157al - prime-index 325-to-972 audit

## Verdict

The prime-index argument is mathematically valid after two independent gates
are supplied: `A <= I_K` for the exact typed arithmetic image, and the fact
that `I_K` is a subgroup of X. Neither gate follows from a raw finite
Burau/power scan or from a count of target keys alone.

```text
PRIME_INDEX_325_VALID_CONDITIONALLY
```

The conclusion below is conditional because the current record does not
authenticate those gates for the exact `GT^heart(K)` object.

## 1. Group-theoretic core

Let X be a finite group with `|X|=972`, let A be a subgroup with
`|A|=324`, and let I be a subgroup satisfying `A <= I <= X`. Then

```
3 = [X:A] = [X:I] * [I:A].
```

Since 3 is prime, either `I=A` or `I=X`. No normality of A is used. This is
the subgroup interval argument; it is not an assertion that all subgroups of
X are controlled by a quotient unless A is normal.

Consequently, if 325 distinct fully valid roof values are proved to lie in I,
then `|I| >= 325`, so `I` cannot equal A and therefore `I=X`. This is the
label-free part of the proposal. The 325 values need not be identified as
arithmetic rows. They must, however, be genuine values of the same image I,
with one exact multiplication/reduction convention.

## 2. Does arithmetic compatibility give A <= I_K?

Not from the bare typed names. Let

```
R_K : GT^heart(K) -> X
I_K = image(R_K).
```

The inclusion `A <= I_K` requires the following statement for every
arithmetic roof element `a`:

```
there exists h_K in GT^heart(K) such that R_K(h_K)=a,
```

with the same marking, heart/charming status, source and target objects, and
the same left/right reduction convention as the definition of R_K. A sound
typed form is an arithmetic lift map

```
lift_K : A -> GT^heart(K),
R_K o lift_K = inclusion(A,X),
```

or an accepted theorem that supplies this equality for the image of the
arithmetic Galois map. It must say that the arithmetic finite shadow at K is
an actual valid heart path, not merely a word whose Burau image has the right
roof permutation.

Compatibility of Galois shadows in an inverse system suggests this inclusion,
but does not prove that the selected finite object K has the required
heart/charming/onto and marking conditions, nor that the reduction lands in
the exact `GT^heart(K)` domain. The current finite semantic-M data record
ambient kernels and orders, not this lift map. Thus `A <= I_K` is an extra
theorem/receipt gate at present.

The reduction convention must be explicit. With a left action, the required
identity is `R_K(h_K)=a`; with a right-action implementation the corresponding
word order and reduction must be converted before comparing values. A
producer assertion that uses the opposite convention does not establish the
inclusion.

## 3. Is I_K a subgroup?

If `GT^heart(K)` is a group and `R_K` is a group homomorphism, then I_K is a
subgroup by the elementary image theorem. The checker must verify or consume
an authenticated proof of these two facts.

The word `heart` alone is not enough. If `GT^heart(K)` denotes the subset of
marked objects satisfying heart, charming, onto, representative, or source /
target predicates, closure under product and inverse is a separate theorem.
Products of two valid heart paths may fail a marked or onto condition, and a
set of valid paths is not a group merely because it is finite. Likewise, a
map on roof permutations is not a homomorphism unless the exact composition
and reduction conventions are checked.

Therefore the conditional subgroup gate is one of:

1. an independently checked finite group structure on `GT^heart(K)` plus a
   homomorphism proof for R_K; or
2. a complete typed presentation/generator certificate proving that the exact
   domain is a group and that the images of its generators satisfy all
   defining relations, with a checker that independently replays the
   resulting image closure.

An aggregate field such as `I_K_is_subgroup=true` is not sufficient. If the
domain is only a finite path set, the prime-index theorem cannot be applied
to its image without an additional closure certificate.

## 4. What 325 valid roofs imply

Assume all of the following at one refinement K:

* X is the authenticated 972-element roof group;
* A is an authenticated subgroup of X of order 324;
* `A <= I_K` has passed the typed arithmetic-lift gate;
* I_K is an authenticated subgroup; and
* 325 distinct values are each the roof of a fully valid element of
  `GT^heart(K)` and hence lie in I_K.

Then `I_K` is not A, because its cardinality is at least 325. The prime
index calculation gives `I_K=X`. Thus every `x in X` has at least one valid
preimage in `GT^heart(K)`, so every one of the 972 roof fibres is nonempty.

This last sentence concerns fibres of the exact map R_K. It is not justified
by 325 raw Burau values, 325 power-map outputs, or 325 labels whose path
conditions were not replayed. Every counted value must be a recorded roof of
an actual valid path reducing under R_K.

The 325 witnesses need not be a subset of the unknown arithmetic subgroup A;
indeed the argument is useful precisely because A is only used as a subgroup
of prime index. They must all be in I_K, which is a different condition.

## 5. Nested refinements and B4-B

A single refinement with `I_K=X` proves only nonempty valid roof fibres at
that refinement. To pass to B4-B, take a nested isolated family

```
K_0 >= K_1 >= K_2 >= ...
```

and for each roof x define the finite fibre/path sets

```
F_j(x) = { valid GT^heart(K_j) paths whose roof is x }.
```

The 325 gate at each j can imply `F_j(x) nonempty for every x`, but this does
not by itself give a compatible inverse-limit point. The reductions must
induce actual total prefix maps

```
F_(j+1)(x) -> F_j(x)
```

that preserve x and every settled condition. Equivalently, the finite path
tree must be prefix-stable and every retained vertex must have a child (or a
deeper node must have the specified valid truncation). Nonempty unrelated
sets at each depth are insufficient.

For the intended profinite conclusion, the family must also be cofinal in
the full typed isolated refinement poset. The reductions must be functorial,
preserve marking, source/target, heart/charming, onto and all A.18 data, and
commute with the required finite intersections and isolatedization. A
selected nested family can prove only a restricted inverse-limit statement
unless the cofinal bridge to the full B4 system is supplied.

Under these conditions, finite branching plus prefix stability gives a
compatible branch by Konig compactness. The 325 theorem is therefore a
possible local surjectivity gate, not a complete B4-B proof.

## 6. The dual 324 certificate

Suppose an authenticated refinement has an image I_K that is a subgroup,
passes `A <= I_K`, and has exact order 324. Then

```
A <= I_K and |A|=|I_K|=324  =>  A=I_K.
```

This is an exact dual A certificate and does not require knowing which roof
rows are the arithmetic rows. It does require the inclusion and subgroup
gates. If I_K is only a set of 324 valid outputs, equality does not follow:
it could be a different 324-element subset or a different subgroup not known
to contain A. A count of 324 alone is therefore not an A certificate.

The receipt should distinguish `image_order=324` from the stronger
`image_equals_A=true`, with the latter allowed only after the two structural
gates pass.

## 7. Conditions on every 325 witness

The witnesses consumed by the prime-index gate must satisfy all of the
following, not only a roof permutation check.

### Finite group and reduction conditions

* X=GT(M), its order 972, multiplication, identity, inverses, and marked
  presentation are independently authenticated.
* K is a typed finite refinement of M, with the exact PB3/PB4 presentation,
  object/source/target conventions, and the exact definition of
  `GT^heart(K)`.
* R_K is the declared reduction map with the correct composition orientation,
  and each witness is a genuine domain element whose reduction is the
  recorded canonical roof value.
* The 325 canonical roof values are distinct as group elements, not merely
  distinct strings before canonicalization.

### A.18 and path conditions

* All five A.18 cofaces are typed and replayed at K and at its reduction to M.
* Both hexagon residuals and the literal five-coface pentagon derivative are
  present, together with the full gauge/correction cells and relation
  syzygies.
* Marking, source/target loops, representative independence, and all settled
  prefix relations hold for every witness.
* Heart, charming, onto, and any required isolated or central conditions are
  checked on the actual path, not inferred from its roof image.
* The witness set is closed under whatever domain/group certificate is used
  to establish that I_K is a subgroup; if closure is theorem-based, the
  theorem and its typed hypotheses are part of the receipt.

### Arithmetic and cofinality conditions

* The arithmetic image A is the image of the authenticated typed Ihara/Galois
  map, with `|A|=324`; the arithmetic-lift theorem supplies `A <= I_K`.
* Arithmetic shadow compatibility across K is proved with the same marking,
  heart/charming, onto, source/target, and reduction definitions.
* The nested family has finite actual path fibres, total prefix reductions,
  prefix-stable validity, and nonempty compatible children.
* The family is cofinal among the required isolated finite-index PB4 objects,
  not merely among a chosen computational subfamily.
* The finite-to-profinite transition theorem, including any common-field,
  isolatedization, and inverse-limit hypotheses, is supplied before labeling
  the result B4-B.

Raw Burau images, raw power images, or a target-key digest cannot discharge
any of these path conditions.

## 8. Minimal receipt/checker contract

An implementation-ready receipt for the conditional gate should have at least
the following shape:

```json
{
  "schema": "d972-325-to-972-surjectivity/v1",
  "source_manifest": {
    "X_definition_sha256": "...",
    "K_definition_sha256": "...",
    "reduction_definition_sha256": "...",
    "checker_sha256": "..."
  },
  "roof": {
    "X_order": 972,
    "A_order": 324,
    "index_X_A": 3,
    "multiplication_digest": "...",
    "convention": "..."
  },
  "typed_refinement": {
    "K_digest": "...",
    "GT_heart_definition_digest": "...",
    "R_map_digest": "...",
    "R_is_homomorphism": true,
    "domain_is_group": true,
    "I_K_is_subgroup": true
  },
  "arithmetic_inclusion": {
    "A_definition_digest": "...",
    "lift_theorem_or_map_digest": "...",
    "A_subset_I_K": true,
    "marking_and_heart_gate": true
  },
  "witnesses": {
    "distinct_roof_count": 325,
    "sorted_roof_values": ["..."],
    "sorted_roof_values_sha256": "...",
    "per_witness_path_certificates": ["..."],
    "all_A18_cofaces_pass": true,
    "all_PB3_PB4_and_marking_gates_pass": true
  },
  "subgroup_certificate": {
    "closure_or_complete_homomorphism_proof": "...",
    "identity_and_inverse_gate": true,
    "independent_checker_replay": true
  },
  "cofinality": {
    "prefix_fibre_records": "...",
    "reduction_maps_total": true,
    "finite_prefix_stable": true,
    "isolated_family_digest": "...",
    "cofinality_theorem_digest": "..."
  },
  "status": "325_TO_972_SURJECTIVITY"
}
```

The full sorted 325 roof list (or a lossless authenticated enumeration from
which it is independently rebuilt) is required to check distinctness. A
digest without the values and without a complete source enumeration is not a
distinctness proof. The checker must rebuild canonical roof keys, replay each
word/path into the exact reduction, and reject any raw output not tied to an
actual `GT^heart(K)` witness.

The gate may be emitted only if all of the following are independently true:

```text
X_order == 972
A_order == 324
A_subset_I_K == true
I_K_is_subgroup == true
distinct_roof_count == 325
all witness/path/A.18/reduction gates == true
```

Then the checker may derive `I_K_order=972`, `I_K_equals_X=true`, and
`all_972_roof_fibres_nonempty=true`. If the image order is exactly 324 under
the same gates, it may instead derive `I_K_equals_A=true`. It must not emit
either conclusion from cardinality alone.

## 9. Scope and source audit

This is a mathematical audit only. No producer/checker was added and no
existing artifact was changed. No local GAP, Git, push, or GHA was run.
The previous cardinality audit is
`sol/luna_reply_157aj_cardinality_power_escape.md`, whose final ruling was
`BYPASS_INVALID`; the present prime-index route is stronger only because it
requires the additional subgroup and arithmetic-inclusion gates.

PRIME_INDEX_325_VALID_CONDITIONALLY

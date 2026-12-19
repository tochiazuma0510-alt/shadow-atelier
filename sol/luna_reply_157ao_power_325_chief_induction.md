# Luna reply 157ao - power 325 chief-layer induction

## Verdict

The proposed chief-layer induction is valid under the exact typed-output,
prime-index, and cofinal finite-fibre hypotheses below. It is not a theorem
about raw power images or matrix residuals. The exponent may depend on the
source; the correct object is then the exact distinct output roof set Y, not
an incorrectly fixed `P_n(X)`.

```text
POWER_325_CHIEF_INDUCTION_VALID_CONDITIONALLY
```

## 1. One-layer theorem

Let `K <= H <= M` be isolated objects in the paper's PB4 poset. Put

```
X = ML(M), |X|=972,
A = image(G_Q -> GT_hat -> X), |A|=324,
I_K = image(ML(K) -> ML(M)).
```

By the primary isolated-object theorem, `I_K <= X` is a subgroup and
`A <= I_K`. Hence `[X:A]=3` and every subgroup between A and X is either A
or X.

Assume a fully typed construction assigns to each source `x` in a source set
S a genuine element `z_x in ML(K)` whose roof is `y_x`. Define the exact
distinct output set

```
Y = { y_x : x in S } subset I_K.
```

If `|Y| > 324`, then `|I_K| >= |Y| > |A|`, so `I_K != A`; the prime index
argument forces

```
I_K = X.
```

This proves the requested implication. In the fixed-exponent case where the
construction has `y_x=x^n` for every `x in X`, `Y=P_n(X)` and
`P_n(X) <= I_K`. If the exponent or arithmetic correction depends on x, then
the theorem uses Y exactly; there is no valid replacement by one global
power-map image unless all output values are actually those powers.

The source need not be all of X. A subset S is sufficient if its distinct
sound output roofs satisfy `|Y|>324`. The number of source elements, number
of words, or number of correction witnesses does not count unless their
canonical roofs are distinct.

No normality of A is used. The only subgroup facts are `A <= I_K <= X` and
the prime index `[X:A]=3`.

## 2. What the previous H stage supplies

The induction hypothesis `image(ML(H)->X)=X` supplies an actual H-level
source above every roof x. This can be useful for constructing the K-level
source set S and for replaying a typed correction through `H`. It does not
itself supply a K-level lift.

The K construction must independently produce `z_x in ML(K)` and prove
that its reduction to H is the intended valid output. In particular, the
following circular argument is invalid:

```text
K is full because a norm computation produced a candidate matrix;
the candidate is valid because K is already full.
```

The non-circular order is: use the authenticated H stage only to obtain the
source data; replay all K-level PB3/PB4 and A.18 conditions; certify the
result as an element of ML(K); canonicalize its M roof; then count Y. The
prime-index argument is applied only after this replay.

## 3. Can prefix transport be deferred?

Yes, conditionally. If every level K_j independently passes the one-layer
gate and hence `I_(K_j)=X`, there is no need to carry one selected powered
root through the chief induction itself. Compatibility can be postponed to a
finite-fibre inverse-limit construction.

The deferral does not remove compatibility. For a fixed roof x define

```
F_j(x) = { h in ML(K_j) : ML_(K_j,M)(h)=x and h has all valid path data }.
```

Each 325 pass gives `F_j(x) nonempty` for every x. For nested levels, the
functorial ML maps give transition maps

```
F_(j+1)(x) -> F_j(x).
```

If these are actual reductions of finite, prefix-stable path objects, the
finite-fibre tree has an infinite compatible branch by Konig's lemma. The
roof x is fixed along the branch because every reduction lands at the same
M element x. The primary inverse-limit theorem then identifies the
compatible family with the required profinite GT element.

Thus the powered root/prefix need not be chosen during the chief-layer
cardinality induction, but it must be recovered afterward. A list of
independent 325 outputs at each level, with no functorial fibre maps, does
not suffice.

## 4. Exact cofinal chief-chain hypotheses

For the deferred compactness step to prove B4-B, all of the following are
required:

1. `K_0 >= K_1 >= ...` are genuinely isolated finite-index PB4 objects,
   with the exact paper order and object/source/target marking.
2. The family is cofinal in the full isolated refinement poset, or a separate
   theorem identifies its inverse limit with the full one. A selected
   prime/power chain is not cofinal by assertion.
3. The maps `ML_(K_(j+1),K_j)` and `ML_(K_j,M)` are the paper's functorial
   group homomorphisms and satisfy composition at every skipped depth.
4. Every `F_j(x)` is finite after correction and representative witnesses
   have been canonically quotiented or encoded. Infinite auxiliary word
   fibres would invalidate finite branching.
5. Every deeper path has its actual valid truncations; validity, marking,
   heart/charming, onto, representative-independence, and A.18 settlement
   are prefix-stable.
6. Every required level (or an unbounded cofinal subsequence with valid
   truncations through the intervening levels) has the 325 gate. This gives
   nonempty fibres at all needed levels, not unrelated terminal witnesses.
7. Choose a roof `x in X\A`. Its existence follows from the authenticated
   orders, although serialization of an explicit x requires a sound
   complement/membership certificate if one is requested.
8. Apply finite-fibre compactness to x and then the paper's inverse-limit and
   genuine-shadow theorem. This is the step that turns the branch into the
   intended profinite/common-field object.

Without cofinality the result is only a point in a restricted inverse limit.
Without finite actual fibres there is no Konig argument. Without prefix
stability a deeper 325 witness need not extend any earlier path.

## 5. What the norm must prove

At an elementary chief factor let V be the fully typed additive obstruction
module, let T_y be the action of the corrected source y, and let beta(y) be
the full obstruction class. A crossed-cocycle norm identity has the form

```
beta(y^n) = (1 + T_y + ... + T_y^(n-1)) beta(y).
```

To certify the K output, the norm must prove that the complete typed class
vanishes in the actual correction quotient, not only one coordinate. The
receipt/replay must include:

* both hexagon residuals and the literal five-coface pentagon derivative;
* all A.18 cofaces, relation syzygies, gauge/correction cells, and the full
  source/target and representative-independence conditions;
* the exact action T_y on every additive chief component, including
  nonsemisimple/Jordan terms, with an exponent that kills all required
  components simultaneously; and
* the actual corrected element and its reduction, proving that the vanishing
  class is equivalent to a valid ML(K) element.

For a finite direct sum of authenticated linear components over fields of
characteristics p_i, a multiple of

```
lcm_i( p_i * order(T_i) )
```

kills all those linear norms. An exponent chosen for one component does not
kill the joint class. For nonabelian chief factors or nonlinear S^t terms,
there is no linear S_n identity; the ordered nonlinear correction must be
replayed and checked against the full A.18 equations.

The norm also does not automatically preserve outside-A status, source/target
loops, charming/heart, onto, marking, or compatible reductions. Each of
these is a separate output gate. A raw zero matrix residual is not an ML(K)
element and cannot enter Y.

## 6. Is 325 enough?

Yes, 325 distinct sound outputs are enough. All 972 source outputs are not
needed for the prime-index conclusion. The exact requirement is

```
Y subset image(ML(K)->X),
|Y| >= 325,
```

with Y losslessly canonicalized and independently deduplicated. Then
`|I_K|>=325`, while the only subgroup containing A other than A is X.

However, 325 is not enough if it counts source paths with duplicate roofs,
unreplayed residuals, raw Burau/power outputs, or values from a different
roof convention. Nor is `|P_n(X)|>324` enough when the exponent is source
dependent; use the exact Y defined above.

## 7. Minimal POWER_325_CHIEF_PASS contract

An implementation-ready receipt can use the following schema:

```json
{
  "schema": "d972-power-325-chief-pass/v1",
  "stage": {
    "H_digest": "...",
    "K_digest": "...",
    "M_digest": "...",
    "isolated_typing": true,
    "K_le_H_le_M": true,
    "previous_H_image_order": 972
  },
  "roof": {
    "X_order": 972,
    "A_order": 324,
    "A_definition_digest": "...",
    "multiplication_digest": "...",
    "reduction_convention": "..."
  },
  "source_outputs": {
    "source_set_digest": "...",
    "source_count": "...",
    "exponent_policy": "fixed or source-dependent",
    "correction_policy_digest": "..."
  },
  "outputs": {
    "distinct_roof_count": 325,
    "sorted_roof_values": ["..."],
    "sorted_roof_values_sha256": "...",
    "per_output_ML_K_witnesses": ["..."],
    "all_outputs_in_I_K": true,
    "P_n_or_exact_Y_definition": "..."
  },
  "typed_gates": {
    "PB3_PB4": true,
    "A18_five_cofaces": true,
    "full_joint_obstruction": true,
    "nonlinear_chief_replay": true,
    "marking": true,
    "onto_charming_heart": true,
    "representative_independence": true,
    "reduction_prefix": true
  },
  "group_gates": {
    "I_K_is_subgroup": true,
    "A_subset_I_K": true,
    "prime_index": 3,
    "derived_I_K_equals_X": true
  },
  "checker": {
    "power_table_digest": "...",
    "independent_replay_digest": "...",
    "deduplicated_output_digest": "..."
  },
  "status": "POWER_325_CHIEF_PASS"
}
```

The checker must independently rebuild the checked D972 multiplication/power
table, replay every source/correction witness, canonicalize its M roof, and
deduplicate the output set. A digest without the lossless roof values or a
complete authenticated enumeration is not a distinctness proof. It must
reject a receipt in which `all_outputs_in_I_K` is merely asserted without a
typed ML(K) witness.

The gate may derive `I_K=X` only after the following are independently true:

```text
isolated_typing and K_le_H_le_M
X_order == 972 and A_order == 324
A_subset_I_K and I_K_is_subgroup
distinct_roof_count >= 325
all typed output gates pass
```

If exponents vary with x, the checker uses the exact sorted Y list and never
labels it `P_n(X)`. If a fixed exponent is used and every source x is covered,
it may additionally record `P_n(X) subset I_K`.

## 8. Source audit and scope

This audit combines the conditional results in:

* `sol/luna_reply_157y_moving_power_norm.md`, SHA-256
  `1C47C09303E965245FD71F144D6E7918CE4CB0E9148F11E0AF2FAFF7C24D0B97`;
* `sol/luna_reply_157ad_variable_root_power.md`, SHA-256
  `1AFFCD4631AA691CA2A0D889DD863443C1A700C4AA92C7C845D313735542CC53`;
* `sol/luna_reply_157ak_path_roof_count_konig_audit.md`, SHA-256
  `801AA44C738760E00B24B950F6E6877C9DC26CE7A9617B0F28B46CC436C96511`;
* `sol/luna_reply_157al_prime_index_325_surjectivity.md`, SHA-256
  `BB17DAEAA3AEC0505E2022086FB53DA7B48C1BFACEC5A0D1352B7BE29594A57C`;
* `sol/luna_reply_157am_primary_close_325_gates.md`, SHA-256
  `56F1756F3F1B79C0BE05A09FB8F1E5243340ECC69F623C050AADEA20FACFDEEE`.

Only this reply was written. No producer/checker was modified and no local
GAP, Git, push, or GHA was run.

POWER_325_CHIEF_INDUCTION_VALID_CONDITIONALLY

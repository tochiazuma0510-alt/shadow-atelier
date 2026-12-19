# Direct-p correction-fiber consumer v1 — STOP

## Decision

**STOP: no producer or checker was implemented.**  The requested terminal-A
consumer cannot be soundly instantiated from the current
`d972-b4-u-a18-direct-p/v1` receipt contract.  Implementing a correction
enumerator before closing the type bridge would turn an abstract finite
presentation witness into a false typed B4-A claim.

This is a mathematical stop, not a resource stop.  No local GAP, workflow,
commit, or dispatch was used.

## What the direct-p receipt actually proves

Let

```text
H_A = F(X12,X13,X14,X23,X24,X34) / normal_closure(158 raw A.18 relators).
```

The direct-p harness gives a finite quotient `H_A -> P` by applying
`PQuotient` to this abstract six-generator presentation.  Its six PC images,
the 158 relators, and the 972 signed D-tilde words are enough to prove:

```text
every raw A.18 relator maps to 1 in P;
some declared D-tilde word maps to a nonidentity element of P
```

when a checker-confirmed `DEFECT` row is eventually received.  This is a
legitimate finite quotient of `H_A` itself, so it repairs the old
Schreier-kernel/core gap.  It is still only a finite non-forcing result for
the abstract raw presentation.

The frozen `783d...` presentation and `32cd...` D-tilde digests do not by
themselves identify `H_A` with a typed quotient attached to an
`N in NFI_PB4(B4)`.

## Type check: the required bridge does not follow

The hoped-for implication is not valid from the receipt fields:

```text
PQuotient kernel characteristic
    => B4-stable refinement
    => isolated PB4 window
```

There are three separate missing arrows.

### 1. Abstract presentation versus a typed PB4 quotient

The first 18 rows are the `K(0,5)` presentation and the remaining 140 rows
are the five literal A.18 substitutions.  This establishes the abstract
quotient presentation `H_A`; it does not yet provide:

1. an explicit `psi: PB4 -> Q` on all PB4 generators;
2. the treatment of `Delta_4^2` and the factorization through the selected
   `K(0,5)` quotient;
3. a finite-index normal subgroup `N <= PB4` that is normal under the full
   `B4` action;
4. a proof that the A.18 relator normal closure is contained in, or equals,
   the kernel attached to that typed `N`.

The current universal/type audit records exactly this boundary: the 158 rows
are a sound presentation-level construction, while the PB4 kernel,
central-kernel, and B4-normality certificates remain missing.

### 2. Characteristic p-kernel versus B4 stability and isolatedness

Even granting the usual interpretation of an ANUPQ p-class kernel as a
characteristic subgroup of `H_A`, characteristic means invariant under
`Aut(H_A)`.  To infer B4 stability one must first exhibit a typed action

```text
B4 -> Aut(H_A)
```

that preserves the 158-relator kernel and agrees with the six PB4 generator
maps.  No such action is present in the receipt.  A quotient of an abstract
presentation does not acquire a B4 action merely because its kernel is
characteristic in that presentation.

Moreover, B4 stability is not isolatedness.  Isolatedness means that every
charming GT-shadow at the typed finite-index subgroup is settled, i.e.
`ker(T)=N`; characteristicity of a p-kernel says nothing about this universal
shadow condition.

Corollary 3.5 of the GT-shadow paper only says that for every typed
`N in NFI_PB4(B4)` there exists some isolated `K <= N`.  It does not say that
the ANUPQ kernel is isolated or that it is the `K` supplied by the
corollary.  Likewise, the intersection result (Proposition 3.6) applies
only after both intersected subgroups have already been proved typed and
isolated.  Thus Corollary 3.5 cannot be used to repair the missing bridge
after the fact.

### 3. No correction-fiber type exists in the receipt

A correction-fiber consumer needs an explicit finite extension

```text
1 -> C -> P --pi--> Q0 -> 1
```

with a checked map `pi` on the six images.  It must then enumerate every
correction in the declared finite kernel/derived charming fiber and replay
both hexagons, the pentagon, charming, and onto predicates on each lift.

The direct-p receipt has PC coordinates for six images but no `pi:P->Q0`, no
kernel `C`, no action of the correction kernel, and no typed source/refinement
map.  Therefore a row `(m,f)` cannot be reduced through this receipt to a
well-defined finite correction set.  Enumerating arbitrary PC elements would
be a different group and would not be the requested correction fiber.

## Outside-648 labeling is also not available

The canonical `search/certs/ihnec_r4b_run_20260801.json` contains a 972-row
`shadows_sample` of `(m,f)` and the scan accounting (`shadow_total=972`), but
it does not contain a per-row arithmetic/non-arithmetic label or a proof that
the complement of an inferred 324-row subset is the outside orbit.  The
canonical word-key artifact binds the 972 words/keys, but likewise has no
`outside_648` membership field.

Consequently the requested “at least one outside orbit” cannot be obtained
by row order, cardinality (`972-324=648`), or complement guessing.  A
consumer must fail closed until an exact per-row label artifact is supplied
and independently bound to both canonical files.

## Correct one-way reduction argument (conditional)

The valid monotonicity statement is the following.  Suppose, independently,
that `K <= M` are typed finite-index normal PB4 subgroups, the canonical
reduction map

```text
R_{K,M}: GT^heart(K) -> GT^heart(M)
```

exists, and a source lift at `K` satisfies the GT equations.  Then its
reduction is a GT-shadow at `M`; in particular it satisfies the paper's
pentagon at `M`.  Hence, for a target `t in GT^heart(M)`, a correctly
identified pentagon failure at `M` implies

```text
fiber_{K -> M}(t) = empty
```

for every such `K <= M`.  This is one-way: a finite word defect in an
abstract presentation is not yet a typed pentagon failure, and a 972-row
ledger is not a source-fiber enumeration.

If `M` is first proved isolated, Corollary 3.5 supplies an isolated refinement
below any typed finite-index window.  That cofinality statement becomes useful
only after the typed `M`, its shadow membership, and the pentagon-defect
identification have been established; it does not make the direct-p kernel
isolated.

## Minimal data needed to resume

The smallest sound next contract is:

1. **Typed PB4 certificate:** explicit `PB4 -> Q` generator images, relator
   replay, `Delta_4^2`/`K(0,5)` factorization, finite index, and a proof of
   B4-normal kernel inclusion for the raw A.18 presentation.
2. **Typed action certificate:** the induced `B4 -> Aut(H_A)` (or directly
   `B4 -> Aut(P)`) with all six generator images and action-relator replay.
3. **Q0 extension certificate:** explicit `pi:P -> Q0`, kernel order and
   complete elements/derived-charming subset, plus the exact lift formula for
   every correction `c`.
4. **Outside-label certificate:** 972 records keyed by the frozen word-key
   rows, with exact `(m,f)`, arithmetic/outside membership, and a
   producer-independent replay of that membership; no complement inference.
5. **Source-fiber certificate:** for a declared typed `K <= M`, complete
   `GT^heart(K)` source rows and the exact reduction map, with all hexagon,
   pentagon, charming, and onto outcomes.  To claim global A, also bind the
   cofinal isolated-refinement theorem to this typed window.
6. **Defect bridge:** prove that the receipt's unconditional `Dtilde` is the
   paper pentagon word for the same orientation (`x51=x15`, rho direction,
   and condition-I/PENT-FORM' hypotheses), and prove the required quotient
   inclusion from the typed PB4 window.

Only after items 1–4 can a full correction consumer be specified; only after
items 5–6 can it emit a zero-fiber A witness.  Until then the correct status
is `STOP_TYPE_BRIDGE_MISSING`, not `B4_A_ZERO_FIBER` and not terminal A.

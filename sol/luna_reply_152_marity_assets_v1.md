# M-ARITY-142B asset reduction audit (version 1)

## Executive result

The four `C_M` maps are recoverable exactly from the canonical braid
definition, but they are present only as paper/source text, not as a
machine-bound artifact.  The M quotient is also constructible from existing
GAP source and finite certificates, but its raw marked generator images and
named-intersection certificate are not frozen in any checked-in artifact.
The PB4 `7^41` PC presentation and the map `PB4 -> R` are genuinely
absent.  The 972-row typed fiber table is absent.

Thus the blocker is reduced, but not removed: a versioned producer still must
export the PB4 PC presentation/map, freeze the four reductions and M images,
and enumerate the fibers.  No local GAP, workflow, or git operation was used.

## Exact four maps (`p_i`)

The maps are defined in
`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:65-76` and checked
again in `docs/notes/b4_theorem_check_v1.md:41-80`.  They are the ordered
strand-forgetting maps (`PB4 -> PB3`), with source labels

```text
[x12, x13, x14, x23, x24, x34]
```

and target labels `[y12,y13,y23]` (the surviving strands are relabelled in
order):

```text
p1 = [ [],   [],   [],   [y12], [y13], [y23] ]
p2 = [ [],   [y12],[y13],[],    [],    [y23] ]
p3 = [ [y12],[],   [y13],[],    [y23], []    ]
p4 = [ [y12],[y13],[],   [y23], [],    []     ]
```

These are mathematically sufficient as map definitions, and the cited note
supplies the conjugation identities

```text
p4 o c_(sigma3^-1) = p3
p3 o c_(sigma2^-1) = p2
p2 o c_(sigma1^-1) = p1.
```

What does not exist is a JSON/receipt artifact containing these six images per
map, relation replay, source/target presentation hashes, and a digest.  The
existing five `A.18` substitutions are a different object: they are the five
pentagon coface substitutions in
`search/d972_b4_typed_bundle_v2.g:261-266`, not the four `p_i` used in
`C_M`.

## M quotient: what exists and what does not

There are two independently useful source lanes.

1. `search/probe/wac_v1/ihnec_r4b_run.g:214-255` constructs the block-diagonal
   marked quotient from `XM := DirectSumPerm(g9.x,27,Xperm,9)` and
   `YM := DirectSumPerm(g9.y,27,Yperm,9)`, then checks

   ```text
   |PB3/M| = 1469664 = 2916*504
   M_ord = 18
   charming(M) = [0,2,3,5,6,8,9,11,12,14,15,17]
   ```

   The checked-in summary is
   `search/certs/ihnec_r4b_run_20260801.json` (SHA-256
   `fdf5fd367cdd00e4aafde1ac4ef3708e6f3efd338f7b7945646879e0002fd2`),
   but it contains orders, scan counts, and a capped shadow sample—not the
   `XM/YM` permutation arrays or a marked presentation.

2. `search/d972_b4_typed_bundle_v2.g:508-529` constructs the more explicit
   component binding.  Its keys are

   ```text
   m_binding.intersection_definition = "M=K^(9) intersect N_S4"
   m_binding.components = [K9, N_S4]
   component degrees = 17496, 3024
   combined_degree = 20520
   combined_order = 8817984
   combined_pure_kernel_order = 1469664
   ```

   The raw `generator_images` are generated in memory for both components and
   the combined action.  Crucially, the same producer sets
   `kernel_certificate = "MISSING_NAMED_INTERSECTION_PROOF"` (line 511).
   Its certificate also records `fibers.source_full_fiber=false`,
   `fibers.target_full_fiber=false`, `arithmetic_count=fail`, and
   `outside_count=fail` at lines 585-589.  Therefore this source does not
   provide a typed M proof or full fibers.

The existing factor files `certificates/K9.v1.json` and
`certificates/S4.v2.json` freeze their separate finite data, but neither
contains the PB4 reductions or the combined M marked images.  The 972-row
`search/certs/nf972_sourcemap_b_tuples_v3_20260804.json` is a K9/S4 roof
coordinate table, not a `PB4 -> M` or `Ktilde -> M` fiber table.

## PB4 presentation/map inventory

`search/probe/b4_cal_v1/p1_build_R.g` constructs `PB4fp` and

```text
R := Pq(PB4fp : Prime:=7, ClassBound:=4, Exponent:=7)
```

and obtains the order `7^41` when the run reaches the order check.  It
does not export `Pcgs(R)`, relative orders, power/conjugate collector
relations, six generator images, or a canonical `PB4 -> R` map.  Its own
comments explicitly defer B4-EXQ-3 and P2/P3.  The associated log stops in
`DirectFactorsOfGroup(R)` and contains no presentation data.

The canonical finite-image files bind only the F6 K(0,5) presentation:

```text
search/certs/d972_b4_p2_magnus_input_v2_20260816.json
  source SHA       c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
  relators         158
  roof rows        972
search/certs/d972_b4_word_key_artifact_v1_20260816.json
  file SHA         564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
  canonical rows   972
```

These are not a PB4 PC presentation and cannot be used to infer one.

## Dependency graph

```text
canonical F6/roof artifacts (158, 972; present)
        ├── direct K(0,5) / A.18 five blocks (present, finite-only)
        ├── four p_i strand-forgetting maps (paper-exact, no artifact)
        └── M=K^(9)∩N_S4 quotient
              ├── IH-NEC / NF972 block-diagonal source (present)
              ├── raw XM/YM image export (dynamic only)
              └── named-intersection certificate (missing)

PB4 presentation + PB4→R + ker = N~* (missing)
        └── C_M = ⋂ p_i^-1(M)
                └── K~ = C_M ∩ N~*
                        └── 972 source/target reduction fibers
                                └── helper-disjoint typed checker
```

The paper-only argument in `sol/sol_reply_143_typedfiber.md` proves a uniform
existence witness algebraically and states that a new `m972_b4_fiber.g` and
`check_b4_m972_fiber.py` are unnecessary (`:247-252`).  The same reply states
that no independent checker or Lean certificate exists (`:520-523`).  This is
why the paper claim “972 nonempty fibers” cannot be substituted for the
requested lossless row artifact.

## `B4_stable` contradiction: mathematical resolution

The hardened side is the mathematically correct type.

* `M=K^(9) intersect N_S4` is a PB3/PB3-NFI target.  It is not itself a
  B4-stable subgroup; this is stated in `sol/sol_reply_152_pushback.md:187`
  and encoded by `check_d972_b4_typed_promotion_hardened_v1.py:18,260-269`.
* The B4 object is the coface-derived core/refinement
  `C_M = intersection_i p_i^-1(M)`, and then
  `Ktilde = C_M intersect Ntilde*`.  CORE-4 in the two theorem notes
  proves the B4 normality of the intersection, not of `M` itself.
* `search/check_d972_b4_typed_bundle_v2.py:438` independently enforces the
  same separation by rejecting `B4_stable` inside `m_binding`.
* The old `search/d972_b4_typed_promotion_v1.py:482-490` requirement
  `M_binding.B4_stable=True` is stale/incorrect for this target.  It must not
  be satisfied by adding a false field; v2 should separate `m_pb3` from
  `b4_refinement`.

## Smallest sufficient versioned producer

The remaining implementation can be made precise without changing workflow
YAML or the old v1 gate:

1. Add a static `reduction-maps/v1` artifact encoding the four six-to-three
   generator-image rows above, relation replay, the two presentations, and a
   source digest of the theorem-note table.
2. Add a GHA-only M exporter beside `ihnec_r4b_run.g` that writes the raw
   `XM/YM` (or the pure-kernel 20,520-point component images), component
   relators/order/kernel replay, and the named equality
   `M=K^(9) intersect N_S4`.  The existing `ihnec` summary is insufficient
   because its generator arrays are not serialized.
3. Add a versioned PB4 producer that stops immediately after `Pq`/`Size(R)`
   and emits the 41-PC-generator collector presentation plus the six
   `PB4→R` images.  It must not call `DirectFactorsOfGroup`.
4. In the same versioned lane, construct `C_M`, intersect with the exported
   kernel `Ntilde*`, and emit all 972 canonical rows.  Each row must
   include source/target key, reduced PC representative, image in M, and raw
   charming/hexagon/SURJ/pentagon/(2.20) replay.  The current typed bundle's
   one `PreImagesRepresentative` per row is not a full fiber.
5. The independent Python checker must rebuild all four reductions and the M
   quotient from the exported data, reject missing named-intersection proof,
   and require the existing canonical 972/486 duplicate-map contract.

## Exhaustive inventory proof

The following repository searches were run read-only:

```powershell
rg --files | rg -i "d972.*typed|typed.*d972|m972|marity"
rg -n -i "d972-b4-evidence/(m-pb3|fibers|pb4|cofaces)|pb4_presentation|source_full_fiber|target_full_fiber|M_NAMED_INTERSECTION_PROOF|FULL_972_SETTLED_ONTO_FIBER_CERTIFICATE" search sol docs
```

The first search finds the typed scripts/contracts and prior reports, but no
`m972`/`marity` producer or certificate.  The second finds only schema keys,
validators, and the explicit `MISSING_NAMED_INTERSECTION_PROOF` /
`source_full_fiber=false` markers; no evidence bundle satisfies those keys.

The no-GAP Python checks run during this audit were:

```text
D972_B4_TYPED_BUNDLE_V2_SELFTEST_PASS
TYPED_PROMOTION_SELFTEST_PASS
HARDENING_SELFTEST_PASS receipt_only_forgery=covered marked_rho=required m_type_confusion=covered
```

These confirm fail-closed checker behavior only.  They do not create the
missing PB4 presentation or fibers.

## Status

`M-ARITY-142B`: **PARTIALLY REDUCED, STILL BLOCKED**.  The four `p_i` maps
can be frozen directly from the canonical notes; M’s finite quotient can be
exported from existing source; the named M intersection, PB4 PC presentation,
and all 972 typed reduction fibers still require a new versioned GHA producer.

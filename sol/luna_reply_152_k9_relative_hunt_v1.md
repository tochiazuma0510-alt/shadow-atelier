# Luna reply 152 — k=9 relative 3-primary hunt v1

Date: 2026-08-17  
Scope: the preregistered split abelian (C_9)-module layer immediately below
(M=K^{(9)}\cap N_{S_4}). No local GAP run, workflow dispatch, or arithmetic
label inference was performed.

## Design and finite universe

The producer is
`search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v1.g` and the independent
checker is `search/check_d972_b4_k9_relative_c3_v1.py`.

The six pure (PB_4) edge coordinates are frozen as

```text
(12, 13, 14, 23, 24, 34).
```

For every (z\in(\mathbb Z/9)^6), use the split graph quotient inside
(M\times C_9), with the canonical (PB_3) marking

```text
x12 -> (X, z12),  x13 -> (X^-1 Y^-1, z13),  x23 -> (Y, z23).
```

The exact finite universe is all (z) for which every strand permutation in
the (B_3) (respectively (B_4)) quotient sends (z) to (u z) for some
(u\in(\mathbb Z/9)^\times). This is the precise kernel-stability test for
the (C_9) module, including the possible inversion action. Only vectors
with

```text
z12 + z13 + z23 = 3 or 6 (mod 9)
```

are retained: the pure center then has exact order 3, so the extension is
actually relative to the roof rather than a character factoring through it.

The exhaustive cardinalities are fixed by both producer selftest and Python
checker selftest:

| universe | count |
|---|---:|
| all stable vectors (union) | 81 |
| (B_3)-stable | 81 |
| (B_4)-stable | 9 |
| active (B_3) vectors | 54 |
| active (B_4) vectors | 6 |

The (C_3) coefficient layer is thereby included as the reduction modulo 3;
its center value is always zero, while (C_9) is the first cyclic 3-primary
layer that can see the center with order 3. This explains why a raw (C_3)
character hunt is empty for this target.

## What the GHA run will certify

For each of the 54 active (B_3)-stable vectors (the six (B_4)-stable ones
are marked in the same rows), GAP constructs the graph subgroup in
(M\times C_9), checks the order-3 central element, and checks that the
derived (F_2)-lift projects bijectively to (M). For all 972 frozen roof
word rows it then evaluates the two reduced hexagons and generation in that
unique derived lift, recording a lossless 972-bit row vector and exact failure
indices.

The receipt is intentionally fail-closed:

```text
arithmetic_label = UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE
outside_label    = UNAVAILABLE_TYPED_OUTSIDE_LABEL
terminal_allowed = false
```

Thus a failed row is a finite non-lift candidate for the explicitly typed
split (C_9) extension, but it is not promoted to terminal A without an
independent arithmetic/outside bridge. An all-pass result is only a negative
result for this finite module layer; it does not prove B or global/cofinal
genuine lifting.

Nonsplit (H^2) classes, higher-dimensional (mathbf F_3)-modules,
non-abelian chief factors, and promotion to original profinite GT are outside
this preregistered v1 universe and are listed as `scope_out` in the receipt.

## Checks and dispatch

No-GAP checks:

```text
python search/check_d972_b4_k9_relative_c3_v1.py --selftest
```

Expected:

```text
D972_B4_K9_RELATIVE_C3_V1_SELFTEST_PASS {'all_stable': 81, 'B3_stable': 81, 'B4_stable': 9, 'B3_center_active': 54, 'B4_center_active': 6}
```

Exact GHA dispatch command for the parent (after committing these versioned
files; no local GAP):

```text
gh workflow run gap-run.yml --ref <commit-sha> `
  -f script=search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v1.g `
  -f preamble='D972_B4_K9_RELATIVE_C3_OUTPUT:="ci/out/d972_b4_k9_relative_c3_v1.json";;' `
  -f out_dir=ci/out -f timeout_min=120 -f with_pquot_packages=true
```

Then run the independent checker on the downloaded artifact:

```text
python search/check_d972_b4_k9_relative_c3_v1.py \
  --receipt ci/out/d972_b4_k9_relative_c3_v1.json
```

Status before GHA execution: `UNKNOWN_NOT_RUN`. This lane does not claim A/B,
and it cannot supply the requested terminal outside label by itself.

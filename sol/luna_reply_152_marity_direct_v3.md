# M-ARITY direct-20 / 972 gentle-fiber boundary (v3)

Date: 2026-08-17. No local GAP, workflow edit, dispatch, or git operation
was used.

## Result

The corrected producer constructs the direct joint map
`PB3 -> GM^20 <= S_720` from the five A.18 cofaces and four literal strand
deletions. It pins source marking `[x12,x13,x23]`, roof marking
`[X,X^-1*Y^-1,Y]`, replays every PB3 relator in PB4 for all twenty blocks,
and exports identity coordinates, all three degree-720 generator arrays,
centre image/order, `N_ord`, quotient/F2 orders, their ratio, and a
`central_split` numeric status. It does not assert `M.B4_stable`.

The 972 roof rows are not absent: they are losslessly archived in
`d972_b4_p2_magnus_input_v2_20260816.json` and
`d972_b4_word_key_artifact_v1_20260816.json`. They are source F2 words and
compact target keys, not a B3 quotient action or a per-target GT/gentle
certificate. The new independent boundary therefore stops at
`BLOCKED_MISSING_TYPED_B3_EXTENSION`; it does not report zero fibers or
all-pass.

## Versioned files

* `search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g` constructs the
  direct 20-block object without the CMq^5 hierarchy.
* `search/check_d972_b4_marity_phaseb1_direct_v3.py` independently rebuilds
  MakeG9/GF8, literal deletion rows, and A.18 conversion, compares all three
  arrays and centre data, and uses SymPy Schreier-Sims for quotient/F2 orders.
* `search/check_d972_b4_marity_gentle_fiber_v1.py` independently pins all 972
  source/key rows and requires the typed B3 extension before any fiber verdict.

The fiber checker requires, for every target, lossless degree-720 images of
`sigma_1,sigma_2`, full PB3/B3 relator and B3-normality replay, an explicit
target `f` embedding into that quotient, and `(2.18)`, `(2.19)`, charming,
onto, settled, and derived-representative fields. A PB3-only action cannot
fill those fields.

## Static gates and hashes

```text
python -B search/check_d972_b4_marity_phaseb1_direct_v3.py --selftest
D972_B4_MARITY_PHASEB1_DIRECT_V3_SELFTEST_PASS
python -B search/check_d972_b4_marity_gentle_fiber_v1.py --selftest
D972_B4_MARITY_GENTLE_FIBER_V1_SELFTEST_PASS
python -B -m py_compile search/check_d972_b4_marity_phaseb1_direct_v3.py search/check_d972_b4_marity_gentle_fiber_v1.py
```

```text
4e3071e0c8bd1ff3ba185381bb6ccc9d5c353af7d2385a57c33514b77c50e619  search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g
b7ef58d087609899a4188572bd2c25989a7309eba144083933a480646dad8044  search/check_d972_b4_marity_phaseb1_direct_v3.py
57bf2a78e54af353f553d10f796a7cf4830a68b36a21281e382812ead55decd1  search/check_d972_b4_marity_gentle_fiber_v1.py
```

Independent input pins used by the fiber boundary:

```text
p2 source bytes       c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
word artifact bytes   564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
roof words            3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8
target-key set        9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
structured key tuple  32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
word rows             283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
```

## GHA execution contract

The producer may be run by the existing GAP runner with the following values;
this lane did not dispatch it:

```text
script: search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g
preamble: D972_B4_MARITY_PHASEB1_DIRECT_V3_OUTPUT := "ci/out/d972_b4_marity_phaseb1_direct_v3.json";;
out_dir: ci/out
timeout_min: 60
```

After a receipt:

```text
python -B search/check_d972_b4_marity_phaseb1_direct_v3.py --check ci/out/d972_b4_marity_phaseb1_direct_v3.json
python -B search/check_d972_b4_marity_gentle_fiber_v1.py --n3-artifact ci/out/d972_b4_marity_phaseb1_direct_v3.json
```

The first command must pass all array/order/relator-derived checks. With the
current schema the second command must exit 2 and print
`BLOCKED_MISSING_TYPED_B3_EXTENSION`. A missing receipt or producer error is
also incomplete, never a fiber result.

## Conditional centre audit

The direct receipt can make the following conditional branch machine-checkable:

```text
N3_quotient_order = 18 * 1469664
N3_F2_image_order = 1469664
center_order      = 18
```

Together with the twenty relator replays and a genuine B3-normality gate,
these equalities give the intended split `PB3/N3 ~= Q0 x C18`, with `c` the
central C18 coordinate. This is a condition on a completed receipt, not an
assertion made by this report.

Under that branch, for a genuinely charming `f` in the derived F2 subgroup,
the pure projections of the two hexagons have pairwise crossing vectors
`(u,u,0)` and `(0,u,u)`, where `u=2m+1`; their central defects cancel. The
remaining central map is `c -> c^u`, so onto is `gcd(2m+1,18)=1`. This is
the correct B3-gentle conditional audit and does not require a B4 pentagon.
It does not prove that the archived 972 rows are all typed GT(M) targets,
charming, or settled, nor that the direct PB3 intersection is B3-normal.

Consequently no finite empty-fiber certificate is issued in this phase. The
next sufficient producer addition is the lossless B3 quotient extension
(`sigma_1,sigma_2` plus relator/normality certificate) and the per-target
target-image/equation rows consumed by the new checker.

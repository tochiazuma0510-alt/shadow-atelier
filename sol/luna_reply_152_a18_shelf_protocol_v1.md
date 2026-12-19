# 152-B4 A.18 finite-image shelf protocol v1

This is a GAP-free protocol audit for the twenty fixed target runs.  The
repair selftest run was `31963239274`, checkout `32a0570511dcfd8a8f7e85f7dff42251344b1adb`;
it completed successfully and printed both the v2 serializer marker and the
v1 selftest marker.  It was a selftest only (`GAP_RUN_PREAMBLE` was empty), so
it produced no target receipt.

Pinned implementation hashes at that checkout are:

```text
v2 producer adapter  search/d972_b4_a18_finite_image_v2.g
                    de86885105cca72ea48d7da8e64fdc1ce34e2441bcaee4002919ee37dc4519d4
v1 producer          search/d972_b4_a18_finite_image_v1.g
                    f76571a14580bf27639677d7fa171e8e8f852f636cbf4c841ff2cbfde548af08
v1 checker           search/check_d972_b4_a18_finite_image_v1.py
                    24561e3835447226d8e649ea210926a2f4cc3e9c9d63bf65027275d003f6a288
```

## Target index and order

`D972_B4_A18_FINITE_TARGET_INDEX` is one-based and must be dispatched one
target per workflow run:

| index | label | order |
|---:|---|---:|
| 1 | S3 | 6 |
| 2 | S4 | 24 |
| 3 | A4 | 12 |
| 4 | A5 | 60 |
| 5 | D10 | 10 |
| 6 | D14 | 14 |
| 7 | D18 | 18 |
| 8 | D22 | 22 |
| 9 | D26 | 26 |
| 10 | PSL2_7 | 168 |
| 11 | PGL2_7 | 336 |
| 12 | PSL2_8 | 504 |
| 13 | PGL2_8 | 504 |
| 14 | PSL2_11 | 660 |
| 15 | SL2_11 | 1320 |
| 16 | PGL2_11 | 1320 |
| 17 | PSL2_13 | 1092 |
| 18 | SL2_13 | 2184 |
| 19 | M11 | 7920 |
| 20 | PSL3_3 | 5616 |

The order table is producer-pinned and independently checked by the v1
checker through the six permutation images.  Target degree is discovered by
GAP and is receipt-bound; it must not be supplied or guessed in the preamble.

## Dispatch

For target `N` and its table label `LABEL`, use this exact quote-free preamble:

```text
D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=N;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_LABEL.json";;
```

The placeholder `N` is a decimal integer 1--20 and `LABEL` must be the exact
table spelling.  The output override is deliberate: it makes the expected
summary and defect paths explicit and prevents a hand-edited label from being
silently confused with the selected index.  Do not set
`D972_B4_A18_FINITE_SHELF:="packageGT_N19"` in these twenty runs; that is a
separate typed PB4-centre rejection audit, not a K(0,5) target.

Expanded preambles (one line per run) are:

```text
1:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=1;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_S3.json";;
2:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=2;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_S4.json";;
3:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=3;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_A4.json";;
4:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=4;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_A5.json";;
5:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=5;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_D10.json";;
6:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=6;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_D14.json";;
7:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=7;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_D18.json";;
8:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=8;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_D22.json";;
9:  D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=9;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_D26.json";;
10: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=10;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PSL2_7.json";;
11: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=11;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PGL2_7.json";;
12: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=12;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PSL2_8.json";;
13: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=13;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PGL2_8.json";;
14: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=14;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PSL2_11.json";;
15: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=15;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_SL2_11.json";;
16: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=16;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PGL2_11.json";;
17: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=17;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PSL2_13.json";;
18: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=18;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_SL2_13.json";;
19: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=19;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_M11.json";;
20: D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=20;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_PSL3_3.json";;
```

One safe command template is:

```text
gh workflow run gap-run.yml --ref 32a0570511dcfd8a8f7e85f7dff42251344b1adb -f script=search/d972_b4_a18_finite_image_v2.g -f preamble='D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX=N;;D972_B4_A18_FINITE_SHELF:="gquotients";;D972_B4_A18_FINITE_OUTPUT:="ci/out/d972_b4_a18_finite_image_LABEL.json";;' -f out_dir=ci/out -f timeout_min=180 -f with_pquot_packages=true
```

Use a fresh run for every index.  `gap-run.yml` itself binds the requested
script/preamble before `Read`, requires GAP 4.16.0 and the pinned optional
packages when `with_pquot_packages=true`, and uploads the fixed artifact name
`gap-run-out`.

## Artifact and receipt collision audit

There is no cross-run GitHub artifact collision: `gap-run-out` is scoped by
the Actions run ID.  Within one run, the output names are deterministic:

```text
ci/out/d972_b4_a18_finite_image_LABEL.json
ci/out/d972_b4_a18_finite_image_LABEL.json.defect.json   (only if a defect epi exists)
```

The same `ci/out` directory also contains `driver.g`, `run.log`, and the v2
patched temporary GAP source.  Therefore downloaded artifacts must be kept in
run-specific directories such as `artifacts/319xxxxxx_LABEL/`; do not flatten
all twenty runs into one directory.  A fresh Actions checkout has no stale
receipt, and one run has one target, so the producer cannot mix target labels.
Use `out_dir=ci/out` as above so the upload captures the summary, optional
defect receipt, log, and patched source together.  The workflow's two upload
globs overlap at `ci/out`, but this does not create a second receipt or a
cross-run overwrite.

## Independent checker protocol

Only a defect receipt is a checker input.  After downloading one run into a
run-specific directory, run:

```text
python3 search/check_d972_b4_a18_finite_image_v1.py --receipt artifacts/RUN_LABEL/ci/out/d972_b4_a18_finite_image_LABEL.json.defect.json --input search/certs/d972_b4_p2_magnus_input_v2_20260816.json --words search/certs/d972_b4_word_key_artifact_v1_20260816.json --output artifacts/RUN_LABEL/ci/out/check_LABEL.json
```

The checker independently freezes the six generator order
`(x45,x14,x24,x15,x25,x12)`, all input digests, target order/degree, generated
subgroup order, all 158 raw presentation rows, all 972 D-tilde rows, and the
first defect image.  It rejects any rho-tail fields and requires
`presentation_semantics="raw_a18_18_plus_140"` and `rho_tail_used=false`.
Do not check the summary JSON as a candidate; a summary has schema
`d972-b4-a18-finite-image/v1-summary`, while the checker requires the separate
`.../v1` defect receipt.

## Status interpretation

- `UNKNOWN_RAW_A18_FINITE_IMAGE_NO_EPIMORPHISM`, `epi_count=0`: the bounded
  shelf found no epimorphism.  This is UNKNOWN, not a nonexistence proof.
- `UNKNOWN_RAW_A18_FINITE_IMAGE_ALLPASS`, `epi_count>0` and
  `defect_epi_count=0`: every returned finite epi passed the 972 rows.  This
  remains UNKNOWN and does not imply genuine closure.
- `B4_A_CANDIDATE_RAW_A18_FINITE_IMAGE`, `defect_epi_count>0`: a defect
  candidate exists and the `.defect.json` receipt must be independently
  replayed.  The producer status is not a B4 theorem.
- Checker success produces
  `B4_A_CANDIDATE_RAW_A18_FINITE_IMAGE_CROSSCHECKED`; this is still only a
  finite-image candidate.  Checker failure, missing receipt, raw-relator bad
  count, digest mismatch, or no independently replayed nonidentity defect is
  fail-closed UNKNOWN/STOP.

## Additional typed gates for any B4 promotion

A crosschecked finite defect is not sufficient to promote a B4 claim.  At
minimum, the candidate must be bound into the existing typed evidence flow,
with separate certificates for:

1. canonical F6 158/972 input and exact D-tilde replay;
2. the typed finite-image evidence and raw A.18 semantics (not rho-tail or
   PB4 data), including the five literal coface maps;
3. the PB4/K(0,5) semantic map and current-rho identity/replay
   (`check_d972_b4_a18_semantic_v1.py` and
   `check_d972_b4_158_a18_identity_v1.py` are the relevant independent
   checkers);
4. the distinct PB4 coface-derived kernel/core/refinement, with M kept typed
   as the PB3 NFI object and not labelled B4-stable;
5. isolated kernel/core and face-core gates, full 972-fiber completeness,
   pentagon D-tilde evidence, and an independently typed B4 GT pair.

The hardened typed promotion checker
`search/check_d972_b4_typed_promotion_hardened_v1.py` requires the versioned
hardening manifest, byte-bound evidence files, row/collection digests, and all
gate codes (`UNKNOWN_NO_CANONICAL_F6_158_972`,
`UNKNOWN_NO_TYPED_FINITE_IMAGE`, `UNKNOWN_NO_PB4_SEMANTIC_MAP`,
`UNKNOWN_NO_FIVE_COFASE_BINDING`, `UNKNOWN_NO_M_BINDING`,
`UNKNOWN_NO_KERNEL_CORE_ISOLATED`, `UNKNOWN_FACE_CORE_VACUOUS`,
`UNKNOWN_NO_FULL_FIBER_COMPLETENESS`, `UNKNOWN_NO_PENTAGON_D_TILDE`, and
`UNKNOWN_NO_B4_GT_PAIR`).  It also requires the separate B4 refinement binding
and rejects `M_binding.B4_stable` as a type error.  None of these gates is
automatically supplied by a finite shelf run or by the v1 finite-image
checker.

No local GAP was run, no implementation file was changed, and no workflow was
dispatched by this audit.

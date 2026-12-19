# Luna 159n/159o producer addendum - literal A.18 p2-v14 and p3-v5

## Outcome and grade

The versioned literal-A.18 repairs completed in the unchanged Linux `gap-run`
workflow. Both runs consumed the page-49 A.18 generator-image products in
their written order, passed all ten source-relator rows in the bounded Artin
canary and the marked Q4 quotient, and rejected the old per-word reversal at
`phi12_3_4`, relator 1 before maps, BFS, or any census.

| prime-local run | run | commit | producer terminal |
|---|---:|---|---|
| p2-v14 | `32660080668` | `a2cdcd2c95d5ac031bb45641132a4f9a16935a08` | `PENT159N_P2_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_REQUIRED` |
| p3-v5 | `32661138818` | `2982f81cf10ae2b10ad00fe11474693c0640881e` | `PENT159N_P3_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_COMPLETE` |

These are producer/GHA candidates. Receipt-and-manifest checker handoffs were
made by the parent broker, but no checker source, verdict, or report was opened
or imported here; this addendum therefore makes no cross-checked claim.

## Immutable GHA outputs

| artifact | bytes | SHA-256 |
|---|---:|---|
| `ci/pent159n_p2_v14_artifacts_32660080668/d972_pent_interleave_canary_p2_receipt_v14_20260824.json` | 234,702 | `2722e4acfd7087a613bdc63b15a8741c34c84480658682565e3b5af833f75ed5` |
| `ci/pent159n_p2_v14_artifacts_32660080668/run.log` | 8,706 | `65c148afaaab8e8ae2486c4d9a8d6c37dc474422011ff8d565bd8f3897cee49e` |
| `ci/pent159n_p2_v14_artifacts_32660080668/d972_pent_interleave_canary_p2_outer_effective_v14.g` | 19,822 | `61d36d5d47ea44ab6cc43c532a65273fc387a66c74b5baecb7c71b97af43b86d` |
| `ci/pent159n_p2_v14_artifacts_32660080668/d972_pent_interleave_canary_p2_math_effective_v14.g` | 56,724 | `c0085eea895d3ec9282af130ae77f3cbded9082e71e81a9b88fbec11284b5d63` |
| `ci/pent159n_p3_v5_artifacts_32661138818/d972_pent_interleave_canary_p3_receipt_v5_20260824.json` | 5,223,102 | `8838dbfecbb8f487265801de860c91207de56e4acf5e98088e6d9cd161390530` |
| `ci/pent159n_p3_v5_artifacts_32661138818/run.log` | 9,337 | `7d69cdc5a546b4d05b69ed1b78770c670d4c277b3ed2246ad01ee7383d2a4dac` |
| `ci/pent159n_p3_v5_artifacts_32661138818/d972_pent_interleave_canary_p3_outer_effective_v5.g` | 22,325 | `c8c80e647a926ed33ac3795924f173bf162611a4f5d4325ac9441eeac84813ab` |
| `ci/pent159n_p3_v5_artifacts_32661138818/d972_pent_interleave_canary_p3_math_effective_v5.g` | 56,816 | `bf7c81cf593309ea63f0e411174e1bb04f1e075455a08b3e7a06e091d017936a` |

Both logs contain every required receipt/final/outer/generator marker and none
of `Syntax error:`, `Syntax warning:`, `Unbound global variable`, or `Error,`.
The downloaded generated-source hashes equal the preregistered pins.

## Literal A.18 repair that was measured

The PDF pin is
`c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33`
(602,485 bytes), original PDF page 49, formula (A.18). With PB4 generator
order `[x12,x13,x14,x23,x24,x34]`, both runs used exactly

```text
phi234    [[4],[5],[6]]
phi12_3_4 [[2,4],[3,5],[6]]
phi1_23_4 [[1,2],[3],[5,6]]
phi1_2_34 [[1],[2,3],[4,5]]
phi123    [[1],[2],[4]]
```

This bridge is the identity: no `Paper()` reversal is applied to an A.18
generator image. The separate Dpap outer-factor bridge remains

```text
literal paper: A^-1 * B^-1 * C * E * F
native GAP:    F * E * C * B^-1 * A^-1
```

For each prime, the finite Artin canary recorded 10/10 literal identities and
rejected the old reversed `phi12_3_4` relator-1 row. After Q4 construction and
before maps/BFS/census, the authoritative Q4 gate also recorded 10/10 literal
identities and rejected that same mutant. The coface maps, Dpap contexts, and
complete control then used the admitted literal table only.

## Separate prime-local measurements

| datum | p2-v14 | p3-v5 |
|---|---:|---:|
| `Q2` order | 128 | 2,187 |
| `Q3` order | 512 | 19,683 |
| `Q4` order | 67,108,864 | 2,541,865,828,329 |
| deletion/coface maps | 4 / 5 | 4 / 5 |
| complete commutator rows | 8 | 27 |
| nonidentity instrument defects | 4 | 18 |
| distinct nonidentity defect classes | 1 | 2 |
| actual raw pairs | 512 | 19,683 |
| actual charming+onto survivors | 8 | 18 |
| nonidentity actual-survivor defects | 0 | 0 |

Thus both exact finite windows are producer-observed instrument-sensitive and
actual-charming-blind. In particular, the p3 run was independently authorized
as a bounded prime-local repair; it did not import the p2 outcome as a
mathematical premise.

The actual-five-coface destructive-control ledgers were complete:

| ledger entry | p2-v14 | p3-v5 |
|---|---:|---:|
| complete Q2 rows | 128 | 2,187 |
| literal/mutant residual-distinct rows | 64 | 1,620 |
| residual-commutator-nonidentity rows | 0 | 972 |
| rows with a noncommuting factor pair | 96 | 1,944 |
| distinct and factor-noncommuting rows | 64 | 1,620 |
| total noncommuting factor pairs | 896 | 18,144 |

The arbitrary S3 example was calibration-only. Each pass was witnessed on an
actual complete-Q2 row by both residual distinction and a noncommuting pair
among the five homomorphism-gated coface factors.

## Frozen producer contracts

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_literal_a18_p2_overlay_v14.g` | 11,655 | `f06fd415816deeaac12ae70d98b0125f58a39ab78dbced578c97b0b9102ae1d8` |
| `search/d972_pent_interleave_canary_p2_v14.g` | 10,804 | `0455ca2531c90cf28994c9eb8319aa95016f22b7b57fe5b1d5f2477e24c648f1` |
| `search/certs/d972_pent_interleave_canary_p2_prereg_v14_20260824.json` | 5,901 | `8fdb3baaccd4a2be77159d6a6717ab8dae0c9c103fde949c4613484a414529a2` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v14_20260824.json` | 7,566 | `199178782a709723e215e37e6be32346ce369b6ad4335679a0770d64ec3d6fe2` |
| `search/d972_pent_interleave_literal_a18_p3_overlay_v5.g` | 11,501 | `99d3b67d2fc7b0661505a37b8925ac60b88b6195059d3c2e6df1e41c6431b50f` |
| `search/d972_pent_interleave_canary_p3_control_overlay_v5.g` | 5,342 | `ed4f66247e7a13aedf2c782223cf5f5a4bbbe48554ba71e6f4b210da28599052` |
| `search/d972_pent_interleave_canary_p3_v5.g` | 9,557 | `86223bc410ee1fd9f2c9143d5de291e5d91e3ca7fc898db21421ab3df0f64130` |
| `search/certs/d972_pent_interleave_canary_p3_prereg_v5_20260824.json` | 7,908 | `f0d14647a69184be7b03e188ac1cd42b28adf6b4e04375aa304410c80f89c244` |
| `search/certs/d972_pent_interleave_canary_p3_manifest_v5_20260824.json` | 9,376 | `0cb50bd91f65611f52643de082ba9f317b75716ee12545c7e4a285cde61cfe9e` |

Both dispatches used the existing `.github/workflows/gap-run.yml` with empty
`preamble`, `out_dir=ci/out`, `timeout_min=180`, and
`with_pquot_packages=true`; the scripts were respectively
`search/d972_pent_interleave_canary_p2_v14.g` and
`search/d972_pent_interleave_canary_p3_v5.g`.

## Scope boundary and firewall

These two observations stay separate and prime-local. Their common
actual-charming blindness is not generalized to every class-3 prime and does
not name K2. The p-specific M containment, K1/D4p isolation and diamond layer,
complete row-36 fibre, mode/rung selection, and `CLAIM-COVER-PENT-CANARY-2`
remain outside these bounded receipts.

The producer/checker firewall remained closed. No checker source, checker
verdict, or checker report was opened or imported. This child performed no
git mutation, commit, push, GHA dispatch, workflow edit, es7ops call, main Sol
reply edit, or overwrite of any frozen p2/p3 version. During static audit, one
read-only `git diff --no-index` invocation compared two producer-side files in
`%TEMP%`; it touched no repository history, index, credentials, or task data.

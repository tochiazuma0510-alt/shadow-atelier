# Luna reply 171 — R07 full-E4 joint-orbit preflight v1

Date: 2026-08-27. Scope was the bounded mechanical preflight in task 171.
No full orbit, GHA, git, GAP, credential access, or parallel process was
used. Only the four authorized new files were created.

## 1. Authorized outputs and final pins

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_full_e4_joint_orbit_preflight_v1.py` | 10890 | `a61cd58a4825c07993e0e51bc19179f83dc761768335f92d5d6073b22b1345d2` |
| `crosscheck/check_d972_r07_full_e4_joint_orbit_preflight_v1.py` | 4895 | `2421f6eababa2fd57b8849efea8ad5a63cd65b5f7bb8481a176353b89a7dc57b` |
| `search/certs/d972_r07_full_e4_joint_orbit_preflight_v1_20260827.json` | 18635 | `92d3dae103fbeaf8543b71016e7fe8c8e9e2df9adaaecf56f8cdb78684113fee` |
| `sol/luna_reply_171_r07_full_e4_joint_orbit_preflight_v1.md` | (this file) | computed after writing |

All consumed bytes were pinned in the certificate. Principal source pins:

| path | bytes | SHA-256 |
|---|---:|---|
| `sol/luna_task_171_r07_full_e4_joint_orbit_preflight_v1.md` | 6569 | `771d69b42eeba08483d096f43c2da6db6ad7af12942f0dc77dd662929e2e8402` |
| `sol/proof_r07_full_e4_joint_orbit_selector_v109.md` | 11228 | `3224f0be545ac1ffe1d3c674087b30f55c0eb97fda0bd7702eb5f85b768255f0` |
| `sol/proof_pb4_eleven_relator_presentation_equality_v108.md` | 6742 | `4a228f2b055fae7657ac5ca5b2e242eb05afcb04f6fb75ae79e9e776b3bca42f` |
| `sol/luna_task_157ee_b345_joint_kernel_qstar_closure.md` | 11226 | `64a32c0b7e3d4efc41ddb8e0e7036282b0b5430d9ab46bbfe125b588478a95d4` |
| `sol/luna_reply_157ee_b345_joint_kernel_qstar_closure.md` | 4118 | `53f20c2cb1395b8ff59ee961e1d5a14d55156a488eb6fa49edefed5dd7619eee` |
| `search/d972_b345_joint_kernel_qstar_closure_v1.py` | 67945 | `06ba6cf361957db3e339d48d14b3d4fbc689de9642e3f96273fbe8f3160e76dc` |
| `search/check_d972_b345_joint_kernel_qstar_closure_v2.py` | 5942 | `5c3b03af26a47f00fbfbd8484e17c591c5399ac708e566506d726d5dbd03ba88` |
| `sol/luna_task_157eg_b345_full_d2_dual_correlation.md` | 16187 | `22b649c178ea1a821a5d67973b39c58f6a7395b6bc6a407a36a493f9ce19720e` |
| `sol/luna_reply_157eg_b345_full_d2_dual_correlation.md` | 9795 | `12a1e5feafebe97d694b15c09063a50fac7a471d0528c0f210373c18c9a0445f` |
| `search/d972_b345_full_d2_dual_correlation_v1.py` | 78832 | `6903b745be2c005c573d7a368beb826d5f411f0f4a353eeedf3a8cccbc9fde52` |
| `search/check_d972_b345_full_d2_dual_correlation_v1.py` | 66571 | `311dc9413012542e489c9b2b7cd38e6008b81b6b8854e5e49d8d56285a457358` |
| `sol/luna_task_157en_b345_target6_dual_colgen_v2.md` | 16017 | `0c650d358662d3d8e3eaf8fa67eac50ff8d64e35522348cfe634ead02f7c0ee8` |
| `sol/luna_reply_157em_b345_target6_dual_colgen.md` | 39427 | `70fc6a91a1e10316b5ef2c8ad497e4fc61479866de28b80e0402de92c1065b58` |
| `search/d972_b345_target6_dual_colgen_v2.py` | 444497 | `b361dc5e7b025bb7efe3507b145e5480c6c67dfecc2e712134a8d521585e73c7` |
| `search/check_d972_b345_target6_dual_colgen_v2.py` | 275320 | `9b135f22f8687532a10d42c2332b65239709a74df4b9d0de74b17da0430ec99f` |
| `ci/b345_157ee_artifacts_32359956713/d972_b345_joint_kernel_qstar_closure_v1.json` | 2166036 | `1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df` |
| `ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json` | 14603356 | `54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135` |

## 2. Commands and terminal

Serial bounded commands and exact output:

```text
python -B search/d972_r07_full_e4_joint_orbit_preflight_v1.py
R07_FULL_E4_ORBIT_PREFLIGHT_UNKNOWN_INPUT
toy_theorem=PASS_TOY_ONLY fox_pairs=0 full_orbit=0

python -B crosscheck/check_d972_r07_full_e4_joint_orbit_preflight_v1.py
R07_FULL_E4_ORBIT_PREFLIGHT_CHECKER_PASS {"full_orbit": false, "raw_fox": "UNKNOWN_FAIL_CLOSED", "status": "CROSSCHECKED_BOUNDED_PREFLIGHT", "terminal": "R07_FULL_E4_ORBIT_PREFLIGHT_UNKNOWN_INPUT", "toy": "PASS_TOY_ONLY"}
```

Producer/checker were run serially twice from the clean repository input
surface. Certificate digest was
`92d3dae103fbeaf8543b71016e7fe8c8e9e2df9adaaecf56f8cdb78684113fee` on both
producer runs; the checker did not alter it. No scratch file was left in the
repository.

The 157ee input terminal is `B345_JOINT_KERNEL_QSTAR_CLOSED`. The 157en input
terminal is `B345_E4_D2_COLGEN_TARGET6_UNKNOWN_RESOURCE` with reason
`common_math_soft_deadline_seconds`; it was not promoted to an obstruction.

## 3. Reconstruction audit

The public artifact independently confirms 31 context rows and 46 named
aliases, with context-row digest
`bf07578f91f5ed66e6ddddd4ef83dafa45817a29df066940bbfbd53cdd00f6`, and the
presentation counts 6318 Gamma edges, 104 x/y action rows, and 19 Q0 rows.
It exposes 26 record lengths and
`words_sha256=08d11c68dcbacc1b81e5e2732eedcbc41df82a16c8a0f97dfbbb13d6accee24f`,
but not the 26 signed F2 words. Counts and digests were not treated as
normal-closure completeness.

| object | result | boundary |
|---|---|---|
| `E4 = Q4 x Pi4[3]` multiplication/evaluation | UNKNOWN | No typed Q4/Pi4 operation object is present in the pinned public inputs. |
| target6 `(X0,Y0),(X0,Z0),(Y0,Z0)` substitutions | PASS-PAPER-PIN-ONLY | The three LaTeX substitutions are present in v109; no raw evaluation was claimed. |
| fixed-prefix raw `Sigma_E` | UNKNOWN | v109 states the formula, but the artifact is not a typed raw evaluator. |
| 31 contexts / 46 aliases | PASS-PUBLIC-REGISTRY-ONLY | Exact counts and row digest checked. |
| 6318+104+19 roster | PARTIAL | Counts are checked; 26 record words cannot be expanded from the pinned manifest. |
| eleven PB4 D2 relators | PASS-PRESENTATION-PIN-BUT-RAW-E4-ROWS-UNKNOWN | v108 pins `D972Q3PureRelations(4)`; no full-E4 sparse rows are exposed here. |

Static bindings include producer `p_eval` (153, 593, 598–603),
`internal_relations` (490, 1037–1038), `action_relations` (542, 1039–1040),
`q0_relations` (619, 1043–1044), and `build_instrumented_prefix` (969).
The target6 producer has `RecoveryMap` and block-commit/recovery paths; its
checker has `independent_correlation` (1838, 3711, 3842, 5038, 5044, 5128)
and `reverse_lift` (1749, 3831, 5004, 5128). These are integration bindings,
not execution of the orbit.

## 4. Fox and toy checks

The required actual sample is at least 100 `(u,r)` pairs, including inverse,
product, both source generators, same-context pairs, and negative convention
mutations. It was **not run**: typed E4 multiplication/evaluation, raw
relation words, and raw eleven-row encoding are missing. Certificate fields
are `pairs_run=0`, `positive=UNKNOWN_MISSING_TYPED_E4_AND_WORDS`,
`same_context_pairs=UNKNOWN`, `negative=NOT_RUN_FAIL_CLOSED`, and
`PROJECTED_KERNEL_RAW_ADDITIVITY_UNKNOWN`. This is an input boundary, not a
zero result.

The small nonabelian toy was exhaustive: marked `S3` (order 6), normal roster
`x^2,y^2,(xy)^3`, three sign context maps with common kernel order 3, 18
relation-orbit columns, and an exp3 coordinate. Independently generated orbit
span and `(Sigma,exp3)` image both have size 27; unconjugated rows have span
size 9, so the orbit is load-bearing. Result: `PASS_TOY_ONLY`, never an E4
claim.

Mutation coverage is bounded and explicit: source-pin rejection, artifact-byte
pin rejection, context-count schema rejection, strict toy orbit-span gap, and
forbidden full-orbit terminal rejection all passed. No mutation result is a
substitute for unavailable raw E4 canaries.

## 5. Integration and successor shape

A successor should register a second provenance-bearing family with columns
`(relation_id, context_state, section_word)`, materialize each conjugate word,
and feed it into the existing target6 echelon/recovery map. The two exp3
coordinates remain outside PB4 D2 translations. Existing raw reduction, dual
lift, complete correlation, transactional block commit, direct replay, and
authenticated task-168/169 checkpoint inputs can be reused only with current
signs and with projected coefficients kept distinct from raw rows. Old v108
seeds must be quarantined for the fresh g760 target; no projected checkpoint
determines the raw solution.

A positive search may stop after enough ACTIVE columns with complete
provenance. A negative proof requires complete correlation over both D2 and
correction-orbit families. Current resource result is `UNKNOWN_RESOURCE`; no
toy timing was extrapolated. Recommended GHA successor gates are byte/SHA
pins for every input, pre-existing-output rejection, exactly one terminal
marker, JSON status/count/coverage gates, full-log-on-failure, and hard
distinction between UNKNOWN_INPUT, resource stop, and mathematical obstruction.

full-E4 orbit theorem received a bounded mechanical preflight only
no complete correction orbit was enumerated
positive target6 at one abelian relation-module layer is not literal A18
no cofinal lift / fake / Ihara witness declared

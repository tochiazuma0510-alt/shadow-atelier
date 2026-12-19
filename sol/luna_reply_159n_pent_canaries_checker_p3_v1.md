# 159n p=3 immutable-receipt crosscheck — semantic bridge STOP

## Outcome

**STOP at the first semantic datum.** The p=3 receipt matches a count-fitting partial reversal of printed A.18 products, but that operation does not preserve the frozen PB3 relators and therefore is not an admissible marked Artin homomorphism. The receipt's p=3 sensitivity token is not accepted.

Terminal token:

`PENT159N_P3_SEMANTIC_STOP__A18_NATIVE_BRIDGE_NOT_RELATOR_PRESERVING`

This verdict is p=3 only. It emits no mode promotion, K2 name, or all-prime conclusion.

## Immutable handoff and firewall

- Receipt: `ci/pent159n_p3_v2_artifacts_32653488263/d972_pent_interleave_canary_p3_receipt_v2_20260824.json`, 5,203,497 bytes, SHA256 `51d1bd649182b951fb7bed363f11eb854ad8d4ab824b87b1cc670c90ab253e56`.
- Manifest: `search/certs/d972_pent_interleave_canary_p3_manifest_v2_20260824.json`, 7,552 bytes, SHA256 `536f5b084ff43cb49ee3cb46c605261cd0ed8e62b43e94b3cf4db1ed278496a0`.
- Run: `32653488263`.
- Both files were byte/SHA-bound before JSON parsing.

I did not open or import producer source, helper, preregistration, overlay/effective source, producer report, or run log. I did not use Git, GHA, GAP, or es7ops, and did not edit `sol/sol_reply_159_iv.md`.

## Exact first mismatch

The receipt's PB3 and PB4 presentations are exactly the frozen faithful marked Artin presentations. Direct literal printed A.18 maps preserve both PB3 relators in exact p=3 Q4; the five coface flags are

`[true, true, true, true, true]`.

Reversing only multi-letter A.18 generator images gives

`[true, false, false, false, true]`.

The first failed equality is

`phi12_3_4(PB3 relator #1) = 1`.

PB3 relator #1 is `[-1,2,1,2,3,-2,-3,-2]`; the rejected images are `x12 -> [4,2]`, `x13 -> [5,3]`, `x23 -> [6]`. Its image is nonidentity. The 122-coordinate vector has nonzero zero-based entries

`[(0,1),(56,1),(57,1),(67,2),(80,2),(104,2),(112,1)]`

and SHA256 `f7ab190d0b22c9df69ec9afed199d0b5803d8a8699f0297c79abe956fd92fd47`.

This failure precedes every receipt-count comparison. A consistent anti-isomorphism applied once to source words, all five cofaces, multiplication, and both residuals would preserve identity/equality/commutation predicates. It cannot turn the literal counts into the receipt counts. The count-fitting partial reversal is therefore rejected rather than elevated to a convention bridge.

## Completed bounded Jennings replay

The literal Dpap factor order was held fixed as

`phi12_3_4^-1, phi1_2_34^-1, phi234, phi1_23_4, phi123`,

with Dpap `= RHS^-1 * LHS`. The independent pre-receipt and receipt-bound replays agree on the following literal results.

- Complete commutator instrument: literal `18/27` nonzero versus receipt `24/27`. Six row flags differ: zero-based indices `[3,6,14,17,22,25]`. The first is index 3, `f=[1,2,-1,-2,-1,-2,1,2]`, literal identity versus receipt nonzero.
- Actual-charming+onto subset: 18 survivors in both routes, but literal `0/18` nonzero versus receipt `12/18`. The first mismatch is survivor index 3, `m=2`, `f=[1,2,1,2,-1,-2,-2,-1]`, literal identity versus receipt nonzero.
- Full actual-five-coface wrong-order universe: columns below are universe, distinct residuals, factor-noncommuting rows, their intersection, residual-noncommuting rows, and total factor-pair incidences.

| Route | Aggregate |
|---|---|
| Literal printed A.18 | `2187 / 1620 / 1944 / 1620 / 972 / 18144` |
| Rejected partial reversal | `2187 / 1944 / 1944 / 1944 / 972 / 18792` |
| Receipt v2 | `2187 / 1944 / 1944 / 1944 / 972 / 18792` |

The receipt therefore agrees numerically with the non-homomorphic partial reversal, not with literal printed A.18.

The quotient-order checks themselves remain `|Q2|=3^7=2187`, `|Q3|=3^9=19683`, and `|Q4|=3^26=2541865828329`. Original W2 remains rejected, raw Lie data remain calibration-only, and the complete commutator instrument remains distinct from the separately gated charming+onto subset.

## Supplementary runtime stops

The receipt-pc dense Q4 generic relation calibration hit its 300-second cap, and a single dense Q4 witness hit its 120-second cap. Neither emitted a verdict. These are non-load-bearing supplementary stops: the marked-relator failure above is earlier and decisive. No further dense Q4 run was made during sealing.

The p=3 issue also reopens p=2 v4. P=2 instrument sensitivity `4/8` and gated blindness `0/8` are convention-invariant, but its mandatory wrong-order aggregate is not; the separate p=2 v5 verdict therefore supersedes v4's overall PASS.

Row36 full fibre, K1–D4 isolation/diamond, p-specific M-containment, and CLAIM-COVER remain deferred and unpromoted.

## Sealed checker artifacts

- Checker: `crosscheck/check_d972_pent_interleave_canary_semantic_bridge_v1.py`, 23,157 bytes, SHA256 `723897f2c819119d7a0a6c85302daa99de4e629f7fc26d316b43cf146d028e91`.
- Verdict: `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p3_v1_20260824.json`, 10,125 bytes, SHA256 `f5df13bfb39d338b24303827f4b273652454cce3a8aafdd4d3b7563cf5e14bd9`, self-digest `2d95d9a1d64c9130f8adb487ab58e71e99339d11676eadd2df17ea23609f5fee`.

Two independent seal runs were byte-identical. The bad-bind test exited before parsing and emitted no verdict.

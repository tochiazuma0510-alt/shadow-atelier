# 159n p=2 A.18 convention re-audit — v5 correction

## Outcome

**STOP.** The overall PASS and promotion token in p=2 checker v4 are superseded. The convention-invariant core observation survives: the complete commutator instrument has `4/8` nonidentity defects, while the separately gated actual-charming+onto subset has `0/8` nonidentity defects. The mandatory actual-five-coface wrong-order control does **not** survive the convention correction.

Terminal token:

`PENT159N_P2_SEMANTIC_STOP__V4_OVERALL_PASS_SUPERSEDED`

This is prime-local. It names no mode or K2 and makes no inference about all class-3 primes.

## Immutable handoff and firewall

- Receipt: `ci/pent159n_p2_v10_artifacts_32652710118/d972_pent_interleave_canary_p2_receipt_v10_20260824.json`, 214,729 bytes, SHA256 `79fc3b392f6e9c514c469c92e230c60d244472a15c252ccc482666943faf387e`.
- Manifest: `search/certs/d972_pent_interleave_canary_p2_manifest_v10_20260824.json`, 5,822 bytes, SHA256 `aefdae8fcd3090e728a15cc900a57773353f4e44970bdc65f3995321fa9e9ffd`.
- Run: `32652710118`.
- Both files were byte/SHA-bound before JSON parsing.

I did not open or import producer source, helper, preregistration, overlay/effective source, producer report, or run log. I did not use Git, GHA, GAP, or es7ops, and did not edit `sol/sol_reply_159_iv.md`.

## First semantic mismatch

The literal printed A.18 cofaces, applied to the receipt's own faithful marked Artin presentations, preserve both PB3 relators in the exact p=2 Q4 Jennings model. Their five preservation flags are:

`[true, true, true, true, true]`.

The count-fitting operation used by v4 reverses only multi-letter coface generator images while retaining the source relators, native multiplication, and residual order. It is not a marked homomorphism. Its flags are:

`[true, false, false, false, true]`.

The exact first missing equality is

`phi12_3_4(PB3 relator #1) = 1`.

Here PB3 relator #1 is `[-1,2,1,2,3,-2,-3,-2]`, and the rejected images are `x12 -> [4,2]`, `x13 -> [5,3]`, `x23 -> [6]`. The image is nonidentity. Its 122-coordinate vector has nonzero zero-based entries

`[(0,1),(56,1),(57,1),(67,1),(80,1),(104,1),(112,1)]`

and SHA256 `5950226121a327d496ebfc908d7dddfb8c447bfc82a6d5c34d2b4b419b17a5b1`.

The literal Dpap order remains exactly

`phi12_3_4^-1, phi1_2_34^-1, phi234, phi1_23_4, phi123`

with Dpap defined as `RHS^-1 * LHS`.

## Bounded replay

The complete pure-Python degree-<4 Jennings replay gives the following. The wrong-order columns are ordered as universe, distinct residuals, rows with a noncommuting factor pair, their intersection, noncommuting residual pairs, and total noncommuting factor-pair incidences.

| Semantic route | Instrument nonzero | Gated survivors nonzero | Wrong-order aggregate |
|---|---:|---:|---|
| Literal printed A.18 | 4/8 | 0/8 | `128 / 64 / 96 / 64 / 0 / 896` |
| Rejected partial reversal | 4/8 | 0/8 | `128 / 96 / 96 / 96 / 0 / 928` |
| Receipt v10 | 4/8 | 0/8 | `128 / 96 / 96 / 96 / 0 / 928` |

Thus p=2 equality/blindness is invariant under the competing convention, but the mandatory noncommuting same-mutant aggregate is not. A single consistent anti-isomorphism cannot repair this: applied to source words, all five cofaces, multiplication, and both residuals, it preserves identity, equality, and commutation predicates and hence preserves the literal aggregate counts.

The exact quotient-order checks remain `|Q2|=2^7=128`, `|Q3|=2^9=512`, and `|Q4|=2^26=67,108,864`. Original W2 remains rejected by exponent-2 collapse, and raw Lie data remain calibration-only. The instrument is the complete commutator over-universe; the charming+onto survivors are a separately gated subset.

## v4 supersession boundary

Superseded only as an overall PASS/promotion:

- Checker v4: 35,993 bytes, SHA256 `daabb2b9ea1e2a93ff74e799738caf813deeb6ebb952ea41bdb840357352745d`.
- Verdict v4: 13,823 bytes, SHA256 `4084f454e747af4438274915ad5ba837739206aca138499b84bf4c8a69ad0d50`.
- Report v4: 7,629 bytes, SHA256 `e9624941652dfa5b156f66bac5524e57816ca5952e3fcf27cbc2dd7cae6e7d77`.

Preserved only as a scoped core observation: instrument sensitive `4/8`; actual-charming+onto subset blind `0/8`.

Row36 full fibre, K1–D4 isolation/diamond, p-specific M-containment, and CLAIM-COVER remain deferred and unpromoted.

## Sealed checker artifacts

- Checker: `crosscheck/check_d972_pent_interleave_canary_semantic_bridge_v1.py`, 23,157 bytes, SHA256 `723897f2c819119d7a0a6c85302daa99de4e629f7fc26d316b43cf146d028e91`.
- Verdict: `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v5_20260824.json`, 9,768 bytes, SHA256 `4d1535b8bb05534167b8a27f6f4c2397dc380b7aa803bdd1758028ae33e1028f`, self-digest `03e9903116cc133b0bc8f4b91eec906cda13bc7b7b0dfd7a98458312e86a3b50`.

Two independent seal runs were byte-identical. The bad-bind test exited before parsing and emitted no verdict.

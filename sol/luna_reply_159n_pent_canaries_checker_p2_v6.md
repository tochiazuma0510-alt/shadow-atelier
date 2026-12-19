# 159n p=2 v14 literal-A.18 independent crosscheck

## Outcome

**Scoped PASS.** The immutable v14 receipt agrees with a from-scratch pure-Python Jennings replay of the literal printed A.18 maps, the complete p=2 commutator instrument, the complete charming+onto gate, and the full actual-five-coface wrong-order universe.

Terminal token:

`PENT159N_P2_LITERAL_A18_CROSSCHECK_PASS__SCOPED`

`first_mismatch = null`.

This is a p=2-only result. It does not crosscheck or infer p=3, name K2, or support an all-prime conclusion.

## Immutable handoff and separation

- Receipt: `ci/pent159n_p2_v14_artifacts_32660080668/d972_pent_interleave_canary_p2_receipt_v14_20260824.json`, 234,702 bytes, SHA256 `2722e4acfd7087a613bdc63b15a8741c34c84480658682565e3b5af833f75ed5`.
- Execution manifest: `search/certs/d972_pent_interleave_canary_p2_manifest_v14_20260824.json`, 7,566 bytes, SHA256 `199178782a709723e215e37e6be32346ce369b6ad4335679a0770d64ec3d6fe2`.
- Run `32660080668`; commit `a2cdcd2c95d5ac031bb45641132a4f9a16935a08`.
- The complete pair was byte/SHA-bound before either JSON file was parsed.

I did not open or import producer source, helper, preregistration, generated/effective source, producer report, or run log. I used no Git, GHA, GAP, or es7ops and did not edit `sol/sol_reply_159_iv.md`.

## Literal A.18 homomorphism gate

The independently frozen page-49 table and all three receipt table fields agree exactly:

1. `phi234`: `[[4],[5],[6]]`
2. `phi12_3_4`: `[[2,4],[3,5],[6]]`
3. `phi1_23_4`: `[[1,2],[3],[5,6]]`
4. `phi1_2_34`: `[[1],[2,3],[4,5]]`
5. `phi123`: `[[1],[2],[4]]`

The table digest is `8e303b82fe4494cfbffbac689efbaa08d5d44ff2f34e5a0a1576cc0c8f345366`. Literal A.18 generator-image products are identity-serialized; this is separate from the outer Dpap paper-to-native factor bridge.

Both frozen PB3 relators were independently evaluated under every coface in exact Q4. All ten literal flags are true:

`[T,T,T,T,T,T,T,T,T,T]`.

The old per-word reversal mutant gives

`[T,T,F,T,T,F,F,F,T,T]`

and is rejected. Its first failure is `phi12_3_4` on PB3 relator 1, with reversed images `[[4,2],[5,3],[6]]`. The independent 122-coordinate Jennings image is nonidentity with SHA256 `5950226121a327d496ebfc908d7dddfb8c447bfc82a6d5c34d2b4b419b17a5b1`. The receipt's independent pc-coordinate failure digest is `9770d7acfd5a2e933133f381b91eef6ab9d2cce7d9578273ae145582d0d7f2ba`.

The source-relator gate is placed after marked Q4 construction and before marked maps, BFS, or any census. The receipt explicitly rejects direct use of the old count-fitting reversal as a coface.

## Dpap convention

The five paper factors are

`A^-1, B^-1, C, E, F`,

and their literal native evaluation is

`F, E, C, B^-1, A^-1`.

The section-9.1 destructive control changes only the outer order: its native order is `A^-1, B^-1, C, E, F`. The independent replay applies this outer bridge separately and never reverses the A.18 generator-image words.

## Complete bounded replay

- Exact quotient orders: `|Q2|=128=2^7`, `|Q3|=512=2^9`, `|Q4|=67,108,864=2^26`.
- Jennings filtration dimensions for F2/PB3/PB4: `[1,2,4,8]`, `[1,3,7,15]`, `[1,6,25,90]`.
- Complete commutator over-universe: 8 distinct elements, exactly `4` identity and `4` nonidentity Dpap defects; zero row mismatches. Independent semantic-row SHA256: `551e9dbfb2a6cb3bae643ed930262e3aeeadaa6443a9b391f67e9d483522f7c5`.
- Complete charming+onto universe: all `4*128=512` pairs, with a bijection between receipt pc keys and independent semantic elements and no duplicates.
- Exclusive gate results: `derived_fail=480`, `hexagon_310_fail=16`, `hexagon_311_fail=8`, `pass=8`; zero field mismatches.
- Actual charming+onto subset: exactly 8 survivors and `0/8` nonidentity defects; the independent and receipt survivor sets agree exactly.
- Brunnian calibration: the receipt's concrete first word is nonidentity in Q4 and all four deletions are identity. Raw Lie kernel dimension 2 is used only as calibration; finite degree-3 deletion-kernel order is 4.

The gate coverage pin is also internally identified, rather than assumed to hash the entire trace: it is the canonical digest of the per-row projection `{f_coords,m,rejection_reason}`. This reproduces `c6bbd8cbf902401a3be13d0e889147a672712ddd8da9da89dedd9c5beea02d2f`; the complete trace itself has SHA256 `8e8a8635cfd1c97ff61475d83eb37c40b340c99feaf8dfc90c556c4355701ef2`.

## Full wrong-order destructive control

Across the complete 128-element Q2 transversal, the independent and receipt aggregates agree exactly:

| Datum | Count |
|---|---:|
| universe | 128 |
| distinct literal/mutant residuals | 64 |
| rows with a noncommuting actual-coface factor pair | 96 |
| distinct and factor-noncommuting rows | 64 |
| noncommuting residual pairs | 0 |
| total noncommuting factor-pair incidences | 896 |

The first same-row discriminator is `f=[1,1,2]`: residuals are distinct, all ten actual-coface factor pairs are noncommuting, and the residual pair itself commutes. The external S3 fallback is not accepted as the control.

## Scope and predecessor adjudication

Original W2 remains rejected by exponent-2 collapse, and raw Lie output remains calibration-only. The commutator instrument is an over-universe; the actual-charming+onto survivors are a separately gated subset.

This v14 PASS does not retroactively validate the v10 partial-reversal receipt or the superseded v4 checker promotion. It closes the p=2 semantic STOP by supplying a new receipt whose maps and counts use literal identity-serialized A.18. The p=2 scoped observation is therefore cross-checked as instrument-sensitive `4/8` and actual-charming+onto-blind `0/8`, with the repaired mandatory wrong-order aggregate above.

Row36 full fibre, K1–D4 isolation/diamond, p-specific M-containment, and CLAIM-COVER remain deferred and unpromoted.

## Versioned artifacts and tests

- Checker: `crosscheck/check_d972_pent_interleave_canary_p2_literal_v6.py`, 35,433 bytes, SHA256 `80476a2a9b85c0dd147d2938dec8cd58d74fedb50bdaefd61dcf9a6cbb79b052`.
- Verdict: `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v6_20260824.json`, 16,438 bytes, SHA256 `ef159dbc01d2e0e8ddc536707270b10207cd2654a08ee9a4dd60dd6201a5455a`, self-digest `5639d48fa54d3c2506cebf5e6330339e5b9d67aac63b9f74765d818bc26f4553`.

Two complete runs were byte-identical. A wrong-byte bind test failed before parsing and emitted no verdict.

# 159n p=3 v5 literal-A.18 independent crosscheck

## Outcome

**Scoped PASS.** The immutable v5 receipt agrees with a from-scratch pure-Python Jennings replay of the literal printed A.18 maps, all marked-map relation gates, the complete p=3 commutator instrument, all 19,683 charming+onto rows, all 2,187 actual-five-coface wrong-order rows, and the Brunnian/deletion checks.

Terminal token:

`PENT159N_P3_LITERAL_A18_CROSSCHECK_PASS__SCOPED`

`first_mismatch = null`.

This result is p=3 only. It does not open, crosscheck, or infer another prime, name K2, or support an all-prime conclusion.

## Immutable handoff and author separation

- Receipt: `ci/pent159n_p3_v5_artifacts_32661138818/d972_pent_interleave_canary_p3_receipt_v5_20260824.json`, 5,223,102 bytes, SHA256 `8838dbfecbb8f487265801de860c91207de56e4acf5e98088e6d9cd161390530`.
- Execution manifest: `search/certs/d972_pent_interleave_canary_p3_manifest_v5_20260824.json`, 9,376 bytes, SHA256 `0cb50bd91f65611f52643de082ba9f317b75716ee12545c7e4a285cde61cfe9e`.
- Run `32661138818`; commit `2982f81cf10ae2b10ad00fe11474693c0640881e`.
- Both immutable files were byte/SHA-bound before either JSON document was parsed.

I did not open or import producer source, helper, preregistration, generated/effective source, producer report, run log, or another-prime artifact. I used no Git, GHA, GAP, or es7ops and did not edit `sol/sol_reply_159_iv.md`.

## Literal A.18 and marked maps

The independently frozen page-49 table agrees exactly with the receipt's printed, serialized-native, and consumed coface tables:

1. `phi234`: `[[4],[5],[6]]`
2. `phi12_3_4`: `[[2,4],[3,5],[6]]`
3. `phi1_23_4`: `[[1,2],[3],[5,6]]`
4. `phi1_2_34`: `[[1],[2,3],[4,5]]`
5. `phi123`: `[[1],[2],[4]]`

The common table digest is `8e303b82fe4494cfbffbac689efbaa08d5d44ff2f34e5a0a1576cc0c8f345366`. A.18 generator-image products are identity-serialized. The separate outer Dpap bridge does not alter these coface words.

Both PB3 relators were evaluated under every coface in exact Q4. All ten literal flags are true:

`[T,T,T,T,T,T,T,T,T,T]`.

The old per-word reversal mutant gives

`[T,T,F,T,T,F,F,F,T,T]`

and is rejected. Its first failure is `phi12_3_4` on PB3 relator 1 with images `[[4,2],[5,3],[6]]`. The independent 122-coordinate Jennings image is nonidentity with SHA256 `f7ab190d0b22c9df69ec9afed199d0b5803d8a8699f0297c79abe956fd92fd47`; the receipt's pc-coordinate failure digest is `10523c5d6d093868b1a7c300a73b70335fe30708abb0b4e61856b53dc05195b3`.

The remaining marked-map audit also passes:

- all `4*11=44` PB4-relator images under the four deletion maps are identity;
- the F2 marking `x -> x12`, `y -> x23` has image order 2,187, equal to the independently enumerated source order;
- all five receipt cofaces and four deletions carry `well_defined=true`;
- the source-relator gate occurs after Q4 construction and before marked maps, BFS, or census.

## Dpap convention

The paper factors are

`A^-1, B^-1, C, E, F`,

and their literal native evaluation is

`F, E, C, B^-1, A^-1`.

The section-9.1 destructive control changes only the outer order and uses native order `A^-1, B^-1, C, E, F`. The independent replay keeps this outer paper-to-native bridge separate from identity serialization of A.18.

## Complete p=3 replay

- Exact quotient orders: `|Q2|=3^7=2,187`, `|Q3|=3^9=19,683`, `|Q4|=3^26=2,541,865,828,329`.
- Jennings filtration dimensions for F2/PB3/PB4: `[1,2,4,8]`, `[1,3,7,15]`, `[1,6,25,90]`.
- Complete commutator over-universe: 27 distinct elements, exactly 9 identity and 18 nonidentity Dpap defects, with no row mismatch. Independent semantic-row SHA256: `f08c593fba6f5f892f20a975f7277b274e63fd379965eb8dc8594476b06bdb61`.
- Complete actual charming+onto universe: every `9*2187=19,683` pair, with a bijection between receipt pc keys and independent semantic elements and no duplicates.
- Exclusive gate results: `unit_fail=6,561`, `derived_fail=12,960`, `hexagon_310_fail=108`, `hexagon_311_fail=36`, `pass=18`; every trace field agrees.
- Actual charming+onto subset: exactly 18 survivors and `0/18` nonidentity defects. The receipt and independent survivor sets agree exactly.
- Independent semantic trace SHA256: `a736a8b049567f3d5476d1606f25778fe01acbe1d6a8a0aeab03b17ed55770b1`.
- Independent survivor semantic SHA256: `30f16b20bfd6daf5bdf06a48b8cd745c5cb99d7cfe9fc71a01d8cb4f1c0daba4`.

The receipt's gate coverage pin is reproduced as the canonical hash of the row projection `{f_coords,m,rejection_reason}`: `d0ec2da9fb571bdb79bb68e9224218d23b67e88a3f41fec2eb4d292cfe865800`. The complete trace object itself has SHA256 `b8826c667a196a994d958a5e5bd7a825a50f651e8d5a51b8ddea87d3e293eb8a`.

The receipt's concrete Brunnian word is independently nonidentity in Q4 and identity under all four deletions. Its independent coordinates have SHA256 `11da601ea897a20a578451797bd2907790584b038690339bd5f8d22d946116c2`. The raw Lie deletion-kernel dimension is 2 and remains calibration-only; the finite degree-3 deletion-kernel order is 9.

## Full wrong-order control

The complete actual-five-coface census agrees exactly:

| Datum | Count |
|---|---:|
| universe | 2,187 |
| distinct literal/mutant residuals | 1,620 |
| rows with a noncommuting actual-coface factor pair | 1,944 |
| distinct and factor-noncommuting rows | 1,620 |
| noncommuting residual pairs | 972 |
| total noncommuting factor-pair incidences | 18,144 |

The first same-row discriminator is `f=[1,2,1,1,2,1,2,2]`: its residuals are distinct and noncommuting, and all ten actual-coface factor pairs are noncommuting. The external S3 fallback is not accepted as the required control.

## Scope

The broader commutator instrument is sensitive (`18/27`), while the separately gated actual-charming+onto subset is blind (`0/18`). This replaces the prior p=3 semantic STOP only for the new literal-A.18 v5 receipt; it does not retroactively validate the earlier count-fitting receipt.

Original W2 remains rejected, and raw Lie output remains calibration-only. Row36 full fibre, K1–D4 isolation/diamond, p-specific M-containment, and CLAIM-COVER remain deferred and unpromoted.

## Versioned artifacts and tests

- Checker: `crosscheck/check_d972_pent_interleave_canary_p3_literal_v2.py`, 36,742 bytes, SHA256 `4b69d5657d495e10491d0d33c90c98808735b54718d6828fb9928fa11d5d135c`.
- Verdict: `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p3_v2_20260824.json`, 22,901 bytes, SHA256 `73d4cb3f242d74f796021af922e1771c68f9256bcddedcbe2a277539f79c2781`, self-digest `0454fb03fffceb500c58033710884d1bd3d83d977c4ac4ff9edcb92488d5ecf5`.

Two complete runs were byte-identical. A wrong-byte bind test failed before parsing and emitted no verdict.

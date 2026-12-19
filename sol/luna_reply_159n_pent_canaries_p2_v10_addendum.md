# Luna 159n/159o producer addendum — p2 v10 actual-coface control repair

## Outcome and claim grade

The versioned p2 v10 producer completed in the unchanged Linux `gap-run`
workflow:

```text
run: 32652710118
commit: 4e2de61961e167d058bcf963e6add5a0eb6edfe0
workflow conclusion: success
producer terminal: PENT159N_P2_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_REQUIRED
```

This is a producer/GHA observation only. The independent v10 checker was still
running when this addendum was frozen, so this report does not claim p2
cross-check closure.

The immutable downloaded outputs are:

| artifact | bytes | SHA-256 |
|---|---:|---|
| `ci/pent159n_p2_v10_artifacts_32652710118/d972_pent_interleave_canary_p2_receipt_v10_20260824.json` | 214,729 | `79fc3b392f6e9c514c469c92e230c60d244472a15c252ccc482666943faf387e` |
| `ci/pent159n_p2_v10_artifacts_32652710118/run.log` | 7,206 | `40c0b9845c012da41c516a9d994e57af407bb993dfa554d9acc2fa9bb54bc0a4` |

The receipt and run-log hashes were recomputed after download. The log contains
the receipt, final, and outer-final markers and no forbidden syntax/error
diagnostic.

## Measured p2 producer observations

V10 preserves the authenticated quotient, map, complete commutator instrument,
and separately gated actual-charming universe from v9. It changes the
destructive-control acceptance rule: the arbitrary S3 example is calibration
only, and a pass requires one actual complete-Q2 row whose literal residual
differs from the old section 9.1 reversed residual and whose five coface-derived
factors include a noncommuting pair.

| datum | GHA observation |
|---|---:|
| Q2 | order 128, class 3 |
| Q3 | order 512, class 3 |
| Q4 | order 67,108,864, class 3 |
| marked maps | 4 deletions, 5 cofaces; F2-to-PB3 image order 128 |
| complete commutator instrument | 8 rows, 4 nonidentity defects |
| actual gate | `N_ord=4`, 512 raw pairs, 8 survivors, 0 nonidentity survivors |
| complete wrong-order Q2 universe | 128 rows |
| literal/reversed residual-distinct rows | 96 |
| residual-commutator-nonidentity rows | 0 |
| rows with at least one noncommuting coface-factor pair | 96 |
| rows satisfying residual distinction and factor noncommutation | 96 |
| total noncommuting factor pairs | 928 |

The first accepted control row records its canonical `f_word`, Q2 coordinates,
all five factor labels and Q4 coordinates, every noncommuting factor-pair label,
position and commutator coordinate, and both residual coordinates. The receipt
also records these factor-order pins:

```text
correct paper: A^-1 B^-1 C E F
correct native GAP: F E C B^-1 A^-1
old section 9.1 mutant paper: F E C B^-1 A^-1
mutant native GAP: A^-1 B^-1 C E F
```

Because an independently relayed earlier baseline reported different aggregate
counts, the numbers above remain candidate producer measurements until the v10
checker closes. No p2 result is generalized to p3 or to every class-3 prime.

## Frozen v10 bundle

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_p2_math_v10.g` | 54,180 | `c3df3d2ae54f7cfaf8f18e4f98e1f2bf4f9754b06902c6b5a2bfd134490f26d0` |
| `search/d972_pent_interleave_canary_p2_v10.g` | 5,259 | `2a684b70b25d6355c5c042bf2ae0cd4ba128f735f15a3140bfff3681ff1c603b` |
| `search/certs/d972_pent_interleave_canary_p2_prereg_v10_20260824.json` | 4,917 | `2c4f928427d1dfbdea488df509f2b115b690603ba1156fd91fb5901d744af850` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v10_20260824.json` | 5,822 | `aefdae8fcd3090e728a15cc900a57773353f4e44970bdc65f3995321fa9e9ffd` |

The dispatched contract was:

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_p2_v10.g
preamble: <empty string>
out_dir: ci/out
timeout_min: 180
with_pquot_packages: true
```

## Routing and firewall

The p2 actual-charming subset is producer-observed blind, so the 159o routing
addendum requires a separate prime-local p3 run. The p3 v2 bundle was frozen
separately and dispatched by the parent broker as run `32653488263`; this p2
addendum imports no p3 measurement.

The p-specific M containment, K1/D4p intersection isolation and diamond layer,
complete row-36 fibre, and `CLAIM-COVER-PENT-CANARY-2` remain outside this
bounded receipt. No result automatically names K2.

The producer/checker firewall was preserved: no checker source, verdict, or
checker report was opened or imported. This child performed no git operation,
GHA dispatch, workflow edit, es7ops call, main Sol reply edit, or mutation of a
previously frozen p2 version.

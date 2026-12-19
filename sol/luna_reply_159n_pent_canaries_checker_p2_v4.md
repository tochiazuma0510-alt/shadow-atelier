# Luna checker 159n/159o p=2 v10 replay v4

## Outcome

The p=2 v10 receipt passes the independent replay.  Both the corrected
Jennings/PB4 model and a separately written collector for the receipt's full pc
presentations reproduce the complete actual-five-coface wrong-order control.
All 41 checks pass and there is no mismatch.

The scoped result is

```text
PENT159N_P2_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_REQUIRED
```

This is a prime-local p=2 result.  It does not promote p=3, all class-3 primes,
the row-36 fibre, `CLAIM-COVER`, a rung outcome, or `K2`.

## Immutable handoff and firewall

The checker bound both files by exact byte count and SHA-256 before JSON
parsing.

| immutable input | bytes | SHA-256 |
|---|---:|---|
| `ci/pent159n_p2_v10_artifacts_32652710118/d972_pent_interleave_canary_p2_receipt_v10_20260824.json` | 214,729 | `79fc3b392f6e9c514c469c92e230c60d244472a15c252ccc482666943faf387e` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v10_20260824.json` | 5,822 | `aefdae8fcd3090e728a15cc900a57773353f4e44970bdc65f3995321fa9e9ffd` |

The handoff run is `32652710118`.  The manifest is correctly treated as the
preflight `DISPATCH_READY_NOT_RUN` manifest; it is not misrepresented as a
post-run manifest.

No producer source, helper, preregistration, overlay, effective source, report,
or run log was opened or imported.  No GHA, git, workflow, main Sol-reply, or
es7ops action was used.  A local GAP wrapper probe produced no mathematical
output because the runtime could not create its signal pipe (`Win32 error 5`);
the verdict does not depend on that failed probe.

## Convention audit and correction of checker v3

The printed p.49 image of A.18 was checked directly.  It gives paper products
such as

```text
phi12,3,4(x12) = x13*x23,
phi1,23,4(x12) = x12*x13,
phi1,2,34(x23) = x23*x24.
```

The frozen PB4 relator tuples and the receipt pc presentation are in the native
orientation, while a paper product `f1*...*fk` is represented natively as
`fk*...*f1`.  Therefore a coherent replay must reverse each A.18 product when
placing it in the native relator presentation and reverse the receipt's stored
F2 word when translating it back to paper order.

Replay v3 mixed the paper-oriented A.18 products with the native-oriented PB4
relator tuples.  That mixed convention produced the erroneous aggregate `64`
instead of `96`.  Replay v4 makes the bridge explicit and never uses that mixed
model.  This correction is independently supported in two ways:

1. the corrected Jennings model replays every receipt word and gate;
2. an independent positive-word pc collector checks all power, inverse,
   conjugate, inverse-conjugate, and marked-inverse relations for Q2, Q3, and
   Q4, then recomputes the full control.

The v9 STOP remains appropriate because v9 supplied no actual same-coface
noncommuting witness and used an external S3 fallback.  Its previously reported
`64` discrepancy, however, is superseded as a checker-convention error rather
than retained as a producer mathematical discrepancy.  The v10 receipt supplies
the required actual coface row and explicitly refuses to accept the S3
calibration as the pass witness.

## Full actual-five-coface same-mutant replay

For each of the complete 128 Q2 representatives, both independent models form
the five actual coface factors.  In paper order,

```text
correct = A^-1 * B^-1 * C * E * F,
mutant  = F * E * C * B^-1 * A^-1.
```

The corresponding native factor lists are reversed exactly as recorded by the
receipt.  The exhaustive results agree in all three places:

| aggregate over complete Q2 | receipt | Jennings replay | pc replay |
|---|---:|---:|---:|
| universe | 128 | 128 | 128 |
| distinct residual rows | 96 | 96 | 96 |
| rows with an actual noncommuting factor pair | 96 | 96 | 96 |
| distinct and factor-noncommuting rows | 96 | 96 | 96 |
| rows where the two residuals themselves fail to commute | 0 | 0 | 0 |
| noncommuting factor-pair incidences | 928 | 928 | 928 |

This also resolves the v9 field ambiguity: `wrong_order_full_Q2_noncommuting`
counts commutation of the two residual values, whereas the v10 fields separately
count noncommutation among the five actual factors.

The canonical first row is `f_word=[1,1,2]`.  Its correct and mutant residuals
are distinct, all ten unordered pairs among the five actual factors are
noncommuting, and the two residual values commute.  The independent pc collector
reproduces its exact 26-coordinate correct value, mutant value, and identity
residual-commutator coordinate.  The external S3 example remains calibration
only and is not used as the pass witness.

## Prior p=2 core semantics

The complete prior core also replays:

- exact orders `|Q2|=128`, `|Q3|=512`, and `|Q4|=2^26`;
- all five A.18 cofaces and all four deletion maps;
- original-W2 rejection and raw-Lie calibration-only treatment;
- the eight-element commutator instrument, with four identity and four
  nonidentity defects;
- all 512 gate keys, with no omission or duplicate;
- sequential gate counts `480/16/8/8` for derived failure, first-hexagon
  failure, second-hexagon failure, and pass;
- the same eight actual-charming+onto survivors, all with identity `Dpap`;
- the concrete nonzero Brunnian witness and all four exact deletions;
- the PB3 full-twist convention calibration, including rejection of the two
  global reversal mutants.

Thus the p=2 instrument is sensitive (`4/8` nonidentity), but the complete
actual-charming+onto subset is blind (`0/8` nonidentity).

## Deferred gates and routing

The producer receipt explicitly defers the `K1` intersection
isolation/diamond, literal row-36 full fibre, p-specific containment,
`CLAIM-COVER-PENT-CANARY-2`, and p=3 measurement.  The checker-only abstract
row-36 count is not a producer fibre replay and cannot close those gates.

The required next step is the separately scoped p=3 replay.  No p=2 observation
is promoted to p=3 or to every class-3 prime.  `K2` selection remains a parent
adjudication after isolation, cost, and fairness review.

## Reproduction and sealed artifacts

The final checker was run twice after the last code edit.  The two verdicts are
byte-identical.  The runs took 118.29 s and 119.55 s.  A deliberately incorrect
receipt hash failed before parse and emitted no verdict.  AST, UTF-8/no-BOM,
zero-width/trailing-whitespace, and JSON self-digest audits pass.

```powershell
python crosscheck/check_d972_pent_interleave_canary_replay_v4.py `
  --receipt ci/pent159n_p2_v10_artifacts_32652710118/d972_pent_interleave_canary_p2_receipt_v10_20260824.json `
  --receipt-bytes 214729 `
  --receipt-sha256 79fc3b392f6e9c514c469c92e230c60d244472a15c252ccc482666943faf387e `
  --manifest search/certs/d972_pent_interleave_canary_p2_manifest_v10_20260824.json `
  --manifest-bytes 5822 `
  --manifest-sha256 aefdae8fcd3090e728a15cc900a57773353f4e44970bdc65f3995321fa9e9ffd `
  --run-id 32652710118 `
  --verdict-out crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v4_20260824.json
```

| sealed artifact | bytes | SHA-256 |
|---|---:|---|
| `crosscheck/check_d972_pent_interleave_canary_replay_v4.py` | 35,993 | `daabb2b9ea1e2a93ff74e799738caf813deeb6ebb952ea41bdb840357352745d` |
| `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v4_20260824.json` | 13,823 | `4084f454e747af4438274915ad5ba837739206aca138499b84bf4c8a69ad0d50` |

The verdict self-digest is
`c6104a9d73c406b4afbe9f21452f59d165e9e5101a6b6663c582f4f394f2d284`.
The report's own byte count and SHA-256 are supplied after close.

```text
PENT159N_P2_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_REQUIRED
```

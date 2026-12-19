# Luna checker 159n/159o — corrected pentagon canaries

## Outcome

The immutable producer receipt is internally consistent, but it stops before
the corrected finite-group stage because GAP never starts.  The only scope that
is independently cross-checked is the raw degree-3 Lie calibration.  No corrected
pc quotient, instrument canary, charming subset, isolation receipt, row-36 fibre,
or `CLAIM-COVER-PENT-CANARY-2` exists on the producer side.

```text
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
```

This is not `CORRECTED_PENT_CANARY_CLASS3_WINDOW_BLIND`, not interleave-ready,
and not a contract mismatch.  `RUNG-LADDER` remains `PROVISIONAL_UNFROZEN` and
no object is named or selected as `K2`.

## Author-separation and immutable handoff

I froze the independent semantic baseline before opening either producer JSON.
I did not open or import the producer source, GAP driver, helper, or report.  The
only handoff was the following path/bytes/SHA-256 tuple pair from the parent:

| artifact | bytes | SHA-256 |
|---|---:|---|
| `search/certs/d972_pent_interleave_canary_v1_20260823.json` | 9,844 | `2a69c0ab95da81086764dae60abcb32d5fb51d6b7abd30f2d251343358b341d1` |
| `search/certs/d972_pent_interleave_canary_manifest_v1_20260823.json` | 1,880 | `c59150b5d9beff3b6abf6a7daf9128ead97a8f9ee2408bcb5c742506d47bd323` |

The checker bound both byte counts and hashes before parsing.  A wrong-receipt-hash
mutant exited 1 at `BIND_SHA256_MISMATCH` and created no verdict.  The manifest's
embedded receipt tuple agrees exactly with the handoff.

## Independent contract and static corrections

The checker independently encoded the literal paper residual

```text
Dpap = phi12,3,4^-1 * phi1,2,34^-1
       * phi234 * phi1,23,4 * phi123
```

and retained the reversed scratchpad word as a destructive mutant.  It found a
noncommuting discriminator on which the two words differ, plus a separate
`RHS^-1*LHS` versus `LHS^-1*RHS` discriminator.  The producer receipt has the
same literal order and side.

The following corrections also agree:

- `ORIGINAL_W2_REJECTED_EXPONENT2_COLLAPSE`; the original quotient was not run
  or relabelled as class 3.
- `D4_2(G) = G^4 gamma_2(G)^2 gamma_4(G)` and
  `D4_3(G) = G^9 gamma_2(G)^3 gamma_4(G)`.
- Raw Lie output is `RAW_LIE_CALIBRATION_ONLY`, never a finite-window pass.
- Blindness is prime-local.  A p=2 result cannot close p=3 or all class-3 primes.
- A canary receipt cannot select `K2`; isolation, cost, and fairness remain a
  later parent adjudication.

All 13 mandatory destructive-control tokens are frozen in the producer receipt.
They were correctly not reported as executed after the earlier environment stop.
The checker independently exercised only the controls available before a full
fibre exists; it does not promote the unrun fibre mutants.

## Raw Lie calibration — cross-checked

For each of p=2 and p=3, the checker rebuilt the degree-3 free Lie subspace in
the tensor algebra, imposed the infinitesimal-braid ideal, reconstructed all four
order-preserving deletion maps, and changed from the producer's sparse basis to
its own independently selected basis before comparison.

| prime | source dimension | each target dimension | combined rank | kernel dimension | result |
|---:|---:|---:|---:|---:|---|
| 2 | 10 | 2 | 8 | 2 | semantic replay PASS |
| 3 | 10 | 2 | 8 | 2 | semantic replay PASS |

The literal matrix digests differ because the two authors chose different
quotient bases.  The independently reconstructed basis changes have full ranks
10 and 2, all supplied deletion coordinates replay, and the supplied two kernel
vectors span the complete kernel.  Thus the basis-independent statement is
cross-checked; the raw zero branch is indeed impossible here.  This says nothing
by itself about survival after power relations.

## Corrected group stage — exact blocker

The producer made two required-wrapper attempts and both stopped before GAP
startup:

| attempt | exit | wall time | exact fatal |
|---:|---:|---:|---|
| 1 | 1 | 0.6 s | `couldn't create signal pipe, Win32 error 5` |
| 2 | 1 | 0.4 s | `couldn't create signal pipe, Win32 error 5` |

The receipt records `claims_emitted = 0`, `payload = null`, and no raw GAP
output.  The exact first missing datum is

```text
LOCAL_GAP_PROCESS_START__CYGWIN_SIGNAL_PIPE__WIN32_ERROR_5
```

The parent subsequently notified the checker of external GHA runs `32645265812`
and `32645293578`; both failed at NQ executable availability.  They are
environment/preflight failures, not mathematical observations.  No post-GHA
receipt was handed off, so neither run is ingested into this sealed v1 verdict.

Consequently the producer did not observe the p=2 `Q4/Q3/Q2` pc presentations,
the integral Brunnian image, commutator exhaustion, actual charming subset,
p-specific containment, isolated refinement, complete zero-based row-36 fibre,
or a claim-cover receipt.  The p=3 group stage was also not entered.

## Checker-only p=2 candidate — not a substitute for the missing producer payload

To test whether an independent semantic replay was feasible without GAP, the
checker used the Jennings dimension-subgroup embedding into
`F_2[G]/I^4`.  It reconstructed the PB3 and PB4 presentations, all five cofaces,
all four deletions, the two simplified hexagons, charming and onto gates, and
the literal residual.  This single-author checker result is useful diagnostic
information only:

| checker-only p=2 measurement | value |
|---|---:|
| `|F2/D4_2(F2)|` | 128 |
| commutator-subgroup order | 8 |
| `|PB3/D4_2(PB3)|` | 512 |
| PB4 order from the independent graded theorem, not a pc measurement | `2^26 = 67,108,864` |
| concrete nonidentity degree-3 Brunnian word with four exact deletions | found |
| instrument defects | 8 evaluated: 4 identity, 4 nonidentity |
| charming+onto pairs | 8 |
| defects on those 8 pairs | 8 identity, 0 nonidentity |

The exact words, quotient coordinates, coverage digests, and histograms are in
the frozen baseline.  These numbers are explicitly
`CHECKER_ONLY_CANDIDATE__NOT_CROSS_CHECKED_WITH_PRODUCER_GROUP_STAGE`.
They may not emit a window-blind terminal, select `K2`, or freeze the ladder.
If a producer later reproduces this p=2 branch, the 159o routing addendum requires
a separate p=3 replay because the actual charming subset is p=2-blind, even
though the commutator over-universe is sensitive.

## Downstream routing

- No complete row-36 fibre exists, so neither `RUNG_FALL_CANDIDATE` nor a
  B3-survival token is available.
- No isolated refinement exists.  An intersection with `D4_2(PB3)` cannot be
  silently treated as isolated.
- No `PENT_WINDOW_REJECTS_FIXED_SEED` or `PENT_SURVIVES_IN_NAMED_WINDOW` is
  available.
- No p=2 observation may be generalized to all class-3 primes.
- `K2` selection remains outside this canary receipt and awaits the parent after
  isolation/cost/fairness review.

## Reproduction, runtime, and artifact pins

The independent baseline command was run twice before producer parsing; both
runs produced the same baseline SHA-256, with runtimes 2.34 s and 2.35 s.
The bound replay command completed in 2.41 s.  The checker used Python 3.13 and
did not successfully start GAP.  No GHA, git, workflow edit, or es7ops call was
made by the checker.

```powershell
python crosscheck/check_d972_pent_interleave_canary_v1.py `
  --baseline-out crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v1_20260823.json

python crosscheck/check_d972_pent_interleave_canary_v1.py `
  --baseline-out crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v1_20260823.json `
  --receipt search/certs/d972_pent_interleave_canary_v1_20260823.json `
  --receipt-bytes 9844 `
  --receipt-sha256 2a69c0ab95da81086764dae60abcb32d5fb51d6b7abd30f2d251343358b341d1 `
  --manifest search/certs/d972_pent_interleave_canary_manifest_v1_20260823.json `
  --manifest-bytes 1880 `
  --manifest-sha256 c59150b5d9beff3b6abf6a7daf9128ead97a8f9ee2408bcb5c742506d47bd323 `
  --verdict-out crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_v1_20260823.json
```

| checker artifact | bytes | SHA-256 |
|---|---:|---|
| `crosscheck/check_d972_pent_interleave_canary_v1.py` | 50,135 | `1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8` |
| `crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v1_20260823.json` | 14,343 | `ea90d3626538d00fc2ac7f2251b66f8780fdb37bbba4fd659b3959ada089e426` |
| `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_v1_20260823.json` | 7,120 | `0dac78135956a82546d6967f11eb729ba4507afb0bd92c663105ae2ee4b0dbc2` |

The report's own byte count and hash are intentionally supplied by the external
handoff after the file is closed, avoiding a recursive self-hash claim.

```text
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
```

# Luna checker 159n/159o p=2 receipt replay v3

## Outcome

The immutable p=2 receipt binds and its mathematical core replays independently:
the corrected commutator instrument is sensitive, while the separately gated
actual-charming+onto subset is blind.  This is a **scoped p=2 core PASS**.

The receipt nevertheless fails the mandatory wrong-order destructive-control
contract.  Its full-Q2 figures are not the figures obtained by applying the
literal and reversed products to the five actual coface images of each of its
own 128 Q2 representatives.  The independent replay therefore stops the
overall cross-check at

```text
CORRECTED_PENT_CANARIES_FAIL_CLOSED_CONTRACT_MISMATCH
```

No pent-canary, rung, interleave-ready, all-prime, or `K2` promotion is made.
The exact first failed check is
`WRONG_ORDER_FULL_Q2_DISTINCT_COUNT`.

## Immutable handoff and firewall

The two files were byte- and SHA-256-bound before JSON parsing.

| immutable input | bytes | SHA-256 |
|---|---:|---|
| `ci/pent159n_p2_v9_artifacts_32651230906/d972_pent_interleave_canary_p2_receipt_v9_20260824.json` | 211,971 | `bc1e3e0e610f6043567017b220c4e7947da9c5541a2130dbd63116b28ea9c84e` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v9_20260824.json` | 6,394 | `da156b1256b640fd00a693ea42de1899a93d7f3ba16a1d00ba81f9bb3da072ea` |

The broker handoff identifies run `32651230906` and commit
`a95248f5fab34c1ccf1186bd6d5697d8f72e15a4`.  The execution manifest is the
pre-registered `DISPATCH_READY_NOT_RUN` manifest; the run/commit identity comes
from the immutable broker handoff, not from a fabricated post-run manifest
field.

The checker opened no producer source, helper, report, generated source, or run
log.  It imported only the frozen independent checker lineage.  No GAP, GHA,
git, workflow, main Sol-reply, or es7ops action was used.

## Scoped p=2 core replay

The checker rebuilt the p=2 Jennings quotients and evaluated receipt words
semantically, without trusting producer pc coordinates as group operations.
All of the following checks pass:

- exact quotient orders `|Q2|=128`, `|Q3|=512`, and `|Q4|=2^26`;
- all five coface maps and all four deletion maps, with the literal paper
  residual `RHS^-1*LHS`;
- original-W2 rejection and raw-Lie use as calibration only;
- the complete eight-element commutator subgroup instrument, with four
  identity and four nonidentity defects;
- all 512 semantic gate keys (`4` residues times `128` Q2 elements), with no
  omission or duplicate;
- sequential gate counts: 480 derived failures, 16 first-hexagon failures,
  eight second-hexagon failures, and eight survivors;
- the same eight actual-charming+onto survivors, all eight with identity
  `Dpap` defect;
- the concrete nonzero degree-3 Brunnian witness and all four deletion tests.

Thus the receipt's scoped observation is reproduced:

```text
p=2 instrument: 4/8 nonidentity
p=2 actual-charming+onto subset: 0/8 nonidentity
```

This observation is prime-local.  It says nothing about the p=3 instrument or
about all class-3 primes.

## Mandatory wrong-order control: exact discrepancy

For every receipt representative in the complete `m=0` Q2 transversal, the
checker forms the actual coface images

```text
A = phi12,3,4(f)
B = phi1,2,34(f)
C = phi234(f)
E = phi1,23,4(f)
F = phi123(f)
```

and compares

```text
literal = A^-1 * B^-1 * C * E * F
mutant  = F * E * C * B^-1 * A^-1.
```

Multiplication here is ordinary abstract group multiplication, implemented by
left-to-right word concatenation in the independent truncated group algebra.
No GAP convention is involved.  A consistent GAP native/display reversal
cannot change abstract equality or whether a pair commutes.

| full 128-element Q2 transversal | receipt | independent replay |
|---|---:|---:|
| literal differs from reversed mutant | 96 | 64 |
| at least one of the five actual coface factors fails to commute | 0 | 96 |
| all five actual coface factors commute | true | false |
| both residuals differ and an actual factor pair fails to commute | not supplied | 64 |

The first discriminator in receipt-transversal order is `f_word=[1,1,2]`:
the literal and mutant defects differ, and the actual factors `phi123(f)` and
`phi234(f)` do not commute.

The receipt instead supplies an external S3 example in which arbitrarily
listed factors `E` and `F` do not commute.  That example is a generic order
sanity check; it is not a five-coface image tuple induced by one receipt
candidate `f`.  It therefore cannot satisfy the mail's required
noncommuting, coface-derived wrong-order discriminator.  The three failed
checks are exactly:

```text
WRONG_ORDER_FULL_Q2_DISTINCT_COUNT
WRONG_ORDER_FULL_Q2_NONCOMMUTING_COUNT
WRONG_ORDER_FULL_Q2_COMMUTING_ALL
```

The other 36 replay checks pass.  Because this destructive control is
mandatory, its STOP applies to the overall cross-check even though the scoped
p=2 semantic core passes.

## Deferred gates and routing

The producer receipt explicitly defers the `K1` intersection
isolation/diamond, literal row-36 full fibre, p-specific containment,
`CLAIM-COVER`, and p=3 instrument.  The independent v3 baseline's abstract
row-36 count of 64 for p=2 is checker-only and does not cross-check a missing
producer literal fibre.  Those gates remain closed.

The p=2 actual-charming blindness routes to a separate p=3 campaign after the
wrong-order contract is repaired.  It does not imply p=3 blindness.  A canary
receipt cannot automatically name `K2`; isolation/cost/fairness adjudication
remains with the parent.

## Reproduction and sealed artifacts

The replay was run twice to temporary paths after the final checker edit and
produced byte-identical 12,730-byte verdicts with SHA-256
`7055f9b8c89cd0d96e54bf9eac0f8a9bf5f4d736bedd094f69d32882012e7372`.
The final run produced the same bytes.  A deliberately wrong receipt hash
failed before parse and emitted no verdict.  AST, UTF-8/no-BOM,
zero-width/trailing-whitespace, and verdict self-digest audits pass.

```powershell
python crosscheck/check_d972_pent_interleave_canary_replay_v3.py `
  --receipt ci/pent159n_p2_v9_artifacts_32651230906/d972_pent_interleave_canary_p2_receipt_v9_20260824.json `
  --receipt-bytes 211971 `
  --receipt-sha256 bc1e3e0e610f6043567017b220c4e7947da9c5541a2130dbd63116b28ea9c84e `
  --manifest search/certs/d972_pent_interleave_canary_p2_manifest_v9_20260824.json `
  --manifest-bytes 6394 `
  --manifest-sha256 da156b1256b640fd00a693ea42de1899a93d7f3ba16a1d00ba81f9bb3da072ea `
  --run-id 32651230906 `
  --commit a95248f5fab34c1ccf1186bd6d5697d8f72e15a4 `
  --verdict-out crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v3_20260824.json
```

| sealed artifact | bytes | SHA-256 |
|---|---:|---|
| `crosscheck/check_d972_pent_interleave_canary_replay_v3.py` | 32,332 | `87bc0eda311701d086c9738187a9eb84059aad939c12ea1a8d45d5b26b1ac08f` |
| `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v3_20260824.json` | 12,730 | `7055f9b8c89cd0d96e54bf9eac0f8a9bf5f4d736bedd094f69d32882012e7372` |

The verdict self-digest is
`6826728afd1d73d807293950b74eee9584af1952cf180dc6519819efd6b7db22`.
The report's byte count and SHA-256 are supplied after close to avoid a
recursive self-hash claim.

```text
CORRECTED_PENT_CANARIES_FAIL_CLOSED_CONTRACT_MISMATCH
```

# Task 824 Sol(max) hostile audit — A0-v17 / rho2 result scope

## 1. Run and artifact boundary

`VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS`.

For the commissioned acquisition identity, run/attempt `33839962829/1` at
head `17a8439c766d92719d7ae7d35846ea444da598fa`, the downloaded accepted
artifact is internally coherent: every manifest receipt matches its regular
file, the independent checker verdict binds both the manifest and packed
rho2, and the accepted and explicitly unchecked payload copies are
byte-for-byte identical.  No arithmetic, size, or digest mismatch was found.
The unchecked copy remains only a recovery artifact; it has no verdict of its
own and must not be promoted merely because its payload equals the later
accepted copy.

The workflow checks out `github.sha`, authenticates the exact producer and
checker sources, uploads the recovery copy immediately after production, and
uploads the accepted copy only after the independent checker marker.  The
audited source receipts are:

| input | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `proof_r07_first_rung_witness_presentation_dovetail_v479.md` | 12,280 | 292 | `df6850c9e7c86a83ade26c37064a7deb38ec3c8d7907b1eec6ff0d5268b22986` |
| `sol_reply_641_audit_r07_first_rung_dovetail_v479.md` | 12,498 | 265 | `498df880f86805cffab50756dc32435a2a79a3426071c7bdd290820a6dadddf7` |
| `d972-r07-a0-fresh-precision2-endpoint-v17.yml` | 13,818 | 213 | `94ff396ed41ff5a6231d5b2fbe79648da921c02f809199542a7195080c7d5c75` |
| producer v9 | 70,945 | 1,272 | `1422bec44e1367c0ea22043cb7b5e844ba8e7df69e3da763bd08e372d5dc8046` |
| checker v9 | 113,012 | 1,969 | `7b2beb39dbdc65494f85fa4451ed69d99a22685d11f1d4fef6e671322d24098d` |
| `proof_r07_endpoint_signature_precision2_consumer_v471.md` | 8,819 | 220 | `38d271514baf838953b6003f954be60c689771f0fd1c9fec14de1dfc55daf99f` |
| `sol_reply_613_audit_r07_endpoint_signature_precision2_consumer_v1.md` | 9,923 | 219 | `04acf864fd2fd95c13880510feb5087588f3f3970418f47ed44614f5bc74f75b` |

One provenance limit must remain explicit.  The payload manifest and checker
verdict bind their Task625 ancestry, but neither serializes the *current*
Task640 run, attempt, head, workflow digest, or GHA artifact identity.  Thus
the current run/head tuple is the commissioned external acquisition context,
not a fact recoverable from the payload bytes alone.  A downstream durable
launch must authenticate the GHA run/artifact metadata rather than treating a
download-directory name as a cryptographic receipt.

## 2. Complete source reading and implementation relation

The seven required repository inputs, `task640-verdict.json`, the accepted
manifest, and both logs were read completely.  The implementation matches the
v471/v479 split.  It consumes the accepted grade-one word-bearing root
`C_1=Compose(C_<1,C_T)` and evaluates the next precision endpoint branch.  It
does not construct the complete target-independent presentation `P_1`.

The checker has no import edge to the producer and independently implements
the endpoint model, path-signature recurrence, bucket aggregation, ternary
packing, parent authentication, and dense-coordinate comparison.  Its log
recomputes `L=21608`, `U=13043`, `G=21287`, completes all 23 reached-seed base
canaries and all 21,287 bucket actions, and ends exactly with
`R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS`.  The producer log
likewise reaches 23/23 base canaries and 21,287/21,287 aggregation, ending at
895 elapsed seconds.  The runtime profile disables the generic roster,
generic target/model/joint closure, base-Fox rows, and PB3/PB4 boundary rows;
there is no evidence of an accidental generic closure or another hidden
heavy phase.

## 3. Exact mathematical scope of the checker PASS

The positive result is only the following:

> a checker-gated, independently replayed **precision-two endpoint candidate**
> rho2 for the fixed accepted `C_1` word branch, with zero 32,260-coordinate
> lower part and the emitted 48,384-trit top part.

The positive claim fields are consistent: the Task595 grade-one MEMBER
equation is zero, the Task625 physical replay is accepted, all seven endpoint
canaries and the first-six typed restriction pass, the lower row is all zero,
packing round-trips, and the precision-two bucket aggregation is complete.
These are dependency/replay statements, not a new grade-two decision.

Every negative or nonterminal claim is also explicit and must be preserved:

```text
direct_occurrence_replay=false
next_degree2_residual=null
grade2_MEMBER=false
grade2_NONMEMBER=false
A0=false
ORDER_54432=false
full_Q0=false
COMMON=false
cofinal_lift=false
FAKE=false
IHARA=false
cross_checked=false
verified=false
```

In particular, this does **not** prove grade-two MEMBER, grade-two NONMEMBER,
full A0, COMMON, or any compatible/cofinal lift.  It also does not claim a
full direct replay of every occurrence/path: the independent checker directly
checks the reached-seed bases and four actor extensions, then independently
replays all registered signatures/buckets by the authenticated conjugacy
recurrence.

There is a deliberate distinction between the process fact “an independent
checker replayed it” and the serialized atelier status `cross_checked`.  Both
the manifest and the checker verdict explicitly set `cross_checked=false`;
the current targeted consumer also requires that false value.  Under the
fail-closed vocabulary this audit must therefore not silently relabel the
artifact `cross-checked`.  The safe phrase is exactly **checker-accepted,
independently replayed endpoint candidate**.  A later `cross_checked=true`
promotion would require a separate versioned adjudication receipt binding the
two implementations and this exact output; it must not be obtained by
rewriting either v9 artifact.  No Lean evidence exists, so `verified=false`.

## 4. Counts and digests

The manifest is canonical ASCII JSON with a final LF.  All seven listed
payload receipts match:

| payload object | bytes | SHA-256 |
|---|---:|---|
| `authenticated-roots.json` | 255,846 | `af1b035e0eb0af6e593770affb52a52905609fd9c19e988b0b7e8cf69e7592c5` |
| `lower-dense.bin` | 32,260 | `c5657f998c12426cb1f2c1b4ae1e3a99ce4df9d61101eb33fba7921303bb4830` |
| `path-signatures.json` | 28,393,211 | `ef7fbd1d44647c058b33a1c18894ff5411dcd7870e7cf7e24b6763b68557ab25` |
| `rho2.bin` | 12,096 | `b41b9e69fc1257bb1542062a2496bc94bd3cbe6b01e03aba653dae2e4af17c2e` |
| `rho2-dense.bin` | 48,384 | `abfafbc7521af43c75f1b5a73a6da5d37b90ec1648b649401d684a58cf16752e` |
| `signature-buckets.json` | 46,469,668 | `e67876dce3bb144ad6afa4895236c8fc37fbc0488c135f9903d8288039829c43` |
| `target-dense.bin` | 80,644 | `122dca3cf3dc3299214f1ba4c2bc5b82dbe64e510f8aef482329316c2a935ea2` |

The independent bounded byte replay gives:

- lower coordinates: 32,260, all zero;
- top coordinates: 48,384 trits;
- packed length: 12,096 bytes, with four base-3 trits per byte and exact
  decode/re-encode equality;
- grade-one selected coefficient count: 3,317;
- rho2 support: 32,165;
- canonical sparse rho2 SHA-256:
  `5ac6e05b39d51008da90fcd9e6963dbc0f0ff13d31cae7088824f0cf5c6d78c5`;
- reached seeds, exactly 23:
  `1,2,3,16,17,20,21,24,25,26,27,28,29,30,31,32,35,37,39,40,41,42,43`;
- compression counts: `L=21608`, `U=13043`, `G=21287`, with
  `G<=L`, 44 cached seeds, and 21,287 completed actions.

The central envelopes are:

| object | bytes | SHA-256 |
|---|---:|---|
| accepted `manifest.json` | 26,047 | `55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488` |
| `task640-verdict.json` | 418 | `cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848` |
| `producer.log` | 7,173 | `67b930eed7774f5afd4ca000bb4fe111e6c08a15449fe8f20619d0ec544dbcdf` |
| `checker.log` | 453 | `5104da275f04196afee777805f6c61471b05a39fd2785c246bb9415ea91569bd` |

The verdict binds manifest SHA-256 `55c42f...f61488`, packed-rho2 SHA-256
`b41b9e...17c2e`, and the exact 32,260/48,384 coordinate counts.  There is no
mismatch to reject.

## 5. Exact next dependency graph and adapter

V479's two branches specialize at this rung as follows:

```text
accepted presentation predecessor ---> complete target-independent P1 ----+
accepted C1 word ancestry ----------> this fresh rho2 endpoint candidate --+-->
                                                        targeted grade-two join
                                                        -> MEMBER or NONMEMBER
```

The canonical-P1 v6 workflow has no rho2 input or rho2 reference; it derives
the complete target-independent `P_1` from its presentation ancestry.  Thus
this rho2 is an input to the **targeted grade-two join only**, not to canonical
P1 production.  The branches may proceed concurrently, but the join may use
neither as a substitute for the other.  In the commissioned v220 state the
canonical P1 producer is still live/unaccepted, so the join does not yet have
both parents.

The present targeted-grade2 v5 producer and checker do require `rho2_parent`,
`p1_parent`, and `task554_parent`, but they do **not** yet accept this artifact
as written:

1. Their `RHO2_VARIANTS` tables accept only payload-v5/checker-v6 and
   payload-v6/checker-v7.  The present pair is payload-v9/checker-v9, so both
   fail closed at `NOT_READY:parent.rho2.versioned_schema`.
2. Their receipt readers require `manifest.json`, all seven payload files, and
   the checker verdict to be basename-only files under one absolute root.
   The accepted GHA artifact instead places the manifest/seven files under
   `task640-payload/` and `task640-verdict.json` one directory above it.

The exact narrow adapter is therefore: authenticate the GHA run/attempt/head
and accepted artifact metadata; copy or stage the accepted payload and the
unchanged 418-byte verdict into one fresh flat root; bind the 26,047-byte
manifest receipt, its exact seven-file receipt list, and the verdict receipt
in the launch JSON; and add the exact v9 schema/marker/checker-schema/checker-
marker tuple to **both** independent targeted-grade2 validators, with mutation
tests rejecting mixed dialects.  Renaming v9 to an older dialect, weakening
the basename rule, or trusting the directory name is not an adapter.

That adapter is only the parent handoff.  Task818's separate foreign-basis
node-binding repairs and the still-hard occurrence-aggregation/physical-
column-generator gates remain prerequisites before a grade-two terminal can
open.  None of those downstream obligations invalidate the rho2 bytes, and
none is discharged by this checker PASS.

## 6. v220 counters

No mathematical numerator moves:

- A0 remains **0/1 actual**;
- first-rung grades remain **1/6 cross-checked**;
- the registered first-rung denominator remains six, and the A0 denominator
  remains one.

The exact qualitative denominator/state advance is narrower: the grade-one
to grade-two **word branch** moves from “recoverable candidate under checker”
to “checker-gated accepted, independently replayed rho2 endpoint candidate.”
The presentation branch still awaits accepted canonical `P_1`; the two-parent
grade-two join has not run.  There is therefore no grade-two numerator, no
full-Q0/A0/COMMON numerator, and no compatible/cofinal-lift state advance.

## 7. Terminal

The explicit narrow repairs are downstream dialect/layout/provenance binding,
not a repair of the computed coordinate vector.  Status promotion and the
unfinished physical join remain separate gates.

```text
VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS
A0=0/1_ACTUAL
GRADE2_MEMBER=NOT_DECIDED
RHO2_ENDPOINT=CHECKER_ACCEPTED_INDEPENDENTLY_REPLAYED_CANDIDATE
CROSS_CHECKED=false
VERIFIED=false
NEXT_OWNER=TARGETED_GRADE2_JOIN_ADAPTER_OWNER_AFTER_ACCEPTED_CANONICAL_P1
```

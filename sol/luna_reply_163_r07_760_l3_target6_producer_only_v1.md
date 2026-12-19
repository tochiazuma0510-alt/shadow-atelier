# Luna reply 163: g760 L3 target6 producer-only GHA lane v1

## 1. Outcome

The requested producer-only GAP driver is complete:

- `search/d972_r07_760_l3_target6_producer_only_gha_driver_v1.g`
- bytes: `14318`
- SHA256: `1c64eeba0812aced99957e8f3ca20d56d5784714c1c8b149f57a4e01b6b2ceea`
- encoding audit: ASCII only

Full mode starts exactly one subprocess, the already pinned producer
`search/d972_r07_760_l3_target6_v1.py --full`.  It starts no checker and
imports no checker.  The internal producer cap is 10,200 seconds and the
outer shell cap is 10,800 seconds.  Every mathematical terminal from this
lane is labelled `CANDIDATE` and `cross_checked=false`.

No local full calculation, parallel process, git operation, GHA dispatch, or
workflow edit was performed.  The producer, independent checker, paired GAP
driver, `provenance/CLAIMS.md`, and all existing receipts were left unchanged.

## 2. New information from the paired full run

While this driver was being finalized, the parent reported that independent
full run `32901384400` ended at

```text
R07_760_L3_TARGET6_UNKNOWN_RESOURCE
requested_seconds=10200
stage=j=9:D2-relator-7
```

The exact pinned v1 control flow reaches that stage only after the `j=2,...,8`
computations returned without `NONMEMBER`.  This is still a resource terminal,
not a membership or nonmembership result.  The run artifacts were not present
in this workspace, so their receipt/log SHA256 values are not invented here.

Consequently, dispatching the new thin lane with the same 10,200-second cap is
not recommended: it should merely reproduce the producer half of the already
obtained resource stop.  The driver remains useful as an immutable reproduction
lane or as a basis for the resume design in section 8.

## 3. Fail-closed full contract

The driver checks the clean-checkout pins before either mode, rejects the old
string-valued Python binding, and in full mode requires the quote-free Boolean
binding `D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_USE_PYTHON3:=true`.

It then requires all of the following:

1. exactly one producer PASS marker and exactly one shell exit sentinel;
2. no traceback, syntax/error, reject, fail, or failed token in the log;
3. byte-for-byte receipt/log marker binding by SHA256 and byte count;
4. exactly one of `NONMEMBER`, `MEMBER_INCONCLUSIVE`, `UNKNOWN_RESOURCE`, or
   `INPUT_STOP`, with receipt and log agreement;
5. `mode=full`, false global claims, the frozen g760 base, and the exact
   terminal/status/state envelope;
6. claim-free `reason` and `stage` fields for resource/input stops;
7. the direct separator canaries
   `all_generated_rows_annihilated=true` and
   `target_pairing_nonzero=true` for a producer `NONMEMBER` candidate;
8. a timing ledger saying `producer_processes=1`, `checker_processes=0`, and
   `grade=CANDIDATE`.

No producer-only outcome is promoted to `cross-checked`.  In particular, a
producer `NONMEMBER` remains a candidate until the structurally independent
checker reconstructs the relevant rows and separator and agrees.

## 4. Immutable outputs

Full mode owns and prints the path, SHA256, and byte count of each of these
files:

```text
ci/out/d972_r07_760_l3_target6_producer_only_v1.json
ci/out/d972_r07_760_l3_target6_producer_only_v1.log
ci/out/d972_r07_760_l3_target6_producer_only_v1_timing.txt
ci/out/d972_r07_760_l3_target6_producer_only_v1.ok
```

The first three paths should be given verbatim to the workflow's existing
artifact-upload step.  The driver itself performs no network upload, because
workflow modification and dispatch were outside scope.  Existing output files
must either be removed by this driver before the run or match its newly checked
content; stale-output survival and receipt mutation fail closed.

## 5. Exact GAP inputs

Bounded selftest:

```gap
D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_SELFTEST:=true;;
D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_USE_PYTHON3:=true;;
Read("search/d972_r07_760_l3_target6_producer_only_gha_driver_v1.g");;
QUIT_GAP(0);;
```

Full reproduction lane (now not recommended for a new dispatch at the same
cap, for the reason in section 2):

```gap
D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_RUN:=true;;
D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_USE_PYTHON3:=true;;
Read("search/d972_r07_760_l3_target6_producer_only_gha_driver_v1.g");;
QUIT_GAP(0);;
```

If it is nevertheless dispatched for reproduction, the GHA job timeout must
exceed the 10,800-second outer cap (190 minutes minimum; 200 minutes is the
safer wrapper value), and the runner should provide at least 12 GiB with the
producer's frozen 5,600 MiB RSS cap unchanged.

## 6. Clean pin boundary

The driver authenticates the same clean-checkout boundary as the paired v1
driver.  The independent checker and seed-span source are packaging pins only;
they are never executed or imported by this lane.

| path | bytes | SHA256 |
|---|---:|---|
| `search/d972_r07_760_l3_target6_v1.py` | 53284 | `7048e73a02e76df5d49fd359c52d5be70ae99d70aa95ebe74b28c4a18f130fde` |
| `crosscheck/check_d972_r07_760_l3_target6_v1.py` | 42005 | `355b01a67447cd371f6a1e2ebbaed73e1408181717d9ce857aecb8723bfe98ea` |
| `search/certs/d972_r07_760_l3_target6_preflight_v1_20260826.json` | 663780 | `4d305a1af415ffb5acf1d029a69c1b720961fce88dc86575d8fde2d504a787ab` |
| `sol/luna_task_163_r07_760_l3_target6_v1.md` | 9066 | `9fcdf2f25b724e9dbc225f417b0036e126e7b5e37a0778dab5e0299ee2f74e12` |
| `provenance/CLAIMS.md` (clean HEAD) | 66635 | `174ddbb50d1579c9373482552759ed2ec822846f1dd83c8d73b13c652ae77f64` |
| `docs/対話帳.md` | 234377 | `a5eadcc04468b593e0a1c7896409a59b55c6442ca489df6a91aac60d6e128a06` |
| `sol/proof_r07_joint_derived_commutator_rebase_v92.md` | 5969 | `cc56e2187fac08ffa70fe3753e200627e776b5fa591738dee5da908e4d217387` |
| `sol/audit_r07_uniform_explicit_lift_checkpoint_v95.md` | 5324 | `12877306446bcfe8b57b01751c929bdee78d15300c4f90a8311764ff2d7eeeae` |
| `sol/luna_task_162_r07_760_commutator_affine_rhs_v3.md` | 4053 | `8ca38afc6f30e8e6074f191a17541f508f29ba1da58d3b286ba4fcf33406ae21` |
| `sol/luna_reply_162_r07_760_commutator_affine_rhs_v3.md` | 8833 | `70ebb7bf433fafd77dc828efe5f71b9dd6dc982e7682a4c6397695b6a2e6bcf5` |
| `search/certs/d972_r07_616_to_760_commutator_affine_rhs_preflight_v3_20260826.json` | 184890 | `55752b6c1a748fb0b25a86d6fc1a0381a82b203112568b0b1963c5665cef0408` |
| `ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json` | 231570 | `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72` |
| `search/d972_b345_seedspan_triple4_v1.py` | 535219 | `fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29` |

All of these paths existed in the prospective clean HEAD used for the serial
selftest.  The locally dirty `provenance/CLAIMS.md` was neither read as the pin
source nor changed; the committed clean bytes above were used.

## 7. Bounded serial selftest

The final source was copied into the clean temporary extraction and run once,
serially.  Selftest mode invokes only the same producer, first with
`--self-test` and then with `--preflight`; there is no checker and no concurrent
subprocess.  The generated preflight was required to equal the pinned 663,780
bytes exactly.

Final marker (elapsed 5.2 seconds):

```text
R07_760_L3_TARGET6_PRODUCER_ONLY_V1_GHA_DRIVER_PASS mode=selftest producer_processes=2 checker_processes=0 grade=CANDIDATE preflight_sha256=4d305a1af415ffb5acf1d029a69c1b720961fce88dc86575d8fde2d504a787ab bytes=663780
```

An earlier bounded attempt completed its executed selftest body but GAP then
found one extra closing parenthesis while parsing the unexecuted full branch.
That single ASCII syntax error was repaired, after which the complete driver
parsed and the clean serial selftest above passed.  Neither attempt performed a
full mathematical calculation.

## 8. Recommended next lane: bound start-j=9 to the prior stop

The smallest non-duplicating follow-up is a versioned producer/checker adapter,
not another 10,200-second run from `j=2`.

### 8.1 Immediate `start-j=9` adapter

Add explicit arguments such as

```text
--start-j 9
--prior-stop-receipt <downloaded run-32901384400 receipt>
--prior-stop-log <downloaded run-32901384400 producer log>
```

and reject every other non-default starting index.  Before constructing any
row, the adapter must authenticate all current clean pins plus exact, newly
preregistered SHA256/byte values for both prior artifacts.  It must independently
validate the prior receipt self-digest and require exactly:

```text
schema=d972-r07-760-l3-target6/v1
mode=full
terminal_token=R07_760_L3_TARGET6_UNKNOWN_RESOURCE
result.requested_seconds=10200
result.stage=j=9:D2-relator-7
result.mathematical_membership_claimed=false
result.mathematical_nonmembership_claimed=false
static.base.base_kind=r07_760_commutator
static.base.sha256=518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d
```

The resumed receipt must retain, without replacement, a `prior_prefix_binding`
containing run id `32901384400`, commit SHA, producer SHA/bytes, prior
receipt SHA/bytes, prior log SHA/bytes, exact stop stage, inherited prefix
`[2,3,4,5,6,7,8]`, and `next_j=9`.  It must distinguish
`inherited_candidate_prefix` from the freshly computed `j_progression` and must
not fabricate the missing detailed rank rows for `j=2,...,8`.

For the pinned v1 source, reaching `j=9:D2-relator-7` is a control-flow
attestation that no earlier `j` returned `nonmember=true`: otherwise the
first-terminal loop breaks and never enters `j=9`.  This is enough for a
producer-side candidate continuation, provided the exact source and prior
receipt/log are bound.  It is not an independently replayed checkpoint and
therefore cannot by itself yield the grade `cross-checked`.

The first missing implementation input is the exact downloaded receipt/log
SHA256 and byte pair from run `32901384400`.  The adapter must `INPUT_STOP` if
those preregistered values are absent or differ.

### 8.2 Durable checkpoint format

For later resource stops, write a new immutable checkpoint immediately after
each completed `j`.  Each checkpoint should contain:

- the complete public row receipt returned by `compute_j_bfs`;
- `completed_j_prefix`, `next_j`, and `first_nonmember_j=null`;
- base/static/pin-bundle digests and producer source SHA/bytes;
- previous-checkpoint SHA/bytes and its own canonical self-digest;
- false membership/nonmembership/global claims until a terminal is actually
  produced.

On resume, rebuild the static g760 target and legal/PB4 inputs, compare all
static digests, require that completed indices are an exact prefix of
`[2,...,12]`, require `nonmember=false` and `separator=null` in every inherited
row, and start only at `next_j`.  The terminal receipt should hash-bind the full
checkpoint chain.  A separate independent checker must either recompute the
inherited prefix or validate an independently produced prefix certificate
before any resumed `NONMEMBER` is promoted beyond `CANDIDATE`.

If relator-level recovery is desired, serialize `F3BitEchelon.pivots` only
after a whole D2 relator closure returns.  A lossless JSON encoding is a list,
sorted by increasing pivot,

```text
[[pivot, plane1_as_lowercase_hex, plane2_as_lowercase_hex], ...]
```

bound to `j`, dimension, basis SHA, exact completed-relator prefix, rank, and a
canonical self-digest.  On load, require disjoint bit planes within the
dimension mask, leading coordinate equal to the recorded pivot, pivot
coefficient one, unique pivots, and successful echelon replay before continuing
with the next relator.  There is no such state in run `32901384400`, so the
first resume must recompute the `j=9` closures from relator 1; it must not
pretend to restart at relator 7.

A sensible first resume budget is the producer's current maximum 21,600
seconds, with an outer cap above it and per-`j` immutable checkpoints.  This is
only a resource recommendation, not a claim that `j=9,...,12` will finish.

## 9. Grade ledger

```text
PRODUCER-ONLY FULL: NOT RUN LOCALLY
NEW GHA DISPATCH AT SAME CAP: NOT RECOMMENDED
INDEPENDENT RUN 32901384400: UNKNOWN_RESOURCE (parent-reported)
PRODUCER-ONLY MATHEMATICAL GRADE: CANDIDATE ONLY
CROSS-CHECKED: NO
LEAN-VERIFIED: NO
```

# Luna Reply 829 — targeted grade-two rho2-v9 adapter v7

## 1. Disposition and scope

Implemented the commissioned offline adapter only. The authorized new files
are:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v7.py
search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py
search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py
sol/luna_reply_829_r07_targeted_grade2_rho2_v9_adapter_v7.md
```

The v6 producer/checker remain byte-for-byte unchanged. No workflow, GHA
dispatch, Git operation, physical-column implementation, mathematics, or
credential/API client was added.

## 2. Immutable acquisition binding

Both v7 validators and the offline stager require the exact canonical object
below; it is commissioning/API evidence and is not inferred from payload bytes
or a download-directory name.

```text
schema=d972.r07.targeted-grade2.rho2-v9.acquisition.v1
repository=tochiazuma0510-alt/shadow-atelier
run_id=33839962829
run_attempt=1
head_sha=17a8439c766d92719d7ae7d35846ea444da598fa
workflow_path=.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v17.yml
workflow_id=349904905
event=push
conclusion=success
artifact_id=9925190479
artifact_name=task640-fresh-rho2-v17-33839962829-1
artifact_archive_bytes=6049643
artifact_digest=sha256:01722bfda081e577195aa6ca9c0bba3425a50dcfd829eca6ac23e33cb5d79ca4
```

The canonical `acquisition.json` envelope is 550 bytes with SHA-256
`306c5906be7af744852a751c7af3b1fe0ab48a636b5d601bd34a10205499896b`.
Receipt validation requires filename `acquisition.json`, exact byte count and
digest, canonical ASCII JSON, and exact equality of all 13 fields. Thus the
accepted artifact and the unchecked sibling cannot be substituted by changing
run, attempt, head, workflow, event, conclusion, artifact id/name/size, or
artifact digest.

## 3. v9 dialect, receipts, and layout

The complete producer/checker tuple is registered independently in both v7
files and is never relabeled as v5/v6:

```text
payload schema  = d972.r07.a0.fresh-precision2-endpoint-signature.v9
payload marker  = R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CANDIDATE
checker schema  = d972.r07.a0.fresh-precision2-endpoint-signature.v9.checker
checker marker  = R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS
```

Input is accepted only as this exact safe, regular-file roster:

```text
INPUT/task640-payload/manifest.json
INPUT/task640-payload/authenticated-roots.json
INPUT/task640-payload/lower-dense.bin
INPUT/task640-payload/path-signatures.json
INPUT/task640-payload/rho2.bin
INPUT/task640-payload/rho2-dense.bin
INPUT/task640-payload/signature-buckets.json
INPUT/task640-payload/target-dense.bin
INPUT/task640-verdict.json
```

The Task824 manifest receipt is exactly 26,047 bytes, SHA-256
`55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488`; the
verdict receipt is exactly 418 bytes, SHA-256
`cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848`.

The stager's fresh output root is flat and contains exactly:

```text
manifest.json
authenticated-roots.json
lower-dense.bin
path-signatures.json
rho2.bin
rho2-dense.bin
signature-buckets.json
target-dense.bin
task640-verdict.json
acquisition.json
```

The seven unchanged payload receipts are:

| file | bytes | SHA-256 |
|---|---:|---|
| `authenticated-roots.json` | 255846 | `af1b035e0eb0af6e593770affb52a52905609fd9c19e988b0b7e8cf69e7592c5` |
| `lower-dense.bin` | 32260 | `c5657f998c12426cb1f2c1b4ae1e3a99ce4df9d61101eb33fba7921303bb4830` |
| `path-signatures.json` | 28393211 | `ef7fbd1d44647c058b33a1c18894ff5411dcd7870e7cf7e24b6763b68557ab25` |
| `rho2.bin` | 12096 | `b41b9e69fc1257bb1542062a2496bc94bd3cbe6b01e03aba653dae2e4af17c2e` |
| `rho2-dense.bin` | 48384 | `abfafbc7521af43c75f1b5a73a6da5d37b90ec1648b649401d684a58cf16752e` |
| `signature-buckets.json` | 46469668 | `e67876dce3bb144ad6afa4895236c8fc37fbc0488c135f9903d8288039829c43` |
| `target-dense.bin` | 80644 | `122dca3cf3dc3299214f1ba4c2bc5b82dbe64e510f8aef482329316c2a935ea2` |

Both validators now require `rho2_parent` keys exactly
`root,manifest,files,checker,acquisition`; for v9 they additionally bind the
exact manifest receipt, seven-file receipt map, verdict receipt, verdict
canonical bytes, and all inherited dimensions, packing, roots, occurrence,
compression, and false-flag checks. The Task827 terminal P1 entry added to
both `P1_VARIANTS` is:

```text
d972.r07.canonical-p1-dag-degree2-lift.v8
CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE
```

`d972.r07.canonical-p1-dag-degree2-lift.checkpoint.v8` and
`UNCHECKED_PREFIX_CHECKPOINT` remain rejected.

Exact staging CLI:

```text
python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py --input INPUT --output OUTPUT --acquisition ACQUISITION
```

The stager rejects traversal, nested/unflattened or extra/missing entries,
links, non-regular files, schema/dialect mismatch, receipt mutation, and an
existing output. It streams each of the seven payload files once with a
1-MiB bounded buffer, hashes while copying, fsyncs files, and promotes a
same-volume temporary directory with an absent-destination atomic rename.
Only the small manifest/verdict/acquisition envelopes (26,047/418/550 bytes)
are retained; the 28-MB and 46-MB JSON payloads are never materialized by the
adapter.

## 4. Hostile fixtures and bounded verification

The inherited v6 selftests were retained. New v9-specific fixtures in both
independent validators report:

| contract | result |
|---|---:|
| exact v9 tuple | PASS |
| v9 payload + each legacy checker dialect | 2 rejected |
| each legacy payload + v9 checker dialect | 2 rejected |
| acquisition absent + 13 field mutations + one-byte mutation | 15 rejected |
| exact manifest receipt mutation | 1 rejected |
| P1 v8 candidate / checkpoint | accepted / rejected |

The stager's tiny fixtures additionally cover exact flat-roster acceptance,
extra/missing/nested/traversal/link/overwrite rejection, generic one-byte
manifest/verdict/payload mutation, acquisition absence/unbinding/mutation, and
atomic promotion. The Windows runner lacks symlink privilege, so its honest
report is `SKIPPED_NO_SYMLINK_PRIVILEGE`; the link gate itself rejects a link
when the platform permits creation.

Commands and bounded timings from the final run:

```text
python -B search/d972_r07_targeted_grade2_owner_generated_join_v7.py --selftest       PASS, 664 ms
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py --selftest PASS, 379 ms
python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py --selftest         PASS, 158 ms
```

The new stager has one bounded copy/hash pass per listed payload. The v7
consumer changes add only the exact acquisition read/receipt and v9 envelope
checks; inherited v6 durable receipt hashing/materialization behavior is
reported separately and was not expanded into a prefix rescan, dense cache,
or result-dependent traversal.

## 5. Honest production boundary

The launch path remains:

```text
validate_launch
  -> validate_rho2_parent (acquisition + exact v9 receipts)
  -> ForwardAncestryOwner.connection_descriptor(0)
  -> Presentation1.lift2(0)
  -> _instruction(0)
  -> _precision_one(0)
  -> physical_lift
  -> NOT_READY:implementation.physical_lift.occurrence_aggregation
```

The producer's member/nonmember replay and the independent checker's
member/nonmember checks retain the unconditional
`NOT_READY:implementation.physical_column_generator` gate. No grade-two
MEMBER/NONMEMBER, A0, COMMON, cofinal/compatible lift, FAKE, or IHARA result
is reachable or claimed; `verified` remains false.

## 6. File receipts

All files below are UTF-8 without BOM, CR count zero, other control-byte count
zero, and end with LF.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v7.py` | 134813 | 2822 | `67d4910c25f2ba3de24d154692133e9331e4b5cf3dc0f4a43473185d8de15281` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py` | 94810 | 1960 | `f7a0a3b28d553a170bea07b77d58954344cdbfa8fdb8eb3d5ace7201501aaa91` |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py` | 21172 | 510 | `329c0e090f3798fa776d45cc20cf4939bcd8a44eb44fdf12847876f5b797d8e8` |
| `search/d972_r07_targeted_grade2_owner_generated_join_v6.py` (unchanged) | 125058 | 2640 | `eb2f3a5a7b44e9cf4936b338db14e270920454d6697657e5ed3ed55332cbf5c4` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py` (unchanged) | 84669 | 1757 | `e63a9d455f4d2fc760761a7c0d822827d2200508310089221ea4acd401f7e2d6` |

RHO2_V9_ADAPTER_ONLY=true
GRADE2_MEMBER=false
GRADE2_NONMEMBER=false
A0=false
COMMON=false
COFINAL=false
FAKE=false
IHARA=false
verified=false

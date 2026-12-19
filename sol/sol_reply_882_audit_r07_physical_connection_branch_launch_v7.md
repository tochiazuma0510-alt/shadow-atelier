# Sol Task882 hostile release audit: branch-native physical connection v7

## Ruling

**PASS.  The v7 launch-only delta is safe for exactly one marker push on
`sol/r07-explicit-lift-20260825` against fixed P1 artifact `9931437113`.**

I audited only gates A--D against the Task876 v6 PASS.  I did not rerun the
heavy v6 mathematical audit, inspect a production candidate, implement a
change, use Git/GHA/credentials, or alter producer/checker/workflow files.

| Gate | Result | Exact evidence |
|---|---|---|
| **A. Trigger and job gate** | **PASS** | Safe `BaseLoader` parsing gives exactly `on.workflow_dispatch` and `on.push.branches = [sol/r07-explicit-lift-20260825]`, with one job.  Its gate is exactly `${{ github.event_name == 'workflow_dispatch' || contains(github.event.head_commit.message, '[fire-r07-canonical-p1-physical-connection-v7]') }}`.  An independent combined trigger/gate oracle gave manual dispatch = run, exact marker push = run, wrong v6 marker = skip, ordinary push = skip, exact marker on `master` = not triggered, and `pull_request` = not triggered.  After marker substitution, the gate and branch filter are byte-for-value identical to the commissioned established v9 pattern. |
| **B. Push input resolution** | **PASS** | The seven push P1 values resolve to run `33851744070`, attempt `1`, head `6673eb2ea15ca6022acc2ddc5a8a204a0380172f`, artifact id `9931437113`, name `task809-canonical-p1-degree2-lift-v9-33851744070-1`, bytes `641518300`, and digest `sha256:6d6f2ec6eb7f1245b8e7d52645c710ecd519ae0cc442340237d1098c7fa63d5c`.  All seven push resume values resolve to empty.  Manual-oracle values resolve to their supplied inputs.  The only 14 `inputs.*` references in the entire v7 file are the 14 top-level resolver definitions; authority guards, P1 download, launch environment, and resume guards/download use resolved environments.  The unchanged v6 equality guards still require all seven P1 values to equal the fixed identity on manual dispatch. |
| **C. Exact-byte non-regression** | **PASS** | I removed only the added push trigger, 14 resolver lines, and job gate; mapped every resolved-environment use back to its corresponding v6 input; and reverted the workflow plus two upload labels from v7 to v6.  The resulting bytes equal the complete Task876 v6 workflow byte-for-byte.  Thus producer/checker paths and receipts, all 11 immutable pins, semantic/Task712 parents, 330/360-minute caps, checkpoint publication, checker condition, and final candidate condition are unchanged.  No `*physical_connection_v7.py` exists.  The exact immutable preflight passed all 11 current files, including producer v5 `26fee30c...`, checker v6 `c2f82d7...`, and the checker-v5 envelope pin `9bffba99...`. |
| **D. Exact parse and bounded execution** | **PASS** | Exact v7 YAML parsed with string key `on`, one job, and seven `run` scalars.  Git Bash `bash -n` passed all seven exact scalars.  Both exact post-YAML `<<'PY'` bodies compiled.  The immutable body executed successfully; the launch-builder body executed with bounded injected authority metadata and emitted nine source plus two executable receipts with the audited v6 checker and v5 executable pair. |

## Final workflow receipt

The v7 workflow is LF-only, has no BOM/CR, and ends in LF.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v7.yml` | 26967 | 356 | `06f54e66d43228c76e0f91798aac94ecb45a169e7d9ff56154e40fb716c68016` |

This PASS authorizes exactly one push carrying
`[fire-r07-canonical-p1-physical-connection-v7]` on
`sol/r07-explicit-lift-20260825`, using fixed P1 artifact `9931437113`.  It
establishes no connection result, grade2, A0, COMMON, cofinal lift, fake,
Ihara, `cross_checked`, or `verified` result.

VERDICT=PASS
SAFE_TO_PUSH_TRIGGER_GHA=yes
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

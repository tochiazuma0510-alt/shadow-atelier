# Sol Task889 hostile release audit: physical-connection v9 artifact repository schema

## Ruling

**PASS.  The v9 repository-schema repair is safe for exactly one marker push
on `sol/r07-explicit-lift-20260825` against fixed P1 artifact `9931437113`.**

I audited only gates A--C.  I queried public GitHub metadata without
credentials, did not inspect/download artifact payloads, and did not use
Git/GHA or alter implementation/workflow files.

| Gate | Result | Exact evidence |
|---|---|---|
| **A. Live artifact schema** | **PASS** | Public metadata for Task554 prepare artifact `9865061266` and P1 artifact `9931437113` has exactly the top-level keys `archive_download_url, created_at, digest, expired, expires_at, id, name, node_id, size_in_bytes, updated_at, url, workflow_run`.  In both responses, `workflow_run` has exactly `head_branch, head_repository_id, head_sha, id, repository_id`; it has no nested `head_repository`.  Both numeric repository fields equal `1312092366`.  The Task554 record retains run/head `33677346616` / `22c6dddb43d107c05e65f53ad898823ae8ebe276`; the P1 record retains `33851744070` / `6673eb2ea15ca6022acc2ddc5a8a204a0380172f`. |
| **B. Fail-closed authority predicates** | **PASS** | Both exact jq branches contain `.workflow_run.repository_id==1312092366` and `.workflow_run.head_repository_id==1312092366`; the obsolete nested-name predicate is absent.  They retain exact id/name/size/digest/`expired=false`/expiry/run/head checks and `gh api "repos/$repo/actions/artifacts/$id"`.  P1 and optional resume both use the shared non-expiry helper; resume therefore receives the same two repository-id checks.  Independent expiring and non-expiring oracles accepted the two live-shaped records.  Mutating either repository id, artifact id, name, bytes, digest, expiry validity, expired flag, run id, or head rejected in each branch (20 mutation rejections total); the old nested-only shape also lacks the required numeric identities and rejects. |
| **C. Exact v8 non-regression** | **PASS** | Replacing only the four v9 workflow/marker/upload labels and the two commissioned numeric-schema conjuncts recovers the complete v8 workflow byte-for-byte.  Thus v8's Task554 `failure`, semantic/Task712/P1 `success`, resume `ANY_COMPLETED`, branch/input resolution, all producer/checker/source pins, 360-minute job and 330-minute producer caps, checkpoint handling, unchecked-prefix publication, and named-success final publication are retained.  The only push trigger is the named branch plus exact v9 marker; an oracle gave manual = run, v9 marker push = run, ordinary push = skip, v8 marker = skip, and v9 marker on `master` = not triggered.  Safe YAML parsing found one job and seven run scalars; Git Bash `bash -n` passed all seven, both Python heredocs compiled, the immutable preflight authenticated all 11 files, and bounded launch construction emitted nine source plus two executable receipts.  No v9 Python fork exists. |

## Final workflow receipt

The v9 workflow is BOM-free, CR-free, LF-only, and ends in LF.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v9.yml` | 27642 | 366 | `f9d40a246446ac2fc0375bb8dba7817504c76db9210c9de6ac1bc6a4d21cb104` |

This PASS authorizes exactly one push carrying
`[fire-r07-canonical-p1-physical-connection-v9]` on
`sol/r07-explicit-lift-20260825`, using fixed P1 artifact `9931437113`.  It
establishes no connection result, grade2, A0, COMMON, cofinal lift, fake,
Ihara, `cross_checked`, or `verified` result.

VERDICT=PASS
SAFE_TO_PUSH_TRIGGER_GHA=yes
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

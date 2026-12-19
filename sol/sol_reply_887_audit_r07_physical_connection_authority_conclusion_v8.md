# Sol Task887 hostile release audit: physical-connection v8 authority conclusions

## Ruling

**FAIL.  V8 is not safe to push-trigger.**  The conclusion typing itself is
correct, but the next ordinary preflight predicate is incompatible with the
live GitHub Artifacts API schema and deterministically rejects every pinned
artifact.

I audited only A--D, used public metadata endpoints without credentials, and
did not inspect/download a production artifact, use Git/GHA/credentials, or
alter producer/checker/workflow files.

## Smallest exact blocker

At workflow lines 191 and 193, both branches of `artifact_query` require

```text
.workflow_run.head_repository.full_name == $repo
```

The live response for pinned Task554 prepare artifact `9865061266` has exactly
these `workflow_run` fields:

```text
id, repository_id, head_repository_id, head_branch, head_sha
```

It has no `head_repository` object.  The four pinned Task554 block artifacts
have the same schema.  Their `repository_id` and `head_repository_id` are both
`1312092366`; all five have run `33677346616` and head
`22c6dddb43d107c05e65f53ad898823ae8ebe276`.  Consequently the quoted jq term
evaluates to false (`null == $repo`), and `jq -e` exits nonzero.  After the
four repaired `run_query` calls, the first Task554 artifact check still stops
the job before any download or producer execution.

The minimum repair is to replace that nonexistent-name test in **both**
expiry branches by checks of the actual numeric fields,
`.workflow_run.repository_id` and `.workflow_run.head_repository_id`, against
the authenticated repository id `1312092366` (while retaining the exact
artifact id/name/bytes/digest/expiry/run/head predicates), then refreeze the
versioned workflow receipt.

## A--D results

| Gate | Result | Evidence |
|---|---|---|
| **A. Fixed-run conclusion typing** | **PASS** | Live public run metadata gives: Task554 `33677346616/1` = `completed/failure`; semantic `33819301663/1`, Task712 `33814194630/1`, and P1 `33851744070/1` = `completed/success`.  All four repository names and registered heads match the workflow constants.  V8 explicitly requires those four distinct conclusions; changing any expected conclusion makes its exact equality predicate false. |
| **B. Task554 authority** | **FAIL** | Live metadata for all five Task554 artifacts matches every registered id, name, byte size, digest, expiry, run and head; `expired=false`.  V8 correctly does not relabel the failed enclosing run as success, and the commissioned P1-v9 pattern establishes why its pinned artifacts remain usable.  Nevertheless the nonexistent nested repository-name predicate rejects those valid artifacts. |
| **C. Optional resume** | **SOURCE-LEVEL PASS, release blocked** | `ANY_COMPLETED` retains exact repository/run id/attempt/head and `status == completed` while permitting an unsuccessful conclusion; non-completed or identity-mismatched records fail, and artifact/checkpoint validation remains downstream.  The shared `artifact_query` schema defect would also reject a valid nonempty resume artifact until repaired. |
| **D. Exact non-regression** | **PASS apart from the blocker** | Exact v7/v8 byte comparison shows only v8 workflow/marker/upload labels and the commissioned conclusion-typing helper/call hunks.  Trigger/input resolution, producer/checker/source pins, timeouts, checkpoint/checker/final publication gates and both Python heredocs are otherwise unchanged; no v8 Python fork exists.  This byte non-regression preserves the inherited invalid artifact predicate rather than curing it. |

## Final workflow receipt

The v8 workflow is BOM-free, CR-free, and ends in LF.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v8.yml` | 27558 | 366 | `13a4e3f42162e3e70843448a27f48994cbe7364a19fe7e6c91a2815591d15cf3` |

No marker push is authorized.  This audit establishes no connection result,
grade2, A0, COMMON, cofinal lift, fake, Ihara, `cross_checked`, or `verified`
result.

VERDICT=FAIL
SAFE_TO_PUSH_TRIGGER_GHA=no
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

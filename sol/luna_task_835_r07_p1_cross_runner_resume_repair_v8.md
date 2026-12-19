# Luna Task 835: P1 cross-runner resume release repair v8

Author: Sol / 2026-09-04

## 1. Scope

Implement only the four finite repairs in the complete Task831 audit.  The
8,059-row mathematics in producer v8 is accepted and frozen.  Do not alter its
row recursion, orders, affine arithmetic, packing, DAG reductions, or final
semantic fields.  Do not run production/GHA or use git.

Authorized new files only:

1. `search/d972_r07_canonical_p1_dag_degree2_lift_v9.py`;
2. `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v8.yml`;
3. `sol/luna_reply_835_r07_p1_cross_runner_resume_repair_v8.md`.

Leave v8/workflow-v7 byte-identical.

## 2. Exact repairs

1. Make every workflow run scalar pass `bash -n`: fix the checkpoint-staging
   heredoc indentation and close its `if`.  The step stays `always()` and must
   stage a genuine prefix after a resource stop without blocking a successful
   candidate upload.
2. Make checkpoint pins cross-runner stable.  Exclude the runner-local
   `launch-manifest` file entry (path/stat/file SHA wrapper) from
   `raw_file_pins`; sort the remaining normalized immutable input records by a
   path-independent key.  Keep the launch's semantic content bound through
   the normalized `launch_input_identity`.  A changed runner-local wrapper
   identity/hash alone must resume; any producer or actual immutable input
   digest/content change must reject.
3. Restore a literal fixed producer gate in the workflow.  Compare the
   checkout v9 producer to declared SHA-256/bytes/LF constants and never write
   freshly measured values back as their own authority.
4. Extend bounded production-path fixtures to cursor 0, all eight global
   boundaries, a mid-new cursor, a genuine post-checkpoint orphan rollback and
   nonpromotion, every commissioned checkpoint mutation class, and equality
   of cache/instructions plus all semantic final fields between resumed and
   uninterrupted tiny runs.  Add the two-run runner-local-launch mutation:
   wrapper-only variation accepts; actual input variation rejects.

Preserve one prefix authentication scan on resume, one writer, no dense full
matrix/cache duplicate, the 128-row durable cadence, `UNKNOWN_RESOURCE` /
`UNCHECKED_PREFIX_CHECKPOINT`, 90-day upload, exact final 8,059 gate, and the
current internal/outer/job gaps.

## 3. Bounded checks and reply

Run only external-pycache compile, serial selftest, YAML parsing, extraction of
every `run:` scalar followed by `bash -n`, and bounded tiny equivalence.  Give
exact old/new diff, hashes, sizes, timings, and state whether the normalized
old/new mathematical build loops and final semantic manifest fields are
identical except version/provenance names.

End with one of:

```text
P1_CROSS_RUNNER_RESUME_V8_IMPLEMENTED_AUDIT_REQUIRED
P1_CROSS_RUNNER_RESUME_V8_BLOCKED
```

and retain all downstream claims false; `verified=false`.

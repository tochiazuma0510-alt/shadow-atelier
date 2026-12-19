# Luna Task888 — physical connection v9 actual artifact repository schema repair

You are Luna.  Repair only the second preflight defect found before a v8
marker push.  Do not change producer/checker logic, run GHA, use
Git/credentials, touch master, or broaden the launch design.

Read completely:

1. `AGENTS.md`
2. `.github/workflows/d972-r07-canonical-p1-physical-connection-v8.yml`
3. `sol/luna_reply_886_r07_physical_connection_authority_conclusion_v8.md`
4. `sol/sol_reply_887_audit_r07_physical_connection_authority_conclusion_v8.md`
   when it exists
5. `sol/sol_reply_885_root_r07_physical_connection_v7_launch.md`

Actual GitHub artifact API evidence for every fixed parent has the form

```json
"workflow_run": {
  "id": 33677346616,
  "repository_id": 1312092366,
  "head_repository_id": 1312092366,
  "head_branch": "sol/r07-explicit-lift-20260825",
  "head_sha": "22c6dddb43d107c05e65f53ad898823ae8ebe276"
}
```

There is no nested `workflow_run.head_repository.full_name`.  V8 still tests
that nonexistent field and would stop after the conclusion repair.  The
repository id for `tochiazuma0510-alt/shadow-atelier` is exactly `1312092366`.

## Authorized outputs

Create only:

- `.github/workflows/d972-r07-canonical-p1-physical-connection-v9.yml`
- `sol/luna_reply_888_r07_physical_connection_artifact_repository_v9.md`

## Exact repair

Start byte-for-byte from v8.  Version workflow/marker/upload labels to v9.
Replace only the invalid artifact repository assertion by fail-closed checks
against fixed numeric repository id `1312092366`:

```text
workflow_run.repository_id == 1312092366
workflow_run.head_repository_id == 1312092366
```

Keep the repo-scoped API endpoint, exact artifact id/name/bytes/digest/expiry,
workflow-run id/head and `expired=false` checks.  Apply the same correct schema
to both expiry branches and optional resume.  Retain v8's exact per-parent
conclusion typing and `ANY_COMPLETED` resume distinction unchanged.

## Bounded checks

- Safe exact YAML parse, all shell scalars `bash -n`, embedded Python compile/
  bounded execution, unchanged 11-file source receipts and trigger oracle.
- Feed the exact actual artifact JSON shape above through both expiry branches;
  it must pass.  A fixture with the old invented nested object but missing the
  two numeric ids must fail.  Mutate each numeric id separately, plus artifact
  run/head/id/digest, and require named rejection.
- Strip only v9 labels and the repository-schema delta and recover v8 bytes.

Report exact receipts.  No GHA is authorized by this implementation and no
connection/grade2/A0/COMMON/cofinal/fake/Ihara/cross_checked/verified result
may be declared.


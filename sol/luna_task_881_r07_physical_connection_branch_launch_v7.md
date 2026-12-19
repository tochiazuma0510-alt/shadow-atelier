# Luna Task881 — branch-native launch repair for audited physical connection v6

You are Luna.  Repair only the dispatchability defect discovered after Task876
PASS: GitHub returns HTTP 404 for `workflow_dispatch` when a newly introduced
workflow is absent from the default branch.  Do not change producer/checker
logic, run GHA, use Git/credentials, or touch master.

Read completely:

- `AGENTS.md`
- `.github/workflows/d972-r07-canonical-p1-physical-connection-v6.yml`
- `sol/luna_reply_875_r07_actual_p1_physical_connection_v6.md`
- `sol/sol_reply_876_audit_r07_actual_p1_physical_connection_v6.md`
- `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v9.yml` (the
  established branch-push marker pattern only)

## Authorized outputs

Create only:

- `.github/workflows/d972-r07-canonical-p1-physical-connection-v7.yml`
- `sol/luna_reply_881_r07_physical_connection_branch_launch_v7.md`

## Required minimal change

Start from the exact audited v6 workflow.  Create a versioned v7 workflow that:

1. retains `workflow_dispatch` unchanged;
2. also listens to pushes on exactly `sol/r07-explicit-lift-20260825`;
3. gates the sole production job by
   `github.event_name == 'workflow_dispatch'` or the exact commit marker
   `[fire-r07-canonical-p1-physical-connection-v7]`;
4. resolves all seven required P1 launch fields to the audited fixed values on a
   push event, while retaining explicit dispatch inputs on manual dispatch;
5. resolves all optional resume fields to empty on push;
6. uses those resolved fields everywhere, including action `with.name/run-id`,
   launch-manifest construction, and resume guards/downloads;
7. preserves the exact audited v5 producer and v6 checker, all source pins,
   timeouts, publication order, and fixed artifact `9931437113`.

Use unambiguous top-level/job-level resolved environment values; do not rely on
workflow-dispatch input defaults being populated during `push`.  Version only
the workflow/artifact labels where necessary; do not create v7 Python files.

## Bounded checks

- Parse exact YAML with a loader that does not turn `on` into Boolean.
- Exercise a literal expression-resolution oracle for both manual and push
  events and prove push selects the seven fixed P1 values plus empty resume.
- Extract and compile/execute every embedded Python heredoc in a bounded fixture.
- `bash -n` every exact parsed shell scalar.
- Authenticate that the producer/checker/source receipts remain byte-identical
  to Task876.
- Prove a push without the exact marker skips the job and the exact marker runs
  it in the oracle.

Report exact file receipt and commands.  This task authorizes no GHA itself and
declares no connection result, grade2, A0, COMMON, cofinal lift, fake, Ihara,
`cross_checked`, or `verified`.


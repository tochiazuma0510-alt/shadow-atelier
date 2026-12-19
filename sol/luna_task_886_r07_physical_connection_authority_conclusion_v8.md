# Luna Task886 — physical connection v8 authority-conclusion repair

You are Luna.  Repair only the producer-preflight failure of GHA run
`33871455465/1`.  Do not change producer/checker logic, run GHA, use
Git/credentials, touch master, or broaden the launch design.

Read completely:

1. `AGENTS.md`
2. `.github/workflows/d972-r07-canonical-p1-physical-connection-v7.yml`
3. `sol/luna_reply_881_r07_physical_connection_branch_launch_v7.md`
4. `sol/sol_reply_882_audit_r07_physical_connection_branch_launch_v7.md`
5. `sol/sol_reply_885_root_r07_physical_connection_v7_launch.md`
6. `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v9.yml`

The observed exact facts are:

```text
run 33871455465 failed at step 5 before all downloads/producer;
SOURCE_RUN 33677346616 is completed/failure;
CHECKER_RUN 33819301663 is completed/success;
TASK712_RUN 33814194630 is completed/success;
P1_RUN 33851744070 is completed/success.
```

Every fixed artifact id/name/size/digest/expiry/run/head query matches its
workflow constants.  P1 v9 already authenticated and consumed the same five
Task554 artifacts without assuming the enclosing run was successful.

## Authorized outputs

Create only:

- `.github/workflows/d972-r07-canonical-p1-physical-connection-v8.yml`
- `sol/luna_reply_886_r07_physical_connection_authority_conclusion_v8.md`

## Exact repair

Start byte-for-byte from v7.  Version the workflow, exact marker and upload
labels to v8.  Change the run-authority helper/calls so that each fixed parent
asserts its actual registered conclusion instead of globally requiring
`success`:

```text
Task554 source: failure
semantic checker: success
Task712 maps: success
P1: success
```

Retain exact run id/attempt/head/repository/status=`completed` checks.  For an
optional resume parent, do not invent a success requirement: its artifact can
legitimately be an unchecked prefix uploaded by an unsuccessful resource run.
Its exact id/attempt/head plus completed status and the already required exact
artifact name/id/bytes/digest/run/head are the authority; the downstream
checkpoint validator remains mandatory.  Make this distinction explicit in
the helper API rather than silently dropping checks.

Preserve every v7 trigger/input-resolution, source/artifact pin, producer,
checker, timeout, checkpoint and publication byte other than necessary v8
labels and this conclusion typing.

## Bounded checks

- Safe exact YAML parse, all shell scalars `bash -n`, embedded Python compile
  and bounded execution, and unchanged 11-file source receipts.
- A local metadata oracle using the exact observed four fixed-run records must
  pass; mutating any one conclusion must fail at the named parent.
- A completed unsuccessful resume record with an exact pinned unchecked-prefix
  artifact must pass the run-authority layer, while a non-completed resume or
  mismatched identity/artifact must fail.
- Trigger oracle: ordinary push skips, exact v8 marker runs, old v7 marker
  skips.

Report exact receipts.  This task authorizes no GHA and declares no connection
result, grade2, A0, COMMON, cofinal lift, fake, Ihara, `cross_checked`, or
`verified`.


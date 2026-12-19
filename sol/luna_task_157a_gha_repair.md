# Luna task 157a — WO-157-1 D972 dovetail GHA repair audit

Role: Luna implementation/audit support. Do not commit, push, dispatch, or alter git metadata; the parent Sol session is the sole broker.

Read first:

- `ops/inbox_codex/sol_task_157_atype_results.txt`, WO-157-1
- `.github/workflows/d972-dovetail-v2.yml`
- `.github/workflows/d972-dovetail.yml`
- the failed run evidence for run 32575013338 if available through `gh run view` (read-only)

Observed facts to preserve:

- `origin/master` is `59aa890e...` and its scheduled v2 workflow still installs `gap dmtcp` on `ubuntu-24.04`; run 32575013338 dies with apt exit 100 because `dmtcp` has no candidate.
- Current fixed point `bce25e75` already contains a pinned DMTCP 4.2.0 source-build path on ubuntu-24.04. Prior branch run 32055311874 passed DMTCP installation and the checkpoint/restart smoke test, then failed later in the campaign; do not misreport that later failure as a DMTCP failure.
- The old `.github/workflows/d972-dovetail.yml` is dead residue and WO-157-1 asks to remove it.

Task:

1. Determine the smallest safe deployable repair from `origin/master`: either pin the existing old v2 workflow to `ubuntu-22.04`, or transplant the already-audited pinned source-build contract. Account for checkpoint compatibility and predecessor-selection semantics.
2. Prepare the exact patch needed in the shared worktree only if it is safe against the current dirty tree. At minimum remove the dead `.github/workflows/d972-dovetail.yml`; do not touch unrelated workflows.
3. Perform static YAML/shell checks available locally. Do not launch a heavy run.
4. Report the recommended clean-branch base, exact files/commits needed, whether a 5-minute manual dispatch can establish repair, and any remaining blocker in `sol/luna_reply_157a_gha_repair.md`.

No authority claim: passing provisioning/smoke establishes plumbing only; A/B remains UNKNOWN.

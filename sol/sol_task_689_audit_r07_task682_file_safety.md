# Sol(max) Task689 — audit Task682 F668-5 file safety

Audit only Task682 against F668-5 and its task.  Write only
`sol/sol_reply_689_audit_r07_task682_file_safety.md`; no code/GHA/git or heavy
replay.

Check non-following root/entry symlink and Windows reparse predicates,
directory/regular-file requirements, basename containment, exact roster and
case-fold gates, before/after size/mtime/file identity checks, and absence of
unchecked reopen/alias use.  Verify all seven available live mutations use the
production file validator, and inspect the platform-skipped link/reparse cases
statically rather than demanding unavailable privilege.  Confirm the accepted
Task673/676/678/686 gates remain unchanged.  F668-6--F668-7 and actual row-
lead scan are out of scope; request no unrelated hardening.

End `PASS_FILE_SAFETY_SLICE` or `FAIL_FILE_SAFETY_SLICE`, with
`verified=false` and no v220 numerator change.

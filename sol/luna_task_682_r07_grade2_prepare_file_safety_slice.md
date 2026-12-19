# Luna Task682 — close F668-5 file-safety boundary

Continue the Task680 producer and implement only F668-5.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_682_r07_grade2_prepare_file_safety_slice.md`.  No checker,
workflow, proof, git, GHA, download, or parallel Python.

Before resolving/following input paths, use non-following metadata to reject a
prepare root or roster entry that is a symlink or Windows reparse point; require
the root be a directory and every roster member a regular file.  Preserve exact
basename containment, case-fold uniqueness and exact roster gates.  Keep
Task676's before/after size, mtime and file-identity checks and make sure no
path is reopened through an unchecked alias after authentication.  Do not add
generic security machinery beyond these charged gates.

Use the live file validator in tiny temporary fixtures for root link/reparse
and entry link/reparse where the platform permits, non-directory root,
subdirectory/other nonregular entry, unsafe basename/path escape, extra and
missing file, case-fold collision, and changed-during-authentication signal.
Report platform-impossible link/reparse cases separately rather than claiming
PASS.  Run serial py_compile/selftest and one real prepare replay.

End `READY_FOR_NEXT_F668_SLICE` or `NOT_READY`.  F668-6--F668-7 and actual
row-lead scan remain pending; candidate only, `verified=false`.

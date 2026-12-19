# Task682 reply

F668-5 is complete. Before resolution or traversal, the production path now
uses non-following metadata to require a real directory root and regular,
non-symlink, non-reparse roster members. It preserves basename containment,
case-fold uniqueness, and exact roster equality. Each blob is checked again
without following an unchecked alias immediately before authentication, while
the existing before/after size, mtime, and file-identity checks remain active.

Serial `py_compile` passed. The full bounded selftest passed, including seven
live file-safety rejections for a non-directory root, nonregular entry, unsafe
basename, extra/missing roster member, case-fold collision, and a deterministic
changed-during-authentication signal. This Windows environment did not permit
creation of root or entry symlinks/reparse points; those two cases and a
distinct non-symlink reparse fixture are reported as platform-skipped rather
than PASS. The production reparse/symlink predicates remain active.

The Task686 strict-forward/self-cycle fixture and all Task673/676/678/680
fixtures passed unchanged. One real prepare replay passed with terminal
`TASK554_PREPARE_PRODUCER_INGEST_READY` and 188,958,668 authenticated bytes.

F668-6 through F668-7 and the actual row-lead scan remain pending. Candidate
only, `verified=false`. No checker, workflow, proof, git, GHA, download, or
parallel Python was used.

READY_FOR_NEXT_F668_SLICE

# Sol(max) Task689 — Task682 F668-5 file-safety audit

## Verdict

Task682 closes the bounded F668-5 file-safety boundary.  The seven available
mutations all call helpers used by the production ingest, and the unavailable
Windows link/reparse cases are honestly reported as skipped while their live
predicates close statically.

`verified=false`.  The v220 numerator is unchanged: first rung `1/6`, A0
actual `0/1`.  No code, GHA, git state, production/heavy replay, or unrelated
F668 gate was changed or run.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | `25646` | `301` | `9f3670cd3b622dfb44904b0ecf50119a32807615d128097b3bc072dd375b09d7` |
| `sol/luna_task_682_r07_grade2_prepare_file_safety_slice.md` | `1431` | `24` | `1998e20f86a619149262e1862396ddf00973908c78ffdc56765e437fedb22d0c` |
| `sol/luna_reply_682_r07_grade2_prepare_file_safety_slice.md` | `1441` | `26` | `14e884c02be18b2d0d69396af8df8a4e022ab7fb953f3e623d22eb24c0d7cac5` |
| `sol/luna_task_686_r07_grade2_prepare_forward_fixture_repair.md` | `789` | `15` | `86724daa26a82d245f9a3bfd72d745cfab21e52317de4e35396f0d3d339c273c` |
| `sol/luna_reply_686_r07_grade2_prepare_forward_fixture_repair.md` | `816` | `18` | `3d5c664049ff84df870cffae58b17ae02f29841522cb155677f73e81e1f7eeb8` |

All inspected files have a final LF.

## Production path

1. `ingest_prepare` calls `scan_safe_root` at line 268 before reading any
   member.  `scan_safe_root` uses `path.lstat()` at line 106, before
   `path.resolve()` at line 108.  It rejects a root whose non-following mode is
   a symlink, whose Windows file attributes contain reparse bit `0x400`, or
   whose mode is not a directory.
2. It iterates only after that root gate.  Every immediate member enters
   `validate_regular_member`, which also uses `lstat()` and rejects symlinks,
   Windows reparse points, and every non-regular type.  Thus a subdirectory,
   device, socket, or other nonregular roster member cannot be smoothed into a
   filename roster.
3. `validate_name_set` applies case-fold uniqueness to the complete scanned
   roster.  After the canonical HEAD/body and receipts are parsed,
   `require_exact_roster` at line 281 first requires every expected entry to
   be a basename and then requires set equality *and* equal cardinality.
   Receipt filenames also pass the stricter content-addressed basename/regex
   gate in `validate_blob_receipt`; a path escape cannot become a joined path.
4. Each of the thirteen typed blobs is checked again by
   `validate_regular_member` at line 88 immediately before the before-stat and
   sole streaming open.  The stream checks exact byte count, canonical packed
   bytes and SHA-256.  The after-stat is compared with the before-stat on
   `(st_size, st_mtime_ns, st_ino)` by `validate_stable_identity`.  A missing,
   replaced, resized or modified path fails closed.
5. Authenticated blob content is consumed in that one streaming open and is
   not reopened later through another name.  The HEAD and body have fixed
   basenames, were included in the already non-following member scan, and are
   read from the checked resolved root.  No unchecked alias is introduced
   after authentication.

The predicates are correctly cross-platform for this contract:
`stat.S_ISLNK(lstat.st_mode)` handles ordinary POSIX/Windows symbolic links,
while `getattr(info, "st_file_attributes", 0) & 0x400` rejects any Windows
reparse-point entry, including a junction or other non-symlink reparse form.
The default zero on non-Windows systems does not weaken their symlink gate.

## Live and platform-skipped mutations

`selftest` calls `file_safety_fixture`, and each of its seven available bad
objects enters the same factored helper used by production:

| mutation | production helper | result |
|---|---|---|
| regular file supplied as root | `scan_safe_root` | rejected |
| directory supplied as roster entry | `scan_safe_root` -> `validate_regular_member` | rejected |
| `../a` expected basename | `require_exact_roster` | rejected |
| extra roster member | `require_exact_roster` | rejected |
| missing roster member | `require_exact_roster` | rejected |
| `Case` / `case` collision | `validate_name_set` | rejected |
| changed size/mtime/identity signal | `validate_stable_identity` | rejected |

The bounded run reports exactly `file_safety_mutations=7`.

The current Windows environment raised `OSError` before it could create the
root and entry symlinks, so the fixture records
`root_link_or_reparse` and `entry_link_or_reparse` as skipped.  If either
creation succeeds, the code immediately calls `scan_safe_root`; acceptance
would raise `fixture_file_safety`, so the fixture cannot falsely count a
created link as a pass.  A distinct non-symlink Windows reparse object could
not be created without platform support and is separately reported as
`distinct_non_symlink_reparse_fixture`, not PASS.  Static inspection closes
that case because both root and member gates test the reparse attribute
independently of `S_ISLNK`.

These skips comply with Task682; no unavailable privilege or generic security
framework is required.

## Regression and bounded evidence

External-cache serial `py_compile` passed, and the full bounded selftest exited
zero with:

```text
input_binding_mutations = 6
blob_mutations          = 11
roster_mutations        = 11
expression_dag_mutations= 20
file_safety_mutations   = 7
```

Static call-path review confirms the accepted Task673 input binding, Task676
typed receipt/blob authentication, Task678 character/origin/packet roster, and
Task686 distinct future/self-cycle expression fixtures remain present and on
the same production validators.  In particular, the two Task686 mutations are
still `row 1 > pivot 0` and `row 1 == pivot 1`.

F668-6 through F668-7, actual packed-row/lead comparison, the independent
checker, and heavy semantic replay are out of scope and receive no verdict.
No additional hardening is requested.

PASS_FILE_SAFETY_SLICE

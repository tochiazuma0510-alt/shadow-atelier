# Luna task 157dh — B34 positive-first checked-write repair

Date: 2026-08-18

## Purpose

The newly completed 157de positive-first lane copied the optional IO-package
`IO_rename` design. GHA canary `32132850360` proved that package unavailable on
the actual setup-gap 4.16.0 runner before any mathematics ran. Apply the same
core-only checked closed-write policy required by 157dg, before the 157de lane
is committed or dispatched.

## Authorized files only

1. `search/d972_b34_q3_positive_first_v1.g`
2. `search/check_d972_b34_q3_positive_first_v1.py`
3. `search/d972_b34_q3_positive_first_driver_v1.g`
4. `sol/luna_reply_157de_b34_q3_positive_first.md`
5. `sol/luna_reply_157dh_b34_q3_checked_write_repair.md`

Do not edit 157da/157dg, workflows, or frozen mathematical inputs. No local
GAP/Python beyond the already-consumed 157de checker selftest, no Git/GHA.

## Required change

- Remove `LoadPackage("io")`, `IO_rename`, temp rename, and all atomicity claims.
- Use only GAP core: canonical JSON+newline once, `OutputTextFile(final,false)`,
  formatting off, exact write, close, `StringFile(final)`, byte equality or
  fail closed.
- Preserve the real two-write replacement smoke and cleanup, using exactly:

```text
D972_B34_Q3_CHECKED_IO_SELFTEST_PASS backend=OutputTextFile replace=true readback=true
```

- The thin driver creates the output directory and requires marker binding and
  count=1. A partial/error run cannot invoke the Python full checker or emit the
  driver success marker; state that contract.
- Keep all PB4/PB3 mathematics, complete 162 universe, gate ordering, terminal
  meanings, caches, and performance limits unchanged. The Python checker
  content should remain unchanged unless only an embedded producer SHA field
  genuinely requires repinning; explain any checker hash change exactly.
- Update driver hashes/reply and write the new 157dh reply with final SHA/bytes.

Static gates: no IO package/rename/shell file op; write-close-readback exact;
two replacement writes; exact-one marker; frozen math diff; `git diff --check`.

Terminal token:

```text
B34_Q3_CHECKED_WRITE_REPAIR_READY_FOR_GHA
```

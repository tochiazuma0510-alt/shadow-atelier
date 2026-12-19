# Sol(max) Task698 — exact Task696 repair re-audit

Read Task693's full failure reply and Task696's full task/reply.  Audit only
whether the current producer closes F693-1 and F693-2 without regressing the
already accepted prepare gates.

Required checks:

1. `packed_first_nonzero(bytes([1,81]),8)` reaches the live all-byte gate and
   rejects.
2. Every byte used by the real old-row scan is counted, range-checked and
   hashed in that same pass; count/SHA are compared with the exact typed
   receipt at EOF, with before/after identity retained.
3. Production and fixtures share the exact lead summarizer, and duplicate and
   coefficient-two cases exercise its collision/digest/nonnormal/echelonicity
   outputs.
4. The actual 2,014-row values and four Task692/693 digests remain unchanged.

Do not request unrelated hardening, add fixtures, edit code, or rerun more than
bounded checks.  Reply only to
`sol/sol_reply_698_reaudit_r07_task696_old_row_binding.md` with
`PASS_OLD_ROW_BINDING_REPAIR` or a precise remaining blocker, exact hashes,
and `verified=false`.

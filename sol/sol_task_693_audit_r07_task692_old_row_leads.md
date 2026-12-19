# Sol(max) Task693 — audit Task692 actual old-row lead scan

Audit Task692's delta and real receipt against v480 and its task.  Write only
`sol/sol_reply_693_audit_r07_task692_old_row_leads.md`; no code/GHA/git or
repeat 200 MB replay.

Using bounded fixtures/static review and read-only sampling if useful, check:

- packed trit decoding and row offsets for 6,056 lower and 72,576 degree-one
  companion widths;
- local declared-lead/nonzero/normalization comparison for all counted rows;
- exact v480 global order and correct competition among owning degree zero,
  all degree-one coordinates and final auxiliaries;
- distinct/normalization census and deterministic canonical digests;
- that `global_echelonicity=true` is an actual-data result rather than assumed
  or used to reject the raw source;
- all live edge fixtures and bounded memory behavior; prior Task690 gates must
  remain intact.

End `PASS_OLD_ROW_LEAD_SCAN` or `FAIL_OLD_ROW_LEAD_SCAN`, with
`verified=false` and no v220 numerator change.  Four new blocks and independent
checker remain out of scope.

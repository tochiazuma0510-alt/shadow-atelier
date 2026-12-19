# Luna Task696 — old-row scan binding repair only

## Frozen audit input

Read `sol/sol_reply_693_audit_r07_task692_old_row_leads.md` completely.  Its
actual independent census agrees with Task692, but it gives exactly two
charged implementation blockers, F693-1 and F693-2.

## Required repair

Modify only `search/d972_r07_grade2_specific_owner_prejoin_v1.py` as follows.

1. In `packed_first_nonzero`, validate the canonical range of **all** bytes in
   the supplied packed row before returning a first nonzero trit.  The live
   counterexample `packed_first_nonzero(bytes([1,81]),8)` must reject.
2. Bind the bytes reopened by `scan_old_rows` to each typed blob receipt.
   During the same sequential row reads used for lead extraction, update an
   exact byte count and SHA-256 for each lower and companion file, inspect all
   bytes, and at EOF compare count/hash with that receipt.  Retain the current
   before/after stable-identity checks.  Do not add a third pass, retain a
   matrix, or change the already accepted prepare authentication.
3. Factor the small production lead summarizer (`by_lead`, collisions,
   normalization examples, four digests and echelonicity) into one helper.
   Production and fixtures must call the same helper.  Drive an actual
   duplicate through it and require count one, its exact collision rows/digest
   and false echelonicity; drive the coefficient-two case through it and
   require a nonnormalization example and false echelonicity.
4. Preserve every Task690 accepted gate and counter.  Add no generic file
   hardening, no block ingest, no checker, no workflow and no unrelated tests.
5. Run serial `py_compile`, full bounded selftest, and the real prepare replay
   once.  The real 2,014-row census and its four digests must remain exactly
   those in Task692/693.

Report exact delta, real replay time/RSS, bytes/LF/SHA-256, and mutation
results in `sol/luna_reply_696_r07_prepare_old_row_scan_binding_repair.md`.
Candidate only; do not dispatch, commit or push.

## Mutation boundary

- `search/d972_r07_grade2_specific_owner_prejoin_v1.py`
- `sol/luna_reply_696_r07_prepare_old_row_scan_binding_repair.md`

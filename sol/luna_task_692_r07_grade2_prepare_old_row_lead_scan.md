# Luna Task692 — exact old-row local/global lead scan

Continue the Task690 producer.  Implement the remaining old-row scan for the
2,014 prepare rows, without assuming the answer.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_692_r07_grade2_prepare_old_row_lead_scan.md`.  No checker,
workflow, proof, git, GHA, download, or parallel Python.

For each authenticated old row `(a,p)`, stream its 6,056-trit lower slice and
72,576-trit degree-one companion.  Without retaining a family-wide dense
matrix:

1. decode/locate the lower row's actual first nonzero trit; require it equals
   the declared local DAG lead, has coefficient one, and the row is nonzero;
2. compute the actual first nonzero coordinate and coefficient of the logical
   96,776-coordinate row in v480 order: four 6,048 degree-zero blocks, four
   18,144 degree-one blocks, then eight auxiliaries;
3. report exact counts/digests of global leads, coefficient-one leads,
   duplicates, and the first bounded examples of any collision or
   nonnormalization.  Do **not** reject the accepted Task554 artifact merely
   because the assembled logical rows are not a global echelon; return that as
   a typed diagnostic which may correct Task647/v480's implementation
   requirement.

Use packed-row primitives that reject byte 81 and handle the two final
auxiliary bytes exactly.  Add tiny live cases for degree-zero lead, degree-one
lead preceding auxiliary, auxiliary-only lead, coefficient two, zero row,
wrong declared local lead, and duplicate global leads.  The real replay must
stay serial and report time/peak RSS.

Output terminal `TASK554_PREPARE_OLD_ROWS_SCANNED` with all counters whether
the global-echelonicity boolean is true or false, provided raw validation
passes.  Do not call the full prepare/P1 structurally ready: four new blocks
and an independent checker remain.  End reply `READY_FOR_SOL_OLD_ROW_AUDIT`
or `NOT_READY`; candidate only, `verified=false`.

# Luna Task680 — close F668-4 expression and DAG semantics

Continue the Task678 producer and implement only F668-4.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_680_r07_grade2_prepare_expression_dag_slice.md`.  No checker,
workflow, proof, git, GHA, download, or parallel Python.

Translate—not import—grade1-v4 `_validate_expression` and the complete old
record/DAG structural gates.  Use `_plain_int` without coercion.  Require per
old block:

- exact record shape needed here, rank, 44 seed expression lists, `rank`
  actor-transition rows each containing four expression lists;
- every coefficient pair is an exact two-element list of plain integers,
  `0<=row<rank`, coefficient in `{1,2}`;
- exactly `rank` DAG nodes; node pivot equals list position, lead is a plain
  integer in `[0,6056)`, scale is a plain integer in `{1,2}`, reductions use
  the same pair schema with `row<pivot`, and leads are distinct within the
  block.

Preserve Task673/676/678.  Emit distinct counters: 2,014 outer actor-
transition rows, 8,056 individual actor-expression lists, 176 seed-expression
lists, 2,014 DAG nodes, and exact coefficient-pair totals for seed/actor/DAG.

Add live mutations through the production validators for malformed pair,
boolean/negative/out-of-range index, boolean/bad coefficient, missing/extra
DAG node, wrong/bool pivot, wrong/bool/out-of-range/duplicate lead,
boolean/bad scale, and forward/cyclic DAG reduction.  Run serial
py_compile/selftest and one real prepare replay.

End `READY_FOR_NEXT_F668_SLICE` or `NOT_READY`.  F668-5--F668-7 and actual
row-lead scan remain pending; candidate only, `verified=false`.

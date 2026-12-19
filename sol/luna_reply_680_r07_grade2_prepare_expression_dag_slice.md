# Task680 reply

F668-4 is complete. The producer now uses one exact expression validator with
plain, non-boolean integer row/coefficient checks, and one complete old-record
validator for ranks, 44 seeds, four actor expressions per rank row, exact DAG
cardinality/pivots, distinct bounded leads, scales, and backward-only DAG
reductions. Real ingest and fixtures share these production validators.

Serial `py_compile` passed. The selftest passed with 20 live expression/DAG
mutations, including malformed pairs, boolean/negative/out-of-range rows,
boolean/bad coefficients, missing/extra nodes, pivot/lead/scale failures,
duplicate leads, and forward/cyclic reductions. All prior-slice fixtures also
passed.

The real prepare replay passed and emitted 2,014 actor rows, 8,056 actor
expression lists, 176 seed lists, and 2,014 DAG nodes. Exact coefficient-pair
totals were: seed 547, actor 1,538,745, DAG 299,414. Its terminal remained
`TASK554_PREPARE_PRODUCER_INGEST_READY`.

F668-5 through F668-7 and the actual row-lead scan remain pending. This is a
candidate only; `verified=false`. No checker, workflow, proof, git, GHA,
download, or parallel Python was used.

READY_FOR_NEXT_F668_SLICE

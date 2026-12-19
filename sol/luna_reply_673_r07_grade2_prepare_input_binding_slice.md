# Task673 reply

F668-1 input binding slice is complete. The producer contains the literal 18
`INPUT_PINS`, reconstructs `{bytes,sha256}` from repository bytes, requires
exact manifest equality and canonical digest, exact `fixed_dimensions()`, and
`paired_lower_presentation_complete=true`. The former body-directed path loop
is removed.

Serial `py_compile` and selftest passed; six live-helper mutations rejected
missing, swapped and extra pins, wrong dimensions, wrong manifest SHA, and a
false presentation-complete flag. Real prepare replay passed with terminal
`TASK554_PREPARE_PRODUCER_INGEST_READY`, 188,958,668 authenticated blob bytes,
2014 DAG rows, 8232 origins, 176 seed and 8056 actor expressions.

F668-2 through F668-7 remain pending and the Task666 terminal is not promoted.
No checker, workflow, GHA, git, download, or parallel Python was used. Exact
file hash is supplied out of band.

READY_FOR_NEXT_F668_SLICE

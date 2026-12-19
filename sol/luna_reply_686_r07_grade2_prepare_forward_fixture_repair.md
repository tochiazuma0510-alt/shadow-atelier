# Task686 reply

Task681's sole fixture gap is repaired. The node-zero mutation now uses row 1,
so it is a strictly future reference (`row > pivot`); the node-one mutation
remains row 1 and therefore a self/cyclic reference (`row == pivot`). The
already passing production validator and Task673/676/678/680 semantics were
not changed.

Serial `py_compile` passed. The full bounded selftest passed with
`expression_dag_mutations=20`, together with input 6, blob 11, and roster 11.
One real prepare replay passed with terminal
`TASK554_PREPARE_PRODUCER_INGEST_READY`; its exact expression counters remain
seed pairs 547, actor pairs 1,538,745, and DAG pairs 299,414.

Candidate only, `verified=false`. No workflow, checker, proof, git, GHA,
download, or parallel Python was used.

READY_FOR_SOL_EXPRESSION_DAG_REAUDIT

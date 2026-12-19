# Luna Task686 — repair the sole Task681 fixture gap

Read `sol/sol_reply_681_audit_r07_task680_expression_dag.md`.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_686_r07_grade2_prepare_forward_fixture_repair.md`.

Make the exact minimal fixture repair: one DAG mutation must be a strictly
future reference (`row > pivot`) and the other must remain a self/cyclic
reference (`row == pivot`).  Do not change the already passing production
validator or any other Task673/676/678/680 semantics.  Run serial py_compile,
the full bounded selftest, and one real local prepare replay.  No workflow,
checker, proof, git, GHA, download, or parallel Python.

End `READY_FOR_SOL_EXPRESSION_DAG_REAUDIT` or `NOT_READY`; candidate only,
`verified=false`.

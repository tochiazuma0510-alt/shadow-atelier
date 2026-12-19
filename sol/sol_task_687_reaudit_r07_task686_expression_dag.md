# Sol(max) Task687 — final F668-4 re-audit

Re-audit only Task681's sole fixture blocker after Task686.  Write only
`sol/sol_reply_687_reaudit_r07_task686_expression_dag.md`; no code/GHA/git or
heavy replay.

Confirm one live mutation is strictly future (`row>pivot`), another is self/
cyclic (`row==pivot`), both traverse the same production DAG validator, and
the Task680 production semantics/counters plus prior Task673/676/678 gates are
unchanged.  Request no unrelated work.

End `PASS_EXPRESSION_DAG_SLICE` or `FAIL_EXPRESSION_DAG_SLICE`, with
`verified=false` and no v220 numerator change.

# Sol(max) Task681 — audit Task680 F668-4 expressions/DAG

Audit only Task680 against F668-4 and its task.  Write only
`sol/sol_reply_681_audit_r07_task680_expression_dag.md`; no code/GHA/git or
heavy replay.

Check plain-integer exact pair validation and bounds for all seed/actor/DAG
streams; exact per-block outer cardinalities; pivot/lead/scale/prior-only and
distinct-lead gates; correctness of reported 2,014/8,056/176/2,014 counters
and coefficient-pair totals; and that all 20 mutations traverse production
validators.  Confirm Task673/676/678 regressions.  Treat F668-5--F668-7 and
actual row-lead scan as out of scope; request no unrelated hardening.

End `PASS_EXPRESSION_DAG_SLICE` or `FAIL_EXPRESSION_DAG_SLICE`, with
`verified=false` and no v220 numerator change.

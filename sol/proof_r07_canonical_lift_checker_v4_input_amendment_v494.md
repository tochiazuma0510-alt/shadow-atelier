# R07 canonical lift checker-v4 input amendment v494

Author: Sol / 2026-09-04

Actual P1 run `33814881435/1` supersedes one dependency pin in v491 and Luna
Task746.  Producer-v5 prepare, all four blocks and the six-receipt join
succeeded.  Independent checker-v3 stopped before arithmetic because its
sealed-head schema omitted the literal `.state` component.  V493 isolates the
finite cause; checker-v4 repairs it with source SHA-256

```text
cc9a27e8ab447ecd6e4fbebbd1240195e442d6c5eb14241a5f9d7c669154ee19.
```

Checker-v4 preserves the checker result schema, terminal, marker, complete
arithmetic, producer-v5 pin and six positional producer-receipt digests.  It
changes only the sealed-head binding and its bounded fixture.  Therefore the
canonical lift producer must authenticate checker-v4 and its eventual actual
result, not checker-v3.  All other v491 recurrences, actor order, cache size,
memory normal form and claim boundaries are unchanged.

Until checker-v4 completes the real five-parent replay, the input is pending:

```text
P1_PRODUCER_SIX_PHASES=ACTUAL_SUCCESS
P1_CHECKER_V4=ACTUAL_NOT_RUN
CANONICAL_LIFT_INPUT=PENDING
ACTUAL_8059_ROW_LIFT=NOT_RUN
verified=false
```


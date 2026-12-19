# Sol(max) Task668 — adversarial audit of Task666 prepare ingest

You are Sol(max).  Audit the new producer-only Task666 candidate against
`sol/luna_task_666_r07_grade2_prepare_producer_ingest.md` and the exact
Task554 v3 wire format.  Write only
`sol/sol_reply_668_audit_r07_task666_prepare_producer.md`; no code edit, git,
GHA, heavy replay, or delegation.

Read the complete candidate
`search/d972_r07_grade2_specific_owner_prejoin_v1.py`, Task666 reply, the
named canonical functions in
`search/d972_r07_a0_first_rung_grade1_v4.py`, and Task647 section 1.2.

Audit especially:

1. whether exact body-hash binding is being used as a legitimate immutable
   source pin while every load-bearing semantic invariant is still explicitly
   replayed rather than merely assumed;
2. exact receipt key shapes/encoding/expected rows and widths for residual,
   old lower/lift and packets; dimensions and common input-pin set;
3. character/index order, origin identities/ranges, packet origin bindings;
4. every seed, actor and DAG expression shape, plain integer/coefficient/index
   bounds, DAG lead range/distinctness and node cardinality;
5. file safety, canonical packed-byte scan, EOF/size/hash, and claimed memory;
6. whether the required live mutation fixtures actually traverse the new
   production validator;
7. whether the printed counters mean what their labels say, in particular
   8,056 actor expressions versus 8,056 actor transitions and 8,232 origins.

You may run bounded serial static/selftests but not the 200 MB replay.  List
every concrete blocker with a minimal repair; do not request generic cleanup
or unrelated hardening.  End exactly one of:

```text
PASS_PRODUCER_PREPARE / SAFE_FOR_INDEPENDENT_CHECKER=yes
FAIL_PRODUCER_PREPARE / SAFE_FOR_INDEPENDENT_CHECKER=no
```

Candidate only; `verified=false`; no v220 numerator change.

# Task 822 — Luna narrow implementation: targeted grade-two v6 contextual node binding

Read this instruction and the two audit/implementation replies in full before
editing:

- `sol/luna_reply_814_r07_targeted_grade2_streaming_join_v5.md`
- `sol/sol_reply_818_audit_r07_targeted_grade2_streaming_join_v5.md`
- `search/d972_r07_targeted_grade2_owner_generated_join_v5.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py`

Role: Luna implementation/finite-test support.  This is a narrow successor to
Task814.  Do not run production, use GHA, use git, open a mathematical
terminal, or implement the physical-column generator.  Preserve the one-pass
and fixed-offset architecture.

You may create or modify only:

- `search/d972_r07_targeted_grade2_owner_generated_join_v6.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py`
- `sol/luna_reply_822_r07_targeted_grade2_streaming_join_v6.md`

Implement exactly the finite repairs accepted by Task818:

1. In the producer/checker connection-source path require the contextual
   equality

   `lift2.basis.node == lift2.node == connection.offer`

   before the attached basis is accepted.  Keep all existing independent
   basis validation and DAG/owner checks.
2. For every orbit/reference record require

   `ref.basis.node == ref.node`

   before validating the basis against the independent P1/Task554 metadata.
3. Add decisive bounded mutations in both executables which construct at
   least two independently valid node receipts, attach the valid node-1 basis
   to a node-0 connection/reference, and show rejection at the new contextual
   equality gate.  A same-node corrupted basis is not sufficient.  Keep all
   existing v5 fixtures.
4. In the reply, report demand-row counts separately from full durable-file
   authentication/materialization passes.  Do not redesign authentication or
   retain new bulk data; Task818 classified those costs as bounded linear
   constant factors, not blockers.

Hard safety boundary:

- retain `NOT_READY:implementation.physical_lift.occurrence_aggregation` as
  the first honest production boundary;
- retain unconditional
  `NOT_READY:implementation.physical_column_generator` in both mathematical
  terminal paths;
- do not make MEMBER/NONMEMBER, COMMON, lift, fake, or Ihara reachable;
- do not add raw live-owner injection or shared producer helpers to the
  checker.

Run only bounded local checks:

```powershell
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v6.py search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v6.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py --selftest
```

Remove any generated `__pycache__`/`.pyc` in the two allowed script locations
and report exact bytes, LF/CR/BOM and SHA-256 for the v6 files.  End the reply
with explicit `verified=false` and a readiness statement limited to hostile
audit of these contextual gates.

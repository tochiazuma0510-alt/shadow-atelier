# Luna Task806 — targeted grade-two owner join v4: one-pass P1 ingestion

Role: implementation/finite-fixture repair only.  Process every numbered
section below, first to last.  Do not run GHA, commit, push, edit a workflow,
or perform the 8,059-row production calculation.  Change only the two new v4
executables named below and write the designated reply.

The mathematical source type and the first honest boundary from Task799 are
unchanged.  This task removes the concrete quadratic/cubic rescans found by
the Task803 hostile audit and closes its asserted-only NONMEMBER hole.  Do
not build a generalized storage framework or add unrelated selftests.

## 1. Read the exact parents

Read in full:

- `sol/luna_task_799_r07_targeted_grade2_owner_generated_join_v3.md`
- `sol/luna_reply_799_r07_targeted_grade2_owner_generated_join_v3.md`
- `sol/sol_task_803_audit_r07_targeted_grade2_owner_join_v3.txt`
- `sol/sol_reply_803_audit_r07_targeted_grade2_owner_join_v3.md`
- `search/d972_r07_targeted_grade2_owner_generated_join_v3.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py`
- `sol/proof_r07_canonical_p1_dag_degree2_lift_v483.md`
- `sol/proof_r07_targeted_grade2_direct_relative_literal_compiler_v518.md`

If the Task803 reply is not present yet, stop with `NOT_READY:task803_reply`;
do not guess its final repair list.

## 2. Produce only versioned v4 files

Create:

- `search/d972_r07_targeted_grade2_owner_generated_join_v4.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py`
- `sol/luna_reply_806_r07_targeted_grade2_streaming_join_v4.md`

Do not modify v3 or any other worktree file.

## 3. Producer: one authenticated forward cursor

Replace `Presentation1._instruction(node)`'s reopen-and-scan behavior by one
owned forward cursor over `instructions.jsonl` and one owned cache handle.
`lift2(node)` is already chronological; require `node == cursor + 1`, read
exactly one instruction line and exactly its fixed-offset 36,288-byte P1
degree-two cache row, and advance the rolling predecessor/ancestry state
once.  EOF and final rolling digest remain authenticated.

Parse each instruction record at most once.  Retain only compact instruction
metadata needed by later direct-parent references; do not retain the
292,444,992-byte cache and do not decode/store all 8,059 degree-two rows.
`basis`, `basis_descriptor`, and the lift bridge must consume the already
read record/current row rather than calling an instruction reader again.

Do not recursively flatten a node's entire transitive literal DAG.  The
authenticated P1 instruction stream is the global topological DAG: emit one
compact node/root descriptor with its ordered prior-node references, origin,
reductions, scale, row receipt and ancestry.  A consumer can traverse the
global table only for finally selected roots.  No per-node copying of all
ancestors is permitted.

## 4. Checker: one independent scan plus direct offsets

Independently validate the P1 instruction stream in one forward pass and
retain compact per-node metadata/receipts.  For a requested degree-two row,
seek directly to `node * 36_288`; never rescan instruction or cache prefixes.
Each distinct Task554 precision-one descriptor/digest must be reconstructed
at most once (or consumed in the same chronological pass), without retaining
the full decoded 8,059-row family.  Keep producer imports/helper sharing
absent.

Validate the compact global-DAG root schema against the independently parsed
instruction record and its ordered direct parents.  Compare origin,
reductions, scale, row receipt, predecessor and ancestry to that exact record;
check topological order and direct-parent closure once per node.  Require a
connection `offer` to equal its `lift2.node`.  For every orbit, require its
`word_path` to encode exactly the same registered left-to-right actor word.
Do not demand a flattened transitive ancestor list.

The production accounting in both executables must make the contract
auditable: report instruction lines read, cache rows read, direct cache seeks,
distinct Task554 reconstructions, and DAG nodes parsed/emitted.  On a complete
8,059-node chronological pass, producer instruction/cache reads must each be
exactly 8,059.  Checker instruction parsing must be exactly 8,059; any later
cache access is a direct fixed-offset row access and is counted.  There must
be no hidden `sum(1..8059)` quantity or repeated recursive DAG expansion.

## 5. NONMEMBER may not be asserted

Task803 found that v3 can accept an asserted-only NONMEMBER because full
connection/orbit data are optional.  Make all preregistered universe receipts
mandatory.  A NONMEMBER terminal must bind and independently replay:

1. complete connection EOF and its exact generated-column digest;
2. all four complete orbit EOF/pairing receipts;
3. the actual dual vector in a typed, length-checked encoding;
4. its zero pairing with every generated connection/orbit/physical column;
5. its nonzero pairing with the exact fresh rho2; and
6. the complete separator transcript/rolling digest.

If the present v4 boundary does not yet possess that full physical universe,
reject/stop before NONMEMBER; do not add a permissive placeholder.  Add one
small positive complete fixture and mutations omitting each mandatory family
or changing one pairing.  No production-sized selftest.

The analogous MEMBER gate is also mandatory.  Do not compare rho2 with a
producer-supplied `physical_replay`.  A MEMBER terminal is permitted only
after the independent checker regenerates the ordered selected expression
from the authenticated connection/orbit/physical columns, replays its
coefficients in every typed coordinate, and obtains the exact rho2.  Until
the physical column generator exists, stop before MEMBER.  A list-shaped
`selected_expression` or copied rho2 is not evidence.

Remove the public/production `connection_descriptor(..., lift=...)` bypass.
The connection path must call the owned authenticated `lift2(node)` bridge;
no caller-supplied lift descriptor may reach a terminal even when `ell,g` are
also supplied.

## 6. Preserve Task799's type repair and boundary

Keep the 145,152-trit / 36,288-byte source degree-two P1 row distinct from
the 96,776-trit Task554 precision-one truncation.  Preserve all offset,
length, row-receipt, predecessor, ancestry and `p1_sha256` bindings, actor
order, sequential-node rule, source/physical distinction and exact first
unimplemented boundary

`NOT_READY:implementation.physical_lift.occurrence_aggregation`.

Do not reintroduce the inverse physical-row source join, dense whole-cache
materialization, a new search, or a production selftest.

Replace the falsely labelled row-swap fixture: create two distinct individually
valid rows with two canonical chained instruction records, then exchange only
their cache positions while keeping authenticated records fixed.  Check that
this genuine swap rejects at the row-binding gate.  Also give the producer a
separate wrong-degree-two-width rejection so its fixture coverage matches the
checker.

## 7. Bounded checks and reply

Run only:

```text
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v4.py search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v4.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py --selftest
```

In the reply report the exact old/new asymptotics, targeted mutation results,
boundary reached, file bytes/LF/CR/BOM/SHA-256, and the terminal
`READY_FOR_HOSTILE_REAUDIT` or a precise `NOT_READY:<reason>`.
State explicitly that fresh rho2, grade-two MEMBER/NONMEMBER, A0, COMMON,
compatible lift, fake and Ihara are not claimed; `verified=false`.

# Luna Task 860 — narrow repair of the live grade-two scalar owner

## Objective and boundary

You are Luna.  Read completely Task857's audit, v533/v534, the v12
producer/checker and the accepted Task712 envelope.  Repair exactly F857-1
through F857-7 without implementing the physical materializer/current-S
pivot owner, redesigning the whole v8 CEGAR engine, adding generic audit
machinery, using git/GHA/credentials, or downloading production artifacts.

Create only:

1. `search/d972_r07_targeted_grade2_owner_generated_join_v13.py`;
2. `search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py`;
3. `sol/luna_reply_860_r07_grade2_scalar_live_owner_v5.md`.

This task produces an honest accepted-raw-dual scalar primitive.  It does not
claim a grade-two decision before the two existing physical providers arrive.

## Required repairs

1. **Seed path actually runs and is independent.**  Remove the undefined
   `ROOT`.  Do not dynamically import the same executable seed helper on both
   sides.  Authenticate the immutable word data and implement the 44 direct
   seed evaluations independently in producer and checker (shared immutable
   input data is allowed; executable helper sharing is not).  A bounded direct
   smoke must reach both live seed functions.

2. **Consume a real separator parent, not bare lambda metadata.**  Replace the
   bare `lambda`, `separator_generation`, and unused `current_S_head` launch
   claims by one exact sealed `separator_parent`.  Its file-backed packed
   current-S roster/manifest must bind generation, row count/width/order,
   rolling S head and lambda receipt.  Both sides independently stream the
   declared S rows and check every `lambda(S_i)=0`, reconstruct rho2 from the
   already authenticated base launch and check `lambda(rho2)=1`, and bind the
   same generation/head into every child receipt.  Use exact key sets and
   reject a resealed S-row/head/generation/lambda/rho2 mutation.  A small
   nonempty-S fixture may exercise this reader boundary; do not change the
   production P1 universe or call it a production result.

3. **Consume an accepted topological RawDual/DualPivot parent.**  Do not take a
   naked actor word and fabricate `word_node={actors:[...]}`.  The launch must
   name a sealed raw-dual chain plus its separate accepted `DualPivot` record.
   Reopen/recompute the root `B_a^*lambda`, then every nonreversed actor-adjoint
   edge.  Each edge must bind parent RawDual SHA, appended actor, exact accepted
   Task712 table identity, intermediate packed-q digest/location, and
   predecessor.  Require that the final RawDual named by DualPivot is the raw
   object scanned; never scan the normalized pivot.  Producer and checker must
   independently reject wrong parent, edge order/direction, table identity,
   q digest/location, normalized-child substitution, and pivot/raw join.

4. **Close the scalar receipt joins.**  A ScalarEOF must compare
   `raw_dual_sha256`, P1 manifest, global relation stream, exact 32,280 EOF and
   rolling scalar HEAD.  A Violation must additionally compare its
   `word_node_sha256` and scalar-prefix digest.  Either independently compare
   the outer five value-vector/relation digests or remove them as evidentiary
   fields.  The Task857 resealed-wrong-RawDual EOF mutation must fail.

5. **Complete Task712 semantics narrowly.**  Enforce exact workflow/checker
   receipt key sets and pinned digests, full selected forward/adjoint table
   header/footer/count/dimension/encoding/map-kind/filename-slot semantics,
   and propagate the exact B/actor table identities into the RawDual chain.

6. **Remove the measured hot-path waste.**  The scalar producer must read the
   already authenticated P1 degree-two cache sequentially and compute the five
   character value vectors without `Presentation1.lift2`, reconstructing the
   unused 96,776-trit precision-one rows, reopening Task554 blobs per row, or
   retaining all DAG descriptors.  Authenticate the instruction/cache stream
   once at the boundary, keep it file-backed, and report the exact extra-open
   count in the scalar loop (target: zero) and measured bounded throughput.
   Do not build an eager defect matrix.

7. **Honest public boundary and tests.**  The public `--scalar-run` and
   `--scalar-check` paths must enter these repaired owners.  Add bounded
   nonempty separator/raw-chain tests and the load-bearing mutations above at
   their actual validators.  Do not monkey-patch production constants to claim
   an 8,059-row terminal.  If the completed P1 artifact is not locally
   available, state that actual end-to-end production remains pending instead
   of fabricating it.  Short durable input is `UNKNOWN_RESOURCE` only when it
   is a genuine resource interruption; malformed/truncated completed input is
   `REJECTED`.

Run external-pycache compile and bounded producer/checker tests.  Preserve:

```text
ACTUAL_GRADE2_SCALAR_RUN=false until real P1 launch is run and checked
cross_checked=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

End with `R07_GRADE2_SCALAR_LIVE_OWNER_V5_IMPLEMENTED_AUDIT_REQUIRED` or the
first honest blocker.


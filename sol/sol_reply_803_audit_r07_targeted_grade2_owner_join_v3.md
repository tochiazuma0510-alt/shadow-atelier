# Task803 hostile audit — targeted grade-two owner join v3

## 1. Scope and bounded checks

The eight commissioned Task799/790, v483, producer-v2/v3, and checker-v2/v3
files were read in full.  I made no implementation, production, GHA, or git
run.  The bounded commands

```text
python -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v3.py search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py
python search/d972_r07_targeted_grade2_owner_generated_join_v3.py --selftest
python search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py --selftest
```

all exit 0; both selftests print `selftest=PASS` and `verified=false`.

## 2. Exact source-type ruling

The narrow `Presentation1.lift2` type identification is correct:

- the P1 `degree2.cache.bin` row has exactly 145,152 trits / 36,288 packed
  bytes and is the source degree-two row, not a physical row;
- Task554 independently reconstructs a 96,776-trit precision-one row.  For an
  old node it embeds the 6,048 lower coordinates in the appropriate
  24,192-coordinate degree-zero block, appends the complete 72,576-coordinate
  grade-one row and eight auxiliaries.  For a new node it embeds one
  18,144-coordinate block in the appropriate part of the 72,576-coordinate
  degree-one block, with degree zero and auxiliaries zero.  Producer and
  checker use the same declared construction without sharing helpers;
- `lift2` checks `offset=node*36288`, `length=36288`, the row-receipt hash,
  predecessor syntax, the rolling ancestry equation, and `p1_sha256` against
  the separately reconstructed Task554 packed row.  The two grades remain in
  distinct typed fields and are not concatenated or inferred from a physical
  row.

This authenticates the cache bytes as the registered candidate source row; it
does not discharge v483's still-pending independent semantic reconstruction
of all 8,059 degree-two rows.

There is nevertheless a remaining unauthenticated caller channel outside
`Presentation1.lift2`: producer v3 lines 1667--1673 retain
`connection_descriptor(node, lift=..., ell=..., g=...)` and use a supplied
`lift` instead of calling `self.presentation.lift2(node)`.  Supplying `ell` and
`g` simultaneously lets this path accept only `lift["descriptor"]`, bypassing
the new bridge.  Thus the global claim that no caller-supplied `lift2` payload
is accepted is false, even though the current `run_core` calls the honest
`lift=None` branch.

## 3. Fixture ruling

An independent invocation of the fixture bridge gives these first rejection
reasons:

| case | producer | checker |
|---|---|---|
| honest distinct grades | accepts | accepts |
| cache-byte mutation | `lift2_cache_row_receipt` | `lift2_row_binding` |
| case labelled row swap | `lift2_cache_row_receipt` | `lift2_row_binding` |
| offset mutation | `lift2_instruction_position` | `lift2_instruction_position` |
| precision-one mutation | `lift2_precision_one_receipt` | `lift2_precision1_binding` |
| wrong degree-two width | not a separate producer case | `lift2_degree2_width` |
| precision-one substituted for degree two | `lift2_degree2_width` | `lift2_degree2_width` |

The honest and other negative cases are well formed enough to reach their
intended gates.  The alleged row-swap fixture is not a row swap, however.  In
both files it creates one synthetic row and executes `swapped[1] ^= 1`; this
is merely a second cache-byte mutation, with no second valid row, second
canonical instruction, or exchanged offsets.  Consequently the commissioned
row-swap fixture is missing despite its PASS label.

## 4. Hostile path and correctness findings

The honest producer path preserves increasing order through
`_last_lift_node` and `next_offer`; its `literal_dag` recursively follows only
smaller reduction nodes and emits parents before children.  Producer actor
application iterates the registered word left-to-right.  Source and physical
types remain separate.  Once authenticated parents and node 0 have been
consumed, `connection_descriptor(0)` calls `physical_lift`, whose first honest
missing datum is exactly

```text
NOT_READY:implementation.physical_lift.occurrence_aggregation
```

No live prefix was available in Task799, so this is a code-path ruling, not a
live-data observation.

The terminal and independent-checking boundary is not safe:

1. `nonmember_check` requires only asserted booleans and a nonempty string;
   `connection` and `orbit_receipts` are optional.  It does not validate
   `lambda`.  A bounded direct check with a zero-shaped rho2 and only
   `status=NONMEMBER`, `lambda_rho2=1`, the four asserted EOF flags, and a
   nonempty transcript returns
   `{'status': 'NONMEMBER', 'eof': True, 'verified': False}`.  The CLI calls
   this same function without the authenticated boundary.  Hence an
   assert-only result can be emitted without consuming offers 0--8058, four
   orbit FIFOs, pairings, or an independent separator replay.
2. `member_coordinate_check` merely compares a producer-supplied
   `physical_replay` with rho2.  `selected_expression` need only be a list; the
   checker never recomputes that expression from independently generated
   physical rows.  Its ancestry need not enumerate a complete ordered
   universe.  Copying rho2 into the result is therefore not an independent
   physical replay.
3. Exact P1 ancestry is not checked.  `validate_source_basis` does not compare
   the claimed `origin`, `reductions`, or `scale` with the authenticated
   instruction.  `validate_descriptor_sources` checks each `literal_dag`
   entry only for an in-range node and two syntactically valid digests; it
   checks neither those digests against `row_hashes`/`ancestry_hashes` nor
   reductions, topological order, closure, or completeness.  It also does not
   require a connection's `offer` to equal its `lift2.node`.  For orbit data,
   the checker checks actor letters and path length but not that `word_path`
   records the same left-to-right word.

These are concrete paths to premature MEMBER/NONMEMBER and violate the
commissioned complete-universe/independent-replay condition.

## 5. Hidden asymptotics and memory

The Task799 statement that the checker reopens only the requested cache row is
incorrect.  Both sides repeatedly authenticate prefixes from row zero.

- Parent authentication first streams the complete cache/instruction pair
  once, which is linear and acceptable.
- Producer `_instruction(i)` nevertheless reopens both files and parses/reads
  rows `0..i`.  A single `lift2(i)` calls it directly, again in `basis`, again
  in `basis_descriptor`, and at least once for node `i` in `literal_dag`.
  Thus even a DAG with no proper ancestors costs at least
  `4*sum(i+1) = 129,911,080` cache-row reads over 8,059 nodes, about
  4,714,213,271,040 cache bytes, plus repeated JSON parsing.  The written
  `_record_cache` is never read.
- `literal_dag(i)` has only a call-local `seen` set and recursively invokes
  `_instruction(j)` for every ancestor.  It rebuilds and embeds the complete
  flat closure for every `i`.  A forward DAG is allowed to have dense
  transitive ancestry; in the chain/dense extreme its prefix-row reads alone
  sum to `N(N+1)(N+2)/6 = 87,267,767,990`, i.e. cubic repeated work, and its
  retained/serialized ancestry descriptors repeat quadratic history.
- Producer `basis` reconstructs the Task554 row, then
  `basis_descriptor` reconstructs the same row again.  Repeated
  `origin_descriptor` calls repeat both instruction lookup and Task554 decode
  for every referenced row.
- Checker `p1_parent` already holds compact per-node row and ancestry hashes,
  but `p1_instruction_row(i)` ignores that completed pass, reopens both files,
  and authenticates `0..i` for every connection descriptor.  One descriptor
  per node therefore performs 32,477,770 row reads, about
  1,178,553,317,760 cache bytes.  Each connection also reconstructs its
  Task554 row twice, once through `validate_source_basis` and once through
  `validate_live_lift2`.

The implementation does not materialize the 292,444,992-byte cache or all
decoded rows at once, which is good, but avoiding residency does not cure the
multi-terabyte repeated I/O, repeated authentication, or repeated DAG
materialization.

Smallest bounded repair:

1. Extend the existing single parent-authentication pass with compact
   authenticated per-node metadata and instruction byte offsets; use the
   fixed `node*36288` cache offset for direct row reads.  On the producer's
   sequential path, one forward cursor is even simpler.  Never authenticate a
   prefix a second time, and do not retain decoded rows.
2. Pass the already-read record/raw row and the one reconstructed Task554 row
   through `basis`, `basis_descriptor`, and `lift2`; compute each node's
   compact descriptor once.
3. Represent the authenticated P1 DAG once as a compact topological node
   table (or line-offset-backed table) and refer to node/root digests from
   connection descriptors.  The checker must compare origin, reductions,
   scale, receipts, predecessor, ancestry, and exact closure once per node,
   rather than repeatedly flattening every transitive history.
4. Remove the production `lift=` bypass.  Gate terminals on an independently
   replayed ordered 8,059-node connection EOF, all four exact orbit/pairing
   EOF receipts, and independently recomputed MEMBER coordinates or
   separator action.  Asserted flags are not evidence.
5. Replace the labelled row-swap cases with two distinct, individually valid
   rows and canonical chained instructions, then exchange their physical
   cache positions while keeping the authenticated records fixed.

This is a finite wiring/indexing repair, not a generalized grade framework or
new search.

## 6. v2 regression and file receipts

The old inverse physical-row-to-source join remains absent.  V3
`Presentation1.lift2(node)` has no caller degree-two argument, and the honest
connection path is node-forward.  The occurrences of `inverse_actor_check`
are only bounded algebra selftests, not a source lookup.  No new search or
production selftest was added; only bounded local fixtures were added.

The Task799 byte receipts independently reproduce exactly:

| file | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v3.py` | 111,809 | 2,383 | 0 | false | `db904f11866b1486ac05f77d174ec4071718f32f39d7f35ed6d779019a690b0c` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py` | 66,076 | 1,383 | 0 | false | `2137b956c847ac199d68b7844ecaabd3f5dc2d2c039d0fe9a56a43686b2b75c7` |

## 7. Terminal

```text
VERDICT=FAIL_TARGETED_GRADE2_OWNER_JOIN_V3
SAFE_TO_BUILD_PHYSICAL_SUCCESSOR=no
FRESH_RHO2/GRADE2_MEMBER/A0/COMMON/COMPATIBLE_LIFT/FAKE/IHARA=NOT_CLAIMED
verified=false
```

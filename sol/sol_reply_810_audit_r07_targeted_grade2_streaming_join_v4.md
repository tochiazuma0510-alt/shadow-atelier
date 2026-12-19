# Task810 hostile audit — targeted grade-two streaming join v4

## 1. Scope and bounded checks

I read all ten commissioned task, reply, v3/v4 executable, and proof files in
full, in the stated order.  I made no implementation change, GHA run, git
operation, benchmark, fixture generation, or 8,059-row production run.  I ran
only the three commissioned commands:

```text
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v4.py search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v4.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py --selftest
```

All three exit 0.  Both selftests print `selftest=PASS` and
`verified=false`.  Those bounded passes do not exercise the live Task554 row
addressing described below.

## 2. Exact source type and first live blocker

The intended narrow type split is still explicit and correct:

- a P1 cache row is `145152` source-degree-two trits, packed into `36288`
  bytes;
- Task554 separately supplies a `96776`-trit / `24194`-byte precision-one
  truncation (`24192` degree-zero, `72576` degree-one, and eight auxiliary
  coordinates);
- `lift2` does not concatenate the two grades and does not infer either from a
  physical row.  Its instruction path checks
  `offset=node*36288`, `length=36288`, the cache-row receipt, predecessor,
  rolling ancestry equation, and `p1_sha256` against the separately packed
  Task554 row.  No physical-row inverse is present.

The live producer does not realize that intended type, however.  The helper
at producer lines 256--260 returns

```text
(segment, segment_base, segment_length).
```

Every `Presentation1._segment` consumer at lines 1413, 1460, and 1506 treats
the third component as the node's *local row index*.  Thus node 0 produces
`(0,0,505)`, and `_precision_one(0)` asks `_blob_row` for local row 505 of a
505-row family.  Its strict `local < rows` test fails with
`presentation_old_lower:shape` before opening a Task554 row.  The same
off-by-an-entire-segment error occurs in every segment.

Consequently, on a valid launch the actual `run_core` call graph reads and
authenticates P1 instruction/cache row 0, advances the cursor once, and then
returns generic `REJECTED`; it does **not** reach

```text
NOT_READY:implementation.physical_lift.occurrence_aggregation
```

and it does not establish the live `p1_sha256` binding.  The selftest replaces
both `_instruction` and `basis` with lambdas, so it cannot detect this fault.
The smallest repair is to make `Presentation1._segment(node)` return
`(segment, base, node-base)` (or compute `node-base` in its three callers),
then cover the first and last node of every segment with a bounded row-address
fixture.

There is also an actor-order error relative to v518 (3.1)--(3.2).  For
`w=(t1,t2)`, the registered primal value is
`T[t1](T[t2](v))`.  `SparseMap.forward` is an ordinary source-to-destination
linear-map application, but producer `actor_word_apply` (1193--1200) and
checker `actor_word` (265--272) iterate `t1,t2`, hence compute
`T[t2](T[t1](v))`.  The producer fixture proves only that the two answers are
different; it never identifies the registered one, while the checker fixture
does not call `actor_word` at all.  Iterate the primal tuple in reverse when
evaluating it, while retaining the serialized tuple/path in registered
left-to-right order, and assert the concrete expected side with the existing
noncommuting maps.  The adjoint right-extension formula need not be reversed.

## 3. Producer call graph, work, and ownership

For the isolated, intended call sequence `lift2(0),...,lift2(8058)`, after the
local-index repair, the new cursor design does remove the v3 prefix rescans:

- `_instruction` has one call site in `lift2`; `basis` consumes `_current` and
  neither `basis_descriptor` nor `dag_root` rereads a stream;
- the two owned handles therefore perform exactly 8,059 data-line reads and
  8,059 36,288-byte cache-row reads, followed only by the two one-byte EOF
  probes.  Each line is parsed once and the rolling predecessor is advanced
  once;
- Task554 reconstruction is once per node.  At blob level that is exactly
  `2*2014 + 6045 = 10073` fixed-offset row reads: lower plus grade for every
  old node, one basis row for every new node;
- no decoded family or 292,444,992-byte cache is retained.  At most the
  current packed degree-two row and current decoded precision-one row are held
  by `Presentation1`;
- retained P1 history is 8,059 compact DAG nodes plus 8,059 compact basis
  descriptors.  If `E` is the number of reduction edges and `A` the number of
  actor-origin edges, this is `O(8059+E+A)` metadata.  The reductions and
  direct-parent lists duplicate each edge a constant number of times, but no
  transitive closure or `sum(1..8059)` prefix is rebuilt.

That conditional method-level count is not the current production count:
`run_core` contains no 8,059-node loop, and the local-index fault stops its
single node-0 call as stated above.

Moreover, removal of the named `connection_descriptor(..., lift=...)`
parameter did not close every live bypass.  `ForwardAncestryOwner.connection_step`
at 1764--1789 accepts a caller-supplied `raw`.  Even when `self.presentation`
is a live `Presentation1`, any non-`None` `raw` takes the `else` branch and
skips `connection_descriptor`, hence skips the owned `lift2` bridge entirely;
only `raw["kind"] == "connection"` is then required.  This is not confined to
selftest code.  The bounded repair is to reject `raw is not None` whenever a
live presentation exists and put synthetic raw injection behind a fixture-only
helper.

There is no surviving quadratic/cubic P1 prefix scan on the honest cursor
path.  Two avoidable linear-copy costs remain: `lift2` repacks the already
packed 96,776-trit row at line 1589, and each producer Task554 state retains
unused `body_raw` bytes beside its parsed body.  Reuse `base["packed"]` and
drop `body_raw` after canonical authentication; neither requires a new
framework.

## 4. Independent checker call graph

The checker P1 authentication itself has the advertised tight bounds.  On a
valid launch it makes one forward pass with exactly 8,059 nonempty instruction
lines and 8,059 sequential cache-row reads (plus one instruction EOF read and
one cache trailing-byte probe).  It retains 8,059 independently constructed
compact nodes and their direct edges, `O(8059+E+A)`, but no cache rows and no
flattened ancestry.

After that pass, `p1_instruction_row` performs one fixed seek/read per
requested connection lift.  Thus for `K` such validations the total cache-row
reads are exactly `8059+K`, with `K` direct seeks and no further instruction
reads.  `precision_one_receipt` memoizes by node, so for `D` distinct requested
nodes there are at most `D <= 8059` Task554 reconstructions and only `D`
small receipts retained.  In the current CLI both terminal functions stop
immediately, so the actual post-authentication values are `K=0`, `D=0`, and
`dag_nodes_emitted=0`.  No hidden quadratic closure was found.

The checker nevertheless does not yet independently bind all semantics that
its helpers claim:

1. `validate_source_basis` checks node/segment/local, lead, digest fields and
   only that scale belongs to `{1,2}`.  It never compares the producer basis
   `origin`, ordered global `reductions`, or `scale` with
   `p1["metadata"][node]`.  Mutating those three nested fields while leaving
   the independently derived `dag_root` untouched passes the basis check.
2. `task554_origin_descriptor` (743--766) is dead on every production/check
   path.  The orbit branch of `validate_descriptor_sources` accepts a
   producer-chosen nonempty `referenced_p1` list and validates its individual
   basis receipts, but never compares the orbit character, source expression,
   coefficients, `source_origin`, or exact referenced-node list with the
   authenticated Task554 origin.  This trusts precisely the producer DAG
   semantics that the checker was commissioned to derive.
3. The future independent connection transducer indexes
   `self.companions[lead]` although companions are appended in pivot order.
   A first pivot whose lead is not zero already makes a later reduction index
   the wrong companion or go out of range; the fixture chooses lead zero and
   masks the error.

The bounded repairs are direct comparisons of basis fields to compact
metadata, wiring `task554_origin_descriptor` into every orbit check and
comparing the exact expression/reference roster, and storing checker
companions by lead (or using an explicit lead-to-pivot map).  These repairs
also provide the correct place to test the actor orientation above.

## 5. Terminal gates

The current production checker does not trust a producer MEMBER/NONMEMBER
boolean: both `member_coordinate_check` and `nonmember_check` unconditionally
raise `NOT_READY:implementation.physical_column_generator`.  Producer
`member_replay` and `nonmember_receipt` do likewise.  Hence no present CLI
path emits MEMBER or NONMEMBER.

The tiny NONMEMBER analogue is called only by `selftest`, not by the CLI
terminal dispatch.  It requires the connection, four orbit receipts, typed
dual, columns, rho2, every listed pairing, and separator; recomputes every
column pairing as zero; and recomputes a nonzero dual/rho2 pairing.  The five
omission mutations reach the exact required-key gate and the changed pairing
reaches `bounded_pairings`.  Omitting `columns` or `rho2` is also rejected by
the exact key set, although those two omissions are not separately exercised.
This bounded helper cannot currently bypass the production stubs.  A future
MEMBER path is not implemented and therefore cannot yet accept a copied rho2
or producer expression; it must remain gated until independent ordered-column
regeneration is wired.

These terminal stubs are honest, but they do not cure the earlier live
source-address failure: the claimed *first* producer boundary is presently
`presentation_old_lower:shape`, not occurrence aggregation.  Nor should the
future stubs be opened while the raw-descriptor and checker-semantic bypasses
remain.

## 6. Fixtures and exact receipts

The two row values in each new row-swap case are distinct, the honest order is
accepted, and swapping only the packed rows while holding the two record
objects fixed first fails the row hash (`lift2_cache_row_receipt` in the
producer, `lift2_row_binding` in the checker).  Thus it is a real
cache-position swap at the narrow `lift2` interface, unlike v3's byte flip.
However, both fixtures mock `_instruction` and their record dictionaries omit
the mandatory full instruction fields, so they are not individually valid
under `validate_instruction_record` / `validate_instruction`.  The claimed
full canonical-stream fixture remains weaker than commissioned.  Populate the
two complete records and validate each before the swap; no production data is
needed.

The cache-byte, offset, precision-one, wrong-width, and grade-substitution
cases reach their intended narrow gates.  The checker enforces exact
actor/path equality statically, but there is no rejecting actor/path mutation
in either selftest, and the noncommuting test does not establish the correct
v518 orientation.

The independently reproduced file receipts exactly match Task806:

| file | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v4.py` | 114006 | 2431 | 0 | no | `8db9d5eb10cda8f662d72faad1e9369bf40b8c4129fc42408c4d53f58a358359` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py` | 71011 | 1482 | 0 | no | `3c29bdd4361c1c4c0ec0c80cca2a253912862c50de159f82faf02396008b08d2` |

## 7. Terminal

The smallest blocking repair is: correct the segment-local index and cover
real row addressing; correct and decisively test the v518 primal actor order;
forbid live `connection_step(raw=...)`; bind basis and orbit semantics to the
independently parsed P1/Task554 records (and fix companion indexing); and make
the two-row fixture use full valid instruction records.  The one-pass/direct-
offset representation itself should be retained.

```text
VERDICT=FAIL_TARGETED_GRADE2_STREAMING_JOIN_V4
SAFE_TO_BUILD_PHYSICAL_SUCCESSOR=no
FRESH_RHO2/GRADE2_MEMBER/A0/COMMON/COMPATIBLE_LIFT/FAKE/IHARA=NOT_CLAIMED
verified=false
```

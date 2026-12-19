# Task 828 Sol(max) hostile code audit — targeted grade-two streaming join v6

## Verdict

`PASS`.

The v5-to-v6 change closes exactly the contextual-node substitution found in
Task818.  On the producer's live connection path and on both independent
checker source paths, an internally valid basis for a foreign node is rejected
before that basis can be accepted.  The new mutations use separately valid
node-0 and node-1 records and reach the same gates used by the real source
paths; they are not same-node corruptions or unconditional rejection stubs.

The diff opens no mathematical terminal and introduces no full-file scan,
prefix rescan, decoded row-family cache, dense production copy, or
superlinear phase.  The accepted Task824 v9 endpoint still cannot enter this
v6 consumer.  No load-bearing repair is required.

I read the Task828 commission and all eight scoped inputs completely and
compared both complete v5/v6 executable pairs.  I ran only the two bounded
v6 selftests.  I did not edit either implementation, run production/GHA, use
git or es7ops, or delegate.

## 1. Contextual connection binding

The producer's new `validate_connection_source` requires, as one chained
equality,

```text
basis["node"] == lift2["node"] == offer
```

after requiring all three values to have the expected integer/dictionary
shape.  The live `connection_descriptor(node)` obtains its descriptor only
from `Presentation1.lift2(node)`, installs `offer=node`, invokes this validator
before returning, and `_connection_step` invokes it again whenever the raw
descriptor carries `lift2`.  On the live branch `_connection_step` cannot take
caller raw data: it calls `connection_descriptor` itself.  A synthetic raw
descriptor without `lift2` is possible only with `presentation is None`
through the private fixture route and is not reachable from `run_core`.

Thus the honest producer trace is

```text
run_core
  -> ForwardAncestryOwner.connection_descriptor(0)
  -> Presentation1.lift2(0)
  -> validate_connection_source
  -> physical_lift
  -> NOT_READY:implementation.physical_lift.occurrence_aggregation
```

and the equality is checked before the physical boundary.

The independent checker implements the same relation separately in
`validate_connection_context`.  `validate_descriptor_sources` calls it before
`validate_source_basis` and before the direct-cache/DAG replay in
`validate_live_lift2`.  A `physical-insertion` wrapper recursively reaches the
same source validator.  Consequently a basis cannot select its own foreign
P1/Task554 metadata: its node is first tied to the connection offer, and only
then is that node replayed independently.

The older structural helpers `expand_raw_descriptor` and
`validate_raw_descriptor` do not by themselves perform full source-basis
acceptance.  Neither is a bypass: the current producer CLI never reaches a
terminal through the former, while the checker uses
`validate_descriptor_sources`, not the structural helper alone, for source
acceptance.

## 2. Orbit/reference binding

For every producer reference, `validate_orbit_references` requires

```text
reference["basis"]["node"] == reference["node"]
```

`Presentation1.origin_descriptor` applies it to the newly assembled roster
before returning, and `ForwardAncestryOwner.orbit_descriptor` applies it again
to the retained roster before constructing the orbit path.  Both are on the
real producer methods, not merely in selftest output.

In the checker, `validate_orbit_reference_context` is independently written.
The orbit branch applies it to both serialized copies—top-level
`referenced_p1` and `source_origin.referenced_p1`—before comparing the copies,
forming the bare `(node, coefficient)` roster, or validating any attached
basis.  It then compares that bare roster with the independently reconstructed
Task554 origin and calls `validate_source_basis` for each reference.  Hence
changing both serialized copies does not evade the node equality, and changing
only one copy also fails closed.

The checker imports neither executable nor any producer helper.  Its P1
stream parsing, Task554 reconstruction, basis replay, and the two new equality
functions remain separate implementations.

## 3. Mutation-fixture audit

The mutations are decisive within their bounded scope.

- The producer first validates two complete instruction records in ancestry
  order.  Node 0 and node 1 have distinct degree-two packed rows and distinct
  precision-one packed rows, and each is passed through the real
  `Presentation1.lift2` logic.  Both ordinary connection/reference contexts
  pass.  Substituting node 1's basis into node 0 then fails specifically with
  `connection_basis_node` or `orbit_basis_node`.
- The producer connection mutation is sent through both the direct validator
  and `_fixture_connection_step`; the latter delegates to the same
  `_connection_step` used by a live owner.  Its fixture-only entry is what
  permits adversarial raw injection, but the rejection is performed by the
  shared production gate.  The orbit mutation enters the real
  `ForwardAncestryOwner.orbit_descriptor` gate.
- The checker constructs separate node-0 and node-1 instruction metadata,
  row receipts, precision-one receipts, and full basis descriptors.  It first
  proves that both bases pass `validate_source_basis`.  The foreign connection
  and foreign orbit are then passed through `validate_descriptor_sources` and
  fail at the new contextual reason.  The valid orbit baseline traverses the
  full independent origin/roster/basis path.

The fixtures therefore do not obtain PASS by corrupting an already-invalid
basis, comparing a value with itself, or calling a selftest-only Boolean
shortcut.  They do remain synthetic bounded receipts, as intended; they are
not represented as a production-parent replay.

My bounded rerun produced exit code 0 for both programs.  Each printed
`selftest=PASS`, both contextual fields as `PASS`, and `verified=false`.

## 4. Safety and production-terminal boundary

All prior terminal barriers remain effective.

- Producer `physical_lift` still raises
  `NOT_READY:implementation.physical_lift.occurrence_aggregation` on the first
  honest connection because `ell` and `g` are absent.
- Producer `member_replay` and `nonmember_receipt` unconditionally raise
  `NOT_READY:implementation.physical_column_generator`.
- Checker `member_coordinate_check` and `nonmember_check` unconditionally
  raise the same physical-column-generator boundary for producer-reported
  `MEMBER` and `NONMEMBER` results.
- `_bounded_member_replay`, `bounded_nonmember_gate`, the finite CEGAR state,
  and private raw injection have calls only inside `selftest`; none is wired
  into `run_core` or checker `main` as a mathematical terminal.

Accordingly no producer self-report can yield checker acceptance.  The
Task824 v9 rho2 is not consumed, and no grade-two MEMBER/NONMEMBER, A0,
COMMON, compatible lift, fake, or Ihara claim is opened.  `NotReady`,
`UnknownResource`, and rejection remain nonmathematical statuses.

## 5. Diff and performance accounting

Apart from schema/version text and fixtures, the producer delta consists of
the two small contextual validators and their calls at source construction
and shared connection consumption.  The checker delta consists of two
separately implemented validators and calls before basis replay.  The new
production cost is therefore:

```text
connection: O(1) scalar comparisons
orbit:      O(number of references) in-memory comparisons
```

The producer deliberately checks an orbit roster at construction and again
at orbit consumption.  The checker checks both serialized roster copies and
repeats the top-level check while forming the bare roster.  These are bounded
constant-factor passes over small already-resident descriptor lists; they
perform no file I/O and allocate no dense row.  Consolidating the duplicate
loop would be cosmetic, not a load-bearing performance repair.

All demand-row counts from v5 are unchanged:

```text
producer P1:       8,059 sequential instruction rows + 8,059 cache rows
producer Task554:  2*2,014 + 6,045 = 10,073 fixed-offset row reads
checker P1:        8,059 authentication rows + K direct cache seeks
checker Task554:   2*D_old + D_new memoized reconstructions, <= 10,073
```

Reply822 correctly separates these counts from the inherited durable-file
authentication/materialization work.  In both versions, every Task554 file
is hashed in the roster pass, and each of the five HEAD and five body JSON
files is then hashed again and materialized by `read_receipt`: three complete
traversals of each such HEAD/body file.  Rho2 and other retained receipts also
have the inherited hash-then-read cost.

One wording precision is worth preserving in future reports: Reply822's
sentence that the producer “retains only” current P1 rows and compact/Task554
metadata is accurate only for the P1/Task554 representation under discussion.
The launch boundary still retains the inherited seven rho2 blobs and a decoded
rho2 row, as Task818 recorded.  V6 introduces none of that storage and adds no
new bulk copy, so this does not alter the verdict.

## 6. Task824 boundary and smallest v7 adapter

Reply822 is honest about the handoff.  Both v6 `RHO2_VARIANTS` tables contain
only payload-v5/checker-v6 and payload-v6/checker-v7.  The accepted Task824
payload-v9/checker-v9 pair therefore fails closed at
`NOT_READY:parent.rho2.versioned_schema`; it is not silently relabeled as an
older dialect.  The readers also still require basename-only files under one
absolute flat root, while the accepted artifact has its manifest/seven payload
files below `task640-payload/` and the unchanged verdict one directory above.

The smallest exact targeted-join v7 adapter is:

1. authenticate the external GHA acquisition identity for run/attempt
   `33839962829/1`, head
   `17a8439c766d92719d7ae7d35846ea444da598fa`, and the accepted artifact
   metadata; do not infer those facts from a download-directory name or from
   payload bytes that do not serialize them;
2. stage, without changing bytes, the accepted `manifest.json`, its exact
   seven listed payload files, and the 418-byte `task640-verdict.json` in one
   fresh flat root;
3. bind in the launch JSON the 26,047-byte manifest receipt
   `55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488`,
   the manifest's exact seven-file receipt list, and verdict receipt
   `cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848`;
4. add to both independent v7 validators exactly the four-tuple

   ```text
   d972.r07.a0.fresh-precision2-endpoint-signature.v9
   R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CANDIDATE
   d972.r07.a0.fresh-precision2-endpoint-signature.v9.checker
   R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS
   ```

   with bounded mutations rejecting every mixed dialect.

That is a parent-format adapter only.  It neither turns the checker-accepted,
independently replayed endpoint candidate into A0 nor decides grade-two
membership, and it does not remove the occurrence-aggregation or
physical-column-generator barriers.

## 7. Independent byte and control receipts

The current bytes independently reproduce Reply822 exactly:

| file | bytes | LF | CR | other controls | UTF-8 BOM | final LF | SHA-256 |
|---|---:|---:|---:|---:|---|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v6.py` | 125058 | 2640 | 0 | 0 | no | yes | `eb2f3a5a7b44e9cf4936b338db14e270920454d6697657e5ed3ed55332cbf5c4` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py` | 84669 | 1757 | 0 | 0 | no | yes | `e63a9d455f4d2fc760761a7c0d822827d2200508310089221ea4acd401f7e2d6` |

No byte, line-ending, BOM, control-character, or digest discrepancy was found.

```text
VERDICT=PASS
CONTEXTUAL_NODE_GATES=AUDIT_PASS
RHO2_V9_ADAPTER=ABSENT_AND_FAIL_CLOSED
GRADE2_MEMBER=NOT_DECIDED
CROSS_CHECKED=false
verified=false
READY_FOR_NEXT_NARROW_V7_ADAPTER_IMPLEMENTATION_ONLY
```

# Luna Reply 822 — targeted grade-two streaming join v6

## 1. Disposition and scope

The commissioned v6 finite repair is implemented in exactly the two v6
executables and this reply.  No production run, GHA launch, git operation,
mathematical terminal, physical-column generator, or shared checker helper was
used.  The one-pass/fixed-offset architecture and every v5 fixture are
retained.

The executable schema is now
`d972.r07.targeted-grade2-owner-generated-join.v6`.  This is a narrow source-
owner binding repair; it does not open any mathematical result path.

## 2. Implemented contextual gates

1. The producer now checks every generated connection source descriptor before
   it is accepted:

   ```text
   lift2.basis.node == lift2.node == connection.offer
   ```

   The gate is used by `connection_descriptor`, and `_connection_step` also
   applies it to any attached `lift2` descriptor on its bounded fixture/live
   path.  Existing row, owner, reduction, DAG, and raw-descriptor checks are
   unchanged.
2. The producer checks every generated orbit/reference record before returning
   the source descriptor, and the orbit descriptor route repeats the check:

   ```text
   ref.basis.node == ref.node
   ```
3. The independent checker performs the connection equality before calling
   `validate_source_basis`.  It keeps the existing `connection_lift2_node`
   offer check, then requires the nested basis node to agree with both values.
   In the orbit branch it requires each rich reference's basis node to equal
   its reference node before independent P1/Task554 basis replay.  The
   independent origin, ordered roster, metadata, row, scale, DAG, and owner
   checks remain in force.

## 3. Decisive bounded mutations

Both selftests construct two distinct, independently valid node receipts:
node 0 and node 1 each have a complete canonical instruction record, distinct
degree-two packed rows, distinct precision-one packed rows, and a valid basis
receipt.  Node 1's valid basis is then attached to a node-0 connection and to a
node-0 orbit reference.

Producer mutations:

```text
contextual_connection_basis_node=PASS
contextual_orbit_basis_node=PASS
```

The producer mutation reaches the source gate through both the direct
`validate_connection_source` check and `_fixture_connection_step`; the orbit
mutation reaches the `ForwardAncestryOwner.orbit_descriptor` route.  The
foreign basis is internally valid for node 1, so this is not a same-node
corruption.  It is rejected at `connection_basis_node` or
`orbit_basis_node`.

Checker mutations:

```text
contextual_connection_basis_node=PASS
contextual_orbit_basis_node=PASS
```

Both foreign descriptors are passed through `validate_descriptor_sources` and
are rejected at the new contextual gate before any attached basis is accepted
against independent metadata.  The existing v5 mutations remain present and
pass, including coefficient-two packing, nonmonotone leads, forward DAG,
actor/path mutations, transpose mutation, dependent nonzero/zero connections,
lead-keyed companions, distinct-grade lift2 binding, complete row-swap
fixtures, offset/width/precision/grade substitutions, P1 basis origin/
reductions/scale mutations, Task554 origin/roster mutations, all EOF classes,
and incomplete NONMEMBER rejection.

## 4. Bounded commands and results

Only the commissioned bounded suite was run:

```powershell
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v6.py search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v6.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py --selftest
```

The final compile exited 0 with empty output.  Both selftests exited 0 and
printed `selftest=PASS` with `verified=false`; both also report the two new
contextual mutation fields as `PASS`.  The two pyc files created by the
compile command were removed afterward.  No other generated file was added.

## 5. Demand rows versus durable authentication/materialization

The following are demand-row counts, not complete filesystem traversal
counts:

| path | demand count |
|---|---:|
| producer P1 instruction data lines | exactly 8,059 |
| producer P1 sequential cache rows | exactly 8,059 rows × 36,288 bytes |
| producer Task554 fixed-offset rows | exactly `2*2,014 + 6,045 = 10,073` |
| checker P1 authentication pass | exactly 8,059 instruction parses + 8,059 sequential cache rows |
| checker connection cache seeks | `K`, for `K` requested connection lifts; total cache rows `8,059+K` |
| checker Task554 memoized reconstructions | `2*D_old + D_new`, bounded by 10,073 |

The full durable-file authentication/materialization pass is reported
separately.  Both executables hash every listed Task554 durable receipt once
in the initial roster pass.  The five HEAD and five body JSON receipts each
then go through `read_receipt`, which performs another complete hash pass and
a materializing read: three complete traversals per HEAD/body file.  Manifest
and retained P1/rho2 receipt reads likewise hash and then materialize their
durable file.  These are bounded linear authentication/materialization
constant factors; they are not P1 prefix rescans, decoded Task554 family
loads, transitive ancestry expansion, or a representation redesign.

The producer retains only the current packed degree-two row, current
precision-one row, compact `O(N+E+A)` P1 metadata, and parsed Task554
metadata.  It does not retain Task554 `body_raw` or introduce a replacement
bulk cache.  The checker remains independent and does not import the
producer.

## 6. Honest boundary and safety

The first honest production path remains:

```text
run_core
  -> ForwardAncestryOwner.connection_descriptor(0)
  -> Presentation1.lift2(0)
  -> _instruction(0)
  -> _precision_one(0)
  -> physical_lift
  -> NOT_READY:implementation.physical_lift.occurrence_aggregation
```

The producer `member_replay` and `nonmember_receipt`, and checker
`member_coordinate_check` and `nonmember_check`, retain unconditional
`NOT_READY:implementation.physical_column_generator`.  MEMBER, NONMEMBER,
COMMON, lift, fake, and Ihara remain unreachable from production.  No
raw-live-owner injection was added, and the private synthetic producer path
remains fixture-only.

## 7. Task824 handoff boundary (not implemented in this commission)

Task824 records an internally coherent accepted rho2 endpoint artifact for
run/attempt `33839962829/1`, head
`17a8439c766d92719d7ae7d35846ea444da598fa`.  Its accepted and explicitly
unchecked payload copies are byte-for-byte identical, but the unchecked copy
has no verdict and must not be promoted.  Task824's exact v9 source receipts
are producer 70,945 bytes / 1,272 LF / SHA-256
`1422bec44e1367c0ea22043cb7b5e844ba8e7df69e3da763bd08e372d5dc8046` and
checker 113,012 bytes / 1,969 LF / SHA-256
`7b2beb39dbdc65494f85fa4451ed69d99a22685d11f1d4fef6e671322d24098d`.

The handoff scope is only a checker-accepted, independently replayed
precision-two endpoint candidate for the fixed `C_1` word branch (zero
32,260-coordinate lower part and a 48,384-trit top part); it is not a
grade-two MEMBER/NONMEMBER decision or an A0/COMMON/lift result.

The present v6 RHO2 table intentionally remains limited to its existing
v5/v6 payload dialects.  It therefore does not silently consume the Task824
v9 pair:

```text
payload schema  = d972.r07.a0.fresh-precision2-endpoint-signature.v9
payload marker  = R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CANDIDATE
checker schema  = d972.r07.a0.fresh-precision2-endpoint-signature.v9.checker
checker marker  = R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS
```

Task824 reports that the accepted artifact layout has the manifest and seven
payload files under `task640-payload/`, with the unchanged 418-byte
`task640-verdict.json` one directory above.  The accepted manifest is 26,047
bytes with SHA-256
`55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488`, and the
verdict is 418 bytes with SHA-256
`cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848`.  The
current v6 readers require a fresh flat root with basename-only files.  The
exact downstream adapter is
therefore still pending: authenticate the GHA run/attempt/head and accepted
artifact metadata; stage the unchanged accepted payload and verdict in one
fresh flat root; bind the 26,047-byte manifest receipt, its exact seven-file
receipt list, and verdict receipt in launch JSON; and add the exact v9 tuple to
both independent validators with mixed-dialect mutation tests.

Task824 also records the provenance limit that the payload manifest/checker
verdict bind Task625 ancestry but do not serialize the current Task640 run,
attempt, head, workflow digest, or GHA artifact identity.  The run/head tuple
is commissioning context, not a cryptographic fact recoverable from payload
bytes; a future launch must authenticate that external metadata.  None of
this handoff is used to weaken the contextual gates or the production stops
above.

## 8. Receipts

| file | bytes | LF | CR | UTF-8 BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v6.py` | 125058 | 2640 | 0 | no | `eb2f3a5a7b44e9cf4936b338db14e270920454d6697657e5ed3ed55332cbf5c4` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py` | 84669 | 1757 | 0 | no | `e63a9d455f4d2fc760761a7c0d822827d2200508310089221ea4acd401f7e2d6` |

No actual rho2, grade-two MEMBER/NONMEMBER, A0, COMMON, compatible lift,
fake, or Ihara result is claimed.  No Lean certificate or cross-check claim
was produced.

```text
cross_checked=false
verified=false
```

verified=false
READY_FOR_HOSTILE_AUDIT_OF_CONTEXTUAL_NODE_GATES_ONLY

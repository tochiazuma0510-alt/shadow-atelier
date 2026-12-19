# Task 818 Sol(max) hostile audit — targeted grade-two streaming join v5

## 1. Scope and receipts

The implementation verdict is `PASS_WITH_EXPLICIT_NARROW_REPAIRS`.
The segment, actor-order, live-raw, lead-keying, full-row-fixture, and two
constant-factor repairs are present, and the production terminals remain
closed.  One load-bearing relational check is still missing: the checker
validates an attached P1 basis against the node declared *inside that basis*,
but does not bind that node to the connection/orbit edge on which the basis
is attached.  An internally valid basis for a different node can therefore
be substituted.  The exact finite repair is specified in Sections 3 and 7.

I read the commissioned material and both executables in full, in the stated
order.  Task818 names
`sol/sol_task_814_r07_targeted_grade2_streaming_join_v5.md`, which does not
exist.  The unique matching commission is the normally named
`sol/luna_task_814_r07_targeted_grade2_streaming_join_v5.md`; that is the file
I read.  This is a clerical input-name defect, not an ambiguity about the
audited version.

The independently recomputed executable receipts exactly match Reply814:

| file | bytes | LF | CR | UTF-8 BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v5.py` | 121268 | 2566 | 0 | no | `2a4699de36570358e69ef851af4c9e4070c61fd9e9d51a9f537897af45960f97` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py` | 81530 | 1693 | 0 | no | `c05bbb7c89e3c33e124bab85a00d2c988c7451c1dead9c5cedc0dc770343df4c` |

Commission ledger:

1. `_parent_segment` now returns `(segment, base, index-base)`, and the real
   `_segment`/`_blob_row` endpoint fixture is present.
2. Both primal evaluators reverse the stored actor tuple and assert the
   registered noncommuting side; the adjoint extension convention is intact.
3. Caller-supplied raw data is rejected on a live owner, including through
   the internal worker.
4. P1 `origin`, ordered global `reductions`, and `scale` are compared with
   independently parsed P1 metadata.  Their contextual node attachment is
   incomplete, as described below.
5. Task554 origin/source/expression/reference-roster replay is wired into the
   orbit branch.  Again, the roster-to-attached-basis node equality is absent.
6. Checker companions are keyed by actual lead, and the first fixture lead is
   2.
7. Both cache records are complete and pass the ordinary validator before the
   row swap.  Actor and path rejection fixtures call the production
   validators.
8. `lift2` reuses `base["packed"]`; producer Task554 states no longer retain
   `body_raw` after parsing/authentication.

No physical-column generator, terminal opening, production run, GHA, git
operation, or mathematical claim was added.  Thus there is no substantive
scope broadening.  Reply814's historical statement about nine earlier command
invocations is not independently auditable from a durable log, but the final
three commands were reproduced in Section 6.

## 2. Segment and one-pass audit

For each valid node, `_parent_segment` scans the fixed eight-entry partition
and returns `local=node-base`.  The exact endpoint map is:

| segment | global nodes | rows | returned locals |
|---:|---:|---:|---:|
| 0 | 0–504 | 505 | 0–504 |
| 1 | 505–1007 | 503 | 0–502 |
| 2 | 1008–1510 | 503 | 0–502 |
| 3 | 1511–2013 | 503 | 0–502 |
| 4 | 2014–3522 | 1509 | 0–1508 |
| 5 | 3523–5034 | 1512 | 0–1511 |
| 6 | 5035–6546 | 1512 | 0–1511 |
| 7 | 6547–8058 | 1512 | 0–1511 |

`Presentation1._segment` returns that tuple unchanged.  `_precision_one`,
`basis`, and `actor_reduction` use its third component as the fixed-offset
row.  The fixture invokes the real `_segment` and `_blob_row` at the first and
last node of all eight segments, then rejects `local=rows` at the ordinary
shape gate.  It therefore detects the exact v4 segment-length substitution
and both endpoint off-by-one errors without using a production blob.

On a chronological producer sequence `lift2(0),...,lift2(8058)`, there is one
call site to `_instruction`.  Its owned instruction/cache handles never
reopen: it performs exactly 8,059 data-line reads, 8,059 sequential
36,288-byte row reads (292,444,992 cache bytes), and one EOF probe on each
stream.  `basis`, `basis_descriptor`, and `dag_root` do not reread either P1
stream.  The rolling predecessor and the two stream hashes advance once per
node.

Task554 demand access is direct-offset and decodes only the requested row.
The 2,014 old nodes require a lower row and a grade row, while the 6,045 new
nodes require one basis row.  Hence the exact demand count is

```text
2*2014 + 6045 = 10073 fixed-offset reads
```

or 67,011,332 packed bytes (39,591,212 old plus 27,420,120 new).  There is no
decoded full row family, P1 prefix scan, transitive ancestry expansion, or
quadratic/cubic closure on that path.

The checker performs exactly 8,059 instruction parses and 8,059 sequential
cache reads plus its two EOF probes.  For `K` connection lifts it then makes
`K` fixed seeks/reads, so the cache-row total is `8059+K`.  Its memoized
Task554 cost for distinct requested nodes is `2*D_old+D_new`, at most 10,073;
only compact receipts, not reconstructed dense rows, remain in that memo.

Reply814's counts are exact **demand-row counts**, but they are not the whole
filesystem-I/O count.  Both executables first make one complete hashing pass
over every listed Task554 durable receipt.  For each of the five HEAD and five
body JSON receipts, that outer pass is followed by `read_receipt`, which makes
another hash pass and then a materializing read: three complete traversals per
HEAD/body file.  More generally, `read_receipt` makes a hash pass followed by
`read_bytes` for P1/rho2 manifests and retained rho2 files.  This is bounded
linear authentication work, not a hidden P1 rescan, but future reports must
separate it from the 10,073 row-read count.

The reached producer state retains the current packed degree-two row, the
current dense/packed precision-one row, `O(N+E+A)` compact P1 metadata, and
the parsed Task554 metadata.  It no longer retains Task554 body raw bytes, and
`bytes(base["packed"])` does not repack the dense row.  Separately, launch
authentication retains all seven rho2 raw blobs as well as the decoded rho2
row even though the present `run_core` does not use them; the checker does the
same.  The cap is per durable file and `resident_bytes` is not used as an
aggregate resident-set check.  This is avoidable pre-existing linear memory
and double-read cost, not a regression or a violation of the commissioned P1
one-pass representation.

## 3. Actor/order and source-owner audit

For a stored word `(t1,t2)`, v518 (3.1) is the matrix product
`T[t1]T[t2]`.  With ordinary column-vector application, `T[t2]` must therefore
be applied first.  Producer `actor_word_apply` and checker `actor_word` both
iterate `reversed(exact_word)`, while leaving the serialized tuple and path in
registered left-to-right order.

The concrete fixture is decisive.  On `e0`, its `T[2]` fixes `e0` and then
`T[1]` sends it to `e1`, giving the asserted `[0,1,0,0]`.  The wrong order
gives `e2`.  Thus it proves the registered side, not just inequality.
For right extension `w -> w+t`,
`(T[w]T[t])^* = T[t]^*T[w]^*`; applying the appended transpose to the
already-built covector is consequently correct.  `dual_word_from_empty`
iterates the stored word forward in transpose space, which realizes the same
formula.  No erroneous second reversal was introduced.

The live raw ban is effective on all production routes.  Public
`connection_step(..., raw=...)` rejects before delegation whenever
`presentation` is live; the internal `_connection_step` repeats the guard.
`_fixture_connection_step` requires `presentation is None`.  The CLI
`run_core` constructs only a live `Presentation1`, so neither that private
helper nor the `None`-presentation synthetic fixture owner is reachable from
production.

The independent checker correctly derives P1 metadata from the authenticated
instruction stream and Task554 origins from the authenticated Task554 body.
It checks basis `origin`, ordered global reductions, scale, lead and both row
receipts.  In the orbit branch it also checks the full Task554 origin record,
origin id, lower character, source kind/data, ordered expression and
coefficients, source digest, exact ordered `(node,coefficient)` roster, the
outside projector character's own index/label pair, and the raw descriptor
digest.  It correctly does **not** identify the outside projector character
with the Task554 lower character.

There is nevertheless one relational hole, present in two call sites:

1. The connection branch calls `validate_source_basis` on
   `lift2["basis"]`, then independently checks
   `offer == lift2["node"]`.  It never requires
   `lift2["basis"]["node"] == lift2["node"]`.
2. The orbit branch strips each rich reference to `(ref.node,
   ref.coefficient)` and compares that exact roster with Task554.  It then
   validates `ref.basis`, but never requires
   `ref.basis.node == ref.node`.

`validate_source_basis` indexes independent metadata and reconstructs
Task554 precision one using the node self-reported by the basis.  Therefore a
producer can attach a completely valid basis receipt for another node; every
field added in v5 remains internally valid, while the connection/orbit edge
is no longer attached to its stated source basis.  The correct `dag_root` in
the connection descriptor does not repair this, because the checker compares
it separately and never equates its node with the basis node.

The current fixtures miss this adversary.  They mutate origin, reductions,
scale, or an inner basis field while retaining one node, so the foreign basis
is internally invalid.  The orbit fixture has only one P1 metadata entry.  A
decisive fixture must attach an independently valid node-1 basis to a node-0
connection/reference and reach the new contextual equality gate.

The remaining targeted checks are sound.  `CheckerConnection.companions` is
a dictionary keyed by actual lead, and the lead-2/dependent fixture exercises
that lookup.  The two cache rows are complete ordinary instruction records
and are validated in honest orientation before swapping only their packed
rows; producer fails at `lift2_cache_row_receipt`, checker rejects both swap
orientations at `lift2_row_binding`.  These fixtures intentionally mock the
stream wrapper but genuinely exercise the narrow lift2 row-binding gate.
Actor/path mutations invoke the actual ancestry validators and fail their
respective exact gates; they do not purport to exercise a physical terminal.

## 4. Honest terminal trace

No production parent was opened in this audit.  Statically, after a valid
launch, the minimal honest producer path is:

```text
run_core
  -> ForwardAncestryOwner.connection_descriptor(0)
  -> Presentation1.lift2(0)
  -> _instruction(0)
       [one instruction line; one 36,288-byte degree-two row]
  -> basis(0)
  -> _precision_one(0)
       [segment=0, base=0, local=0;
        one 1,514-byte lower row and one 18,144-byte grade row]
  -> physical_lift(0, lift)
  -> NOT_READY:implementation.physical_lift.occurrence_aggregation
```

Thus the first source/physical boundary is occurrence aggregation, not a
segment shape/address error.  Its attached accounting is one instruction
line, one cache row, one distinct Task554 reconstruction, one parsed/emitted
DAG node, and zero direct cache seeks.  This conclusion is conditional on the
already authenticated production parents, exactly as Reply814 states; the
bounded endpoint fixture is not represented as a production run.

Producer `member_replay` and `nonmember_receipt`, and checker
`member_coordinate_check` and `nonmember_check`, all unconditionally raise
`NOT_READY:implementation.physical_column_generator`.  The producer cannot
write a result because `run_core` stops earlier.  The checker may authenticate
parents and parse a claimed status, but both status branches stop before any
MEMBER/NONMEMBER acceptance.  Hence neither terminal is physically reachable
without implementing the missing generator and checker replay.

## 5. Independence and positive/negative safety

The checker imports neither producer nor a project arithmetic/result helper.
Its canonical JSON, packing, sparse maps, P1 stream replay, Task554 row replay,
origin construction, and companion transducer are separately implemented.
It does not use producer `dag_root` to obtain the repaired origin/reduction/
scale values.  The exception is not a shared helper but the contextual
basis-node omission above: two independently valid objects are checked
without checking the edge joining them.

No empty or capped search is promoted to NONMEMBER.  `NotReady` and
`UnknownResource` remain distinct nonterminal exit-2 reports; generic
rejection is not a negative mathematical conclusion.  The only executable
tiny NONMEMBER analogue is `bounded_nonmember_gate`, and all of its call sites
are inside `selftest`.  It requires nonempty columns, all five receipt
families, recomputed zero column pairings, and a nonzero rho2 pairing.

Fixture raw injection requires a `None` presentation and has no CLI route.
The row and actor/path fixtures likewise supply only local synthetic data;
the production MEMBER/NONMEMBER stubs cannot consume it.  Consequently the
current code is negative-safe and cannot accept a producer self-reported
terminal.  Conversely, `selftest=PASS` is only a bounded internal test: it is
neither an independent producer/checker agreement on a production artifact
nor Lean verification.

## 6. Bounded checks and performance

I ran exactly the three permitted commands.  All exited 0; compile output was
empty and both programs printed `selftest=PASS`, `verified=false`.
Observed wall times in this environment were:

| command | wall time |
|---|---:|
| `python -B -m py_compile ...v5.py ...check...v5.py` | 0.607 s |
| producer `--selftest` | 1.368 s |
| checker `--selftest` | 0.322 s |

The two `.pyc` artifacts deliberately created by `py_compile` were absent
before this audit and removed afterward.  I did not run an 8,059-row path,
open a production parent, generate a fixture artifact, or launch GHA.

No reached P1 path has avoidable superlinear growth.  The avoidable reached
costs are the authentication/materialization double reads, Task554 HEAD/body
triple reads, and retention of all rho2 blobs described in Section 2.  They
are linear constant-factor/resource-accounting issues.  The missing
contextual node gates are constant-time comparisons and do not alter the
one-pass/direct-offset bounds.

## 7. Verdict and exact narrow repair

The one-pass/direct-offset architecture and the repaired live boundary should
be retained.  Before beginning the physical-column generator, make exactly
these source-owner repairs:

1. In the connection source branch require
   `lift2.basis.node == lift2.node == connection.offer` before accepting the
   basis receipt.
2. In every orbit reference require `ref.basis.node == ref.node` before
   validating that basis against independent P1/Task554 data.
3. Add internally valid foreign-node substitution mutations for both
   contexts.  Mutating only fields of a same-node receipt is not a substitute.
4. Correct future I/O reporting to distinguish complete durable-file
   authentication/materialization from fixed-offset demand-row reads.  No
   representation redesign is needed.

Until items 1–3 are present, the code is not ready to build or open the
physical-column-generator successor, because that successor would make the
currently dormant source-substitution acceptance path load-bearing.  After
those finite gates, it is ready only for that next implementation stage, not
for a GHA production launch.

No actual rho2, grade-two MEMBER/NONMEMBER, A0, COMMON, compatible lift, fake,
or Ihara result is established or claimed.  No claim-ledger promotion is
warranted.

verified=false
VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS

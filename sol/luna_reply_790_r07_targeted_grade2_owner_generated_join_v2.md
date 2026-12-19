# Task790 v2 handoff

Implemented the owner-generated v2 boundary in the two authorized executables.
The launch now has exactly three independent parents: the fresh-rho2 payload,
the canonical P1 cache/instruction stream, and the immutable Task554
prepare/four-block source states.  The external inverse physical-row source
map has been removed.  A launch without the Task554 parent now stops at
`NOT_READY:parent.task554`.

## Implemented

- Versioned rho2 authentication accepts both the legacy `(v5 payload, v6
  checker)` dialect and the successor `(v6 payload, v7 checker)` dialect.
  The old dialect is not the only accepted future type; schema and marker
  pairs are selected as a complete tuple.
- Task554 run/attempt/head pins, five HEAD/body chains, canonical JSON, body
  digests, origin roster, seed reductions, all four actor-transition streams,
  prior-only DAGs, leads/scales and EOF are authenticated independently in
  producer and checker.
- `Presentation1` provides forward `basis`, `seed_reduction`,
  `actor_reduction`, flat topological literal-DAG and typed origin
  descriptors.  `basis` reconstructs the exact 96,776-trit precision-one
  source row from the authenticated Task554 blobs; it does not confuse that
  row with the 145,152-trit degree-two cache row.  It never infers a source
  descriptor from a physical row.  Task554 durable blobs are authenticated
  by streaming receipts and reopened one packed row at a time, rather than
  retained as a resident family-wide byte copy.
- `ForwardAncestryOwner` emits typed connection and orbit descriptors.  The
  lower-first `connection_step` streams increasing offers and records both
  dependent nonzero and dependent zero companions.  Physical echelon
  insertion keeps raw descriptor, ordered prior reductions, actual lead and
  normalization scale separate from the normalized pivot.
- Packed GF(3) arithmetic, occurrence-first sparse maps, mechanically derived
  adjoints, actor-word order/right extension, canonical separator, finite
  CEGAR transitions, lower/auxiliary defect gate and MEMBER/NONMEMBER EOF
  receipts are implemented with bounded live fixtures.  The checker repeats
  these structural checks without importing the producer or a project helper.

## Bounded checks

```text
python -B search/d972_r07_targeted_grade2_owner_generated_join_v2.py --selftest
PASS (15 producer fixture receipts; verified=false)

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v2.py --selftest
PASS (9 independent checker fixtures; verified=false)

python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v2.py search/check_d972_r07_targeted_grade2_owner_generated_join_v2.py
PASS
```

No production run, GHA dispatch, git operation or large local computation was
performed.

## First live boundary and verdict

After successful parent authentication, the live owner path reaches
`Presentation1.basis(0)` and enters `lift2(0)`.  The currently authenticated
P1 instruction schema contains no precision-two source-row field or frozen
degree-two evaluator.  The owner therefore stops before any physical map,
defect scan, separator decision or terminal claim:

`NOT_READY:implementation.lift2.source_precision2_replay`

No MEMBER, NONMEMBER, COMMON, fake or Ihara conclusion is emitted;
`verified=false`.

## Byte receipts

All files are LF-only and have no BOM.

```text
search/d972_r07_targeted_grade2_owner_generated_join_v2.py
bytes 108168; LF 2295; CR 0
sha256 59b6bdfec84dc1e1cc52ef1c89a5191040527ecc585a871404cc3d48b5870b75

search/check_d972_r07_targeted_grade2_owner_generated_join_v2.py
bytes 57309; LF 1191; CR 0
sha256 e079952fd8718b8df7be349236585563ba651ccdcfd371d7d6d71f203adf780e

sol/luna_reply_790_r07_targeted_grade2_owner_generated_join_v2.md
bytes 3882; LF 84; CR 0
self-receipt: compute externally after installation (self-referential hash)
```

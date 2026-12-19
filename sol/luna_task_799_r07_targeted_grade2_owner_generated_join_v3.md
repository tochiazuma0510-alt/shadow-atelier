# Luna Task799 — targeted grade-two owner-generated join v3

Role: Luna implementation/calculation support. Process every numbered section
below, first to last. Do not run production/GHA, commit, push, or perform a
large local calculation. Create only the two versioned executables and the
commissioned reply named below.

## 1. Read the exact boundary

Read in full:

- `sol/luna_reply_790_r07_targeted_grade2_owner_generated_join_v2.md`
- `sol/proof_r07_canonical_p1_dag_degree2_lift_v483.md`
- `search/d972_r07_targeted_grade2_owner_generated_join_v2.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v2.py`

V483 Section 4 fixes each authenticated `degree2.cache.bin` row as the
145,152-trit, 36,288-byte source degree-two lift component. It is not a
physical row and is not missing. `Presentation1.basis(node)` independently
reconstructs the 96,776-trit precision-one truncation from Task554. The v2
`NOT_READY:implementation.lift2.source_precision2_replay` is therefore a
consumer wiring/type error, not permission to invent a field or inverse map.

## 2. Implement the narrow v3 composition

Create:

- `search/d972_r07_targeted_grade2_owner_generated_join_v3.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py`

Starting from v2, make `Presentation1.lift2(node)` consume the exact raw
36,288-byte cache row already returned/authenticated beside that node's P1
instruction, while using `Presentation1.basis(node)["packed"]` as the
separate precision-one truncation receipt. Bind the cache bytes to the
instruction's `offset`, `length`, `row_receipt`, `p1_sha256`, predecessor and
ancestry exactly as the existing parent authentication requires. Preserve
the existing sequential/topological order and do not decode or retain the
whole 8,059-row cache.

The resulting typed record must keep these distinct:

1. source degree-two component: 145,152 trits / 36,288 packed bytes from P1;
2. source precision-one truncation: 96,776 trits reconstructed from Task554;
3. literal P1 DAG/origin/reduction ancestry; and
4. later physical evaluation/defect data.

Do not concatenate these two source grades unless an already authenticated
downstream interface explicitly requires it. Do not infer either one from a
physical row. Do not add a new search, inverse physical map, guessed zero,
or unauthenticated `lift2` payload.

## 3. Independent checker

Make the v3 checker repeat the raw-cache binding and Task554 precision-one
reconstruction independently; it must not import producer/project helpers.
Add bounded fixtures that accept the honest distinct pair and reject at least
cache-byte mutation, cache row swap/offset mutation, Task554 precision-one
mutation, wrong width, and an attempt to substitute one grade for the other.

## 4. Preserve the downstream boundary

After the repair, run only bounded selftests and a bounded live-prefix probe
(one or a few nodes) sufficient to report the first *new* honest stop. Do not
claim MEMBER/NONMEMBER unless the complete pre-registered finite universe and
EOF were actually consumed. Preserve `UNKNOWN_RESOURCE` and `NOT_READY` as
first-class outcomes. No fresh-rho2, A0, COMMON, compatible lift, fake, or
Ihara claim is authorized.

## 5. Performance and scope

Use streaming/random access to at most the needed packed rows. Reject any
design that materializes the 292,444,992-byte P1 cache, the Task554 family,
or all decoded rows in RAM. Do not add full-history copying or a production
selftest. Preserve v2's parent independence and removal of the old inverse
physical-row join.

## 6. Checks and reply

Run `py_compile` and both bounded `--selftest` paths, plus the bounded prefix
probe if inputs are locally available. Reply in
`sol/luna_reply_799_r07_targeted_grade2_owner_generated_join_v3.md` with:

- exact implemented type bridge and first new live boundary;
- bounded check commands/results;
- resident-memory/call-schedule statement;
- byte/LF/CR/BOM/SHA-256 receipts for both executables;
- explicit `verified=false` and exact nonclaims.

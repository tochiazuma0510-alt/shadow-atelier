# Task799 — targeted grade-two owner-generated join v3

Status: `READY_FOR_HOSTILE_REAUDIT`

## Implemented bridge

Starting from v2, `Presentation1.lift2(node)` now has no caller-supplied
`degree2` argument. It reads the exact packed row returned with the node's
authenticated P1 instruction and decodes only that row:

- `source_degree2`: 145,152 trits / 36,288 packed bytes, with cache offset,
  length and row-receipt SHA-256;
- `source_precision1`: the separate 96,776-trit row reconstructed by
  `Presentation1.basis(node)` from Task554, with its packed receipt and
  `p1_sha256` binding;
- `literal`: the P1 basis descriptor, flat literal DAG, origin and reductions;
- `physical`: `None` until later physical evaluation supplies `(ell,g)`.

The bridge explicitly checks the instruction offset/length, row receipt,
`p1_sha256`, and the instruction predecessor/ancestry (the latter two are
authenticated by `_instruction`). The descriptor also carries the complete
instruction receipt metadata. The two source grades are never concatenated,
inferred from a physical row, or accepted from an unauthenticated payload.
The sequential `node == _last_lift_node + 1` condition remains in force.

The independent checker adds `p1_instruction_row`, `validate_lift2_source`,
and `validate_live_lift2`. It reopens only the requested packed cache row,
rechecks offset/length/row SHA, recomputes the Task554 precision-one row,
checks `p1_sha256`, and recomputes predecessor/ancestry. It has no import edge
to the producer or a project arithmetic helper. Connection descriptors are
checked against this independently rebuilt typed bridge.

## First new boundary

The target P1/Task554 launch inputs were not locally available, so no live
prefix probe was run. The bounded owner path is nevertheless wired so that,
after node 0 consumes both source grades, it reaches the next honest missing
datum:

`NOT_READY:implementation.physical_lift.occurrence_aggregation`

This is a boundary report, not a live MEMBER/NONMEMBER result. No complete
8,059-row physical replay or terminal claim was attempted.

## Bounded checks

```text
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v3.py search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v3.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py --selftest
```

All passed. Producer selftest includes `lift2_distinct_grades`,
`lift2_cache_binding`, `lift2_cache_row_swap`, `lift2_offset_mutation`,
`lift2_precision1_mutation`, and `lift2_grade_substitution`. Checker selftest
additionally includes `lift2_wrong_width`; every listed case passed.
Both outputs report `verified=false`.

## Memory and schedule

The P1 cache is read as a stream/random-access row of 36,288 bytes; no
292,444,992-byte cache or decoded 8,059-row family is materialized. Task554
source blobs are reopened one packed row at a time. The topological order and
existing parent authentication remain unchanged; no inverse physical-row
join, new search, or production selftest was added.

## Byte receipts

Both executables are LF-only, CR count zero, and have no UTF-8 BOM.

| file | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v3.py` | 111,809 | 2,383 | 0 | false | `db904f11866b1486ac05f77d174ec4071718f32f39d7f35ed6d779019a690b0c` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v3.py` | 66,076 | 1,383 | 0 | false | `2137b956c847ac199d68b7844ecaabd3f5dc2d2c039d0fe9a56a43686b2b75c7` |

No fresh-rho2, A0, COMMON, compatible-lift, fake, or Ihara claim is made;
`verified=false`.

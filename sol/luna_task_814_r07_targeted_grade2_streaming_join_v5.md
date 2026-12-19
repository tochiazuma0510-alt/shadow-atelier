# Task 814 — targeted grade-two streaming join v5 finite repair

Role: Luna implementation/finite-check worker.  This is a narrow repair of
Task806/v4 after the full hostile verdict in
`sol/sol_reply_810_audit_r07_targeted_grade2_streaming_join_v4.md`.
Do not redesign the one-pass/direct-offset representation, implement the
physical column generator, launch GHA, or broaden the roster.

Read in full, first to last:

1. `sol/sol_reply_810_audit_r07_targeted_grade2_streaming_join_v4.md`
2. `sol/luna_reply_806_r07_targeted_grade2_streaming_join_v4.md`
3. `sol/proof_r07_targeted_grade2_direct_relative_literal_compiler_v518.md`
4. `search/d972_r07_targeted_grade2_owner_generated_join_v4.py`
5. `search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py`

Write only these new versioned files:

- `search/d972_r07_targeted_grade2_owner_generated_join_v5.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py`
- `sol/luna_reply_814_r07_targeted_grade2_streaming_join_v5.md`

The v5 producer/checker must retain v4's streaming asymptotics and repair
all, but only, the reached defects from Task810:

1. `_parent_segment` / `Presentation1._segment` must return or derive the
   true segment-local index `node-base`, not the segment length.  Add bounded
   live-style fixtures for the first and last node of each of the eight
   segments.  The fixtures must exercise real `_segment` addressing and the
   local-row range gate, without loading production blobs.
2. Implement v518 (3.1)--(3.2) exactly.  A serialized primal tuple
   `(t1,...,tm)` remains in registered left-to-right order, while evaluation
   by ordinary `SparseMap.forward` / `sparse_forward` must iterate it in the
   order which computes `T[t1]...T[tm]v`.  Keep the adjoint right-extension
   convention unchanged.  Both producer and checker selftests must use
   concrete noncommuting maps and assert the registered expected side, not
   merely inequality of the two orders.
3. On a live `ForwardAncestryOwner` with `presentation is not None`, reject
   any caller-supplied `connection_step(..., raw=...)`.  Synthetic raw
   injection may exist only behind an unmistakable fixture-only helper/path.
4. In the independent checker, compare each producer source-basis
   `origin`, exact ordered global `reductions`, and `scale` against the
   compact metadata independently parsed from the P1 instruction stream.
   Do not trust a producer `dag_root` as the source of those values.
5. Wire `task554_origin_descriptor` into every orbit validation.  Compare
   the exact origin id/character/source expression/coefficients and exact
   ordered `referenced_p1` roster with the independently authenticated
   Task554 origin.  Then validate the referenced basis receipts.
6. Store checker connection companions by actual lead (explicit dictionary
   or lead-to-pivot map), rather than indexing a pivot-ordered list by lead.
   Add a bounded fixture whose first pivot lead is nonzero.
7. Strengthen the two-row cache-position swap fixture: both records must be
   complete and valid under the ordinary instruction validator before the
   swap; honest order passes, row-only swap with records fixed fails at the
   intended row-binding gate.  Add rejecting actor/path mutation fixtures
   on both producer and checker sides.
8. Apply only the two audited constant-factor cleanups: reuse
   `base["packed"]` instead of repacking `base["row"]`, and cease retaining
   unused `body_raw` after its canonical authentication.  Do not introduce
   another cache or framework.

Production MEMBER and NONMEMBER must remain hard-stopped at
`NOT_READY:implementation.physical_column_generator`.  After the repairs, an
honest minimal `run_core` path must first reach the currently intended
occurrence/physical-column boundary, not a shape/address failure.  Do not
claim an actual rho2, grade-two result, A0, COMMON, compatible lift, fake, or
Ihara result.

Run only bounded local checks:

```text
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v5.py search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v5.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py --selftest
```

Do not run the 8,059-row production path locally.  Report exact bytes, LF/CR,
SHA-256, every mutation/fixture result, the first honest terminal boundary,
and the retained exact I/O/work bounds.  End with one explicit readiness
line for hostile audit; do not self-promote to cross-checked/verified.

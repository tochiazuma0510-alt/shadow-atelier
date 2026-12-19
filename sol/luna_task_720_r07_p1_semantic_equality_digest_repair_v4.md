# Luna Task720 - P1 semantic producer v4 equality-digest repair

## Scope

Repair one finite Task715 finding only. Do not redesign arithmetic, touch the
independent checker, run real Task554 artifacts, run GHA, or perform git.

Read in full:

- `sol/luna_task_715_r07_p1_semantic_exact_pin_repair_v3.md`
- `sol/luna_reply_715_r07_p1_semantic_exact_pin_repair_v3.md`
- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v3.py`

Create without overwriting v3:

- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v4.py`
- `sol/luna_reply_720_r07_p1_semantic_equality_digest_repair_v4.md`

## Exact correction

Task715 correctly pinned all four record/lower/lifted triples, but the task
mistakenly called

```text
42d64690bf042a0b1e5f67fb6f0908855c74fef1cf43def4bc666a90ac8bf77e
```

their canonical-list SHA-256. Under the producer's actual `canonical()`
function (`sort_keys=True`, separators `(',',':')`, ASCII, one final LF), the
exact digest of `list(EQUALITY_RECORDS)` is instead

```text
99da0c4a42a0c747cde28cd91797d7c655d797c27f8f78a7423142bf56bc5dbf
```

This was remeasured directly by the parent from the four immutable triples.

In v4:

1. replace only the erroneous equality aggregate constant by the exact
   `99da...5dbf` value;
2. make the production prepare path and the production join validator require
   `sha(canonical(equality_receipts)) == EQUALITY_SHA` in addition to the four
   existing literal record pins; do not merely emit/trust a free literal;
3. add a live fixture showing that a changed record plus a recomputed aggregate
   is rejected, and a separate fixture showing that the four exact records with
   any noncanonical aggregate literal are rejected;
4. preserve every Task711 and Task715 repair, all schemas/counts/claims and all
   arithmetic unchanged.

Run only py_compile, bounded selftest, and bounded CLI fixtures. The v4/v3
semantic diff must be exactly this aggregate correction and its live checks.

Reply with exact files/bytes/LF/final-LF/SHA-256, exact diff summary,
commands/results/rejection count, `REAL_TASK554_REPLAY=DEFERRED_TO_GHA`, and
`verified=false`.

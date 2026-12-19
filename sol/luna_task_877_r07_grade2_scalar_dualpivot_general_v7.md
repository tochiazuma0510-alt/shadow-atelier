# Luna Task 877 -- grade-two scalar v15 general DualPivot repair

You are Luna. Read completely:

- `sol/sol_reply_867_audit_r07_grade2_scalar_live_owner_v6.md`;
- `sol/luna_reply_865_r07_grade2_scalar_live_owner_v6.md`;
- the complete v14 producer/checker;
- v474 and `sol/proof_r07_grade2_joined_scalar_violation_receipts_v534.md`.

Repair only Task867 Gate 3. Preserve without redesign the six passing gates:
registered seeds, current-S streaming, RawDual child joins, both scalar
terminals, Task712 envelope, completed-truncation classification and one-pass
P1 scalar loop. Do not implement the physical materializer, CEGAR driver,
workflow or production run; do not use git/GHA/credentials or open the 641 MB
artifact.

Create only:

1. `search/d972_r07_targeted_grade2_owner_generated_join_v15.py`;
2. `search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py`;
3. `sol/luna_reply_877_r07_grade2_scalar_dualpivot_general_v7.md`.

## General DualPivot parent and replay

Replace the hard-coded empty/first-pivot restriction by an authenticated,
file-backed prior normalized-dual state for the same separator generation and
character. Its manifest must bind:

- separator generation/S head/lambda, character and exact width 36,288;
- `rank_before`, normalized packed-row file receipt and exact row count;
- an ordered pivot-record stream with pivot id, unique lead, normalized-row
  offset/digest, raw-dual/origin identity and a rolling head;
- exact EOF and no extra/missing files.

Do not retain all prior dense rows. Authenticate/stream the record/file roster
and use positioned reads into one reusable 9,072-byte pivot buffer.

For the offered final RawDual, independently replay its declared
`prior_pivot_coefficients` in order. At each step require the named pivot id
and lead to be currently applicable, derive the clearing scalar from the
current remainder (do not trust a supplied scalar), apply it, and compare it
with the declared coefficient. After the listed reductions require that no
registered prior lead remains nonzero. Then recompute:

```text
remainder, first new lead, raw leading scalar,
normalization scale, normalized row,
insertion_id=rank_before, dual_rank_after=rank_before+1.
```

Bind the prior-state head and resulting next-state head in DualPivot. An
all-zero remainder is dependent and cannot be serialized as an accepted
DualPivot. The rank-zero/first-pivot case remains one legal specialization,
not the only accepted case.

The producer and checker must implement the reduction independently; neither
may import the other's executable helper or trust a caller-supplied
remainder/normalized row.

## Bounded public-path tests

Keep every v14 release test. Add a public scalar run/check whose prior state
has at least two nontrivial normalized pivots and whose final raw q requires a
nonempty reduction before adding pivot id 2/rank 3. Include a raw-leading
scalar two case. Through the ordinary validator, separately reseal and reject:

1. a prior normalized row with coherent file/manifest digests but stale
   pivot digest/head;
2. wrong prior pivot id/order/lead;
3. wrong declared clearing coefficient;
4. wrong recomputed remainder, new lead or raw leading scalar;
5. wrong normalization scale/normalized row;
6. wrong rank_before, insertion id, rank_after or next-state head;
7. a dependent all-zero remainder claimed as a pivot; and
8. a prior state from another separator generation, character or lambda.

Also retain the Task867 false-child-digest and unrelated-zero-pivot attacks.
Fixtures must reach the same public `--scalar-run`/`--scalar-check` validators
as production. Use external temp/pycache only.

Report exact command results, general-pivot counters, one-pass/extra-open
regression, memory behavior and final byte/LF/SHA receipts. End with either

```text
R07_GRADE2_SCALAR_GENERAL_DUALPIVOT_V7_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. Preserve all actual grade2/A0/COMMON/cofinal/
fake/Ihara/cross_checked/verified claims as false/not decided.

# Luna Task 851 — A4 v9 direct production repair (no wrapper fixtures)

## Objective and strict boundary

You are Luna.  Read these files completely before editing:

- `sol/sol_reply_849_reaudit_r07_a4_reached_production_paths_v8.md`;
- `search/d972_r07_word_independent_successor_kernel_v31.py`;
- `crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py`;
- the failed v33/v43 pair, only to understand what must **not** be repeated.

Repair exactly the five production blockers in Task849 while retaining its two
passed gates.  This time make direct versioned derivatives of the full v31 and
v41 production owners.  Do not implement the repair as a small monkey-patching
wrapper, do not replace a production callable by a toy dictionary function,
and do not assign success counters after an inherited call.

Create only:

1. `search/d972_r07_word_independent_successor_kernel_v34.py`;
2. `crosscheck/check_d972_r07_word_independent_successor_kernel_v44.py`;
3. `search/d972_r07_word_independent_successor_kernel_gha_driver_v56.g`;
4. `sol/luna_reply_851_r07_a4_direct_production_repair_v9.md`.

Do not open the 841,367,330-byte production archive, use git/GHA/credentials,
or add unrelated hardening.  A fixture does not advance A4.

## Required direct repairs

### 1. Two independent bridge streams

The producer must serialize the complete ordinary record/event/dual stream and
the complete physical replay stream independently, through two different live
owners.  Each side incrementally emits `(count, head)` for all three kinds
using an injective canonical body containing kind plus the exact allowed key
set and all fields.  The no-progress relation may carry both sealed summaries,
but the checker must reconstruct the ordinary summary from ordinary authority
and the physical summary from the physical shard replay; it must not rehash a
stream copied from the relation.  Compare the three count/head pairs while
also retaining each side's native digest triplet.  A mutation of one physical
item, resealed under its native convention, must be rejected.

### 2. Production terminal schemas, not equal toy schemas

Do not demand that the compact ordinary binding and full physical
`terminal_body` have identical key sets: they are different schemas.  Define
an explicit terminal bridge view for each actual production kind.

- For `MEMBER`, validate the compact ordinary record exactly in its true
  `{schema,query_id,rank,row_digest,terminal}` dialect, validate the full
  physical body with its true key set, and bind every load-bearing physical
  field including `coefficients`, `boundary_Q`, and `K_coefficients` to the
  corresponding independently reconstructed result/authority value.
- For `ZERO_CORRELATION/K_RANK_RISE`, use the actual production fields
  (`remainder`, `normalization_scale`, `Q`, `c`, `B_coefficients`, candidate
  and correlation data, plus all other exact fields in that terminal
  dialect), with exact key-set checking and independent recomputation.

Reject resealed mutations of `coefficients`, `boundary_Q`, `K_coefficients`,
every extra key, and every missing key.  Preserve and genuinely reach the
raw-scale-2/stored-scale-1 path.

### 3. One actual O(B) traversal

Remove/suppress the inherited `pure_boundary_roster` construction before it
runs.  The real `_actual_result_v34` path must perform exactly one packed B
row metadata traversal and retain one O(B) metadata roster, one packed owner,
and no combined dense map.  Do not call the old full result and scan B again.
Instrumentation must increment at the actual row read/hash site.  The bounded
fixture must enter the same `_actual_result_v34` body with a tiny authority;
it may inject small source data at the reader boundary, but not replace the
outer result callable.

### 4. K-free real RESOURCE route

Install the K-free validator on the actual `UNKNOWN_RESOURCE` route.  After a
completed real `ZERO_CORRELATION/K_RANK_RISE`, advance the virtual rank on the
same replay object queried later, but do not call `add_terminal`, construct K,
run K reduction, or serialize K.  Instrument the true K construction boundary
and require zero calls during RESOURCE validation.  The tiny fixture must go
through `_validate_terminal_v44 -> _validate_resource_v44` (or the exact
renamed production chain), not call a private helper directly.

### 5. Independent nonempty-K positive route

Keep production signatures compatible with the real `Authority` object.
The positive fixture must enter the exact candidate-reduction,
`_positive_result_v44`, and `_compare_kernel_v44` callables used by `main`.
The checker must independently rebuild a nonempty K recurrence from ordinary
authority, including a genuine scale-two owner, and compare all v41 full
closure invariants.  Do not call the same toy function twice or compare a
four-field surrogate.  Counters increment inside the three real callables.

## Retained gates and performance

Keep unchanged and passing:

- authenticated row-27 origin and arbitrary row-28 continuation;
- genuine sequential EOF publish/reload.

Do not add a second B scan, full archive copy, full K build on RESOURCE, or a
new generic serializer.  In the reply state any remaining unavoidable O(B)
passes and live owners precisely.

## Bounded execution

Use repository-external pycache/output only.  Run the v34/v44 bounded fixtures,
generate the v56 shell into a repository-external temp directory, and run
`bash -n`.  The fixtures must report their counters as observed production
entries.  If a tiny fixture cannot honestly reach a required production
method, report that blocker instead of printing PASS.

The reply must include commands/exits, counters, byte/LF/CR/BOM/SHA receipts,
and no-index diff accounting.  Preserve:

```text
A4=1/3 THROUGH ROW26
SAFE_TO_DISPATCH_GHA=no until independent Sol(max) audit
verified=false
COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
```

End with `A4_DIRECT_PRODUCTION_REPAIR_V9_IMPLEMENTED_AUDIT_REQUIRED` or the
first honest blocker.


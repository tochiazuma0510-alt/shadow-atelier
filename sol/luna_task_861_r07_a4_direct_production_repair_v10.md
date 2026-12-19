# Luna Task 861 -- narrow A4 v10 repair after hostile audit

## Objective and boundary

You are Luna. Read completely:

- `sol/sol_reply_859_audit_r07_a4_direct_production_repair_v9.md`;
- `search/d972_r07_word_independent_successor_kernel_v34.py`;
- `crosscheck/check_d972_r07_word_independent_successor_kernel_v44.py`;
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v56.g`.

Repair exactly the four failed Task859 gates. Preserve the accepted one-pass
O(B) traversal, authenticated row-27 origin / arbitrary row-28 continuation,
and genuine sequential EOF publish/reload. Do not redesign the algorithm, add
generic audit infrastructure, prepare a workflow, run production/GHA, touch
git/credentials, or open the 841 MB archive.

Create only:

1. `search/d972_r07_word_independent_successor_kernel_v35.py`;
2. `crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py`;
3. `search/d972_r07_word_independent_successor_kernel_gha_driver_v57.g`;
4. `sol/luna_reply_861_r07_a4_direct_production_repair_v10.md`.

## Required repairs

### 1. Independent ordinary/physical bridge streams

- Use one byte-exact recurrence on producer and checker, specified in the
  receipt schema and covered by a one-item known-answer test.
- Derive the physical chronology at the physical origin, base, local, and
  terminal replay sites. It must not be seeded from, copied from, or
  suffix-read out of the ordinary oracle.
- Initialize each stream with its correctly typed and sealed seed.
- At the exact relation join, compare all three per-kind `(count, head)` pairs
  between ordinary and physical streams. A resealed unequal-stream mutation
  must fail through the public validator actually used by `main`.

### 2. Typed MEMBER and ZERO terminal bridge views

- Match the exact production ZERO dialect: do not require `row_digest` when
  the pinned generated ZERO record does not contain it.
- Independently derive the expected physical MEMBER/ZERO terminal body from
  physical replay authority. Never use producer-controlled
  `ordinary_terminal_bodies` (or an equivalent copied map) as checker truth.
- Bind every load-bearing MEMBER and ZERO field, including resumed terminals:
  coefficients, `boundary_Q`, `K_coefficients`, ranks and ZERO arithmetic
  fields as applicable.
- Resealing an empty or forged coefficient map on the producer side must be
  rejected by the real terminal validator.

### 3. K-free real RESOURCE route

- Capture the original local-shard callable before installation and make the
  new wrapper call that captured original. No self-recursive lookup through a
  patched global is allowed.
- The RESOURCE fixture must enter the installed public chain
  `_validate_terminal_*_route -> _validate_resource_* ->
  _validate_physical_*`. It must not stub or replace the physical validator,
  nor call the virtual transition separately as a substitute.
- Exercise a nonempty local shard and prove by counters that the real chain is
  reached while constructing or materializing no K object.

### 4. Independent nonempty-K positive production path

- Exercise the nonfixture production positive branch using only a bounded
  authority/reader seam. Reach the actual candidate reduction,
  `_positive_result_*`, and `_compare_kernel_*` callables used by `main`.
- Construct producer/source and checker results independently. Do not copy the
  checker kernel/closure/basis into the producer and do not use one shared
  fixture helper as both authorities.
- Retain and test the genuine raw-scale-2 / stored-scale-1 subcase.

## Retained gates and resource discipline

- Re-run the retained row-27/row-28 and EOF tests through the public paths.
- Preserve exactly one actual O(B) metadata traversal and one packed owner;
  no dense boundary copy, second B scan, eager closure, or per-row reopen.
- Fixtures must demonstrate the installed production callable graph, not a
  fixture-only result branch or monkey-patched validator.
- The v57 driver may prepare the same external production command contract as
  v56 with exact new source pins, but must not claim that running the GAP
  driver itself executed production.

Run external-pycache compilation and bounded producer/checker fixtures. Report
exact commands, counters, byte/LF/SHA-256 receipts, and source-patch pins. End
with either

```text
R07_A4_DIRECT_PRODUCTION_REPAIR_V10_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. Keep the claims:

```text
A4=1/3 THROUGH ROW26
SAFE_TO_DISPATCH_GHA=no until independent Sol audit
COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

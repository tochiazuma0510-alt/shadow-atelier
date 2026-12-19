# Luna Task 865 -- narrow grade-two scalar v14 repair

## Objective and boundary

You are Luna. Read completely:

- `sol/sol_reply_863_audit_r07_grade2_scalar_live_owner_v5.md`;
- `sol/luna_task_860_r07_grade2_scalar_live_owner_v5.md`;
- the v13 producer/checker;
- the registered seed implementation in
  `search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py`;
- v533/v534.

Repair only the in-scope Task863 failures. Preserve the accepted one-pass
cache loop (one pass, zero Task554/cache reopens, no `Presentation1.lift2` or
dense defect matrix), public production/fixture dimension separation, and the
repaired EOF raw-dual join. Do not implement the physical materializer,
current-S pivot owner, full CEGAR driver, workflow, production run, generic
audit framework or unrelated hardening. Do not use git/GHA/credentials or
open the 641 MB artifact.

Create only:

1. `search/d972_r07_targeted_grade2_owner_generated_join_v14.py`;
2. `search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py`;
3. `sol/luna_reply_865_r07_grade2_scalar_live_owner_v6.md`.

## Required repairs

### 1. Replace the fake 44-seed arithmetic

- Delete the coordinate-sampling formula and fixture-zero shortcut.
- Producer and checker must independently implement the registered affine-Fox
  `qnorm -> evaluate_seed -> character full_project` degree-two seed row,
  using authenticated immutable words/context inputs and the exact coordinate
  order of the accepted prebuild checker. Shared immutable data are allowed;
  no shared executable seed helper or import of one side by the other.
- Pair the raw q against those 44 actual projected direct rows. A bounded
  basis-covector test must reproduce Task863's discriminator at zero-based
  seed 2, character 0, q=e_0: registered value `2`, not `0`.
- Cross-compare all 44 bounded actual seed rows/values against the registered
  prebuild semantics, while keeping the two implementations independent.

### 2. Stream the separator parent and add the missing mutations

- Read the current-S packed file row by row; update/check its rolling head and
  `lambda(S_i)=0` without retaining all 48,384-coordinate dense rows.
- Preserve exact generation/rank/width/order/rho2 and `lambda(rho2)=1` joins.
- Through the real public validator, reject separately resealed S-row, S-head,
  generation, lambda and rho2 mutations. Do not substitute an unresealed file
  receipt corruption for these five tests.

### 3. Close every RawDual child and DualPivot edge

- For each of the four scalar child edges require its word node to be exactly
  `(final_raw_parent, appended_actor)` and require the authenticated q-file
  receipt SHA to equal the child's declared `raw_q_packed_sha256`, in addition
  to the existing parent/order/table/predecessor checks.
- Reject Task863's resealed false-child-digest attack with the q bytes left
  unchanged.
- Independently replay the separate DualPivot reduction: prior pivot
  coefficients, remainder, current lead, raw leading scalar, scale,
  normalized q, insertion id and rank transition. Do not accept an unrelated
  all-zero normalized row merely because its file digest is self-consistent.

### 4. Accept both legal scalar terminal dialects

- Keep the exact ScalarEOF joins.
- In the checker result/report branch, dispatch by exact terminal schema.
  `ScalarEOF` uses its `origins`; `Violation` uses its `origin_id`,
  origin-kind fields, nonzero scalar, word-node and scalar-prefix joins.
- A genuine first-origin Violation produced by the public producer must pass
  the public independent checker. Keep the wrong-RawDual EOF attack rejected.

### 5. Authenticate full Task712 receipt semantics

- Bind the workflow's declared checker-result SHA to the actual canonical
  checker-result bytes and pin/compare the actual workflow/checker file
  receipts.
- Enforce every exact semantic field and value used by the accepted Task712
  envelope, including entry counts, entries checked, source/destination
  dimensions, map roster/order/directions, status/marker and both
  `verified=false` fields. Keep the existing exact selected-table body,
  footer/count/dimension/encoding/kind/slot and transpose checks.
- Reject the precise Task863 mutations: workflow `entry_count=0`, wrong
  checker-result SHA and `verified=true`; checker `entries_checked=0`, false
  `{P:1,V_a:1}` dimensions and `verified=true`, even when canonically
  rewritten/resealed.

### 6. Correct completed-truncation classification

- A short or malformed cache/instruction whose authenticated manifest claims
  the completed declared row count and EOF is `REJECTED`, not
  `UNKNOWN_RESOURCE`. Reserve `UNKNOWN_RESOURCE` for a genuine OS/resource
  interruption of an otherwise valid resumable prefix.
- Producer and checker must agree on the coherently resealed 15/16 completed
  cache probe: both reject it. Preserve honest production counts
  8,059/32,280 and bounded fixture counts 16/108.

## Bounded release tests

Use only external pycache/temp data. Re-run compile, producer/checker
selftests, both Task712 smokes, public zero/EOF run+check, public genuine
Violation run+check, all five separator mutations, child-q and DualPivot
mutations, Task712 semantic mutations, wrong-RawDual EOF and completed-cache
truncation. Fixtures must reach the public validators used by production.

Report exact commands/counters, measured one-pass throughput, extra-open
count and byte/LF/SHA-256 receipts. End with either

```text
R07_GRADE2_SCALAR_LIVE_OWNER_V6_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. Preserve:

```text
ACTUAL_GRADE2_SCALAR_RUN=false
cross_checked=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

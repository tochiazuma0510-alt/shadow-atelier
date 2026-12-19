# Luna Task 853 — repair and release the actual P1 physical connection v3

## Role and objective

You are Luna.  Read completely:

- `sol/proof_r07_actual_p1_physical_connection_adapter_v530.md`;
- `sol/proof_r07_canonical_connection_finite_release_normal_form_v492.md`;
- `sol/proof_r07_p1_physical_connection_bundle_and_resume_v532.md`;
- `sol/luna_task_841_r07_actual_p1_physical_connection_v2.md`;
- `sol/sol_reply_848_audit_r07_actual_p1_physical_connection_v2.md`;
- all three v2 implementation files;
- the audited P1-v10 producer and v9 workflow now used by run 33851744070.

Repair exactly Task848's load-bearing release failures.  Preserve its ruling
that the packed v492 recurrence itself is correct.  Do not redesign the
mathematics, add unrelated audit code, run production/GHA, or use git or
credentials.

Create only:

1. `search/d972_r07_canonical_p1_physical_connection_v3.py`;
2. `search/check_d972_r07_canonical_p1_physical_connection_v3.py`;
3. `.github/workflows/d972-r07-canonical-p1-physical-connection-v3.yml`;
4. `sol/luna_reply_853_r07_actual_p1_physical_connection_v3.md`.

## 1. Reach node zero and bind real authorities

- Fresh mode must own creation of a nonexistent staging directory.  The
  workflow must not precreate it.  Add a bounded reproduction proving the
  advertised fresh workflow/CLI boundary consumes node 0.
- Use the audited tracked P1-v10 source
  `search/d972_r07_canonical_p1_dag_degree2_lift_v10.py`, not the untracked
  v9 source.
- Make the connection workflow manual-input driven by the completed P1
  candidate.  Before download, query GitHub API and require exact repository,
  run id/attempt/head/conclusion, artifact id/name/archive bytes/digest,
  workflow-run binding, and nonexpiry.  Do not trust launch strings or a
  directory name.
- Perform the analogous full id/name/bytes/digest/run/attempt/head/conclusion/
  expiry comparison for all five fixed Task554 artifacts, the semantic
  checker artifact, and Task712.  Download Task712 and authenticate its
  manifest/checker/workflow receipt and the exact tables used.
- Literal-pin SHA-256/bytes/LF for producer v3, checker v3, P1-v10 and every
  imported runtime source in the workflow.  The launch manifest must contain
  the queried normalized metadata, not unchecked inputs.

## 2. Exact per-offer P1 ancestry and Task712 restriction

`validate_p1` must require the exact candidate schema/status, source and
executable identities, cache receipt, instruction receipt, complete 8,059-row
instruction EOF, final ancestry/head, dimensions/order, and immutable parent
identities.  For every offer, read the matching instruction and require its
packed precision-one/source receipt and exact degree-two cache-row hash to
match the rows used by `PhysicalSource.pair`.

Record the instruction identity, packed cache-row digest and rolling ancestry
in the offer receipt.  Do not call the unpacked 96,776-byte Task554 row hash a
`lift_row_sha256`.

Apply the authenticated Task712 forward/adjoint tables as the pure-grade
restriction check required by v530/v532.  It is a check against the complete
Task565 occurrence aggregation, not a replacement for it.  Reach
`PhysicalSource.pair` itself at node 0 and at one nontrivial new block
(`node=3523` or a production-equivalent injected reader fixture), with counters
incremented inside `pair`.

## 3. Keep v492 recurrence, remove the hot-path waste

Keep the exact lower-first recurrence, signs, pivot-id/lead distinction,
ordered reductions and scale of all three rows.  Replace each pivot's three
seek/read/full-`unpack` allocations with direct packed file-backed reads into
reusable buffers (`mmap`, `preadv`, or an equivalent bounded positioned-buffer
implementation).  Validate packed bytes once when appended and once during
authenticated resume-prefix reconstruction; do not revalidate/decode a stored
row on every reduction.  Implement scale two by an 81-entry packed lookup, not
unpack/generator/repack.

Benchmark the **actual triangular reduction loop**, including store reads and
all three AXPYs, on a representative bounded dense fixture.  Report reductions
per second and an explicitly arithmetic 32,469,711-reduction upper-envelope
projection.  No claim of fitting the GHA cap is allowed unless that projection
plus source/checker allowance fits it.  Retain file-backed state; do not keep
all pivot rows as Python byte strings.

## 4. One-pass authenticated resume and exact candidate boundary

- Normalize checkpoint pins to the queried P1 artifact plus exact P1 manifest,
  cache, instruction/final ancestry, P1-v10 and connection executable hashes,
  all fixed parents and Task712 identities.
- Reconstruct/authenticate the prefix once, in chronological instruction
  order, while computing store hashes and pivot state.  Only after the sealed
  prefix is accepted may trailing orphan bytes be truncated.  Do not hash the
  same large stores three or four times per resume.
- Include prior-HEAD/checkpoint head linkage, exact cursor/generation/rolling
  chain and store used-length/digest receipts.  Make a real cross-directory
  (cross-runner-shaped) bounded stop/copy/resume fixture and require bytewise
  equality with uninterrupted output.
- On success, delete the unchecked checkpoint before atomic promotion.  The
  only candidate roster is `coefficient.bin`, `lower.bin`, `top.bin`,
  `instructions.jsonl`, and `manifest.json` (plus a separately justified
  named receipt only if mathematically necessary).  The manifest must bind
  exact used lengths, hashes, row/EOF counts and final rolling head.
- The checker must reject wrong record keys/types, offsets/lengths,
  `lower_zero`, padding, final rolling head, EOF/store receipts and synchronized
  row mutations.  Upload a candidate only after separate named producer and
  checker success steps; a `continue-on-error` or `success()` alone is not the
  gate.

## 5. Genuine independent checker

The checker must not import producer v3, P1-v10, grade1-v4, prebuild-v1,
semantic-v5, or their helpers.  Reimplement independently the Task554 row
selection, precision-one split, affine/Walsh/truncated-polynomial occurrence
aggregation, packing, v492 recurrence and Task712 restriction.  Immutable
source files may be authenticated/read as data, but executable helper reuse is
forbidden.  A permanent bounded positive fixture must reach both the real
source adapter and real candidate checker, and the mutation classes above must
reach their production validators.

## 6. Bounded checks and honest reply

Run external-pycache compile, producer/checker bounded selftests, YAML parse,
every shell scalar through `bash -n`, the actual reduction benchmark, and a
cross-directory resume fixture.  Do not download production artifacts locally
or launch GHA in this commission.

The reply must give commands/exits, reached pair/checker counters, benchmark,
live-memory/store account, exact SHA/bytes/LF/CR/BOM receipts, and the precise
remaining boundary.  Keep:

```text
SAFE_TO_DISPATCH_GHA=no until independent Sol(max) audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

End with `R07_ACTUAL_P1_PHYSICAL_CONNECTION_V3_IMPLEMENTED_AUDIT_REQUIRED` or
the first honest blocker.


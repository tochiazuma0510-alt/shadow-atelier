# Luna Task 862 -- narrow physical-connection v4 release repair

## Objective and boundary

You are Luna. Read completely:

- `sol/sol_reply_858_audit_r07_actual_p1_physical_connection_v3.md`;
- `sol/proof_r07_actual_p1_physical_connection_v530.md`;
- `sol/proof_r07_actual_p1_connection_runtime_contract_v532.md`;
- the v3 producer, checker, and workflow named in Task858.

Repair only the five load-bearing release groups isolated by Task858. Do not
redesign the mathematics, open/download the 641 MB P1 candidate or 841 MB
archive, run GHA, touch git/credentials, add general audit machinery, or
materialize all pivots in RAM.

Create only:

1. `search/d972_r07_canonical_p1_physical_connection_v4.py`;
2. `search/check_d972_r07_canonical_p1_physical_connection_v4.py`;
3. `.github/workflows/d972-r07-canonical-p1-physical-connection-v4.yml`;
4. `sol/luna_reply_862_r07_actual_p1_physical_connection_v4.md`.

The completed P1 parent is already fixed for the eventual dispatch as run
`33851744070/1`, head `6673eb2ea15ca6022acc2ddc5a8a204a0380172f`,
artifact id `9931437113`, name
`task809-canonical-p1-degree2-lift-v9-33851744070-1`, archive bytes
`641518300`, digest
`sha256:6d6f2ec6eb7f1245b8e7d52645c710ecd519ae0cc442340237d1098c7fa63d5c`.
Do not claim to have consumed it in bounded tests.

## Required repairs

### 1. Literal pins and actual P1/source dialect

- Replace the bad grade1-v4 pin everywhere by
  `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4`.
- Make `validate_p1` offer metadata and `transduce` use one exact schema. Remove
  the extra `node` field or declare and independently validate it on both
  sides. The bounded positive must use a genuine production-shaped six-key
  receipt and reach the actual public adapter, not an injected five-key
  shortcut.
- Refresh every changed source/workflow byte/LF/SHA receipt exactly.

### 2. Linux positioned I/O and measured cap

- Open pivot stores unbuffered (or explicitly flush before every positioned
  read) so an appended row is immediately visible to Linux `preadv`.
- Validate canonical trits once at append and authenticated resume. Remove the
  repeated whole-row `np.any` scans from each of the three hot AXPYs.
- Keep only the three reusable packed buffers and the 81-entry scale table;
  preserve the existing file-backed store and exact checkpoint.
- Benchmark the actual producer reduction callable and independent checker
  recurrence, report reductions/second and the 32,469,711-reduction upper
  envelope for each. The workflow cap must honestly cover producer plus
  checker with safety. Prefer the simple single-job workflow if the measured
  combined bound fits. If it cannot fit, use the smallest necessary two-job
  producer/checker artifact handoff; do not add a workflow framework.

### 3. Exact independent lower-first replay and terminal binding

- Before every recorded reduction, the checker must recompute the current
  first nonzero lower coordinate, require the unique registered pivot id at
  that lead and the exact leading scalar, and reject duplicate pivot leads.
- Require ordinary JSON integer types (booleans are not integers for this ABI).
- Independently reconstruct and compare manifest `p1_identity` and Task712
  identity/receipts. Require the exact five-file candidate roster and reject
  any sixth file.
- Permanent production-validator mutations must reject canceling reductions,
  duplicate leads/true-rank-one claimed as rank two, boolean offers, forged
  P1/Task712 identities, and an extra candidate file.

### 4. Full Task712 restriction gate

- Replace four first-vector spot checks by the exact v530 restriction gate on
  the complete authenticated structural map/table records.
- Use the actual formula `sum_a B_a(d2[a])`; bind table kind, character and
  row ordering/dimensions/digests, not merely the first P1 vector per
  character.
- Reach this same validator in the permanent positive fixture and include at
  least one mutation that would pass the old four-vector spot check but fail
  the full structural identity.

### 5. Honest O(1) resume

- Make checkpoint pins path-free and normalized across runner directories.
- Bind the digest of the actual prior checkpoint HEAD; do not merely repeat
  current rolling fields. Record a real Linux RSS value rather than constant
  zero.
- Begin source evaluation directly at `cursor`; do not call `next` cursor
  times and recompute old `PhysicalSource.pair` values.
- The cross-directory resume fixture must use production-shaped pins and the
  public resume path.

## Tests and claim boundary

Run external-pycache compilation, bounded producer/checker tests, YAML parse,
and `bash -n` on every run scalar. Exercise fresh node zero, production-shaped
adapter, full Task712 gate, duplicate-lead rejection, Linux append/read,
path-free cross-directory resume, exact roster/identity rejection and both
performance loops. Report exact commands/counters and byte/LF/SHA receipts.

End with either

```text
R07_ACTUAL_P1_PHYSICAL_CONNECTION_V4_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. Preserve:

```text
SAFE_TO_DISPATCH_GHA=no until independent Sol audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

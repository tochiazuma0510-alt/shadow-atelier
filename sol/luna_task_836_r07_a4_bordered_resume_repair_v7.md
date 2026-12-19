# Luna Task 836: A4 bordered-resume exact-prefix repair v7

Author: Sol / 2026-09-04

## 1. Scope

Implement only the five in-scope blockers in the complete Task830 audit.
Preserve the two passed gates: authenticated row-27 origin/arbitrary row-28
continuation and genuine sequential EOF.  Do not redesign A4, open the large
archive, run production/GHA, use git, or add unrelated hardening.

Authorized new files only:

1. `search/d972_r07_word_independent_successor_kernel_v32.py`;
2. `crosscheck/check_d972_r07_word_independent_successor_kernel_v42.py`;
3. `search/d972_r07_word_independent_successor_kernel_gha_driver_v54.g`;
4. `sol/luna_reply_836_r07_a4_bordered_resume_repair_v7.md`.

Leave v31/v41/v53 and every older owner unchanged.

## 2. Exact RESOURCE same-prefix bridge

The current `_expected_relation` self-seals unrelated ordinary and physical
digest triplets.  Replace it by an independently replayable same-prefix
contract.

Define one canonical, injective `ordinary_view` for each completed physical
record/event/dual item, including its complete exact key set and all material
fields.  During each ordinary and physical replay independently compute the
same streaming chains

```text
h_0=00...00,
h_(n+1)=SHA256(h_n || canonical(complete ordinary-view item_n))
```

for records, events and duals.  No full list is retained.  The RESOURCE
relation must require equality of the three counts and three bridge heads,
and separately bind the existing native digest triplets to their independently
replayed states.  Recompute this relation in the checker; never accept a
caller-supplied/self-digested juxtaposition.  Unequal fixture values such as
ordinary `3/4/5` versus physical `6/7/8`, including a nonzero-local reseal,
must fail.

If the schemas cannot admit a complete injective view, stop `BLOCKED` and
identify the first unmatched field rather than weakening the bridge.

## 3. RESOURCE must not construct K

Give `_validate_resource_v42` a resource-only replay path.  It authenticates
chronology, complete terminal bodies, B effects, native digests and the
same-prefix bridge, but never calls `border.add_terminal`, allocates a K
candidate/reducer, or performs K insertion/full closure.  A completed
`ZERO_CORRELATION/K_RANK_RISE` immediately before the open query is checked as
a complete immutable event/terminal record only.  Static and reached fixture
counters must show zero K construction, not merely absence of serialized K
keys.

No pending-suffix ABI is authorized.  Ordinary and physical finals are the
same completed prefix; physical lag rejects.

## 4. Complete terminal and positive binding

Require exact terminal-body key sets per terminal kind and equality to the
complete ordinary terminal body, not four selected MEMBER keys.  Bind and
reject resealed mutations of at least `coefficients`, `boundary_Q`,
`K_coefficients`, and every extra/missing key.  Preserve the already-correct
live normalization path and independently reach a real scale-two/raw-two to
normalized-one insertion.

The positive fixture must start from tiny authority-shaped literal/query/B
data, reach independent candidate reduction, `_positive_result_v42`, and
`_compare_kernel_v42`, construct a nonempty K independently, and compare the
complete closure.  Fabricated equal invariant dictionaries do not count.

## 5. One B metadata pass

Suppress the inherited `pure_boundary_roster` before it is constructed; do
not build it and replace it later.  The normal `_actual_result_v32` route must
traverse/hash each packed B row once and retain at most one O(rank-B) metadata
roster plus references.  Keep one packed dense B owner and no combined dense
copy.  Exercise the actual result route in a tiny fixture and measure builder
calls, row reads/hashes, live rosters and dense owners.  Do not add a generic
serialization framework.

## 6. Driver and bounded checks

Version v54 must pin exact new/old source bytes and generate a valid shell but
must not execute production.  Preserve the release archive and authority
pins.  The shell must require the producer/checker terminal and honest
UNKNOWN_RESOURCE/POSITIVE distinction; an outer timeout cannot masquerade as
a typed checkpoint.

Run only external-pycache compile, producer/checker fixtures, driver
generation and `bash -n`.  Report all six gates separately, actual reached
counters, exact hashes/sizes/timings and any remaining repeated scan/copy.

End with one of:

```text
A4_BORDERED_RESUME_V7_IMPLEMENTED_AUDIT_REQUIRED
A4_BORDERED_RESUME_V7_BLOCKED
```

A fixture does not advance A4; retain `A4=1/3 THROUGH ROW26`, downstream
claims false, and `verified=false`.

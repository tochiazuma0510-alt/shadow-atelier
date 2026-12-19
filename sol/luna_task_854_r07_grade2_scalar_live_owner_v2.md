# Luna Task 854 — connect the grade-two scalar compiler to one live owner

## Objective

You are Luna.  Read completely:

- `sol/sol_reply_852_audit_r07_grade2_scalar_receipt_compiler_v1.md`;
- v533, v534, Task846 and Task847;
- the v8 and failed v9 producer/checker pairs;
- `search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py`, especially
  `expected_relations`, seed evaluation/projectors and the three old/new cases.

Implement exactly Task852's minimum functional repair.  Do not add more
fixtures around the disconnected v9 island.  The new scalar mode must have one
production CLI trace joining authenticated separator input, Task712, P1 and all
five Task554 bodies.  Preserve the two honest physical-provider NOT_READY
stops.

Create only:

1. `search/d972_r07_targeted_grade2_owner_generated_join_v10.py`;
2. `search/check_d972_r07_targeted_grade2_owner_generated_join_v10.py`;
3. `sol/luna_reply_854_r07_grade2_scalar_live_owner_v2.md`.

No git, GHA, credentials, production run or unrelated hardening.

## 1. Explicit live scalar mode and input contract

Add a distinct producer `--scalar-run` and checker `--scalar-check` (or an
equally explicit typed mode).  The old `--run/--check` may remain, but scalar
mode must not call old `run_core` or old MEMBER/NONMEMBER dispatch.

Extend the scalar launch with exact receipts for:

- the existing rho2, P1 and five Task554 parents already authenticated by v8;
- an accepted Task712 parent: acquisition metadata plus exact manifest,
  checker and workflow receipts;
- a scalar request containing separator generation/current-S head, a packed
  48,384-trit lambda receipt, character, nonreversed actor word, and the
  separately referenced normalized `DualPivot` if present; and
- resource caps/output path.

The external accepted Task712 root remains available for bounded parent smoke
at
`C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157`.
Authenticate its manifest (24,277 bytes, SHA-256
`48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`),
accepted checker and workflow receipt, schema/marker/terminal, complete roster,
and every used file.  Enforce T `36288->36288`, B `36288->48384`, filename
slots t0..t3 = actors `(1,-1,2,-2)`, forward direction, exact receipt keys,
canonical JSONL lines and final EOF/no trailing bytes.  Derive adjoints by
transpose and compare them with the separately authenticated adjoint tables.

## 2. Construct the actual RawDual and children

From the packed lambda and Task712 B forward table, independently derive
`q_(a,empty)=B_a^* lambda`.  Extend through the nonreversed word with the
correct T adjoints to obtain raw `q_(a,w)`, seal each parent link, and then form
the four raw right children `q_(a,w+t)`.  Store/reopen actual packed q bytes and
bind their offsets/lengths/hashes.  Do not accept caller-supplied q/covectors.
Keep `DualPivot` a separately sealed normalized object referring to the final
RawDual; never use its normalized bytes for a pairing.

Implement exact validators/seals for all five disjoint record kinds and their
links.  `Violation` must carry or resolve separator generation through its
RawDual.  Provider returns must be validated before return; without providers,
stop with the existing named NOT_READY values.

## 3. Accumulate values during the authenticated P1 pass

Open the real P1 instruction/cache pair.  For nodes 0..8058 in chronological
order, validate the exact instruction/row receipt and rolling ancestry, read
exactly one packed 36,288-byte degree-two row, extract the selected character's
9,072-byte/36,288-trit slice, and accumulate the five dot products.  At node
8058 require cache/instruction EOF plus manifest digests/final ancestry.

This must be the existing P1 authentication pass, not a second scan.  Retain
only five `uint8[8059]` arrays, the five covectors, and one row scratch.  A
short/overlong instruction or cache stream is `UNKNOWN_RESOURCE`, never a zero
EOF.  Counters increment at the live read site.

The checker must likewise accumulate its five arrays inside its existing
independent authenticated P1 pass; it may not authenticate and then reopen the
cache.

## 4. Derive the complete global v531 relations

Do not accept a caller relation dictionary.  Reconstruct it from the accepted
Task554 prepare body and all four new-block bodies using precisely the audited
`expected_relations` construction:

1. each of 44 seeds: all four shifted old `seed_reductions`, plus for every
   target new block its `origin_reductions` at each old-character seed origin;
2. each old global pivot and actor: shifted local old `actor_transitions`, plus
   the corresponding origin reduction in every one of the four new blocks;
3. each new global pivot and actor: its shifted same-new-block transition.

Normalize mod 3 and seal the exact global stream/order/digest.  Independently
evaluate/project the 44 compact relator seeds to obtain the direct seed values;
do not synthesize them from the basis value arrays.  Use
`direct - sum(c*v[k])`, and actor direct values from the appropriate one of the
four raw-child arrays.  Stop at first nonzero violation or, only after P1 EOF,
relation EOF and all 32,280 records, seal ScalarEOF.  Truncated relation data is
`UNKNOWN_RESOURCE`.

## 5. Independent scalar result checking and joined receipts

Route `--scalar-check` by explicit result schema to RawDual/Violation/ScalarEOF
and optional RawMaterialization/PhysicalPivot.  The checker imports no producer
helper and independently performs Sections 1--4.  Check exact keys, seals,
generation, word/parent chain, value-vector receipts, scalar rolling chain,
Task554 stream digest and both EOFs.

For materialization/pivot, do not merely inspect selected metadata or test that
`lambda_row` is callable.  If such receipts are present, independently replay
the 96,776 lower-zero row, projector, forward word, forward B image, current-S
reduction, rank transition, and raw/remainder/scaled pairings.  If the physical
provider is absent, only a violation/EOF result may be accepted within its
honest scope; do not fabricate later receipts.

## 6. Decisive bounded production-path tests

Use the same scalar owner/checker entrypoints with dependency-injected bounded
row counts only at file-reader boundaries.  Do not call the arithmetic kernels
directly as the claimed production test.  Re-seal every mutation after
changing it.  Include:

- actual Task712 actor-slot/direction/adjoint mutation;
- raw child versus normalized pivot substitution;
- one omitted coefficient from an inner **new block** while roster lengths stay
  valid;
- actual arithmetic plus-sign mutation with actor order unchanged;
- short P1 instruction/cache and short relation streams as UNKNOWN_RESOURCE;
- wrong 8,232 EOF, generation mismatch, broken word-parent/digest join;
- provider output with invalid RawMaterialization or dependent/scaled-wrong
  PhysicalPivot.

The bounded fixture may use two old and two new rows per character, but it must
exercise all three v531 cases and all four target-new contributions.  Also make
a producer result which the independent checker accepts, so producer/checker
ABIs cannot diverge silently.  Counters are read from live methods, never
post-assigned.

Run external-pycache compile, both selftests, and the accepted Task712 parent
smoke.  Report exact traces/counters, file receipts and memory/pass accounting.

Keep all actual grade2/A0/COMMON/cofinal/fake/Ihara/verified claims false.  End
with `R07_GRADE2_SCALAR_LIVE_OWNER_V2_IMPLEMENTED_AUDIT_REQUIRED` or the first
honest blocker.


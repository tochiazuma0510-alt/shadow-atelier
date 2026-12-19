# Luna task 712 — grade-two forward/adjoint map compiler v1

## 0. Objective and lane

Implement the result-independent Step 4 map compiler required by the v474
grade-two MEMBER/NONMEMBER owner.  This lane does not consume a Task640 rho2,
does not decide a grade, and does not modify Task565 or the P1 semantic replay.
It may run in parallel with Task711.

Read in full before editing:

- `sol/proof_r07_rho2_cegar_dual_decision_repair_v474.md`
- `sol/sol_reply_626_reaudit_r07_rho2_targeted_dual_v474.md`
- `sol/sol_reply_647_r07_task640_to_v474_grade2_launch_contract.md`, especially
  Sections 3.1, 3.5, 3.6 and 7
- `sol/proof_r07_grade1_to_grade2_split_presentation_handoff_repair_v451.md`
- `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` only as translation
  material, pinned SHA-256
  `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8`
- `search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py` only as checker-side
  translation material, pinned SHA-256
  `fc6f9976b4e3164d4dff31c05256750ddb4758856f39ac5b1fceb43249fbdecf`
- `search/d972_r07_a0_first_rung_grade1_v4.py`, pinned SHA-256
  `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4`
- `scratchpad/a0_paper_words_v1.json`, pinned SHA-256
  `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893`

Create only:

- `search/d972_r07_grade2_forward_adjoint_maps_v1.py`
- `search/check_d972_r07_grade2_forward_adjoint_maps_v1.py`
- `sol/luna_reply_712_r07_grade2_forward_adjoint_maps_v1.md`

Do not run GHA or git.  Do not run a large actual map build locally.

## 1. Frozen mathematics and coordinates

Use exactly:

- characters `(0,0),(0,1),(1,0),(1,1)`;
- actors `1,-1,2,-2`;
- degree-two monomials
  `u1^2,u1u2,u1u3,u2^2,u2u3,u3^2`;
- one source character slice `V_a = F3^36288`, ordered tag `0..5`, component
  `0..1`, monomial `0..5`, PSL index `0..503`;
- physical `P = F3^48384`, ordered character `0..3`, physical block `0..1`,
  component `0..1`, monomial `0..5`, PSL index `0..503`.

Compile the four actor maps `T_fwd(a,t): V_a -> V_a` and the occurrence-first
aggregation `B_fwd(a): V_a -> P`.  Derive `T_adj` and `B_adj` mechanically from
the same canonical sparse entries: an entry `(source,destination,c)` means

```text
fwd[destination] += c * input[source]
adj[source]       += c * dual[destination].
```

The six occurrence triples are exactly

```text
(0,0,1),(1,0,2),(2,0,1),(3,1,2),(4,1,2),(5,1,1).
```

Derive the six prefix shifts from the exact `g760` tag images in the frozen
order

```text
identity, tags(g760)[2], tags(g760)[2],
tags(g760)[5] * tags(g760)[4]^-1,
tags(g760)[5], tags(g760)[5].
```

Use the pinned multiplication convention.  Never act on an already aggregated
physical row and never split the six monomials into independent owners.

## 2. Producer contract

The producer reconstructs the relevant precision-two action and aggregation
arithmetic locally by translating the audited Task565 source; it must not call a
Task565 phase runner.  It emits canonical sorted sparse records.  Combine
duplicate `(source,destination)` entries mod 3 and delete zero sums before
serialization.  Do not materialize dense matrices.

Provide at least:

- `--selftest`: bounded tiny-dimension live fixtures;
- `--emit <dir>`: actual streaming table/receipt generation for later GHA;
- progress counters for map/character/actor and rows emitted;
- atomic output, exact roster, counts, byte lengths, SHA-256, EOF markers,
  elapsed time and peak RSS;
- false claim flags: `independent_checker=false`, `precision2=false`,
  `A0=false`, `COMMON=false`, `COMPATIBLE_LIFT=false`, `FAKE=false`,
  `IHARA=false`, `verified=false`.

The actual receipt must bind the four source hashes above, exact dimensions,
orders, occurrence triples, reconstructed prefix values/digest, every table
count/digest, and the following complete structural identities:

- each canonical entry has a legal source/destination/coefficient;
- `T(a,1)T(a,-1)=id` and `T(a,2)T(a,-2)=id` for every source basis coordinate;
- forward/adjoint entrywise transpose equality for every table entry;
- all sign, prefix, component, monomial and PSL-index cases were visited;
- `B` was formed from six tagged occurrences before physical aggregation.

Do not label sampled dot products as proof; they are canaries only.

## 3. Independent checker contract

The checker must not import the producer, Task565, the Task565 checker, or a
shared executable arithmetic helper.  Reconstruct the fixed group/action,
prefix and sparse tables independently from the pinned word input, then parse
the producer's exact roster and compare canonical table bytes entry by entry
and to EOF.  Recompute every count/digest and all complete structural identities
in Section 2.  Reject wrong actor order, word reversal, sign, prefix,
monomial/component/PSL permutation, duplicate or uncombined entries,
coefficient 2 changed to 1, transpose reversal, truncated/trailing tables,
bool-as-int metadata and any true downstream claim.

Output a canonical checker receipt/marker only on a complete match.  This is an
independent checker candidate, not an accepted result until an actual producer
artifact is run and externally audited.

## 4. Bounded release evidence

Run locally only `py_compile` and bounded live fixtures.  Fixtures must enter the
same table compiler/parser/map application kernels used by actual mode and
cover coefficient 2, duplicate cancellation, nontrivial prefix, both inverse
pairs, a monomial mixing case, transpose orientation, truncation and trailing
bytes.  Record exact fixture rejection counts and live kernels reached.

Reply with exact file bytes/LF/final-LF/SHA-256; source pins; implemented CLI;
actual-mode resource design; bounded commands/results; and explicit
`ACTUAL_MAP_BUILD=DEFERRED_TO_GHA`, `GRADE2_DECISION=NOT_RUN`, `verified=false`.

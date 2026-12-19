# Luna task 717 — Task640 endpoint-minimal runtime v4

## 0. Objective and strict scope

Repair the deterministic 45-minute producer timeout of GHA run
`33761322235/1`, job `100668089672`.  The only producer log after parent replay
was `phase=light_runtime_start`; it exited 124 exactly at 45 minutes.  Implement
the exact call-graph reduction proved in v484.  Do not change the endpoint
universe, signature compression, selected SLP, eleven occurrences, precision-two
arithmetic, or independent checker mathematics.

Read in full:

- `sol/proof_r07_task640_endpoint_minimal_runtime_v484.md`
  (6,571 bytes / 159 LF / SHA-256
  `25e292c8d996000c5dd442619f9afa269d83193ce5f58e4f3536c55b61f77492`)
- `search/d972_r07_a0_fresh_precision2_endpoint_signature_v3.py`
  SHA-256 `8719929bfd6d134320da8c6fc1a8df527f458c1523f8edb0330b539649097206`
- `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v3.py`
  SHA-256 `889b7c7753e53e9c73c5edd575443446b0e3051794d6f20356809244c57cbd32`
- the frozen `build_light`, `ProducerAllSeven`, `JointGroup.eval`,
  `build_fine_deletion`, and `make_deleter` implementations they use
- the Task700/703 minimal-deletion proof/audit/reply named in the v9 shelf

Create without overwriting v3:

- `search/d972_r07_a0_fresh_precision2_endpoint_signature_v4.py`
- `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v4.py`
- `sol/luna_reply_717_r07_task640_endpoint_minimal_runtime_v4.md`

Do not create a workflow, run GHA/git, or run real parents locally.

## 1. Producer endpoint-minimal builder

Replace the call to generic `module.build_light` by a producer-local builder
which performs only the seven steps in v484 Section 3:

1. authenticate the unchanged source registry;
2. load `live,p176,old,q3`;
3. reconstruct exact `e3,e4`;
4. reconstruct/authenticate the same 31 ordered contexts;
5. take `g760` from the already pinned word input, requiring length 760 and
   digest `518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d`;
6. install the complete 59,049 fine-deletion table and the two exact Q0 marks
   through the Task701/703 accepted deletion prefix;
7. install the lightweight joint evaluator of v484 (2.1), instantiate the
   unchanged frozen `ProducerAllSeven`, and replay its zero-word canary.

The lightweight joint evaluator must expose only the exact identity and
evaluation used by `direct_column`:

```text
(e3.eval(embed_F2_PB3(w)), (e4.eval(w,context_i))_{i=0..30}).
```

Do not construct the JointGroup closure, 6,441-row roster, base H1/H2/P Fox
rows, PB3/PB4 boundary owners, generic target, or generic runtime model.  Add
an explicit trap in bounded fixtures showing none of these generic builders is
called.  Do not weaken source/paper/parent authentication.

Pass the already authenticated `words`/g760 into the endpoint builder rather
than reconstructing it through the old g760 search module.  Retain the frozen
`ProducerAllSeven` code for coordinates and direct columns.

Emit a progress/meter checkpoint after each of the seven numbered steps and
before/after fine deletion.  No atomic multi-minute region may remain without a
phase marker/resource check.

## 2. Versioned v4 payload/checker

Use a new v4 schema and markers consistently in producer, payload and checker.
The payload adds an exact static `runtime_profile` receipt which states:

- endpoint-minimal profile;
- contexts 31;
- fine source order 59,049;
- Q0 marked rows 2;
- generic joint closure/roster/base rows/PB boundaries/target all absent;
- the v484 proof digest and frozen v12f/Task565/word pins.

The checker remains nonimporting and independently reconstructs all endpoint,
signature, direct-column and precision-two arithmetic exactly as v3.  It must
require the exact v4 schema/markers and exact runtime-profile object, while not
treating that declaration as a substitute for its full replay.  Update all
selftest fixtures and claim gates consistently.  Do not make it import the v4
producer or v12f.

Keep all terminal claim flags false/null exactly as v3.  A cap is
`UNKNOWN_RESOURCE`; no fresh rho2 is claimed without the full v4 checker marker.

## 3. Bounded tests

Run only `py_compile` and bounded serial selftests.  Add production-called
fixtures for:

- exact equality of the lightweight joint evaluator and a tiny generic joint
  evaluator on empty, four actors and a nontrivial conjugate;
- mutation of the E3 coordinate and one of the 31 E4 context coordinates;
- the generic-builder trap;
- g760 length/digest, 31-context order, full fine source order and two Q0 marks;
- v4 schema/marker/runtime-profile mutation rejection;
- the existing endpoint deletion, leaf, sign/order and coefficient-2 fixtures.

Do not run the actual 59,049 build locally.  A fake finite deletion object may
exercise the production-called installer/builder plumbing.

## 4. Reply

Report exact changed files and byte/LF/final-LF/SHA-256; a call-graph table of
retained/omitted runtime objects; every emitted progress phase; exact bounded
commands/results and fixture rejection counts; and explicit
`REAL_TASK640_RUN=DEFERRED_TO_GHA`, `FRESH_RHO2=NOT_PRODUCED`, `verified=false`.

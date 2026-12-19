# Luna task 713 — independent checker for P1 componentwise semantics v1

## 0. Objective

Build the genuinely independent arithmetic checker required to promote the
Task554 five-artifact P1 semantic replay.  The Task709/711 producer deliberately
reports `independent_checker=false`; this task supplies the separate checker.
It is independent of fresh rho2 and may proceed now.

Read in full:

- `sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md`
- `sol/sol_reply_706_audit_r07_v482_componentwise_semantics.md`
- `sol/sol_reply_710_audit_r07_task709_p1_semantic_producer.md`
- `sol/luna_task_711_r07_p1_componentwise_semantic_finite_repair_v2.md`
- `sol/proof_r07_grade2_lazy_presentation_interface_v480.md`
- `sol/proof_r07_grade2_p1_disjoint_lead_completion_v481.md`
- `crosscheck/check_d972_r07_a0_first_rung_grade1_full_routing_v2.py`, pinned
  SHA-256 `a0504ae6a2562aab3b9af5ba7ed672bcc87bbd1cfdf5cc9fd3489240e51008e3`,
  as independent arithmetic translation material
- `sol/proof_r07_grade1_to_grade2_split_presentation_handoff_repair_v451.md`

You may inspect the Task709/711 producer to understand its file interface, but
the checker must not import it or copy an executable helper from it.

Create only:

- `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py`
- `sol/luna_reply_713_r07_p1_componentwise_independent_checker_v1.md`

Do not run GHA or git.  Do not run the real five artifacts locally.

## 1. Independence boundary

At runtime the checker must import neither:

- the Task709/711 semantic producer;
- `search/d972_r07_a0_first_rung_grade1_v4.py`;
- `search/d972_r07_grade2_specific_owner_prejoin_v1.py`;
- Task565 producer/checker;
- any shared executable arithmetic/helper module used by the producer.

Reconstruct quotient/affine/Fox arithmetic, character projectors, packed GF(3)
echelon operations, actor actions, packet indexing, DAG evaluation and blob
parsing locally from the definitions and the independent grade-one checker.
Numpy and Python standard-library imports are allowed.  The checker may bind
source/document hashes as provenance, but a matching producer digest never
substitutes for arithmetic replay.

## 2. Exact immutable inputs

The later actual mode receives five extracted Task554 artifact roots plus the
Task711 producer result receipt.  Bind exactly:

- run/attempt/head `33677346616/1` /
  `22c6dddb43d107c05e65f53ad898823ae8ebe276`;
- prepare body
  `1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865`;
- block bodies
  `9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74`,
  `d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6`,
  `a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac`,
  `642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01`;
- block basis digests
  `cc7e38114afc58e3aba10fa340a6ebd4f9a7a4752d5bb5fb9408ea8d84021e39`,
  `0223f72b7d2cb8a72f2ff99b8812fea977ed761c8505dab52ad3fba284b93461`,
  `602f23081aa609973860eac24d2f65104a9530c8ddf356d60a9d0378921b99f6`,
  `4ed4de15c00290f60e5fd2d57dd94db3103be92c602d92481f2835d9d96db0b9`;
- word input `scratchpad/a0_paper_words_v1.json`, SHA-256
  `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893`.

Authenticate canonical JSON, HEAD/body linkage, exact safe rosters, regular
non-link files, all blob names/shapes/bytes/SHA, stable file identity and EOF.
Reject bool in every integer field.

## 3. Complete arithmetic replay

Use the exact character order `(00,01,10,11)`, actor order `(1,-1,2,-2)`, old
ranks `(505,503,503,503)`, new ranks `(1509,1512,1512,1512)`, and origin ranges
`[0,2064),[2064,4120),[4120,6176),[6176,8232)`.

Independently replay all v482 premises and count them separately:

1. reconstruct the 2,014 old DAG rows from the 44 projected seeds and four
   actor closures; compare the complete 6,056-trit lower rows and 72,576-trit
   lifted-grade rows byte-for-byte with the prepare blobs;
2. replay the 176 old-seed/lower and 8,056 old-actor/lower equalities;
3. for each old origin, compute the direct grade defect after the exact negative
   old-lift reduction, split it into four 18,144-trit components, and compare
   all 32,928 components to the correct global packet row using the declared
   origin range (never restart later characters at packet row zero);
4. independently rebuild each packet block by packed echelon insertion, replay
   all 32,928 packet/basis halves, 24,180 new-row actor identities and 6,045 new
   DAG identities, and compare complete basis bytes;
5. reconstruct the four pure projector words, their full Q1 endpoints/parities,
   and the four Walsh sums `[1,0,0,0]`, establishing the seed resolution used by
   v482.

Require exactly 65,340 narrow equalities:

`176 + 8056 + 32928 + 24180 = 65340`.

The checker then compares its exact counts and semantic family digests with the
canonical Task711 producer receipt, while retaining separately derived checker
digests.  A common digest without the replays above is not acceptance.

## 4. CLI and bounded fixtures

Provide:

- `--selftest`: bounded live fixtures entering the actual safe-root, packet
  segment, old closure/reduction, block FIFO, projector and receipt-comparison
  kernels;
- an actual check mode taking prepare root, four block roots, producer receipt
  and output path;
- atomic canonical checker receipt and a unique success marker only after all
  five phases and exact EOF;
- progress lines at finite counters so GHA logs expose phase/current/total;
- wall/RSS bounds whose exhaustion returns only `UNKNOWN_RESOURCE` and never a
  negative or success certificate.

Fixtures must reject at least: second-character packet offset reset, sign flip,
coefficient 2 changed to 1, wrong actor order, word reversal, forward DAG edge,
wrong block basis byte, malformed/trailing packet, projector vector mutation,
wrong obligation arithmetic, bool-as-int, wrong parent digest, and a producer
receipt claiming any of A0/COMMON/lift/fake/Ihara/verified.

Run locally only `py_compile` and bounded fixtures.  Report which real kernels
were reached; do not use helper-only counters.

## 5. Claim boundary and reply

The success receipt may say only that the five-artifact P1 componentwise semantic
replay independently matches.  It must keep `precision2=false`, `A0=false`,
`COMMON=false`, `COMPATIBLE_LIFT=false`, `FAKE=false`, `IHARA=false`, and
`verified=false`.

Reply with exact changed files, byte/LF/final-LF/SHA-256, CLI, bounded test
commands/results, fixture rejection table, resource design, and explicit
`ACTUAL_FIVE_ARTIFACT_CHECK=DEFERRED_TO_GHA`, `verified=false`.

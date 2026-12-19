# Luna Task 855 — finish the live grade-two scalar owner, no scope expansion

## Objective

You are Luna.  Continue directly from Task854 v10 and close only the two
honest blockers recorded in `sol/luna_reply_854_r07_grade2_scalar_live_owner_v2.md`:

1. make `--scalar-check` independently perform the same single authenticated
   P1 pass and replay the complete ordered 32,280 scalar stream; and
2. replace the naked Task712 directory input by the complete accepted Task712
   acquisition/checker/workflow envelope.

Do not redesign the producer, add generic abstractions, implement the physical
providers, or harden unrelated inherited modes.  The v10 producer connection
is retained unless a concrete correctness bug blocks these two repairs.

Create only:

1. `search/d972_r07_targeted_grade2_owner_generated_join_v11.py`;
2. `search/check_d972_r07_targeted_grade2_owner_generated_join_v11.py`;
3. `sol/luna_reply_855_r07_grade2_scalar_checker_completion_v3.md`.

No git, GHA, credentials, production run, or unrelated files.

## 1. Exact Task712 envelope

The bounded accepted artifact root is

```text
C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157
```

It contains, as siblings:

```text
r07-grade2-maps-v4/
r07-grade2-maps-v4-checker.json
r07-grade2-maps-v4-receipt.json
```

The launch must name this artifact root plus immutable acquisition metadata
`run_id=33814194630`, `run_attempt=1`, `artifact_id=9915928157` and the accepted
archive digest when available.  Producer and checker independently require:

- workflow receipt schema
  `d972.r07.grade2.forward-adjoint-maps.v4.workflow-receipt`, exact run/attempt,
  exact commit, manifest digest and producer/checker source digests;
- checker schema/terminal
  `d972.r07.grade2.forward-adjoint-maps.v3.checker` /
  `R07_GRADE2_FORWARD_ADJOINT_MAPS_V4_CHECKER_PASS`, and its binding to the
  same manifest;
- data manifest SHA-256
  `48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`,
  complete 40-file roster and every used table's exact receipt/body/EOF;
- the v10 dimension, actor-slot, direction and transpose checks.

No caller-provided replacement digest may redefine these accepted values.
The bounded fixture may copy/reseal a tiny private envelope, but it must mutate
and reject checker terminal, workflow run/attempt, manifest binding, one table
digest, and one adjoint entry.

## 2. Checker-local single P1 pass

`--scalar-check` must not import the producer and must not trust producer value
arrays or scalar records.  After independently authenticating the v8 base
parents and the complete Task712 envelope, it must independently:

1. reconstruct lambda, `B^*lambda`, the nonreversed RawDual word, and all four
   right adjoint children;
2. construct its own `Presentation1` reader and, in one chronological pass over
   nodes `0..8058`, authenticate each instruction/cache record and accumulate
   the five 8,059-value arrays at the live read site;
3. reconstruct all v531 relations from the five Task554 bodies, including all
   four old and all four new contributions and all three row cases;
4. independently evaluate the 44 direct seeds;
5. recompute the scalar stream in the exact order and stop at the first
   nonzero, or require exact EOF at `44+4*8059=32280` with both P1 and relation
   EOF; and
6. compare the independently reconstructed terminal, RawDual chain, rolling
   scalar digest and exact typed receipt with the producer result.

There must be exactly one checker-local P1 scan, not an authentication scan
followed by a reopen.  Short/overlong P1 or relation streams return
`UNKNOWN_RESOURCE`; 8,232 is rejected as EOF.

## 3. One decisive production-entrypoint fixture

Run the actual `--scalar-run` result through the actual `--scalar-check` route
using reader-boundary injection only.  The fixture must reach every old/new
relation case and all four target-new contributions.  Its live counters must
show one producer P1 pass and one checker P1 pass.  Do not cite the inherited
v9/v10 selftest counters (`32281`, two checker passes, etc.) as evidence.

Re-seal and reject at least: one inner-new-block coefficient omission, the
arithmetic plus-sign mutation, raw-child/normalized-pivot substitution, short
P1, short relations, 8,232 EOF, and broken RawDual generation/parent link.
No physical provider is required: preserve the two exact NOT_READY stops and
accept only the scoped Violation or ScalarEOF result.

Run external-pycache compile, both selftests, and the real accepted Task712
envelope smoke.  Report exact reached trace/counters and file receipts.  Keep
all grade2/A0/COMMON/cofinal/fake/Ihara/verified claims false.  End only with

```text
R07_GRADE2_SCALAR_LIVE_OWNER_V3_IMPLEMENTED_AUDIT_REQUIRED
```

or the first remaining concrete blocker.

# Luna reply 472 - R07 rank99 actual-owner v2

## Status

Bounded implementation PASS.  The four authorized outputs were created:

1. `search/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.py`
2. `crosscheck/check_d972_r07_a0_dual_anchored_rank99_actual_owner_v2.py`
3. `search/d972_r07_a0_dual_anchored_rank99_actual_owner_gha_driver_v2.g`
4. `sol/luna_reply_472_r07_rank99_actual_owner_v2.md`

The producer independently authenticates C99 and rank 51, reconstructs the
Task451 physical lineage, replays the old three batches, and implements the
v424 delayed-retain order.  The checker independently replays the same
prefix, old batches, and appended batches without importing the producer.
Both paths preserve canonical seals, append-only segments, exact segment input
identity/prior-seal chains, 16-row batches, the per-invocation 64-rise cap,
atomic `last_closed`, and typed resource fallbacks.

## Bounded gates

- Python AST parse: PASS.
- Producer `--mode FIXTURE`: PASS, including dependent/independent ABI order,
  base resume, own-schema append validation, mutation rejection, 63/64/65
  cap cases, 16-row segment accounting, identity/prior-seal mutation rejection,
  one post-batch update, bootstrap fallback, and unsafe input paths.
- Checker `--self-test`: PASS, including frozen C99 validation, independent
  delayed-retain ABI, semantic-row mutation rejection, 63/64/65 cap cases,
  16-row segment accounting, independent identity/prior-seal chain mutation
  rejection, closed-fallback checks, and unsafe input paths.
- Checker `--pin-check`: PASS.
- GAP driver parse reached the required external-run preamble guard: PASS.
- Driver static envelope: PASS (`set -euo pipefail`, one producer command, one
  checker command, foreground timeout, RSS cap, fresh outputs, exact markers).
- ASCII/final-newline and no-new-bytecode-cache checks: PASS.

Final output pins:

```text
producer  64344 24eededdb4f8d2718c9dc33eb090b1f2c8cbf6dfdf5c40c32e140cb61eae07f9
checker   47201 542a4d6cda7503d27e5247742cc3f44418cf3449235eb5073e61600f369d5418
driver     5320 8f776180c0f948d8fc909c4a01c4196654970a720ecdbb8466b8c55e26dcf5e2
```

No production search, GHA/workflow dispatch, git operation, or authority
replay was run.  The pinned Windows same-handle guard encountered by a local
physical-replay probe was not weakened or bypassed; rank 99 remains a
candidate pending the parent-dispatched independent run.

## Later v427 deadline-flush note

The later v427 soft-deadline partial-batch flush is not implemented in this
Task472 v2 and was not used to expand its scope.  Existing v2 machinery can
close any already accepted batch of length 1-16 when its ordinary batch/rise
boundary is reached, and resumes from the atomic `last_closed`; a soft
deadline raised inside an open candidate scan still discards that open batch
and returns the prior closed state.  Catching a soft deadline, committing a
short certified batch, and adding the v427 close-failure/early-flush fixtures
belongs to a later successor task.

TASK472_R07_RANK99_ACTUAL_OWNER_V2_PASS

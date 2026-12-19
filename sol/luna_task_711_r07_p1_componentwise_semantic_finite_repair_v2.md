# Luna task 711 — P1 componentwise semantic replay v2 finite repair

## 0. Role and scope

Implement only the finite release blockers in the frozen Task709 design.  Do not
redesign the mathematics, add generic hardening, run the real Task554 artifacts,
run GHA, or perform git operations.

Read in full:

- `sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md`
- `sol/sol_reply_706_audit_r07_v482_componentwise_semantics.md`
- `sol/luna_reply_709_r07_p1_componentwise_semantic_producer.md`
- `sol/sol_task_710_audit_r07_task709_p1_semantic_producer.txt`
- `sol/sol_reply_710_audit_r07_task709_p1_semantic_producer.md` if it exists
- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v1.py`
- the pinned v4 and structural producers imported by that file

Create, without overwriting v1:

- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v2.py`
- reply `sol/luna_reply_711_r07_p1_componentwise_semantic_finite_repair_v2.md`

## 1. Mandatory finite repairs

1. Safe-root type check.  `Path.lstat()` returns `os.stat_result`; do not call
   `info.is_dir()`.  Check the root mode as an actual directory and every roster
   entry as an actual regular file from its `lstat` mode, with no symlink/reparse
   acceptance.  Keep the exact-roster and case-fold collision checks.

2. Dynamic loading.  Make loading deterministic and safe for modules which may
   inspect `sys.modules`: install the temporary module name before `exec_module`,
   and restore/remove the prior entry on failure.  This is a preventive finite
   repair, not permission to alter the pinned source files.

3. Prepare packet position.  Each character replays only its own contiguous
   `old_blocks[ci]['defect_origin_range']` in each of the four global packet
   streams.  Seek to `begin * (SOURCE_BLOCK_WIDTH//4)`, replay exactly the declared
   span (`44 + 4*old_rank_for_character`), and assert the final byte position is
   exactly `end * row_bytes`.  Do not reopen and reread the first range for every
   character.  Bind the range already authenticated by the pinned structural
   producer.

4. Block envelope API.  The pinned structural helper returns
   `(safe_root, body, body_bytes)`.  Unpack and use that exact triple.  Do not
   silently duplicate or weaken its checks.

5. Actor transition row.  Allocate four slots before assigning by actor index
   (for example `[None] * 4`), then require all four slots to have been filled.

6. Projector identity.  Do not use only `4 mod 3 = 1`.  With the pinned `cv`,
   check all four parities explicitly:

   `sum_label cv(label,a,b) mod 3 == 1` for `(a,b)=(0,0)`, and `== 0` for the
   other three parities.  Bind the exact four-value table/digest in the prepare
   receipt and require it unchanged in join.

7. Obligation arithmetic.  The old local relations are `176 + 8056 = 8232`,
   not `2014 + 8056`.  Require exactly

   `8232 + 32928 + 24180 = 65340`.

8. Strict receipt validators.  At join, validate nested keys, exact types and
   exact values rather than relying on Python equality (which aliases bool and
   int).  At minimum bind:

   - source run `33677346616`, attempt `1`, head
     `22c6dddb43d107c05e65f53ad898823ae8ebe276`;
   - prepare digest and producer digest;
   - exact prepare counts, four equality records and their digest, the full
     projector table/digest, and every downstream false flag by `is False`;
   - block indices `[0,1,2,3]`, ranks `(1509,1512,1512,1512)`, attempts
     `8232 + 4*rank`, exact parent/basis/DAG digests, exact count dictionaries,
     and every downstream false flag by `is False`;
   - `resident_global_matrix`, `independent_checker`, `precision2`, `A0`,
     `COMMON`, `COMPATIBLE_LIFT`, `FAKE`, `IHARA`, and `verified` by identity,
     rejecting integer zero in place of false;
   - elapsed/peak telemetry only as telemetry: reject bool aliases and malformed
     values, but do not make machine-dependent values part of the theorem.

9. Live bounded fixtures.  Replace the Task709 helper-only green selftest with
   small toy roots/receipts which actually enter the same production phase
   kernels or validators used by `--prepare-replay`, `--block-replay`, and
   `--join-receipts`.  The selftest must catch at least repairs 1, 3, 4, 5, 6, 7,
   and altered nested receipt values/types.  No real 200 MB artifact download or
   large matrix is allowed.  A fixture count is not enough: report which live
   entry points/kernels were reached.

## 2. Preserve the frozen design

- Four CLI phases remain: selftest, prepare replay, one indexed block replay,
  and exact five-receipt join.
- No resident `8059 x 96776` matrix and no global coefficient-row assembly.
- Prepare and the four blocks remain separately runnable so the four block jobs
  can run in parallel on GHA.
- The terminal claim remains only componentwise P1 semantic replay.  Keep
  `independent_checker=false`, `precision2=false`, `A0=false`, `COMMON=false`,
  `COMPATIBLE_LIFT=false`, `FAKE=false`, `IHARA=false`, `verified=false`.
- Do not call a bounded toy selftest cross-checking or verification.

## 3. Local checks and reply

Run only bounded serial checks: `py_compile`, the live selftest, and any tiny
fixture necessary to show the repaired phase plumbing is reached.  Do not run the
real artifact replay locally.

Reply with:

- exact files changed;
- byte count, LF count, final-LF status, and SHA-256 for producer and reply;
- one row per repair 1--9 with code location and bounded evidence;
- exact selftest terminal/counts and which production kernels it reached;
- explicit `REAL_TASK554_REPLAY=DEFERRED_TO_GHA`, `verified=false`.

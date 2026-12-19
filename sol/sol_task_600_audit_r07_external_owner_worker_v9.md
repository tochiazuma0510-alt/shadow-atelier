# Task 600 — independent audit of external-owner worker v9

Role: Sol(max), read-only code/performance auditor.  Write only
`sol/sol_reply_600_audit_r07_external_owner_worker_v9.md`.  Do not implement,
compile a production campaign, change workflows, commit, push or dispatch GHA.

Read in full:

1. `sol/sol_reply_591_audit_r07_external_owner_worker_v8.md`
2. `sol/luna_task_596_r07_external_owner_worker_v9.md`
3. `search/d972_external_owner_gf3_worker_v9.c`
4. `search/d972_external_owner_gf3_worker_v9.py`
5. `search/check_d972_external_owner_gf3_worker_v9.py`
6. `sol/luna_reply_596_r07_external_owner_worker_v9.md`
7. `sol/proof_r07_grade1_finite_roster_external_owner_cap_v462.md`

Check every bounded Task591 repair, first to last.  Pay special attention to
use-after-free/double-free, partial reads/writes, timeout cleanup, CLOSE/EOF,
cursor/resume identity, five-stream lockstep durability, cap transactions,
positive IDs, exact lead/lc/scale semantics, canonical rows, and mutation
tests.  Inspect the hot path for accidental dense row work, per-offer matrix
copy, quadratic offset storage, Python bytewise scans, duplicate elimination,
or other unnecessary slowdown.  Reject optional hardening and do not request
a redesign.

The local lack of a compiler is not itself a code failure.  Separate static
readiness from the finite compiler/interop campaign that must run on GHA.
Give `PASS`, `PASS_AFTER_REPAIR`, or `FAIL`, with only exact load-bearing
repairs.  No A0/COMMON/fake/Ihara claim follows from this worker audit.

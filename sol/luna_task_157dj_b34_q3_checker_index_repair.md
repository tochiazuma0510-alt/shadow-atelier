# Luna task 157dj — B34 positive-first checker index repair

Date: 2026-08-18

## Purpose

The 157de/157dh positive-first checker contains the same 0-based/1-based Pi4
pc-unit comparison bug proved by GHA run `32134100496` in the B345 checker.
Repair it before this lane is committed or dispatched.

## Authorized files only

1. `search/check_d972_b34_q3_positive_first_v1.py`
2. `search/d972_b34_q3_positive_first_driver_v1.g`
3. `sol/luna_reply_157de_b34_q3_positive_first.md`
4. `sol/luna_reply_157dh_b34_q3_checked_write_repair.md`
5. `sol/luna_reply_157dj_b34_q3_checker_index_repair.md`

Do not edit either producer, workflow, or frozen inputs. No local GAP/heavy
Python/Git/GHA. One lightweight checker selftest is allowed.

## Required repair

- Apply the same factored inverse-pair helper as 157di: validate both homs,
  iterate zero-based `idx`, compare both compositions to `unit(idx + 1)`.
- Add a rank-2 elementary-abelian exponent-3 identity/bad-pair regression
  canary which would fail under the old indexing.
- Retain both composition orders and all existing settlement checks.
- Repin only the positive-first driver checker SHA. Producer and all
  mathematical semantics remain unchanged.
- Update the two prior replies and create a final 157dj reply with hashes,
  bytes, selftest result, and token.

Terminal token:

```text
B34_Q3_CHECKER_INDEX_REPAIR_READY_FOR_GHA
```

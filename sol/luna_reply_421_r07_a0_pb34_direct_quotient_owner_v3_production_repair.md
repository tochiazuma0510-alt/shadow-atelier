# Luna reply 421 — R07 A0 PB34 direct-quotient owner v3

Status: IMPLEMENTED / BOUNDED-GATES-PASS. Task420 v2 remains NO-GO and was
not patched or dispatched. The v405 addendum and v406 coherence lemma were
incorporated.

Four authorized outputs:

1. `search/d972_r07_a0_pb34_direct_quotient_owner_v3.py` — 24942 bytes,
   SHA-256 `1f7c94d3b949431c17013dd1a26fb917b8dbd109f8df75405f6e7fe7abdef9f0`.
   Uses occurrence-normalized rows with eleven tags, sparse section actors
   `P_o s_o(a) P_o^-1`, exact 44-seed/four-actor queue, stored-pivot physical
   aggregation, exact `[5:11]` PB4 action roster, scalar pairing check, and
   streaming atomic checkpoints with seed/actor cursors and both echelons.
2. `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v3.py` — 3603
   bytes, SHA-256 `f115bda42bb725f357cf3506c8308757b32504f68b2964bf1e18a805fe45b93f`.
3. `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v3.g` — 2362
   bytes, SHA-256 `b4862f62dc1f207538cf7fdb429e89536b4041e05ca915eca991cd8f526ec9bd`.
   It keeps an authenticated checkpoint and passes `--resume` when present.
4. This reply file.

Bounded local gates:

```text
python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v3.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v3.py
  PASS
python -B search/d972_r07_a0_pb34_direct_quotient_owner_v3.py --mode FIXTURE
  R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V3 FIXTURE_PASS
python -B crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v3.py --self-test
  R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V3_PASS wall_seconds=0.001071 gates=3
```

No full A0 run, GHA dispatch, workflow edit, commit, or push was performed.
The v3 producer is fail-closed and has not computed an A0 terminal: until
the strict positive replay succeeds, it returns `UNKNOWN` or
`UNKNOWN_RESOURCE`; fake, Ihara, compatible-lift, and verified claims remain
false. The configured GHA ceiling is 9000 seconds and 5.7 GB RSS; no honest
empirical runtime estimate is available without the prohibited production
run.

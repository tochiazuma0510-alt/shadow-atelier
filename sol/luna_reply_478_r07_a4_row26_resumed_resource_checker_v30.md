# Luna reply 478 — A4 row-26 resumed-resource checker v30

## Result

`TASK478_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_V30_PASS`

Created only the three commissioned outputs:

1. `crosscheck/check_d972_r07_word_independent_successor_kernel_v30.py`
2. `search/d972_r07_word_independent_successor_kernel_row26_checker_only_gha_driver_v2.g`
3. this reply file

The v30 checker is a guarded, cardinality-patched successor of the frozen v28
owner.  The frozen v28 owner and generated-source pins remain:

```text
owner     11048  c2c1629dc225ebea085b72d1900d7684f4c4184f8e064da8ec4057dc921d2bfa
generated 281780 444ee68e79715657707c77778fcb597f83d289147699e7ce5295414b956edeae
```

The v423 repair permits exactly the authenticated wall-time trigger in the
canonical terminal map and its genuine host occurrence; all other terminal
typed coordinates remain capped.  The v428 repair binds
`resource.completed_counters` to both authenticated base-checkpoint maps,
requires the exact registered semantic domain and bounds, and checks
componentwise `completed <= terminal semantic` without treating the terminal
minus base work as durable.

The positive fixture uses the exact six row-26 maps from the pinned producer
artifact, including:

```text
wall_seconds=14402.408729186 > 14400
bridge_rows: 24 -> 26
membership_queries: 24 -> 26
active_keys=1094076
boundary_rank_rises=138784
correlation_pairs=46789964
dual_support=11706998
last_replayable_state=dual_pullback
```

Production `validate_terminal_payload` mutation gates reject base/completed
drift, completed-above-terminal, missing/extra completed keys, non-excess and
wrong-limit witnesses, canonical-below-witness, typed-view/state drift, and a
second over-cap coordinate.  The static old contradictory equality predicate is
also rejected.

The checker-only v2 driver pins run `33506331399`, job `99851144256`, head
`5dbc895552efdaffb13bb7b10e595430026f4c3c`, artifact `9809473723`, the release
asset (`56410` bytes,
`5771806de2bfa769ef7d83364acd65d618be2a663d02a74497943c746a3360e3`), and all
six replay members.  It copies members to repository-owned
`$root/ci/out/<exact basename>` paths, invokes one checker with every required
explicit argument and no producer, and leaves generic `ci/out/driver.g` and
`ci/out/run.log` untouched.  It requires one total checker terminal-prefix
line, one `UNKNOWN_RESOURCE` line, no `Traceback`/`STOP`, and a nonempty
self-sealed verdict whose bytes/SHA/self-digest are appended to the receipt.
The external timeout/RSS margins are statically fail-closed:

```text
internal --seconds 14400         external timeout 15000 s
internal --rss-bytes 8000000000  hard VM 8500000 KiB
```

## Bounded checks

```text
python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v30.py --self-test
R07_A4_RESUMED_RESOURCE_V30_SELFTEST_PASS rows=26 counter_predicates=2 mutations=12 old_predicate=REJECT

ROW26_EXACT_FIXTURE_PASS maps=6
TASK478_GAP_DRIVER_PARSE_PASS
```

Only bounded in-memory Python self-test, exact fixture comparison in `%TEMP%`,
and GAP `ReadAsFunction` syntax parsing of the driver were run.  No production
semantic replay, GHA dispatch, workflow edit, git operation, or bytecode-cache
creation was performed.

```text
checker-v30 19871 660d71f34931d138a7d4fb9a4e3e2e17f7b10d3a73a32d59b90b85c9f2419529
driver-v2   14006 46fae084e45393d59e97f349b8ef839d49325843cabc24160cc49f8f5da7e27c
```

`verified`/row-26 promotion is intentionally not claimed; the checker-only
GHA replay remains the next external operation.

TASK478_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_V30_PASS

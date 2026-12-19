# Luna task 255 — task227 eighth dedup/runtime repair v1

Role: bounded implementation repair only.  Read the current five task227
files and task251 in full.  Do not run Python, Node, GAP, git, GHA, or network
commands.  Edit only:

- `search/d972_r07_typed_single_seed_endpoint_consumer_v2.py`
- `crosscheck/check_d972_r07_typed_single_seed_endpoint_consumer_v2.py`
- `search/d972_r07_typed_single_seed_endpoint_consumer_gha_driver_v2.g`
- `search/certs/d972_r07_typed_single_seed_endpoint_consumer_selftest_v2_20260828.json`
- `sol/luna_reply_227_r07_typed_single_seed_consumer_v2.md`

## Exact static rejection of task251 return

The task251 edit left stale and replacement statements side by side in the
producer:

- `toy_abi`: a malformed-indentation `rows.append(... "ancestry":[] ...)`
  immediately precedes the correct dict-shaped row;
- `fill_exact_u0`: a malformed-indentation old provenance row using
  `item.get("ancestry",[])` immediately precedes the correct dict-shaped row;
- inspect the surrounding function boundaries for any other duplicated old/new
  lines introduced by the repair.

The independent checker also has an executable TypeError at the end of its
per-occurrence ABI replay:

```python
require(all(row["u0"] == expected_list), "ABI occurrence u0")
```

Here `row["u0"] == expected_list` is a boolean and cannot be passed to `all`.

## Required repair

1. Remove the stale list-shaped producer statements completely; retain exactly
   one production-shaped row in each loop, with a fresh copy of
   `ACTUAL_ANCESTRY` where appropriate.  Restore syntactically valid and
   unambiguous indentation.
2. Replace the checker `all(bool)` with a direct exact equality assertion.
   Do not weaken the equality and do not catch `TypeError`.
3. Search both files for any other old/new duplicate statements, accidental
   duplicate function headers, malformed indentation, and `all(<boolean>)`
   instances caused or exposed by task251.  Repair only concrete instances.
4. Preserve the exact three-key ancestry object, translated provenance keyset,
   group action, 486/729/span/member-dual mathematics, mutation roster,
   terminals, and false conclusion flags.
5. Refresh the driver pins and reply identities.  Pins compared to Linux
   `sha256sum` must be lowercase.
6. Report `UNEXECUTED`; parent Sol will run the first executable check on GHA.

Give exact final byte counts and SHA-256 for all five files.

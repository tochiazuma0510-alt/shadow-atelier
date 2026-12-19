# Luna Reply 834 — targeted grade-two rho2-v9 fixture repair v8

## 1. Disposition and scope

Implemented only the narrow Task832 fixture/evidence repair.  The v7
predecessors were not modified, no workflow or GHA dispatch was performed,
and no physical occurrence aggregation, physical column generator, or
mathematical claim was added.

New files:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v8.py
search/check_d972_r07_targeted_grade2_owner_generated_join_v8.py
search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py
sol/luna_reply_834_r07_targeted_grade2_rho2_v9_fixture_repair_v8.md
```

## 2. Stager repair

The v2 stager keeps the exact production v9 pins, but accepts an explicit
fixture contract only when called by its bounded selftest.  Production CLI
calls remain on the literal v9 constants and cannot select the fixture
contract.

The positive fixture writes seven tiny payloads plus canonical manifest,
verdict, and acquisition envelopes, then calls the same production
`stage_flat -> validate_input -> small_json -> copy_stream -> output_roster
-> fsync -> os.rename` path.  It checks every staged payload/envelope byte,
the flat roster, and returned receipts.  It records validation, all seven
copy calls, and promotion; the success labels are emitted only after those
assertions are reached.

One-byte mutations of manifest and verdict go through production
`validate_input`/`small_json`; each payload mutation goes through production
`copy_stream`.  Fresh output destinations are used for every negative case.
The test asserts that no rejection can report success without promotion and
that an existing destination reaches zero copy calls and no promotion.

The inherited `bytes_retained` field is now `staged_output_bytes`; it reports
output bytes and makes no memory-retention claim.  The streaming copy remains
one bounded 1-MiB hash/copy pass per listed payload.

## 3. Validator repair

Both v8 validators contain the same deterministic, tiny bounded parent
fixture backend.  It temporarily injects a 12-coordinate / 4-lower-coordinate
contract and restores all production globals in `finally`.  It writes only
tiny local files, but calls the complete production v9 `rho2_parent` path in
each independent validator, including:

- v9 payload/checker dialect pairing and acquisition receipt;
- manifest, seven file, verdict, dimensions, occurrence, compression, and
  false-flag gates;
- packed/dense roundtrip and roots canonicality/digest binding; and
- checker-to-manifest/rho2 bindings.

The fixture is selftest-only and does not alter the literal accepted endpoint
receipt constants.  The CLI still requires a real v9 parent and retains the
hard `NOT_READY:implementation.physical_lift.occurrence_aggregation` and
`NOT_READY:implementation.physical_column_generator` gates.

## 4. Bounded verification

Serial commands, with no heavy production payload or GHA run:

```text
python -B search/d972_r07_targeted_grade2_owner_generated_join_v8.py --selftest
  PASS, 579 ms observed

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v8.py --selftest
  PASS, 439 ms observed

python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py --selftest
  PASS, 336 ms observed
  link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE

py_compile.compile(..., doraise=True) for all three files
  PASS, 147 ms observed
```

The stager reports `staged_output_bytes=2092` for the bounded positive
fixture.  It reports `positive_stage_path=PASS` and
`negative_no_promotion_success=PASS`.  Both validators report
`v9_parent_positive_path=PASS`.

## 5. Exact file receipts

All are UTF-8 without BOM, CR count zero, other control-byte count zero, and
end with LF:

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v8.py` | 140250 | 2920 | `b969fe04a190a5d934be15697e578ade54a6e1ee3b6830081b94acb9f89606b0` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v8.py` | 99965 | 2053 | `6f167b1f06117e6f546294f46d99d6068772457e0fe9fc88db71ca2c17f39606` |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py` | 26855 | 608 | `7fe0ceb960483033bf2a078e5f322521239a0c470e078d735e0be88a7d24a32a` |

The v7 predecessors remain unchanged.  No GHA run, commit, or push was made
by this Luna task.

IMPLEMENTED_AUDIT_REQUIRED

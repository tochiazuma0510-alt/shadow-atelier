# Task 837 Sol(max) hostile audit — rho2-v9 fixture repair v8

## 1. Verdict

`VERDICT=FAIL` and `SAFE_TO_USE_AS_ADAPTER_ONLY=no`.

Task832's blocking false-positive evidence defect is repaired: the new bounded
fixtures really traverse the production staging primitives and both complete
v9 `rho2_parent` validators.  The sole release blocker I found is a new,
narrow production-default reporting defect in the v2 stager.

At `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py:361-364`, the
new `staged_output_bytes` expression is:

```python
sum(record["bytes"] for record in
    (PAYLOAD_RECEIPTS if contract is None else
     contract["payload_receipts"].values()))
```

For the production CLI call, `contract is None`, so the iterable is the
`PAYLOAD_RECEIPTS` dictionary itself.  Each `record` is therefore a string key,
and `record["bytes"]` raises `TypeError`.  This happens after `os.rename` at
line 340: the output has already been promoted, but `main` emits `REJECTED`
and exits 1.  A retry then encounters the now-existing destination.  The
selftest misses this because its injected-contract branch does use
`.values()`.

The smallest exact repair is to sum `records.values()` using the local
`records` already selected at lines 322-323 (or to apply `.values()` to both
conditional branches), then repeat this narrow audit.  I request no unrelated
hardening.

## 2. Scope

I read in the commissioned order:

1. `sol/luna_reply_834_r07_targeted_grade2_rho2_v9_fixture_repair_v8.md`;
2. `sol/sol_reply_832_audit_r07_targeted_grade2_rho2_v9_adapter_v7.md`;
3. the complete v7-to-v8 diffs of both validators and the complete v1-to-v2
   stager diff, with the affected production call paths and CLI entry points.

I ran only bounded local selftests, syntax compilation, and a tiny temporary
default-branch probe.  I did not run a production payload, GHA, GAP, a commit,
or a push, and I changed no source file.

## 3. Task832 evidence repair

The positive stager fixture now calls the real
`stage_flat -> validate_input -> small_json -> copy_stream -> os.rename` path
on a fresh destination.  `validate_input_reached` is set only after both small
JSON gates return, `copy_calls` is incremented only after each of the seven
real `copy_stream` calls returns, and `promotion_reached` is set only after
`os.rename` returns.  Before printing its success labels, the selftest requires
all three reachability facts, the promoted directory, the exact seven payload
bytes, all three envelope bytes, and the expected flat roster.  Thus those
labels cannot print if that positive path was not reached.

Manifest and verdict one-byte mutations enter `stage_flat` and are rejected
by `validate_input`/`small_json` before any copy.  Each of the seven payload
mutations enters `stage_flat` and is rejected by the corresponding production
`copy_stream` digest gate; the distinct rejection destinations are fresh and
promotion is not reached.  These tests no longer use the otherwise-unused
`stream_receipt` helper.  The existing-destination gate is still the first
operation in `stage_flat`, before input validation or copying, and the fixture
observes zero copy calls and no promotion.

Accordingly, Task832's sole blocking false-positive evidence defect itself is
fixed.  The FAIL above is instead the new post-promotion production-default
exception.

## 4. Two independent positive v9 parent paths

Both new validators call their actual complete parent function:

- producer: `_bounded_v9_parent_fixture -> validate_rho2_parent`;
- checker: `_bounded_v9_parent_fixture -> rho2_parent`.

Each fixture supplies seven tiny files at 12 top coordinates and 4 lower
coordinates and passes through the ordinary v9 dialect selection,
acquisition-envelope gate, exact manifest and verdict receipt gates, claim
flags, dimensions, occurrence and compression gates, launch/file binding,
all seven receipt reads, packed/dense roundtrip, roots canonicality and digest
binding, rho2 sparse/dense/packed binding, and checker-to-manifest/rho2
binding.  The injected globals are saved and restored in `finally`.

The v7-to-v8 validator diffs add only these bounded fixture calls and their
report fields; their production constants and production validators are
otherwise unchanged.  The literal v9 endpoint/acquisition pins remain the
Task832 values.  The fixture helper is referenced only by `selftest`, and the
mutually exclusive CLI production branches expose no fixture parameter.  The
stager CLI likewise calls `stage_flat(input, output, acquisition)` without a
contract or trace argument.  Fixture injection is therefore not selectable
through any of the three production CLIs.

The deliberately out-of-scope barriers remain literal hard gates:

```text
NOT_READY:implementation.physical_lift.occurrence_aggregation
NOT_READY:implementation.physical_column_generator
```

I did not audit their underlying physical aggregation or column-generation
work.

## 5. Bounded executions

All three commissioned selftests exited 0 in one serial 1.6-second invocation:

```text
python -B search/d972_r07_targeted_grade2_owner_generated_join_v8.py --selftest
  selftest=PASS, v9_parent_positive_path=PASS

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v8.py --selftest
  selftest=PASS, v9_parent_positive_path=PASS

python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py --selftest
  selftest=PASS, positive_stage_path=PASS
  negative_no_promotion_success=PASS, staged_output_bytes=2092
  link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE
```

External-temporary `py_compile.compile(..., doraise=True)` passed for all
three files.  A bounded temporary probe selected tiny receipt constants but
called the default `stage_flat(..., contract=None)` branch; it independently
reproduced the static defect:

```json
{"destination_promoted":true,"error":"string indices must be integers, not 'str'","exception_type":"TypeError","roster_count":10}
```

These executions are candidate evidence, not Lean verification.

## 6. File receipts and claim boundary

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v8.py` | 140250 | 2920 | `b969fe04a190a5d934be15697e578ade54a6e1ee3b6830081b94acb9f89606b0` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v8.py` | 99965 | 2053 | `6f167b1f06117e6f546294f46d99d6068772457e0fe9fc88db71ca2c17f39606` |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py` | 26855 | 608 | `7fe0ceb960483033bf2a078e5f322521239a0c470e078d735e0be88a7d24a32a` |

All three have no BOM, CR, or other control bytes and end in LF; these receipts
match Reply834.

For avoidance of doubt, even a future PASS of this adapter-only audit would
not establish physical aggregation, physical columns, a grade-two terminal,
a lift, fake, or Ihara.  This FAIL establishes none of them either, and creates
no `cross_checked` or `verified` claim.

```text
TASK832_FALSE_POSITIVE_EVIDENCE_DEFECT=FIXED
BOUNDED_POSITIVE_STAGE_FIXTURE=PASS
TWO_POSITIVE_V9_PARENT_FIXTURES=PASS
PRODUCTION_DEFAULT_STAGER_RETURN=FAIL
GRADE2_TERMINAL=false
PHYSICAL_AGGREGATION=false
PHYSICAL_COLUMNS=false
LIFT=false
FAKE=false
IHARA=false
cross_checked=false
verified=false
SAFE_TO_USE_AS_ADAPTER_ONLY=no
VERDICT=FAIL
```

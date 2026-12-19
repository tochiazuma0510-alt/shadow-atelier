# Luna Reply 839 — targeted grade-two stager default-return v3

## 1. Disposition

Implemented only Task837's production-default return repair in the versioned
v3 stager.  The v2 stager and both v8 validators are unchanged.  No workflow,
GHA, Git operation, physical-column implementation, or mathematical claim was
added.

## 2. Exact repair

`stage_flat` already selects the active receipt table once as local
`records`.  The returned payload roster and `staged_output_bytes` calculation
now consistently iterate that object:

```python
"payload": [receipts[key] for key in records]
sum(record["bytes"] for record in records.values())
```

The returned `output_roster` likewise uses the local selected `roster`.
Therefore a production CLI call with `contract=None` no longer iterates the
dictionary's string keys after promotion.

## 3. Reached default-branch fixture

The bounded selftest temporarily substitutes tiny values for only the six
production receipt/roster globals, calls
`stage_flat(..., contract=None, trace=trace)`, and restores every global in a
`finally` block.  It asserts:

- all seven ordinary `copy_stream` calls returned;
- `os.rename` promotion was reached;
- the destination exists;
- the function returned normally;
- returned `staged_output_bytes` equals the exact staged byte sum; and
- returned roster equals the selected production-default roster.

This new fixture reports both `production_default_promotion=PASS` and
`production_default_return=PASS`.  All pre-existing reached positive,
mutation, overwrite, and no-false-promotion fixtures remain active.

The fixture contract is not exposed by the CLI.  With no selftest flag, the
CLI still calls `stage_flat(input, output, acquisition)` using the immutable
endpoint-v9 constants.

## 4. Bounded executions

```text
python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py --selftest
  PASS, 340 ms
  production_default_promotion=PASS
  production_default_return=PASS
  positive_stage_path=PASS
  negative_no_promotion_success=PASS
  staged_output_bytes=2092
  link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE

py_compile.compile(..., doraise=True), cfile outside repository
  PASS, 76 ms
```

The first py_compile command contained a filename typo and failed before
opening any source; the corrected command above passed.  It did not affect
the repository.

## 5. File receipt and boundary

| file | bytes | LF | CR | other controls | BOM | final LF | SHA-256 |
|---|---:|---:|---:|---:|---|---|---|
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py` | 29442 | 656 | 0 | 0 | no | yes | `1edd2bccc0f74e45b7f415bcf08bbc016f9419032631b6c6639b91c0fb719e00` |

No grade-two terminal, A0, lift, fake, Ihara, `cross_checked`, or Lean
`verified` result is claimed.

IMPLEMENTED_AUDIT_REQUIRED

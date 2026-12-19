# Task 840 Sol(max) one-defect re-audit — rho2-v9 stager v3

## 1. Verdict

`VERDICT=PASS` and `SAFE_TO_USE_AS_ADAPTER_ONLY=yes`.

Task837's sole blocker is repaired.  I found no remaining defect within this
re-audit's deliberately narrow default-return and reached-fixture scope.  I
request no additional hardening.

## 2. Production default return

The v2-to-v3 production change is the exact requested correction.  After
`stage_flat` selects

```python
records = PAYLOAD_RECEIPTS if contract is None else contract["payload_receipts"]
roster = OUTPUT_ROSTER if contract is None else contract["output_roster"]
```

the normal return now consistently uses:

```python
"output_roster": list(roster)
"payload": [receipts[key] for key in records]
sum(record["bytes"] for record in records.values())
```

Thus the production `contract=None` branch iterates receipt records, not its
dictionary's string keys.  No post-promotion `TypeError` remains.  The literal
production selection yields the ten-file flat roster and
`staged_output_bytes=75,319,124`, namely manifest + verdict + all seven payload
receipts + the canonical acquisition envelope.

The CLI call remains
`stage_flat(args.input, args.output, args.acquisition)`, so it selects exactly
that default production table and roster; it exposes neither the fixture
contract nor the trace argument.

## 3. Reached default-branch fixture

The new `_default_branch_fixture` temporarily replaces only the six globals
needed to make the production-default path tiny: the manifest and verdict
sizes/digests, payload receipt table, and output roster.  It preserves the
literal v9 schema, marker, filenames, acquisition identity, and default
checker-coordinate gates.

It then calls the real
`stage_flat(..., contract=None, trace=trace)` on a fresh destination.  A result
can be returned only after `validate_input`, all seven successful
`copy_stream` calls, and `os.rename`.  Before returning its own success record,
the fixture requires seven recorded copies, `promotion_reached is True`, an
existing promoted directory, the exact returned selected roster, and the
exact staged byte sum.  Its `finally` restores every substituted global.

An independent bounded call observed:

```json
{"fixture_result":{"promoted":true,"returned":true,"staged_output_bytes":2099},"globals_restored":true}
```

The 2,099-byte value is the default-branch fixture's exact tiny total; the
2,092-byte value printed by the general selftest is the separate pre-existing
injected-contract positive fixture.

## 4. Prior reached fixtures and bounded execution

The remainder of the v2 selftest is unchanged apart from invoking and
reporting the new default fixture.  Therefore the Task834 positive stage,
one-byte manifest/verdict/payload mutations, existing-destination rejection,
and no-false-promotion checks remain live rather than being replaced.

The commissioned bounded execution exited 0:

```text
python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py --selftest
  selftest=PASS
  production_default_promotion=PASS
  production_default_return=PASS
  positive_stage_path=PASS
  manifest_verdict_payload_mutations=PASS
  negative_no_promotion_success=PASS
  overwrite_rejected=PASS
  staged_output_bytes=2092
  link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE
```

`py_compile.compile(..., doraise=True)` with its output in an external
temporary directory also passed.  These runs are bounded candidate evidence,
not Lean verification.

The v3 receipt independently reproduces Reply839:

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py` | 29442 | 656 | `1edd2bccc0f74e45b7f415bcf08bbc016f9419032631b6c6639b91c0fb719e00` |

It has no BOM or CR and ends in LF.  I changed no source, ran no production
payload or GHA, and performed no Git operation.

## 5. Claim boundary

This PASS is adapter-only.  It proves no grade-two terminal, lift, fake,
Ihara, or Lean verification.  The intentionally open physical aggregation
and physical-column gates were not audited.

```text
TASK837_DEFAULT_RETURN_BLOCKER=FIXED
PRODUCTION_DEFAULT_RETURN=PASS
PRODUCTION_DEFAULT_ROSTER_AND_BYTES=PASS
BOUNDED_DEFAULT_BRANCH_PROMOTION=PASS
BOUNDED_DEFAULT_BRANCH_RETURN=PASS
PRIOR_POSITIVE_AND_MUTATION_FIXTURES=PASS
GRADE2_TERMINAL=false
LIFT=false
FAKE=false
IHARA=false
verified=false
```

PASS / SAFE_TO_USE_AS_ADAPTER_ONLY=yes

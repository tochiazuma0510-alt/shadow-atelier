# Luna reply 870 -- rho2-v9 stager narrow repair v3

## Scope

Created the two authorized outputs:

- `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py`
- `sol/luna_reply_870_r07_rho2_v9_stager_narrow_repair_v3.md`

The v2 file, both grade-two validators, workflows, Git state, credentials,
GHA, and production artifacts were not touched.

## Sole repair and bounded fixture

The production-default `contract is None` return path now sums the already
selected local receipt mapping:

```python
sum(record["bytes"] for record in records.values())
```

The v3 selftest adds one non-CLI-selectable bounded default-branch fixture.
It temporarily supplies tiny public receipt constants, calls the ordinary
`stage_flat(input, output, acquisition, contract=None)` path, requires
validation, all seven copies, promotion, successful return, exact output
roster/bytes, and expected `staged_output_bytes == 2092`.  The existing
destination rejection remains exercised and requires zero copies/no promotion.
No unrelated production hardening or refactor was added.

## Exact bounded commands/results

```text
python -B -c "import py_compile,tempfile; py_compile.compile('search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py',cfile=tempfile.mktemp(prefix='task870-',suffix='.pyc'),doraise=True); print('external_pycache_compile=PASS')"
external_pycache_compile=PASS

python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py --selftest
{"acquisition_mutations": "PASS", "acquisition_schema": "d972.r07.targeted-grade2.rho2-v9.acquisition.v1", "atomic_promotion": "PASS", "exact_v9_tuple": "PASS", "flat_roster": "PASS", "input_roster_mutations": "PASS", "link_mutation": "SKIPPED_NO_SYMLINK_PRIVILEGE", "manifest_verdict_payload_mutations": "PASS", "negative_no_promotion_success": "PASS", "nested_unflattened_extra_missing_traversal": "PASS", "overwrite_rejected": "PASS", "positive_stage_path": "PASS", "production_default_promotion": "PASS", "production_default_return": "PASS", "production_payload_streaming": "one bounded hash/copy pass per listed file", "selftest": "PASS", "staged_output_bytes": 2092}
```

These are candidate bounded checks only.  All grade/A0/COMMON/cofinal/fake/
Ihara/`cross_checked`/`verified` claims remain false.

## Receipts

All listed bytes are BOM-free, CR-free, and end in LF.

| file | bytes | LF | SHA-256 |
| --- | ---: | ---: | --- |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py` | 29442 | 656 | `1edd2bccc0f74e45b7f415bcf08bbc016f9419032631b6c6639b91c0fb719e00` |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py` (unchanged) | 26855 | 608 | `7fe0ceb960483033bf2a078e5f322521239a0c470e078d735e0be88a7d24a32a` |

R07_RHO2_V9_STAGER_V3_IMPLEMENTED_AUDIT_REQUIRED
GRADE2_TERMINAL=false
PHYSICAL_AGGREGATION=false
PHYSICAL_COLUMNS=false
LIFT=false
FAKE=false
IHARA=false
cross_checked=false
verified=false

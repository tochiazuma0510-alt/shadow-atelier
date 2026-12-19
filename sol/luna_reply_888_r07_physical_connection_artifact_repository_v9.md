# Luna reply 888 -- R07 physical connection artifact repository v9

## Scope

Created exactly:

- `.github/workflows/d972-r07-canonical-p1-physical-connection-v9.yml`
- `sol/luna_reply_888_r07_physical_connection_artifact_repository_v9.md`

No producer/checker logic, source file, GHA, Git state, credential, master
branch, or production artifact was touched.

## Exact repair

The v9 workflow starts byte-for-byte from v8.  Only workflow/marker/upload
labels are versioned to v9, and both `artifact_query` expiry branches now
replace the nonexistent nested repository-name field with the actual
fail-closed schema:

```text
workflow_run.repository_id == 1312092366
workflow_run.head_repository_id == 1312092366
```

The repo-scoped API endpoint, exact artifact id/name/bytes/digest/expiry,
run/head, `expired=false`, v8 conclusion typing, and explicit
`ANY_COMPLETED` resume distinction are unchanged.  The same helper covers
optional resume artifacts; downstream checkpoint validation remains intact.

## Commissioned bounded checks

Commands were PowerShell here-strings piped to Python 3.13, or the stated
Git Bash executable:

```text
@' ... BaseLoader exact YAML parse and numeric-schema count ... '@ | python -
yaml_parse=PASS jobs=1 run_scalars=7 on_is_string=True repository_schema=PASS

@' ... BaseLoader run-scalar extraction; C:\Program Files\Git\bin\bash.exe -n ... '@ | python -
bash_n=PASS scalars=7

@' ... exact <<'PY' extraction, compile, bounded authority metadata fixture, exec ... '@ | python -
embedded_python_extract=PASS compile=PASS execute=PASS bounded_metadata=PASS heredocs=2

@' ... exact 11-file SHA/bytes/LF/BOM/CR receipt authentication ... '@ | python -
immutable_source_preflight=PASS files=11 producer_v5_pin=PASS checker_v5_envelope_pin=PASS checker_v6_pin=PASS

@' ... exact actual workflow_run repository-id JSON through both expiry branches; old nested shape and mutations ... '@ | python -
artifact_schema_oracle=PASS actual_shape_expiry_and_nonexpiry=pass old_nested_missing_ids=fail mutated_repository_ids=2 artifact_identity=4 named_rejections=PASS

@' ... ordinary push/exact v9 marker/old v8 marker gate oracle ... '@ | python -
trigger_oracle=PASS ordinary_push=skip exact_v9_marker=run old_v8_marker=skip

@' ... strip v9 labels and repository-schema delta; compare to v8 ... '@ | python -
v8_recovery=PASS strip_labels_and_repository_schema_delta=byte_equal
```

No GHA was run.  These are candidate bounded checks only; no connection,
grade2, A0, COMMON, cofinal lift, fake, Ihara, `cross_checked`, or
`verified` result is declared.

## Final receipts

All listed files are BOM-free, CR-free, and end in LF.

| file | bytes | LF | SHA-256 |
| --- | ---: | ---: | --- |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v9.yml` | 27642 | 366 | `f9d40a246446ac2fc0375bb8dba7817504c76db9210c9de6ac1bc6a4d21cb104` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v8.yml` (unchanged) | 27558 | 366 | `13a4e3f42162e3e70843448a27f48994cbe7364a19fe7e6c91a2815591d15cf3` |
| `search/d972_r07_canonical_p1_physical_connection_v5.py` (unchanged producer) | 68162 | 689 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` |
| `search/check_d972_r07_canonical_p1_physical_connection_v6.py` | 98787 | 1735 | `c2f82d7fb68d765d585d3feda2e093f1b1b1d09a04d9a66c9f56239b5c895422` |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` (producer envelope pin) | 93450 | 1629 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` |

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V9_ARTIFACT_REPOSITORY_IMPLEMENTED_AUDIT_REQUIRED
SAFE_TO_DISPATCH_GHA=no until a new Sol audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

# Luna reply 886 -- R07 physical connection authority-conclusion v8

## Scope

Created exactly:

- `.github/workflows/d972-r07-canonical-p1-physical-connection-v8.yml`
- `sol/luna_reply_886_r07_physical_connection_authority_conclusion_v8.md`

No producer/checker logic, Python source, workflow other than the authorized
v8 output, Git state, GHA, credentials, master branch, or production artifact
was touched.

## Exact repair

The workflow starts from v7.  Only its workflow/marker/unchecked/final-candidate
labels are versioned to v8, and the authority helper now has an explicit
`expected_conclusion` API:

- Task554 source call: `failure`;
- semantic checker call: `success`;
- Task712 maps call: `success`;
- P1 call: `success`;
- optional resume call: explicit `ANY_COMPLETED`, requiring exact id,
  attempt, head, repository, and `status == completed` while imposing no
  conclusion requirement.  Existing exact artifact identity/size/digest/run/
  head checks and downstream checkpoint validation remain mandatory.

All v7 trigger/input-resolution, source/artifact pins, producer/checker,
timeouts, checkpoint, and publication bytes are retained otherwise.

## Commissioned bounded checks

Commands were PowerShell here-strings piped to Python 3.13, or the stated
Git Bash executable:

```text
@' ... BaseLoader exact YAML parse ... '@ | python -
yaml_parse=PASS jobs=1 run_scalars=7 on_is_string=True

@' ... BaseLoader run-scalar extraction; C:\Program Files\Git\bin\bash.exe -n ... '@ | python -
bash_n=PASS scalars=7

@' ... exact <<'PY' extraction, compile, bounded authority metadata fixture, exec ... '@ | python -
embedded_python_extract=PASS compile=PASS execute=PASS bounded_metadata=PASS heredocs=2

@' ... exact 11-file SHA/bytes/LF/BOM/CR receipt authentication ... '@ | python -
immutable_source_preflight=PASS files=11 producer_v5_pin=PASS checker_v5_envelope_pin=PASS checker_v6_pin=PASS

@' ... exact observed four fixed-run records; conclusion mutation per named parent ... '@ | python -
fixed_run_oracle=PASS observed_records=4 mutated_conclusion_failures=4 named_parent=PASS

@' ... completed unsuccessful resume + exact pinned artifact; noncompleted/identity/artifact mutations ... '@ | python -
resume_authority_oracle=PASS unsuccessful_completed_exact_artifact=pass noncompleted_fail=pass identity_fail=pass artifact_fail=pass

@' ... ordinary push/exact v8 marker/old v7 marker gate oracle ... '@ | python -
trigger_oracle=PASS ordinary_push=skip exact_v8_marker=run old_v7_marker=skip
```

No GHA was run.  These are candidate bounded checks only; no connection,
grade2, A0, COMMON, cofinal lift, fake, Ihara, `cross_checked`, or
`verified` result is declared.

## Final receipts

All listed files are BOM-free, CR-free, and end in LF.

| file | bytes | LF | SHA-256 |
| --- | ---: | ---: | --- |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v8.yml` | 27558 | 366 | `13a4e3f42162e3e70843448a27f48994cbe7364a19fe7e6c91a2815591d15cf3` |
| `search/d972_r07_canonical_p1_physical_connection_v5.py` (unchanged producer) | 68162 | 689 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` |
| `search/check_d972_r07_canonical_p1_physical_connection_v6.py` | 98787 | 1735 | `c2f82d7fb68d765d585d3feda2e093f1b1b1d09a04d9a66c9f56239b5c895422` |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` (producer envelope pin) | 93450 | 1629 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` |

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V8_AUTHORITY_CONCLUSION_IMPLEMENTED_AUDIT_REQUIRED
SAFE_TO_DISPATCH_GHA=no until a new Sol audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

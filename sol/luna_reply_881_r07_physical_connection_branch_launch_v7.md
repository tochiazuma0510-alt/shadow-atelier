# Luna reply 881 -- R07 physical connection branch-launch v7

## Scope

Created exactly the two authorized outputs:

- `.github/workflows/d972-r07-canonical-p1-physical-connection-v7.yml`
- `sol/luna_reply_881_r07_physical_connection_branch_launch_v7.md`

No producer/checker Python file, source pin, GHA run, Git operation, credential,
or master branch was touched.  No connection, grade2, A0, COMMON, cofinal,
fake, Ihara, `cross_checked`, or `verified` result is declared.

## Minimal branch-native repair

The workflow is byte-derived from audited v6 and retains the unchanged
`workflow_dispatch` block, v5 producer, v6 checker, source pins, 360-minute
job timeout, publication order, and fixed P1 artifact id `9931437113`.  It
adds only:

- `push` on exactly `sol/r07-explicit-lift-20260825`;
- the established job gate with marker
  `[fire-r07-canonical-p1-physical-connection-v7]`;
- top-level resolved P1/resume environments.  Manual dispatch uses its explicit
  inputs; push resolves the seven audited P1 values and seven empty resume
  values.  All former input references in authority authentication, P1
  download, launch construction, and resume guard/download now use these
  resolved values;
- v7 workflow/unchecked/final-candidate artifact labels only.  No v7 Python
  file was introduced.

## Commissioned bounded checks

Exact commands were PowerShell here-strings piped to Python 3.13, each reading
the v7 file:

```text
@' ... yaml.load(..., Loader=yaml.BaseLoader) ... '@ | python -
yaml_parse=PASS jobs=1 run_scalars=7 on_is_string=True

@' ... literal github.event_name/inputs && || resolver ... '@ | python -
expression_oracle=PASS manual=explicit_inputs push=fixed_p1_and_empty_resume

@' ... BaseLoader run-scalar extraction and subprocess bash -n ... '@ | python -
bash_n=PASS scalars=7

@' ... exact <<'PY' extraction, compile, bounded authority fixture, exec ... '@ | python -
embedded_python_extract=PASS compile=PASS execute=PASS bounded_metadata=PASS heredocs=2

@' ... exact 11-file SHA/bytes/LF/BOM/CR receipt authentication ... '@ | python -
immutable_source_preflight=PASS files=11 producer_v5_pin=PASS checker_v5_envelope_pin=PASS checker_v6_pin=PASS fixed_artifact_id=9931437113

@' ... literal workflow gate oracle ... '@ | python -
job_gate_oracle=PASS dispatch=run push_without_marker=skip push_exact_marker=run
```

## Final receipts

All output/workflow bytes are LF-only, have no BOM or CR, and end in LF.

| file | bytes | LF | SHA-256 |
| --- | ---: | ---: | --- |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v7.yml` | 26967 | 356 | `06f54e66d43228c76e0f91798aac94ecb45a169e7d9ff56154e40fb716c68016` |
| `search/d972_r07_canonical_p1_physical_connection_v5.py` (unchanged producer) | 68162 | 689 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` |
| `search/check_d972_r07_canonical_p1_physical_connection_v6.py` | 98787 | 1735 | `c2f82d7fb68d765d585d3feda2e093f1b1b1d09a04d9a66c9f56239b5c895422` |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` (producer envelope pin) | 93450 | 1629 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` |

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V7_BRANCH_LAUNCH_IMPLEMENTED
SAFE_TO_DISPATCH_GHA=no until a new Sol audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

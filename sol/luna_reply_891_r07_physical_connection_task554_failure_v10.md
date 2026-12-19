# Luna reply 891 — R07 physical connection v10 Task554 failure repair

READY_FOR_SOL_AUDIT: yes

Implemented the bounded v10 bundle only; no commit, push, dispatch, or GHA run
was performed.  The pinned Task554 source run remains `33677346616` / attempt
`1` / head `22c6dddb43d107c05e65f53ad898823ae8ebe276`, with overall
`status=completed`, `conclusion=failure`.  The five partial artifacts are
accepted only with that exact completed/failure conclusion.  Semantic checker,
Task712, P1, and optional resume retain success, success, success, and
`ANY_COMPLETED` typing respectively.

## Versioned receipts

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_canonical_p1_physical_connection_v6.py` | 68202 | 690 | `6c450c2d82f7ad5795d9188e2912a4587882ae3fb9351217f33393c96f75526a` |
| `search/check_d972_r07_canonical_p1_physical_connection_v7.py` | 100990 | 1768 | `b5b210f6063a8fed6172417d350510eeccbafa0f60e5e676aa2732fee5e8757e` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v10.yml` | 27315 | 362 | `7c84501dc66bba6c4040ae58e48dd0da3b7c261ea46b3df3447fb384057e3788` |

All three are UTF-8, BOM-free, CR-free, and final-LF terminated.  The workflow
uses launch/checkpoint/connection schema v6, the exact marker
`[task891-physical-connection-v10]`, and pins both new executable hashes.

Unchanged upstream source receipts retained by the workflow:

```text
p1-v10       154825 bytes / 3273 LF / af99dbb399a0f98ab70e240498fb7b934ce8e0af93e4930cd1dbd549177f750f
grade1-v4    144552 bytes / 3326 LF / 1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4
prebuild-v1  145917 bytes / 3499 LF / acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8
semantic-v5   41619 bytes /  382 LF / dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf
structural-v1 47995 bytes / 545 LF / 38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73
floor-v1      26235 bytes / 508 LF / 6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba
words        115928 bytes /    0 LF / 90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893
task712-v3    46179 bytes /  989 LF / 7d6243901ef34b5c00e56e7be517beb8775fe83aedd277b23c4ed4fb29a72b84
```

## Checks

- `py_compile` for both executables: PASS.
- Producer bounded self-test: PASS (`verified=false`).
- Independent checker bounded self-test: PASS (`verified=false`), including
  five named Task554 failure→success rejections and semantic/Task712
  success→failure rejections; all report `:identity`.
- Exact actual artifact JSON shape with numeric
  `workflow_run.repository_id=1312092366` and
  `workflow_run.head_repository_id=1312092366`: PASS in both expiry branches.
  The old invented nested `workflow_run.head_repository.full_name` shape is
  rejected.  Separate mutations of either repository id and artifact
  `id/name/size_in_bytes/digest` are rejected.
- Every embedded shell block: `bash -n` PASS (6/6, Git for Windows bash).
- Safe YAML parse: PASS.  No forbidden result (`connection`, grade2, A0,
  COMMON, cofinal, fake, Ihara, cross_checked, or verified) is declared.

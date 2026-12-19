# Luna reply 895 — physical connection v11 semantic artifact layout

Workflow-only repair completed. No executable, Git, credential, download, or
GHA changes/actions were made.

## Exact receipt

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v11.yml` | 27497 | 362 | `c7f3c9a8b728fa5ab0bd6be0b550b381e5b33d8ce1f59523dc04fb82b306fb74` |

The file is UTF-8, BOM-free, CR-free, and final-LF terminated.

## Semantic diff from v10

Only the requested changes are present:

- workflow name `v10` → `v11`;
- sole trigger marker `task891-physical-connection-v10` →
  `[task895-physical-connection-v11]` (count: 1);
- unchecked and candidate upload labels `v10` → `v11`;
- six `--semantic-receipts` arguments now resolve below
  `semantic/task729-six-receipts/`;
- `--semantic-checker-result` and
  `--semantic-checker-workflow-receipt` now resolve below
  `semantic/task757-checker-only-output/`.

All authority queries, repository guards, v6/v7 executable pins, schemas,
resource caps, resume boundary, and publication/checker commands are unchanged.

## Checks

- Safe YAML parse: PASS.
- All six workflow run blocks: `bash -n` PASS.
- Both embedded Python heredocs: compile PASS.
- Accepted producer-v6/checker-v7 compile: PASS.
- Producer bounded selftest: PASS (`verified=false`).
- Checker bounded selftest: PASS (`verified=false`).
- Temporary directory containing exactly the eight pinned nested paths: all
  eight revised arguments resolve; all eight old flat paths are absent: PASS.
- No production artifact was downloaded or opened.

READY_FOR_SOL_AUDIT=yes
PHYSICAL_CONNECTION=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

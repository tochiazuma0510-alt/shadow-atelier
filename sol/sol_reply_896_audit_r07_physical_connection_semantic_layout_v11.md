# Sol Task896 narrow release audit: physical-connection v11 semantic layout

## Ruling

**PASS.  The workflow-only v11 layout repair is accepted.  Root may commit
and push v11, then fire `[task895-physical-connection-v11]` exactly once on
`sol/r07-explicit-lift-20260825`.**

I audited only the five commissioned gates.  I used source inspection,
public run/job metadata, exact workflow extraction, bounded selftests, and an
external temporary eight-file fixture.  I did not implement, use Git/GHA,
download an artifact, or run the production path.

| Gate | Result | Exact evidence |
|---|---|---|
| **1. Exact v10 non-regression** | **PASS** | Replacing only the v11 workflow name, sole marker, two upload labels, and the eight revised CLI paths recovers the accepted v10 workflow byte-for-byte.  The complete v10->v11 unified diff has no other hunk. |
| **2. Fixed nested layout** | **PASS** | The six ordered receipt arguments are exactly `task729-six-receipts/{prepare-receipt,block-0-receipt,block-1-receipt,block-2-receipt,block-3-receipt,join-receipt}.json`.  The result arguments are exactly `task757-checker-only-output/independent-result.json` and `task757-checker-only-output/workflow-receipt.json`, all beneath the fixed download root `$RUNNER_TEMP/semantic`.  There is no basename search, wildcard, fallback, caller-selected root, move/copy, or artifact reshaping. |
| **3. Producer argument boundary** | **PASS** | A temporary external `semantic/` tree containing exactly those eight nested files was expanded through the exact Bash `args=(...)` assignment.  The six values immediately following `--semantic-receipts` appeared in prepare, block-0, block-1, block-2, block-3, join order; the next option/value pairs were checker result and workflow receipt.  All eight resolved to existing files.  Every old flat path was absent from both the fixture and v11 workflow. |
| **4. Retained v10 release gates** | **PASS** | Exact recovery establishes that authority conclusions (`Task554=failure`, semantic/Task712/P1=`success`, resume=`ANY_COMPLETED`), artifact/source/executable pins, both numeric repository-id guards, producer-v6/checker-v7 commands, O(B) implementation bytes, resume/checkpoint boundary, unchecked/final publication gates, `330m` command and `360m` job caps, and the final checker-success condition are unchanged.  Public metadata for failed run `33875933747/1`, job `101032793346`, independently confirms steps 1--16 passed, ordinary producer step 17 failed, and checker/final publication skipped; the commissioned log error names the old nonexistent flat `semantic/prepare-receipt.json`, exactly the repaired layout mismatch. |
| **5. Parse and bounded execution** | **PASS** | Safe YAML parsing gives string key `on`, the same exact branch filter, one job, and seven run scalars.  Git Bash `bash -n` passed all seven; both Python heredocs compiled.  The unchanged producer-v6 and checker-v7 bounded selftests both returned `selftest=PASS` with `verified=false`.  `[task895-physical-connection-v11]` occurs exactly once; the old v10 marker is absent, so ordinary pushes and old-marker pushes remain gated out. |

## Exact receipts

All listed files are BOM-free, CR-free, and final-LF terminated.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v10.yml` | 27315 | 362 | `7c84501dc66bba6c4040ae58e48dd0da3b7c261ea46b3df3447fb384057e3788` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v11.yml` | 27497 | 362 | `c7f3c9a8b728fa5ab0bd6be0b550b381e5b33d8ce1f59523dc04fb82b306fb74` |
| `search/d972_r07_canonical_p1_physical_connection_v6.py` | 68202 | 690 | `6c450c2d82f7ad5795d9188e2912a4587882ae3fb9351217f33393c96f75526a` |
| `search/check_d972_r07_canonical_p1_physical_connection_v7.py` | 100990 | 1768 | `b5b210f6063a8fed6172417d350510eeccbafa0f60e5e676aa2732fee5e8757e` |

This is only a workflow-layout release ruling; it is not a physical
connection result or grade-two decision.

VERDICT=PASS
IMPLEMENTATION_ACCEPTED=yes
SAFE_TO_PUSH_TRIGGER_GHA=yes
PHYSICAL_CONNECTION=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

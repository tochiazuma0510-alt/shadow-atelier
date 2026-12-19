# Luna reply 853 — actual P1 physical connection v3

Implemented the four authorized outputs. The v3 boundary now owns fresh-stage creation, binds the audited P1-v10 source, queries fixed and dynamic artifact identities before download, downloads/authenticates Task712, records per-offer P1/cache/ancestry receipts, uses reusable packed positioned reads for the v492 loop, authenticates a resume prefix in one chronological pass before truncating orphans, removes the checkpoint at promotion, and gates candidate upload on named producer and checker success.

The checker is a separate implementation: it does not import or execute producer v3, P1-v10, grade1-v4, prebuild-v1, semantic-v5, or their helpers. It reconstructs Task554 precision-one rows from sealed state blobs, independently evaluates the affine/Walsh/truncated-polynomial occurrence aggregation, applies the Task712 B tables as the pure-degree restriction, and replays packed lower-first reduction with exact offsets, lengths, padding, row hashes, EOF, counts, and rolling head.

## Bounded checks

| Check | Exit/result |
|---|---:|
| `python -B -m py_compile search/d972_r07_canonical_p1_physical_connection_v3.py search/check_d972_r07_canonical_p1_physical_connection_v3.py` | 0 |
| producer `--selftest` | 0 / `PASS`; fresh stage owns creation; pair node 0 = 1; pair node 3523 = 1; cross-directory resume byte equality |
| checker `--selftest` | 0 / `PASS`; positive adapter+checker fixture; pair calls = 9; node 0 = 1; node 3523 = 1; mutation classes = 8 |
| YAML parse | 0; 19 workflow steps |
| `bash -n` on each of 7 workflow `run:` scalars | all 0 (Git Bash) |
| producer `--benchmark` | 0; 8,001 triangular reductions; 3,722.751 reductions/s; 8,721.967 s projected for 32,469,711 reductions; `cap_fit_claim=false` |

The bounded fixture includes a scale-two pivot, a lower-dependent nonzero-top connection, a zero-top connection, packed padding rejection, and a negative-exponent polynomial check (`1+2u+u²`). The aggregate fixture has nonzero degree-0/degree-1 inputs and nonzero degree-1/degree-2 outputs.

## Resource/accounting boundary

The producer keeps coefficient/lower/top state file-backed and reads pivots with reusable packed buffers plus the 81-entry AXPY/scale lookup. The maximum candidate store account is 16,238,885 + 64,995,835 + 97,481,664 = 178,716,384 bytes. It does not retain all pivot rows as Python byte strings. P1 and Task554 blobs are mmap-backed; P1 validation and resume prefix authentication use one pass of packed bytes rather than repeated whole-store rehashes.

## Receipts

All listed files are LF-only, BOM-free, and CR-free.

| File | SHA-256 | bytes | LF |
|---|---|---:|---:|
| `search/d972_r07_canonical_p1_physical_connection_v3.py` | `b27405beec551295526201f19866db9144f0d35b9101b4999773faea1561d3d1` | 55479 | 528 |
| `search/check_d972_r07_canonical_p1_physical_connection_v3.py` | `77909ae67563b35b4508dd652f96fcd6e6a19a5885295bd6b9edd3caa4f4d11a` | 70607 | 1314 |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v3.yml` | `72f2654460aaf1d6ad03478bdc6a4ca8cf1cbb5feca610f90474073bbafadf35` | 22763 | 311 |

Pinned runtime receipts used by the workflow:

| Source | SHA-256 | bytes | LF |
|---|---|---:|---:|
| P1-v10 | `af99dbb399a0f98ab70e240498fb7b934ce8e0af93e4930cd1dbd549177f750f` | 154825 | 3273 |
| grade1-v4 | `1fb4b29691f448782e7f7e2e2282e7067282bc619fb34b7214089c5a73e24dc4` | 144552 | 3326 |
| prebuild-v1 | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` | 145917 | 3499 |
| semantic-v5 | `dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf` | 41619 | 382 |
| structural-v1 | `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73` | 47995 | 545 |
| floor-v1 | `6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba` | 26235 | 508 |
| words | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` | 115928 | 0 |

Fixed authority constants are bound in the workflow: Task554 run `33677346616/1` with five artifact ids `9865061266, 9865238399, 9865242284, 9865193269, 9865239848`; semantic checker artifact `9918207444`; Task712 artifact `9915928157`. The P1 candidate remains manual-input driven but every supplied identity is checked against the completed run and artifact API records and the launch manifest is generated from those normalized records.

No production artifacts were downloaded and no GHA run was dispatched in this commission. Therefore the remaining boundary is the actual GHA P1 artifact, Task554 roots, semantic receipt bundle, and Task712 archive being available and passing the newly added runtime gates, followed by Sol's independent audit and a real 8,059-offer producer/checker run.

SAFE_TO_DISPATCH_GHA=no until independent Sol(max) audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V3_IMPLEMENTED_AUDIT_REQUIRED

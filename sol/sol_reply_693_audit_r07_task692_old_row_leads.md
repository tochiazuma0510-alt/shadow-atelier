# Sol(max) Task693: Task692 actual old-row lead-scan audit

## Verdict

`verified=false`

The reported 2,014-row census and all four canonical digests are correct, and
the coordinate calculation agrees with v480.  The candidate nevertheless
fails this slice because the bytes consumed by the new scan are not bound to
their authenticated receipts, and the first-nonzero primitive can return
before seeing a later byte 81.  The advertised duplicate-lead edge fixture
also does not traverse the production diagnostic logic.

No code, workflow, GHA, git operation, full 200 MB replay, or v220 change was
performed.  The first-rung numerator remains `1/6`; A0 actual remains `0/1`.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | `34687` | `418` | `bd1cc290888c66c945c9ee976133dc177caf69fc2fe867b95f6c9e5e90494448` |
| `sol/proof_r07_grade2_lazy_presentation_interface_v480.md` | `7981` | `228` | `46b917a2e353951b0a345f3469c1e145408f31d0a53933241b2cf9ef438ddcea` |
| `sol/luna_task_692_r07_grade2_prepare_old_row_lead_scan.md` | `1989` | `35` | `2efc195d27a22dc31397e5b5093460bc189f664328ebcf264f1203c09ef0a213` |
| `sol/luna_reply_692_r07_grade2_prepare_old_row_lead_scan.md` | `1920` | `42` | `e6c0423e19de1baf0add708f251dd1623f969fbd6ed64ccd5cec0a607467b210` |
| accepted Task691 audit reply | `5029` | `109` | `50b5bb9ee4b08b5fb92635467a8ae8d833d2fea61bbdb118f0352dcd235e9a27` |

All five inputs have a final LF.

## Passing coordinate and actual-data checks

The static row layout is correct:

- `packed_first_nonzero` decodes least-significant trit first;
- each lower row is read as 1,514 bytes, i.e. 6,056 trits, and each complete
  degree-one companion as 18,144 bytes, i.e. 72,576 trits;
- the lower row is split at byte 1,512 into 6,048 owning degree-zero trits and
  the final two bytes containing exactly eight auxiliaries;
- the three candidate leads are mapped exactly as v480 requires:
  `6048*a+q`, `24192+q`, and `96768+r`, and their minimum is selected;
- sequential reads plus the final one-byte EOF checks implement the exact
  row-major offsets `[1514*p,1514*(p+1))` and
  `[18144*p,18144*(p+1))`; short rows fail the exact packed-row length gate.

Before global competition, every actual lower row was nonzero, its local
first nonzero coordinate equalled the declared DAG lead, and its local lead
coefficient was one.  Global coefficient two is correctly retained as a
typed diagnostic rather than used to reject the raw source.

I independently scanned only the canonical 15,398,340-byte body and the
eight old lower/companion blobs (39,591,212 bytes total), using a read-only
decoder that shares no candidate helper.  I did not read the residual or four
large packet blobs.  The block census was:

| character | rows | actual global-lead kind |
|---:|---:|---|
| 0 | 505 | 503 degree-zero, 2 auxiliary |
| 1 | 503 | 503 degree-zero |
| 2 | 503 | 503 degree-zero |
| 3 | 503 | 503 degree-zero |

The two auxiliary cases are character-0 pivots 0 and 1: declared local leads
6,054 and 6,055 map to global leads 96,774 and 96,775, while their complete
degree-one companions are zero.  Thus the last two auxiliary bytes and the
competition rule are exercised by actual data rather than inferred from a
summary.

The independent result exactly matches Task692:

```text
rows                              2014
distinct global leads             2014
coefficient-one global leads      2014
duplicate count                      0
collision / nonnormal examples    [] / []
global leads+coefficients SHA-256  1be9a7a806fbb70f5d9825d865004b049d8c0d092a840a0c31ce951b4d5976ee
coefficient-one row/lead SHA-256   37b054b104688d71d9ee6f3bf356bc06a3e8915156b18ca22c68b86cdb3f91e1
duplicate-list SHA-256             37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570
local-lead SHA-256                 b770c161cf5e3628e0628367b1fd16f59008066dd3d2a361b29710514578f68a
```

Under v480's explicit nonzero/normalized/distinct-lead requirement,
`global_echelonicity=true` is therefore an actual-data result.  Production
computes it from the completed lead census and returns it in the typed
diagnostic; it is neither a body input nor a rejection condition.

The scan retains only one lower slice, one companion slice, the 2,014 small
lead records, and bounded diagnostic examples, not a family-wide dense
matrix.  Task692's elapsed time and process peak RSS are honestly typed run
receipts; they were not rerun here.

## F693-1: the scanned bytes are not authenticated

Production first completes `authenticate_prepare_blobs`, closes those file
handles, and only then calls `scan_old_rows`.  The latter reopens all eight
old blobs.  It checks regular type and takes a new before/after identity pair,
but it neither hashes the bytes it scans nor compares its new before identity
with the identity authenticated by the earlier pass.  A same-name file
replacement between the two passes can therefore be stable throughout the
second pass yet supply unauthenticated lead data.  The content-addressed
filename and exact roster do not authenticate replacement contents.

There is a concrete canonical-byte failure inside that same boundary.
`packed_first_nonzero` tests a byte only when its loop reaches it and returns
immediately upon the first nonzero trit.  The bounded call

```python
packed_first_nonzero(bytes([1,81]), 8)
```

returns `(0,1)` instead of rejecting byte 81.  Consequently a replacement
with an early nonzero and a later invalid byte can enter the lead diagnostic.
The earlier Task676 byte-81 fixture proves only the already-closed
authentication pass; it does not bind this new reopening.  This violates
Task692's explicit packed-primitive requirement and regresses the accepted
Task689/691 single-authenticated-consumption boundary.

Minimal repair: authenticate the exact bytes consumed by `scan_old_rows`.
During those same row reads, inspect every byte before any first-nonzero early
return, accumulate exact counts and SHA-256 for each lower/companion file,
and compare them with the typed receipts at EOF while retaining the current
before/after identity check.  Equivalently, fuse lead extraction into the
original authenticated stream.  Add the late-byte counterexample above to a
live bounded fixture.  No general file framework is requested.

## F693-2: duplicate diagnostic fixture is not on the production path

The degree-zero, degree-one-before-auxiliary, auxiliary-only, coefficient-two,
zero-lower, and wrong-declared-lead cases all call the production
`analyze_old_row` helper.  The advertised duplicate case does not.  It merely
forms `observed+[observed[0]]` and evaluates a separate `len-set` expression.
It never reaches production's `by_lead`, `collisions`, collision digest,
bounded examples, or `global_echelonicity` calculation.  Thus the selftest
field `duplicate_global_leads=1` can remain green if the production diagnostic
regresses.

Minimal repair: factor the small lead-summary operation used by production,
then send the duplicate list through that same helper and require duplicate
count one, the exact collision row list/digest, and
`global_echelonicity=false`.  Sending the existing coefficient-two case
through it should likewise require one nonnormalization example and a false
boolean.  This is only the charged edge-fixture wiring.

## Bounded regression evidence and scope

- External-cache serial `py_compile`: PASS.
- Full bounded selftest: exit 0, `status=PASS`.
- Task690 matrix is unchanged: input 6, typed blob 11, roster 11,
  expression/DAG/record 25, file safety 7, envelope 10.
- New fixture receipt is `kinds=3`, `coefficient_two=1`, `rejections=3`, and
  `duplicate_global_leads=1`; F693-2 explains the last field's insufficiency.

The Task673/676/678/686/682/690 validators and accounting remain present.
The new unauthenticated reopening is the sole prior-boundary regression found.
Four new blocks, an independent checker, and terminal promotion remain out of
scope and receive no verdict.  No unrelated hardening is requested.

FAIL_OLD_ROW_LEAD_SCAN

# Sol Task858 hostile release audit: actual P1 physical connection v3

## Ruling

The release is rejected on correctness, independently of its unresolved
resource envelope.  The public Ubuntu workflow cannot reach production offer
0: its literal grade1-v4 SHA is not the SHA of the tracked file, and after that
is repaired the real producer's source receipt has six keys while the
transducer accepts exactly five.  More seriously, the independent checker does
not enforce the lower-first recurrence: a bounded candidate with two identical
lower rows, true rank one and no connection was accepted as rank two.  Hence
this is not merely `BLOCKED_RESOURCE`.

I read the commissioned v530/v492/v532 contracts, Task848 rejection, Task853
commission/reply, and all three v3 release files completely.  I did not use
git, run or dispatch GHA, open the 841 MB archive, or download any production
artifact.

## Gate table

| Task853 load-bearing gate | Result | Actual-path evidence |
|---|---|---|
| Fresh node zero | **FAIL** | Fresh stage ownership itself is repaired (`workflow:265-271`, producer `433-438`).  But workflow source authentication uses the wrong grade1 SHA (`workflow:67,220-233`), and the real `pair`/`transduce` receipt shapes then disagree (`producer:292,361-364,446`).  The committed selftest uses the injected five-key shortcut and masks both failures (`producer:354-360,486-488`). |
| Immutable GitHub authority for dynamic P1, five Task554 artifacts, semantic checker and Task712 | **PASS by static inspection** | `run_query` and `artifact_query` compare repository, run/attempt/head/status/conclusion and id/name/bytes/digest/expiry/run binding before download (`workflow:127-154`); the launch is made from queried JSON (`247-263`).  This does not cure the later local-byte pin failure. |
| Literal executable/runtime identities | **FAIL** | Tracked grade1-v4 is `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4`; producer, checker and workflow pin `...2e7f7e2e...` instead (`producer:68`, `checker:69`, `workflow:67`).  P1-v10 itself has the correct `...2e7f7f2e...` value (`P1-v10:41,145,154`).  All other advertised SHA/bytes/LF receipts matched. |
| Exact 8,059-row P1 instruction/cache ancestry | **FAIL on the actual boundary** | The chronological 8,059-row cache/hash/rolling/EOF scan is present (`producer:273-295`) and `pair` compares packed precision-one and cache receipts (`357-364`).  However the wrong grade1 identity makes a genuine P1-v10 manifest fail `semantic_file_hashes`/`imports` (`278-280`), and the extra `node` inserted at `292` makes every real returned source receipt fail at `446`. |
| Complete v530 occurrence aggregation | **PASS as arithmetic, not as a runnable release** | An independent dense random-row comparison of checker `aggregate` with pinned `aggregate_precision2` agreed in all four outputs `(8064,24192,48384,4)`.  Both directions include the lower-degree prefix mixing.  The actual producer is stopped by the two wiring failures above. |
| Actual Task712 pure-grade restriction | **FAIL** | Producer and checker test only the first encountered P1 vector of each character (`producer:362-363`; `checker:955-961`) and compare only `B_character(d2[character])`.  This is at most four vector spot checks, not v530 (2.1)'s `sum_a B_a(d2[a])` map identity or the required comparison on all structural table records. |
| Exact lower-first v492 recurrence | **FAIL overall (producer core passes; checker fails)** | Producer selects the current first lower coordinate and its registered pivot and synchronizes all three AXPYs/scales (`447-457`).  Checker merely executes the listed parents (`checker:1109-1118`); its `leads` map is never consulted (`1082,1145`).  It neither requires the current lead's unique pivot nor the current leading scalar, and it permits duplicate pivot leads.  The bounded true-rank-one counterexample below was accepted as rank two. |
| File-backed reusable packed reads and packed scale | **FAIL on Ubuntu** | Reusable NumPy buffers and the 81-entry scale table exist.  But stores use default buffered `open` (`producer:194-195`), append without flush (`196-197`), then Linux uses raw-fd `os.preadv` (`198-203`).  A newly appended pivot is not kernel-visible before the next reduction; the simulated Linux branch returned `store_eof`.  Also every one of the three hot-path AXPYs revalidates both whole rows with `np.any` (`170-173`), contrary to once-at-append/resume validation. |
| Measured actual-loop performance and honest projection | **PASS for honesty; cap fit fails** | This audit measured 8,001 reductions in 2.12324 s, 3,768.30 reductions/s, projecting 8,616.55 s = 143.61 min for 32,469,711 reductions.  That already exceeds the workflow's 135-minute producer timeout (`workflow:286`) before source and checker.  A bounded checker replay measured 4,741.23 reductions/s, a separate 6,848.38 s upper-envelope projection.  No reduction-count bound or combined producer/checker fit exists; `cap_fit_claim=false` is honest. |
| One-pass authenticated resume | **FAIL** | Store/instruction prefixes are scanned and hashed once before orphan truncation (`producer:407-430`), which is good.  But resume then advances a generator by calling `next` `cursor` times (`441`), recomputing every old `PhysicalSource.pair` instead of starting source evaluation at `cursor`.  Runtime receipts put resolved absolute paths in pins (`117-123,374-376,501`), while the cross-directory fixture uses dummy pins (`489-496`).  `head_link` only repeats two rolling values and does not authenticate a prior checkpoint HEAD (`387-392,408`), and `rss_bytes` is always zero (`388`). |
| Exact candidate EOF/store/head/roster and named upload gate | **FAIL overall (producer boundary passes; checker boundary fails)** | Producer emits exact store/EOF/final-head receipts, deletes the unchecked checkpoint, checks the five-file roster, and the workflow gates upload on named producer/checker outcomes (`producer:461,500-507`; `workflow:296-309`).  Checker checks store digests and final head, but never compares manifest `p1_identity` or `task712` with independently reconstructed identities (`checker:1052-1061`) and checks only that five named files exist, not that no sixth file exists (`1062-1065`).  Bounded forged identities and an extra file were both accepted. |
| Genuinely nonimporting checker and production-validator fixtures | **FAIL** | The checker genuinely does not import producer/upstream executable helpers and its independent occurrence formula matched the pinned implementation.  But its positive selftest uses `FixtureSource`, not `PhysicalSourceAdapter`, and calls node 3523 manually after the candidate replay (`1162-1178,1252-1258`).  It has no real Task554/P1/Task712 adapter fixture.  Its mutation set omits wrong types and exact recurrence/duplicate-lead mutations (`1259-1274`); a boolean `offer=true` at record 1 was accepted. |
| Material memory/store route | **PASS** | Pivot state is file-backed and only three reusable pivot buffers are resident.  The maximum raw stores are correctly bounded by 178,716,384 bytes.  No resident all-pivot or all-P1 dense matrix was found. |

## Bounded reproductions

| Check | Result |
|---|---|
| External-pycache `py_compile` of producer/checker | exit 0 |
| Producer `--selftest` | exit 0; printed node 0/3523 = 1/1, but only through injected rows; benchmark 8,001 reductions / 2.12324 s |
| Checker `--selftest` | exit 0; printed 9 calls, but all are `FixtureSource` calls |
| YAML `BaseLoader` parse | exit 0; 1 job, 19 steps, 7 `run:` scalars |
| Git Bash `bash -n` on all 7 scalars | 7/7 exit 0 |
| SHA/bytes/LF/CR/BOM recomputation | the three v3 file receipts match Reply853; all runtime pins match except grade1-v4 as detailed above |
| Dense independent aggregate comparison | `aggregate_equal=True` for all four outputs |
| Actual source-receipt boundary fixture | six-key metadata matching `validate_p1` output raised `ValueError: source_receipt_shape` |
| Linux positioned-read visibility fixture | after one 2,015-byte buffered append, kernel-visible length was 0 and the `preadv` branch raised `ValueError: store_eof` |
| Resealed canceling-reduction mutation | checker returned `PASS` after inserting `[pivot,1],[pivot,2]` |
| Duplicate-lead mathematical counterexample | two identical lower rows; checker returned `PASS`, claimed rank 2/dependent 0; true rank 1/kernel dimension 1 |
| Resealed wrong-type mutation | record 1 with JSON `offer:true` returned `PASS` |
| Candidate boundary mutations | extra sixth file and forged `p1_identity`/`task712` each returned `PASS` |

The checker counterexample is semantic, not cosmetic: by accepting a second
pivot at an already registered lead, it can overstate `rank` and omit genuine
kernel connections, so it does not establish `connections=8059-rank` or
`g(ker ell)`.

## Smallest load-bearing repair list

1. In producer/checker/workflow, replace the grade1 pin by the tracked/P1-v10
   SHA `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4`,
   then refresh the changed v3 executable/workflow receipts.  Make
   `validate_p1`'s per-offer metadata and `transduce`'s exact source schema
   identical (remove `node` from the returned receipt or declare/check it on
   both producer and checker sides).
2. Open the positioned-read stores unbuffered, or otherwise make every
   appended pivot kernel-visible before `preadv`.  Remove whole-row range
   scans from each AXPY; retain canonical validation at append and authenticated
   resume.  Rebenchmark the real producer and checker loops and establish a
   combined workflow envelope before dispatch.
3. In checker replay, before every listed reduction recompute the current
   first nonzero lower coordinate, require its unique registered pivot id and
   exact scalar, and forbid duplicate pivot leads.  Require plain JSON types,
   bind `p1_identity` and Task712 receipts, and reject extra candidate files.
   Add the duplicate-lead, boolean, forged-identity and exact-roster mutations
   to the committed production-validator selftest.
4. Replace the four Task712 spot vectors with the exact v530 restriction gate:
   compare the complete structural map/table records, with the row formula
   using `sum_a B_a(d2[a])`.  Exercise that production validator in the
   permanent positive and mutation fixtures.
5. Make resume pins path-free and normalized, bind the digest of the actual
   prior checkpoint HEAD and a real Linux RSS value, and start source
   evaluation directly at `cursor`.  Run the cross-directory fixture with the
   production-shaped pins rather than `{"fixture":"resume"}`.

```text
VERDICT=FAIL
SAFE_TO_DISPATCH_GHA=no
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

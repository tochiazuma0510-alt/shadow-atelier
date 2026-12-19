# Sol Task866 hostile release audit: actual P1 physical connection v4

## Ruling

The release is **not safe to dispatch**.  The corrected grade1-v4 pin is
right, but the tracked v4 producer and checker no longer have the byte
receipts pinned by the workflow, so the immutable-source step fails before
production.  Independently, both Task712 readers reject the genuine 40-file
name/width dialect before any restriction check: `T_adj_a0_t0.jsonl` is parsed
with `name.split("a",1)`, yielding `"dj"`, and the `B_adj` dimensions are also
reversed.  The retained duplicate-lead fixture is not the promised
true-rank-one counterexample, and there is no permanent forged-Task712
mutation.

I read Task866, Reply858, Task/Reply862, v530, v532, and all three v4 release
files completely.  I used no artifact, production run, Git, GHA, credentials,
or repository-local temporary data.

## Five repair groups

| Task858 repair group | Result | Exact evidence |
|---|---|---|
| 1. Pins and actual P1/source dialect | **FAIL** | Grade1-v4 really is `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` (`producer:68`, checker `70`, workflow `74`).  The real producer metadata is the same six keys at every node (`producer:289-296,404-414,520-524`) and the independent adapter constructs those six keys (`checker:1003-1039,1052-1071`); booleans and five-key receipts are excluded by `plain_int`/exact sets.  But workflow `92-97,247-253` pins producer `(62422,595,a6f0...)` and checker `(84379,1489,a01b...)`, while the actual bytes are `(63859,621,3f2b...)` and `(84424,1489,0b0c...)`.  Thus its literal preflight necessarily aborts.  The committed positives use `bounded_fixture`, not the real artifact path (`producer:580-588`; checker `1419-1424`). |
| 2. Positioned I/O, packed kernel, memory and cap | **PASS** | Stores are unbuffered and validate once on append (`producer:196-206`); authenticated resume validates stored rows (`487-505`); the three AXPYs contain no row scan (`171-175,535-544`).  Only offset maps and three pivot buffers are retained (`493-501,535`), with maximum raw stores `8059*(2015+8065+12096)=178,716,384` bytes.  A simulated `preadv` run reduced offer 1 using the just-appended pivot: 3 positioned reads, first `(offset=0, bytes=2015)`, `reductions=1`.  Actual-callable benchmarks are below. |
| 3. Exact lower-first replay and terminal binding | **FAIL (core passes; retained gates fail)** | The checker recomputes the current lead, unique pivot, and exact scalar before every reduction and forbids a registered remainder lead (`checker:1221-1238,1255-1268`); it binds independently supplied P1/Task712 identities and the exact recursive five-file roster (`1144-1175`).  Independent resealed mutations rejected wrong parent/scalar and cancellation with `candidate_lower_first_parent`, a genuine identical-row true-rank-one/claimed-rank-two candidate with `candidate_unreduced_or_duplicate_lead`, boolean offer with `record_shape`, forged P1 and Task712 with `candidate_manifest`, and a sixth file with `candidate_exact_roster`.  However the permanent `make_duplicate_lead_candidate` appends a third lower row while claiming two (`1376-1395`), so it rejects merely as `store_receipt_shape`; its source `fixture_pairs(2)` is rank two, not two identical rows.  The permanent suite tests forged P1 only (`1437`) and omits forged Task712. |
| 4. Complete Task712 restriction | **FAIL** | The pinned Task712 producer emits `T_adj_*` and emits `B_adj` with `48384 -> 36288` (`d972_r07_grade2_forward_adjoint_maps_v3.py:662-680`; its SHA is pinned by the Task712 workflow).  Both v4 readers parse the first `a` in `adj` (`producer:314-317`; checker `664-670`) and then assume `B_adj` is `36288 -> 48384`.  A bounded canonical 40-table roster with the genuine directions made both constructors reject with `ValueError: invalid literal for int() with base 10: 'dj'`.  Even after that, the adapter compares only the first encountered P1 `d2` vector (`producer:412-413`; checker `1024-1030`), not equality of the complete linear map.  The positive uses empty tables and zero `d2` (`producer:378-409`; checker `890-909`), and mutation `checker:1440-1441` is a malformed standalone descriptor/nonexistent path, not a rows-preserving production-validator mutation. |
| 5. Checkpoint/resume and upload boundary | **PASS** | Pins are recursively path-free (`producer:433,437-444,592-594`); each checkpoint records the SHA of the actual previous checkpoint (`467-472,529-550`), Linux RSS comes from `/proc/self/statm` (`447-464`), and source calls begin at `range(cursor,...)` (`527-537`).  An independent cross-directory run observed `previous_head == SHA(actual prior checkpoint)`, resume calls exactly `[4,5,6,7]`, and byte equality for all five candidate files; a pre-existing fresh stage was rejected.  Candidate publication deletes the unchecked checkpoint, checks the exact roster, then directory-renames (`598-600`); workflow prefix/candidate uploads are separated and the candidate requires named producer and checker success (`307-329`). |

## Literal receipts and bounded executions

All rows below have `CR=0`, no BOM; all end in LF except the words JSON.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| P1-v10 | 154825 | 3273 | `af99dbb399a0f98ab70e240498fb7b934ce8e0af93e4930cd1dbd549177f750f` |
| grade1-v4 | 144552 | 3326 | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |
| prebuild-v1 | 145917 | 3499 | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` |
| semantic-v5 | 41619 | 382 | `dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf` |
| structural-v1 | 47995 | 545 | `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73` |
| floor-v1 | 26235 | 508 | `6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba` |
| words JSON | 115928 | 0 | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |
| v4 producer | 63859 | 621 | `3f2b29acd2d019b2d1d63e274da602deea78a9111b979f30f048019db5482da7` |
| v4 checker | 84424 | 1489 | `0b0c3e28a053d652ad51fa24e72bddc0b80b08ac0f0a5e8ec91340da044956ea` |
| v4 workflow | 24157 | 331 | `3836678f1431310cdc717477d64334e15abe3dcb068c19820e5ed52c359e5ffe` |

External-pycache `py_compile` and both selftests exited 0.  PyYAML
`BaseLoader` found one job and seven `run:` scalars; Git Bash `bash -n -c`
returned 0 for all 7/7.

The exact upper envelope is
`8059*8058/2 = 32,469,711`.  This audit measured producer `transduce` at
8,001 reductions / 1.786273800 s = 4,479.156555/s, projecting
7,249.068123 s = 120.817802 min, and checker `check_candidate` at 8,001 /
1.833755600 s = 4,363.176860/s, projecting 7,441.759077 s = 124.029318
min.  Their combined 1.25-safety projection is 306.058900 min.  The workflow's
advertised rates recompute to 308.177335 min; this leaves 51.822665 min under
the 360-minute job cap for setup/download/selftest/upload, while the producer
alone is well below its 330-minute command cap.  This is a bounded capacity
receipt, not production timing or a connection result.

The minimum release repair is: refresh the two executable receipts everywhere;
parse Task712 names/directions and `B_adj` dimensions exactly, then implement a
complete structural map comparison with a production-path positive and a
rows-preserving mutation; and replace the mislabeled duplicate fixture plus
add the forged-Task712 permanent mutation.  No broader hardening is requested.

VERDICT=FAIL
SAFE_TO_DISPATCH_GHA=no
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

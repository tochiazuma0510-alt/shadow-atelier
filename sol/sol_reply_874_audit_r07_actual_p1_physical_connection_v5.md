# Sol Task874 hostile release audit: actual P1 physical connection v5

## Ruling

**FAIL.  The v5 release is not safe to dispatch.**  There are two independent,
local fatal blockers; either one prevents the authorized run from producing an
accepted candidate.

1. The workflow's `Prepare canonical launch and fresh/resume boundary` Python
   heredoc is not executable.  At workflow line 277, `source_paths = ...` has
   eleven leading spaces while the surrounding top-level Python lines have ten.
   After YAML block indentation is removed this is a stray one-space indent.
   Compiling the exact parsed heredoc fails at its line 10 with
   `IndentationError: unindent does not match any outer indentation level`.
   Thus the job stops before the producer.
2. The independent checker's production complete-map path calls
   `physical_index(...)` at checker line 644, but that name is nowhere defined
   or imported.  The real call chain is `PhysicalSourceAdapter.__init__`
   (995--997) -> `validate_complete_task712_maps` (849--859) ->
   `occurrence_records` (629--652), and a direct bounded invocation fails with
   `NameError: name 'physical_index' is not defined`.  Thus, even after the
   workflow indentation is corrected, the ordinary production checker cannot
   construct its source adapter.

The minimum release repair is exactly those two local corrections followed by
refreezing the affected checker/workflow receipts.  No general hardening is
requested.  I read every commissioned input completely and used no production
artifact, Git, GHA, credentials, or repository-local temporary data.

## Required gate results

| Gate | Result | Exact evidence |
|---|---|---|
| Immutable source pins | **PASS** | The exact workflow preflight scalar exited 0 against the current tree.  Its final pins equal the independently recomputed producer `(68162 bytes, 689 LF, 26fee30c...)` and checker `(93450 bytes, 1629 LF, 9bffba99...)` receipts. |
| Genuine Task712 roster/dialect | **PASS** | I constructed the exact external 40-name roster in Task712 producer/workflow order and passed it through both v5 `Task712Tables` constructors.  Both accepted all `T_fwd/T_adj` and `B_fwd/B_adj` names; both give `B_adj_a0.jsonl : 48384 -> 36288`.  Independently resealed swapped `B_adj` widths and a changed direction were rejected as `task712_table_receipt`; a changed descriptor name was rejected as `task712_descriptor_roster`. |
| Complete structural map | **FAIL** | The producer really compares all four `B_fwd` record lists and explicitly traverses `4*36288 = 145152` source columns (producer 415--438, invoked at 500).  The checker contains an independent occurrence reconstruction, but its production invocation dies on the undefined `physical_index` before comparison.  Supplying only the evident coordinate formula in memory for diagnosis made all four 36,288-entry maps agree, confirming that the blocker is the missing production symbol rather than a discovered arithmetic mismatch.  The committed selftest's tiny positive/mutation calls lower-level parser/comparator functions directly (1519--1558) and therefore does not exercise the failing production call chain. |
| Permanent identical-row fixture | **PASS** | Independent inspection/execution confirmed two identical nonzero lower offers, true rank one, a forged manifest claim of rank two/dependent zero, two coherent lower rows and coherent coefficient/lower/top receipts.  The ordinary validator rejected at `candidate_unreduced_or_duplicate_lead`, before any store replay mismatch. |
| Forged identities | **PASS** | Independently resealed forged P1 and forged Task712 manifests both reached ordinary `check_candidate` and both returned exactly `candidate_manifest`. |
| Task866 retained transducer gates | **PASS at source/fixture level** | Producer stores are unbuffered and use Linux `preadv` into three reusable packed pivot buffers; AXPY uses the 81-entry lookup without validation scans/copies in the hot operation; resident pivot metadata is O(B).  Lower-first parent/scalar replay and scale-two are checked before stored-row equality.  An instrumented bounded checkpoint run observed cursor 4, generation 1, `previous_head == SHA-256(actual prior checkpoint)`, positive RSS, path-free pins, resume calls exactly nodes 4--7 once, and byte equality of the five candidate files across directories.  Candidate roster deletion/rename and named-success publication order remain as in Task866.  These facts do not cure either fatal release blocker above. |
| Compile/selftests/YAML/shell/capacity | **MIXED / release FAIL** | External-pycache `py_compile`, both selftests, PyYAML `BaseLoader` (`jobs=1`, `run_scalars=7`), and Git Bash `bash -n` on all 7 scalars passed.  Exact embedded-Python compilation then exposed the workflow failure above; `bash -n` does not validate Python inside a heredoc. |

## Literal receipts and bounded capacity

All three v5 files are LF-only, have no BOM/CR, and end in LF.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_canonical_p1_physical_connection_v5.py` | 68162 | 689 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` | 93450 | 1629 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v5.yml` | 24517 | 335 | `cdc447950ae4fdeeb86edc285bbc65078b472839542e3535d1c41058bdca7468` |

The exact envelope recomputes as
`8059*8058/2 = 32,469,711`.  Separate actual callable benchmark runs gave:

- producer: 8,001 reductions / 1.792192200 s = 4,464.364927/s;
  envelope 7,273.086213 s = 121.218104 min;
- checker: 8,001 reductions / 1.843329300 s = 4,340.515826/s;
  envelope 7,480.611130 s = 124.676852 min.

The 1.25 combined projection is 307.368695 minutes.  The producer projection
fits its 330-minute command cap, and the combined projection leaves 52.631305
minutes under the 360-minute job cap for setup/upload.  Capacity therefore
passes; this is only bounded sizing and does not offset the deterministic
workflow/checker failures.

VERDICT=FAIL
SAFE_TO_DISPATCH_GHA=no
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

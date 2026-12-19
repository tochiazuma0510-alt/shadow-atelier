# Sol Task876 hostile release audit: actual P1 physical connection v6

## Ruling

**PASS.  The two Task874 blockers are repaired and the retained release gates
have not regressed.  One v6 GHA run is safe to dispatch against the fixed P1
artifact `9931437113`.**

I read every commissioned input completely and audited only the two repairs
and the previously passing gates.  I did not open a production artifact, run
GHA, use Git or credentials, implement a change, or inspect/alter a production
candidate.

## Repaired blockers

1. **Independent physical coordinate index: PASS.**  The v6 checker defines
   its own `physical_index` with the exact formula

   ```text
   ((((character * 2 + block) * 2 + component) * 6 + monomial) * 504) + psl
   ```

   and `occurrence_records` calls it.  An AST import audit found only standard
   library/NumPy imports and no producer import, dynamic import, or `exec`.
   I directly invoked the ordinary bounded production-shaped
   `PhysicalSourceAdapter.__init__ -> validate_complete_task712_maps ->
   occurrence_records` chain.  It made 145,152 local-index calls, covered all
   48,384 distinct physical coordinates with range `0..48383`, and agreed with
   the separately literal fixed-layout oracle on all 145,152 entries and all
   `4 * 36288 = 145152` source columns.  Temporarily replacing the local index
   by `index + 1` made the same constructor reject exactly at
   `task712_complete_map_a0:entry`.

2. **Exact workflow heredocs: PASS.**  PyYAML `BaseLoader` parsed the exact v6
   bytes as one job with seven `run` scalars.  After YAML block indentation was
   removed, I extracted both `<<'PY'` bodies and compiled both; the repaired
   `source_paths` line has zero Python indentation.  I then executed the exact
   launch-builder body with bounded injected authority metadata.  It completed
   the ordinary path, wrote nine source receipts including the v6 checker, and
   wrote the producer-required two-entry executable roster consisting of the
   unchanged v5 producer and v5 checker.  Git Bash `bash -n` passed on all
   seven exact parsed shell scalars.

The exact immutable-source heredoc also executed successfully against the
current tree and authenticated all 11 final source/executable files.

## Retained release gates

| Gate | Result | Audit evidence |
|---|---|---|
| Genuine Task712 roster/directions/dimensions | **PASS** | An independently constructed exact 40-name roster was accepted by both the unchanged producer and v6 checker constructors: 16 `T_fwd`, 16 `T_adj`, four `B_fwd`, and four `B_adj` tables.  The `B_fwd` dimensions are `36288 -> 48384`; `B_adj` is `48384 -> 36288`; all `T` maps are `36288 -> 36288`. |
| Complete structural comparison and resealed mutation | **PASS** | The ordinary constructor comparison covered 145,152 columns/entries.  Independently changing one coefficient in a complete 36,288-row `B_fwd_a0` table, then recomputing its body, EOF, byte, and SHA receipts, passed the table parser but was rejected semantically at `task712_resealed_full_mutation:entry`. |
| True-rank-one duplicate fixture | **PASS** | The two lower inputs were byte-identical and nonzero, hence true rank one.  The honest fixture had `(rank, dependent)=(1,1)`.  A fully resealed forged `(2,0)` candidate with two identical stored lower rows and coherent coefficient/lower/top/instruction receipts was rejected exactly at `candidate_unreduced_or_duplicate_lead`. |
| Forged identities | **PASS** | Separately resealed forged P1 and Task712 identities both reached ordinary `check_candidate` and both rejected exactly at `candidate_manifest`. |
| Positioned O(B) transducer | **PASS** | The producer is byte-identical to the Task874-audited file.  Its stores remain unbuffered, the `preadv` positioned-read branch was exercised, the three packed pivot read buffers are allocated once and reused, and resident pivot/lead metadata remains O(B).  The producer selftest passed with the reusable packed lookup and scale-two lookup. |
| Checkpoint/resume | **PASS** | An instrumented bounded stop produced `(cursor,generation)=(4,1)`; its `previous_head` equalled SHA-256 of the captured prior checkpoint bytes, its head link agreed, pins were path-free, and `rss_bytes > 0`.  After adding trailing store data, authenticated resume requested nodes 4--7 exactly once and the five candidate files were byte-identical to the uninterrupted run. |
| Roster/publication | **PASS** | The five-file exact candidate roster is retained.  Workflow order is producer -> always-upload unchecked prefix -> checker on producer success -> final upload only on both named successes; the final path is the checked candidate and `if-no-files-found` is `error`. |
| Compile/selftests/capacity | **PASS** | External-pycache `py_compile` passed.  Both selftests passed.  This audit's 128-offer runs each replayed 8,001 reductions: producer `4409.878259559769/s`, checker `4369.731615580353/s`.  The frozen conservative workflow rates recompute to `124.952668171111` producer minutes and `125.311447452526` checker minutes; applying the declared 1.25 factor gives `312.830144529546` minutes, below the 360-minute job cap.  The producer projection is also below its 330-minute command cap.  These are bounded capacity estimates only. |

## Final receipts

All four files have no BOM/CR and end in LF.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_canonical_p1_physical_connection_v5.py` (unchanged producer) | 68162 | 689 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` |
| `search/check_d972_r07_canonical_p1_physical_connection_v6.py` | 98787 | 1735 | `c2f82d7fb68d765d585d3feda2e093f1b1b1d09a04d9a66c9f56239b5c895422` |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` (producer envelope pin) | 93450 | 1629 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v6.yml` | 24898 | 339 | `255ba633b331245666cdf630d86241709abf511794e8511163a28f841270cf4f` |

This PASS authorizes exactly one v6 GHA run against fixed P1 artifact
`9931437113`.  It establishes no connection result, grade2, A0, COMMON,
cofinal lift, fake, Ihara, `cross_checked`, or `verified` result.

VERDICT=PASS
SAFE_TO_DISPATCH_GHA=yes
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

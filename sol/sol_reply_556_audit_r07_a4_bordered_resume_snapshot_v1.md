# Sol reply 556 — adversarial audit of the frozen A4 v27/v37/v49 snapshot

Verdict: `A4_BORDERED_RESUME_SNAPSHOT_STOP`.

The three frozen files have the commissioned byte identities, and the small
fixtures and GAP generation check all terminate successfully.  The two scale
contracts are now separated correctly, the final receipt views are mostly
compact, and v49 preserves the original ordinary filename chain.  Those are
real improvements over the Task546 snapshot.

They do not make the production route sound.  Static tracing finds several
load-bearing failures: the real multi-row ordinary delta chain is rejected;
the producer does not recompute delta mask/coset truth or bind the restored
HEAD state before work; full physical shard row maps remain live as a second
large owner; the RESOURCE checker route dereferences a kernel which RESOURCE
does not contain; and the positive checker route requires an ordinary
row-27-origin state even though the producer obtains that reference only
after the ordinary computation has advanced.  The physical store also cannot
commit a second completed row.  These are independent STOP defects, not one
narrow presentation repair.

## 1. Scope, dependency chain, and frozen pins

I processed every numbered section of Task556 and read all nine dependencies
in full.  The read-only byte/SHA-256 scan was:

| dependency | bytes | SHA-256 |
|---|---:|---|
| Task546 audit | 20,476 | `2d2c4a697dc474a76a45802ccdc5ba799091ceecd548ec8ac9da195309ecbc68` |
| Task552 commission | 6,726 | `c7f330d53acd0c1b950cd342dff70e5f1dc08a15f7779ae6b7298c2fc9e3fdaa` |
| bordered proof v434 | 10,042 | `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d` |
| producer owner v26 | 83,978 | `63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3` |
| checker owner v36 | 39,762 | `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb` |
| driver owner v48 | 17,776 | `48d4c8e8da9bf1c15075325d4cae44f82d95064cc1429f5c7a5ef2c4ea49a6f4` |
| candidate producer v27 | 65,369 | `554ef545c905f630fa39e595144e8d4ca9d5f5e533e48d8c8d6b69826f64239e` |
| candidate checker v37 | 28,626 | `f1cc312e51d14cffcb7151d4b0d8235948d4937625a40e64e8fceddfa37dd06e` |
| candidate driver v49 | 13,057 | `9d6957c08956206a58cd2c04dc56e069078889a503cc89976fffd0d2cfeaf5ae` |

Thus the three commissioned candidate pins match exactly; there was no drift.
The mathematical verdict of proof v434 and Task546 is preserved: the
bordered `B+K` linear-algebra construction, deterministic K-border rebase,
and dual pullback are sound.  This audit concerns whether the frozen program
actually authenticates and continues that construction.

I did not use git, GHA, es7ops, another agent, the real 841-MB archive, or the
6,441-row job.  No production archive member was opened and no row was
advanced.  Temporary files were confined to:

`C:\Users\81905\AppData\Local\Temp\task556_audit_22e3aff1b3b44fbf9a968e0f19301e67`

## 2. Bounded reached-path checks

All Python invocations were strictly sequential.  The Python process table
was empty after the checks.  Commands below use the absolute repository path
`C:\Users\81905\Desktop\shadow-atelier`.

The four exact Python command forms were:

```powershell
$env:PYTHONPYCACHEPREFIX='C:\Users\81905\AppData\Local\Temp\task556_audit_22e3aff1b3b44fbf9a968e0f19301e67\pycache_v27'
python -B -m py_compile C:\Users\81905\Desktop\shadow-atelier\search\d972_r07_word_independent_successor_kernel_v27.py
$env:PYTHONPYCACHEPREFIX='C:\Users\81905\AppData\Local\Temp\task556_audit_22e3aff1b3b44fbf9a968e0f19301e67\pycache_v37'
python -B -m py_compile C:\Users\81905\Desktop\shadow-atelier\crosscheck\check_d972_r07_word_independent_successor_kernel_v37.py
python -B C:\Users\81905\Desktop\shadow-atelier\search\d972_r07_word_independent_successor_kernel_v27.py --fixture
python -B C:\Users\81905\Desktop\shadow-atelier\crosscheck\check_d972_r07_word_independent_successor_kernel_v37.py --fixture
```

| check | elapsed | exit | peak working set | stdout / stderr |
|---|---:|---:|---:|---|
| `python -B -m py_compile ...\search\d972_r07_word_independent_successor_kernel_v27.py` with `PYTHONPYCACHEPREFIX=<temp>\pycache_v27` | 1.059736 s | 0 | unavailable after subsecond exit | both empty |
| `python -B -m py_compile ...\crosscheck\check_d972_r07_word_independent_successor_kernel_v37.py` with an external pycache | 0.263696 s | 0 | unavailable after subsecond exit | both empty |
| `python -B ...\search\d972_r07_word_independent_successor_kernel_v27.py --fixture` | 2.120199 s | 0 | 61,030,400 bytes | stderr empty; stdout below |
| `python -B ...\crosscheck\check_d972_r07_word_independent_successor_kernel_v37.py --fixture` | 0.564554 s | 0 | 51,650,560 bytes | stderr empty; stdout below |

Producer fixture exact stdout:

```json
{"K_rank_after_B_rebase":1,"boundary2_combined1":true,"compact_event":true,"owner_counts":{"combined_row_maps":0,"large_boundary_rows":2,"retained_full_event_rows":0},"post_base_scale2":true,"reached":{"base_state_installed":true,"compact_event_owned":true,"one_chain":true,"ordinary_pattern":true,"post_base_scale2_restored":true,"query_epoch_counters":true,"resealed_rejections":{"epoch":true,"head":true,"query":true,"row_digest":true,"scale":true},"tiny_archive":true},"resource_positive_exclusive":true,"status":"PASS"}
```

Checker fixture exact stdout:

```json
{"base_delta_resume":true,"boundary2_combined1":true,"compact_event":true,"full_BK_stream":true,"owner_counts":{"combined_row_maps":0,"immutable_K_rows":0,"large_boundary_rows":1},"post_base_scale2":true,"resource_positive_exclusive":true,"status":"PASS"}
```

The read-only PowerShell v49 byte scan (`[IO.File]::ReadAllBytes`, followed by
counts of bytes above 127 and equal to zero) took 0.329785 s, exited 0, and
printed exactly:

```text
bytes=13057 nonASCII=0 NUL=0 final=10 elapsed_seconds=0.329785
```

In an external mirror, an ASCII harness did only:

```gap
D972_R07_A4_TASK552_MODE := "ACTUAL_PRODUCTION";
Read("<external byte-identical copy of v49>");
```

It was invoked through the repository GAP wrapper from that external working
tree.  Elapsed time was 3.363545 s, exit 0, and exact substantive stdout was:

```text
TASK552_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN
```

It generated only external `ci/out/task552_v49.sh`: 10,514 bytes, SHA-256
`520cb6696cf8975075e3357107bf83df887cae19c5b90e1ad0904eee3b5e36da`,
ASCII with a final LF.  The explicit syntax check

```text
C:\Program Files\GAP-4.16.0\runtime\bin\bash.exe -n <external-temp>\ci\out\task552_v49.sh
```

took 0.073259 s, exited 0, and emitted nothing.  Peak RSS was unavailable for
the short GAP-wrapper and bash processes.  Reading v49 generated the shell;
it did not download the archive or start producer/checker production.

The checker cannot validate the producer fixture as a producer receipt: v27
`--fixture` emits the diagnostic JSON above, not the production result schema
and not a physical-chain reference.  There is therefore no supported
producer-fixture-to-checker invocation.  More importantly, the green
booleans are not coverage evidence for the missing branches.  The v37 fixture
does not invoke `_validate_physical`, `_positive_result`,
`_validate_terminal`, or `_compare_kernel`; its `base_delta_resume`,
`full_BK_stream`, and terminal-exclusivity values are returned constants.

The v27 fixture does reach `_validate_delta_body` with separately resealed
query, epoch, scale, and row-digest mutations, and reaches `restore_files`
with a separately resealed HEAD-chain mutation (v27 lines 901--924); all five
are rejected.  This is legitimate negative evidence for those local checks.
Its query mutation is only `query_id := R:99` while the query's `next_row`
remains 27, so it fails local query shape rather than testing a coherent,
resealed alternate open query.  The HEAD mutation changes only the tail
chain.  No mutation tests a semantically false accepted mask or a wrong but
mutually resealed normalized coset.

## 3. One ordinary chain and authenticated install

### 3.1 What passes statically

The naming repair is correct.  v49 extracts exactly one original ordinary
producer HEAD, reads its `base.path`, copies that exact base and the exactly
numbered deltas, and passes the same `$D552Ordinary` to both `--resume` and
`--checkpoint` (v49 lines 48--83).  v27 `_ordinary_base_path` first follows
the sealed HEAD metadata and derives a name only when the emitted derived
file actually exists (v27 lines 651--664).  No renamed, nonexistent Task533
base is silently invented.

The physical writer also preserves body-before-HEAD ordering: inherited v26
`close_batch` writes the shard before atomically writing HEAD (v26 lines
852--855).  The ordinary delta writer's repaired route similarly writes its
body before publishing its HEAD; v49 supplies one checkpoint path, so there
is no deliberate second ordinary fork.

### 3.2 Fatal ordinary-chain continuity error

The real archived ordinary chain is nevertheless not restorable.  In
`_restore_delta_chain`, `query` is initialized once before the segment loop
(v27 line 677).  The first segment containing an `R:` record fixes it to the
last such query ID (lines 694--696).  Every later segment with `R:` records is
then required to use that same ID (lines 697--700); the variable is never
reset after a row terminal.

The commissioned archive is an ordinary base plus completed row-25 and
row-26 delta history.  Its legal transition from `R:25` to `R:26` therefore
fails `v27:ordinary_query_continuity` before row-27 continuation.  This is a
direct static consequence of the loop and the archived chain shape, not a
hypothetical filename issue.  The fixture only writes a dummy base and HEAD
and checks name resolution (v27 lines 894--900); it never calls the real
multi-segment restore followed by the next ordinary write.

### 3.3 Producer authentication is incomplete

The fresh-base path does authenticate useful metadata.  After inherited v26
replay, v27 checks the base open-query digests, live rank/record/event/dual
counts, epoch, semantic counter digest, and base HEAD tail linkage, then
installs the query, epoch, and counters (v27 lines 517--563).  Restored delta
validation also checks seals, chain order, query digests, event/epoch
continuity, semantic before/after values, ranks, and record counts.

Three required bindings remain absent:

1. `_validate_delta_body` receives no live reducer/basis.  Lines 287--332
   check mask shape, candidate/entry equality, pivot/scales, and sealed
   metadata, but never reduce every candidate against the current B.  They do
   not prove that a zero/one mask bit is the actual membership answer, or that
   an accepted entry is the candidate's normalized coset.  A mutually
   resealed candidate/mask/row package can therefore pass producer preflight.
   v37 later performs an independent reduction, but that cannot authorize the
   producer's already-applied live mutation.

2. `restore_files` checks the physical HEAD seal, base pin, shard roster, and
   tail chain (v27 lines 405--434), but `direct_restore` never compares the
   HEAD's open query, rank/B/K state, epoch, counter digest, cumulative
   accepted/examined values, event/record/dual counts, and reconstructed
   terminal state as one object before work.  The fixture's HEAD mutation
   changes `chain`; it exercises tail linkage, not a validly resealed alternate
   internal HEAD state.

3. In a fresh physical root, inherited `_v26_base_archive` calls
   `_set_head_base`, but that method only constructs the in-memory dictionary.
   v27 installs the authentic open query afterward and does not atomically
   write a local HEAD.  Until the first `close_batch`, no physical HEAD file
   exists.  A RESOURCE exit before that close reaches `reference()`, whose
   `ident(head_path)` unconditionally reads the file (v27 lines 497--507), so
   it cannot emit the promised durable continuation receipt.  The producer
   fixture replaces `_OLD_BASE_ARCHIVE` with `tiny_base` and prewrites its own
   HEAD, bypassing this production path.

The `_authenticated_base_state` fields for candidate prefix, accepted mask,
dual digest, and correlation (v27 lines 550--563) are stored but never
compared against a separately recomputed state.  Thus the fixture label
`base_state_installed` overstates what the production install authenticates.

## 4. Scale contracts and object ownership

### 4.1 Scale separation — pass

This repair is correct and reached by the tiny fixtures:

- `_migration_gate` permits boundary scale 1 or 2, while requiring the frozen
  legacy combined row to have scale 1, empty reduction, and relation
  `{label:1}` (v27 lines 155--183; v37 mirrors it at lines 128--149).
- `_bordered_delta_gate` permits equal normalized boundary/combined scales 1
  or 2 and requires the compact insertion event (v27 lines 185--204; v37
  lines 151--169).
- `direct_restore` calls the patched post-base bordered gate, not the migration
  gate (v27 lines 481--484).

The producer fixture genuinely reaches boundary-scale-2/combined-scale-1
migration and a post-base scale-2 delta restore.  The checker fixture directly
calls both distinct gates.  These observations agree with the algebra in
v434.

### 4.2 Whole-object ownership — fail

Insertion-event ownership itself is repaired: `_direct_boundary_entry` stores
the compact event, and v27 removes `canonicalized_rows` and `combined_rows`
from the positive receipt while replacing them with digest streams (v27 lines
619--627).  This prevents the old event/result views from retaining full B
rows.

The live physical store still violates the one-large-owner contract:

- `restore_files` appends every fully decoded shard to `out.shards` (v27 line
  428).  Each shard retains candidate `row`, `raw_identity.row`,
  `boundary.row`, and `combined.row` dictionaries.
- inherited `close_batch` likewise appends the complete body to `self.shards`
  (v26 line 852), and completed bodies are not released.
- `direct_restore` leaves that list reachable through the store, which is
  itself retained by the meter.  Thus packed/full B plus the accumulated
  physical shard bodies are simultaneous large row owners; the list grows
  with every delta.

The producer fixture's ownership count examines `basis.insertion_events`, not
`restored.shards[*].entries`, so `large_boundary_rows:2` and
`retained_full_event_rows:0` do not account for the full live object graph.
The compact serialized positive view does not cure the live duplication.

There is also a compact-schema truth error: `_pure_boundary_roster` hardcodes
`combined_scale: 1` for every B item (v27 line 591).  A reached post-base
scale-2 B item has combined scale 2, so the emitted compatibility metadata is
false even though it contains no full row map.

## 5. Producer/checker schema and physical replay

### 5.1 Useful static gates

The candidate retains several sound fail-closed checks.  v26/v36 stream ZIP
members with `ZipFile` member reads and bounded copy/hash operations; neither
production path uses `extractall`.  Duplicate/missing/extra physical members,
sequence and row order, seals, tail linkage, byte identities, and resource
meters are checked.  v49 pins the release URL, 841,367,330-byte size and
SHA-256, all authority inputs, and exact v27/v37 (as well as owner/proof)
identities before execution.  Static result construction keeps downstream
`lift`, `fake`, `Ihara`, and related flags false.  None of these source gates
declares A4.

The independent physical arithmetic is also substantive when it is reached:
v36 `_v36_replay_shard`, used by v37, independently reduces a candidate,
checks the accepted mask against membership, and checks the stored normalized
coset before inserting the bordered B entry.  This is stronger than the
producer preflight described above.

### 5.2 RESOURCE is not a valid checker path

v49 always runs v37 after either allowed producer terminal (v49 lines 83--89).
An `UNKNOWN_RESOURCE` producer result contains a typed checkpoint/reference
but no positive `kernel`.  v37 `_validate_terminal` sends any
`physical_shard_chain` reference to `_validate_physical` (v37 lines 401--404),
which unconditionally evaluates
`_V37_PENDING_PRODUCER["kernel"]["K_roster"]` (lines 282--283).

Consequently a well-formed RESOURCE receipt reaches a missing-key failure,
not an independently checked typed continuation.  The fixture's
`resource_positive_exclusive:true` is a constant and does not execute this
branch.  The driver subsequently requiring a checker RESOURCE terminal cannot
repair a checker which fails before producing one.

### 5.3 The positive branch cannot validate a real completed run

The positive route has three mutually reinforcing failures:

1. v27 calls `_OLD_ACTUAL_RESULT` before obtaining the ordinary reference
   (v27 lines 612--633).  A real positive ordinary result has already advanced
   past row 27.  Yet v37 calls `_v36_base_archive`, which requires the ordinary
   reference to have `next_row == 27`, empty K/events, and exactly one live
   dual (v36 lines 429--440).  The positive reference therefore fails
   `v36:ordinary_origin` before the physical replay can certify it.

2. v37 permits the physical HEAD only at open row 27 or obsolete completed
   row 27 (`next_row == 28`; v37 lines 254--258).  It cannot describe a
   physical owner retained through later ordinary rows.  Independently,
   inherited physical `commit` requires `self.terminal is None`, stores a
   terminal, and never clears it (v26 lines 914--917); the next row's
   `prepare` also does not clear it (lines 798--808).  The second completed-row
   commit therefore fails.  This contradicts the required persistent
   physical-owner lifecycle.

3. Even if those cursor checks were bypassed, v37 captures B rows only from
   the base plus listed physical deltas and takes the final K roster from the
   producer.  It checks K shape/independence against that replay but does not
   reconstruct the final later-row ordinary evolution or the K raw grammar
   from an independent source.  Producer `_stream_summary` uses the final live
   B, while checker `_stream` uses the physical-prefix B.  Any later B rise
   makes the two streams differ; omitting that rise would make the checker
   incomplete instead.

The positive B schemas are not fully unified either.  Producer
`pure_B_roster` contains raw identity, both scales, and ledger digest; checker
`pure_B_roster` is the three-field captured stream.  `_compare_kernel` compares
each to a compactness predicate, but never requires the producer roster to
equal the checker roster.  The producer's hardcoded combined scale therefore
escapes the supposed two-way invariant.  `bordered_stream` equality is useful
but does not close that separate emitted-field gap.

No fixture reaches any of these production branches.  The checker fixture
uses one hand-built B row and `K=[]`; it does not test nonempty K, a post-row-27
B rise, a positive physical reference, or RESOURCE continuation.

## 6. Driver v49

As a shell generator, v49 passes the commissioned static checks:

- it is ASCII-only and mode-gated;
- it pins the immutable release URL/hash/bytes and exact producer/checker,
  owner, proof, and authority objects;
- it extracts only explicitly selected ordinary members with duplicate,
  symlink, name, and consecutive-delta guards rather than `extractall`;
- it preserves the original ordinary HEAD/base/delta names and uses the same
  path for resume and checkpoint;
- `set -euo pipefail`, `umask 077`, stale-output gates, process timeouts,
  `ulimit`, internal 14,400-second/8-GB caps, exclusive terminal regexes, and
  traceback/HARD_STOP rejection are present;
- artifact paths cover the ordinary directory, physical directory, producer
  and checker receipts/logs/checkpoint, and success marker.

The bounded GAP read generated only the external shell and its `bash -n`
check passed, as recorded in section 2.  This is static driver evidence, not a
successful producer/checker run.  On either allowed dynamic outcome the
driver invokes the broken v27/v37 paths: the real ordinary chain fails before
work, RESOURCE cannot be checked, and a positive final reference cannot pass
the checker's origin gate.  Therefore its final PASS/RESOURCE marker is not
currently reachable with the promised semantics.  No dispatch is authorized
by this audit.

## 7. Smallest exact repair and verdict discipline

The next attempt must be versioned; the frozen snapshot must not be edited.
The minimum coherent repair set is:

1. Make ordinary query continuity row-scoped: reset/bind the expected query at
   each authenticated row terminal.  Add a fixture using the original names
   and at least two completed query IDs which performs real restore and the
   next body-before-HEAD write.
2. Give producer preflight a live, bounded B reducer.  Recompute every mask
   decision and accepted normalized coset before mutating the live owner, and
   compare the reconstructed query, epoch, semantic/completed counters,
   B/K ranks, event/record/dual counts, cumulative counters, and all terminal
   HEAD fields.  After fresh base install, atomically write/reseal the local
   HEAD with the authenticated open query before any candidate work.
3. Do not retain complete shard bodies.  Retain only bounded identities and
   terminal metadata, reread one shard at a time for preflight/apply (two
   streaming passes if necessary), and release the current body after its
   atomic write.  Define one identical truthful compact B schema for producer
   and checker, including actual per-entry scales.
4. Split terminal validation by type.  RESOURCE must validate only the
   no-progress physical/ordinary continuation state and must not dereference
   an absent positive kernel.  Exercise it end-to-end through the actual
   producer and checker mains.
5. Choose and implement one coherent positive lifecycle: either retain and
   authenticate the physical chain through every later row, resetting its
   row terminal and replaying the complete ordinary/physical evolution, or
   stop at a durable row-27 receipt without claiming a final positive result.
   A full positive checker must independently authenticate the final B
   evolution and nonempty K raw grammar, not merely a row-27 prefix plus the
   producer's roster.
6. Add reached negative controls for a validly resealed alternate query/HEAD,
   mask/coset falsification, RESOURCE before the first new shard, a nonempty K
   positive, and a post-row-27 B rise.  Assertions returned as constants do
   not count as coverage.

Because the frozen production call graph fails before continuation and both
terminal classes are unsound, the verdict is:

`A4_BORDERED_RESUME_SNAPSHOT_STOP`

A4: 1/3 THROUGH ROW 26; ROW 27 NOT ADVANCED

A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED

verified=false

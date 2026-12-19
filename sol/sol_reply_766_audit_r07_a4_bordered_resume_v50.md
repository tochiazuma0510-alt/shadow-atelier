# Sol reply 766 — hostile reached-path audit of A4 bordered resume v50

The candidate is not safe to dispatch.  The v50 byte dispute is a report
metadata error, not the cause of the rejection: the live v50 file is internally
usable as a driver and pins the live v28/v38 bytes correctly.  The rejection is
semantic.  In particular, v28 validates all physical candidates against a
stale pre-insertion reducer, accepts a resealed false terminal HEAD, and cannot
restore a chain after its query changes from `R:27` to `R:28`.  The v38
RESOURCE branch does not authenticate the physical continuation and returns an
ordinary descriptor that the inherited checker cannot consume.  Its positive
branch cannot distinguish the row-27 origin from current ordinary EOF, retains
row-27-only query/terminal gates, and does not independently reconstruct K.

## 1. Complete frozen boundary and exact byte scan

I read, first to last, the Task556 audit, Task763 commission and reply, v434,
and the complete v27/v28, v37/v38, and v49/v50 sources.  The byte scan below was
performed before semantic testing.  `LF` and `CR` count literal bytes; `high`
counts bytes greater than `0x7f`; every item ends in `0a`.

| file | bytes | SHA-256 | LF | CR | high | NUL |
|---|---:|---|---:|---:|---:|---:|
| `sol/sol_reply_556_audit_r07_a4_bordered_resume_snapshot_v1.md` | 22,898 | `98db0b0f16a25986c856bc380404732a7e05a9121f25a537cd625a7fbf59603b` | 415 | 0 | 9 | 0 |
| `sol/luna_task_763_r07_a4_bordered_resume_repair_v3.md` | 5,180 | `be796c6db977e70b2ab025d38e83e2ddc6e4a61ec41fe409681bb4b95ae54e9f` | 112 | 0 | 3 | 0 |
| `sol/luna_reply_763_r07_a4_bordered_resume_repair_v3.md` | 3,376 | `0cc5549fb407536e95f598d310ae086996d1cab881fc88efa4515a59af457cdc` | 68 | 0 | 3 | 0 |
| `sol/proof_r07_boundary_quotient_bordered_echelon_v434.md` | 10,042 | `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d` | 297 | 0 | 0 | 0 |
| frozen producer v27 | 65,369 | `554ef545c905f630fa39e595144e8d4ca9d5f5e533e48d8c8d6b69826f64239e` | 1,022 | 0 | 0 | 0 |
| candidate producer v28 | 88,560 | `60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb` | 1,351 | 0 | 0 | 0 |
| frozen checker v37 | 28,626 | `f1cc312e51d14cffcb7151d4b0d8235948d4937625a40e64e8fceddfa37dd06e` | 498 | 0 | 0 | 0 |
| candidate checker v38 | 33,177 | `c69da9e771bd6f18f1a66f9d870f69fb5e318d8e4188fbe68b288686baaee107` | 575 | 0 | 0 | 0 |
| frozen driver v49 | 13,057 | `9d6957c08956206a58cd2c04dc56e069078889a503cc89976fffd0d2cfeaf5ae` | 109 | 0 | 0 | 0 |
| candidate driver v50 | 13,060 | `2f0bf83b5f23fa2e7d20caaaa410c576eaed1046014df26369ae3d9bae1b475e` | 109 | 0 | 0 | 0 |

Thus every source candidate is LF-only, ASCII-only, NUL-free, and
final-LF-terminated.  The four markdown inputs are LF-only and final-LF as
well.  The v434 theorem and its pinned bytes are unchanged.  None of the
failures below calls for changing its bordered `B+K` mathematics, candidate
order, roster, caps, or row-26 authority.

## 2. The v50 SHA disagreement

The live truth is:

```text
bytes = 13060
sha256 = 2f0bf83b5f23fa2e7d20caaaa410c576eaed1046014df26369ae3d9bae1b475e
LF = 109, CR = 0, NUL = 0, final byte = 0a
```

The Task763 reply's
`08f5be28898c13fcdb54e35ae77edde133d05b19e605cf84ce161e42cbc797d`
is not the hash of the live file.  A repository-wide `rg` for both hashes and
the v50 basename found the old hash only in the Task763 reply and the current
commission; it found no workflow or other executable pin to either hash.  The
v50 driver does not self-pin.  Its line 17 requires only that predecessor v49
exist, while lines 5--8 pin the live v28/v38 byte counts and hashes exactly.

There is also positive content evidence: generating the shell from the live
v50 source produced 10,514 bytes with SHA-256
`e46469b2f6d14442ff6b09efa89ed37a9fc8afae1a4c3d724b302241b850aa55`,
exactly the generated-shell identity reported by Luna.  I therefore classify
the v50 discrepancy as **reply-only metadata drift**, not a broken internal or
workflow pin.  That classification is an inference from the live search and
matching generated output; it is not provenance for the candidate.

The smallest byte repair is a versioned erratum/new controlling reply which
replaces only the reported v50 hash with
`2f0bf83b5f23fa2e7d20caaaa410c576eaed1046014df26369ae3d9bae1b475e`.
Do not edit the frozen Task763 reply.  No candidate regeneration or workflow
change is justified by this metadata typo.  This repair alone does not make a
dispatch safe.

## 3. All six Task556 semantic blockers on the real call graph

I traced the installed successor callables rather than treating names in the
fixtures as evidence.  The relevant producer path is v28 `main` into the
frozen owner, ordinary `restore_delta_chain`, then
`_V28PhysicalStore.restore_files` / `direct_restore` / `close_batch` /
`commit`.  The checker path is v38 `main` into the v37 owner, `read_output`,
the inherited terminal-payload validation, v38 `_validate_terminal`, and then
either `_validate_resource` or `_validate_physical` / `_positive_result` /
`_compare_kernel`.

### 3.1 Blocker 1 — row-scoped ordinary query continuity: not closed

The intended reset at an authenticated row terminal is present in v28 lines
710--732.  A tiny chain with completed `R:25` followed by completed `R:26`
does pass the actual ordinary restore and reaches `next_row=27`.  That is a
real improvement over v27.

It is nevertheless unsound within each row segment.  When `query is None`,
lines 710--712 collect all `R:` record IDs and bind only `ids[-1]`; they do not
require the earlier IDs to agree.  The all-equal test at lines 713--718 is in
the `elif` branch, but a row-terminal segment resets `query` to `None`, so that
test does not protect the next row segment.  A resealed chain containing a
nonterminal `R:99` record before the terminal `R:25`, followed by legal
`R:26`, was accepted by the actual restore callable.  The observed record ID
list was `['R:99','R:25','R:26']` and the restored cursor was 27.

The transition must instead derive the one expected ID from the authenticated
row cursor and require **every** row record, event, optional segment query, and
terminal to use it.  A legal two-ID example is not enough while a wrong ID in
the same row is accepted.

### 3.2 Blocker 2 — live physical recomputation and complete HEAD: not closed

There are two independent defects.

First, v28 `_validate_delta_body_v28` lines 1261--1277 calls
`oracle.basis.combined.reduce` for each candidate, but it does not insert an
accepted row between candidates.  `direct_restore` lines 1147--1151 then
preflights every shard without mutating that basis, and only afterwards enters
a second all-shard application loop at lines 1153--1164.  Thus the purported
"live" reducer is the unchanged base reducer both within a shard and across
shards.  Two reached positive controls which are valid only under sequential
state were rejected:

| reached input | required sequential result | observed failure |
|---|---|---|
| second candidate duplicates the first accepted candidate | mask bits `1,0` | `v28:membership_mask` |
| second stored normalized row is a valid coset after the first insertion | accept the second normalized coset | `v28:normalized_coset` |

This is not merely conservative checking: it makes an honestly produced
multi-rise shard/chain unrestorable.

Second, the authenticated state never advances its query.  The inherited
validator requires `query == state['query']` at v28 line 348 and its state
update at lines 368--370 does not update `query`.  Consequently, after the
base `R:27` state, an honest `R:28` shard cannot pass restore.

HEAD validation is also incomplete.  `restore_files` lines 1103--1138 checks
the seal, fixed base identity, shard envelopes, tail hash, and chain, but does
not reconstruct and compare `next_row`, `open_query`, ranks, cumulative
counters, epoch, counter digest, record/event/dual counts, or completed
counters as one terminal state.  A synthetically resealed HEAD with
`next_row=99`, `open_query={'query_id':'R:99',...}`, `rank=5`, and
`boundary_rank=4` was accepted.  `_set_head_base` may then rewrite a local
HEAD before the original terminal fields have ever been compared.

Two durability subclaims are present and should be preserved: a fresh base
install calls `_set_head_base` and writes a sealed local HEAD before candidate
generation (v28 lines 573--577), and `close_batch` writes the shard body before
HEAD (lines 1228--1232).  Instrumenting the actual state-machine callable
showed:

```text
row 27: v28:shard.00001878.json, then v28:HEAD
row 28: v28:shard.00001879.json, then v28:HEAD
```

The local Windows filesystem guard prevented exercising the production
atomic-flush helper itself; the ordering probe replaced only that write helper
with an external-temp recorder.  The source ordering is unambiguous, but this
bounded audit does not promote it to an OS durability test.

### 3.3 Blocker 3 — bounded ownership and truthful compact B: not closed

v28 no longer puts full decoded `entries` lists in `self.shards`, which is a
useful partial repair.  It still violates the commissioned live shape:

* `_meta` lines 1085--1094 retains `dict(shard['query'])` for every shard.
  That query contains the full target, source word, and bridge.  A reached
  4,096-entry target remained reachable from `_shard_meta`; repeating it per
  batch is retained full-row data, not terminal metadata.  `self.shards =
  list(self._shard_meta)` also maintains a second list of references to those
  metadata objects.
* Each shard is decoded once in `restore_files`, again in the semantic
  preflight loop, and again in the application loop.  Bytecode/static tracing
  finds two `_read_shard` loads in `direct_restore`; together with the first
  decode this is three passes, not at most two.
* `_pure_boundary_roster` and `_stream_summary` use `_b_scales` for both
  `boundary_scale` and `combined_scale` (v28 lines 598--625).  `_b_scales`
  records the boundary normalization.  For an authenticated migrated entry
  with boundary scale 2 and combined scale 1, the producer emits `2/2`; the
  checker captures the actual entry and emits `2/1`.  The reached comparison
  was unequal.  Therefore the supposedly identical compact stream cannot pass
  for the already-present base case that the fixture itself constructs.

The candidate does avoid a second full combined B echelon in its final
receipt, and the physical loops hold only one decoded body at a time.  Those
partial properties do not cure retained query rows, the third pass, or false
scale values.

### 3.4 Blocker 4 — genuine RESOURCE without positive kernel: not closed

v38 `_validate_resource` lines 295--307 does not dereference `kernel`; that
narrow negative property is real.  It checks only a few types, owner,
`obsolete is False`, and lower bounds on sequence/cursor.  It does not read or
authenticate the ordinary chain, base archive identity, physical HEAD, shard
identities, tail/chain, complete counters, authority, or the required
no-progress relation.  It then returns `reference['ordinary']`, which is an
identity/descriptor rather than the materialized ordinary checkpoint expected
by the inherited checker.

Passing that actual return value to the next inherited terminal-payload layer
reached `checker:producer_base_counter_binding`.  Thus the real checker route
does not emit a typed `UNKNOWN_RESOURCE`; it terminates through the generic
failure path.  The fixture's direct comparison with
`{'kind':'delta_chain'}` stops before that downstream layer and is not an
end-to-end main-route test.

### 3.5 Blocker 5 — persistent two-row/final-positive lifecycle: not closed

The producer state machine can perform two prepares, closes, and commits in
one process.  With a synthetic installed base, the actual writer methods
ended at `next_row=29`, with two physical shard metadata records and later B
pivots `['x','y']`.  This demonstrates the narrow writer transition, not a
resumable positive lifecycle.

The lifecycle fails at every restore/checker boundary:

* As noted above, producer physical restore retains the base query in its
  authenticated state, so an `R:28` shard fails query continuity.
* Inherited checker `_v36_query_check` requires every physical query to have
  `next_row == 27` and row/bridge cursors 26.  A well-formed `R:28` query
  reached `v36:query_binding`.
* v38 `_validate_physical` lines 258--262 permits only an open HEAD at row 27
  or an obsolete terminal HEAD at row 28.  A valid terminal-shaped HEAD at
  row 29 reached `v37:physical_terminal_state`; a true final production EOF is
  even farther outside this gate.
* `_base_archive_v38` does not authenticate a separate row-27 ordinary
  origin.  It obtains current EOF, changes only `next_row`, clears K and
  insertion events, and truncates live duals.  It leaves final records, query
  events, dual events, epoch, and semantic counters in place.  Instrumenting
  the wrapper produced the hybrid state
  `next_row=27, K=0, insertion_events=0, records=3, events=3,
  dual_events=3, epoch='final-epoch', semantic={'s':99}`.  The inherited base
  replay then sees final query IDs/counters as its initial state and must fail
  `v36:open_terminal` or `v36:before_state`; resetting one cursor is not an
  origin/EOF distinction.

Accordingly, neither a restored two-row physical chain nor a final positive
chain can reach v38's purported final B stream.

### 3.6 Blocker 6 — independent nonempty K and reached controls: not closed

v38 `_validate_k_raw_grammar` lines 310--320 checks that a list is nonempty,
labels are consecutive, rows are nonempty, the named pivot is the lexical
minimum, ranks count upward, and a few fields have container types.  It never
recomputes `rho0`, `rho1`, discrepancy, or the row from the word and checker
arithmetic.  An arbitrary independent row with a fabricated word and empty
semantic fields was accepted by this callable.

`_check_full_membership` does sequentially establish that the **supplied** K
rows are independent modulo the replayed B rows, but the K roster itself is
copied directly from `producer['kernel']['K_roster']` in `_positive_result`
lines 368--386.  The result also copies producer `initial`, `row_stream`,
`bridge`, `queue`, and `inverse_laws` at lines 405--407.  `_compare_kernel`
then compares the copied roster/stream back to the producer.  This is no
independent raw-grammar reconstruction.  The producer/checker B streams would
also disagree on the migrated 2/1 scale before a full invariant could pass.

No Task763 fixture reaches that production positive chain.  The six Task556
semantic blockers are therefore **not closed: 0/6 are fully closed**.  Several
subclauses are useful partial repairs, but every numbered blocker still has a
reached counterexample or an unreachable required path.

## 4. Checker independence, claimed fixture routes, and terminal exclusivity

Wrapping the production-named callables during the exact fixtures gave these
call counts:

```text
v28 fixture:
  actual_result=0
  checkpoint_reference=0
  restore_delta_chain=2
  V28PhysicalStore.restore_files=0
  V28PhysicalStore.commit=0
  validate_delta_body=9
  write_head_atomic=1

v38 fixture:
  owner_main=0
  positive_result=0
  validate_physical=0
  compare_kernel=0
  validate_resource=2
  validate_k_raw_grammar=1
```

This separates the claims accurately:

* v28 really exercises the ordinary restore and several isolated delta gates.
  It does not exercise physical-file restore, actual final/reference creation,
  or the claimed positive lifecycle.  Its returned
  `accepted_mask_live_reducer`, `normalized_coset_live_check`,
  `streamed_shards`, `two_physical_row_commits`, and
  `positive_lifecycle` values are constants, not coverage of the corresponding
  production call graph.
* v38 directly calls its shallow RESOURCE helper and shape-only K helper.  It
  never enters owner main, physical replay, positive result, or final kernel
  comparison.  Returned claims such as `full_BK_stream`,
  `base_delta_resume`, `positive_final_B_stream`, and
  `two_physical_row_commits` are constants.

On textual terminal exclusivity, v50 lines 83--105 are soundly fail-closed for
an honest pair of receipts: producer and checker execute sequentially, each
log must contain exactly one allowed terminal line, and the final branch emits
one marker.  It does not run RESOURCE and positive concurrently.  The shell
also rejects tracebacks and hard stops.

Semantic exclusivity is not established, because neither selected checker
branch can complete.  Moreover, v38 chooses RESOURCE versus positive from the
pending producer `status` alone (lines 456--462), before binding that choice to
the producer terminal.  An inconsistent sealed status/terminal can therefore
enter the wrong helper before a later inherited schema check rejects it.  This
does not by itself show final acceptance of such a receipt, but route selection
should bind status, terminal, completeness, and checkpoint type together.

The checker is independent for base/shard envelope replay and reduction of
candidate B rows, but it is not independent for the semantic K construction
or several copied positive subobjects.  Setting `independent=True` in the
constructed result does not change that fact.

## 5. RESOURCE behavior, memory ownership, and avoidable work

The production driver itself is sequential and does not enable concurrency.
Neither production path invokes a heavy SELFTEST, and I found no rebuilding of
the complete physical chain per search candidate.  The final producer stream
also removes duplicate `canonicalized_rows` / `combined_rows`, and checker B
capture retains compact entry metadata rather than a second full B matrix.
Those are appropriate choices.

The actual remaining unnecessary path is precise, not speculative:

1. Each restored physical shard is decoded in `restore_files` for envelope
   validation.
2. `direct_restore` decodes every shard a second time for semantic preflight,
   but does not advance the reducer.
3. It decodes every shard a third time for application.

This costs three complete shard streams and still fails semantic correctness.
A two-pass design can authenticate identities/envelopes in pass one, then in
pass two validate and immediately replay each candidate against the one
evolving packed owner, releasing the current body before reading the next.
The checker base ZIP's stream hash plus streamed replay are the permitted two
base passes; no third base snapshot is needed.

Memory ownership is likewise only partially compliant.  There is one packed
large B echelon and no separately materialized combined B matrix, but every
shard metadata record retains a full query object, including target/word/
bridge.  Therefore live state is not limited to one packed B owner + immutable
K + one current row/body + bounded scratch.  The fixture's tiny
`peak_live_large_owners=1` constant cannot refute this object-graph edge.

For RESOURCE, the current fast branch is fast because it authenticates almost
nothing.  A corrected RESOURCE branch need not construct K or run positive
kernel logic, but it must materialize/authenticate the ordinary continuation
and bind the physical HEAD/tail and complete no-progress state.  Skipping those
checks is not an acceptable optimization.

UNNECESSARY_SLOW_OR_MEMORY_HEAVY_PATH_REMAINS=yes

## 6. Bounded sequential checks

No real archive member was opened, no production search was run, and no GHA,
git, es7ops, network, or delegated agent was used.  All generated files and
synthetic archives were confined to
`C:\Users\81905\AppData\Local\Temp\task766_audit_468c59d488344f219ef33aa9c708984f`.
All child processes exited.  A final process query found no command line
containing that audit-temp tag.

### 6.1 Compile and exact fixtures

The exact compile command, with `PYTHONPYCACHEPREFIX` pointing under the
external temp directory, was:

```text
python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v28.py crosscheck/check_d972_r07_word_independent_successor_kernel_v38.py
```

It exited 0 with empty stdout/stderr in 0.236408 s.  A separate sampling run
took 0.618804 s and peaked at 24,002,560 bytes of Windows Working Set.

The exact fixture commands were:

```text
python -B search/d972_r07_word_independent_successor_kernel_v28.py --fixture
python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v38.py --fixture
```

Both exited 0.  Direct wall times were 1.023324 s and 1.024117 s.  Separate
process-sampling runs measured 64,540,672 bytes / 0.580182 s for v28 and
51,421,184 bytes / 0.334848 s for v38.  These peaks are sampled Windows
Working Set, not authoritative Unix peak RSS.  Both fixture JSON objects said
`status:'PASS'`; section 4 records which production callables they actually
reached.

### 6.2 Reached mutation and ownership harnesses

Two ASCII audit harnesses were supplied on stdin to the exact outer command:

```text
python -B -
```

The restore/checker mutation harness exited 0 in 0.766609 s.  Its material
observations were:

```text
wrong in-row ordinary ID                       accepted
resealed false physical HEAD                   accepted
valid sequential duplicate mask               v28:membership_mask
valid sequential normalized coset              v28:normalized_coset
physical R:28 query                             v36:query_binding
terminal next_row=29                            v37:physical_terminal_state
RESOURCE descriptor at downstream payload      checker:producer_base_counter_binding
nonsense nonempty K raw grammar                 accepted
producer/checker migrated scales                2/2 versus 2/1
direct_restore _read_shard call sites           2 (plus restore_files decode)
retained query target entries                   4096
```

The ordinary/writer state-machine harness exited 0 in 0.536526 s.  It reached
the legal `R:25`/`R:26` restore, the wrong-ID acceptance, two actual
prepare/close/commit transitions, `next_row=29`, two physical shard metadata
records, later pivots `x,y`, and shard-before-HEAD order.  As disclosed in
section 3.2, only the Windows atomic writer was replaced by an external-temp
recorder after the platform guard returned
`atomic:windows_flush_unavailable`; no durability conclusion is inferred from
that shim.  Peak memory for these stdin harnesses was not captured.

### 6.3 GAP generation and shell syntax

I copied only the byte-pinned source dependencies to the external mirror and
used an ASCII GAP harness containing:

```text
D972_R07_A4_TASK552_MODE := "ACTUAL_PRODUCTION";;
Read("search/d972_r07_word_independent_successor_kernel_gha_driver_v50.g");;
```

The invocation was:

```text
& C:\Users\81905\Desktop\shadow-atelier\gap.ps1 .\audit_v50.g
```

It exited 0 in 14.600867 s and printed
`TASK552_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN`.  The generated
external `ci/out/task552_v50.sh` had 10,514 bytes, SHA-256
`e46469b2f6d14442ff6b09efa89ed37a9fc8afae1a4c3d724b302241b850aa55`,
86 LF, zero CR/high/NUL bytes, and a final LF.  The exact syntax check was:

```text
& 'C:\Program Files\GAP-4.16.0\runtime\bin\bash.exe' -n <external-temp>\ci\out\task552_v50.sh
```

It exited 0 with no output in 0.055940 s.  Peak RSS was not captured for GAP
or bash.  Generation and `bash -n` prove only driver construction and syntax;
they do not reach either semantic terminal.

## 7. Smallest finite repair set

Keep v27/v37/v49 and v434 frozen.  Make the semantic repair in new versioned
successors; separately issue the one-line v50 hash erratum from section 2.
The minimum coherent semantic set is:

1. **Strict row-scoped ordinary binding.**  Derive the expected query ID from
   the authenticated row cursor.  Require every record/event/segment query and
   row terminal in that row to match it, then rebind only after the terminal
   has advanced the cursor.  Retain the legal `R:25`/`R:26` positive test and
   add the currently accepted wrong-in-row-ID mutation.
2. **One evolving physical replay and complete terminal comparison.**  Use
   pass one only for immutable identities/envelopes.  In pass two, recompute
   each mask/coset against the evolving packed B reducer and immediately apply
   accepted entries before checking the next candidate.  Authenticate query
   changes against ordinary row terminals, update query state, and compare the
   original HEAD against reconstructed sequence/tail/chain, cursor/open query,
   ranks, cumulative counts, record/event/dual counts, epoch, semantic and
   completed counters, counter digest, and obsolete state before writing any
   replacement HEAD.  Preserve fresh-base HEAD and shard-before-HEAD ordering.
3. **Truly bounded metadata and one truthful B schema.**  Do not retain target,
   word, bridge, entries, or any other full row in per-shard metadata; retain
   identity, seal/chain, counts, and terminal digests only.  Keep one current
   decoded body.  Store boundary and combined normalization scales separately
   and emit the same compact field set and actual values from producer and
   checker, including migrated `2/1` entries.
4. **Typed, authenticated RESOURCE.**  Bind status and terminal together,
   materialize the ordinary checkpoint expected by the inherited payload
   validator, authenticate authority/base/HEAD/shards/tail and the complete
   no-progress state, and return `UNKNOWN_RESOURCE` without touching K.  Reach
   this through both actual mains before the first new physical shard, with
   mutations of ordinary identity, HEAD, query, rank, and counters.
5. **Real origin/current EOF and persistent positive replay.**  Carry an
   authenticated row-27 origin identity separately from the current ordinary
   EOF; never manufacture an origin by changing one field of final state.
   Remove row-27/28 hardcodes, validate each later query transition and B rise,
   and bind final physical HEAD to the actual EOF after two rows and after the
   full row range.  A stop at a durable partial receipt is acceptable; a
   positive claim is not acceptable until this full route works.
6. **Independent K and reached main-route tests.**  In checker arithmetic,
   reconstruct each K item's word evaluation, `rho0`, `rho1`, discrepancy,
   raw row, pivot, and rank; then reduce/insert the reconstructed immutable K
   rows against the independently replayed complete B stream.  Do not copy
   producer positive subobjects and label the copy independent.  Instrument
   actual `restore_files`, RESOURCE main, positive result, physical replay,
   and final comparison; require nonzero call counts and reached negative
   controls instead of returned constant booleans.

No theorem, roster, candidate order, cap, row-26 authority, downstream lift,
fake construction, or Ihara work belongs in this repair.

SAFE_TO_DISPATCH_GHA=no

TASK556_SIX_SEMANTIC_BLOCKERS_CLOSED=no (0/6 fully closed)

A4: 1/3 THROUGH ROW 26; ROW 27 NOT ADVANCED

A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED

verified=false

VERDICT=FAIL_A4_BORDERED_RESUME_V50

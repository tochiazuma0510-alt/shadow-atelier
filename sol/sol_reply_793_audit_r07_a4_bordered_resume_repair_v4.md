# Sol reply — Task793 hostile audit of A4 bordered-resume repair v4

## Executive result

The candidate is not safe to dispatch.  The first reached driver blocker is
in the producer: v51 creates a fresh physical root while resuming the
nonempty ordinary basis, and v29 `direct_restore` takes the nonempty-basis,
zero-local-shard branch without installing the pinned physical base
HEAD/tail/chain.  Its final `_compare_head` therefore sees the initial local
HEAD chain `00...00` against a reconstructed state with no `chain` and raises
`v29:complete_head_binding` before row 27 can run.

The next independent blocker is in the checker.  Its installed frozen
ordinary materializer still requires `next_row == 27`, both for a direct
continuation and after a delta chain.  An honest continuation at row 28 is
rejected as `physical:ordinary_cursor`.  Continuing past those failures found
accepted forged RESOURCE state, insufficient K reconstruction, and an
incomplete positive comparison.  The six commissioned repairs are therefore
0/6 fully closed.  Fixture PASS output is candidate evidence only.

## 1. Scope and complete reads

I read in full Task766, Reply766, Luna Task774 and Reply774, proof v434, the
frozen v28/v36 wrappers and their generated owners, and candidate v29/v39/v51.
I also followed their live pins through v25/v26/v35 and driver v50.  No real
archive was downloaded or opened and no production computation was run.

Proof v434 remains a sound conditional paper argument for the bordered
membership representation.  In particular, its K=0 migration condition says
that a boundary-normalized row may have boundary scale 2 while its insertion
into the virtual combined chronology has scale 1.  The failures below are in
the implementation and certificates, not a reason to change v434.

## 2. Exact identities and inherited pins

All scanned files have zero CR and zero NUL bytes and end in LF except the
three one-line JSON authority objects, which end in `7d`.  `HI` is the count
of bytes at least 128.

| artifact | bytes | SHA-256 | LF | HI |
|---|---:|---|---:|---:|
| Task793 | 3026 | `2c84fa20c7f1425a685f32bc645b6e5f0a6992e0c0551b2f78a9ac6ffb7e9d5d` | 59 | 3 |
| Task766 | 3122 | `401e0443ad637da1a2ed35d37a4a0bd51d81b4ba0be95e528fd0b06ed232c90c` | 61 | 3 |
| Reply766 | 27072 | `e12dcdac0fb2982991a61a641d610a9beb74ea224d1e33de7775093d55d77b37` | 515 | 21 |
| Luna Task774 | 4000 | `03d1b062bf572aecd2e3b244fc850a234112f25775849add46911df4fc14de0d` | 81 | 3 |
| Luna Reply774 | 4465 | `37548b81d5c3c52fc3a019f21f760c87fcbb47ea70f363dc44262f4be87e2b77` | 80 | 3 |
| proof v434 | 10042 | `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d` | 297 | 0 |
| producer v25 | 27075 | `8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f` | 404 | 0 |
| producer v26 | 83978 | `63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3` | 1188 | 0 |
| producer v28 | 88560 | `60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb` | 1351 | 0 |
| producer v29 | 82409 | `bb74680a0ae4d79408d748f49e25e29e657f4aee122009d7407870e08c535466` | 1162 | 0 |
| checker v35 | 10246 | `c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7` | 192 | 0 |
| checker v36 | 39762 | `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb` | 686 | 0 |
| checker v39 | 97137 | `9c1cf7c5e60d3b6496fb48c06dfa69efe5d69026205f31e2c30fce188ee54d02` | 1568 | 0 |
| driver v50 | 13060 | `2f0bf83b5f23fa2e7d20caaaa410c576eaed1046014df26369ae3d9bae1b475e` | 109 | 0 |
| driver v51 | 13053 | `14fb37c8bf0b52fdf12d3332c8fb862019701e38e51323df5460aa3cd8e51f84` | 109 | 0 |
| v28 generated producer owner | 365327 | `eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14` | 5622 | 0 |
| v36 generated checker owner | 348399 | `3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff` | 5285 | 0 |

The five authority pins also match exactly:

| authority artifact | bytes | SHA-256 | LF/end |
|---|---:|---|---|
| input | 31017244 | `82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5` | 0 / `7d` |
| acceptance | 2722 | `cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4` | 0 / `7d` |
| producer attestation | 81 | `b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090` | 1 / `0a` |
| checker attestation | 95 | `260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e` | 1 / `0a` |
| checker verdict | 150 | `ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de` | 0 / `7d` |

The v29 pins to v28 and its generated owner, the v39 pins to v36 and its
generated owner, and all v51 source/proof/authority pins agree with these live
bytes.  The Task766/Task774/Reply774/driver-v50 existence pins are present.
There is no byte drift.  In particular, the live v50 value is the corrected
`2f0bf...b475e`, not the old reply-only value.  No pin repair is needed.

## 3. The six Task766 repairs on the installed call graph

### 3.1 Row-derived IDs and terminal sequencing — not closed

The ordinary row-local part is materially improved.  V29
`_strict_segment_ids` (lines 134--163) derives the expected `R:<row>` and
checks all row records, query events, optional query, and paired terminals.
The wrong-ID fixture reaches this code and rejects its mutation.

Physical row transitions are not authenticated, however.  V29
`_apply_shard` (lines 409--417) and v39 `_v39_replay_shard` accept the prior
row when its ID merely occurs in `completed_terminals` copied from a
self-sealed producer HEAD.  Neither binds that compact item to the independently
materialized ordinary terminal record/event.  A bounded installed-callable
probe showed a fabricated `{'query_id':'R:27'}` roster item advances state to
row 28 and reaches query validation; deleting it correctly raises
`v29:apply_row_transition`.  Thus the local missing-terminal check works, but
an attacker-supplied terminal satisfies it.

### 3.2 Two passes, current reducer, normalized coset, and complete HEAD — not closed

V29 has removed the old third physical-shard pass.  `restore_files` performs
one envelope pass, and `direct_restore` performs one validate/apply pass.  In
that second pass the candidate is reduced against the current B owner and an
accepted row is inserted before the next candidate (lines 433--453).  The
duplicate-after-insertion control is therefore a real partial repair.

Four reached defects remain:

1. On v51's fresh root, the nonempty ordinary-basis branch at lines 628--637
   marks the store base-loaded but does not install the archive base identity,
   sequence, tail, or chain.  With zero local shards, `_current_state` has no
   `chain`; `_compare_head` lines 808--815 fails.  The bounded reproduction
   returned `v29:complete_head_binding`, with `base_sequence=0`, local
   `head.chain=00...00`, and `state.chain=None`.
2. The producer checks that the candidate/raw rows agree, but never checks
   that the stored normalized boundary row is in that candidate's coset
   modulo the pre-insertion reducer.  A structurally valid entry with raw row
   `{'raw-column':1}` and stored row `{'stored-boundary':1}` passed
   `_entry_for_envelope`; `_apply_shard`'s next semantic operation is direct
   insertion.  V39 has a coset loop, but it does not bind the scalar found by
   that loop to either recorded normalization scale.
3. `_compare_head` makes base fields, record/event/dual counts, digest fields,
   and `completion_state` conditional (lines 818--850).  A resealed HEAD with
   all of those fields deleted passed the installed comparison.  V39 repeats
   the same optional/default pattern at lines 902--921 and 978--1005.
4. The live bordered owner still emits the wrong scale for a new boundary
   rise.  Calling the installed `add_boundary({'z':2}, ...)` produced
   `boundary_scale=2, combined_scale=2`; v434 requires `2/1` because the
   already normalized boundary row enters the virtual combined chronology.
   Both producer and checker structural gates also accepted exchanged `2/1`
   and `1/2` declarations without deriving them from the reduction.

Therefore this is neither a valid initial resume nor a complete authenticated
HEAD/coset reconstruction.

### 3.3 Bounded ownership — not closed

There are useful improvements: the live producer has one packed large B
owner, immutable raw K plus the small Z border, one decoded physical body at a
time, no retained per-shard target/source-word/bridge body, and exactly two
physical shard decodes.  `self.shards is self._shard_meta`, so the old second
path list is gone.

The full contract is still false.  `reference()` creates another list of all
metadata dictionaries (line 795) while the store retains `_shard_meta`.
`close_batch` recomputes both cumulative counters by summing the entire
metadata history after every shard (line 748), an avoidable quadratic reached
path.  More importantly, the scale metadata is not truthful for later live B
rises as shown above.  Hence the required one-owner, one-body, compact and
truthful stream is only partially met.

### 3.4 Materialized RESOURCE and exact no-progress relation without K — not closed

V39's RESOURCE helper does avoid Arithmetic/K construction and returns an
`ordinary_continuation` descriptor.  The rest is not an authentication of the
claimed continuation:

* The installed ordinary materializer, in the generated checker owner lines
  3981--4019, explicitly requires `next_row == 27`.  A monkeypatched genuine
  state at 28 reached `physical:ordinary_cursor`.
* `row27_origin` is optional on RESOURCE (v39 line 1057).  When present,
  `_v39_origin` requires its epoch and semantic/completed counters to equal
  the final ordinary state (lines 802--806), which rejects a genuine prefix
  after progress.  It then copies the entire final state and edits a few
  lists; that does not independently reconstruct the origin.
* `_v39_relation` only reseals values copied from the physical reference.  It
  never relates them to the materialized ordinary state.  RESOURCE shard
  replay checks identity/seal/chain/query and sums producer-declared counts,
  but does not recompute masks, B rank, record/event/dual evolution, epoch, or
  semantic counters.
* The RESOURCE helper does not stream-hash/open the supplied base archive.
  V51 hashes the downloaded file before either program, but the checker route
  itself only compares producer metadata here.

An end-to-end call to `_validate_resource_v39` accepted a resealed open HEAD
with no origin, no base/count/digest/completion fields, and arbitrary unequal
`rank=7`, `boundary_rank=9`.  Its self-consistent `no_progress_relation` also
passed.  This is precisely a forged RESOURCE continuation, not an optimization
that can be accepted because K is skipped.

### 3.5 Sequential rows through R:28 and genuine final EOF — not closed

No bounded test reaches two completed physical rows.  The v29 fixture writes
two synthetic one-candidate shards, one tagged R:27 and one R:28, and supplies
a fabricated R:27 terminal in HEAD; it does not drive the real
prepare/close/commit/publish lifecycle.  Its `final_positive_eof` control is
actually an open R:28 HEAD.  The v39 fixture merely calls `_eof_binding_v39`
on a fabricated `next_row=29` dictionary and manually increments the
`physical_validation` counter.

The real writer also preserves stale obsolescence.  After a row commit and
`publish_obsolete`, the next `prepare` clears `terminal` but `_set_head_base`
copies the old `head['obsolete']` value (lines 657--707).  A bounded call of
the installed lifecycle ended with query `R:28` and `obsolete=True`.  The
same value survives later batches.  `_checkpoint_reference` only emits the
physical continuation when `obsolete` is false (lines 924--934), so a RESOURCE
stop in that row loses the physical route.

Even after repairing that producer state, v39 cannot materialize an ordinary
cursor beyond 27, and both final-EOF checks trust the unbound HEAD terminal
roster.  Genuine R:27 completion, R:28 completion, and final EOF are not
reached.

### 3.6 Independent nonempty K and complete B+K comparison — not closed

`_rebuild_k_raw_v39` does independently evaluate the supplied reduced word
and reconstruct checker-side `rho0`, `rho1`, `q`, and one normalized row.
However, it takes the producer discrepancy verbatim and only checks that its
keys parse.  It does not reconstruct that discrepancy from the required
candidate/E/Q/c/ancestry/raw-coefficient recurrence.  Most semantic fields
are optional, including producer `rho0`, `rho1`, and `q` (lines 1172--1182).
A nonzero discrepancy in the kernel of the test `psi`, with forged recurrence
fields and all optional evidence omitted, was accepted by the installed raw-K
builder.

The positive constructor then replays B, inserts those rebuilt K rows, and
sets `A4_invariant_closure=1`; it does not independently reconstruct the full
authority row stream, bridge, queue/action matrices, inverse laws, anchor, or
closure.  `_compare_kernel_v39` compares only the compact B/K label and row
digest stream plus three flags (lines 1270--1290).  A producer with a forged
full K roster, `A4_invariant_closure=0`, forged row stream, and a forbidden
claim passed this comparison when the compact stream was copied to the
checker object.

The fixture does not cure this: it replaces both `_validate_physical_v39` and
`_rebuild_k_raw_v39` with lambdas before calling `_positive_result_v39`
(lines 1469--1497).  Thus no fixture call reaches base archive replay, shard
replay, current candidate reduction, or the real raw-K reconstruction on the
positive main route.

## 4. Route exclusivity, independence, and mutations

V51 itself is sequential, permits one producer terminal and one checker
terminal, rejects tracebacks/hard stops, and does not run RESOURCE and
positive concurrently.  Semantic selection is still made too early:
`_validate_terminal_v39` chooses RESOURCE from pending `status` alone (lines
1293--1300), before `_route_guard_v39` binds status, terminal, complete, and
checkpoint type.  Replacing only the two route helpers with sentinels showed
that the inconsistent tuple `status=UNKNOWN_RESOURCE`, `terminal=PASS`,
`complete=True` enters the RESOURCE helper.  A later guard may reject it, but
the commissioned pre-entry route exclusivity is absent.  The RESOURCE branch
also returns early from `_validate_terminal_payload_v39` rather than applying
the inherited complete payload validation.

The bounded mutations were continued after every failure:

| mutation/control | installed result |
|---|---|
| wrong ordinary row ID | rejected by v29 strict row-ID logic |
| missing R:27 terminal before R:28 | `v29:apply_row_transition` |
| fabricated self-sealed R:27 HEAD terminal | transition accepted to R:28 query check |
| incomplete/resealed producer HEAD | `_compare_head` accepted |
| unrelated candidate and stored B coset | producer entry gate accepted |
| scale arrangements `2/1` and `1/2` | both producer/checker gates accepted; live scale-2 rise emitted `2/2` |
| honest ordinary `next_row=28` | `physical:ordinary_cursor` |
| two-row writer lifecycle | next prepare retained `obsolete=True` |
| RESOURCE forged ranks/no origin | full RESOURCE helper accepted |
| fabricated K recurrence/kernel discrepancy | real raw-K builder accepted |
| forged full positive/K/closure subobjects | final comparison accepted |

Exact checker-fixture counters further delimit its evidence:
`base_archive=0`, `replay_shard=0`, `candidate_reduce=0`, `k_rebuild=1`,
`positive_compare=2`, `positive_route=4`, `resource_validation=2`, and
`physical_validation=1`.  The last count is a manual `_v39_call` immediately
before a synthetic EOF dictionary, not a call to `_validate_physical_v39`.
Accordingly the checker is independent for neither the reached positive K
certificate nor its full advertised invariant.

## 5. Avoidable runtime and memory paths

The physical producer improvement is real: one envelope decode plus one
validate/apply decode, one current shard body, one packed B, no combined B row
map, and no complete-chain replay per search candidate.  V51 has no
concurrency and does not pass `--selftest`; I found no repeated full action
matrix snapshot newly introduced by v29/v39.

Unnecessary reached work nevertheless remains:

1. V29 `close_batch` performs two full-history `sum(...)` traversals per
   shard.  Maintain the two scalar totals incrementally.
2. V29 `reference` duplicates the complete metadata list and dictionaries
   while the store remains live.  The entries already have string paths, so
   the second list is unnecessary.
3. In honest RESOURCE with a delta ordinary reference and the producer's
   normal `row27_origin`, `_validate_resource_v39` materializes the whole
   ordinary chain once, then `_v39_origin` materializes it again.  The latter
   also executes `json.loads(canon(final))`, retaining a full serialized copy
   beside `final`.
4. The inherited materializer first calls `validate_delta_terminal_chain`,
   then loops over the chain again; in that loop each segment is read once to
   compute the identity hash and again by `read_once` (generated owner lines
   3987--4006).  Combined with item 3, this is not a bounded one-materialization
   RESOURCE path.

These are actual installed branches, not requests for speculative
optimization.  The origin/full-state copy is especially inconsistent with
one large owner plus bounded scratch.  Therefore an unnecessary slow or
memory-heavy reached path remains even though the physical shards themselves
now use at most two passes.

## 6. Bounded sequential checks

All filesystem-writing checks used external temporary directories.  The
source tree was not used for generated outputs.

| check | result | elapsed | peak RSS |
|---|---|---:|---:|
| `python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v29.py crosscheck/check_d972_r07_word_independent_successor_kernel_v39.py` with external `PYTHONPYCACHEPREFIX` | exit 0 | 0.265548 s | 24,289,280 B |
| `python -B search/d972_r07_word_independent_successor_kernel_v29.py --fixture` | PASS | 0.749244 s | 65,462,272 B |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v39.py --fixture` | PASS | 0.486601 s | 60,579,840 B |
| v51 GAP generation in an external mirror via `gap.ps1 run_v51.g` | exit 0 | 15.232090 s | not sampled |
| external `bash -n ci/out/task774_v51.sh` | exit 0 | 0.040406 s | not sampled |
| `python -B -` bounded call-graph/mutation harness | results tabulated above | 0.517378 s, plus two focused probes under 1 s each | not sampled |

The generated shell is 10505 bytes, SHA-256
`07ef2fdde5ab940e7c8d35bd6b0f032463747ea6647b8a8c0618456db68bc2f8`,
with 86 LF, zero CR/high/NUL bytes, and final LF.  Generation printed
`TASK552_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN`.  This establishes
generation and syntax only; the shell was not executed.  No child process was
left running.

## 7. Smallest finite repair set

Keep v28/v36/v50, v434, the authority, candidate order, roster, and caps
frozen; make a new versioned producer/checker/driver repair.

1. On fresh physical-root resume, authenticate the pinned archive base even
   when the ordinary basis is nonempty.  Reconcile the ordinary B prefix with
   the archive stream into the same packed owner, append only the physical
   continuation, and initialize base identity/sequence/tail/chain and the
   zero-local-shard current state before any HEAD comparison.
2. Cross-bind every physical row transition and final EOF terminal to the
   independently materialized ordinary terminal record/event, not a
   self-sealed HEAD roster.  Derive the candidate-to-stored-row coset and both
   normalization scales from the current reducer.  A live scale-2 boundary
   rise must record combined scale 1.  Make every complete HEAD field
   mandatory and exact, and clear `obsolete` when the next query opens.
3. Keep the two physical passes, but update cumulative counters incrementally
   and avoid the second metadata-list copy.  Retain only one current decoded
   body and one packed B owner.
4. Generalize ordinary materialization beyond row 27.  In one streaming
   materialization, derive and authenticate the actual row-27 prefix rather
   than equating it with or copying final EOF.  Make origin mandatory where
   needed.  RESOURCE must hash/authenticate the base and fully validate
   physical shard semantics and exact ordinary/physical no-progress state,
   while still never constructing K.
5. Drive installed prepare/close/commit/publish, restore, R:27-to-R:28
   transition, and genuine final EOF in bounded tests.  Remove all row-27
   terminal hardcodes and require the reconstructed chronological terminal
   state at every later row.
6. Reconstruct K's discrepancy and all mandatory recurrence evidence from
   checker-side words/arithmetic, then independently reconstruct and compare
   the complete B+K invariant and closure inputs rather than only compact row
   digests.  Run route guard before either helper and exercise the unpatched
   physical, RESOURCE, raw-K, positive-constructor, and final-comparison
   callables in fixtures.

SAFE_TO_DISPATCH_GHA=no

TASK766_SIX_SEMANTIC_REPAIRS_CLOSED=no (0/6 fully closed)

UNNECESSARY_SLOW_OR_MEMORY_HEAVY_REACHED_PATH_REMAINS=yes

A4: 1/3 THROUGH ROW 26; ROW 27 NOT ADVANCED

A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED

verified=false

VERDICT=FAIL_A4_BORDERED_RESUME_REPAIR_V4

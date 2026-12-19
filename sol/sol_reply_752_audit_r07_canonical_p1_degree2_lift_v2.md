# Sol Task752 — hostile audit of the canonical P1 degree-two lift v2

## Ruling

The v2 producer is **not safe to dispatch for the real GHA build yet**.  It
closes many of the v1 release defects, but four finite defects remain.  Two are
load-bearing even before performance is considered:

1. the alleged checker-v4 result gate accepts objects which checker-v4 cannot
   emit, including empty checker digests and mutated nested ranks/counts; and
2. a seed-type old defect is reconstructed with the *new target character*
   instead of the old origin's `lower_character`.

The advertised selftest does not enter the affected old-defect path and uses
several disconnected substitutes.  In addition, the instruction path repeats
potentially dominant row decoding/hashing work and performs an avoidable
whole-instruction-file resident read at the end.  These are local code defects;
they do not reopen the paper argument in v483+v486.

I read every file required by Task752 completely.  I did not read/replay the
large real parents, construct the 292,444,992-byte cache, run GHA, use git, or
re-audit row-36 arithmetic.

## 1. Exact bytes and v1-to-v2 executable change

All Python inputs below have zero CR bytes.  `LF` is the number of byte `0a`
characters, not an editor line estimate.

| file | bytes | LF | final LF | SHA256 |
|---|---:|---:|---|---|
| `search/d972_r07_canonical_p1_dag_degree2_lift_v1.py` | 18,300 | 240 | yes | `d660487a83a7cc3b1dc016192fa9274e4cedd634188ebd95cdd141fe7ab81190` |
| `search/d972_r07_canonical_p1_dag_degree2_lift_v2.py` | 74,018 | 1,643 | yes | `de6efb8a513b2966e344d891ecb1f65dc47e259adbcce3194b3861838f24ab53` |
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v5.py` | 41,619 | 382 | yes | `dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf` |
| `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v4.py` | 132,129 | 2,719 | yes | `cc9a27e8ab447ecd6e4fbebbd1240195e442d6c5eb14241a5f9d7c669154ee19` |
| `search/d972_r07_a0_first_rung_grade1_v4.py` | 144,552 | 3,326 | yes | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |
| `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` | 145,917 | 3,499 | yes | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` |
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | 47,995 | 545 | yes | `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73` |
| `search/d972_r07_a0_c2fourier_joint_floor_v1.py` | 26,235 | 508 | yes | `6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba` |
| `scratchpad/a0_paper_words_v1.json` | 115,928 | 0 | no | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |

The governing documents also remained LF-only.  Their SHA256 values were
v483 `60b745781b5a10ada68445b852ca8c79958a8ac2ae2fb7a5b922275afbcc7393`,
v486 `fcb34e306e2d568f55985b56fb049cd56d269e93a906b2b5362bdcc6658ddcb7`,
v491 `56b9851b3ff67138419793514494d3737017dd1680cdccb1e15d92eb85090181`,
v494 `6cfc1e67667b769345f5a62c22760c8d3020d2629e93f2ab7c2853e11ff10042`,
Task738 reply `1398469294375f8d9a63a0b1c5a1f5e1363a7a71db6c631361b1e51d898ed334`,
Task746 instruction `1f96d39c45ca6f554b9d80253cb7b8feeca21919845a6dc9e2d0de604dc3a3df`,
and Luna746 reply `956f50b6ef58bd77333f81c88af001539c63acfcab2403fc5eb0ea4dbe4fd926`.

An AST scope/call comparison gives the complete structural delta.  The sole
removed definition is `rss`.  The added definitions are:

- byte/file boundary: `is_reparse`, `stable_identity`, `regular`,
  `canonical_file`, `read_words`, `load_dependencies`, all four
  `FileRegistry` methods, `register_blob`, `artifact_entry`,
  `launch_expected_receipts`, and `validate_launch_manifest`;
- DAG/checker boundary: `validate_expression`, `validate_actor_order`,
  `validate_defect_origins`, `validate_authenticated_dag`,
  `validate_checker_phase`, and `validate_checker_result`;
- recurrence/durability/ancestry: `rss_linux`, `raw_component_digest`,
  `full_row_digest`, `PackedCache.sync`, all four `InstructionSink` methods,
  `checkpoint`, `instruction_receipt`, `expected_p1`, `projected_seed`,
  `reduction_digests`, and `make_instruction`;
- fixture/CLI: `_expect_reject`, `_fixture_join`, both `TinyGrade1` methods,
  all five `TinyP2` methods, both `TinyP1` methods,
  `fixture_receipt_validation`, and `validate_cli`.

Among definitions present in both versions, the scopes whose normalized
outgoing call sets changed are exactly `LazyP1.close`, `LazyP1.row`,
`PackedCache.__init__`, `PackedCache.append`, `authenticate_inputs`, `build`,
`canonical`, `compile_old_defect`, `compile_packet_v486`, `enforce`,
`file_sha`, `load_exact`, `main`, `parser`, `recurse_node`, `scale_full`,
`selftest`, and `validate_node`; the remaining common scopes retain their
normalized outgoing call set.  The load-bearing route changed from

```text
v1 main -> build -> load_exact/path loader + weak authenticate_inputs
        -> assemble_b1_relations -> retained seed/projector arrays
        -> old/new recursion -> cache + flat instructions -> replace
```

to

```text
v2 main -> validate_cli -> build -> authenticate_inputs
        -> load_dependencies(exact bytes, ordinary grade1/floor binding)
        -> v5 phase validators + v5 join + checker/launch gates + DAG gate
        -> FileRegistry -> LazyP1 memmaps -> on-demand origin compiler
        -> recurse_node -> PackedCache + InstructionSink/checkpoints
        -> terminal receipts/registry recheck -> replace
```

The v1 calls to `assemble_b1_relations`, retained `evaluate_seed_precision2`
array construction, retained `project_full_by_words` arrays, optional `rss`,
and `importlib`'s reopening `exec_module` are absent from the v2 production
route.  This is a real and substantial correction, not a cosmetic rewrite.

## 2. Semantic-v5, checker-v4, and launch authentication

The producer-v5 side is good.  Lines 857--906 read six canonical byte strings,
apply v5's exact prepare and four block validators, apply the five-receipt join
checks, execute `sem.join` on the five phase paths, and compare both the sixth
object and its canonical bytes to that deterministic result.  There is no
invented sixth schema.  The raw prepare/block envelopes are separately opened
and checked before cache allocation.

The launch gate has an exact key set and binds the five raw body identities,
six receipt hashes, checker-result hash, producer/v5/checker executable hashes,
the import hashes, seven semantic-file hashes, and exact ancestry

```text
source_run     = 33677346616
source_attempt = 1
source_head    = 22c6dddb43d107c05e65f53ad898823ae8ebe276
prepare body   = 1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865
```

The DAG gate also checks old ranks `(505,503,503,503)`, new ranks
`(1509,1512,1512,1512)`, all 8,059 nodes, origin ranges, and exact actor order.

The independent-checker **result** gate is not adequate.  Lines 767--847 check
the outer schema/marker/terminal, outer ancestry, totals

```text
old=2014, new=6045, dag=8059, global=32280, old-local=8232,
direct-packet=32928, packet-basis=32928, new-actor=24180,
compound=65340,
```

receipt hashes, and false flags.  But `validate_checker_phase` does not require
the exact checker prepare/block key sets and does not validate nested counts,
ranks, attempts, equality/projector data, DAG/body/basis digests, telemetry, or
the required nested `checker_digests`.  The outer `checker_digests.prepare` and
four block entries are checked only for container shape, not content or linkage
to the nested receipts.  The fixture itself demonstrates the defect: it passes
producer-v5 fixture receipts with only `independent_checker=True`, omits their
nested `checker_digests`, and supplies `{}` plus four `{}` objects as the outer
checker digests.

A bounded mutation probe through the production `validate_checker_result`
gave:

```text
missing nested checker_digests: accepted
outer checker_digests prepare={} and blocks=[{},{},{},{}]: accepted
nested block rank changed to 0: accepted
nested block counts changed to {}: accepted
outer prepare checker digest changed to {"forged":true}: accepted
```

Thus pinning checker-v4's source and a launch hash does not establish that the
supplied JSON has checker-v4's result semantics.  A launch manifest can bind a
self-consistent forged JSON just as easily as a genuine result.  This violates
v491 section 1 and Task752 item 2.

This is specifically a **lift-producer consumer-side input-authentication
defect** in v2; it is not a finding that checker-v4 itself emits the malformed
objects above, and it does not reverse the separate audit of checker-v4's own
implementation.  On the contrary, the witness works because v2 accepts shapes
which the pinned checker-v4 result constructor does not emit.

**Minimal repair:** give checker prepare, checker block, their digest records,
and the outer result exact schemas.  Reuse the checker-v4 peer field validators
where their schemas agree; additionally require the checker-only digest key
sets, bind outer prepare/blocks digests exactly to the corresponding nested
`checker_digests`, recompute the semantic-family digest, and check all fixed
ranks/counts/body/basis/DAG fields and typed finite telemetry.  Add live
mutations for each linkage, not only the marker.

## 3. Stable imports and transitive binding

This part is correct in production.  `load_exact` reads one byte string, checks
its SHA, compiles that same byte string, and executes it without a loader path
reopen.  `load_dependencies` installs the exact floor and grade1 modules under
their ordinary import names before executing the exact prebuild bytes, then
requires `p2.grade1 is g1` and `g1.floor is floor`.  Semantic-v5's v4 loader is
rebound to that authenticated `g1`.  Words, bodies, basis blobs, packet blobs,
receipts, checker result, and launch manifest enter the compact registry and
are size/SHA/stable-identity checked again before promotion.  This is the
single-owner boundary authorized by v491; no generalized sandbox is missing.

The selftest's alleged transitive-source rejection is narrower: it appends one
byte to grade1 and calls `load_exact` with the old SHA, so it tests only a direct
hash mismatch.  It does not exercise either production identity assertion.
That fixture gap is included in section 9.

## 4. Actor order and four selections

The production constant is exactly `(1,-1,2,-2)`.  It is checked against all
four imported modules, against every authenticated old/new actor-order field,
and against the 8,232 enumerated defect origins.  Transition reconstruction
uses

```python
old["record"]["actor_transitions"][origin["pivot"]][
    ACTORS.index(origin["letter"])]
```

and applies the same letter to the complete parent.  This repairs the v1 slot
error for all four letters.  Old and new actor DAG origins likewise constrain
letters to the same exact tuple and parents to earlier rows.

The production code is sound here, but the selftest is not evidence for it:
lines 1499--1505 merely call the tiny action stub four times.  That stub ignores
the letter, and the test never calls `compile_old_defect` or selects any of the
four stored transition expressions.

## 5. The v486 packet compiler and a new character regression

The second half of the packet path is implemented correctly.  Once supplied a
complete old defect, `compile_packet_v486` requires P0 and auxiliary zero,
requires nonzero P1, calls the full `project_full_by_words`, checks projected
P0/aux and all three off-character P1 slices, compares the selected packed P1
bytes exactly, and only then returns to `recurse_node` for DAG reduction.  It
does not call either Task565 helper.  The full precision-two action/projector
keeps all six degree-two monomials coupled.

The first half has a load-bearing regression.  Semantic-v5 lines 136--152
construct each old seed defect by projecting the seed with the **old block
label** `label = CHARACTERS[lower_character]`, then subtracting that old
block's reductions; the resulting four-character P1 defect is what the four
packet streams record.  V1 lines 121--129 likewise used `projected[ci]`, where
`ci = origin["lower_character"]`.

V2 lines 734--743 still choose reductions from
`prepare["old_blocks"][origin["lower_character"]]`, but project the seed with
the unrelated `projected_label` argument.  The only production caller, lines
1130--1137, passes the **new target block** `CHARACTERS[character]`.  Therefore
for a seed origin with old character `mu` and target packet character `lambda`,
`mu != lambda`, the code computes

```text
projected_seed(P_lambda, seed) - old_reductions_from_block_mu
```

instead of the required complete old defect

```text
projected_seed(P_mu, seed) - old_reductions_from_block_mu,
```

and only after that should it apply `P_lambda`.  This is not a harmless label
in the receipt: the degree-zero cancellation belongs to `mu`.

A tiny dependency-injected call through the production function reproduced
the distinction:

```text
origin character (0,0), target character (0,1):
current caller label  -> REJECT old_defect_p0_aux
required origin label -> ACCEPT, P0=0 and P1 nonzero
```

The exact P0/P1 packet gates may turn this bug into a stopped build rather than
a false candidate, but a producer expected to finish the canonical 8,059 rows
is not safe to dispatch with it.

**Minimal repair:** remove `projected_label` from the seed-defect interface (or
ignore it for the seed branch) and call

```python
projected_seed(p2, context, words, origin["seed"],
               CHARACTERS[origin["lower_character"]])
```

to reconstruct the old defect.  Continue to pass the new target character
only to `compile_packet_v486`.  Add a fixture with `mu != lambda`; otherwise
this precise regression remains invisible.

## 6. Recurrence, truncation, and terminal packing

Apart from the packet-origin defect above, the recurrence implements v483.
`recurse_node` copies the raw origin, subtracts each authenticated reduction
with scalar `-coefficient` in stored order, applies the common scale in
`{1,2}`, and byte-compares the complete four-character P0/P1/aux flattening
against the authenticated P1 row.  `validate_node` has exact key sets,
plain-integer fields, unique strictly prior reductions, and strictly prior
actor parents.  This check is invoked on every old and new row.  The two loops
use the exact offsets

```text
[0,505,1008,1511,2014,3523,5035,6547,8059]
```

and require terminal cursor 8,059.

Each P2 row has 145,152 trits, is checked to lie in `{0,1,2}`, is packed four
trits per byte into 36,288 bytes, and has all six monomial blocks present.  The
terminal size check is exactly

```text
8059 * 36288 = 292444992 bytes.
```

No actual row establishes these facts in this audit; these are code-path and
constant findings only.

## 7. Resident state and avoidable GHA work

The important v1 resident-state defects are gone.  The production AST has no
call to any of

```text
assemble_b1_relations, origin_full_lift, full_lower_zero,
build_b1_degree2_lifts, build_module_core/state,
build_physical_core/state.
```

Following the imported primitives used on the production path also finds no
transitive call to those builders.  P1 bases are read-only memmaps.  Seeds are
evaluated/projected on demand; there is no retained 44-seed or 176-projector
array, all-row numeric matrix, 32,280-relation object, retained basis forest,
or physical/module construction.  Keeping the five authenticated JSON DAG
bodies is expressly permitted by v491.

There are nevertheless three avoidable costs in the load-bearing path:

1. `recurse_node` decodes every reduction parent to perform the subtraction.
   Immediately afterwards, `make_instruction -> reduction_digests` decodes the
   same parents again and repacks/hashes their complete P0/P1/P2/aux rows.
   This repeats work once per reduction edge, not merely once per one of the
   8,059 rows.
2. Every instruction serializes the same reduction list twice, under both
   `reductions` and `ordered_reductions`.
3. `instruction_receipt` uses `path.read_bytes()` and then `raw.splitlines()`,
   retaining the whole variable-size instruction file plus a line list at the
   terminal boundary.  Its size is driven by all reduction edges and their
   duplicated digest/list data, so the code supplies no useful small bound.

These costs are especially material because the intrinsic hot path is already
the sequence of full precision-two actions/projectors plus all prior-row
reductions.  I cannot honestly predict completion inside 12 hours without the
forbidden real artifacts, but a second full decode/pack/hash per reduction is
not part of v483 and should not be paid before the first GHA run.

**Minimal repair:** retain one compact full-row SHA per completed row (8,059
digests, not a numeric matrix), use it for actor/reduction ancestry, and never
decode a parent a second time solely for its receipt.  Serialize one ordered
reduction field.  Validate/hash the instruction file incrementally line by
line rather than with `read_bytes().splitlines()`.

## 8. Checkpoints, failure semantics, promotion, and ancestry

The cache and instruction stream are both flush/`fsync`ed at every global
128-row boundary and again at the terminal cursor.  The progress record is
printed only after both syncs and includes cursor, phase, elapsed time, durable
bytes, and mandatory Linux `/proc/self/status` RSS.  Missing/malformed RSS and
invalid/exceeded caps are hard `UNKNOWN_RESOURCE` stops.  `BaseException`
cleanup covers ordinary errors and interrupts; `main` classifies catchable
resource stops and `KeyboardInterrupt` without promotion.  Input registry and
source hashes are rechecked, cache size and digest are checked, and only a
terminal temporary directory is atomically renamed to a fresh external output.

The checkpoints are intentionally **not resumable**, because every failure
deletes the temporary tree.  This is not a Task752 blocker: v491 requires
durable checkpoint reporting and explicitly requires deletion/non-promotion on
cap or interruption; it does not specify resume.  If experience with the real
hot path later makes resume a release requirement, that is a new versioned
architecture requirement, not something silently inferable here.

The in-memory instruction object carries raw-component digests, origin,
parents, packet hash/row hash, ordered reductions, scale, P1 digest, row
receipt, predecessor, and ancestry; the final manifest binds the launch,
registry, seven files, source ancestry, orders, dimensions, instruction/cache
receipts, terminal ancestry, and false claims.  Two finite details prevent me
from calling the on-disk ancestry complete:

- for a packet seed/transition, lines 1138--1146 overwrite the old-defect
  `literal_input_sha256` with the packet descriptor digest.  The descriptor
  includes the complete old-defect digest and origin id, so the candidate is
  not wholly anonymous, but the separately requested old seed/transition
  literal digest is lost rather than retained alongside the packet input;
- the terminal `instruction_receipt` checks only final LF, newline count, JSON
  parse, and canonical bytes.  It does not recheck node sequence, offsets,
  predecessor links, per-line ancestry, or equality of its recomputed terminal
  head with `manifest["ancestry_sha256"]`.  It also does not compare the
  reread instruction hash with `InstructionSink.digest`.

The same incremental terminal pass proposed in section 7 can validate node
`0..8058`, offsets/lengths, predecessor/ancestry recurrence, final head, and
the streaming digest.  Preserve old-defect literal and packet-projection
literal digests in distinct fields.  This is small release hardening, not a new
framework.

## 9. Bounded selftest reachability

I ran an in-memory compile (no bytecode write) and the bounded command

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -c "from pathlib import Path; p=Path('search/d972_r07_canonical_p1_dag_degree2_lift_v2.py'); compile(p.read_bytes(),str(p),'exec'); print('COMPILE_OK')"
python -B search/d972_r07_canonical_p1_dag_degree2_lift_v2.py --selftest
```

Both exited 0.  The selftest reported `fixture_accept=3`, `rejections=16`,
`all_four_actor_slots=true`, `scale_two=true`, no direct forbidden calls, and
`verified=false`.

That PASS does not meet Task746 section 6 / Task752 item 9:

- the canonical sixth join is synthesized by `_fixture_join`; neither the
  positive nor terminal mutation calls `sem.join`.  The mutation is merely
  `require(altered == join)`, not a production receipt validator;
- the checker positive is a non-checker object accepted because of the
  production validation hole described in section 2;
- `compile_old_defect` is never called.  Consequently no exact old seed defect,
  no transition expression selection, and no old-character/new-target split is
  tested;
- “all four actor slots” invokes a tiny stub which ignores its `word`; it does
  not select four transition slots;
- the alleged “ordered reduction with scale two” has
  `"reductions": []`.  Scale and P1 mismatch are live, but reduction order,
  coefficient sign, and their interaction with scale are not;
- after cursor 1, `cache.row(tiny, 1)` fails the prior-only index check before
  reading, so it does not reach `cache_eof`;
- `instruction_receipt` receives one valid file only.  No final-LF or row-count
  mutation is passed through it;
- no output isolation gate is called;
- the source-pin mutation is a direct wrong-SHA test, not a transitive grade1
  binding rejection.

The node bool/origin, forward/duplicate reduction schema, bad packing,
nonzero-P1 full-projector packet mutation, checkpoint, and exact P1 mismatch
tests do reach production helpers and are useful.  They do not compensate for
the missing cases above.

**Minimal repair:** factor small production validators where necessary, then
make the bounded fixture invoke the exact sixth-join comparison, exact checker
schemas/linkages, `compile_old_defect` for an old seed and all four transition
letters (including `mu != lambda`), a pivot-1 recurrence with a real prior row
and nonempty ordered reduction under scale 2, a truncated prior-row read that
reaches `cache_eof`, mutated instruction LF/count/ancestry, the actual output
isolation gate, and a mismatched transitive-module identity gate.  Each
mutation must be rejected by the production function, not by an ad hoc
equality assertion.

## 10. Hot path, finite blockers, and claim boundary

The real hot path will be the 2,014 old plus 6,045 new full-row origin
evaluations, particularly word actions/full filtered projectors and the
authenticated reduction edges.  Dense live rows are about the expected
P0/P1/P2 working width, while persistent numeric state is the P1 memmaps and
292,444,992-byte packed P2 cache.  No credible wall-time estimate is available
without the prohibited parents.  After eliminating the repeated receipt work,
the first real GHA run is the appropriate bounded measurement; a resource stop
must remain `UNKNOWN_RESOURCE`.

Before that run, the exact finite repairs are:

1. validate the exact checker-v4 nested result and all digest linkages;
2. reconstruct seed-type old defects with their old `lower_character`, then
   apply the new target projector separately;
3. replace the disconnected fixture cases with the production-path cases
   enumerated in section 9;
4. remove the per-reduction second decode/pack/hash, duplicate reduction JSON,
   and whole-file instruction copy, while streaming a complete on-disk ancestry
   check and retaining distinct old-defect/packet literal digests.

The producer has not emitted an actual 8,059-row lift here.  Even after repair,
producer output alone is not cross-checked and is not Lean-verified.  It does
not establish connection, grade-two, A0, COMMON, cofinality, fake, or Ihara.

```text
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
CROSS_CHECKED=no
verified=false
```

VERDICT=FAIL_WITH_FINITE_BLOCKERS
SAFE_TO_BUILD_GHA_WORKFLOW=no

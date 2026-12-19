# Sol reply 738 -- hostile audit of canonical P1-DAG degree-two lift v1

```text
VERDICT=PASS_WITH_FINITE_REPAIR
SAFE_FOR_GHA=false
verified=false
```

This is a finite implementation/authentication repair verdict, not a theorem
failure.  The v483 recurrence with the v486 complete-projector correction is
mathematically adequate for a canonical lift candidate.  The present producer
is not safe to dispatch: the canonical sixth semantic receipt is rejected by
the producer's own schema, and transition packet origins use the wrong actor
slot for three of the four letters.  The immutable-parent, resident-state,
progress/resource, manifest, and live-fixture contracts also remain incomplete.

I audited every numbered requirement of Task734 in its original order.

## 1. Required sources

I read completely the Task738 kickoff and all ten files it names.  I also read
the two additional dependencies named by Task734 itself:
`search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` and
`sol/sol_reply_568_audit_r07_a0_grade2_prebuild_v1.md`.  The producer's three
literal import pins match the bytes currently present:

```text
grade1-v4       1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4
grade2-prebuild acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8
semantic-v4     ff50d0ad50e080a15075bb52365987d9e389bf59e5e39666002b710947287a17
```

There is also a newly established dependency disposition which a release
audit cannot treat as cured merely because the local pin matches.  The actual
P1 semantic-v4 run stopped because its four record pins authenticated literal
bytes `5c 6e` rather than an LF byte.  The versioned repair is semantic
producer-v5/checker-v3 (v489/Task740).  This lift producer still fixes
`SEM_PATH` and `PINS[SEM_PATH]` to semantic-v4 at lines 19 and 23.  Therefore
v1 cannot be an actual-release consumer of the repaired accepted receipts; a
successor must version-rebind its parser, exact schema, and producer pin to the
accepted v5 receipt family.  This is a finite dependency blocker, not a defect
in the lift recurrence and not permission to retrofit v1 in place.

Mathematical ruling: v483 supplies the prior-only canonical P1-DAG recursion;
Task716 identified a textual premise defect in the packet leaf; v486 repairs
that defect by projecting the complete old defect, whose P1 part is generally
nonzero.  I found no remaining circularity or theorem-blocking gap in that
paper construction.  This favorable paper ruling does not cure the producer
defects below.

## 2. Output and import boundary

The explicit direct-call exclusion passes.  An AST scan of the producer and a
manual trace of every production call found no reachable call to:

```text
origin_full_lift
build_b1_degree2_lifts
full_lower_zero
build_module_core / build_module_state
build_physical_core / build_physical_state
```

The required full primitives are instead reached through the pinned precision-
two module: seed evaluation, complete word projector, complete precision-two
actor action, packing, splitting, and read-only P1 loaders.  Thus the legacy
Task565 zero-P1 packet branch is not in the production call graph.

The import authentication is not immutable, however.  `load_exact` at lines
44--48 reads and hashes a path and then asks the import loader to reopen that
path.  A replacement between those operations can execute bytes other than the
bytes hashed.  Moreover, the pinned precision-two module imports grade1 under
its ordinary module name, separately from the producer's pinned `task734_g1`
load.  That transitive import also reopens the source rather than executing the
already authenticated byte string.  This is a mutable-import/TOCTOU loophole,
not merely filename trust.  The repair must execute an authenticated immutable
snapshot or hold and recheck stable file identity through execution, including
transitive local imports.

The selftest AST trap at lines 222--224 inspects only syntactic calls in the
producer.  It would not detect a forbidden helper newly introduced inside an
allowed imported wrapper.  The present manual trace is clean, but the fixture
does not establish the transitive invariant it claims.

Separately, the exact `SEM_PATH` import is exactly the superseded semantic-v4
source.  Hashing it correctly proves which old dependency is loaded; it does
not make the stopped v4 actual run acceptable.  Release import authentication
must move by version to the accepted v5 producer/checker contract rather than
silently changing the bytes under the v4 pin.

## 3. Production interface and authentication

### 3.1 Modes and output isolation

The mutually exclusive `--selftest`/`--build` interface is present.  Build mode
requires all build arguments.  Lines 163--167 require a fresh resolved output
outside the repository and create a sibling temporary directory; line 196
performs temp-to-final `os.replace`.  No final candidate is promoted on an
ordinary caught exception.  This part passes statically.

### 3.2 Five raw P1 parents

The intended five raw parents are the authenticated prepare root and four
ordered block roots.  At line 166, before `PackedCache` is opened at line 172,
the producer calls `semantic-v4.authenticated_prepare` and then
`block_envelope` for block indices 0,1,2,3.  Those accepted validators bind the
canonical head/body, source run/head, counts, old offsets, exact DAG/lead and
expression data, named blob lengths and SHA-256 values, and exact EOF.  The P1
basis blobs are again hashed before their memmaps are installed.  There is no
filename-only acceptance on this initial pass, and the large cache has not yet
been created or grown.  This is the strongest part of the input boundary.

It is nevertheless not a stable launch boundary.  The validated roots and
resolved blobs are closed and later reopened from mutable path names.  Examples
are the words JSON at line 169, the grade1 basis blobs in `LazyP1` at lines
72--74, and the packet blob at line 185.  The safe resolved objects returned by
the validators are not retained as stable handles.  A parent can therefore
change after authentication and before or during use.  The CLI accepts no
immutable launch manifest containing the five exact parent identities.  This
fails Task734 3.3/3.4 even though the initial validators themselves are exact.

### 3.3 Six semantic receipts and terminal join

This requirement fails deterministically for the canonical Task729 join.
At line 158 the first prepare receipt and four block receipts use schemas that
are then passed to `semantic-v4.validate_join_receipts`; that is a useful exact
gate.  The sixth receipt is assigned a different, invented key set containing
such fields as:

```text
phase, block_indices, counts, equality_receipts_sha256,
projector_identity_sha256
```

The accepted semantic-v4/checker-v2 terminal join instead has exact fields
including:

```text
terminal, global_relations, old_ranks, new_ranks, dag_nodes,
old_local_relations, direct_packet_halves, packet_basis_halves,
new_actor_identities, compound_obligations
```

Because `semantic-v4.exact_receipt` enforces exact keys, the genuine canonical
join cannot pass line 158.  Consequently the official six-receipt build stops
before the cache is opened.  This is fail-closed but unusable, not successful
authentication.

Nor would repairing only this local join key set make the current dependency
releaseable: the producer is still pinned to the stopped semantic-v4 lineage
described in Section 1.  Its successor must consume the versioned, accepted
v5 receipts and validate their exact terminal schema; no v4-to-v5 filename or
schema substitution is admissible.

Even an alternate JSON object manufactured to match the producer's invented
key set would receive only the line-159 check
`counts.compound_obligations == 65340`.  The producer does not apply the
checker-v2 terminal validation of `2014+6045=8059`, all per-character ranks,
global order, terminal string, all semantic counts, exact parent linkage, and
all false claim flags.  The repair must accept exactly the canonical join
schema and run the complete terminal validator on all six receipts.  It must
retain the hashes of the bytes actually validated rather than recomputing path
hashes after the long build, as line 195 currently does.

### 3.4 Types, prior-only gates, canonical bytes, EOF, and launch binding

The imported raw-parent validators provide substantial canonical-JSON, typed
integer, range, hash, and EOF protection.  The local node gate is still wrong:

```python
node.get("pivot") == pivot and plain_int(pivot)
```

at line 95 type-checks the loop variable, not `node["pivot"]`.  A direct
read-only probe showed that a node with `"pivot": true` and an untyped origin
containing Boolean `parent`/`letter` is accepted by `validate_node`.  The
function does not validate an exact origin schema at all.  Upstream canonical
parent validation may reject such a mutation first, but Task734 explicitly
requires the production validator/call path not to admit bool-as-int or origin
shape ambiguities; the local gate and its selftest do not meet that contract.

Reduction pairs are locally checked as plain integers, unique, prior-only, in
range, and with coefficient 1 or 2.  Their list order is preserved.  Final
cache EOF is checked exactly at line 194.  These checks pass.  They do not
remove the mutable-reopen gaps above.

## 4. Exact canonical recursion

The global order is correct:

```text
[0,505,1008,1511,2014,3523,5035,6547,8059]
```

Conditional on authenticated inputs and the actor-slot repair below, the core
recursion has the intended mathematics:

- old projected seeds use exact precision-two seed evaluation and the complete
  filtered word projector;
- old and new actor origins call the complete precision-two source action on a
  complete earlier row, so the triangular P1-to-P2 contribution is retained;
- a packet origin reconstructs a complete old seed/transition defect, checks
  P0 and auxiliary parts vanish while requiring P1 to be nonzero, applies the
  complete filtered projector, rejects off-character P1 leakage, and compares
  the selected packed P1 packet byte-for-byte;
- `recurse_node` applies reductions in authenticated list order with coefficient
  `-q`, then applies the common scale 1 or 2;
- after every node it compares `flatten_precision1(P0,P1,aux)` exactly with the
  lazy authenticated P1 row;
- the complete four-character P2 array is cached, so all four characters and
  all six degree-two monomials stay coupled.

There is one load-bearing code error in transition packet reconstruction.
The authenticated grade1 transition table is ordered
`(1,-1,2,-2)`, but producer line 27 declares `(-2,-1,1,2)` and line 127 indexes
the transition expression with that wrong tuple:

| letter | authenticated slot | producer slot |
|---:|---:|---:|
| `1`  | 0 | 2 |
| `-1` | 1 | 1 |
| `2`  | 2 | 3 |
| `-2` | 3 | 0 |

Only `-1` selects the correct stored transition reduction.  The actor action
itself receives the requested letter, but three of four subsequent defect
expressions are taken from a different actor.  The later exact packet and P1
comparisons will normally reject this, so it is predominantly fail-closed;
nevertheless it is not the canonical raw origin and cannot be dispatched.
Use the authenticated module's exact actor order and assert equality at the
boundary rather than duplicating it.

The packet branch otherwise satisfies the v486 correction and does not call
the Task565 `origin_full_lift`/`full_lower_zero` path.

## 5. File-backed cache, resident state, progress, and receipts

The packed arithmetic is exact:

```text
145152 trits / 4 = 36288 bytes per row
36288 * 8059 = 292444992 bytes
offset(i) = 36288*i
```

The width has no padding.  Each appended byte is required to be at most 80.
`PackedCache.row` reads exactly one completed fixed-width row, rejects short
reads, and enforces a prior cursor.  Line 194 requires the final file size to
be exactly 292,444,992 bytes.  No `8059 x 96776`, `8059 x 145152`, or equivalent
numeric dense matrix is directly allocated, and completed D2 rows are not kept
in a Python list.

The stronger Task734 resident-state contract does not pass:

- `p2.assemble_b1_relations(prepare, blocks)` at line 170 constructs and retains
  the entire 32,280-relation nested coefficient presentation even though this
  producer uses only its rank and offsets.  The five already-large decoded JSON
  bodies remain live as well.  This is an avoidable global JSON/coefficient
  accumulation and a substantial slow path.
- Lines 173--174 retain 44 complete evaluated seed rows and 176 complete
  projected rows.  Together they retain hundreds of decoded full rows, not
  one raw row plus one accumulator.  They can be packed/spooled or recomputed
  through a small bounded cache without retaining the whole decoded family.
- Individual mmap slices and cache reads are row-sized; the `max` scans used to
  choose one of four character intervals are constant-size.  I found no local
  concurrency, retry loop, all-row decoded cache, or hidden scan over every
  prior row.  The authenticated edge lists determine the necessary reduction
  work.  Thus the defect is finite and localized, not a demand for an unrelated
  rewrite.

The old loop reports every 128 rows, but the 6,045-row new loop has no progress
report at all.  Further, `stream.flush()` is not `fsync`, so the reported
`durable_bytes` at old-loop checkpoints is not established as durable.  RSS
returns zero if `psutil` is absent, silently disabling the memory cap.  The
time cap remains active, but `KeyboardInterrupt`/other `BaseException`
interruptions are neither classified `UNKNOWN_RESOURCE` nor cleaned by the
ordinary `except Exception` block.  Atomic non-promotion prevents a partial
temp tree from becoming the final candidate, but it does not fulfill the
stated interruption receipt contract.

The flat JSONL record correctly includes node id, origin object, ordered
reductions, scale, fixed offset/length, packed-row SHA, P1 digest, predecessor,
and rolling ancestry.  It does not bind the literal raw-origin input digest or
the authenticated parent bytes that gave that origin meaning.  The final
manifest has the candidate-only status, exact cache/instruction hashes,
dimensions, cursor, import pins, `independent_checker=false`, and false claims,
but it omits exact raw-parent bodies/blobs, immutable launch identity,
source-run/head linkage, explicit character/monomial order, and instruction
row/EOF facts.  Its receipt hashes are fresh post-build path reads rather than
the six byte strings authenticated at launch.  These omissions prevent the
manifest from being the required literal ancestry receipt.

## 6. Bounded live selftest

I ran, with bytecode cache outside the repository:

```powershell
$env:PYTHONPYCACHEPREFIX = Join-Path $env:TEMP 'task738-pyc'
python -m py_compile search/d972_r07_canonical_p1_dag_degree2_lift_v1.py
python -B search/d972_r07_canonical_p1_dag_degree2_lift_v1.py --selftest
```

Both exited 0.  The selftest printed:

```json
{"forbidden_calls": [], "rejections": 5, "selftest": "PASS", "v486_nonzero_packet": true}
```

That PASS is much narrower than Task734 requires.  The toy projector merely
zeros off-character P1 and copies the selected P1; it never exercises the
actual P1-to-P2 contribution of the complete filtered projector.  The fixture
does not call `compile_old_defect`, `recurse_node`, `PackedCache`, either actor
action, or `authenticate_inputs`.  Its actor origin is only an unchecked
metadata field.  Scale 2 is validated but never used in recursion.  It does
not exercise projected-seed recursion, all four actor slots, ordered arithmetic,
P1 truncation mismatch, bad sign/character, Boolean pivot/origin, cache EOF,
bad packing/padding, a real output-isolation gate, or a transitive forbidden
call.  This explains why both the actor-order and Boolean-pivot defects survive
the advertised fixture.

I added only small read-only probes:

1. AST/constants/schema comparison established the actor-order mismatch and
   the disjoint sixth-receipt key families described above.
2. Calling `validate_node` on `pivot=true` with Boolean actor metadata returned
   normally (`bool_pivot_and_untyped_origin=ACCEPTED_BY_validate_node`).
3. Using the pinned real precision-two primitives on a sparse P1-only row, an
   actor with letter `1` produced one nonzero D2 coordinate although the input
   D2 support was zero.  The four real projectors produced D2 supports
   `1,2,3,2` for labels `(0,0),(0,1),(1,0),(1,1)` respectively.  This confirms
   that the triangular P1 contribution is live and that the toy projector is
   not a faithful load-bearing mutation test.

No real five-parent build, 292,444,992-byte cache, workflow, git operation, or
Lean check was run.

## 7. Verdict, finite repair, and claim boundary

The defects are finite, local implementation/authentication defects.  They do
not refute v483+v486 and do not require widening the theorem.  Before any GHA
dispatch, a successor producer must at minimum:

1. accept the exact canonical sixth-join schema and apply the full terminal
   validation to all six receipts, then version-rebind this dependency to the
   accepted semantic-v5/checker-v3 receipt family rather than the stopped v4
   lineage; accept an immutable launch manifest binding the five raw parents,
   six receipt byte hashes, source run/head, and executable/import bytes;
2. eliminate path-reopen races by executing/reading stable authenticated
   snapshots or handles, including transitive imports, words, bases, packets,
   and post-build receipt binding;
3. use and assert the canonical actor order `(1,-1,2,-2)`, with a live fixture
   for all four transition packet origins;
4. enforce exact node/origin schemas and plain integers on the received fields,
   including pivot, parent, seed/defect index, letter, and reductions;
5. remove `assemble_b1_relations` from the build path, derive the already
   authenticated rank/offsets directly, stream/spool only required DAG data,
   release global JSON forests, and bound decoded seed/projector state to the
   stated row budget;
6. report and actually sync checkpoints through both old and new phases, retain
   a working RSS cap without an optional silent zero, and classify/clean
   interruptions as `UNKNOWN_RESOURCE`;
7. bind raw-origin inputs and complete parent ancestry in each instruction and
   final manifest, and validate instruction row count/final LF/EOF;
8. replace the toy fixture with a small dependency-injected run through the
   production authentication, origin, recursion, packing/cache, mutation, EOF,
   and isolation paths, including a real triangular P1-to-P2 canary and a
   transitive forbidden-call audit.

After those repairs, a real GHA replay may emit only a
`CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE`.  It must still be consumed by an
independent checker comparing the packed rows and ancestry; it would not by
itself be cross-checked, and it is not Lean-verified.

Exact sealed producer receipt:

| file | bytes | LF | CR | final LF | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_canonical_p1_dag_degree2_lift_v1.py` | 18,300 | 240 | 0 | yes | `d660487a83a7cc3b1dc016192fa9274e4cedd634188ebd95cdd141fe7ab81190` |

The reply's exact byte/LF/final-LF/SHA-256 receipt is necessarily detached and
is to be computed after this final write; embedding the SHA-256 of a file in
that same file would change the hashed bytes.  The detached sealing receipt is
returned to the parent session with this reply.  No repository file other than
this specified reply was written by this audit.

```text
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
GRADE2_DECISION=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
independent_checker=false
verified=false
```

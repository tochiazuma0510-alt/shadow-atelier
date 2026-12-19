# Task 558 independent audit — A0 first-grade engine v2

## Outcome

The affine arithmetic, transition-defect construction, four coupled-character
closures, lower-first physical fibre, and both mathematical terminal paths are
sound in the frozen implementation.  In particular, the v443 regression is
handled by addition in both staged evaluators, while the checker also has a
separate raw affine/Fox `column` evaluator.

The frozen snapshot is nevertheless **not yet safe to dispatch** in the
preregistered `prepare -> four blocks -> merge -> checker` graph.  I found
three bounded production-release defects:

1. the NONMEMBER checker does not require
   `len(origin_reductions) == origin_count`, so its otherwise sound
   invariant-span argument can silently leave a packet origin unchecked;
2. completed-state resume paths do not re-authenticate the registered
   dimensions and blobs, do not rebind current inputs in block/merge jobs, and
   a provisional merge is not checked against the exact four block digests;
3. there is a crash window after the final merge HEAD is installed but before
   the certificate is written, from which `--merge` cannot resume.  In
   addition, the initial packet-ingestion loop is outside its advertised
   progress/resource checks.

These are local checker/state-machine repairs.  They do not change the finite
question, row space, affine formulas, or terminal mathematics, so the proper
verdict is `PASS_AFTER_REPAIR`, not `STOP`.  No larger test campaign or
speculative optimization is requested.

## 1. Frozen implementation contract

I read every commissioned artifact in full.  The recomputed dependency ledger
is:

| artifact | bytes | SHA-256 |
|---|---:|---|
| `sol/luna_task_554_r07_a0_first_rung_grade1_character_blocks_v2.md` | 11,058 | `e324c19e24aee2c2d6c40f6f494737265dbee8b039ee5c8e1c5e092eb08eb619` |
| `sol/luna_reply_554_r07_a0_first_rung_grade1_character_blocks_v2.md` | 12,957 | `31a61f24d36ef0369b066b6948fadefef01f37e64d075c24244f60cb89523b62` |
| `search/d972_r07_a0_first_rung_grade1_v2.py` | 114,922 | `df3aea9f49f5f76cd52f10923a38f75072eb2fc9cd4808578259ee48c4129ee4` |
| `search/check_d972_r07_a0_first_rung_grade1_v2.py` | 55,010 | `a11824ff42602698219ccd130e1a03d1fd4dcdc76a3cbece4a9ed816e0ac050d` |
| `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md` | 11,696 | `5cb52ffd02d2cd5c89e08080931065123a7208f7d5a2878acddb5d9ac2958fbb` |
| `sol/proof_r07_a0_affine_truncated_two_rung_engine_v443.md` | 10,291 | `80970217b415d7b764e399b5ce5892075b1f82f7f87f0c6199e9f6b0e404f24c` |
| `sol/proof_r07_filtered_transition_defect_closure_v444.md` | 9,953 | `705afdc595f21f64356b70469a8444708b8a8c8e6306c218e942863a560ef645` |
| `sol/proof_r07_first_rung_character_blocks_coupled_monomials_v446.md` | 9,262 | `389ceee1250b892ec4845753af23f4455e619e2d72782931645d8b8176764756` |
| `sol/proof_r07_first_rung_character_projector_word_repair_v447.md` | 4,415 | `3e4bb3e498beb2c44cf3e1f0786ad83c7691312674967877b766e3e61bb496c2` |
| `sol/proof_r07_first_rung_six_grade_index_repair_v449.md` | 1,408 | `0237572f8ee949cdac8129cb9a9dae8c833b00baee2647c0deed194449577ff9` |
| `sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md` | 13,003 | `a088d27203e2064ac8240b813fd15e905ec82633b93b829e89b4a073f111256c` |
| `sol/sol_reply_553_audit_r07_a0_character_blocks_coupled_monomials_v1.md` | 16,864 | `9e06ae4022e6267846561b13fed2f64a73909ba0d3b68436173763cf6bdba1df` |
| `sol/sol_reply_555_audit_r07_a0_six_grade_schedule_v1.md` | 14,309 | `8dcdfbb4825c65bff9698311b735e830c27d39f98405bcfb01af3411d97a2e45` |

Thus all three implementation receipts in the task freeze match byte for byte.
The exact path
`search/certs/d972_r07_a0_first_rung_grade1_v2.json` is absent.  No real
Task554 prepare, block, merge, or mathematical terminal is present.

## 2. Exact affine and Fourier semantics

Let the left actor be

\[
 \ell=\sigma(p_\ell,b)n(k),
\]

and a raw row coordinate be

\[
 [p,a]E(v).
\]

The section-left/kernel-right law independently gives

\[
 \ell\,(\sigma(p,a)n(v))
 =\sigma(p_\ell p,b+a)n(S(a)k+v),
\]

and hence, through degree one,

\[
 L_\ell([p,a]E(v))
 =[p_\ell p,b+a]\bigl(1+(S(a)k+v)\cdot u\bigr).
 \tag{2.1}
\]

This derives v443 (3.1) directly.  It fixes all four sensitive conventions:
PSL multiplication is on the left, the parity of the raw/right coordinate
acts on the actor's kernel, quotient parity is added after that action, and an
actor or physical shift contributes the linear term `S(a)k` in addition to
the row's existing `v` term.

For occurrence tag `j`, write
`mu_j = lambda o A_j^-1`.  A direct degree-one term remains in source
character `lambda` and gets scalar
`mu_j(b_j) = lambda(b)`.  An induced `eta_i` term is routed to target
character `nu_j = mu_j * eta_i`; in source-character coordinates this is
`A_j^*(nu_j)`, and its scalar is `k_i nu_j(b_j)`.  These are exactly the
routes in producer `act_pair` lines 424--454.  Crucially, lines 441--454 use
`_add_mod3` for both direct and induced terms.  Producer `aggregate_pair`
lines 540--582 applies the same derivation to a physical prefix and likewise
adds both sources.  No assignment can overwrite a contribution from another
source character.

For the frozen row, the actor has `b=(0,1)`, `k=(1,2,1)` and the raw row has
`a=(1,0)`, `v=(1,0,0)`.  Since

\[
 S(1,0)(1,2,1)=(1,1,2),
\]

equation (2.1) gives

```text
PSL          4 * 1 -> index 14
parity       (0,1) + (1,0) = (1,1)
kernel       (1,1,2) + (1,0,0) = (2,1,2)
```

At character `(0,1)` and monomial `eta_1`, the raw affine coefficient is

\[
 \chi_{(0,1)}(1,1)\,2=2\cdot2=1\pmod3.
\]

In staged Fourier coordinates this same value is the sum of a direct `2`
from source character `(0,1)` and an induced `2` from source character
`(0,0)`, hence `2+2=1`.  The producer fixture checks the endpoint and this
coefficient at lines 2428--2453.

The checker does not import the producer or the Task542 helper.  Its
`act_source_pair` lines 436--483 independently adds the two staged routes.
More importantly, `column` lines 555--578 first forms the full affine product
`shift * actor * raw`, then Fourier-expands its resulting parity and kernel;
it is not a call to, or a restatement through, the staged accumulator.  The
checker fixture compares this raw path with the staged path on the frozen
counterexample.  Quotient order, right-parity action, occurrence transport,
sign, and PSL left maps all pass.

## 3. Paired lower presentation and four source closures

The real `--prepare` path is complete in the following sense.

1. `build_real_prepare` pins all 18 inputs, requires the accepted
   order-2016 terminal, requires exactly 3,936 raw terms and their frozen
   digest, freely reduces and F3-collects them to exactly 2,622 canonical
   terms, and directly compares both raw and canonical lower replays with the
   target (producer lines 1596--1627).  The complete physical lower regular
   part and the two PB3 plus two normalized-exponent coordinates are checked;
   the latter four are zero.
2. All 44 raw seeds are evaluated through degree one.  Each is acted on by
   all four exact pure-Q1 words.  The resulting four lower character sectors
   retain the complete three-monomial grade lift; nontrivial auxiliary leakage
   is rejected (lines 378--494 and 1644--1667).
3. `close_lower_block` starts with all 44 projected seeds and queue-exhausts
   every retained pivot under `(x,x^-1,y,y^-1)`.  It records all 44 seed
   reductions and exactly four transitions per pivot, and enforces the finite
   receipt `attempts = 44 + 4 rank` (lines 934--1006).
4. `evaluate_old_lifts` replays each lower DAG node with its exact
   degree-one lift and applies precisely the same reductions and pivot
   normalization (lines 1009--1045).  A lift has all four source-character
   grade slices, so induced character transport is not lost.
5. For each lower character, the producer retains 44 seed defects and all
   four actor-transition defects for every old pivot.  If the four old ranks
   are `r_chi`, the immutable common origin roster therefore has exactly

   \[
   N=\sum_\chi(44+4r_\chi)
   \]

   entries.  Every origin writes one row, including a zero row, into each of
   the four packets (lines 1697--1757).  Selecting a packet is only the legal
   source-character Fourier projection; its row still has width 18,144 and
   keeps all three monomials coupled.  MEMBER ancestry later explicitly
   realizes that projection by the four pure-Q1 words at lines 1917--1925.
6. The old lower/lift blobs, lower DAG, every seed/transition record, common
   defect origin roster, four packets, and their digests are persisted.  The
   four block records add origin reductions, new-pivot DAGs, and four actor
   transitions for every new pivot.  Together these are sufficient to form
   the grade-one transition presentation without rediscovering an old word.

For a fresh block, `run_block_core` consumes all `N` packet rows, retains zero
origins in the roster rather than dropping their identity, exhausts the queue
under all four associated-grade actors, records every origin reduction and
every pivot transition, and requires

\[
 \text{attempts}=N+4\,\text{rank}.
\]

Thus a successfully completed fresh block is a complete invariant closure,
not a partial-rank NONMEMBER shortcut.  The resume-validation qualification is
separate and appears in Section 6 below.

## 4. Lower-first physical fibre and terminals

`phase_merge` names exactly `block-0` through `block-3`; a missing one fails.
For a fresh merge, `run_merge_core` first processes every old lifted row in
character/pivot order.  Its physical lower row is reduced against one joint
width-8,068 lower owner while identical operations are applied to the
width-24,192 grade row.  Every dependent lower row, including a zero grade
remainder, is recorded as an old connection and offered to the grade owner
(lines 1327--1385).  It then aggregates every basis row from each of the four
coupled defect blocks into the same grade owner (lines 1386--1405).  Only
after both families are exhausted is the actual canonical residual read and
reduced (lines 1406--1416).  This is exactly the v441 physical fibre; it does
not use an occurrence-graph split or close after aggregation.

For MEMBER, the stored reduction coefficients are expanded through one
reverse worklist.  The expansion includes physical lower connections,
coupled-block reductions, the outer packet projector, the inner lower
projector, old-pivot actor ancestry, and all F3 scaling (lines 1838--1987).
It builds one final literal map rather than one map per pivot.  The producer
then checks zero complete lower change, canonicalizes the accumulated literal
list, directly replays lower plus grade one against the target, and computes
and stores the degree-two residual from the same literal list (lines
2126--2192).  The raw checker replay independently makes the positive
terminal conclusive even if discovery ranks differ.

For NONMEMBER, `separating_dual` constructs a functional on the full joint
24,192 coordinates, checks a nonzero residual pairing, and the producer
checks it against every physical grade pivot.  Since the grade owner spans
all old connections and defect aggregates, this is the right dual.  The
checker independently rebinds the row families as described next.

A provisional real merge has only `MEMBER` or `NONMEMBER`; it is never copied
to the public certificate.  On an ordinary provisional resume the code does
call `finalize_real_terminal`, and fixture terminals are excluded from the
real checker.  The final seal/certificate crash window is nevertheless a
resume defect, recorded in Section 6.

## 5. Checker independence and exact terminal coverage

For MEMBER, the checker rebuilds PSL(2,8), the affine marking, six
substitutions, Fox rows, physical shifts, PB3 normalization, normalized
exponents, and target without importing the producer.  Its raw `column`
composition proves literal equality directly.  This is sufficient for the
positive conclusion and includes lower, PB3, exponent, and degree-one
coordinates.

For NONMEMBER, it independently:

- rebuilds the canonical 2,622-term residual by raw affine columns and checks
  every lower/PB3/exponent coordinate is zero;
- reconstructs every one of the four lower closures from all 44 projected
  seeds, including the deterministic pivot rows, old DAGs, all seed
  reductions, and all four transitions per old pivot;
- reevaluates every paired old lift, every seed defect, and every transition
  defect, comparing every generated packet row through mmap-backed packed
  storage;
- checks each new block basis is actor-stable and that each *listed* packet
  origin reduces to it, then checks the dual on every coupled basis aggregate;
- independently rebuilds the single lower-first old connection space and
  checks the dual on every zero-lower connection; and
- checks the actual residual pairing is nonzero.

The invariant-span method for a new block is mathematically adequate for a
NONMEMBER certificate: a stable subspace containing every packet origin
contains the entire legal closure, even if it is larger than the producer's
minimal closure.  Reproducing the producer's discovery pivot order is not
needed.  The implementation has, however, omitted one load-bearing
cardinality gate.

### Repair R1 — require coverage of every packet origin

At checker lines 965--969, the code iterates only over the supplied
`body["origin_reductions"]`.  It never requires that this list have
`body["origin_count"]` entries.  The numeric attempts identity at line 901
and the authenticated packet digest do not imply that an omitted packet row
belongs to the asserted invariant span.  A shortened list can therefore
leave a legal generator outside the independent annihilation proof while the
checker continues.

Before that loop, require at minimum:

```python
insist(body["origin_count"] == len(prepare["defect_origins"]),
       "block_origin_count")
insist(len(body.get("origin_reductions", [])) == body["origin_count"],
       "origin_reduction_count")
insist(len(body.get("actor_transitions", [])) == body["rank"]
       and all(len(x) == 4 for x in body["actor_transitions"]),
       "block_transition_count")
```

The last transition lengths are currently forced indirectly by indexing; the
explicit gate makes the roster fail closed before algebra starts.  With R1,
the check is not stored-rank-only or digest-only: origin containment, generator
stability, all physical row annihilations, and the nonzero pairing are all
independently established.

## 6. Resume, memory, and concrete slow paths

### What passes

All new blobs and JSON bodies are written and fsynced before an atomic
replacement.  A state body is content-addressed, and its HEAD is replaced
only after the body exists.  Reads check the state schema/body digest; fresh
block work authenticates its packet; fresh merge work authenticates the rows
it consumes.  No full 54,432-element group list or multiplication table is
built: only 504 PSL states and small left maps are cached.

Packed ownership is proportional to the advertised ranks and widths:

```text
old lower owner          rank * 1,514 bytes
one packet/block owner   rank * 4,536 bytes
physical lower owner     rank * 2,017 bytes
physical grade owner     rank * 6,048 bytes
old lift live matrix     rank * 72,576 bytes
paired physical grade    lower rank * 24,192 bytes
```

Packets are iterated as packed rows rather than decoded into a second dense
packet matrix.  DAG/event records contain indices and scalars, not duplicate
dense rows.  Literal flattening uses one selected-root worklist and one leaf
map.  Reducer lookup is by leading coordinate and does not sort or scan all
pivots for each reduction.  The four simultaneously live old-lift matrices
are large but are an explicitly accounted `sum(rank * 72,576)` owner, not an
unreported per-pivot duplicate; without an honest rank, this is not grounds
for a speculative redesign.

The only visible avoidable pivot-metadata cost is the pair of sorted Python
list insertions at producer lines 718--720.  Those lists are used only to
traverse pivots by lead in `separating_dual`; they could be sorted once, lazily,
at a NONMEMBER terminal.  This is `O(r^2)` pointer movement rather than one
`O(r log r)` sort, but it is dominated by the dense algebra and does not by
itself block the first run.  I do not require that optimization for this
verdict.

### Repair R2 — authenticate completed/resumed states fully

The current resume checks are materially weaker than the state contract:

- `phase_prepare` lines 2303--2313 checks phase/fixture and only the claimed
  input-manifest digest.  It does not compare the full manifest or dimensions
  and does not authenticate residual, old-basis/lift, or packet blobs.
- `phase_block` lines 2337--2345 checks only phase and character index for an
  existing block.  It does not check queue exhaustion, dimensions, packet
  binding, roster lengths, or its basis blob.
- block and merge jobs do not call `load_pinned_inputs` before constructing a
  new `Context`; consequently files changed after prepare can be read while
  the job still claims the old prepare manifest.
- on provisional merge resume, current block bodies are passed to the
  finalizer without requiring their four digests to equal the provisional
  merge's stored `block_sha256` list.
- the completed-terminal resume checks only certificate merge digest and
  terminal, rather than re-authenticating the full input/state/blob chain.

Add one strict streaming validator for each state kind and invoke it both on
fresh consumption and completed resume.  It must compare the current full
input receipt, exact fixed dimensions, body and HEAD parent, phase/character,
rank/attempt/queue cardinalities, blob `rows/width/encoding/bytes`, and a
streamed blob digest.  Before finalizing a provisional merge, also require

```python
merge["block_sha256"] == [digest for _, digest in blocks]
```

and require the prepare digest and the exact four blocks throughout.  This is
validation of existing state, not a new framework or a row-level database.

### Repair R3 — close the final-state/certificate crash window

`finalize_real_terminal` installs the final merge body and HEAD at line 2214,
then writes the public certificate at line 2260.  A crash in between leaves a
final `FIRST_RUNG_GRADE1_*` HEAD with no certificate.  On resume, lines
2384--2389 unconditionally read that absent certificate and fail; they cannot
finish the completed phase.

Factor certificate construction into an idempotent writer.  On a fully
authenticated final-state resume, recreate the certificate when absent and
require every duplicated certificate field to agree with the sealed state
before returning.  Equivalently, compute the final body digest in advance,
write body and certificate, and replace the final HEAD last.  Either repair
preserves the same finalizer and mathematical terminal.

### Repair R4 — put existing caps/progress on packet ingestion

The block cap is read before packet insertion, but the entire origin loop at
lines 1109--1125 performs no `enforce_resource` call and prints no progress.
If it is long, the advertised 21,600-second/8-GiB stop is reached only after
ingestion; if no origin is retained, it is never reached at all.  Add the same
256-attempt-or-30-second progress and resource check used by the actor queue
inside this loop and once after it.  Likewise, initialize the prepare caps
before the raw/canonical lower replays and call `enforce_resource` at their
existing 256-term progress points.  These are uses of already registered
caps, not new performance assumptions.

After R1--R4, this snapshot's algorithm is safe for the preregistered graph.
No production rank or runtime is known, and that honest unknown is not a
defect.  No further optimization or local real run is required by this audit.

## 7. Bounded execution record and release decision

Only the permitted serial commands were run.  Bytecode was redirected under
`%TEMP%\task558_pycache`; no real prepare, block, merge, calibration, mutation
campaign, or parallel Python was run.

```powershell
$task558Cache = Join-Path $env:TEMP 'task558_pycache'
$env:PYTHONPYCACHEPREFIX = $task558Cache
python -B -m py_compile search/d972_r07_a0_first_rung_grade1_v2.py search/check_d972_r07_a0_first_rung_grade1_v2.py
```

Exit 0, no stdout (`0.788 s` outer wall time).

```powershell
python -B -u search/d972_r07_a0_first_rung_grade1_v2.py --fixture
```

Exit 0 (`3.672 s` outer wall time):

```json
{"block_ranks":[1,1,1,1],"elapsed_seconds":0.7334490999928676,"fixture":"PASS","merge_sha256":"d909bee544d99f286f7b534646e3afea25e58960dc514b60a722b1426482ce19","nonmonotone_leads":[5,3],"packet_projector_ancestry":"PASS","physical_rank":4,"semantic_mutations_rejected":3,"terminal":"FIXTURE_MEMBER","v443_actor_accumulation":"PASS"}
```

```powershell
python -B -u search/check_d972_r07_a0_first_rung_grade1_v2.py --fixture
```

Exit 0 (`1.172 s` outer wall time):

```json
{"canonical_terms":2622,"fixture":"PASS","mutations_rejected":3,"pinned_inputs":18,"projectors":16,"raw_terms":3936,"v443_actor_accumulation":"PASS"}
```

The fixtures corroborate the reached small paths but do not exercise R1 or
the real resume crash windows.  The current frozen hashes must not be
dispatched.  Apply only R1--R4, freeze the repaired producer/checker receipts,
and then the preregistered first production graph may be dispatched; no real
result is being prejudged.

## 8. Claim boundary

This audit establishes only static/paper agreement of the grade-one engine,
subject to the exact production-release repairs above.  It computes no
first-grade rank, fibre membership, order-54,432 lift, full-Q0 result, A0
statement, common correction, compatible cofinal lift, fake witness, Ihara
conclusion, or Lean verification.

FIRST_GRADE_ENGINE_V2_PASS_AFTER_REPAIR

FIRST-GRADE MEMBERSHIP: NOT COMPUTED

ORDER-54,432 / FULL-Q0 / A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED

verified=false

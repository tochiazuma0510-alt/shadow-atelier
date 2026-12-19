# Sol Task758 — hostile audit of canonical P1-DAG degree-two lift v3

## Ruling

V3 closes the four concrete Task752 implementation defects on its production
path.  In particular, I found no remaining recurrence, packet-projection,
instruction-stream, or second-parent-decode defect in the exact v3 bytes.

V3 is nevertheless **not safe to dispatch unchanged**.  There is exactly one
open release blocker: the only forthcoming accepted independent result is a
checker-v5 result, while v3 authenticates checker-v4, requires a launch object
whose executable map literally contains `checker_v4`, and has no input or gate
for the checker-only-v3 workflow receipt.  The result JSON happens to retain
the old schema and marker, but that establishes byte-shape compatibility, not
the executable which produced it.  An honest checker-v5 launch is rejected;
lying that checker-v5 output came from checker-v4 would be unacceptable.

I read all Task758 sections and every listed source completely.  I did not run
the real parents, build the 292 MB cache, invoke GHA, use git, or re-audit
unrelated row-36 arithmetic.

## 1. Exact byte boundaries

`LF` below is the count of byte `0a`, not an editor line count.  Every listed
file has zero CR bytes.  Every file has a final LF except the words JSON, as
shown.

| file | bytes | LF | final LF | SHA256 |
|---|---:|---:|---|---|
| `sol/sol_task_758_audit_r07_canonical_p1_degree2_lift_v3.txt` | 4,258 | 100 | yes | `dab0d5b356d4b45ec1baaa88d99d24cc9c9e2873b43ea2db648b760470b33f99` |
| `search/d972_r07_canonical_p1_dag_degree2_lift_v2.py` | 74,018 | 1,643 | yes | `de6efb8a513b2966e344d891ecb1f65dc47e259adbcce3194b3861838f24ab53` |
| `search/d972_r07_canonical_p1_dag_degree2_lift_v3.py` | 89,095 | 1,932 | yes | `fc1b7f58478365546fbc80f11b05add6f0478c662d32c9c09f49593343ea3ef0` |
| `sol/luna_task_755_r07_canonical_p1_degree2_lift_v3.md` | 4,184 | 86 | yes | `4df423243875774a06ced2d2bb4c928f787c0ccd33f7a1b7072e417f5b0b0281` |
| `sol/luna_reply_755_r07_canonical_p1_degree2_lift_v3.md` | 3,696 | 70 | yes | `676dce8ce7844562dab2a7ce3dc2f7c220fdcd584269fcf3579d769b78cd929b` |
| `sol/sol_reply_752_audit_r07_canonical_p1_degree2_lift_v2.md` | 24,051 | 471 | yes | `224364c568ac56a0f150e2f1fdb51960047d1137969ab46b73ff117d5d763b02` |
| `sol/proof_r07_canonical_p1_dag_degree2_lift_v483.md` | 8,383 | 226 | yes | `60b745781b5a10ada68445b852ca8c79958a8ac2ae2fb7a5b922275afbcc7393` |
| `sol/proof_r07_canonical_p1_dag_degree2_lift_text_repair_v486.md` | 3,465 | 88 | yes | `fcb34e306e2d568f55985b56fb049cd56d269e93a906b2b5362bdcc6658ddcb7` |
| `sol/proof_r07_canonical_lift_finite_release_normal_form_v491.md` | 4,174 | 94 | yes | `56b9851b3ff67138419793514494d3737017dd1680cdccb1e15d92eb85090181` |
| `sol/proof_r07_canonical_lift_checker_v4_input_amendment_v494.md` | 1,188 | 31 | yes | `6cfc1e67667b769345f5a62c22760c8d3020d2629e93f2ab7c2853e11ff10042` |
| `sol/proof_r07_canonical_connection_checker_v4_input_amendment_v496.md` | 2,917 | 84 | yes | `293ab0ba02e6da084801eff0db5e35c3057f12dfbfdd3caec4982f05e36eaddf` |
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v5.py` | 41,619 | 382 | yes | `dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf` |
| `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v4.py` | 132,129 | 2,719 | yes | `cc9a27e8ab447ecd6e4fbebbd1240195e442d6c5eb14241a5f9d7c669154ee19` |
| `search/d972_r07_a0_first_rung_grade1_v4.py` | 144,552 | 3,326 | yes | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |
| `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` | 145,917 | 3,499 | yes | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` |
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | 47,995 | 545 | yes | `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73` |
| `search/d972_r07_a0_c2fourier_joint_floor_v1.py` | 26,235 | 508 | yes | `6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba` |
| `scratchpad/a0_paper_words_v1.json` | 115,928 | 0 | no | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |

For the v5 handoff I also read the complete checker-v4-to-v5 diff and the
receipt-producing workflow:

| file | bytes | LF | final LF | SHA256 |
|---|---:|---:|---|---|
| `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v5.py` | 133,318 | 2,740 | yes | `bc60882b3ee22aa449c51cc280491b3d66df384a814a7033e418454f66900f97` |
| `.github/workflows/d972-r07-p1-semantic-checker-only-v3.yml` | 21,200 | 340 | yes | `6fccb22c865345ad5cb435bc5e80b140e75159cbfd5a39c466cf18dbaa5978c1` |
| `sol/proof_r07_p1_checker_body_schema_repair_v497.md` | 1,779 | 58 | yes | `dde289b6ea044d3394c69b0e6bb134b56baca5a7c3b046b9b899736dcb3314e1` |

The complete AST delta adds only `digest_string` and `finite_telemetry` as new
top-level functions and changes the expected checker, seed, cache,
instruction, fixture, and build scopes.  The load-bearing changes are the
ones traced below; I found no hidden replacement of the v483 recurrence.

## 2. Task752 blocker closure

### 2.1 Checker result shape — locally closed

`authenticate_inputs -> validate_checker_result -> validate_checker_phase`
now enforces exact outer, nested-prepare, and nested-block key sets.  It checks:

- the fixed source ancestry, outer totals, four block indices, ranks
  `(1509,1512,1512,1512)`, attempts `8232+4*rank`, and exact nested counts;
- the four indexed equality records, their typed digests and self-hash, and the
  exact projector values `1`, `44`, and `[1,0,0,0]`;
- exact prepare/block checker-digest key sets, 64-character lower-case hex
  values, body/basis/DAG linkages, and exact equality-digest linkage;
- equality of outer prepare/block digest objects with the five nested digest
  objects;
- both copies of the six receipt hashes with the hashes of the six canonical
  input bytes;
- recomputation of `semantic_family_sha256` from nested counts, equality
  receipts, block counts, and projector data; and
- exact false flags plus typed, finite, nonnegative telemetry.

Bounded mutations of empty outer/result objects, a missing nested digest,
rank, attempts, counts, equality index, projector count, an unlinked outer
digest, a producer-receipt hash, and the semantic-family digest all reached the
production validator and were rejected.  Thus the malformed-object witnesses
from Task752 are closed.  This is a lift-consumer gate; it is not a re-audit of
checker arithmetic.

There is an important boundary.  Mutating an opaque checker-computed digest and
all of its self-consistent copies is still accepted.  Exact bounded witnesses
were:

```text
prepare.input_manifest_sha256 := "f"*64                         ACCEPT
equality record + equality links + semantic-family recomputation ACCEPT
packet-component digest + matching outer prepare digest          ACCEPT
block DAG digest + matching nested/outer block digests            ACCEPT
```

No local JSON type gate can establish that such opaque values were computed by
the independent executable.  These acceptances are not four new arithmetic
bugs; they make the single checker-v5 execution-provenance blocker in section
4 load-bearing.  An authenticated actual-result/workflow-receipt pair must fix
the raw result SHA, rather than asking this producer to rerun the checker.

### 2.2 Old seed character — closed

The production seed branch now sets

```python
character = origin["lower_character"]
projected_seed(..., CHARACTERS[character])
```

and takes reductions from that same old block.  The new target character first
appears later in `compile_packet_v486`.  The obsolete `projected_label`
parameter is gone.  In the bounded `mu != lambda` witness, old character 0,
target character 2, and a nonempty old reduction produced target P1
`[1,1,1,1]`; the old literal digest was
`b876e00d1411662f6d609d14e8f384bcd414eebd5f7a28ed474f1ca8fc63721c`.
Emulating v2's target-character seed projection was rejected at
`packet_exact_bytes`.

### 2.3 Receipt-only parent work — closed

Each numerical reduction parent is decoded exactly once, where subtraction
needs it.  `make_instruction -> reduction_digests` now performs only an O(1)
`cache.row_sha` lookup per edge; it does not call `full_from`, unpack, repack,
or rehash the parent.  Transition and DAG-actor parents are likewise loaded
once for their required action.  Their ancestry hash is taken from that
already-resident parent; there is no second parent decode.  The packet old
defect is also hashed while already resident.  The cached reduction-row hash
is the packed 36,288-byte D2-row hash; the row index plus the immutable P1
inputs fixes the corresponding complete row.

V3 still packs an already-resident actor parent to record its complete
component digest.  That is one linear ancestry hash, not the Task752 second
decode/pack/hash pipeline and not a per-reduction duplicate.

### 2.4 Instruction stream and ancestry — closed

There is one ordered `reductions` field; `ordered_reductions` is gone.  The
terminal reader iterates one line at a time and checks canonical LF JSON,
nodes `0..8058`, exact offsets and lengths, the output-row hash, predecessor,
the per-line ancestry recurrence, final head, exact row count, EOF/final LF,
and the streaming digest against the live sink digest.  It never reads the
whole instruction file.

The production validator rejected bounded mutations of row position, output
row hash, node sequence, predecessor, ancestry, final head, stream digest,
row count, and final LF.  A two-row positive stream was accepted.  The old
defect literal and packet-projection literal are now preserved separately as
`old_defect_literal_input_sha256` and `literal_input_sha256`.

## 3. Exact recurrence and packet equality

The authenticated order is still

```text
old: 505,503,503,503
new: 1509,1512,1512,1512
global offsets: 0,505,1008,1511,2014,3523,5035,6547,8059
actors: 1,-1,2,-2
```

All four production origin routes are live and separately typed: old
`projected_seed`, old `actor`, new `defect`, and new `actor`.  A new defect is
further resolved to an old `seed` or old `transition`.  Every DAG actor parent
and reduction index is strictly earlier in its local block; packet defects use
only the already completed old region.  Old transition expressions select
`ACTORS.index(origin["letter"])` and apply that same letter to the complete
parent.

The action is the full precision-two action, so the P1-to-P2 triangular term is
present; it is not an associated-degree-two-only action.  A bounded sparse-row
probe through the imported production P2 action gave four distinct outputs
for `1,-1,2,-2` (`distinct=4`, respective nonzero counts `3,3,7,7`).

`recurse_node` computes, in the stored reduction order,

```text
work := raw - sum(q_j * prior_j)
work := scale * work
```

Thus the common scale multiplies both raw and reductions, exactly
`scale_i*(raw-sum q_j b_j)` in v483 (1.1)/(3.1).  A literal
scale-before-subtraction implementation would be wrong and is not what v3
does.  The nonempty-reduction/scale-2 probe distinguishes the two orders and
accepted only the v483 value.

After every recurrence, the entire flattened P0/P1/aux truncation is compared
byte-for-byte with the authenticated lazy P1 row.  For packet origins,
`compile_old_defect` first requires old-defect P0 and aux to vanish and P1 to
be nonzero.  `compile_packet_v486` then applies the complete filtered
projector, requires projected P0/aux to vanish, rejects all three off-character
P1 slices, and compares the selected packed P1 bytes exactly with the packet
row.  The action/projector retains all six degree-two monomials.  Consequently
a successful build has precisely the conditional v483+v486 canonical
degree-two lift meaning, and no stronger meaning.

## 4. Sole open blocker: checker-v5 executable provenance

Checker-v5 has SHA256
`bc60882b3ee22aa449c51cc280491b3d66df384a814a7033e418454f66900f97`.
The complete v4-to-v5 diff changes the production body schema constant from
`d972.r07.a0.first-rung-grade1.v3` to
`d972.r07.a0.first-rung-grade1.v3.state`; the result schema, terminal, marker,
arithmetic, and six-receipt structure are unchanged.  This is why a v5 result
can pass v3's v4-shaped JSON validator.  It does not make v4 and v5 executable
provenance interchangeable.

The exact v3 boundary instead does all of the following:

- loads `check_d972_r07_grade2_p1_componentwise_semantics_v4.py` under a v4
  module name and pins SHA `cc9a27...e19`;
- records `checker_v4` in `SEMANTIC_FILES` and both launch/final executable
  maps;
- requires launch schema
  `d972.r07.canonical-p1-dag-degree2-lift.launch.v2`; and
- exposes no checker workflow-receipt CLI argument or validator.

A launch declaring the honest map `{...,"checker_v5":"bc6088...0f97"}` was
rejected with `launch_executable_hashes`.  Conversely, substituting a v5 result
while retaining the required `checker_v4` declaration would misstate its
producer.  The forthcoming workflow receipt has schema
`d972.r07.p1.componentwise.checker-only.v3.workflow-receipt` and binds the
checker-v5 SHA, independent-result SHA, six receipt hashes, checker run
id/attempt/commit, producer run/jobs/artifact, telemetry, and false claims;
v3 neither consumes nor records it.

The smallest safe repair is a **versioned lift-v4**, after the actual v5
success artifact is fixed:

1. pin/load checker-v5 and replace every semantic/executable key and final
   recheck which currently says `checker_v4`;
2. add one canonical checker-workflow-receipt input, validate its exact
   checker-only-v3 schema/key/types, and link its `checker_sha256` to the v5
   pin, `independent_result_sha256` to the exact checker-result bytes, and its
   producer receipt map/SHA to the same six input bytes; also require its false
   flags, independent marker, typed telemetry, and the actual accepted
   run/attempt/commit plus producer job/artifact metadata;
3. bind that receipt's raw SHA and authenticated checker-success artifact
   identity in a newly versioned launch schema, registry, and final manifest.
   At the same small boundary, compare the nested input-manifest digest with
   the already computed `expected_manifest`, so even the simple hostile
   manifest mutation above fails locally.

No checker arithmetic, P1 producer replay, DAG recurrence, or new framework is
part of this amendment.

## 5. Resource and avoidable-work audit

The persistent degree-two cache is exactly

```text
8059 * 36288 = 292444992 disk bytes.
```

It is an ordinary append/read file, not a 292 MB resident matrix.  The mapped
P1 byte ranges are 3,049,196 old-lower bytes, 36,542,016 old-lifted bytes, and
27,420,120 new-basis bytes, totaling 67,011,332.  Only one 37,340,352-byte
packet map is open at a time.  Even if every mapped page were resident
simultaneously, those mappings contribute at most 104,351,684 bytes.

One complete unpacked row is 241,928 bytes
(`24,192 + 72,576 + 145,152 + 8`).  The inspected action/projector and
recurrence retain only a handful of such rows and bounded scratch arrays; a
conservative allowance below 16 MiB covers this numerical row working set.
The 8,059 SHA payloads are 257,888 bytes; as the implemented Python hex-string
list they occupied about 910,723 bytes in the bounded runtime.  Instruction
verification retains one line, not the variable-size file.

Accordingly the honest decomposition is

```text
peak RSS <= interpreter/import/context baseline
          + five authenticated JSON bodies and parsed-object expansion
          + at most 104,351,684 mapped input/packet bytes
          + <~16 MiB row/action/projector scratch
          + <1 MiB row-hash state
          + one instruction line and ordinary I/O buffers.
```

The first two terms cannot be numerically measured without the prohibited real
parents.  V3 unnecessarily keeps `prepare_raw` and four `block_raws` in the
returned boundary after their registry entries are formed; dropping those
references would save raw-byte copies, but the fixed bodies are permitted by
v491 and there is no evidence that this is a release blocker.

There is no retained global numerical matrix, 44-seed array, 176-projector
array, relation forest, duplicate reduction list, whole-instruction read, or
second reduction-parent decode.  Recurrence work is linear in the actual
authenticated edges.  Even the combinatorial maximum for prior-only DAG
reduction lists in these eight local blocks is 5,070,753 edges, each traversed
once numerically and once by a cheap cached-hash/serialization lookup; there is
no accidental all-rows-squared pass beyond the DAG data itself.

Both streams are flushed and `fsync`ed every 128 rows and at terminal.  On any
exception the temporary tree is deleted, so these checkpoints are durable
telemetry but are not resumable.  V491 requires safe deletion/non-promotion,
not resume.  This is therefore explicitly **non-blocking** for v3; no hidden
resume requirement was inferred.

## 6. Bounded execution and fixture limitations

An in-memory compile and

```text
python -B search/d972_r07_canonical_p1_dag_degree2_lift_v3.py --selftest
```

both exited 0 with bytecode writing disabled.  The selftest terminal was:

```json
{"actual_replay":"DEFERRED_TO_GHA","all_four_actor_slots":true,"fixture_accept":4,"forbidden_calls":[],"full_projector_nonzero_p1":true,"rejections":25,"scale_two":true,"selftest":"PASS","semantic_checker_launch_validation":true,"verified":false}
```

Small external probes, also without parents, supplied the stronger cases
reported above: `mu != lambda`, a real nonempty prior reduction under scale 2,
the four imported P2 letter actions, coordinated checker-result mutations, and
two-row instruction position/hash/head/digest/LF mutations.

The bundled fixture still has limited evidentiary cases:

- `_fixture_join` is synthetic, although the production path really calls
  `sem.join` and byte-compares its result;
- its tiny actor distinguishes the two signs but not all four production
  outputs, which the imported-P2 probe supplied;
- it does not itself mutate row position/hash, final head, or stream digest,
  which the external production-validator probes supplied; and
- it has no explicit decode-counter trap, although the production call graph
  is direct: `make_instruction -> reduction_digests -> cache.row_sha`.

These are fixture-coverage weaknesses, not alternative production defects.

## 7. Claim boundary and finite blocker list

The complete open release-blocker list is exactly:

1. **B1 — checker-v5 actual executable/workflow provenance is not consumable
   by v3.**  Apply the finite lift-v4 amendment in section 4 after checker-v5's
   actual success receipt is fixed.

There are no additional open recurrence or resource blockers from this audit.
Nothing here is an actual 8,059-row replay or an independent lift replay, and
no connection EOF, grade-two MEMBER/NONMEMBER result, A0, COMMON, compatible
cofinal lift, fake witness, or Ihara witness follows.

```text
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CHECKER_V5_ACTUAL_RECEIPT=NOT_CONSUMED
CONNECTION_EOF=NOT_RUN
CROSS_CHECKED=no
verified=false
```

VERDICT=FAIL_WITH_FINITE_BLOCKERS
SAFE_TO_BUILD_GHA_WORKFLOW=no

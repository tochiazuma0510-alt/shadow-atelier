# Sol 849 -- hostile re-audit of A4 reached production paths v8

## Disposition

`VERDICT=FAIL`

`SAFE_TO_DISPATCH_GHA=no`

`TASK843_BLOCKERS_CLOSED=0/5`

`RETAINED_GATES=2/2`

`A4_ADVANCES=no`

`A4=1/3 THROUGH ROW26`

The v8 fixtures report PASS, but they do not reach the claimed production
repairs.  The bridge is replayed only from an ordinary stream embedded in the
relation; the terminal fixture uses schemas incompatible with actual v31
terminals; the producer fixture replaces the inherited outer result with a tiny
stub; the RESOURCE fixture calls an uninstalled private helper on a toy border;
and the positive fixture runs the same toy dictionary computation twice.  In
addition, v43 replaces the real positive result and comparator with those toy
functions, so the COMPLETE production route is not merely uncovered but broken.

I audited exactly the five Task843 failures and the two retained gates.  I did
not add unrelated hardening requirements.

## Five Task843 blockers

| blocker | ruling | exact production-path reason |
|---|---|---|
| Independently replayed RESOURCE bridge | **FAIL** | v33 `_ordinary_bridge` (73--81) obtains all bridge bodies from `ordinary_state.bridge_streams`, or falls back to terminal record/event pairs and no duals.  `_complete_relation_v33` (84--97) computes the sole bridge count/head triplet from that ordinary material and embeds the same material in the relation.  It never receives or replays physical record/event/dual items.  v43 `_validate_exact_relation` (58--71) then recomputes the bridge from `relation["bridge_streams"]` itself; the physical side contributes only its native digest strings.  The fixture's alleged changed physical item is instead a mutation of the relation's embedded ordinary `bridge_streams` at 172, without resealing, so rejection at the relation seal proves no cross-source equality. |
| Exact production terminal bodies and mutations | **FAIL** | `_validate_terminal_v43` is installed into the real v41 transition, but its schemas do not describe production terminals.  The real MEMBER ordinary binding is the compact v6 record `{schema,query_id,rank,row_digest,terminal}` (v6:1519--1537), while the physical `terminal_body` is the full result containing `coefficients`, `boundary_Q`, and `K_coefficients` and no `terminal` (v6:1565--1568; v31:826--838).  v43:74--91 requires both objects to have the same seven-key set and be equal, so it rejects every such real MEMBER.  The mismatch is larger for ZERO: production uses `remainder`, `normalization_scale`, `Q`, `c`, `B_coefficients`, candidate and correlation fields (v6:1597--1606), not the invented eight-key fixture record at v43:179--181.  The mutation loop therefore tests hand-built equal record/body objects, not either production terminal kind. |
| Exactly one measured O(B) metadata traversal | **FAIL** | v33 installs only its `_stream_summary_v33`; it does not suppress the inherited `pure_boundary_roster`.  The real chain `_actual_result_v33 -> _actual_result_v31 -> v28 -> generated build_kernel` first constructs the full roster at v6:2440/2450--2464, including dense row material, and then v33:100--118 loops over all B labels again to build `B_rows`.  Its counter sees only the second loop, after which v33:129--131 writes `B_metadata_passes=1` and owner counts post hoc.  Worse, the fixture temporarily replaces `_V31._actual_result_v31` with `tiny_actual` (144--153), so its `actual_result=1` never measures the production outer result. |
| K-free reached production RESOURCE validation | **FAIL** | `_resource_validate_reached` (v43:107--116) is never installed.  v43 `_install` changes only v41's relation and terminal validators plus the owner's positive/comparator callables (216--220).  The actual route remains `_validate_resource_v41 -> _validate_physical_v41 -> _advance_terminal_v41`; a completed ZERO still calls the real `_BorderReplay.add_terminal` (v41:556--584), which builds the small K border.  The fixture instead calls the private helper directly on `_VirtualBorder`, increments rank with `virtual_k_rise`, and never calls that toy object's `add_terminal`; hence `resource_K_construction=0` is tautological and says nothing about the real construction boundary. |
| Reached independent nonempty-K positive/full comparison | **FAIL** | v43 installs `_positive_result_v43` over v41's production implementation.  The replacement indexes `authority["boundary"]` and `authority["candidates"]` (129--144), whereas the actual checker main passes an `Authority` object; thus a COMPLETE run reaches an incompatible callable.  It also omits physical validation, the 6,441-row authority rebuild, K-parent recurrence, and all full closure fields enforced by v41:1299--1404.  Its comparator checks only equality of a four-field toy kernel and one digest (147--153).  The fixture calls this same function twice on the same plain dictionary (199--203), so there is no independent derivation; `raw_stored_scale_2_1_preserved=True` at 211 is literal. |

The old live scale-two/stored-scale-one insertion remains in the byte-pinned
v31/v41 owners, but neither v8 fixture reaches it: v33 manually assigns
`_b_scales={"B:0":2,...}` to a toy Basis, and v43 uses a literal control.  That
retained subfact cannot close the incompatible terminal gate.

## Two retained gates

| retained gate | ruling | basis |
|---|---|---|
| Authenticated row-27 origin and arbitrary row-28 continuation | **PASS (retained)** | v33 pins the previously audited v31 owner exactly, v43 pins v41 exactly, and neither wrapper replaces the origin authentication, base/local replay, ordinary reader, or row-advance functions.  The previously reached authenticated row-27 origin and arbitrary `next_row=28` path is unchanged. |
| Genuine sequential EOF | **PASS (retained)** | Neither wrapper replaces v31's `commit -> publish_obsolete -> _compare_head_v31 -> restore_files` path or v41's EOF binding logic.  The prior genuine temp-file publish/reload evidence therefore remains valid for this unchanged subgate. |

These are retained component rulings only.  The v43 terminal replacement makes
the new top-level production route fail before a real MEMBER/ZERO transition can
be accepted, so the retained gates do not rescue v8.

## Bounded checks and driver

All three sources are ASCII, BOM/CR/NUL-free, final-LF terminated, and match the
Luna845 receipts:

| artifact | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v33.py` | 8635 | 192 | `86167536d6e0e57cdffc01152e26969add36d08c2d6f875eba2b9142f62e85f8` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v43.py` | 12208 | 235 | `98b1e9d33070ba6dc55ed1b2a9c772737d01aa70967a2cba8cef5583bd790904` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v55.g` | 5733 | 32 | `50b5e30bb8fa6550d3dfb50655d6333f5026378644b46ba9ba71cfc5a2b917e8` |

| bounded command | result |
|---|---|
| external-pycache `python -m py_compile` on v33/v43 | exit 0 |
| `python -B search/d972_r07_word_independent_successor_kernel_v33.py --fixture` | exit 0; reported PASS and counters `relation_emitter=1`, `B_metadata_traversals=1`, `actual_result=1`; the stub described above produced them |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v43.py --fixture` | exit 0; reported PASS and counters `bridge_validator=2`, `terminal_validator=13`, `resource_validation=1`, `resource_K_construction=0`, `candidate_reductions=2`, `positive_result=2`, `compare_kernel=1`; these are toy-path counters described above |
| external-temp `gap.ps1` generation of v55 | exit 0 |
| generated `bash -n` | exit 0 |

The generated shell is 6321 bytes, 37 LF, zero CR/NUL/high bytes, final-LF
terminated, and has SHA-256
`92c93665737ae055790359dddfb7d8e0e6d8a2811dde340c77bc7112133dc32a`.
It references v33 and v43, contains no v32/v42 reference, and was not launched.
v55 pins the three new source receipts and the listed v31/v41 owners.  The
avoidable repeated B scan/copy is the unsuppressed generated
`pure_boundary_roster` followed by `_stream_summary_v33`; I make no unrelated
optimization ruling.

## Smallest remaining repair

The first and smallest blocker is to give the actual physical replay an
incremental bridge serializer and pass its independently obtained
record/event/dual count-head triplet to the relation validator.  The validator
must compare it against an independently serialized complete ordinary stream;
replaying a stream copied out of the relation cannot establish that equality.
The other four narrowly commissioned repairs above also remain required before
GHA dispatch.

I did not open the 841,367,330-byte archive, run production or GHA, edit source,
use git/es7ops, commit/push, or produce an archive.  A4 remains `1/3 THROUGH
ROW26`; compatible-lift, fake, Ihara, downstream, and verified claims remain
false.  `verified=false`.

FAIL / SAFE_TO_DISPATCH_GHA=no / smallest blocker=no independently replayed physical bridge count/head; v43 rehashes only the relation-embedded ordinary stream

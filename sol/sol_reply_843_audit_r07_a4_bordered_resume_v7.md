# Sol 843 -- adversarial re-audit of A4 bordered-resume v7

## Disposition

`VERDICT=FAIL`

`SAFE_TO_DISPATCH_GHA=no`

`TASK830_BLOCKERS_CLOSED=0/5`

`RETAINED_GATES=2/2`

`A4_ADVANCES=no`

`A4=1/3 THROUGH ROW26`

The v7 fixtures pass only because the new controls and counters for the five
repairs are assigned as literals after the v31/v41 fixtures return.  The
production functions claimed by those receipts are not reached.  Static call
path inspection also finds that the producer never installs its proposed bridge,
the production checker bridge cannot consume the actual receipt schemas, the
resource-only K-terminal rank transport is ineffective, and the result wrapper
still makes two O(B) metadata traversals.

I audited only the five Task830 blockers and the two expressly retained gates.
I did not treat unrelated hardening as an additional gate.

## Five Task830 blockers

| blocker | ruling | exact reached/static reason |
|---|---|---|
| Same ordinary/physical prefix RESOURCE bridge | **FAIL** | v32 defines `_bridge_triplet` at lines 83--96 but never calls it and never replaces v31 `_complete_relation`; production therefore still emits the v51 `exact_no_progress` self-seal.  v42 `_expected_relation` constructs a `physical` object with no `bridge_streams` (lines 106--114), so actual receipts always take lines 91--103.  That fallback equates the ordinary canonical-list digest triplet with the physical rolling digest triplet, although Task830 established that these are different conventions, and it merely copies the ordinary `*_chain` values as bridge heads without an independently replayed physical bridge.  The fixture tests only two hand-built one-item `bridge_streams` lists and deliberately restores the old v41 relation around the inherited fixture (v42:245--249).  It never reaches the production relation. |
| Complete terminal bodies and requested mutations | **FAIL** | v42:139--151 does add full equality of `terminal_body` to the ordinary record, but it defines no exact allowed key set for either terminal kind.  More decisively, the fixture never applies `_validate_terminal_v42` to mutations of `coefficients`, `boundary_Q`, `K_coefficients`, or an extra/missing key.  The inherited v41 test uses a minimal MEMBER body and mutates only `event_digest`; v42 then assigns `complete_terminal_keyset_binding=True` literally at line 267.  The commissioned mutation coverage is absent.  The inherited live B normalization path still genuinely reaches raw scale 2 / stored scale 1. |
| One O(B) metadata traversal and measured actual-result route | **FAIL** | `_lazy_boundary_roster` first materializes and hashes the full `_b_order` label list (v32:99--103); inherited v31 `_stream_summary_v31` then traverses every B label/packed row and hashes the row metadata.  Thus the result route has two O(B) metadata traversals, even though it suppresses the old dense pure-roster body and retains no combined dense map.  The v32 fixture calls only `_V31._fixture`, never `_actual_result_v32`, then assigns `actual_result_route_exercised`, `single_B_metadata_pass`, the pass counter, and owner counts at lines 122--131. |
| K-free RESOURCE replay | **FAIL** | The proposed handler does omit `border.add_terminal`, but the commissioned route is not executable for a completed K-rise immediately before the open query.  `_resource_advance_terminal` stores the virtual increment on the state dictionary at v42:186, while patched `_BorderReplay.rank` reads an attribute of the border object at v42:194--195.  The increment is therefore invisible and inherited `complete_head_binding` rejects the K-raised head rank.  The fixture never calls `_validate_resource_v42`: its output still has `physical_validation=0`, `base_archive=0`, and `local_shards=0`; v42:265--274 simply writes `resource_validation=1`, `resource_K_construction=0`, and the two controls into the returned JSON.  No reached/static construction counter is implemented. |
| Independent nonempty-K positive recurrence/full comparison | **FAIL** | v42:233--239 are bare delegates to v41 and v42 adds no authority-shaped positive fixture.  The inherited v41 fixture still reaches only `_compare_k_item->_validate_independent_k` and `_compare_full_invariant` on fabricated objects.  v42:265--274 then assigns `independent_positive_reached=True` and changes `candidate_reductions`, `independent_positive`, and `positive_compare` to 1.  The same output says `physical_validation=0`, `local_shards=0`, and `positive_authority_opened=false`, proving that `_positive_result_v42` and `_compare_kernel_v42` were not reached. |

The smallest repair boundary remains exactly the five commissioned items:

1. install producer and checker streaming bridge states on the real ordinary and
   physical replay paths, emit the new relation from the producer, and compare the
   independently replayed count/head triplets while separately retaining native
   digest bindings;
2. exercise exact per-kind terminal key sets and resealed mutations of all four
   named fields/classes through the production terminal validator;
3. eliminate the preliminary full-label traversal and measure the real
   `_actual_result_v32` route rather than annotating its result;
4. carry the virtual K-rank on the object actually queried by physical replay and
   reach a completed K-rise RESOURCE fixture with an instrumentation-backed zero
   K-construction count; and
5. build tiny authority-shaped data that actually reaches candidate reduction,
   `_positive_result_v42`, and `_compare_kernel_v42` with a nonempty independently
   derived K roster and scale two.

## Two retained gates

| retained gate | ruling | receipt |
|---|---|---|
| Authenticated row-27 origin and arbitrary row-28 continuation | **PASS** | The unchanged v31 producer fixture reaches authenticated origin/base/local replay with two consecutive accepted ordinals.  The unchanged v41 ordinary reader consumes the three row-25/26/27 segment buffers once, freezes the row-27 origin, and ends at arbitrary `next_row=28`. |
| Genuine sequential EOF | **PASS** | The unchanged v31 reached path remains `commit -> publish_obsolete -> _compare_head_v31 -> restore_files`; the external temporary HEAD is reloaded with outer and completion-state `obsolete=true` and `open_query=None`. |

These retained subgates do not make the v7 top-level RESOURCE or POSITIVE path
acceptable; both are blocked earlier by the five failures above.

## Bounded receipts

All three new sources are ASCII, BOM-free, CR/NUL-free, final-LF terminated, and
match Luna836's source receipts:

| artifact | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v32.py` | 6233 | 164 | `def9e5fa33b7286903ba3be9ddb8c2b71ccd30c1d13fe7b9eace3ff067df402c` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v42.py` | 16711 | 311 | `9011b526034a0dd9a870a7449760b50b6c89c8530a88b931bdd4e13a9420ec46` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v54.g` | 5795 | 31 | `2ea3fe61238779dfc48e878c13a1866e9e4506b0da1855c3dbbbb6aba0255a1a` |

| bounded command | result |
|---|---|
| external-pycache `python -B -m py_compile` on v32/v42 | exit 0, 0.203 s |
| `python -B search/d972_r07_word_independent_successor_kernel_v32.py --fixture` | exit 0, 0.492 s, reported PASS |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v42.py --fixture` | exit 0, 0.310 s, reported PASS, but the decisive real counters remain `physical_validation=0`, `base_archive=0`, `local_shards=0` |
| external-temp `gap.ps1` generation of v54 | exit 0, 3.4 s |
| generated `bash -n` | exit 0 |

The externally generated shell is 6321 bytes, has 37 LF and zero CR/NUL, and
SHA-256 `8b2667d3a16e0e9a8affa28074c334dac0e492293ab89b706874fef1968f389c`.
It was not launched.

I did not open the 841367330-byte production archive, run production or GHA,
edit any source, use git/es7ops, commit, push, or produce an archive.  A4 remains
`1/3 THROUGH ROW26`; no compatible lift, fake, Ihara, or verified claim follows.
`verified=false`.

FAIL / SAFE_TO_DISPATCH_GHA=no / blockers=producer bridge not installed; terminal mutation fixture fabricated; actual B pass unmeasured and still doubled; K-free RESOURCE route unreached and rank-broken; nonempty-K positive route fabricated

# Sol 859 -- hostile audit of A4 v9 direct production repair

## Disposition

Production acceptance is denied.  The bounded fixtures print `PASS`, but four
of the five Task849 repair gates are still not established on the callables
used by `main`.  The single-B traversal and the two retained component gates
remain acceptable.

The failures are load-bearing rather than cosmetic: the producer and checker
use different bridge recurrences; the checker cannot initialize its physical
bridge from the ordinary seed; no per-kind bridge equality is required; the
terminal body's alleged independent authority is copied from the producer
reference; the real ZERO dialect is rejected; the RESOURCE fixture stubs the
physical validator whose behavior it claims; and the positive fixture takes a
fixture-only branch and then copies the checker kernel into the producer.

## Seven gates

| gate | ruling | production-path evidence |
|---|---|---|
| Independent ordinary/physical bridge streams | **FAIL** | The producer recurrence is `SHA256(previous_bytes || canon(body))` (v34:121--125), whereas the checker recurrence is `sha256((previous_hex || digest(body)).ascii)` (v44:116--121).  A one-item bounded probe produced different heads.  More basically, v34 seeds and suffix-synchronizes the alleged physical owner directly from the ordinary `oracle.records/event_chain/dual_chain` (997--1015), so it is not a physical-replay derivation.  On the checker, `_base_archive_v41` constructs `physical_replay` from `ordinary["origin_bridge"]` (v44:569), but `_BridgeOwner._load` requires that seed already have owner `physical_replay` (133--146); the real ordinary seed has owner `ordinary_authority`, and the bounded probe raises `v44:bridge_summary_seal`.  Finally `_validate_exact_relation_v44` validates and embeds both summaries but never compares their three `(count,head)` pairs (1050--1059); an adversarial bounded probe with ordinary record count 0 and physical record count 1 was accepted.  The fixture mutation is not a replay mutation: v34 merely tests inequality after changing a summary head (1730--1735), while v44 reseals a relation with a forged summary but supplies the original physical summary to the validator (2235--2248). |
| Typed MEMBER and ZERO terminal bridge views | **FAIL** | Exact MEMBER key enumeration is present, but the expected physical body is copied from producer-controlled `reference["ordinary_terminal_bodies"]` (v44:692--703); `_validate_terminal_v44` then checks only equality with that copy and schema/query/row identity (661--689), not independent recomputation of `coefficients`, `boundary_Q`, `K_coefficients`, rank, or the ZERO arithmetic fields.  A bounded probe accepted both `{}` and `{"B:forged":2}` as MEMBER coefficients when the producer map and terminal were resealed together.  The ZERO schema is also incompatible with production: `ZERO_KEYS` requires `row_digest` (v44:49--54), while the pinned generated ZERO record has no such field (v6:1597--1606; its compactor includes it only `if key in record`, v6:1527--1534).  The fixture manufactures that missing field at v44:2387--2396, so its two terminal checks do not demonstrate the real dialect. |
| One actual O(B) traversal, one packed owner | **PASS** | `_actual_result_v34`, which is installed as `_OWNER.actual_result` (v34:1464--1482), replaces both the generated eager `pure_boundary_roster` and the inherited v28 summary before calling the real inherited owner (1290--1309).  It then calls `_stream_summary_v34` once (1331--1336); the only B row read/hash site is 1214--1218.  The result retains one O(B) metadata roster and no combined dense map (1213--1228, 1348--1360).  The fixture enters that same installed outer callable and observes exactly three row reads.  I found no second B scan or dense B copy on this path. |
| K-free real RESOURCE route | **FAIL** | Installation is correct in form (`validate_terminal_checkpoint = _validate_terminal_v44_route`, v44:2613--2620), and the intended virtual transition at 779--785 avoids `add_terminal`.  The fixture does not reach it through the real physical validator: it replaces `_validate_physical_v44` with a lambda at 2364--2371 and later calls `_advance_terminal_v44` separately at 2417--2421.  This exactly explains the reported `physical_validation=0`, `base_archive=0`, and `local_shards=0`; the zero K counter is therefore not evidence about main's RESOURCE chain.  The real chain is also currently unreachable because of the bridge-seed failure above.  With any nonempty local shard it additionally recurses: `_validate_physical_v44` replaces global `_local_shard_v41` by a lambda to `_local_shard_v44` (1109--1117), and `_local_shard_v44` calls that same patched global again (917--932); a bounded probe reached `RecursionError`. |
| Independent nonempty-K positive path, including scale two | **FAIL** | Main would take the nonfixture `_V40._OLD_POSITIVE` branch (v44:1806--1824), but the fixture sets `_v44_fixture_positive` and instead returns the handcrafted invariant from `_fixture_independent_positive_v44` (2487--2510).  It stubs `_validate_physical_v44` (2544--2557), builds both source and purported independent K material with the same `_fixture_k_material_v44`, and overwrites the producer kernel and closure with copies of the checker values immediately before comparison (2561--2569).  Its `_candidate_reduction_v44` counter is a fixture-only helper (2440--2443), not the `_CountingEchelon.reduce` used by main.  The real `_IndependentBorderedBasis.add_boundary({"x":2},...)` does establish a genuine raw-scale-2/stored-scale-1 subfact (2446--2453), but it does not make this a reached independent full positive comparison. |
| Authenticated row-27 origin and arbitrary row-28 continuation | **PASS (retained component)** | The v34 fixture reaches the actual origin authentication, bounded base reconciliation, nonzero local application, and reports the distinct row-28 ordinary continuation.  The v44 ordinary reader itself consumes the base and three delta segments once and returns origin `next_row=27` and final `next_row=28` (325--434, 2082--2123).  The new failures occur after these retained chronology checks. |
| Genuine sequential EOF publish/reload | **PASS (retained component)** | The v34 fixture uses real temporary files and the actual `commit -> publish_obsolete -> _compare_head_v31 -> restore_files` path (v34:1695--1700), with `eof_reload=1`.  The restored outer and completion-state obsolete bits and null open query are checked.  v44 retains the complete EOF binding checks at 1244--1250. |

## Public call-path audit

The defects are on public production paths, not merely in unused helpers.
v34 installs `_actual_result_v34` and then delegates nonfixture execution to
`_OWNER.main` (1464--1482, 1760--1775).  v44 installs its terminal validator,
positive result, comparator, and output reader before delegating to
`_OWNER.main` (2613--2640).  Inspection of the loaded production `main`
callables confirms the producer resolves `actual_result`, and the checker
resolves `read_output`, `validate_terminal_checkpoint`,
`validate_terminal_payload`, `positive_result`, and `compare_kernel` through
those installed globals.

## Bounded reproduction

All Python compilation/cache output was directed outside the repository.

| command/check | result |
|---|---|
| external-pycache `python -m py_compile` on v34/v44 | exit 0 |
| `python -B search/d972_r07_word_independent_successor_kernel_v34.py --fixture` | exit 0, reported `PASS`; counters `base_reconcile=1`, `local_apply=1`, `complete_head=1`, `eof_reload=1`, `live_add_boundary=3`, `origin_auth=1` |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v44.py --fixture` | exit 0, reported `PASS`; decisive counters `physical_validation=0`, `base_archive=0`, `local_shards=0`, `resource_validation=1`, `resource_K_construction=0`, `candidate_reductions=2`, `independent_positive=1`, `positive_compare=1` |
| `python -B ... --source-patch-info` for v34/v44 | exits 0/0; advertised pins reproduced |
| `.\gap.ps1 search\d972_r07_word_independent_successor_kernel_gha_driver_v56.g` | exit 0; generated only external `../task851_v56.sh` |
| `bash -n ../task851_v56.sh` | exit 0 |
| bounded bridge recurrence/seed probe | exit 0; producer and checker one-item heads differed; ordinary seed as physical raised `v44:bridge_summary_seal` |
| bounded unequal-bridge validator probe | exit 0; unequal `(count,head)` streams were accepted |
| bounded terminal-authority probe | exit 0; two resealed, different MEMBER coefficient bodies were both accepted |
| bounded nonempty-local dispatch probe | exit 0; `RecursionError` |

Receipts match Luna's report: v34 is 102281 bytes / 1786 LF / SHA-256
`bc037f135a1514b4c706d8ba1c728131bc5eaae08e49ecb95fd8da9086f26ca1`;
v44 is 156496 bytes / 2651 LF / SHA-256
`55f76f7a4c52da66a5908eb715fbf752af1ac32ce4b0f2dd176b9d09f378d69d`;
v56 is 5875 bytes / 33 LF / SHA-256
`8707b4dd0126d4c6f1b85dcc73f8cb7b093a958805f1a1d85508e516ff503cff`.
All three are BOM/CR-free and final-LF terminated.  The generated external
shell is 6571 bytes / 38 LF / zero CR / SHA-256
`75875710e9ab50bd64ad537da76d5ae7d92e5c9f57a039990c7d2fe54ab52b62`.

## Minimal load-bearing repairs

1. Use one identical bridge recurrence on producer and checker; emit the
   physical chronology from the physical origin/base/local/terminal replay
   sites rather than seeding or suffix-reading the ordinary oracle; initialize
   the physical owner with a correctly typed physical seed; and require
   equality of all three ordinary/physical `(count,head)` pairs.
2. Align the ZERO exact key set with the actual generated record and derive
   each terminal bridge view from independent authority/replay data.  Do not
   treat the producer's `ordinary_terminal_bodies` map as the expected value;
   bind every MEMBER and ZERO load-bearing field, including resumed terminals.
3. Make `_local_shard_v44` call the captured original local-shard routine, then
   run the RESOURCE fixture through the installed
   `_validate_terminal_v44_route -> _validate_resource_v44 ->
   _validate_physical_v44` chain without replacing the physical validator.
4. Exercise the nonfixture positive branch with a bounded authority/reader
   seam so the production candidate reduction, `_positive_result_v44`, and
   `_compare_kernel_v44` are all reached; independently construct the source
   and checker results and do not copy the checker kernel into the producer.

No generic serializer, additional audit architecture, or unrelated hardening
is requested.  I did not open the 841,367,330-byte archive, execute production
or GHA, use git/credentials/es7ops, or edit implementation files.

```text
VERDICT=FAIL
SAFE_TO_DISPATCH_GHA=no
A4=1/3 THROUGH ROW26
COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

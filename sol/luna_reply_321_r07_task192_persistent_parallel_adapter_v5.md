# Luna reply 321 — task192 persistent parallel adapter v5

## Verdict and execution boundary

**BLOCKED / UNEXECUTED**

The five authorized paths were created. No Python, Node, GAP, GHA, network, or
git execution was performed by this commission. The producer is a fail-closed
stop artifact: it does not install a BoundaryDescriptorCache correlation hook,
create a worker, consume the resume archive, or assert a mathematical result.

The exact stop reason is
BLOCKED:cached-v3-owner-missing-boundary_epoch_history.
This is a genuine Section 6 owner-ABI block, not UNKNOWN and not a receipt-only
substitute for missing replay. A0 remains 0/1; COMMON, separator,
finite-common-word, cofinal lift, fake, and Ihara claims are all false or not
established. No lift/fake/Ihara result is declared.

## Authorized paths and final identities

The four code/fixture paths were closed with these identities:

| path | bytes | SHA-256 |
|---|---:|---|
| search/d972_r07_normalized_exact_common_word_cached_parallel_v5.py | 11404 | ae7619df4f884a4430f6a102661fd39bea10317cfc806f9b8c8d2404b04109fb |
| crosscheck/check_d972_r07_normalized_exact_common_word_cached_parallel_v5.py | 12617 | 4842d11b17942a3a354ddb10c7acb3289999a36adbe77487aa14a80178e2369b |
| search/d972_r07_normalized_exact_common_word_cached_parallel_resume_gha_driver_v2.g | 8596 | 488172f1685742f326ddf617662a0aa2958c1a4b9653da00f42602bdf4e04949 |
| search/certs/d972_r07_normalized_exact_common_word_cached_parallel_selftest_v2_20260828.json | 1624 | 89fbd0dcbf2b9a3fea28752dc4a2c194b9d4eed671fb708bf7b986d31ef7bf30 |

The fifth authorized path is this reply. Its filesystem identity is left for
the parent to hash after this file is closed; it is not recursively
self-pinned. The v2 GAP driver externally pins the four rows above and all
registered inputs through D321Pins/D321Pin.

## Decisive owner evidence

The authenticated cached-v3 owner is
search/d972_r07_positive_common_word_colgen_v1.py, wrapped by the pinned
cached-v3 producer. Its _checkpoint_body (1338–1377) serializes current_dual,
current_dual_sha256, columns, and progress; its boundary progress
(1694–1706) records only the current dual digest, completion bit, pair-attempt
counter, and restart cursor. add_column (1460–1472) may attach
columns[*].active_dual to a retained column, but initial columns may be null
and this is not an epoch log. The owner has no authenticated, complete history
binding every fixed-dual epoch, including no-column or failed epochs, to its
descriptor/support roster and result.

The current staged checkpoint evidence is only the v256 snapshot: rank 2,896,
cumulative boundary attempts 3,145,728, current interrupted-epoch attempts
640 = 3,145,728 - 3,145,088, 104 descriptors, and current typed support size
1,188. Thus the present-shape upper bound is 104 * 1,188 = 123,552 expanded
pairs per epoch, but those numbers do not reconstruct the approximately 2,896
historical dual epochs.

The exact missing owner field and required subfields are:

    boundary_epoch_history
    boundary_epoch_history[*].epoch_identity
    boundary_epoch_history[*].descriptor_roster
    boundary_epoch_history[*].typed_support_roster
    boundary_epoch_history[*].expanded_interval_cover
    boundary_epoch_history[*].merged_accumulator
    boundary_epoch_history[*].winner_provenance
    boundary_epoch_history[*].direct_scalar

The v5 fixture records the four present-but-insufficient fields and this full
missing-field list. The producer puts the same owner_gap into its sealed stop;
the independent checker requires the exact owner, field list, and reason, and
rejects any certificate/transcript assertion in their absence.

## F1–F9 repair ledger

### F1 — identity and launch authentication

The rejected v4 producer actually on disk was 74256 bytes with SHA-256
2eb1f7d932eb46ff22ec6c37b2ee537366f7651950843a23fac4bf3cca02776c, while the
old Luna reply reported the absent 74127-byte object with
7ac78c640a0527b0c103339f898c21ee613f39c5c5efff3a0f839da43c5cc4b9. The v4
checker, driver, and fixture were also read without reuse. The new repair is
literal: producer SOURCE_PINS authenticates every cached-v3, task303, paper,
task298, checkpoint zip, and checkpoint manifest input; checker CURRENT_PINS
independently hashes the current v5 producer and fixture; and the ASCII driver
D321Pins/D321Pin authenticates the final producer, checker, fixture, every
dependency, and v254–v256. The driver has no recursive self-row; its own
identity is an external parent/workflow pin.

### F2 — canonical SELFTEST universe and scalar derivation

The fixture names a canonical C17 one-byte codec and does not admit the old
integer-alias shortcut (3 versus 20). It separately names single-descriptor
concentration, multi-descriptor cancellation, active/no-active and
lexicographic winner/local provenance, and zero/short-roster fallback cases.
Every such case is explicitly NOT_RUN because the owner gate is reached first.
No expected F3 scalar is copied into a PASS receipt; there is no selftest
arithmetic claim to authorize.

### F3 — terminal grammar and exact-one launch checks

The producer main emits exactly
R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_PRODUCER_TERMINAL followed
by the one blocked reason. The checker emits its blocked marker and exactly one
R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_CHECKER_TERMINAL
terminal=<reason> line. The driver checks exact-one producer/checker lines,
extracts their actual payloads, compares them, rejects stale output paths, and
writes the sole sentinel last. This repairs the old PASS-versus-terminal=
mismatch statically; execution remains UNEXECUTED.

### F4 — distinct-epoch Boolean gate

No production epoch is replayed or accepted on the blocked path, so the old
Python chained comparison is not reachable and no three-epoch claim is made.
The fixture's distinct_dual_epochs: 3 is only a required-universe marker, not
evidence. A future owner-enabled implementation must compare the flag with the
separate Boolean (len(distinct) >= 3); the v5 stop cannot silently turn a
malformed history into PASS.

### F5 — empty and short-roster v3 semantics

The fixture explicitly keeps zero and short-roster fallbacks NOT_RUN. The
producer stops before correlation, so it neither rejects a valid empty roster
nor substitutes a non-v3 result; it also makes no exact v3 return-shape claim.
The eventual repair location is the owner-preserving correlation boundary only,
where empty input must return v3 None and a short input must use an honest
reduced-worker/serial path.

### F6 — workers, deadlines, and cleanup

No dedicated worker, request/result channel, timeout poll, replacement, or
started/closing/terminating/joined state machine is entered while the owner
field is absent. The fixture and receipt enumerate the live mutation
reachability required for the next owner-enabled commission:
live_timeout, worker_death, partial_return, and cleanup_join. All mutation
controls are attempted: 0, rejected: 0, execution: UNEXECUTED; this does not
count a no-op or reseal. The receipt has pid_snapshot: [], rss_snapshot: null,
no worker evidence, and no checkpoint/transcript sidecar, so no false cleanup
or resource PASS is claimed.

### F7 — attempted/committed/discarded/retried counters and sidecars

The blocked envelope carries no production counter snapshot and no resource
terminal. It therefore makes no claim that a failed epoch was charged,
committed, discarded, or retried, and does not reset the v256 historical
counter. The driver rejects stale checkpoint/transcript paths and requires
both absent before writing its sentinel. A future nonpositive v3-owned
resource/input terminal must bind exactly one authenticated last-safe v3
checkpoint; this static BLOCKED result is deliberately not such a terminal.

### F8 — independent production replay

This is the decisive blocker. The v5 producer cannot stream a truthful
certificate for every historical epoch from the authenticated v3 receipt,
because boundary_epoch_history and all eight required subfields are absent
from the owner. The checker therefore performs the only safe action: it
independently hashes the local v5 producer, fixture, cached/task303 inputs,
papers, task298 driver, and checkpoint zip/manifest, then verifies the sealed
owner-gap stop. It does not import either producer, does not claim that a
self-reported digest is a reconstruction, and requires certificate, transcript,
and checkpoint_state to be null. No sequential production replay was
performed or asserted.

### F9 — hot-path accounting

No production correlation hot path runs, so no whole-roster dictionary,
repeated roster encoding/pickling, per-pair support decode/inverse, linear
provenance scan, parent recomputation, or unbounded epoch history is hidden
behind a claimed optimization. The current-shape accounting is recorded
exactly as 104 descriptors, 1,188 support entries, at most 123,552 pairs per
epoch, and about 2,896 dependent epochs; asymptotic work, peak transient
storage, and benchmark cost for the required compact architecture are
NOT_APPLICABLE / UNEXECUTED until the owner stages the missing history. The
literal future repair location is the owner-preserving correlation adapter,
not rank/dual/correction/candidate/COMMON/checkpoint ownership.

## SELFTEST universe, mutations, and pinned inputs

The C17 inverse/multiplication/serialization and t*h=g path, three distinct
dual epochs on one real Linux worker roster, all four algebraic cases, and
zero/short fallbacks are NOT_RUN. The complete declared mutation roster is:

    missing_boundary_epoch_history
    partial_dual_history
    forged_epoch_certificate
    unbound_checkpoint_sidecar
    incomplete_epoch_cover
    changed_winner_provenance
    changed_direct_scalar
    changed_counter_snapshot
    terminal_reseal
    claim_flip
    live_timeout
    worker_death
    partial_return
    cleanup_join
    failed_epoch_counter

All fifteen are NOT_RUN; no no-op/reseal is counted. The sole receipt and
verdict claim flags remain false. The blocked receipt records no certificate,
transcript, checkpoint, counter, PID, or RSS sidecar.

The source identities authenticated by the producer/driver are:

    cached-v3 producer       193704  f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37
    cached-v3 checker        154009  dfc8cbb96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10
    cached-v3 driver          11548  2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d
    cached-v3 fixture           276  c49f434ad3daf1cc661ba45563dbb9557d436f91dca78c8ee0f47ed70332da12
    task303/v5 producer        39234  19a2970fcf072c25c606d0305fd999c8481353e0be20879de4be2aa26f6fb90c
    task303/v5 checker         32486  530d67c854017a538fa2185b8bc5c48834a785f5bd6db38452db3551695cf1df
    task303/v5 driver           7971  0ac1b26d1844fdc16cc2701c536f50fd5415a7ef2479e030ebde96af79af4902
    task303/v5 fixture           1195  4d481ba84e3c452c79f344e66a0eea5322ec8b64c15a81f1a290c22ce18e3fc9
    v254                       6195  e9fc7a69525200e8e1c0e8152652229227877ba923378ade8afa199c4f4ee1a0
    v255                       8814  06c93c46b48b681e0316d302058b72bc0b76fe9d12888cde3f7e45dc3a93ffa0
    v256                       4790  f5a0c6e625e5113e4213b62762267fc9a5437cafd9f9751e603b055c549c1251
    task298 driver             19682  169da7aa149d68907abb435f380b9ec2994c2bc285c6a17f13431614a388f5ad
    checkpoint zip          5001811  f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566
    checkpoint manifest        1328  6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302
    checkpoint raw member 86368039  c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab

The old v4 quartet was read but is intentionally not a dependency of this
blocked v5 artifact. No GHA dispatch is authorized. A future independent
Sol(max) PASS may authorize only a GHA SELFTEST, never a production or
mathematical claim from this reply.

TASK321_R07_TASK192_PERSISTENT_PARALLEL_ADAPTER_V5_BLOCKED_UNEXECUTED


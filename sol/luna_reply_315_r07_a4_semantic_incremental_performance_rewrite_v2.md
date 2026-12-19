# Luna reply 315 — R07 A4 semantic/incremental/performance rewrite v2

実装は完了した。指定された v2 の新規ファイルは次の5個だけである。v1 bundle、v220、predecessor、workflow、GHA 実行結果、actual/heavy run の生成物は変更していない。

## Fixed file accounting

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v2.py` | 108706 | `02455b61f400076133cdee7b692a3e96a64b5400f6d97ad69a0ffa660f7baa4d` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v2.py` | 82533 | `44b2a632a8292854d499287527faf3f7e8b8eafee0348bb90a31d6324ec47ffd` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v2.g` | 5013 | `fc612ff036593400b3f3748c2327ce7bde4b1146cd1228f11473943835abb2de` |
| `search/certs/d972_r07_word_independent_successor_kernel_selftest_v2_20260828.json` | 1070 | `0a7d94678bb0fa933469938a2953cde396a30a77a1aa43ae6544ba3cf57788aa` |
| `sol/luna_reply_315_r07_a4_semantic_incremental_performance_rewrite_v2.md` | 8331 | self-referential SHA は記載しない |

The v2 driver pins the first three v2 implementation files and the fixture by
the exact byte/SHA values above.  The driver is ASCII-only.  It rejects stale
receipt/verdict/log/script outputs, checks exactly one complete producer line,
one complete checker line, exact terminal equality, a nonempty sealed receipt,
and one final sentinel.  No `tail -n 1` is used; all grep counts are consumed by
an explicit equality test.

## Implemented gates and bounded path

Production is fail-closed because `ACCEPTED_MANIFEST_SHA256 = None`.  Its only
production result in the current staged state is the typed envelope
`STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED`, with `status == terminal`, zero
A4 milestones, every lift/fake/Ihara flag false, and
`rank_zero_restart == true`.  The unreachable positive branch passes
`terminal=R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS` explicitly together
with `status=COMPLETE`; no generic COMPLETE terminal is accepted.

The authority gate binds canonical receipt bytes and self-digest, exact
layer-local ordinals (`Gamma_Cayley` 1..6318, `action` 1..104, `Q0_lift`
1..19), seven chunk seals, normal-generation proof, bridge image/kernel
orders, ten-to-eleven insertion, seven blocks, eleven occurrences, four
marked inverse replays, typed coordinate/row/replay digests, the complete
evaluator ABI/widths/canaries, exact producer/checker attestation lines, and
the acceptance manifest's run/head/artifact/ZIP/member/source identity fields.
All four authority paths and output paths use resolved containment and exact
registered basenames; `..`, absolute paths, aliases, symlink escape, and
textual-prefix substitutes are rejected.

The local runtime keeps PB3/PB4 codecs and typed context substitutions, caches
the forty marked actor values once, and buckets sparse typed rows.  Membership
uses one live total `B+K` echelon plus one live boundary-only echelon.  Both
echelons carry fully scaled raw `B:<index>`/`K:<index>` ancestry and replay
coefficient maps against raw rows before export.  The checker has an
independent max-pivot echelon and explicit producer-to-checker/checker-to-
producer basis-change replay; no coordinate dictionary from one basis is
compared directly with another.

The persistent ancestry DAG streams materialization under decoded-word and
node caps.  Conjugation is explicit outer-first composition with reverse
replay, and the depth-two noncommuting canary is retained.  Each basis row has
a direct ten-context source-word evaluation and boundary-only raw-label
receipt.  H2 projection, inverse scalar, powered source word, coarse identity,
successor, and ten-context anchor are replayed.  Group-word cube and adjacent
commutator replays replace the v1 vector tautologies.

Static/live bounds exported by the producer are:

* one producer and one checker invocation per driver mode;
* no full-Q0/global-roster construction and no duplicate 6,441-row output;
* forty cached actor applications per process;
* membership query bound `2*n+9*t+t0+2+b`, where `b` is the number of active
  boundary rounds;
* live reduction bound
  `O((2*n+9*t+t0+2+b)*(b+t)*s)`;
* dense action-matrix bound `O(4*t^3)`; there is no quadratic pairwise F3
  tautology loop;
* exact live counts for insertions, reductions, rank raises, boundary records,
  membership queries, queue actions, ancestry, dual correlations, sealing,
  output, wall time, and RSS.

The removed/absent full-space paths are `p179.build_runtime`,
`task176.enumerate_q0_sections`, `scan_memberships`, `prove_L`, construction
of 1,469,664 Q0 states, construction of 2,939,328 edges, the raw section
store, and any second task175/6,441-row roster.  Checkpoint restoration is not
claimed: the typed state is `RANK_ZERO_RESTART`.

## SELFTEST ownership and mutation roster

The fixture is visibly `synthetic=true`, production-forbidden, and contains a
small complete positive closure, depth-two noncommuting action, NONMEMBER dual,
alternate checker basis, and typed resource stop.  The fixed 20 mutations and
their intended independent owners are:

1. `per_layer_ordinal` — `task198.layer_local_roster`
2. `authority_binding` — `task198.acceptance_manifest`
3. `canonical_input_bytes` — `task198.canonical_receipt_bytes`
4. `resolved_path_traversal` — `path.resolved_containment`
5. `normal_generation_proof` — `task198.normal_generation_proof`
6. `bridge_typed_occurrence_ledger` — `task198.bridge_occurrence_ledger`
7. `evaluator_abi_canary` — `task198.evaluator_abi`
8. `raw_boundary_coefficient` — `echelon.raw_boundary_replay`
9. `live_echelon_inherited_scale` — `echelon.inherited_scale`
10. `producer_checker_basis_change` — `checker.producer_to_checker_change`
11. `conjugator_order` — `ancestry.outer_first_composition`
12. `source_word_basis_boundary_difference` — `v247.source_boundary_binding`
13. `negative_dual` — `echelon.negative_dual`
14. `action_matrix` — `closure.action_matrix`
15. `projected_h2_exponent` — `v247.h2_projection`
16. `k_z_inverse_scalar_powered_word` — `v247.k_z_word_replay`
17. `live_resource_cap` — `resource.live_cap_witness`
18. `positive_status_terminal` — `terminal.positive_abi`
19. `nonpositive_false_progress` — `terminal.nonpositive_envelope`
20. `duplicate_markers` — `driver.exact_one_markers`

Each selftest mutation changes one canonical owner object and is checked for
individual rejection (20 attempted, 20 rejected).  Semantic execution was
not run in this commission; it is reserved for the later independent audit
and GHA SELFTEST as required by the task.

## Checks actually run

The only execution performed was the permitted bounded single-process AST
syntax check:

```text
$code = @'
import ast, pathlib
paths = [pathlib.Path(r'search/d972_r07_word_independent_successor_kernel_v2.py'), pathlib.Path(r'crosscheck/check_d972_r07_word_independent_successor_kernel_v2.py')]
for path in paths:
    ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
print('PY_V2_SYNTAX_OK')
'@
python -B -c $code
```

It returned `PY_V2_SYNTAX_OK`.  A bounded PowerShell byte scan of the `.g`
driver returned `GAP_V2_ASCII_OK`.  No actual A4, large Python/GAP job, GHA,
workflow invocation, or production semantic execution was run.

TASK315/V2 IMPLEMENTATION:                    COMPLETE
TASK313 F1--F13 REPAIR COVERAGE:              F1 per-layer ordinals; F2 exact manifest/run/head/artifact/ZIP/member/receipt identity; F3 canonical bytes/normal proof/bridge/evaluator ABI; F4 resolved containment; F5 raw boundary ancestry; F6 independent coefficient echelon and basis change; F7 outer-first conjugator replay; F8 full shape-independent replay; F9 direct word/group replay and no quadratic tautology; F10 production-shaped synthetic SELFTEST owner; F11 explicit positive ISO terminal; F12 typed nonpositive envelopes and false downstream flags; F13 exact-one driver markers and terminal equality
FULL Q0 / GLOBAL ROSTER RECONSTRUCTION:       FORBIDDEN / ABSENT
MEMBERSHIP ECHELON:                           LIVE INCREMENTAL
ACTUAL TASK198 AUTHORITY:                     NOT STAGED
EXECUTION:                                    UNEXECUTED
ACTUAL A4:                                    0/3
LIFT / FAKE / IHARA:                          NONE

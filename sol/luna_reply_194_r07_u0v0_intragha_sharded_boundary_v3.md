# Luna reply 194b — R07 `u0/v0` sharded boundary v3 repair

Date: 2026-08-28  
Role: bounded mechanical repair. Luna ran no Python, Node, GAP, git, GHA,
network, or production execution.

## 1. Governing space and stop

The task191 source/checker/driver/reply and the task194 instruction/reply were
read in full. The frozen space remains exactly

```text
D = span of every left translate of the 2 PB3 and 11 PB4 boundary rows.
```

The serial causal echelon, literal `t=g*h^-1` / `t*h=g`, residue shards,
merge-before-zero-deletion, canonical ACTIVE order, full suffix completion,
and `u0` then `v0` queue are unchanged. The v2 production artifact is not
silently treated as a v3 checkpoint.

## 2. Authorized identities

Only the five commissioned paths were modified. Final producer/checker/
driver/fixture identities are listed here; the reply identity is necessarily
reported after this file's bytes are fixed.

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_u0v0_boundary_preimage_sharded_v3.py` | 81,323 | `11bc0baefde43647bd0ea5f838ea36822292702f835753ad1dd72e27b794a83c` |
| `crosscheck/check_d972_r07_u0v0_boundary_preimage_sharded_v3.py` | 107,622 | `f9285a7dc9f4bd04b2338c38e3f87059ecd354fecc3335a7e43804ee6c0265be` |
| `search/d972_r07_u0v0_boundary_preimage_sharded_gha_driver_v3.g` | 8,410 | `9d0006b08931dd947c2303a430a5567714d5d90671776570a414a17c199998cb` |
| `search/certs/d972_r07_u0v0_boundary_preimage_sharded_selftest_v3_20260828.json` | 1,391 | `d6767470ffed1f5778d7aaf1ecb409c8154dcf5ea4665db5f0f34aa8ff8ce690` |
| `sol/luna_reply_194_r07_u0v0_intragha_sharded_boundary_v3.md` | pending final byte count | pending final SHA-256 |

The driver `D194Current` now pins the final producer, checker, and fixture;
task191 predecessor pins remain the authenticated v2 values. No workflow or
predecessor file was edited.

## 3. Producer repairs

The producer now measures each child elapsed time and peak RSS, seals both in
the worker manifest and resource counters, and records each worker's own pair
rate. Parent validation binds those values independently. The serial merge /
echelon timing is measured rather than the old zero placeholder.

The mathematical projection removes `batch["correlation"]["sharding"]` and
also removes sharding from each separately serialized
`targets[*].terminal_dual.full_correlation`. SELFTEST `active_count` reads
`receipt["correlations"][0]["correlation"]["active"]`.

The invocation meter now receives explicit phase labels for reconstruction,
target materialization, fork correlation, certificate merge, serial replay,
checkpoint, and final serialization. Aggregate parent+live-child RSS is
sampled before nested v2 budget checks; all pool exits terminate/join or
close/join children. Fork availability is checked once at production solve
start. Resume preflight/schema/seal/queue failures route through typed
`InputStop`; a task191 v2 checkpoint is explicitly rejected as requiring a
separate converter.

## 4. Checker repairs

The independent checker validates finite nonnegative child elapsed/RSS values,
the worker rate equation, resource-counter binding, and measured serial
echelon timing. Its toy normalizer rebuilds terminal-dual full correlations
in serial v2 form before calling the independent v2 checker, with no reliance
on JSON object aliasing. Contiguous interval replay remains independent of
producer residue shards.

The v2 artifact from run `33109346940` is therefore **not directly compatible**:
its schema is `d972-r07-u0v0-boundary-preimage-batch/v2/checkpoint`, while v3
requires v3 shard certificates and a different checkpoint schema. No legacy
prefix converter was implemented; task194 must restart from zero, or a
separate guarded converter/resume task must first authenticate and replay the
v2 prefix.

## 5. SELFTEST controls and fixture

The fixture, producer registry, and checker-consumed registry now match. They
retain the prior shard/translation/echelon controls and add distinct checks
for nested correlation and terminal-dual normalization, active-count
location, worker elapsed/RSS/rate binding, serial timing, phase labels, live
child RSS, child reap, fork availability, typed resume failure, and explicit
legacy-v2 schema rejection. The fixture records 38 names in this repaired
static bundle. No SELFTEST was run by Luna.

## 6. Driver

The driver remains one producer process followed by one checker process, with
four workers only inside each process. It preserves fresh outputs, exact-one
markers, guarded relative resume input, exact terminal equality, visible
failure logs, and the nonempty completion sentinel. `D194Current` was refreshed
after all source/checker/fixture repairs.

## 7. Static limitations

This is a static repair only. The producer/checker identities have not been
independently executed after these edits; the new SELFTEST, a fresh independent
audit, and any production/GHA run remain required. The v2 checkpoint question
is resolved by explicit rejection/restart, not by an invented v3 schedule or
synthetic worker manifests. No speedup, membership, nonmembership, or Lean
verification is inferred.

## 8. Final status

Reply byte identity is computed out-of-band after this final write. All five
authorized paths and exact producer/checker/driver/fixture identities are
listed above.

STATIC REPAIR:                         READY FOR NEW INDEPENDENT AUDIT ONLY
SELFTEST:                              NOT EXECUTED BY LUNA
V2 CHECKPOINT DIRECT COMPATIBILITY:    REJECTED; RESTART FROM ZERO REQUIRED
PRODUCTION BOUNDARY DECISION:          NOT EXECUTED BY LUNA
COFINAL LIFT:                          NOT DECLARED
FAKE:                                   NOT DECLARED
IHARA:                                  NOT DECLARED

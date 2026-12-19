# Task424 v6 GO repair report

Created only the four authorized v6 outputs. The v6 producer is runtime-independent from v4/v5 and loads only the pinned v3 dependency for frozen mathematical/bootstrap primitives.

## Five frozen NO-GO findings

1. The v6 quotient owns `transform` and `contract`; it never calls v4/v5 wrappers. Empty rows, mixed ordinary coordinates, and legacy tau are handled directly.
2. The v6 producer owns the compact bootstrap and seed/parent/six-action loop. No undefined v4/v5 positive helper is on its runtime path.
3. The v6 owner saves explicitly at phase/resource boundaries and after the 300-second completed-parent/action interval, with RSS checks before/after units and before serialization.
4. The v6 driver has distinct immutable input and fresh output checkpoint paths; it never overwrites an input checkpoint and records both seals in the artifact.
5. Artifact durable telemetry is taken from the last successfully sealed state, including phase, cursors, ranks, both pivot-nnz totals, frontier, sequence, and RSS-related stop state.

Additional requirements are bound: RSS cap is `4,800,000,000`; no old translated-boundary family or `_original_row` is accepted; `eliminated_boundary_rows=0` and `old_boundary_closure_present=false` are emitted and checked; action rows use `[5:11]`; public promotion flags remain false.

## Bounded local gates

```text
python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v6.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v6.py
python search/d972_r07_a0_pb34_direct_quotient_owner_v6.py --mode FIXTURE
R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V6 FIXTURE_PASS
python crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v6.py --self-test
R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V6_PASS {"fresh_object_mutation_gates":6,"status":"FIXTURE_PASS"}
```

Final files and pins:

| file | bytes | SHA-256 |
|---|---:|---|
| producer v6 | 20643 | `387b2a89ac729ed8ec14f76c4ff97d252df0a1c3152acda24b42c2ec974d2c65` |
| checker v6 | 6505 | `f10d87184e7a77329b6e68c8a61b6a5d5cf9327dd9bc487e180a0600f896ce26` |
| GHA driver v6 | 3076 | `91e4642080f6f6c83d4ab1e6f4103c1f04850b354ecf151eff1b0971c6f0c701` |

No production local run, GHA dispatch, commit, or push was performed.

V6_LOCAL_GO_FOR_PARENT_DISPATCH

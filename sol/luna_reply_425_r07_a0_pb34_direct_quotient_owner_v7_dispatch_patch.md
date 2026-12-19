# Task425 v7 — Luna implementation reply

Implemented only the four authorized v7 outputs. The v7 producer is self-contained over the pinned task413/v3 ABI; it has no runtime import or pin of v6 (or v4/v5).

## Five blockers addressed

1. `aggregate()` now removes exactly `O + ordinal` from tagged occurrence keys, retains `N` keys, rejects other keys, and performs mod-3 cancellation. Both seed and actor physical insertion paths use it. The producer fixture exercises `Quotient.transform({})`, a multi-coordinate/tau input, and two tagged Q coordinates plus an N coordinate; it also demonstrates the old v6 filter losing the Q coordinate.

2. The positive path is reachable through `positive()`: occurrence expression sources are expanded by the LEAF/CONJUGATE DAG with prepended conjugators; physical rows are rebuilt from `aggregate(occ.rows[pivot])`; action rows use `pure_relations(4)[5:11]`, `family_index`, and `translation_blob`; exactification, exponent `(0,0)`, joint identity, direct replay, correction replay, and `target + correction + action == 0` are required. A successful terminal is `COMMON_CANDIDATE`; promotion flags remain false. The bounded fixture traverses a toy instruction DAG and zero envelope.

3. `guard()` checks elapsed seconds and RSS before/after seed, parent, and six-action work. `save()` performs a final pre-serialization guard, and forced atomic checkpointing is used for time/RSS stops with distinct reasons. The toy clock fixture crosses a limit and proves the save/stop path.

4. `save()` records a copied scalar durable summary only after the sealed checkpoint and updates `LAST_DURABLE`; resume initializes the same scalar form from the authenticated input checkpoint. The producer output exposes that scalar summary, while the checker compares it against the actual output checkpoint. The fixture mutates live state after sealing and confirms the sealed summary is unchanged.

5. Progress tracks both time and occurrence rank and reports only after 60 seconds or 32 new occurrence pivots; full nnz sums occur only on that path. Checkpoint cadence is bounded at 300 seconds plus forced stops/terminal transitions.

## Gates run

Commands:

```text
python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v7.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v7.py
python -B search/d972_r07_a0_pb34_direct_quotient_owner_v7.py --mode FIXTURE
python -B crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v7.py --self-test
```

Results:

```text
R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V7 FIXTURE_PASS
R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V7_PASS {"fresh_object_mutation_gates":3,"status":"FIXTURE_PASS"}
```

No production run, GHA dispatch, commit, or push was performed.

## Output seals

| output | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_a0_pb34_direct_quotient_owner_v7.py` | 24883 | `397b3bcd5a0e1e9ac16dc78b5d6674df95baf2ac7f2732c373006cb70527aa98` |
| `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v7.py` | 6958 | `68777ea02e653f861ba2eb2ea63ce2a66b3fd00f4af60c6c538798c8ce9f127b` |
| `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v7.g` | 2895 | `6d8d4e165978dcb12527ef1b18fbc1dc57ed9f77f384cedd3072e396f3676d52` |

The driver pins the first two seals and requires `D972_R07_A0_PB34_V7_RUN=true`; it uses live `tee` logs, distinct input/output checkpoint paths, the 4.8 GB RSS cap, and rejects `COMMON_WORD`. The checker is envelope-only and fail-closed; it does not promote a candidate to a theorem.

V7_LOCAL_GO_FOR_PARENT_DISPATCH

# Task422 v4 completion report

Implemented only the four authorized v4 outputs:

- `search/d972_r07_a0_pb34_direct_quotient_owner_v4.py`
- `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v4.py`
- `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v4.g`
- this reply

## Implemented gates

- PB3 least-serialized transversal now returns `-j_shift mod 3` and checks reconstruction.
- PB3 H1/H2 block labels remain distinct; `tau` uses the parseable `qkey` schema.
- Actor sparse sections use NEW coordinates and one `contract(block, entries)` per occurrence/block; no second old-coordinate `transform`.
- The hot echelon uses in-place sparse axpy and stores normalized original source rows.
- Action support is forced to the authenticated `pure_relations(4)[5:11]` six-row roster.
- Positive ancestry prepends nested conjugator letters, accepts action sources, replays their translated source rows, exactifies via the registered kernel, and requires correction/action/target zero equality before `COMMON_WORD`.
- Checkpoint reads hash the compressed payload in chunks before reopening gzip/marshal. Phase, cursors, pivot normalization, queue references, and echelon shape are checked; v3's duplicate OLD load is bypassed because v4 does not consume that module.
- Driver pins producer/checker byte counts and SHA-256, streams logs, preserves an existing checkpoint, passes `--resume`, and passes the checkpoint to the checker.

## Bounded gates

Commands run (no production A0, GHA, commit, or push):

```text
python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v4.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v4.py
python search/d972_r07_a0_pb34_direct_quotient_owner_v4.py --mode FIXTURE
R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V4 FIXTURE_PASS
python crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v4.py --self-test
R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V4_PASS ... mutation_gates=12 ...
```

Final pins:

| file | bytes | SHA-256 |
|---|---:|---|
| producer v4 | 16305 | `4fbc8041085748a85ad784c74c5f2b27dae0078ad5d7ecbf324112ebaf2b6bb9` |
| checker v4 | 7189 | `52afb84d999c38d50c522eea92b5a7044bfda77d957903c20b05889f7811b026` |
| GHA driver v4 | 2586 | `4c7504346b91b0a542347e51de713b21298c907491a1ffe6d9cba9b4596fbcc` |

The fixture result is not an A0 result. A production run remains subject to the GHA resource budget and may correctly return `UNKNOWN_RESOURCE`; no `COMMON_WORD` claim is made by this bounded work.

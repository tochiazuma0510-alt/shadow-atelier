# Luna reply 359: dedicated history-free A0/task193 adapter v2

## Result

The four requested v2 files were added. Existing v1 files were not modified.
No Python, GAP, GHA, SELFTEST, fixture, mutation sweep, retry, search, local
execution, or git operation was performed.

The ABI is deliberately dedicated:

```text
schema   = d972-r07-history-free-task193-compat-adapter/v2
accepted = R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_A0_REPLAY
unknown  = UNKNOWN_INPUT:<reason>
```

It never emits the task186 checker PASS schema/line or a legacy task193
terminal.  The current production branch reaches typed
`UNKNOWN_INPUT:TASK193_D1_BUNDLE_UNAVAILABLE` after a successful A0 replay,
because the authorized A0 `validate_common`/`direct_column` data do not
contain the task193 owner's `d1_H1,d1_H2,d1_P`, `beta1_H1,beta1_H2,beta1_P`,
`e1=-beta1`, or `eta_c`.  Those fields are present in the dedicated payload as
typed UNKNOWN entries, never as placeholder values or Booleans.  The lossless
A0 `c`, `red(g760 c)`, `g760`, direct replay, binary sparse digest, and
`Sources.public()` roster are retained in the UNKNOWN payload.

## Files and hashes

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_history_free_task193_compat_adapter_v2.py` | 8904 | `e86b25eff84cd99c5f8a0c0aff266409987a64a5e1e4bc5f77cb7770eb348248` |
| `crosscheck/check_d972_r07_history_free_task193_compat_adapter_v2.py` | 11751 | `fc86283e3b92db7cf4c789805b11d15bd95f939f227262033441df2b149d1239` |
| `search/d972_r07_history_free_task193_compat_adapter_gha_driver_v2.g` | 3903 | `b495b635999d11d0cc744a8767c8dd44091ba7199e7a1b3adc88b767cfc69d42` |

The producer and checker pins in the GAP driver are the first two rows above.
The driver is production-only, accepts only `ci/in/` A0 paths without shell
metacharacters, rejects stale output, compares producer/checker terminal
values exactly, and writes the `.ok` marker only after both processes and the
artifact checks succeed.  Missing `.ok` after `Exec` is an error.  Its source
pins are intentionally fixed and are not a runtime PASS claim.

## Independent A0 boundary

Both Python files load the pinned A0-v18 checker and independently call:

```text
validate_task176_authority
decode_task176_owners
validate_source_transport(..., hash_source=True)
read_bound_source
validate_common(..., include_selftest=False)
```

They require the A0 receipt and verdict to have matching physical bytes/SHA,
require `source_snapshots == Sources.public()`, compare the complete derived
object canonically, and replay `model.direct_column([], c)`.  The direct row
digest uses the legacy length-prefixed binary sparse encoding, but no legacy
schema or terminal is issued.

## Remaining handoff

The implementation stops honestly at the exact dependency identified in
`sol/proof_r07_history_free_a0_to_task193_exact_adapter_v347.md`: an
authenticated A0 pair supplies the literal boundary, then the registered
task193 owner must compute the three beta/d1 defects and the downstream
`e1,eta_c`.  Once that owner artifact is authorized and available, the
dedicated accepted terminal can be enabled by binding those exact values;
this v2 does not infer or fabricate them.

# Luna 851 -- A4 v9 direct production repair

## Disposition

`IMPLEMENTED_AUDIT_REQUIRED`

`SAFE_TO_DISPATCH_GHA=no until independent Sol(max) audit`

`A4=1/3 THROUGH ROW26`

`verified=false`

`COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED`

The two direct versioned derivatives are implemented from the full v31/v41
production owners.  The bounded fixtures enter the installed production
callables and pass.  The production archive was not opened and the generated
production shell was not launched, so this is implementation evidence rather
than a verified A4 advancement.

## Direct repairs

- v34 owns separate live ordinary-authority and physical-replay bridge owners.
  Each incrementally hashes complete `records`, `events`, and `duals` bodies
  whose canonical body includes the kind, exact key set, and all fields.  The
  relation carries sealed summaries, while v44 reconstructs ordinary from the
  ordinary reader and physical from replay, compares all three count/head
  pairs, and retains both native digest triplets.  A resealed physical-item
  mutation is rejected.
- The terminal bridge keeps the production dialects distinct.  MEMBER compact
  ordinary records are exactly `{schema,query_id,rank,row_digest,terminal}`;
  full physical bodies are the generated seven-key form including
  `coefficients`, `boundary_Q`, and `K_coefficients`.  ZERO uses the complete
  generated production fields with exact key-set and independent binding
  checks.  Extra, missing, and load-bearing mutations are rejected.
- `_actual_result_v34` suppresses the inherited preliminary roster before it
  runs and measures one packed-B metadata traversal at the row read/hash site;
  no combined dense map or retained ordinary full states are used.  The tiny
  fixture enters that same outer result body through its reader seam.
- The installed `UNKNOWN_RESOURCE` route is
  `_validate_terminal_v44 -> _validate_resource_v44 -> _validate_physical_v44`.
  ZERO advances virtual rank on the same replay object without `add_terminal`,
  K construction, K reduction, or K serialization; the K construction meter
  remains zero.
- The positive path keeps the Authority-compatible production signature.  The
  fixture enters `_positive_result_v44` and `_compare_kernel_v44`, rebuilds a
  nonempty K independently, exercises candidate reduction, and reaches the
  genuine raw-scale-2/stored-scale-1 owner.  Full v41 closure invariants are
  compared; counters are incremented inside the callables.

## Bounded commands and exits

| command | exit/result |
|---|---|
| `python -B search/d972_r07_word_independent_successor_kernel_v34.py --fixture` | 0; `status=PASS` |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v44.py --fixture` | 0; `status=PASS` |
| `.\gap.ps1 search\d972_r07_word_independent_successor_kernel_gha_driver_v56.g` | 0; generated `../task851_v56.sh` |
| `C:\Program Files\Git\bin\bash.exe -n ../task851_v56.sh` | 0 |
| `python -B ... --source-patch-info` for v34 and v44 | 0 / 0 |
| read-only no-index `difflib` accounting | 0 |

The ordinary and physical production runs were deliberately not launched:
doing so would require opening the 841,367,330-byte archive, which is outside
the authorized bounded execution.

## Observed fixture counters

v34:

```text
base_reconcile=1, complete_head=1, eof_reload=1,
live_add_boundary=3, local_apply=1, origin_auth=1
```

v44:

```text
base_archive=0, bridge_bodies=60, candidate_reductions=2,
independent_positive=1, local_shards=0, ordinary_base_reads=1,
ordinary_head_reads=1, ordinary_reader=1, ordinary_segment_reads=3,
physical_validation=0, positive_compare=1, resource_K_construction=0,
resource_validation=1, terminal_body_checks=2, terminal_transitions=2
```

The fixture controls are all true, including authenticated row-27 origin and
row-28 continuation, genuine EOF publish/reload, independent bridge relation,
exact terminal mutation rejection, one B owner, K-free RESOURCE, candidate
reduction, positive compare, and scale-two ownership.

## Receipts

All listed artifacts are UTF-8/ASCII-compatible, final-LF terminated, CR-free,
and BOM-free.

| artifact | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_word_independent_successor_kernel_v34.py` | 102281 | 1786 | 0 | no | `bc037f135a1514b4c706d8ba1c728131bc5eaae08e49ecb95fd8da9086f26ca1` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v44.py` | 156496 | 2651 | 0 | no | `55f76f7a4c52da66a5908eb715fbf752af1ac32ce4b0f2dd176b9d09f378d69d` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v56.g` | 5875 | 33 | 0 | no | `8707b4dd0126d4c6f1b85dcc73f8cb7b093a958805f1a1d85508e516ff503cff` |
| external `../task851_v56.sh` | 6571 | 38 | 0 | no | `75875710e9ab50bd64ad537da76d5ae7d92e5c9f57a039990c7d2fe54ab52b62` |

The source-patch-info owner pins are v30 `126082` bytes / SHA
`e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d`, v40
`123232` bytes / SHA
`32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f`, v30
generated owner `365327` bytes / SHA
`eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14`, and
v40 generated owner `348399` bytes / SHA
`3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff`.
The archive pin was only reported, not opened: `841367330` bytes,
`2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7`.

## No-index diff accounting

Read-only `difflib.SequenceMatcher` accounting against the direct parent
owners:

| derivative | old lines | new lines | added | deleted | replace hunks | byte delta |
|---|---:|---:|---:|---:|---:|---:|
| v34 <- v31 | 1344 | 1786 | 456 | 14 | 10 | +22658 |
| v44 <- v41 | 1812 | 2651 | 861 | 22 | 15 | +50605 |
| v56 <- v55 | 32 | 33 | 10 | 9 | 4 | +142 |

No git, GHA, credentials, or archive operation was used.  No unrelated
hardening was added.

`A4_DIRECT_PRODUCTION_REPAIR_V9_IMPLEMENTED_AUDIT_REQUIRED`

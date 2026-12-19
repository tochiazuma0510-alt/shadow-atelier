# Luna reply 872 -- R07 actual P1 physical connection v5

## Scope and boundary

Implemented all five concrete Task866 release repairs in the four authorized
v5 outputs only. No GHA run, git operation, credential access, production
artifact, or production P1 consumption was performed. The accepted
unbuffered positioned-I/O kernel, O(B) resident pivot state, lower-first
recurrence, path-free resume, actual previous-checkpoint head, Linux RSS
measurement, and publication ordering are preserved.

All connection/grade2/A0/COMMON/cofinal/fake/Ihara/cross_checked claims remain
false; this is an implementation report requiring Sol's audit, not a verified
or production-completion claim.

## Repairs

1. The producer and public checker parse the exact genuine 40-file Task712
   roster with a descriptor regex, so `adj` is not split at its `a`. The roster
   is, for each character `a=0..3` and actor `t=0..3`,
   `T_fwd_a{a}_t{t}.jsonl` and `T_adj_a{a}_t{t}.jsonl`, together with
   `B_fwd_a{a}.jsonl` and `B_adj_a{a}.jsonl` for each character. Directional
   dimensions are enforced: T maps `36288 -> 36288`, B forward maps
   `36288 -> 48384`, and B adjoint maps `48384 -> 36288`; swapped directions
   or dimensions are rejected. The pinned Task712 v3 producer is included in
   the source identity (`sha256:7d6243901ef34b5c00e56e7be517beb8775fe83aedd277b23c4ed4fb29a72b84`,
   46179 bytes, 989 LF).

2. Complete pure-grade restriction validation now compares
   `Agg_le2(0,0,d2,0)|gr2 = sum_a B_a(d2[a])`, entry-by-entry and by traversing
   every source column. The producer reconstructs the expected restriction
   from the pinned Task712 source; the checker independently reconstructs the
   occurrence-side map and reaches the same public comparison route. The
   bounded reduced-dimension fixture traverses that production parser and
   comparator. Its rows-preserving, canonically resealed coefficient mutation
   is rejected with the exact label
   `task712_rows_preserving_resealed_mutation:entry`. The public checker
   selftest reports `complete_map_columns=145152` and
   `independent_source_replay=READY`.

3. The permanent duplicate fixture now has two identical lower offers: true
   rank one, forged claimed rank two, with coherent store lengths and receipts.
   The ordinary candidate validator rejects the impossible second registered
   lead/remainder with the exact label
   `candidate_unreduced_or_duplicate_lead`, rather than a store-length
   mismatch.

4. A permanent forged Task712 identity/manifest mutation is routed through the
   ordinary candidate validator, parallel to the forged-P1 mutation. Its exact
   rejection label is `candidate_manifest`.

5. After the final producer/checker/workflow bytes were frozen, all workflow
   and executable identity-envelope receipts were refreshed. The immutable
   source preflight covers the pinned Task712 producer and the two v5
   executables and passes on the exact files returned by this task.

## Bounded verification

The external-pycache compile passed, with the pycache outside the repository:

```text
python -m py_compile search/d972_r07_canonical_p1_physical_connection_v5.py search/check_d972_r07_canonical_p1_physical_connection_v5.py
external_pycache_compile=PASS path=%TEMP%/d972-r07-v5-pycache-final-872b
```

Both bounded selftests passed. The producer retained
`fresh_stage_owns_creation`, `pair_node0=1`, `pair_node3523=1`,
`checkpoint_rss=measured_nonzero`, `packed_kernel=preadv_reusable_uint8_lookup`,
and `resume=one_pass_cross_directory_byte_equal`. The checker reported
`positive_fixture=production_shaped_public_adapter_and_full_task712_restriction`,
`pair_calls=8`, `pair_node0=1`, `pair_node7=1`, `mutation_classes=15`, and the
three exact rejection labels above.

The actual callable benchmark reruns were bounded at 128 offers and 8,001
reductions:

```text
producer: 1.8474071999662556 s, 4330.934728491989 reductions/s,
          32469711-reduction envelope 7497.160090266658 s = 124.952668 min
checker:  1.852711699961219 s, 4318.534826636804 reductions/s,
          32469711-reduction envelope 7518.686847151542 s = 125.311447 min
```

With the retained 1.25 safety factor, the combined projection is
`312.830145` minutes, below the `330`-minute command cap and `360`-minute job
cap, leaving `17.169855` minutes to the command cap. This is capacity sizing
from bounded callable benchmarks, not a production run.

PyYAML loaded the workflow (`yaml_parse=PASS jobs=1 run_scalars=7`), and Git
Bash syntax checking passed every workflow `run:` scalar
(`bash_n=PASS scalars=7`).

## Final source receipts

All listed files are LF-only, have no CR bytes, and end with LF.

| file | bytes | SHA-256 | LF | CR | final LF |
| --- | ---: | --- | ---: | ---: | --- |
| `search/d972_r07_canonical_p1_physical_connection_v5.py` | 68162 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` | 689 | 0 | true |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` | 93450 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` | 1629 | 0 | true |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v5.yml` | 24517 | `cdc447950ae4fdeeb86edc285bbc65078b472839542e3535d1c41058bdca7468` | 335 | 0 | true |

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V5_IMPLEMENTED_AUDIT_REQUIRED
SAFE_TO_DISPATCH_GHA=no until independent Sol audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

# Luna reply 875 -- R07 actual P1 physical connection v6

## Scope and boundary

Repaired exactly the two fatal Task874 blockers in the three authorized v6
outputs. The v5 producer is unchanged and its frozen receipt is retained. No
GHA run, git operation, credential access, production artifact, or production
P1 consumption was performed. All connection/grade2/A0/COMMON/cofinal/fake/
Ihara/cross_checked/verified claims remain false.

## Repairs

1. The independent checker now defines and uses its own exact physical
   coordinate index:

   ```text
   ((((character * 2 + block) * 2 + component) * 6 + monomial) * 504) + psl
   ```

   `occurrence_records` uses this local function and does not import or call
   the producer. A fixed-layout bounded oracle is intentionally separate from
   that function. The ordinary
   `PhysicalSourceAdapter.__init__ -> validate_complete_task712_maps ->
   occurrence_records` path runs on a bounded production-shaped adapter and
   compares all four complete maps, traversing `4 * 36288 = 145152` source
   columns. The selftest also temporarily drifts the local index and requires
   rejection at `task712_complete_map_a0:entry`, so a missing or changed local
   calculation fails the regression. It reports
   `production_call_chain=PASS` and `physical_index_regression=PASS`.

   The v6 launch envelope keeps the v5 checker in `executable_files` because
   the unchanged v5 producer requires that exact two-file executable roster;
   the invoked v6 checker is additionally pinned in `source_files` and in the
   immutable preflight. This preserves producer compatibility while
   authenticating the v6 checker bytes.

2. The one stray indentation in `Prepare canonical launch and fresh/resume
   boundary` was removed. The exact parsed YAML heredoc body was extracted,
   compiled, and executed with bounded dependency-injected metadata; the
   generated v5 launch envelope has nine source receipts (including v6) and
   the producer-required v5 producer/v5 checker executable pair.

3. After freezing the checker and workflow, all affected checker/workflow
   receipts were refreshed. The unchanged v5 producer receipt remains exact,
   and the immutable-source preflight passes against all 11 final files.

## Bounded verification

External-pycache compilation passed outside the repository:

```text
python -m py_compile search/d972_r07_canonical_p1_physical_connection_v5.py search/check_d972_r07_canonical_p1_physical_connection_v6.py
external_pycache_compile=PASS
```

The unchanged producer selftest passed with
`fresh_stage_owns_creation`, `packed_kernel=preadv_reusable_uint8_lookup`,
`checkpoint_rss=measured_nonzero`, `resume=one_pass_cross_directory_byte_equal`,
`pair_node0=1`, and `pair_node3523=1`.

The v6 checker selftest passed:

```text
selftest=PASS production_call_chain=PASS physical_index_regression=PASS
complete_map_columns=145152 independent_source_replay=READY mutation_classes=15
task712_rows_preserving_resealed_mutation:entry
candidate_manifest
candidate_unreduced_or_duplicate_lead
```

Its bounded callable benchmark used 128 offers and 8,001 reductions:
`1.797848400019575` seconds, `4450.319615331796` reductions/second, and the
`32469711`-reduction envelope was `7296.04024127584` seconds. The unchanged
producer selftest likewise used 128 offers and 8,001 reductions at
`4416.252892411923` reductions/second. The existing bounded capacity envelope
and 330/360-minute caps are retained; this is not a production completion
claim.

PyYAML and Git Bash checks passed:

```text
yaml_parse=PASS jobs=1 run_scalars=7
bash_n=PASS scalars=7
embedded_python_extract=PASS compile=PASS execute=PASS bounded_metadata=PASS
immutable_source_preflight=PASS final_files=11 producer_v5_pin=PASS checker_v5_envelope_pin=PASS checker_v6_pin=PASS
```

## Final receipts

All listed files are LF-only, have no CR bytes, and end with LF.

| file | bytes | SHA-256 | LF | CR | final LF |
| --- | ---: | --- | ---: | ---: | --- |
| `search/d972_r07_canonical_p1_physical_connection_v5.py` (unchanged producer) | 68162 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` | 689 | 0 | true |
| `search/check_d972_r07_canonical_p1_physical_connection_v6.py` | 98787 | `c2f82d7fb68d765d585d3feda2e093f1b1b1d09a04d9a66c9f56239b5c895422` | 1735 | 0 | true |
| `search/check_d972_r07_canonical_p1_physical_connection_v5.py` (producer-required envelope pin) | 93450 | `9bffba99beefc9393246e15662fca84fc59cfdb7f40f9a105d5541a2e9d57744` | 1629 | 0 | true |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v6.yml` | 24898 | `255ba633b331245666cdf630d86241709abf511794e8511163a28f841270cf4f` | 339 | 0 | true |

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V6_IMPLEMENTED_AUDIT_REQUIRED
SAFE_TO_DISPATCH_GHA=no until a new Sol(max) audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

# D972 / IDX3 arithmetic v2 independent checker report

- terminal: `FINITE_INDEX3_CENSUS_CROSS_CHECKED_ARITHMETIC_SELECTION_BLOCKED_UNKNOWN`
- all checker assertions pass: `True`
- finite index-3 census cross-checked: `True`
- arithmetic payload cross-checked: `False`
- verified (Lean): `False`

## Frozen finite reconstruction

- group order: 972
- multiplication pairs closed: 944784
- `dim Hom(X,C3)`: 1
- normal index-3 kernels: 1
- epimorphisms `X -> S3`: 24
- distinct nonnormal index-3 subgroups: 12
- full two-component projection candidates: 6
- after exact m=17 complex conjugation: 2

## Fail-closed semantic findings

1. Index-three subgroups are not exhausted by kernels `X -> C3`; that only covers normal subgroups.
2. The datum's `d=1 => 324 impossible` canary is false: 12 nonnormal order-324 subgroups exist.
3. Complex conjugation is the m=17 empty-word row, not m=8.
4. Beta=2 conflicts with frozen P-K9U-1 beta=3 and needs an exact marked field certificate.
5. The proposed global C3/Kummer linkage is rejected by base-field and conjugation type.

## Immutable producer binding

- receipt SHA-256: `1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9` (249817 bytes)
- manifest SHA-256: `c87efd18ca3fe7c8870d302e687a1e6c2cd8aa261fa5b3774c2709fbc1946975` (1317 bytes)
- producer finite survivors: `['IDX3-NN-09', 'IDX3-NN-12']`
- checker finite survivors: `['idx3-14b3f9484ea74fb5124f1d45', 'idx3-3ef306f6bf8d3730655d8266']`
- repair (i)-(vi): `{'i': 'PARTIAL_FINITE_CENSUS', 'ii': 'MISSING_ARITHMETIC_COMPONENT_MARKING', 'iii': 'FINITE_CANDIDATES_COMPLETE_SELECTION_OPEN', 'iv': 'NOT_RUN', 'v': 'PASS_FOR_12_FINITE_CANDIDATES_ONLY', 'vi': 'BLOCKED_UNKNOWN'}`
- linkage gate: `FAIL_AS_STATED_BASE_FIELD_TYPE_MISMATCH`

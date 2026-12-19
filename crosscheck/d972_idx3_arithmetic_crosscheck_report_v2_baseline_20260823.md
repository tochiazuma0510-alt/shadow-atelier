# D972 / IDX3 arithmetic v2 independent checker report

- terminal: `CHECKER_READY_AWAITING_IMMUTABLE_RECEIPT_MANIFEST`
- all checker assertions pass: `True`
- finite index-3 census cross-checked: `False`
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

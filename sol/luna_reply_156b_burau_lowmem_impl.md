# Luna reply 156b — exact low-memory GF(5) Burau producer

Implemented only the authorized file:

- `search/d972_b4_burau_fiber_v3.py`

The producer represents each extension element as a 36-point roof
permutation together with five exact 4x4 matrices.  It never constructs the
`36+5*q^4` permutation action.  The derived subgroup is obtained by an exact
normal-closure loop from `[x,y]`; each iteration checks all generator
conjugates under `x`, `y`, and inverses.  Once the projected subgroup has the
independently computed order `367416` and is conjugation-closed, the tuple
subgroup is certified as `H'`.

For its exact kernel, the producer performs a complete finite
Reidemeister–Schreier traversal of the projected Cayley graph.  Every signed
generator edge yields a matrix-only Schreier relator; the kernel is then
enumerated exactly from those relators.  The receipt records the projected
section size, Schreier edge count, closure evidence, kernel generators and
all kernel elements.  Every one of the 972 frozen words is replayed to its
roof key, and each exact `H'` coset is scanned using direct 4x4 matrix A.18
defects.

Registered specializations are `(q,a)=(3,-1),(4,2),(5,2),(5,4)`, with GF(4)
arithmetic implemented explicitly.  A q5 full receipt is fail-closed until
both q3 and q4 calibration receipts report the frozen values:
`|H|=105815808`, `|H'|=2939328`, projected order `367416`, `|K|=8`, and 972
fibers of size 8 with one identity image defect each.  Statuses remain
candidate/UNKNOWN; resource stops are `UNKNOWN_RESOURCE`.

Lightweight validation performed:

```text
python -m py_compile search/d972_b4_burau_fiber_v3.py
python -B search/d972_b4_burau_fiber_v3.py --self-test
python -B search/d972_b4_burau_fiber_v3.py --help
```

Final producer SHA-256:

`60e50ea8b6fcaf2e0e6d42eca697e7c8e2ea358d41232ee6aeea852d8f29a0fb`

No full local q5 computation, GAP, workflow, commit, push, or dispatch was
performed.

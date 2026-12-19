# Luna reply 152 — k=8 full-Q/split lane v4

## Verdict

The old `8208` number is **not** a full `D972_TASK` universe. It is the
G9-side count from v3:

```text
C8       56
C4xC2   544
C2^3   6392
D8      224
Q8      992
total  8208
```

The missing part is the marked `B3/M` action. The PSL(2,8) factor can be
removed only after the split/centralizing argument; the marked S3 generators
`s1,s2` cannot be removed. They require the square, braid, conjugacy and
full marked-presentation checks.

v4 therefore does not label 8208 as complete and does not claim A or B.

## Versioned artifacts

- `search/check_d972_k8_extension_v4.py`
- `search/d972_k8_extension_v4.g`

The Python file is an independent finite planner/checker. The GAP file is a
GHA-only producer: it loads the frozen worker library without dispatching a
candidate, builds the actual marked full group `Q` and can call the worker's
`IsomorphismFpGroupByGenerators(Q,[s1,s2])` to produce the worker bridge. No
local GAP was run.

## First closed lane: split extensions

The v4 prefilter enumerates all small-kernel automorphism pairs `s1,s2` for
which

```text
x = s1^2 and y = s2^2 match an already enumerated G9 action pair,
s1*s2*s1 = s2*s1*s2,
```

and records all 64 marked lift pairs `(h1,h2)` for each action. The counts
are:

| kernel | full-Q action prefilter | split/lift candidates |
|---|---:|---:|
| C8 | 4 | 256 |
| C4xC2 | 8 | 512 |
| C2^3 | 568 | 36,352 |
| D8 | 8 | 512 |
| Q8 | 64 | 4,096 |
| **total** | **652** | **41,728** |

These are deterministic, zero-defect-first candidate records. Each record
binds the corrected SmallGroup kernel table, its `h_index`, the automorphism
pair index, `defect_index=0`, one of the 64 lift indices, the target count 972
and target digest. The table uses the corrected IDs
`C8=1, C4xC2=2, D8=3, Q8=4, C2^3=5`.

The G9-square/braid filter closes the split action factorization: the simple
PSL(2,8) factor is killed because its order is 504 while every `Aut(H)` has
order at most 168; the G9 action pair is already an exact homomorphism; and
the square plus braid equations kill the normal K9 kernel. Thus the split
lane is available before a worker q-relator receipt. The receipt is still
needed if these records are serialized as frozen-worker `D972_TASK`s, and an
explicit BQ permutation validation remains mandatory before terminal A. A
candidate's worker receipt must still pass exact order, kernel embedding,
marked generation, isolation and 972-fibre gates.

More explicitly, let `phi:B3 -> Aut(H)` send the marked braid generators to
the selected `s1,s2`. The square and braid equations make `phi` a braid-group
homomorphism. Its restriction to the pure subgroup sends the two marked
generators of the G9 quotient to `s1^2,s2^2`; the selected G9 action record is
an actual homomorphism, so the normal kernel `K9` is killed. Any map from the
simple PSL(2,8) factor is trivial (otherwise it is injective, contradicting
`504 > |Aut(H)|`). Therefore the pure restriction kills the full product
kernel and `phi` factors through the marked `Q=(G9 x PSL(2,8)) semidirect S3`.
The explicit BQ/GHA gate remains as the independent implementation check of
this factorization, not as an assumption hidden in the 8208 count.

## Fail-closed blockers

The checked frozen source
`search/certs/d972_b4_p2_magnus_input_v2_20260816.json` has SHA-256
`c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9` and 158
`all_relators`, but its alphabet is `+/-[1..6]`. Those are six-generator
Magnus relations, not the worker contract `q_relators` (158 nonempty words in
`+/-[1..2]`). v4 refuses to substitute them. Until the GHA receipt from
`d972_k8_extension_v4.g` is present, the worker bridge status is exactly:

```text
SPLIT_LANE_READY_EXPLICIT_BQ_WORKER_BRIDGE_PENDING
first_unclosed_radix = R0_WORKER_TWO_GENERATOR_RELATOR_BRIDGE
explicit_split_lane_ready = true
worker_task_ready = false
terminal_A_allowed = false
terminal_B_allowed = false
```

After R0, the remaining non-split work is recorded rather than hidden:

1. `R1_S4_H2_COBOUNDARY_TO_158_DEFECT`: exact `H^2(S4,H^N)` cocycle
   representatives and conversion to the 158 defect vector.
2. `R2_MARKED_INNER_GAUGE_ORBIT_QUOTIENT_D8_Q8`: exact inner-gauge/
   marked-isomorphism quotient for nonabelian cells.
3. `R3_SEMANTIC_M_NAMED_KERNEL_EQUALITY`: the semantic-M source and digest
   bridge are absent from the current repository contract.
4. `R4_OUTSIDE_648_LOSSLESS_LABEL`: the required lossless outside-648 label
   field is absent.

R1/R2 are not needed to *run* the split zero-defect lane once R0 is sealed.
They are needed for a complete non-split universe. Missing R3/R4 means even
a split zero fibre is not a terminal A certificate yet.

## Exact bindings and terminal policy

The receipt binds:

```text
Q order                 8,817,984
pure kernel order       1,469,664
q-relator count         158
target count            972
target digest           9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
frozen Magnus digest    12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e
```

The planner orders by `(h_index, aut_pair_index, defect_index,
lift_pair_index)` with zero defect first and uses balanced half-open shards.
A finite all-pass is explicitly `UNKNOWN_NOT_GLOBAL_B`; it is never B. A
terminal A requires an isolated zero fibre, exact settlement of all 972
keys, producer/checker agreement, semantic-M binding and the outside-648
lossless label.

## Self-test

Only Python static checks were run:

```text
python -B -m py_compile search/check_d972_k8_extension_v4.py
python search/check_d972_k8_extension_v4.py --self-test
D972_K8_EXTENSION_V4_STATIC_SELFTEST_PASS full_q=split_lane_ready tables=5 input_alphabet=6
```

No local GAP, workflow edit, commit, push or dispatch was performed.

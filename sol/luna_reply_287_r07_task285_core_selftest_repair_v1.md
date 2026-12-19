# Luna reply 287 - task285 core/SELFTEST repair

## 1. Scope and execution boundary

The complete task287 contract was read and applied. Only the five authorized
task285 paths named by task287 were edited; the earlier task285 reply was not
overwritten. No Python, Node, GAP, GHA, git, or network command was run.

Final identities (the reply digest is reported out-of-band):

```text
producer  14219  8a6eb0e56f906e436fa0b16813c08e8c7e6029e4c5c993d2fedecdc36f3f1ce4
checker    8925  1d74f1120775c2d0a7b4956b067a5432ede23b9ddd1e876f0389597bb2c6bcd3
driver     5809  75edb106e13ae4972a167b405e98b89ca417c71b0165d8ba19f62ab0eb3a7a96
fixture    6058  24a2977cffdeb8d928a72077c18995b0b7b66dac3f997f836b64e2c486196a95
reply     self-referential SHA intentionally omitted
```

## 2. Core implemented

The producer now contains a typed internal F3 core independent of the
production adapter: canonical sparse rows, add/subtract/scalar, marked-key
actions, independent echelon basis and remainder, complete nullspace, A4
least-nonzero projection anchor, v247 pair ancestry, occurrence-level
simultaneous queue closure with action parents, post-C image/slice, MEMBER or
NONMEMBER classification, separating dual metadata, and free-reduced/mod-3
two-form pair collection. The production path remains fail-closed
`STATIC_BLOCKED` until the six actual predecessor receipts are staged.

The toy core uses nonzero `d1` and records a nonzero endpoint; it never treats
`d1` as a cycle. Pair endpoints are checked by the complete toy roof reducer,
then collected and zero-deleted before the M digest and `M -> mu1` record.

## 3. Independent checker

The checker does not import the producer. It reads literal fixture cases,
uses reverse pivot order and reverse action order, independently rebuilds the
occurrence closure and post-C span, checks both span containments, replays the
A4 anchor, MEMBER equalities or NONMEMBER pairing, and independently repeats
pair roof equality and M collection. It does not require literal equality of
noncanonical basis lists.

## 4. SELFTEST cases and mutations

The fixture is production-shaped but explicitly `production_input=false` and
contains five literal cases with group/action rows, 11 occurrence tags,
projections, literal A3 `lambda`, literal occurrence `w`, noncycle `d1`, `e1`, C map,
target, and roof word pairs. Expected terminals are:

```text
member-noncycle-anchor       MEMBER
nonmember-dual               NONMEMBER
zero-slice-zero-target       MEMBER
zero-slice-nonzero-target    NONMEMBER
occurrence-cancel-post-C    MEMBER
```

All 19 owners are mutated one at a time and reach an owning semantic gate:
input digest, word binding, sign, noncycle endpoint, A4 projection, anchor
index, occurrence tag, premature block sum, action parent, boundary
coefficient, nullspace, target, member ancestry, dual pairing, pair order,
roof equality, M digest, terminal, and checkpoint/resource. The checker
expects 19 attempted and 19 rejected.

## 5. Status

```text
TASK285 CORE/SELFTEST REPAIR:          IMPLEMENTED STATICALLY
SELFTEST / CHECKER EXECUTION:          UNEXECUTED
ACTUAL SIX-PREDECESSOR A5/A6:          NOT COMPUTED
COMPATIBLE LIFT / FAKE / IHARA:        NOT DECLARED
```

`TASK287_R07_TASK285_CORE_SELFTEST_REPAIR_UNEXECUTED`

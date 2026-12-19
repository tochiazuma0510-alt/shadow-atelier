# Luna 162 — independent K2 total-fibre/type audit v1

Date: 2026-08-25.  Scope was limited to the numbered sections of the task.
No producer module was imported, executed, copied, or used as an oracle.
The 46,656-point execution was deliberately not run locally, per the task's
execution policy; only parse, self-tests, and small finite controls were run.

## 1. Question and status

The candidate's `216/108` result was not locally reproduced.  The independent
checker is ready for the parent-controlled GHA run, where it compares the
constructed roster against the historical expected constants *after* roster
construction.  The historical values are not used to select, repair, or
relabel any point.

## 2. Independence and frozen inputs

The checker is a fresh implementation of the right-action permutation law,
GF(8)/PSL(2,8), three dihedral factors, source-word traversal, Schreier
residual correction, reduction, derived membership, hexagons, charming, and
the exact abelian-kernel onto calculation.  It has no import/reference to
`d972_k2_total_fibre_roster_producer_v1/v2/v3.py`.

Every input used by the checker is byte/SHA256 pinned:

| input | bytes | SHA256 |
|---|---:|---|
| `search/certs/nf972_sourcemap_a_tuples_v2_20260804.json` | 43751 | `cfa1f3a917e2cd9d21ceaa7f77539633ccb22e8585da8b3248609008d0391801` |
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json` | 46928 | `1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656` |
| `ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json` | 62680 | `48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9` |
| `certificates/K36.v1.json` | 727834 | `feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719` |
| `crosscheck/verdicts/K36.v1.verdict.json` | 71093 | `4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b` |
| `certificates/K9.v1.json` | 173224 | `ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e` |
| `crosscheck/verdicts/K9.v1.verdict.json` | 20991 | `9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9` |
| `certificates/S4.v2.json` | 287984 | `c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d` |
| `crosscheck/verdicts/S4.psl.verdict.json` | 470 | `8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28` |
| `search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json` | 10559 | `94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d` |

The arithmetic receipt is itself a frozen negative input: its typed source
quotient has no elements, identity, inverse table, multiplication table, or
generators, and its finite subgroup has count zero.

## 3. Type audit

The independent audit gives the following commutative-square results.

| claimed square | result | concrete content |
|---|---|---|
| frozen `X` enumeration → row keys | PASS | `words.rows[0..971]`, exposed as `X0001..X0972`; exact tuple order agrees with the tuple certificate |
| row key reduction → roof key | PASS | source `G36→G9` is coordinate reduction; PSL is identity and C3 is forgotten |
| roof word replay → roof key | PASS | roof words are evaluated with `y=(-1,1)` modulo 9 |
| source word replay → source quotient | PASS | source words use `y=(+1,1)` in the G36 quotient |
| convention conjugacy → reduction | PASS | on each reflected coordinate, `phi_36` is conjugation by `r^17`; reduction is conjugation by `r^8`, and the square commutes |
| literal row 9 | PASS | row index 9 is read directly from the frozen word-key list, not relabelled |
| literal row 36 and pinned local roster | PASS | all 48 preregistered row-36 reductions and signed words agree with the pinned local receipt |
| K2 isolation → arithmetic lift | FAIL | an isolated K2 quotient/group table is not serialized in the frozen corpus |
| arithmetic 324 object → typed 972 rows | FAIL | no typed generator images/restriction maps/source table exist |

The first concrete failed map is the arithmetic map: the receipt explicitly
has `source_quotient.elements=[]`, `multiplication_table=[]`,
`generators=[]`, and `finite_subgroup.count=0`.  Therefore selecting 324 rows
from the 972 roof keys would be an untyped relabelling and is prohibited.

## 4. Independent checker and controls

Deliverables:

- [independent checker](../crosscheck/check_d972_k2_total_fibre_independent_v1.py) — 18,686 bytes, SHA256 `f75f981a98449a6d27546a7da367fde4bd88105ef167467b02ad5dbfd8fa22b7`;
- [GHA launcher](../search/d972_k2_total_fibre_independent_gha_v1.g) — 1,519 bytes, SHA256 `4304473f5731a96409adf736c037ce70c2ae30a1d4d30924d1e6aa0567f52e5a`.

The checker materializes every raw point and applies the fixed precedence

`exact_reduction → source_word_replay → charming_unit → charming_commutator → hexagon_h10 → hexagon_h11 → onto`.

Its full-run result includes raw/valid totals, complete reason histogram,
per-roof histogram, literal row-9 and row-36 rosters, raw and passing-roster
SHA256, coverage/uniqueness, and post-construction comparison with the
historical `216`, `{0:864,2:108}`, and two supplied digests.  It also carries
reduction, word-convention, charming-commutator, h11, and pentagon-mutant
fail-closed controls; pentagon is explicitly recorded as outside the K2 gate
set.

Local checks passed:

```text
python -B -m py_compile crosscheck/check_d972_k2_total_fibre_independent_v1.py
D972_K2_INDEPENDENT_SELFTEST_PASS pins=11 type_audit=PASS arithmetic_gate=BLOCKED mutants=4
SOURCE_SMALL_PASS 23328 1512
MAP_SMALL_PASS 23328 23328 504 504
COMPONENT_SMALL_PASS 69984
```

No full 46,656-point local run was performed.

## 5. Arithmetic 324 adjudication

```text
ARITHMETIC_324_PREMISE_NOT_AUTHENTICATED
```

This is not a cardinality contradiction.  The 324 premise has no typed
membership classifier or source quotient to transport through the squares,
so the independent checker cannot test 324 elements against the roof support.
No theorem is promoted or refuted from the candidate count.

## 6. Repository status

The deliverables are `candidate` implementation assets.  No result is
`cross_checked` until the parent dispatches the independent GHA run and the
rosters/digests agree.  Nothing here is `verified`; Lean has not checked a
finite certificate.

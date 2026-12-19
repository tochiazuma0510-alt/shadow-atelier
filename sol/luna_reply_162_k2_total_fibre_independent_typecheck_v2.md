# Luna 162 — independent K2 total-fibre/type audit v2

This is a versioned repair of v1.  The heavy 46,656-point execution was not
run locally.  Only AST/self-tests and small finite controls were run.

## Arithmetic v2 correction

The checker now pins and reads the v2 arithmetic receipt and its independent
cross-check report:

| input | bytes | SHA256 |
|---|---:|---|
| `search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json` | 249817 | `1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9` |
| `crosscheck/d972_idx3_arithmetic_crosscheck_report_v2_20260823.md` | 1752 | `223b5e769816d2ded1c683b0952791aacf114411c34b31b10cd04b9ab3b3f30e` |

The exact preserved terminal is:

```text
FINITE_INDEX3_CENSUS_CROSS_CHECKED_ARITHMETIC_SELECTION_BLOCKED_UNKNOWN
```

The v2 finite census is cross-checked: 13 index-3 subgroups, 12 nonnormal,
six component-surjective candidates, and two after the exact complex-
conjugation filter.  Arithmetic selection remains `BLOCKED_UNKNOWN`; no
arithmetic `A` row classifier or PR/Ihara image is present.  The final
adjudication is therefore:

```text
ARITHMETIC_324_PREMISE_NOT_AUTHENTICATED
```

This wording distinguishes a completed finite census from the still-missing
arithmetic marking and does not force a conclusion from the older v1 empty
receipt.

## Repaired type and isolation audit

The frozen preregistration and receipt contain a marked quotient and one
48-point row-36 local fibre.  They do not contain a total K2 element list,
K2 multiplication table, inverse map, or Sylow generators.  Consequently the
K2-isolation square is classified as `NOT_SERIALIZED`, not mathematical
`FAIL`.  The arithmetic selection square is independently `BLOCKED_UNKNOWN`
because its required marked Frobenius/base-field diagram is absent.

The two modulus-9 word conventions remain explicit: source evaluation uses
`y=(+1,1)` and roof-word authentication uses `y=(-1,1)`.  The coordinate
conjugacy is conjugation by `r^17` modulo 36, reducing to conjugation by
`r^8` modulo 9; it commutes with coordinate reduction.  Rows 9 and 36 are
literal zero-based word-key rows; row 36 additionally agrees with the pinned
48-point local receipt.

## Normalized roster comparison

The historical producer SHA values are treated as opaque and are not compared
to the independent roster hashes: the producer's record serialization and
ordering have not been authenticated as identical.  After construction, v2
creates the producer-independent normalized key

```text
(target_index_zero_based, m, G36_tuple, PSL_tuple, C3_coordinate,
 {exact_reduction, source_word_replay, charming_unit,
  charming_commutator, hexagon_h10, hexagon_h11, onto})
```

and hashes the complete and passing normalized rosters.  Raw count,
per-roof valid-count histogram, coverage, and uniqueness remain comparable
mathematical quantities; the historical 216/108 claim is not used to alter
the enumeration.

Every serialized record now stores the target PSL tuple in `source_pair_m_f`,
then asserts replay of its signed word to the serialized G36 and PSL values.

## Fail-closed controls

The v2 self-test executes controls for source reduction, both y conventions,
derived/commutator membership, and h11.  The pentagon is recorded only as a
scope canary because it is outside the B3/K2 gate set; no fake pentagon
rejection is claimed.

```text
python -B -m py_compile crosscheck/check_d972_k2_total_fibre_independent_v2.py
D972_K2_INDEPENDENT_V2_SELFTEST_PASS arithmetic=BLOCKED_UNKNOWN controls=PASS pentagon_scope=OUTSIDE_B3_K2_GATE_SET
```

## Versioned deliverables

- [checker](../crosscheck/check_d972_k2_total_fibre_independent_v2.py), 8543 bytes, SHA256 `18a46193f06cd8f4f96562e2ae809006ff745024570f199978c66e36cabcd6b3`;
- [GHA launcher](../search/d972_k2_total_fibre_independent_gha_v2.g), 4706 bytes, SHA256 `c61cde9c0818065973f9c58b1c465286cede46a0d63d773dfc129fb5e7f51e19`.

The launcher pins the v2 checker, v2 arithmetic receipt/report, all immutable
finite inputs (including the v1 arithmetic input required by the inherited
finite evaluator), rejects pre-existing output/log paths, emits full logs on
failure, and applies exact-one terminal plus JSON schema/status/count and
coverage gates.  No git, GHA, or credential operation was performed.

Status remains `candidate`; it is not `cross_checked` or `verified` until the
parent-controlled independent GHA run and Lean certificate stages occur.

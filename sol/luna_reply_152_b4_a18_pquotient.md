# B4/158: finite p=3 separation of the raw A.18 relators

## Result

The immutable v2 receipt from run `31956732848` was bound by artifact
`9266157301` and receipt SHA256
`3f0b220c8dee87b6313bc7d3e4889d87610b0109e92b562db481fc2eba774d01`.
The independent checker reconstructs the canonical current-`rho`
presentation and all raw A.18 rows; it does not trust a producer-side A.18
bad-count field.

For both class 2 and class 3, all 5056 canonical raw-RS relators evaluate to
the identity, while 47 of the 140 raw A.18 rows are nonidentity.  Thus this
finite quotient proves the exact finite separation

```text
L_A18 is not a subset of L_rho.
```

In particular, the two normal closures are not equal.  This is a result for
the fixed 158 presentation and is not, by itself, a global B4-B or Ihara
non-surjectivity theorem.

## Frozen replay constants

```text
source_sha256       c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
relator_sha256      12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e
raw_rs_sha256       29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e
norm_rs_sha256      f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8
a18_f6_sha256       1f0cacaa20ab8474245f30568469de807b5877b2ca7dd0d6668c9b8956750722
a18_rs_sha256       69051cb81bbda5859e98b9f7fe63b785072c3bd0a01d5e042c310fb8e1b37685
c9_functional_sha   6550f0530b14a2abf95b5bd36ab69c1e21df22a9f44c04debbc971014c7c451f
```

The raw RS presentation has 161 generators and 5056 relators.  The norm
ledger has 972 rows.  The raw A.18 ledger has 28 seeds times 5 substitutions,
namely 140 rows.

## Common witness

The first defect in both quotient classes is:

```text
map       = 12,3,4
map_index = 3
seed      = 5
row_index = 61       # (3 - 1) * 28 + 5
bad_count = 47
```

Its raw-161 Schreier word is:

```text
[37,29,-161,-1,-101,-40,-29,-37,40,101,1,-111,-97,-40,-29,-37,
 -101,-147,-157,-1,40,101,1,-111,-97,-40,-29,-37,-101,-147,-157,-1]
```

The receipt PC-coordinate image has 20 entries (positions 2 and 12 are 1,
with a trailing zero).  The class-2 power/conjugate contract gives
`C9^10`: there are twenty relative-order-3 PC generators,
`g_i^3 = g_(i+10)` for `i=1,...,10`, and all conjugates are trivial.  From a
161-generator image `v`, the checker derives

```text
c_i(v) = v_i + 3*v_(i+10) mod 9.
```

The complete 161-by-10 functional has SHA256
`6550f0530b14a2abf95b5bd36ab69c1e21df22a9f44c04debbc971014c7c451f`.
It sends every canonical RS relator to zero and sends row 61 to

```text
[0,4,0,0,0,0,0,0,0,0] in C9^10.
```

The same row and count are independently obtained from class 3.

## Independent checker

`search/check_d972_b4_a18_pquotient_v1.py` is standalone and does not import
or execute the GAP producer.  It:

1. reconstructs the frozen 158 relators, regular `C2^5` transversal, raw
   161/5056 Schreier presentation, and all 972 norm rows;
2. reconstructs the 140 A.18 rows and checks their F6/RS digests;
3. authenticates the receipt byte SHA, schema, all source/basis digests, PC
   power/conjugate contract, and all 161 quotient-generator images;
4. independently evaluates all 5056 canonical rows and all 140 A.18 rows;
5. derives and hashes the C9 functional from the authenticated power
   relations, including the row-61 `[0,4,...]` check.

An optional `raw_a18` field in a derived receipt is checked against the
replay, but the original v2 receipt does not need to carry such a self-asserted
field.

Checks run without local GAP:

```text
python -m py_compile search/check_d972_b4_a18_pquotient_v1.py  PASS
python search/check_d972_b4_a18_pquotient_v1.py --selftest       PASS
python search/check_d972_b4_a18_pquotient_v1.py --receipt <run-v2-receipt>
  status = A18_NORMAL_CLOSURE_NONCONTAINMENT_CROSSCHECKED
  class 2: 140 rows, bad_count 47
  class 3: 140 rows, bad_count 47
```

Checker SHA256:
`db861fdd94a88a9bb5d5b4e6b0ecde81ce93e620a48fad9cfa274c2ddc1f251f`

## Scope of the terminal

This witness establishes only the displayed finite noncontainment direction.
It must not be promoted automatically to all B4 refinements, global B4-B, or
an Ihara counterexample; those require the separate typed roof/core/refinement
bridge.

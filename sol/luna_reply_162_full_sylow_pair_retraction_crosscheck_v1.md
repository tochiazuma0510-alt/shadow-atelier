# Luna 162: full-Sylow pair-retraction independent cross-check v1

Date: 2026-08-25
Role: Luna / independent finite-table checker
Evidence grade: cross-checked (not Lean-verified)

## 1. Verdict

The three new counts in
`sol/luna_reply_162_full_sylow_relative_structure_v1.md` agree with an
independent reconstruction from the frozen 972-row law.

| claim | source count | independent count | verdict |
|---|---:|---:|---|
| `Hom(P,<row36>)` | 27 | 27 | `PASS` |
| homomorphisms fixing `row36` | 0 | 0 | `PASS` |
| A9 pair retractions | 0 | 0 | `PASS` |
| A12 pair retractions | 0 | 0 | `PASS` |

The last two zeros do not reuse either candidate's propagation logic.  They
follow from the independently stronger result that **no** homomorphism
`P -> <row36>` fixes `row36`; adding either the A9 or A12 condition can only
take a subset of the empty set.

Terminal: `FULL_SYLOW_PAIR_RETRACTION_CROSSCHECK_PASS`.

## 2. Independent structural output

With zero-based frozen row identifiers,

```text
P = <row1,row9,row656>
|P| = 243

|P'| = 9
P' rows = [0,4,7,27,31,34,54,58,61]

P/P' ~= C3 x C3 x C3
|P/P'| = 27

row36^3 = row27
row27 in P' = true
row36 in P' = false
order(row36 P') = 3
```

The independently reconstructed roof cycle is

```text
[0,36,72,27,63,18,54,9,45]
```

and has order 9.

## 3. Why the counts are forced

Put `R=<row36> ~= C9`.  Every homomorphism to the abelian group `R` factors
through the independently obtained abelianization

```text
P_ab = P/P' ~= C3^3.
```

Consequently

```text
|Hom(P,R)| = |Hom(C3^3,C9)| = |C9[3]|^3 = 3^3 = 27.
```

Every such homomorphism has image in `C9[3]=R^3={row0,row27,row54}`.  Since
`row36` has order 9 in `R`, none can satisfy `r(row36)=row36`.  Hence

```text
#{r:P->R : r|_R=id_R} = 0,
```

and both further pair conditions `r(H_A9)<=R^3` and `r(H_A12)<=R^3` also have
count zero.  In fact, before imposing `r|_R=id_R`, all 27 homomorphisms already
map all of `P`, and therefore either `H`, into `R^3`.

The full image-exponent histogram for `row36`, where exponent `j` denotes
`row36^j` in the target `R`, was

```text
{0:9, 1:0, 2:0, 3:9, 4:0, 5:0, 6:9, 7:0, 8:0}.
```

## 4. Independence from the source helper

The checker loaded only

```text
search/certs/d972_b4_word_key_artifact_v1_20260816.json
```

It did **not** import `search/d972_idx3_arithmetic_producer_v2.py`, its
`FrozenX` class, the source report's homomorphism search, or its image
propagation routine.  It also did not consume a serialized count from the
index-3 receipt.

The checker independently implemented the frozen right-action permutation
arithmetic and the registered row product

```text
m12 = (2*m1*m2 + m1 + m2) mod 18,
g12 = Phi'_(m1,g1)(g2) * g1,
x |-> x^(2*m1+1),
y |-> g1*y^(2*m1+1)*g1^-1.
```

It then performed the following table checks.

1. Materialize the sorted 243-element closure of rows `[1,9,656]`.
2. Build all `243^2=59,049` products as a Cayley table.
3. Check both Latin-square conditions and all
   `243^3=14,348,907` associativity triples.
4. Form `P'` from all 59,049 table commutators and close them under the table.
5. Build the complete 27-element quotient table and determine that every
   nonidentity quotient element has order 3.
6. Choose three independent quotient classes, enumerate all `3^3=27` maps to
   the 3-torsion of `C9`, and check every map against all 729 quotient products
   and all 59,049 original `P` products.

Thus the second computation is a complete Cayley-table/abelianization check,
not a second copy of generator-image propagation.

## 5. Reproduction pins and table digests

```text
input bytes = 176474
input SHA-256 = 564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
internal frozen_tuple_sha256 =
  32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
internal canonical_bytes_sha256 =
  283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930

sorted P-row roster SHA-256 =
  5337f2d00dafe6a02c12f8cd5c694ede5b31592c5b61178ad4640bf70be37bc9
Cayley-table SHA-256 =
  02b53ac7b725f4a4340b7b5cbb0efcf1b229521cb4e7fa12ba0a76d171dfe851
```

The roster digest is over the ASCII decimal row identifiers in sorted order,
joined by commas with no terminal newline.  The table digest is over the
243 rows in that same order, each entry written as its original frozen row
identifier; commas separate columns and semicolons separate rows, with no
terminal newline.

The executed checker was a read-only standalone `python -B -` program.  Its
terminal numerical block was:

```text
P_order 243
latin True associative_exhaustive True
derived_order 9
derived_rows [0, 4, 7, 27, 31, 34, 54, 58, 61]
row36_cubed 27
row36_cubed_in_derived True
row36_in_derived False
abelianization_order 27
abelianization_invariants [3, 3, 3]
row36_abelianization_order 3
Hom_P_to_R 27
Hom_fixing_row36 0
A9_pair_retractions 0
A12_pair_retractions 0
CROSSCHECK_PASS
```

No GAP, GHA, git, repository write other than this report, or heavy structure
identification was used.

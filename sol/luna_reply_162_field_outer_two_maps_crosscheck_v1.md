# Luna 162: field-outer two-map independent cross-check v1

Date: 2026-08-25  
Role: Luna / standalone finite-table checker  
Evidence grade: `CROSSCHECKED` (not Lean-verified)

## Verdict

`P0` and the two explicitly registered maps were independently replayed from
the frozen word-key artifact.  The Cayley table, alpha action, both target
homomorphisms, and both return conditions pass.  This is only a finite
possibility/cross-check; it makes no actual A.18 or K2-class claim.

| check | result |
|---|---:|
| `|P0|`, `P0=<row1,row9,row656>` | `243` |
| P0 Cayley products materialized | `243^2 = 59,049` |
| alpha automorphism equations | `59,049/59,049 PASS` |
| `phi_A` product equations | `59,049/59,049 PASS` |
| `phi_A` return equations | `243/243 PASS` |
| `phi_B` product equations | `59,049/59,049 PASS` |
| `phi_B` return equations | `243/243 PASS` |

Terminal: `FIELD_OUTER_TWO_MAPS_CROSSCHECK_PASS`.

## Frozen input and conventions

Only this input was loaded:

```text
search/certs/d972_b4_word_key_artifact_v1_20260816.json
bytes = 176474
SHA-256 = 564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
schema = d972-b4-word-key-artifact/v1
count = 972
frozen_tuple_sha256 = 32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
canonical_bytes_sha256 = 283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
```

The checker independently decoded each row's dihedral and PSL permutation
key, evaluated the stored word, and used the registered frozen law

```text
u = 2*m1+1
m12 = (2*m1*m2 + m1 + m2) mod 18
g12 = Phi'_(m1,g1)(g2) * g1,
Phi'(x)=x^u,  Phi'(y)=g1*y^u*g1^-1.
```

The P0 roster is the sorted closure of zero-based frozen row identifiers
`[1,9,656]`.  The target is

```text
T4 = <a,b | a^9=b^3=1, b*a*b^-1=a^4>,
(i,j) = a^i*b^j,
(i,j)*(k,l) = (i + 4^j*k mod 9, j+l mod 3),
ID(i,j) = 3*i+j.
```

Return uses `c=row891`, `c^-1=row891`,
`alpha(p)=c*p*c^-1`, and target reflection
`sigma(i,j)=(-i mod 9,j)`.

## Independent structural pins

```text
P roster SHA-256       = 5337f2d00dafe6a02c12f8cd5c694ede5b31592c5b61178ad4640bf70be37bc9
P Cayley-table SHA-256 = 02b53ac7b725f4a4340b7b5cbb0efcf1b229521cb4e7fa12ba0a76d171dfe851
alpha roster SHA-256   = 3e736c825529cd3bef1dc69376d03949482c276b47a6dc41edf303ea715b304e
```

The table serialization is the sorted P-row order, with original frozen row
IDs comma-separated within rows and semicolon-separated between rows, with no
terminal newline.  The alpha serialization is the comma-separated original
row IDs `alpha(sorted_P_rows)`, also with no terminal newline.  The derived
subgroup reconstructed from all table commutators has rows

```text
[0,4,7,27,31,34,54,58,61].
```

## The two explicit maps

Map values were reconstructed from the three registered generator images by
a deterministic Cayley-BFS over P0 (including inverse generator edges), then
replayed against every table product.  Map SHA values below are SHA-256 of
compact JSON for the 243 target IDs in sorted P-row order, no newline.

### `phi_A`

```text
generator images [row1,row9,row656] = (0,3,2)
phi_A(row36) = 12 = (4,0) = a^4
order(phi_A(row36)) = 9
phi_A(P') = {0,9,18} = {(0,0),(3,0),(6,0)} = <a^3>
|phi_A(P0)| = 27
map SHA-256 = 95fd576fe1fa67e2f990d4f6b602c6052c75f38d15a24f4758410c823fe32723
```

All `59,049` product equations and all `243` equations
`phi_A(alpha(p))=sigma(phi_A(p))` passed.

### `phi_B`

```text
generator images [row1,row9,row656] = (0,9,0)
phi_B(row36) = 9 = (3,0) = a^3
order(phi_B(row36)) = 3
phi_B(P') = {0}
|phi_B(P0)| = 3
map SHA-256 = 0f5c08d870ad2597b55e25f14b697c21cf4f0bc7c46f6457b132b9d2ce8ee5e4
```

All `59,049` product equations and all `243` equations
`phi_B(alpha(p))=sigma(phi_B(p))` passed.

## Independence and scope boundary

The standalone checker imported no producer, `FrozenX`, prior Luna checker,
hom-search routine, or serialized map output.  It used no GAP, GHA, git,
credentials, Lean, or heavy full run; scratch code was placed in TEMP.  The
result establishes only the stated finite P0/T4 map and return replays.  It
does not identify these maps with an actual A.18 typed record, arithmetic
candidate, or K2 class.

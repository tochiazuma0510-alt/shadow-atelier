# Luna 162: field-outer full-pair return addendum v1

Date: 2026-08-25
Role: Luna / finite linear-algebra implementation
Grade: `CANDIDATE_INDEPENDENT_CHECKER_PASS`; `cross_checked=false`;
`verified=false`

## 1. Scope and terminal results

This is a versioned addendum to
`sol/luna_reply_162_field_outer_full_pair_profile_v1.md`.  The earlier report
and v81 were not modified.  The coefficient module, the two explicit maps,
the two index-three subgroups, and every basis convention are unchanged.

The return involution was induced on every term of the LHS seven-term
segment, including inversion on `Q=P0/H0=C3`.  For both `H_A9` and `H_A12`,
the four surrounding terms have the following exact sign dimensions:

| term | total | return `+` | return `-` |
|---|---:|---:|---:|
| `A=H^1(H,V)^Q` | 10 | 4 | 6 |
| `B=H^2(Q,V^H)` | 6 | 3 | 3 |
| `D=H^1(Q,H^1(H,V))` | 10 | 5 | 5 |
| `E=H^3(Q,V^H)` | 6 | 3 | 3 |

Consequently, before evaluating either transgression, return-equivariance
alone gives the strict bounds

```text
2 <= dim K^2(P0,H;V)^+ <= 8,
2 <= dim K^2(P0,H;V)^- <= 8.
```

An additional five-term computation determines the left transgression rank:

```text
rank(d2_left)^+ = 0,
rank(d2_left)^- = 1.
```

Thus the stronger current bounds, for each of A9 and A12, are

```text
5 <= dim K^2(P0,H;V)^+ <= 8,
4 <= dim K^2(P0,H;V)^- <= 7,
9 <= dim K^2(P0,H;V)   <= 15.
```

The right transgression remains `UNKNOWN`; therefore these are bounds, not
exact dimensions.

The typed comparison with

```text
R=<row36> ~= C9,  D=<row36^3>=<row27> ~= C3
```

also closes at candidate grade.  The induced restriction is

```text
K^2(P0,H;V) -> K^2(R,D;V): image dimension = 0
```

for both A9 and A12.  In particular, its image does not contain the
one-dimensional return-even cyclic line.  This statement concerns only the
frozen constructed module and does not assert an actual A.18 occurrence.

Terminal:
`FIELD_OUTER_FULL_PAIR_LHS_RETURN_AND_CYCLIC_RESTRICTION_INDEPENDENT_PASS`.

## 2. Normalized-bar and return conventions

Write `Q={1,q,q^2}` and let `U` be the matrix of `q` on a coefficient
module `M`.  Normalized degree-`n` cochains were stored only on tuples in
`{q,q^2}^n`.  The inhomogeneous differential was implemented literally as

```text
(df)(g1,...,g(n+1))
 = g1 f(g2,...,g(n+1))
   + sum_i (-1)^i f(...,gi*g(i+1),...)
   + (-1)^(n+1) f(g1,...,gn),
```

with a normalized value set to zero whenever an argument is the identity.
All arithmetic is over `F3`.

The return on `Q` is not the identity.  Frozen conjugation by `row891`
induces

```text
alpha_Q(q)=q^-1.
```

If `S_M U S_M=U^-1`, the degree-`n` cochain return used here is

```text
(R_n f)(q^i1,...,q^in)
  = S_M f(q^-i1,...,q^-in).
```

For every coefficient module and every required degree, the checker asserted

```text
R_n^2 = 1,
R_(n+1) * d_n = d_n * R_n,
S_M * U * S_M = U^-1.
```

For `H^1(H,V)`, the coefficient return was first induced from cocycles by

```text
(Rz)(h)=S_V z(alpha(h)).
```

For `D=<row27>`, where return inverts the generator `h=row27`, the generator
value is therefore transformed by `-S_V*h^-1`; this inversion factor was
included before quotienting by coboundaries.

Because the return has order two and the coefficient characteristic is
three, all exact spaces split as direct sums of their `+` and `-`
eigenspaces.  The signwise dimension formula is therefore

```text
dim K^sign
 = dim B^sign - rank(d2_left)^sign
   + dim D^sign - rank(d2_right)^sign.
```

The dimensions in Section 1 give, without knowing either map,

```text
0 <= rank(d2_left)^sign  <= 3,
0 <= rank(d2_right)^sign <= 3,
```

and hence the unconditional candidate lower bound `dim K^sign >= 2`.

## 3. Exact left-transgression ranks from the five-term kernel

The checker independently formed generator-cocycle spaces for all of `P0`,
using the three generators `[row1,row9,row656]` and all 243 Cayley-table
elements.  It obtained

```text
dim Z^1(P0,V) = 58,
dim B^1(P0,V) = 43,
dim H^1(P0,V) = 15,
return on H^1(P0,V): plus=7, minus=8.
```

For each H candidate, restriction to the three frozen H generators and
reduction modulo `B^1(H,V)` has image

```text
dim im[H^1(P0,V) -> H^1(H,V)^Q] = 9,
return on the image: plus=4, minus=5.
```

Its kernel has dimension six and signs `(3,3)`.  This exactly matches the
separately built normalized-bar group `H^1(Q,V^H)`, including signs.  It is
the inflation-kernel canary in the five-term sequence.

Exactness gives

```text
ker(d2_left) = im[H^1(P0,V) -> H^1(H,V)^Q].
```

Subtracting `(4,5)` from the source signs `(4,6)` gives left ranks `(0,1)`.
The right ranks are still only bounded by `0..3` in each sign.  Hence

```text
dim K^+ = 8 - rank(d2_right)^+ in [5,8],
dim K^- = 7 - rank(d2_right)^- in [4,7].
```

No numerical value was assigned to the uncomputed right transgression.

## 4. Typed cyclic-pair comparison

For the same 49-dimensional `V`, put `g=rho(row36)` and
`h=g^3=rho(row27)`.  The target extension is

```text
1 -> D=<row27> -> R=<row36> -> Q=C3 -> 1.
```

The cyclic coefficient data are

```text
dim V^D       = 21,
dim H^1(D,V)  = 14.
```

The complete target LHS sign profile is

| target term | total | `+` | `-` |
|---|---:|---:|---:|
| `H^1(D,V)^Q` | 6 | 3 | 3 |
| `H^2(Q,V^D)` | 0 | 0 | 0 |
| `H^1(Q,H^1(D,V))` | 2 | 1 | 1 |
| `H^3(Q,V^D)` | 0 | 0 | 0 |

Thus `V^D` is free over `F3[Q]`, and the target relative group has only its
`E_infinity^(1,1)` filtration piece.  Independently, the direct cyclic
formula

```text
(ker(g-1) intersect (g-1)^6 V) / (g-1)^8 V
```

gave dimension two with signs `(1,1)`, agreeing exactly with the target LHS
calculation.

Next, restriction of H-cocycles to `D` was induced on

```text
H^1(Q,H^1(H,V)) -> H^1(Q,H^1(D,V)).
```

The coefficient map was checked to intertwine both `Q` and return.  After
normalized-bar cocycle reduction, the induced matrix is the exact `2x10`
zero matrix for A9 and for A12.  Therefore its map on `E_infinity^(1,1)` is
zero.  Naturality preserves the LHS filtration; the target's other relative
filtration piece is already zero.  It follows that the total relative
restriction map has zero image.

This conclusion does not require the unknown source `d2_right`.  It also
does not construct, classify, or claim an actual A.18 chief occurrence.

## 5. Matrix and finite-record hashes

Matrices are serialized as compact JSON arrays of their `F3` entries in row
order, with no newline, before SHA-256.

### Shared source LHS matrices

| record | shape | SHA-256 |
|---|---:|---|
| basis of `H^1(H,V)^Q` | `15x10` | `ad62af6e6d1e7f733e73a4a805578834a21d051c6f28cb5d3074295be01ceee5` |
| return on `H^1(H,V)^Q` | `10x10` | `7fe8cb420df640cd595bb93c53d8a9b180a6dd0dd2d33c9c949511c7cfb41ecd` |
| `d1` for `H^2(Q,V^H)` | `24x12` | `28c584884f747bc75c6e95abf50f5f6b2a61b0a00539af5c71b8b88182bde8c1` |
| `d2` for `H^2(Q,V^H)` | `48x24` | `17a531b35f71d915ee8a4f4a7f01d030a3820a55412f540cba5e2a70b89fd5f9` |
| cochain return in degree 2 on `V^H` | `24x24` | `f9dc17cac8f570adb762cb66c13fc800b168919c26c802b4997313b9cfe9f797` |
| return on `H^2(Q,V^H)` | `6x6` | `64397e58cda0b569de1acf7fde633cde60ce40c6228d9c6fcd731c8c17a4a28c` |
| `d2` for `H^3(Q,V^H)` | `48x24` | `17a531b35f71d915ee8a4f4a7f01d030a3820a55412f540cba5e2a70b89fd5f9` |
| `d3` for `H^3(Q,V^H)` | `96x48` | `9c03b156325b59d81f39e4b625aaa7220176c387d91116733dd291aa0362dd20` |
| cochain return in degree 3 on `V^H` | `48x48` | `79bfe7accd74fc71a4be850dbd5c6a65fddd8fff2b21dd8c2d49851b652b6a88` |
| return on `H^3(Q,V^H)` | `6x6` | `a5947ceb10200850adb340a299ce973fe5a166089de6a88609c9a33332938fb2` |

For `H^1(Q,H^1(H,V))`, the degree-zero and degree-one differentials are
separate for the two Q matrices:

| candidate | `d0` SHA-256 | `d1` SHA-256 |
|---|---|---|
| A9 | `c92ba0bd7cb4676a85bfb95e2dc41b13cb46017aba6a3cc07d9a65141b2232ff` | `3a0784ac5280f43076e69d98b88a37feaf3d72b2dc1a6bc7a718a618f8e78347` |
| A12 | `c3227f0e8305ca594f66fb5c266ae78b2a5d383292193850a094de0af079ab5d` | `407a8e336ed714f97e85a809a9ac6c4ca159ecbcb64be2903e82137f92cb18d2` |

Their degree-one cochain return and induced cohomology return agree:

```text
cochain return SHA-256 =
  8a90763739c55f7e8e4bea4d8be0a8689f8b89a2eca676da9e9f24e528973175
cohomology return SHA-256 =
  3dde01990338b96bb75d96636d1218ccc8d3e313f9506f92e51ec9df781da80a
```

### Five-term and cyclic-comparison records

```text
P0 Z1 basis SHA-256 =
  dbde79b603b4ec25b1d784b023e4e881ced614c30b84632b04ba0641db87a31b
P0 B1 basis SHA-256 =
  953f69cadec2e684956d12bba5320c56e3ca7304200be47b9c1d3618c0de847d
P0 H1 lift SHA-256 =
  e455b6ee22ba7ec155a5517300d54be57c0fa62e07ce52a09827c2c07dc15112
return on P0 H1 SHA-256 =
  30e0c4493d5fcc1d58f4db1bdef4379ade3bab787b124bb717b042f6f60d9b92
```

The left-restriction quotient records are separate:

| candidate | quotient restriction | invariant image basis | return on image |
|---|---|---|---|
| A9 | `0ca84f582e1170b16ab95e99137325e173846228c17fc54614c223265e8eb3f1` | `1777fc8169f3e44851a9e86a4049958b9fd87ac05f5e2cd685383293eb161e8d` | `14895ac1161ab6db530c71ed56ea0bf9950aebc9b6711ced1b4c83c177bd0314` |
| A12 | `0816d3b4356dbc6238b304b2e3e4f047f45635c21f3fd45c7703313c3513d3ab` | `b61ba89933ce1956e4b65055993d0ecda19c3a1a46dd03504bab7a6369630aa5` | `b361583d20c370a56477ad1dfd87284efc11161d7238d259c938000d500f2b1a` |

Cyclic-pair hashes:

```text
Q on V^D                  1df8b1519ed5e8c24bc38dd43c7d404b9d04e5dd5343b42b9d1582e4a9227441
return on V^D             ed8742a7b511e8659e458b2595dcacbe60d04f3e39c62da4c35b215ee488daf5
Q on H1(D,V)              dbaa4774879da604afaad5cd86183ad9d9edcd049305ebd9ad59842e51589a54
return on H1(D,V)         09d8917028df07bc4ddaa0b1e8a4f2980ddd30f0a433aa11bf681138f3980d72
direct cyclic K basis     ffc6a02a5ccb21c13f8bc3aaade023b8bdae7cfa32f93857e2ebc03170b8b17c
return on direct cyclic K cb67ee98feb047511ec6ca50e24988cdea0dd9aa9c3819b4a7cd63f8883fa8af
```

The `H^1(H,V)->H^1(D,V)` coefficient map has SHA-256
`12a14ae7678341649088ffba3fd7bf200e572544ecc869919860a758514f4e8c`.
For both H candidates, its induced `2x10` matrix on `E2^(1,1)` is exactly
zero, with SHA-256
`fc07f241636499d99853e39bb74fe50040f37932094fc82166fbedcf43ecf743`.

## 6. Inputs, method, and grade limits

| input | bytes | SHA-256 |
|---|---:|---|
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `sol/luna_reply_162_field_outer_full_pair_profile_v1.md` | 8993 | `dbe5620e54294b718e1758624f61a4400e8ae8183201bcac10e446d7b516df25` |
| `sol/proof_r07_mixed_strip_and_full_sylow_relative_gate_v81.md` (contract consulted; current-at-write pin) | 26375 | `e1746fe9e6e0fce0048349dd1c8c2ba9c6f89f6f2d7ee48d227dcbddf2b8888a` |

The ephemeral independent runner had 14313 bytes and SHA-256
`215efb0f0a859b52c7d74255c1885dbc800618d3646d79304bf8e229e5c61282`.
It was invoked as

```powershell
python -B "$env:TEMP\luna162_lhs_return_addendum.py"
```

The runner imported no repository producer, GAP helper, HAP resolution, or
cohomology package.  It rebuilt the frozen P0 Cayley table, explicit module
matrices, generator cocycles, normalized Q-bar complexes, return maps, and
all quotient coordinates using its own `F3` RREF.  The Cayley-table hash was

```text
02b53ac7b725f4a4340b7b5cbb0efcf1b229521cb4e7fa12ba0a76d171dfe851.
```

The full computation was replayed repeatedly with identical dimensions and
hashes, but every replay used the same implementation.  It is therefore an
independent-checker candidate, not a cross-check.  No Lean certificate was
produced.  Exact source `d2_right` ranks and exact source `K^2_+/-`
dimensions remain `UNKNOWN`.  No GAP, GHA, git, Lean, or repository write
other than this addendum was used.

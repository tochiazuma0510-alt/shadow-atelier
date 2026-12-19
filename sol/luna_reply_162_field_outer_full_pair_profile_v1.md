# Luna 162: field-outer full-pair profile v1

Date: 2026-08-25
Role: Luna / finite linear-algebra implementation
Grade: `CANDIDATE_INDEPENDENT_CHECKER_PASS`; `cross_checked=false`;
`verified=false`

## 1. Scope and principal result

This computation instantiates only the frozen finite module suggested by the
two explicit maps `phi_A,phi_B`.  It does **not** assert that an actual A.18
chief occurrence carries this module, and it does not discharge
`P0-A18-TYPED`.

Let

```text
P0 = <row1,row9,row656>, |P0|=243,
H_A9  = <row4,row10,row326>, |H_A9|=81,
H_A12 = <row4,row11,row326>, |H_A12|=81,
Q = P0/H ~= C3, represented by q=row36.
```

For both H candidates, the complete finite output is identical at the level
of dimensions and Jordan multiplicities:

| module | dimension | rank(q-1) | rank(q-1)^2 | Jordan blocks | free over F3[C3]? |
|---|---:|---:|---:|---|---|
| `V^H` | 6 | 0 | 0 | `J1^6` | no |
| `H^1(H,V)` | 15 | 5 | 0 | `J1^5 + J2^5` | no |

Thus the v81 freeness sufficient condition does not fire for either A9 or
A12.  This failure is not a zero/nonzero verdict for an actual A.18
obstruction.

Terminal: `FIELD_OUTER_FULL_PAIR_FREENESS_PROFILE_INDEPENDENT_PASS`.

## 2. Frozen action convention

The target is

```text
T = 9:3 = <a,b | a^9=b^3=1, b*a*b^-1=a^4>.
```

For `a^i b^j=(i,j)`, its canonical nine-point action on `Z/9` is

```text
(i,j): x |-> i + 4^j*x mod 9.
```

The explicit P0 maps are the lex-first witnesses from the preceding report:

```text
             row1   row9   row656
phi_A          1      a      b^2
phi_B          1      a^3    1
```

The characteristic-three permutation heart is

```text
W = augmentation(F3^9) / constants, dim W=7.
```

The frozen basis is `u_i=e_i-e_8` for `i=0,...,6`, after eliminating `u_7`
with `u_0+...+u_7=0`.  The coefficient module is

```text
V = W(phi_A) tensor W(phi_B), dim V=49,
```

with tensor basis `u_i tensor u_j` indexed by `7*i+j`.

The return reflection is the nine-point permutation `s:x|->-x`; on V it is
`S=s_W tensor s_W`.  The checker replayed

```text
S^2=1,
S*rho(p)*S^-1 = rho(c_infty*p*c_infty^-1)
```

for all 243 elements of P0.

## 3. A9 profile

```text
dim V^H_A9 = 6
Q on V^H_A9: J1^6
rank(q-1)=0, rank(q-1)^2=0
return eigenspaces on V^H_A9: plus=3, minus=3

dim Z^1(H_A9,V) = 58
dim B^1(H_A9,V) = 43
dim H^1(H_A9,V) = 15
Q on H^1(H_A9,V): J1^5 + J2^5
rank(q-1)=5, rank(q-1)^2=0
return eigenspaces on H^1(H_A9,V): plus=7, minus=8
```

The coboundary dimension independently matches
`49-dim(V^H_A9)=43`.

## 4. A12 profile

```text
dim V^H_A12 = 6
Q on V^H_A12: J1^6
rank(q-1)=0, rank(q-1)^2=0
return eigenspaces on V^H_A12: plus=3, minus=3

dim Z^1(H_A12,V) = 58
dim B^1(H_A12,V) = 43
dim H^1(H_A12,V) = 15
Q on H^1(H_A12,V): J1^5 + J2^5
rank(q-1)=5, rank(q-1)^2=0
return eigenspaces on H^1(H_A12,V): plus=7, minus=8
```

The A9 and A12 H-actions give the same invariant, cocycle, coboundary, and
chosen cohomology-lift matrices in this module.  Their induced Q matrices on
`H^1` are not byte-identical, but have the same Jordan profile; their separate
hashes are recorded below.

## 5. Cyclic mixed canary

For `g=rho(row36)` and `J=g-1`, the v78/v81 cyclic spaces are

```text
N = ker(J) intersect J^6 V, dim N=3,
B = J^8 V,                 dim B=1,
K=N/B,                     dim K=2,
K^+(V,S)=K^S,              dim K^+=1.
```

Thus the expected mixed cyclic `K^+` dimension-one canary passes.  This is
only the cyclic screen; the nonfree full-pair profile above is the strictly
larger datum.

## 6. Seven-term status

The computed Jordan blocks determine the four groups surrounding the relative
kernel in v81 equation (4.3):

```text
dim H^1(H,V)^Q             = 10,
dim H^2(Q,V^H)             = 6,
dim H^1(Q,H^1(H,V))        = 10,
dim H^3(Q,V^H)             = 6.
```

This follows from the cyclic characteristic-three differentials
`q-1=N` and `1+q+q^2=N^2`: each `J1` or `J2` contributes one dimension in
positive cohomology, while a free `J3` contributes zero.

The two LHS transgression matrices were not materialized in this run.
Consequently

```text
rank d2_left  = UNKNOWN,
rank d2_right = UNKNOWN,
dim K^2(P0,H;V) = UNKNOWN
```

for both candidates.  Pure dimension bookkeeping in the exact seven-term
segment gives the constraint

```text
dim K^2(P0,H;V) = 16 - rank(d2_left) - rank(d2_right),
```

and each displayed d2 has a six-dimensional target.  Hence the frozen module
pair is constrained by

```text
4 <= dim K^2(P0,H;V) <= 16.
```

The exact dimension remains unknown because the two ranks were not computed;
this report does not substitute guessed ranks.  Even the resulting positive
lower bound belongs only to this constructed finite module pair and is not
promoted to an actual A.18 residual class.

## 7. Independent finite method

The executable imported no repository producer or cohomology helper.

1. It reconstructed the frozen 243-by-243 P0 Cayley table from the 972-row
   word/key artifact.
2. It reconstructed both explicit maps from their three generator images and
   formed all 243 matrices on V.
3. For each H, it used three H generators and deterministic Cayley-BFS normal
   forms.  A cocycle is determined by 147 coordinates, its values on the three
   generators.
4. Every one of the 243 generator edges supplied the equations
   `z(hg)=z(h)+rho(h)z(g)`.  F3 RREF gave `dim Z1=58`.
5. Generator coboundaries gave `dim B1=43`; a deterministic complement gave
   the 15-dimensional H1 basis.
6. Conjugation by row36 and by row891 was applied to the cocycle matrices,
   then reduced modulo coboundaries.  The induced Q matrices cube to 1, the
   return matrices square to 1, and the checker replayed `S*q*S=q^-1` on both
   `V^H` and H1.

This is a single independent implementation.  The new H1 and Jordan numbers
therefore remain candidate/independent-checker grade, not cross-checked and
not Lean-verified.

## 8. Input pins

| input | bytes | SHA-256 |
|---|---:|---|
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `sol/luna_reply_162_p_to_9by3_return_profile_v1.md` | 8342 | `581f5014b6e979cc1007f64ceeece6df79f205452da1626c5e55b1253f137901` |
| `sol/luna_reply_162_full_sylow_relative_structure_v1.md` | 7483 | `da867875c35e123cacf424f0a3f1bfc6c8789ba07da37aece84717dbd35990d5` |
| `sol/proof_r07_mixed_strip_and_full_sylow_relative_gate_v81.md` | 22684 | `fff0bc710946cc90c6f7cf62d503ba9a6dca55fb80429763638ef27f0cff13bb` |

Additional frozen identities:

```text
P0 Cayley-table SHA-256 =
  02b53ac7b725f4a4340b7b5cbb0efcf1b229521cb4e7fa12ba0a76d171dfe851
phi_A map SHA-256 =
  95fd576fe1fa67e2f990d4f6b602c6052c75f38d15a24f4758410c823fe32723
phi_B map SHA-256 =
  0f5c08d870ad2597b55e25f14b697c21cf4f0bc7c46f6457b132b9d2ce8ee5e4
H_A9 row-roster SHA-256 =
  a3644d2c058bb531966c6ceceea299c97593a1d5f6c3c97faa97c5dab5e4c49b
H_A12 row-roster SHA-256 =
  6d3b602b7cedc0ea4847fbffd14b23aee3c6c50c8822e33b4b87f93d4f07c1e4
```

## 9. Matrix SHA-256 manifest

Every matrix below is serialized as compact JSON of its F3 entries in row
order, with no newline.

### Global action matrices

| matrix | shape | SHA-256 |
|---|---:|---|
| heart `a` | `7x7` | `1b7bd7a432644c5f4d9b00f6e8546b98bc6d036dddedb588ba4c9c548ff02e46` |
| heart `b` | `7x7` | `40b5f87b75b14c9fbc5fc133ef9eaad7a39f3f62c3b957cb29a0b31fb35b3746` |
| heart return `s` | `7x7` | `fe71cdf9394476f329e06cede237ab32885fd68d524cf45fd8dad3910d581f4c` |
| all P0 action matrices | `243x49x49` | `45dc5b9f9fa945ed6782873c9745b6ac95584de20636ce2a1135435882b57c22` |
| P0 generator action matrices | `3x49x49` | `d2aa87885de4bb24527d1ea295a76164f43ab6b888498444ac6c9500cd2f26d9` |
| row36 action | `49x49` | `80fb27092e45623b78647618daeee7548d50bbfe9e3be32d7546ba946c718403` |
| V return `S` | `49x49` | `3efc509c9199e92f58eb91fb763c6dbdb6b8183c720dae1108e171023ddaa7ce` |

### A9 cohomology matrices

| matrix | SHA-256 |
|---|---|
| invariant basis | `6c503221ea15ff8135f161422ecdd54f65555b031400e0eba01e483202193e34` |
| cocycle relation matrix | `cc520a112d2bac817785fa824e7b8e1eb3686df0c1b4d234e66b399b83d6b241` |
| Z1 basis | `f834ca5116121dcc689bbd07ab3f60f56561e2fd29df624ca4ac3e3e37658e68` |
| B1 basis | `afb6dea5b8cdd598f0c029d41a90ab1fe35968aa3aec356006e20622c8e9cc59` |
| H1 lift basis | `16f4e21a4f1863a82848b828c80530c3e60f8383b35d0760f4503d8ccee14b3b` |
| Q on invariants | `2b409f046a322801272d87a822f47d3e27ff1a7dc96203a1f4e63b64434c2579` |
| Q on H1 | `3fa1cdf925eea7a49c1df3c167f6455b190a91528ff96fa05306ffe5e781d31d` |
| return on invariants | `a5947ceb10200850adb340a299ce973fe5a166089de6a88609c9a33332938fb2` |
| return on H1 | `0a8aa8a3aedac0f2c2c6c5967e2ac1c829c23d3509a25fbeaa49440f710e8cf4` |

### A12 cohomology matrices

All hashes are the same as A9 except the induced Q matrix on H1:

```text
Q on H1 SHA-256 =
  c5c3beaa841585fb919bd8ed1adb625f37fb267fd678607ae2ee05a0da5e63c1
```

No GAP, GHA, git, Lean, or repository write other than this report was used.

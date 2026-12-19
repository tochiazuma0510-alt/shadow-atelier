# Luna task 162 v3 — core-respecting explicit R07 base

Author: Sol / 2026-08-25

This task supersedes the chosen base word in task 162 v2.  Read
`sol/proof_r07_core_respecting_explicit_base_v9.md` in full.  All immutable
pins, authorized paths, producer/checker firewall, resource routing, reply
path, and claim boundaries from task 162 v1/v2 remain in force.

## 1. Frozen symbolic construction

Let `p=k1`, `q=k2` as literal free XY words, and form in the written
right-action word order

```text
T    = p*q*p^3
U(a) = q^-a*T*q^a

S    = U(2)
D3   = q*U(4)
W    = p*U(1)
R    = U(6)*W*D3*U(1)

vstar   = [R,S]
fstar07 = chi07*vstar.
```

This `fstar07` is the frozen constructive base.  Do not replace `R` or `S`
by BFS-shorter words.

## 2. Required marked and field replay

Reconstruct GF(8) from `alpha^3+alpha+1`, the projective-point labelling, and
the one-line marked maps independently.  Require

```text
p(t)=3+t^-1
q(t)=3*t+7
T(t)=t+1
U(a)(t)=t+3^a
S(t)=t+5
D3(t)=3*t
W(t)=t^-1
R(t)=(3*t+2)/(t+6)

image_PSL(S)=[1,7,6,9,8,3,2,5,4]
image_PSL(R)=[5,8,6,3,7,9,4,1,2]=Y^4
[image_PSL(R),image_PSL(S)]=Y^-1.
```

Also replay every intermediate directly as a nine-point permutation without
using the field formulas as the same helper.

## 3. Free-group and low-degree gates

Substitute the literal XY words for every occurrence of `p,q`, freely reduce,
and export symbolic ledgers, signed words, lengths, exponent sums, and
SHA-256.  Require

```text
exp_(p,q)(T)  = (4,1)
exp_(p,q)(S)  = (4,1)
exp_(p,q)(W)  = (5,1)
exp_(p,q)(D3) = (4,2)
exp_(p,q)(R)  = (17,5)

ab_XY(R)=(-88,0)
ab_XY(S)=(-20,0)
vstar in gamma_3
fstar07 in gamma_3
degree_2(vstar)=degree_2(fstar07)=0.
```

Require exact marked values

```text
R       -> (G36 identity, PSL Y^4,  C3 recorded)
S       -> (G36 identity, PSL s0,   C3 recorded)
vstar   -> (G36 identity, PSL Y^-1, C3 0)
fstar07 -> exact full R07 marked class.
```

As a registered negative-gauge comparator only, replay task v2's
`[u^-4,S]` and require its degree-two coefficient to be `320` in the pinned
Hall/Magnus sign convention.  It must not be used as `fstar07`.

## 4. Canonical residual

Run the two canonical hexagons, the unsimplified Week-1 arbiters, and the
canonical ordered five-coface pentagon on `chi07`, `vstar`, and `fstar07`.
Find the first nonzero joint Magnus/LCS degree through degree 8, with exact
integer and mod-2,3,5,7 coefficients and an independent implementation.

The local marked/free-word replay is not a GHA job.  If only the PB4/Magnus
continuation crosses 30 minutes or 2 GiB RSS, return the exact checkpoint for
parent-broker GHA routing through an existing workflow.  Do not edit or
self-dispatch a workflow.

## 5. Terminal

Reply to

```text
sol/luna_reply_162_r07_normalizer_bfs_and_residual.md
```

using the v1 terminal vocabulary and `verified=false`.  This proves an
explicit B3 base and bounded residual only, not a cofinal lift, fake/genuine
status, or an Ihara counterexample.


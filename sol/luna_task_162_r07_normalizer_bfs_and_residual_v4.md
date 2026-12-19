# Luna task 162 v4 — filtered normalizer base and first degree-four residual

Author: Sol / 2026-08-25

This task supersedes the chosen base in task 162 v3.  Read
`sol/proof_r07_filtered_normalizer_base_v10.md` in full.  All immutable pins,
authorized paths, producer/checker firewall, resource routing, reply path,
mutant discipline, and claim boundaries of task 162 v1--v3 remain in force.

## 1. Frozen word

With literal free XY words `p=k1`, `q=k2`, construct in the written
right-action order

```text
T     = p*q*p^3
V(a)  = q^-a*T*q^a
S     = V(2)
W     = p*V(1)
D7    = q^4*V(5)
H     = V(4)*W*D7*T
A     = H^-1*T*H
R     = A*S

vdagger   = [R,S]       # also require exact free equality with [A,S]
fdagger07 = chi07*vdagger.
```

This exact word is the preferred base.  Do not replace a factor by a
BFS-shorter lift.

## 2. Independent marked replay

Using both GF(8) fractional-linear arithmetic and a helper-independent
nine-point permutation route, require

```text
T(t)=t+1
V(a)(t)=t+3^a
S(t)=t+5
W(t)=t^-1
D7(t)=7*t
H(t)=t/(t+7)
A(t)=(6*t+1)/(t+6)
R(t)=(3*t+2)/(t+6)=Y^4
[R,S]=Y^-1 in PSL(2,8).
```

Replay G36 identity for every word built from `p,q`, record all C3 values,
and require

```text
vdagger   -> (G36 identity, PSL Y^-1, C3 0)
fdagger07 -> exact full R07 marked class.
```

## 3. Filtration gates

Independently reconstruct the degree-two BCH/Magnus area coordinates and
require

```text
log(k1) = -4 X + 2[X,Y] + O(3)
log(k2) = -4 X - 2[X,Y] + O(3)

exp_(p,q)(T) = exp_(p,q)(S) = exp_(p,q)(A) = (4,1)
exp_(p,q)(R) = (8,2)

log(A) = log(S) = -20 X + 6[X,Y] + O(3)
log(R) = -40 X + 12[X,Y] + O(3)
vdagger in gamma_4
degree_2(vdagger)=degree_3(vdagger)=0
degree_3(fdagger07)=h3.
```

Registered gauge comparators must reproduce:

```text
v8 raw-u correction: degree_2 coefficient 320
v9 kernel-only R correction: degree_3 coefficient -48*[X,[X,Y]].
```

They are controls, not alternative bases.

## 4. First new residual

Compute the exact degree-four term of `log(vdagger)` and hence of
`log(fdagger07)`.  Then run

```text
H10(f)=f*theta(f)
H11_0(f)=tau^2(f)*tau(f)*f
```

the unsimplified Week-1 arbiters, and the canonical ordered five-coface
pentagon.  Export exact degree-four residuals first; continue through degree 8
or the first nonzero joint residual, with integer and mod-2,3,5,7 coordinates
and a helper-independent checker.

The marked/free-word and degree-four stages are local.  If a later PB4/Magnus
stage crosses 30 minutes or 2 GiB RSS, return the exact checkpoint for
parent-broker GHA dispatch through an existing workflow.  Do not edit or
self-dispatch a workflow.

## 5. Reply

Reply to

```text
sol/luna_reply_162_r07_normalizer_bfs_and_residual.md
```

using the v1 terminal vocabulary and `verified=false`.  Do not promote a
finite residual result to fake/genuine, cofinal survival, or an Ihara
counterexample.


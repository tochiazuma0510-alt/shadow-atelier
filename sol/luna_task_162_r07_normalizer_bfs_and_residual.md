# Luna task 162 — R07 normalizer BFS, explicit word, and canonical residual

Author: Sol / 2026-08-25

## 0. Role, scope, and reply

Read `AGENTS.md`,
`sol/proof_r07_cofinal_branch_attempt_v6.md`, and
`sol/proof_r07_explicit_normalizer_lift_v7.md` in full before acting.

This is a deliberately small local calculation.  The group has 504 states,
so do not use GHA for §§1--4.  If the later residual expansion exceeds 30
minutes or 2 GiB RSS, stop with an exact checkpoint and resource estimate;
the parent broker will decide whether to commit/push/dispatch it to GHA.  Do
not modify a workflow file, invoke es7ops, or perform git operations.

Authorized new implementation/certificate paths are:

```text
search/d972_r07_normalizer_lift_v1.py
crosscheck/check_d972_r07_normalizer_lift_v1.py
search/certs/d972_r07_normalizer_lift_v1_20260825.json
crosscheck/verdicts/d972_r07_normalizer_lift_v1_20260825.json
sol/luna_reply_162_r07_normalizer_bfs_and_residual.md
```

Reply to the last path.

## 1. Immutable pins and conventions

Pin and hash before parsing:

```text
search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json
bytes 46928
SHA256 1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656

ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json
bytes 62680
SHA256 48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9
```

Use the paper conventions

```text
[a,b]=a*b*a^-1*b^-1
z=y^-1*x^-1
GAP/right action: i^(left*right)=(i^left)^right
1=x, 2=y, negative sign=inverse
```

Reconstruct all permutation operations from the immutable one-line marked
maps.  Do not import the old producer's permutation/word helper.

## 2. Required paper calibrations

Independently require

```text
Y  = [2,6,7,5,8,4,1,9,3]
s0 = [1,7,6,9,8,3,2,5,4]
s0^2 = identity
s0*Y*s0 = Y^-1
[Y^4,s0] = Y^-1
```

Reconstruct

```text
chi07 = [x,y]*[y,z]^-1
u      = chi07^-1 * raw_R07
```

and require exact marked values

```text
chi07 -> (G36 [[4,0],[32,0],[0,0]], PSL Y, C3 0)
u     -> (G36 identity, PSL Y^-1, C3 0).
```

Also require raw R07 abelianization `(-8,-4)`, `chi07` abelianization `(0,0)`,
and every final normalized word asserted to be a commutator word to have
abelianization `(0,0)`.

## 3. Canonical one-target BFS

Use the pinned G36-kernel words

```text
k1 = [-1, 2,-1,-1,-2,-1]
k2 = [-1,-2,-1,-1, 2,-1]
```

and independently require their residual images and closure:

```text
k1 -> ([5,1,4,8,7,6,3,2,9], 1) in PSL(2,8) x C3
k2 -> ([1,9,6,3,4,2,5,8,7], 1) in PSL(2,8) x C3
PSL projection closure = 504
joint closure = 1512.
```

Run a right-Cayley BFS in PSL with step order

```text
k1, k1^-1, k2, k2^-1
```

and export the first signed `k1,k2` word reaching `s0`.  Substitute the exact
free XY words, freely reduce, and call the result `S`.  Export BFS index,
distance, predecessor ledger digest, symbolic word, XY word, lengths, and
SHA-256.

Registered mutants must reject left-action multiplication, reversed step
order, target `Y*s0`, target `s0*Y`, and either altered kernel word.  A mutant
may reach another element but must not reproduce the frozen canonical word
and all anchors.

## 4. Explicit normalized R07 word

Construct and freely reduce

```text
R        = u^-4
v        = [R,S]
ftilde07 = chi07*v
```

Require

```text
R -> (G36 identity, PSL Y^4, arbitrary/check-recorded C3=0)
S -> (G36 identity, PSL s0, recorded C3)
v -> (G36 identity, PSL Y^-1, C3 0)
ftilde07 -> exact R07 full marked class
abelianization(v) = abelianization(ftilde07) = (0,0)
chi07^-1*ftilde07 freely equals v.
```

Export every lossless signed word, freely reduced length, SHA-256, and marked
coordinate.  Replay the exact raw R07 row hash and target row identifier.

## 5. Canonical residual handoff

For `chi07`, `v`, and `ftilde07`, compute:

```text
H10(f)   = f*theta(f)
H11_0(f) = tau^2(f)*tau(f)*f
theta(x)=y, theta(y)=x
tau(x)=y, tau(y)=y^-1*x^-1
```

and the canonical ordered five-coface pentagon of task 161 v3.  Export exact
reduced residual words and the first nonzero Magnus/LCS degree through degree
8.  Replay the unsimplified Week-1 (3.3),(3.4) equations as a separate arbiter.
If all rows are blind through degree 8, report that exact bounded result; do
not call the residual an identity.

This task does not enumerate a typed B4 fibre.  Its output is the immutable
base word and residual input for that next task.

## 6. Independent checker and claim boundary

The checker receives only the immutable input pins and the completed producer
receipt.  It must reconstruct the group, BFS, substitutions, free reductions,
marked evaluations, and truncated Magnus arithmetic without importing the
producer source/helper.  Record bytes/SHA-256, commands, runtime, peak RSS,
all mutant outcomes, and the producer/checker firewall.

Permitted conclusions:

- a concrete literal commutator representative of the R07 K2 class;
- its exact canonical residuals and first detected degree through the stated
  bound;
- an exact local resource stop.

Forbidden: fake/genuine, all-prime, cofinal, 648-wide, B4-A/B4-B, or Ihara
counterexample.

End with `verified=false` and exactly one terminal:

```text
R07_NORMALIZER_WORD_AND_RESIDUAL_CROSS_CHECKED
R07_NORMALIZER_WORD_CROSS_CHECKED__RESIDUAL_RESOURCE_STOP
R07_NORMALIZER_FAIL_CLOSED_MARKED_OR_CONVENTION_MISMATCH
```

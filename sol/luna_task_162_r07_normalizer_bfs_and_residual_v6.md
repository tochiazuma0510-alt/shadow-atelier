# Luna task 162 v6 — R07 degree-five joint correction

Author: Sol / 2026-08-25

This task supersedes task 162 v5.  Read
`sol/proof_r07_class4_pentagon_and_degree5_gauge_v12.md` and its dependency
v11 in full.  All immutable marked pins, right-action conventions,
producer/checker separation, mutation gates, resource routing, and reply path
from task 162 v1--v5 remain in force.

## 1. Class-four calibration is now preregistered PASS

The paper prediction is

```text
f07c4 = chi07*[Ahat,S]
two canonical hexagons: zero through degree 4
canonical ordered five-coface pentagon: zero through degree 4
first possible joint residual: degree 5.
```

Independently replay all three assertions.  A nonzero ordered-pentagon
degree-four coordinate is now `CALIBRATION_FAILED / INTEGRITY_STOP`, not a
negative R07 result: report the first mismatching convention, coface, or
filtration map and stop promotion.

Do not import the HS depth table as a computed value.  Reconstruct the exact
ordered word and collect it independently.

## 2. Frozen one-parameter family

For integer `b`, construct literal words in the written order

```text
Hb = p^(7*(4*b+1)) * q^(7*b) * H0
Ab = Hb^-1 * T * Hb
fb = chi07 * [Ab,S].
```

Require, independently,

```text
p^7 = q^7 = identity in the pinned PSL(2,8)
Hb has the same PSL and G36 conjugation action as H0
ledger(Hb) = (24+28*b, 8+7*b)
e-4*f+8 = 0
[Ab,S] in gamma_5
fb = chi07 mod gamma_5
fb has the exact full marked R07 image.
```

Use symbolic `b` through degree five if the collector supports it.  Otherwise
first prove from the truncated BCH formulas that every requested coordinate
has polynomial degree at most four in `b`; then evaluate
`b=-2,-1,0,1,2`, interpolate each coordinate over `Q`, and require the
out-of-sample value `b=3` to agree before using the interpolation.  Sampling
without the degree bound is not a certificate.

## 3. Degree-five joint system

Pin an explicit Hall/Lyndon basis of `gr_5(F2)` of rank 6 and an independent
basis of `gr_5(K(0,5))` of rank 54.  For every registered `b`, output the
exact rational and integral collected coordinates of

```text
beta_theta_5(b)
beta_tau_5(b)
beta_pent_5(b)
F5(b) = degree_5(log fb).
```

Reconstruct, rather than import, the three blocks

```text
1 + theta_*
1 + tau_* + tau_*^2
nu_5 * j = (1+rho_*+...+rho_*^4) * j
```

and the joint matrix `D5`.  Check directly that multiplying by a degree-five
word changes the residual by `D5` and changes no degree at most four.

Over `Q`, independently require the paper calibration

```text
rank(1+theta_*) = 3
rank(1+tau_*+tau_*^2) = 2
rank(stacked two-hexagon map) = 4
rank(D5) = 5
nullity(D5) = 1.
```

The first four values follow from the `S3` decomposition
`L_5(V)=1+sgn+2*standard`; the final rank is independently pinned by
E-DIM5/6 (`dim S5=1`) and its semidirect-model replay.  These are
characteristic-zero gates.  Record,
but do not mislabel as calibration failures, the expected rank degeneracies
in characteristics 2, 3, or 5.

The existing
`search/d972_b4_magnus_ideal_shard_v1.py` /
`search/check_d972_b4_magnus_ideal_v1.py` pair may supply reusable truncated
word-algebra plumbing.  Its archived degree-five `ALLPASS_UNKNOWN` receipt is
over a different six-generator presented quotient, characteristic two, and
the old 972 roof universe.  Import **no value or verdict** from that receipt;
new inputs, rational/integral bases, literal `fb`, and the three canonical
rows are mandatory.

First solve

```text
D5*C = -beta5(b)
```

over `Q` and `Z`.  Report rank, Smith invariants, a particular solution when
one exists, and a complete left-cokernel obstruction when it does not.
Preregister `Q-CONSISTENT` as the standard prounipotent-integration
prediction; an inconsistency is a convention/dictionary audit trigger before
it is interpreted as a branch obstruction.  Integral or exact-kernel-lattice
inconsistency remains a legitimate branch-family result.

## 4. Exact finite-target correction lattice

The final correction must lie in

```text
L5(q) = image((gamma_5(F2) intersect ker(q_K2)) -> gr_5(F2)).
```

Do not replace `L5(q)` by the unrestricted rank-six lattice.  Compute a
certified sublattice/basis or construct an exact kernel word for the required
class.  At minimum, verify the exponent-of-target inclusion

```text
E * gr_5(F2) <= L5(q)
```

as a calibration; it is not automatically the full lattice.

Solve the complete lattice equation at `b=0`.  If a solution class `C0`
exists, the frozen `b` family may be used to rewrite it as
`C_b=C0-Delta_b` and obtain a shorter literal word.  Among successfully
replayed decompositions choose the canonical one by

```text
minimum |b|; then b>=0; then minimum l1 Hall coordinate;
then lexicographic Hall coordinate.
```

Construct the literal free word `c5`, set `f07c5=fb*c5`, and independently
replay

```text
same exact marked R07 image
all relation defects in gamma_6
all degrees <=4 unchanged
degree-5 joint defect zero.
```

Also require the gauge-covariance identity.  With `f0=f(b=0)`, set

```text
db = f0^-1 * fb
Delta_b = degree_5(db).
```

Check exactly

```text
db in gamma_5 intersect ker(q_K2)
beta5(b) = beta5(0) + D5*Delta_b.
```

Thus `b` supplies explicit elements of `L5(q)` but does not change the
cokernel obstruction class.  Solve the full-lattice problem once at `b=0`;
use `b` only to shorten or simplify a positive literal correction.  If the
**full** `L5(q)` is certified and the equation is inconsistent, report
`FIXED_CLASS4_NODE_DEAD_AT_DEGREE5`.  If only a displayed gauge span or a
certified proper sublattice was searched, report
`REGISTERED_SUBLATTICE_NO_SOLUTION / UNKNOWN`.  Neither terminal proves the
entire R07 typed fibre empty without class-four component coverage.

## 5. Continuation and resources

On a degree-five PASS, continue the same compatible word through degrees
6--8 or the first nonzero unsolved joint residual.  Every new correction must
lie in the corresponding exact finite-target kernel lattice and in
`gamma_r`, so earlier degrees remain immutable.

Use the existing E-DIM results only as homogeneous rank calibrations:

```text
degree r        5   6   7   8
rank gr_r(F2)   6   9  18  30
nullity D_r     1   0   1   1
rank D_r        5   9  17  29
```

Reconstruct the matrices for the present convention.  In particular, a
consistent degree-six affine system has a unique rational solution.  Do not
import any affine residual or word from E-DIM; that campaign measured only
homogeneous kernels.

The marked replay and degree-five calculation run locally.  If a later
PB4/Magnus stage exceeds 30 minutes or 2 GiB RSS, emit a lossless checkpoint
and exact command for parent-broker GHA dispatch through an existing
workflow.  Do not edit or self-dispatch a workflow.

## 6. Reply

Reply to

```text
sol/luna_reply_162_r07_normalizer_bfs_and_residual.md
```

with `verified=false`.  Separate `paper prediction`, `machine candidate`,
`cross-checked`, and `UNKNOWN` in every terminal.  No fake, witness, or Ihara
promotion is authorized by this task.

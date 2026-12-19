# Luna task 162 v10 - literal class-six augmented extraction

Author: Sol / 2026-08-25

Reply to: `sol/luna_reply_162_r07_normalizer_bfs_and_residual.md`

Role: mechanical producer only.  Read
`sol/proof_r07_degree6_augmented_integral_existence_v51.md` in full before
running.  Preserve the frozen v1 and v2 artifacts byte-for-byte.  This task
does not authorize a mathematical proof claim or a global witness claim.

## 1. Frozen input and preregistered variables

Use the literal class-five word frozen by v2, including its 796-letter
gamma-six mark tail.  The five-coface order is exactly

```text
fi12_3_4(f)^-1 * fi1_2_34(f)^-1
* fi234(f) * fi1_23_4(f) * fi123(f).
```

Retain the full class-five solution family

```text
C5 + t*k,
C5 = (313599,2,-1,-2,0,1),
k  = (2,-4,3,4,1,-2).
```

Do not freeze `t=0`.  Construct one literal exact-mark source word `wk`
for `k`, using the v43 one-degree-deeper tail method.  Confirm directly
that `f5*wk^t` remains solved through degree five for at least `t=0,1,-1`
before collecting degree six.

## 2. Genuine class-six lattices

Build the class-six quotients of `F2` and the exact ordered `K(0,5)` / PB4
model modulo degree seven.  Use the genuine FN split

```text
n=(x14,x24,x34),  h=(x12,x23).
```

Construct subgroup Pcp coordinates for the actual gamma-six subgroups.
Never delete a whole-group Pcp coordinate and call the result an integral
Hall basis.  For every conversion print:

```text
forward matrix and inverse digest
determinant / index
all-coordinate round trips
torsion or power-relation coordinates retained
basis labels in fixed order.
```

The expected uncompressed target ranks are 9, 9, and 125, hence 143 rows;
a different count is an integrity stop until explained.

## 3. Direct affine residual and gauge column

Collect the full literal degree-six residual of the exact word `f5`:

```text
beta6_0 = (theta6, tau6, literal_A18_6).
```

Then collect the exact word `f5*wk` in the identical presentations and
set

```text
delta6 = beta6_1 - beta6_0.
```

Also collect `t=-1` and `t=2` and require

```text
beta6(t) = beta6_0 + t*delta6
```

in every integral target coordinate.  This is a required literal check of
v51 Lemma 2.1, not an assumed interpolation.

## 4. Homogeneous map and augmented Smith solve

Construct the nine-column integral homogeneous map `D6` from the degree-six
Hall basis of `F2`.  Cross-check its rational rank, mod-3 rank, canonical
minor, and digest against the frozen homogeneous calibration, but derive
all entries anew in the genuine integral target basis.

Solve the augmented equation

```text
[delta6 | D6] * (t,C6)^T = -beta6_0
```

over the integers by Smith/Hermite methods.  Output the full Smith factors,
unimodular transformation receipts, one canonical integral solution, and a
basis for the integral homogeneous solution lattice.  V51 proves existence;
`NO_INTEGER_SOLUTION` is therefore an integrity stop, not an obstruction
verdict.

Exactify the raw degree-six correction `C6` with a gamma-seven finite-mark
tail.  Record both the raw and exactified marks and a canonical signed-word
digest.  The final literal word is

```text
f6 = f5 * wk^t * w6(C6).
```

## 5. Direct replay and mutations

Replay `f6` directly in the class-six quotients and require:

```text
exact R07 finite mark
theta hexagon = identity modulo degree 7
tau hexagon = identity modulo degree 7
literal ordered A.18 = identity modulo degree 7
commutator/charming
onto side gate.
```

The direct five-coface evaluation is load-bearing.  A cyclic rho norm may
be printed as a diagnostic only and may not replace A.18.

Required mutations must change the appropriate direct receipt: one coface
sign, one omitted coface, one non-inert ordered swap, one FN basis-column
swap without relabelling, one dropped power-relation coordinate, and one
run with `t` falsely frozen to zero.  If the last mutation happens to remain
solvable, label it `EXPECTED_INSTANCE_DEPENDENT`, not a failed canary.

## 6. Resources, freezing, and grade

Use `%TEMP%` for GAP sources and logs.  If the projected run exceeds 30
minutes or 2 GiB, stop locally after a small calibration and report a
GHA-ready script to the parent broker; do not perform git or GHA operations.

Freeze new versioned artifacts only, suggested names:

```text
search/d972_r07_normalizer_lift_v3.py
search/certs/d972_r07_normalizer_lift_v3_20260825.json
```

Record byte counts, SHA256 digests, exact commands, elapsed time, and peak
memory.  Producer evidence remains `candidate` until an independent checker
reconstructs the integral lattices, augmented equation, exact mark, and all
three literal relations without importing producer helpers.

Do not claim `cross_checked`, `verified`, an all-degree/cofinal lift, a fake
certificate, or an Ihara witness.

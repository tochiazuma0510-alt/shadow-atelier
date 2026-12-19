# Luna task 162 v8 - R07 degree-five mod-3 fast gate

Author: Sol / 2026-08-25

Reply to: `sol/luna_reply_162_r07_normalizer_bfs_and_residual.md`

This task supersedes task 162 v7 only in execution order.  Read
`sol/proof_r07_degree5_p3_saturation_v14.md` in full, execute Sections 1--5
below first, and then process every still-applicable section of
`sol/luna_task_162_r07_normalizer_bfs_and_residual_v7.md`.  All v7 integrity,
literal-word, full-lattice, checker, artifact, and interpretation gates remain
mandatory.

## 1. Replay the finite 3-adic premise

Independently reconstruct or replay the exact marked quotient

```text
A = G36 x PSL(2,8)
|G36| = 23328
|G36'| = 1458
|G36_ab| = 16
PSL(2,8) is perfect
|A_ab| = 16.
```

Require the full direct-product assertion, not only the two projection
orders.  Confirm that the extra marked `C3` coordinate is an abelian word
map and therefore vanishes on `gamma_2(F2)`, in particular on `gamma_5(F2)`.

Replay Lemma 1.1 of v14 in the exact R07 notation and record the conclusion

```text
Lambda5 tensor Z_3 = gr_5(F2) tensor Z_3.
```

If any premise is not available from the frozen marked maps, report
`P3_KERNEL_SATURATION_PREMISE_UNKNOWN` and continue with the full v7 lattice
route.  Do not silently assume the premise.

## 2. Rebuild the integral D5 matrix

Reconstruct the exact integral six-column matrix

```text
D5 = stack(1+theta_*, 1+tau_*+tau_*^2,
           (1+rho_*+...+rho_*^4)*j)
```

from pinned Hall/Lyndon bases.  Do not reduce a rational matrix with
denominators modulo 3.  Build the integral associated-graded substitutions
and ordered pentagon block first, then reduce their integer coordinates.

Require the ordinary large-prime calibration `rank_Q D5=5`, but import no
matrix entries or mod-3 verdict from E-DIM56.

## 3. Exact mod-3 rank and certificate

Compute

```text
rank_F3(D5 mod 3)
nullity_F3(D5 mod 3).
```

For rank five, output a canonical nonzero `5 x 5` minor, its row/column
indices, its integer determinant, and the determinant modulo 3.  Also output
the one-dimensional kernel vector normalized by its first nonzero coordinate.

For a rank drop, output a complete row-reduction certificate and a basis of
the enlarged kernel.  A rank drop is not an obstruction verdict.

## 4. Independent checker

The checker must independently rebuild the free-Lie Hall/Lyndon brackets,
the theta/tau substitutions, the semidirect model of `K(0,5)`, the ordered
rho norm, and the six columns.  It must not import producer matrices or
producer helper functions.  Compare canonical basis labels and the complete
matrix digest before comparing the rank.

Execute at least these mutations:

```text
reverse the ordered rho norm
use rho^-1 for rho
swap theta product order
drop one tau summand
change one coface sign
reduce a rational rather than integral basis.
```

Each mutation must either change the matrix digest/rank certificate or stop
at an explicit integrity gate.

## 5. Decision and continuation

If both implementations obtain

```text
rank_F3(D5)=5, nullity=1,
```

report

```text
R07_D5_P3_SATURATION_PASS.
```

Together with the v14 paper lemma this proves that the scalar family has a
class-five correction.  Continue with v7 Sections 3--6 to compute the global
prime-to-3 Smith order, choose the least `n=1 mod 9`, and print/replay the
literal word `f0^n*c5`.

If the rank is below five, report

```text
R07_D5_P3_RANK_DROP / ACTUAL_ALPHA3_STILL_UNKNOWN
```

and continue with the full saturation coordinate of v7 Section 5.  Do not
declare the scalar family dead merely from the rank drop.

This six-column fast gate is local and is not a GHA job.  Retain v7's
30 min / 2 GiB GHA routing only for the later full-kernel, literal-word, or
PB4/Magnus continuation.

# Luna task 162 v9 - filtered-affine repair and literal class-five word

Author: Sol / 2026-08-25

Reply to: sol/luna_reply_162_r07_normalizer_bfs_and_residual.md

This task supersedes v7 Section 3 and every later instruction which uses
the identity beta_5=D5(F5).  Read
sol/proof_r07_filtered_affine_degree5_repair_v34.md in full.  The v8
homogeneous rank gate remains valid; all word pins, producer/checker
separation, literal replay, resource limits, and interpretation guards
remain mandatory.

## 1. Freeze the homogeneous result

Archive the integral associated-graded matrix

~~~
D5 = stack(1+theta_*, 1+tau_*+tau_*^2,
           (1+rho_*+...+rho_*^4)*j).
~~~

Record its complete integer and mod-3 digests, rational rank, mod-3 rank,
canonical unit minor, and normalized kernel.  This matrix describes the
effect of a correction in gamma_5/gamma_6; it does not by itself give
the affine residual of the literal base.

Mutations which are mathematically identical after associated grading
must be labelled EXPECTED_INERT, with a proof of inertness.  Do not
demand a false digest change from reversal of a sum.

## 2. Withdraw the false calibration

The following v7 gate is deleted:

~~~
beta_5(1,0) = D5(F5(0)).
~~~

Do not reduce rational BCH/Lyndon coefficients modulo a prime, and do not
interpret a rational Malcev logarithm as integral Hall coordinates.
The correct formula is

~~~
beta_5(1,0) = A5(h3) + D5(F5(0))
~~~

in the rationalized residual lattice, with a generally nonzero filtered
affine term A5(h3).

The valid covariance gates are

~~~
beta_5(n,b) = n*beta_5(1,b)
beta_5(1,b)-beta_5(1,0) = D5(Delta_b).
~~~

Replay these only after constructing the literal affine residual.

## 3. Construct the literal integral residual

Evaluate the two canonical hexagon defect words and the exact ordered
five-coface pentagon defect of f0 in class-5 nilpotent group models.
Collect the resulting group elements directly in

~~~
gamma_5(F2)/gamma_6(F2)
gamma_5(PB4)/gamma_6(PB4)
~~~

or in the center-removed K(0,5) model together with the v12 central
intersection proof.  Output:

~~~
beta_theta_5(1,0)  integral Hall coordinates
beta_tau_5(1,0)    integral Hall coordinates
beta_pent_5(1,0)   integral Hall coordinates
~~~

Acceptable constructions are direct Hall collection, an independently
calibrated nilpotent quotient, or Magnus/Fox collection with an exact
integer change of basis.  For every basis conversion, print both
directions, determinant/index, and round-trip checks.  A rational BCH
vector without an integral group-level collection is
AFFINE_RESIDUAL_INTEGRITY_UNKNOWN.

## 4. Smith solve and literal correction

Use the actual integral beta_5, not D5(F5), in the v7 Sections 4--6
lattice and Smith computation.  The v34 theorem already proves existence,
so failure to reconstruct a word is RECONSTRUCTION_UNKNOWN, never a
negative obstruction verdict.

Compute the order t of the actual residual class, choose the least
positive

~~~
n = 0 mod t
n = 1 mod 9,
~~~

solve

~~~
D5(C5) = -n*beta_5(1,0),  C5 in M5(q),
~~~

lift C5 to a source word
c5 in ker(q) intersect gamma_5(F2), and replay the literal word

~~~
f07c5 = f0^n*c5
~~~

against the exact mark, both group-level hexagons, the ordered pentagon,
commutator/charming, and onto gates modulo degree six.

Only that replay permits R07_D5_LITERAL_SCALAR_LIFT_PASS.  Homogeneous
rank agreement alone permits
R07_D5_P3_SATURATION_PASS / LITERAL_WORD_PENDING.

## 5. Independent checker and continuation

The checker must construct the group-level residual without producer
helpers.  Compare integral basis labels and complete residual/matrix
digests before the Smith verdict.  Include mutations of a coface sign,
one omitted factor, BCH/group-lattice conversion, and an ordered factor
swap which is non-inert at group level.

After a literal class-five replay, continue with v7 Section 8.  At degree
six retain the filtered affine and quadratic terms from the degree-three
jet.  Do not extrapolate the degree-five scalar linearity.

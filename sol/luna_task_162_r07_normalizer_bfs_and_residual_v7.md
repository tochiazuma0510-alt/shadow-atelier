# Luna task 162 v7 - R07 scalar degree-five 3-primary gate

Author: Sol / 2026-08-25

Reply to: `sol/luna_reply_162_r07_normalizer_bfs_and_residual.md`

This task supersedes task 162 v6.  Process this file from Section 1 through
Section 9.  Read, in order,

1. `sol/proof_r07_class4_matched_explicit_base_v11.md`;
2. `sol/proof_r07_class4_pentagon_and_degree5_gauge_v12.md`;
3. `sol/proof_r07_scalar_class4_escape_v13.md`.

All immutable word pins, right-action conventions, producer/checker
separation, mutation gates, and resource rules from task 162 v1-v6 remain in
force.  Do not import a mathematical verdict from an archived campaign.

## 1. Frozen words and marked target

Construct the literal words in the written order:

```text
chi = [x,y] * [y,y^-1*x^-1]^-1
p   = x^-1*y*x^-2*y^-1*x^-1
q   = x^-1*y^-1*x^-2*y*x^-1
T   = p*q*p^3
Va  = q^-a*T*q^a
S   = V2
W   = p*V1
D7  = q^4*V5
H0  = V4*W*D7*T
Hb  = p^(7*(4*b+1))*q^(7*b)*H0
Ab  = Hb^-1*T*Hb
fb  = chi*[Ab,S]
Fnb = fb^n
```

Independently replay the full marked evaluation.  Pin

```text
g07 = [[4,0],[32,0],[0,0]] in D36^3
full marked value = (g07, identity_PSL, 0_C3).
```

Using `[a,e]=r^a*s^e`, prove by exact group operations that `ord(g07)=9`
and that the other two components do not enlarge the order.  Require

```text
q(Fnb) = q(fb) = exact R07
```

for symbolic `n=1 mod 9`, or at least for preregistered independent examples
`n=-8,1,10,19`.  A failure of order nine or of any marked equality is
`MARKED_CALIBRATION_FAILED / INTEGRITY_STOP`.

## 2. Class-four integrity replay

Before any Smith or obstruction result is promoted, independently collect
`fb` and the three canonical relation words through degree four.  Require

```text
log(fb)_2 = 0
log(fb)_3 = h3 = [X+Y,[X,Y]]
log(fb)_4 = 0
two canonical hexagon defects = 0 through degree 4
canonical ordered five-coface pentagon defect = 0 through degree 4.
```

Reconstruct the exact ordered pentagon word; do not import the HS table as a
computed value.  Then independently require for every tested `n=1 mod 9`

```text
log(Fnb)_3 = n*h3
log(Fnb)_4 = 0
all three defects = 0 through degree 4.
```

Any nonzero class-four coordinate is
`CLASS4_CALIBRATION_FAILED / INTEGRITY_STOP`, not a negative R07 result.

## 3. Exact degree-five coordinates

Pin explicit Hall/Lyndon bases of

```text
gr_5(F2), rank 6
gr_5(K(0,5)), rank 54
```

and the corresponding two hexagon residual blocks.  For `b=0`, output exact
integral/rational coordinates of

```text
F5(0) = degree_5(log f0)
beta_theta_5(1,0)
beta_tau_5(1,0)
beta_pent_5(1,0).
```

Reconstruct the joint map

```text
D5 = stack(1+theta_*, 1+tau_*+tau_*^2,
           (1+rho_*+...+rho_*^4)*j).
```

Require the paper identity, coordinate by coordinate,

```text
beta_5(1,0) = D5(F5(0)).
```

Also require for `n=-8,10,19`

```text
F5(n,0) = n*F5(0)
beta_5(n,0) = n*beta_5(1,0) = D5(n*F5(0)).
```

These are load-bearing convention gates.  Any mismatch is
`D5_LINEARITY_CALIBRATION_FAILED / INTEGRITY_STOP`.

Independently reproduce the rational rank calibration

```text
rank(1+theta_*) = 3
rank(1+tau_*+tau_*^2) = 2
rank(stacked two-hexagon map) = 4
rank(D5) = 5
nullity(D5) = 1.
```

The direct identity `beta=D5(F5)`, not an imported associator assertion, is
the rational-consistency certificate.

## 4. Compute the full finite kernel lattice

Compute or certify

```text
Lambda5 = image((gamma_5(F2) intersect ker(q)) -> gr_5(F2)).
```

The exponent inclusion

```text
E*gr_5(F2) <= Lambda5
```

is only a full-rank calibration.  It is not permission to replace
`Lambda5` by that registered sublattice for a negative verdict.

Acceptable full-lattice routes include an exact Reidemeister-Schreier/Fox or
nilpotent-quotient computation, followed by an independent replay that
shares no kernel helper.  Output a six-column lattice basis, determinant or
index, Hermite normal form, and source words in
`gamma_5(F2) intersect ker(q)` for every claimed generator.

If only a proper registered sublattice is obtained, positive literal words
remain valid, but a negative solve must be reported as

```text
REGISTERED_SUBLATTICE_NO_SOLUTION / FULL_L5_UNKNOWN.
```

## 5. Saturation and the 3-primary obstruction

Using the **full** `Lambda5`, form

```text
I5     = D5(Lambda5)
I5sat  = (I5 tensor Q) intersect J5
T5     = I5sat / I5
alpha5 = class(beta_5(1,0)) in T5.
```

Compute a Smith/Hermite certificate for `T5`, the exact coordinate of
`alpha5`, its order `t`, and its primary decomposition.  Independently
replay the certificate by direct integer matrix multiplication and
divisibility checks.

The load-bearing question is

```text
alpha5_3primary == 0 ?
```

Equivalently require the two independently checked formulations

```text
gcd(t,9) = 1
there exists n with n=1 mod 9 and n*alpha5=0.
```

Do not infer this from a rational solve: rational consistency is already
proved and says nothing about the 3-primary lattice class.

## 6. Positive branch: construct the literal class-five lift

If `alpha5_3primary=0`, choose the least positive

```text
n = 1 mod 9,  n = 0 mod t.
```

Solve exactly for `C in Lambda5`:

```text
D5(C) = -n*beta_5(1,0).
```

Lift `C` to a literal source word

```text
c5 in gamma_5(F2) intersect ker(q)
```

and define

```text
f07c5 = f0^n * c5.
```

Replay from literal words, without trusting collected coordinates:

```text
q(f07c5) = exact R07
f07c5 in [F2,F2]
both canonical hexagons lie in gamma_6(F2)
the exact ordered pentagon lies in gamma_6(PB4)
unit/charming/onto gates pass on the class-five quotient.
```

Only after every gate passes may the terminal be

```text
R07_D5_SCALAR_LIFT_PASS.
```

If the expanded word is large, retain both a straight-line program and a
canonical expanded signed-word hash.  Vary `b` or the one-dimensional
homogeneous kernel only after existence is proved, and only as a word-length
optimization.  Verify

```text
beta_5(1,b)-beta_5(1,0) = D5(Delta_b)
```

for at least `b=-1,1` before using that optimization.

## 7. Negative scalar branch and interpretation guard

If the full-lattice certificate proves `alpha5_3primary != 0`, report

```text
R07_D5_SCALAR_3PRIMARY_BLOCKED.
```

This kills every registered node `fb^n` with `n=1 mod 9`, for every
normalizer gauge `b`, at degree five.  It does **not** prove

```text
R07_IS_FAKE
ENTIRE_R07_CLASS4_FIBRE_EMPTY
B4-A
B4-B.
```

A different class-four component may have another 3-primary class.  The
reply must state this limitation verbatim in substance.

## 8. Degree six and later continuation

After `R07_D5_SCALAR_LIFT_PASS`, collect the first degree-six residual of the
literal `f07c5`.  Do not assume scalar linearity: BCH brackets of the
degree-three term occur in degree six, so the residual can depend
quadratically on `n`.

Rebuild the exact affine equation with the full kernel lattice `Lambda6`.
Use the existing E-DIM values only as rank calibrations:

```text
r             5  6  7  8
rank gr_r F2  6  9 18 30
nullity D_r   1  0  1  1.
```

Continue through degrees 6-8 when the preceding literal replay passes.  Do
not call a lower-central branch cofinal in all finite B4-normal windows; a
survivor must still enter the typed `TREE-RDL` obstruction tree.

## 9. Independence, artifacts, and resource routing

Use separate producer and checker implementations.  The checker must rebuild
the Hall/Lyndon brackets, substitutions, ordered cofaces, integer saturation,
and Smith divisibility tests; it may consume serialized words and matrices
but not producer helper functions or a producer verdict.

Archive exact inputs, basis order, matrices, HNF/SNF transforms, source-word
witnesses, SHA-256 digests, and a machine-readable terminal marker.  Record
`verified=false`; reserve `cross_checked=true` for agreement of the two
independent implementations.

The class-four replay and rank-six degree-five system should run locally.
If the full-kernel, PB4/Magnus, or degrees 6-8 continuation exceeds 30 minutes
or 2 GiB, stop at a resumable checkpoint and route the same frozen job to GHA
through the parent broker.  Do not edit a workflow file.  The reply must list
any run id, commit SHA, checkpoint digest, and exact resumed stage.

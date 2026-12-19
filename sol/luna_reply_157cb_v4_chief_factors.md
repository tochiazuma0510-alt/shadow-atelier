# 157cb audit - B4 chief factors below the C2^24 core

## Verdict

The accepted four-deletion calculation fixes the ambient elementary kernel,
but it does not yet fix an actual B4-stable chief factor. What is fixed is

    E/V = P, |V| = 2^6, |P| = 504,
    C_P/C_E ~= V^4 ~= F2^24.

The P^4 restriction and the intended P^4 semidirect S4 answer can be
described exactly (below), but the latter is still conditional: the working
tree has no frozen four-deletion/core receipt containing the full B4
generator action. Consequently no exact B4 chief series, full action
kernel/order, or B4 norm exponent is certified by this audit.

## What the four-deletion data actually imply

The accepted rows are the six pure-generator rows

```text
x12 -> (1,1,X,X)       x13 -> (1,X,1,Z)
x14 -> (1,Z,Z,1)       x23 -> (X,1,1,Y)
x24 -> (Z,1,Y,1)       x34 -> (Y,Y,1,1).
```

The direct-product/nonsplitting argument gives G_E = E^4, G_P = P^4,
and kernel V^4, of order 64^4 = 2^24. This is a statement about the
finite core quotient. It is not, by itself, the assertion that C_E < C_P
is a chief interval for full B4, nor that it is the five-coface obstruction
quotient in A.18.

Restrict first to the pure image P^4. Write

    W = V_1 direct-sum V_2 direct-sum V_3 direct-sum V_4,
    V_i ~= V.

The phase-2b receipt establishes V as a simple P-module. Hence each V_i is
a simple P^4-module: the i-th P-factor acts through the V-action and the
other three factors act trivially. The four P^4-modules are pairwise
nonisomorphic (their nontrivial factor is different). Thus, for the pure
restriction only, the composition factors are

```text
dimension       multiplicity       kernel in P^4 (assuming faithful P-action)
6               4                  product of the three P-factors j != i, on V_i
```

The marked P-action is nontrivial and P is simple, so its kernel is trivial;
this is why the displayed pure-factor kernel has exactly the three other
P-factors. These four six-dimensional factors are not B4-stable individually:
the quotient B4/PB4 = S4 moves them.

## Conditional full-action calculation

If, and only if, the full action is bound to the intended semidirect action

    H = P^4 semidirect S4,

with the stated stabilizer twists and with S4 carrying V_i to V_(sigma(i)),
then W has one composition factor of dimension 24 and multiplicity one.
The reason uses the internal V-action, not a coordinate-permutation shortcut:
any P^4-submodule of the direct sum of the four pairwise nonisomorphic simple
modules is a sum of a subset of the V_i, and S4-invariance forces that subset
to be either empty or all four coordinates. Therefore the intended H-module
is irreducible.

In that conditional model the factor action has kernel 1 in H and image
order

    |H| = 504^4 * 24.

The corresponding kernel of the source action B4 -> H is not supplied by
the core-rank calculation and must not be replaced by 1.

This also decides the proposed 6,12,6 pattern conditionally: it is the
pattern one can obtain after treating the four copies as a trivial-internal
permutation module (the 1,2,1 characteristic-two series tensored with V).
It is not stable under the actual P^4-action. For example, (v,v,v,v) is
sent by (p,1,1,1) to (p*v,v,v,v), which is generally not diagonal. Thus
6,12,6 is not the chief pattern of the intended full action; the conditional
prediction is one 24-dimensional factor. It remains a prediction until the
source action map is frozen.

## Why the action is not currently frozen

The producer source
`search/d972_c2six_fourforget_core_v1.g:359-369` and the intersection
source `search/d972_d972core_c2six_intersection_v1.g:498-507` write fields
named `b4_action`, including six pure block matrices, two stabilizer matrices,
three coordinate-transposition arrays, and the claimed 24-dimensional
factor. The independent checker checks those declared fields
(`search/check_d972_d972core_c2six_intersection_v1.py:630-659`), but these
files are recipes/checkers, not a frozen output receipt. In particular, the
working tree's `search/certs` directory contains no final
`d972_c2six_fourforget_core` or `d972_d972core_c2six_intersection` JSON
receipt.

The present data therefore do not provide 24-by-24 matrices for chosen
Artin lifts sigma_1, sigma_2, sigma_3, their braid relations, or a
source-kernel certificate. A list of coordinate permutations is not such a
matrix map, and the theta/tau matrices only cover the marked B3-stabilizer
action.

The smallest missing finite artifact for the chief-factor question is a
lossless receipt containing:

1. a marked 24-word basis of C_P/C_E;
2. the action of every chosen B4 generator on that basis (equivalently, an
   explicit homomorphism B4 -> P^4 semidirect S4 -> GL_24(F2), including all
   twists);
3. relation checks, image order, and source-action kernel; and
4. an invariant-subspace/composition-series certificate, or a proof tied to
   the recorded semidirect action that the 24-dimensional module is
   irreducible.

Without item 2, the conditional paragraph above cannot be promoted to an
actual B4-stable chief-factor statement.

## Norms

For an actual action matrix T over F2, put

    S_n(T) = I + T + ... + T^(n-1).

The exact test is

    S_n(T) = 0  iff  mu_T(X) divides 1 + X + ... + X^(n-1),

where mu_T is the matrix minimal polynomial. If d = order(T), then
S_(2d)(T) = 0 universally in characteristic two. Once the finite action
receipt exists, the exact smallest uniform length is

    n_unif = lcm over T in rho(B4) of min{ n >= 1 : S_n(T) = 0 }.

The safe, generally nonminimal bound is 2 * exponent(rho(B4)). Neither
quantity is numerically determined by the core order 504^4 * 24; group order
is not the exponent, and the actual matrix image has not been recorded.

For comparison only, the already frozen PB3 V = C2^6 profile has

```text
minimal polynomial       operator order       least n with S_n(T)=0
x+1                       1                    2
x^2+1                     2                    4
x^2+x+1                  3                    3
x^3+1                     3                    6
x^6+1                     6                   12
x^6+x^3+1                 9                    9
```

Thus its per-class least lengths are {2,3,4,6,9,12}, and the uniform PB3
length for that table is 36. The fallback values {2,4,6,12,18} are the
separate 2d bounds for orders d = 1,2,3,6,9. This profile is not a B4
profile: adding the S4 lifts can introduce new matrices, while passing to a
typed five-coface subquotient can lower or change the minimal annihilators.

## A.18 comparison and the 325-lift question

No resulting factor is yet the full typed A.18 obstruction quotient. The
primary paper's p.49 image of (A.18) gives the coface homomorphisms from PB3
to PB4 (and the PB2 maps); it does not identify the finite kernel C_P/C_E
with the obstruction module obtained from all five cofaces. The typed roof
must first be formed with those cofaces. In particular, the 157bj audit
records

    (C_N)_PB3 = intersection over the five cofaces phi of phi^(-1)(C_N)
              = intersection over i,phi of (d_i o phi)^(-1)(N),

so the raw M = K^(9) intersection N_S4 roof is not automatically the
induced typed B4 roof. A rank-24 ambient factor cannot be used as a 325-ML
obstruction without an explicit typed comparison map.

The next required finite object is therefore a full A.18 obstruction receipt
Q_A18, with its B4-action and an explicit equivariant map between the
relevant chief section of Q_A18 and W = C_P/C_E, including its kernel and
cokernel. Only an isomorphism (or a proved exact replacement) would allow
the norm calculation above to control the typed lift.

## Minimal-bad-chief induction

After the two missing receipts exist, choose a minimal bad typed refinement
and a chief series of its finite B4-quotient. Project its obstruction class
to the first chief section on which it survives. Minimality makes all proper
sections liftable; the induction closes only if the A.18 comparison map is
exact and the representative-correction operation commutes with the
quotient. The norm condition S_n(T) = 0 then supplies the correction on that
section, contradicting badness. If the intended action receipt proves the
semidirect model, the only candidate section in this ambient cell is the
single 24-dimensional irreducible one; there is no 6,12,6 induction.

At present the obstruction class has not been shown to land in W, and the
full source action is not frozen. Therefore this minimal-bad-chief induction
is a valid future template, not a completed proof of a B4 chief factor or of
B4-B.

V4_CHIEF_FACTORS_BLOCKED

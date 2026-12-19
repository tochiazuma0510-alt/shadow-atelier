# Verdict

`PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR`

The characteristic-quotient argument and the one-way A0 NONMEMBER
implication are sound.  The first 9-point kernel is exactly the solvable
radical of `Q0`, so all five coarse Nielsen automorphisms descend to the
504-element quotient.  The complete projected correction image is generated
by the 44 compact seeds under one correlated 504-state, six-occurrence
action.  Exhaustive NONMEMBER in that image is therefore exact A0 NONMEMBER.

One assertion in the current v437 draft needs correction: the normalized
exponent coordinates do not factor through `H_1(Omega_G;F3)`.  The safe
paper rank bound for Fox plus normalized exponent is `505+2=507`, not 505,
and the corresponding `44+4r` attempt bound is 2,072, not 2,064.  This does
not affect the quotient, the finite orbit roster, or the NONMEMBER
implication.

## F1. The 504 quotient and characteristic kernel

The frozen q3 receipt is 231,570 bytes with SHA-256
`3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72`.
Its pinned finite construction gives

```text
Q0 <= P x G9,
|Q0| = 1,469,664 = 504 * 2,916,
projection images = P and G9,
|P| = 504,  |G9| = 2,916.
```

The equality of the subgroup order with the product of the two surjective
projection orders makes this an actual direct product `Q0 = P x G9`, not
only a subdirect product.  The degree-36 representation is the block sum of
the degree-9 `P` action and the degree-27 `G9` action.  Consequently the
kernel `K` of the first 9-point action is exactly `1 x G9`.

The identification of `P` is exact.  The pinned core constructs its action
on `P^1(F8)` from explicit projective matrices and obtains all 504 elements.
Since

```text
|PGL(2,8)| = 8(8^2-1) = 504
```

and `PGL(2,8)=PSL(2,8)` in even characteristic, the first action image is
`G=P=PSL(2,8)`, not merely an order-504 candidate.  This group is
nonabelian simple.  The `G9` derived-series sizes are `[2916,729,1]`, so
`K` is solvable.  Equivalently, solvability also follows from
`2916=2^2*3^6` by Burnside's theorem.

It follows in either the direct-product language or intrinsically that

```text
Rad(Q0) = 1 x G9 = K.
```

Indeed, `K` is solvable normal, while the image of any solvable normal
subgroup in the nonabelian simple quotient `G` is trivial.  The solvable
radical is characteristic, hence `K char Q0`.  The reported chief-series
sizes corroborate this exactly:

```text
[1469664,2916,1458,486,162,81,27,9,3,1]
factor orders [504,2,3,3,2,3,3,3,3].
```

The orbit orders `[504,18,18,18]` or the fact that `K` is a permutation
kernel would not, by themselves, prove characteristicity; the radical
identification is the load-bearing step.

## F2. Descent of the five occurrence automorphisms

Let `alpha_o` be the five automorphisms of `Q0` induced by the frozen
Nielsen pairs

```text
(x,y), (x,x^-1 y^-1), (y,x^-1 y^-1),
(y^-1 x^-1,x), (y^-1 x^-1,y).
```

These are the exact pairs used by the two hexagons, with the repository's
fixed product convention.  Fable's Theorem B finite premise checks them
against the complete marked `Q0` presentation and checks surjectivity, so
they are automorphisms rather than merely word substitutions.  Since
`K=Rad(Q0)`, every one satisfies `alpha_o(K)=K` without an additional
choice of the first point orbit.  Thus

```text
bar_alpha_o(qK) = alpha_o(q)K
```

is a well-defined automorphism of `G` for all five `o`.  For a finite
checker, the quotient generators and the five image pairs suffice to rebuild
the five 504-entry permutation tables; each table must be bijective and obey
`rho alpha_o = bar_alpha_o rho` on the two marked generators.

## F3. Exact necessary A0 floor

Work over `k=F3`.  Let `F=F(x,y)`, let `Omega` be the kernel defining the
marked roof `Delta`, and let `r_1,...,r_44` be the complete v397 compact
roster.  Its exact composition is

```text
15 internal PC relators + 10 marked-action relators
  + 19 adjusted Q0 relators = 44,
relator-list SHA-256 =
7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8.
```

Theorem 1.1 of v397 gives
`Omega=<<r_1,...,r_44>>`.  Hence every correction Fox row is a linear
combination of conjugate rows of these 44 literal seeds.

For one projected PB3 occurrence, quotienting the two complete PB3
relation-boundary families gives

```text
a = X,  b = (Y X)^-1,  c = Y,  abc = 1,
Y_G = k[G] e_b + k[G] e_c + k e_z,aug,
dim Y_G = 2*504+1 = 1009.
```

In left-prefix coordinates the exact boundary normal map is

```text
h e_a -> e_z,aug - h a e_b - h a b e_c,
h e_b -> h e_b,
h e_c -> h e_c.
```

The two physical PB3 blocks must both be retained.  Before physical
aggregation there are six separately tagged occurrences,

```text
H1: fxy, fxz, fyz
H2: fux, fxy, fuy,
```

and the occurrence space, including the normalized exponent pair, has
dimension `6*1009+2=6056`.  After the fixed signed-prefix aggregation, the
floor target space is

```text
V_G = Y_G(H1) + Y_G(H2) + k e_N1 + k e_N2,
dim V_G = 2*1009+2 = 2020.
```

Writing `g_o` for the corresponding fixed substitution of `g760`, the
registered aggregation to those two blocks is

```text
L1 = J_xy - g_yz J_xz + g_yz J_yz,
L2 = -g_uy g_xy^-1 J_ux - g_uy J_xy + g_uy J_uy.
```

The PB4 physical block is sent to zero.  The complete PB3 boundary maps into
the two relation boundaries already quotiented in `Y_G`, and the remaining
six physical action-boundary families have PB4 support and are also sent to
zero.  The two normalized coordinates

```text
nu(c) = (exp_x(c)/18, exp_y(c)/18) mod 3
```

are copied unchanged; conjugation acts trivially on them.

For `g in G`, define the projected row `C_i(g)` by acting on each of the six
tagged seed occurrences with the corresponding `bar_alpha_o(g)`, then
applying the exact registered prefix, sign, and H1/H2 aggregation, and finally
adjoining `nu(r_i)`.  This is one correlated action of the same `g`, not six
independent choices.  Put

```text
C_G = span_F3 { C_i(g) : 1 <= i <= 44, g in G } <= V_G.
```

There are at most `44*504=22,176` raw orbit rows, including harmless zero and
duplicate rows.  Let `T_G` be the image of the exact A0 target: the negative
of the two registered `g760` hexagon base gradients, PB3-boundary reduced,
with normalized pair `(0,0)`.  Functoriality now gives

```text
full A0 MEMBER  ==>  T_G in C_G.
```

The reason is literal: write a putative correction as a product of conjugates
of the 44 normal generators, apply Fox additivity on `Omega`, project the two
PB3 blocks, kill the complete boundary and PB4 block, and retain `nu`.
Every term is one of the displayed `C_i(g)`.  Therefore

```text
T_G not in C_G  ==>  exact full-A0 NONMEMBER.
```

A quotient MEMBER result has no converse: it leaves the order-2,916 kernel,
PB3 fine, and PB4 layers unresolved and is not an A0 word.

## F4. Same-image conjugators and the correct action

Suppose conjugator words `d_1,d_2` have the same image `g` in `G`.  For each
occurrence substitution `sigma_o`, characteristic descent gives

```text
rho_G(sigma_o(d_1)) = bar_alpha_o(g)
                    = rho_G(sigma_o(d_2)).
```

Also, because every seed occurrence evaluates to identity, the two Fox terms
coming from the conjugator and its inverse cancel:

```text
J_G(sigma_o(d r_i d^-1))
  = rho_G(sigma_o(d)) J_G(sigma_o(r_i)).
```

Finally `nu(d r_i d^-1)=nu(r_i)`.  Thus same-`G`-image conjugators really do
give identical six-tag and aggregated projected rows; no enumeration of the
2,916-element `K` fibre is needed.

There are three traps:

1. This deduplication would be unjustified before proving that every
   `alpha_o` preserves `K`.
2. One may not uniformly left-translate an already aggregated physical seed
   row.  The five `bar_alpha_o(g)` values and the fixed occurrence prefixes
   differ, and v400 explicitly supplies no common action after aggregation.
   Retain six tags until aggregation, or directly rebuild every `C_i(g)`.
3. One may not choose the six occurrence multipliers independently.  That
   enlarges the correction space and loses exact coefficient ancestry.  A
   floor MEMBER there would be meaningless; the exact roster uses one shared
   `g` passed through the five automorphisms.

Different elements of `G` can still collide because a seed may have a
stabilizer.  Orbit size 504 is only an upper bound; deduplicate by exact row
equality, not by assuming a free action.

## F5. Required correction to the rank bound

Let `Omega_G=ker(F->G)`.  The six projected Fox components do factor through
`H_1(Omega_G;k)`, whose Nielsen--Schreier dimension is `1+|G|=505`.
The normalized exponent map does not.

The audited seed 1 is an explicit counterexample to the claimed combined
factorization.  Its source word `w` lies in `Omega_G`, and

```text
r_1 = w^3,
[r_1] = 3[w] = 0 in H_1(Omega_G;F3),
nu(r_1) = (72/18,0) = (1,0) != 0.
```

Likewise seed 2 is a cube killed in the projected Fox homology and has
`nu(r_2)=(2,2)`.  These two vectors span the full normalized `k^2` plane.
Thus normalized exponents must be kept as a separate trivial module.  The
safe bounds are

```text
rank(projected six-tag Fox image) <= 505,
rank(Fox + N image)               <= 507,
44 + 4*rank                       <= 2,072 attempts.
```

The stronger bounds 505 and 2,064 for the combined rows might happen after
an executed rank computation, but they do not follow from
Nielsen--Schreier and must not be preregistered as paper bounds.  Exhaustive
enumeration of all 22,176 orbit rows avoids this issue entirely.

## Exact finite acceptance roster

A conclusive floor receipt/checker must bind and independently replay:

1. the two marked degree-9 generators of `G`, all 504 states, multiplication
   and inverse tables, and the quotient of the degree-36 `Q0` generators;
2. the radical/kernel equality and the five descended automorphisms, recorded
   by their exact marked image pairs or full 504-state tables;
3. all 44 literal compact relators in fixed order and each exact integer
   exponent pair, with division by 18 before reduction mod 3;
4. the two literal PB3 relators and either their complete translated boundary
   or the independently checked `(e_b,e_c,e_z,aug)` normal map;
5. all six occurrence tags, their substitution id, H1/H2 destination, sign,
   fixed `g760` prefix, and the aggregate/direct-column equality on all 44
   identity seeds;
6. the independently replayed projected target;
7. either all 44 by 504 correlated rows or an exhausted four-actor invariant
   queue, followed by a direct target reduction; and
8. on NONMEMBER, an explicit functional annihilating every final basis row
   and pairing nontrivially with `T_G`, plus an independent reconstruction of
   the same rank/remainder and all descent gates.

The existing finite input is cross-checked, while the theorem above is a
paper consequence and remains `verified=false`.  The floor has not yet been
executed.  No A0 MEMBER/NONMEMBER, COMMON word, compatible lift, fake, or
Ihara witness is currently declared.

`PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR`

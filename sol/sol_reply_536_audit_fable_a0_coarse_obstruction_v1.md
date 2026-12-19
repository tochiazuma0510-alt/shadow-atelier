# Sol(max) reply 536 -- Fable A0 coarse-obstruction audit

## Verdict

```text
FABLE GAP-1 / ACTUAL P5:       CLOSED
FULL SEED-1 + SEED-2 LANE:     OBSTRUCTED MODULO D (Theorem C is sound)
FULL 44-SEED COARSE FLOOR:     OPEN
ACTUAL A0 MEMBER/NONMEMBER:    NOT DECIDED
verified:                      false
```

The new live-checkpoint readback closes the two artifact gaps which Fable
left explicit.  It does not turn the 12-key functional into a separator from
the complete correction space: seeds 3--43 have coarse-visible conjugates.

I read the complete 27,097-byte Fable reply, SHA-256
`24ce12d320b56e732f84f97c781f335e8f338af8d3f83dbe33f51131fef471c9`,
including Theorems B--C and all of Section 5.  The exported coarse dual is
5,097 bytes, SHA-256
`470fd52cf6849fa041dcf35e0f7234fcc4395f9044c9004b3bd609b82a302ac7`.

## F1. GAP-1 and P5 are closed for the actual prefix

The commissioned independent stream of the live 695,382,832-byte rank-43
checkpoint evaluated the exported functional on the actual physical data,
not merely on Fable's reimplementation.  Its exact findings are:

```text
43 retained rows:  DIRECT_CORRECTION, identity conjugator, seeds 1..43
pairing on every retained row:                            0
pairing on stored target:                                 1
pairing on stored target remainder:                       1
rank-143 successors: 100 additional literal seed-1 rows
```

Seed 44 is the empty relator.  Thus all retained initial basis rows are
accounted for and annihilated.  Any prefix row which was attempted but
reduced to zero already belongs to their span; Task534 established that this
chronological reduction is sound.  Consequently it cannot introduce an
unseen nonzero pairing.  This closes Fable's `GAP-1` and the actual content
question behind `GAP-P5`; the source-only description of possible action
rows is no longer load-bearing for this checkpoint.

The target/remainder agreement is also the expected independent convention
check: subtracting combinations of zero-pairing pivot rows cannot change the
pairing.  Together with Fable's separately built coarse functional, these
are cross-checked finite facts, not Lean verification.

## F2. Theorem B and the full seed-1 + seed-2 consequence

The load-bearing part of Theorem B is short and does not extrapolate from
the sampled conjugators.  For each of the five E3 occurrence substitutions
let

```text
q_o : F(x,y) -> Q0
```

be the E3 map followed by `kappa`.  The finite premises give
`q_o(s_1)=q_o(s_2)=1`, while the literal compact relators are
`r_i=s_i^3` for `i=1,2`.  In the left-prefix Fox convention,

```text
J_q(s_i^3) = (1 + q_o(s_i) + q_o(s_i)^2) J_q(s_i)
           = 3 J_q(s_i) = 0                         over F3.
```

For every conjugator `d`, because `q_o(r_i)=1`, the Fox product rule gives

```text
J_q(d r_i d^-1) = q_o(d) J_q(r_i) = 0.
```

Fixed occurrence prefixes, signs, aggregation, and passage to the PB3
boundary quotient preserve zero.  Hence every conjugate of either seed has
zero coarse H1 and H2 components.  For seed 2 the stronger E3-level
vanishing reported by Fable is consistent but is not needed for the coarse
claim.

The pulled-back functional has support only in the block-H1 `b` coordinate.
It has no P or normalized-exponent key.  Therefore it annihilates:

1. full `D` (PB3 boundary dies in the coarse quotient and P is dropped);
2. the actual initial space, by F1;
3. every seed-1 and every seed-2 conjugate, by the preceding identity;
4. every linear combination of all those rows, in arbitrary order and at
   arbitrary rank.

It takes value one on the target.  Thus the exact conclusion is

```text
T notin V0 + D + C_1 + C_2,
C_i = span_F3{ physical(d r_i d^-1) : d in Delta }.
```

So a lane whose only post-prefix correction families are seeds 1 and 2 can
never terminate `MEMBER`, even after both complete orbits are adjoined.  This
is stronger than the observed 100-row prefix and is a paper consequence of
the finite premises.  It is not a statement about seed 3 or any later
coarse-visible seed.

## F3. Exact form of the coarse floor

Fable's dimension bound is sound, but the relation-module statement should
be written with its endpoint constraint visible.  Put

```text
k       = F3,
Q       = Q0,
R       = k[Q],
q       : F(x,y) -> Q,
Omega_0 = ker(q),
Z       = H_1(Omega_0;k).
```

Fox differentiation identifies `Z` with the cycle space of the marked
two-generator Cayley graph:

```text
Z = ker(partial : R^2 -> R),
partial(u,v) = u(q(x)-1) + v(q(y)-1).
```

Since `x,y` generate `Q`, `im(partial)` is the augmentation ideal.  Hence

```text
dim Z = 2|Q|-(|Q|-1) = |Q|+1 = 1,469,665.
```

Now `Omega` is a normal subgroup of `Omega_0` with quotient `Gamma`.  The
five-term exact sequence gives the surjective, Q-equivariant endpoint map

```text
tau : Z -> H_1(Gamma;k) = Gamma/Phi(Gamma) = k^2,
tau(J_q(w)) = image of w in Gamma/Phi(Gamma),
```

and

```text
K := image(H_1(Omega;k) -> Z) = ker(tau),
dim K = |Q|-1 = 1,469,663.                         (3.1)
```

Let `A_g: Z -> Ybar_3(H1) (+) Ybar_3(H2)` be the explicit linear chain map
obtained from the five Fox substitution Jacobians, the fixed `g760`
prefixes, and the two coarse PB3 normal maps.  Equality of the five kernels
with `Gamma` supplies induced marked automorphisms of `Q`; the Fox chain
rule then makes this a single well-defined map on `Z`.  The H1/H2 part of
the complete coarse correction space is exactly

```text
Cbar_H = A_g(K).                                           (3.2)
```

There is no residual coupling problem with the two normalized-exponent
coordinates.  Theorem B gives coarse-H zero for seeds 1 and 2, while their
N-vectors are `(1,0)` and `(2,2)`.  These are a basis of `k^2`.  Thus legal
corrections already contain the full N-only summand and

```text
Cbar = A_g(K) (+) k^2,
pi(T) in Cbar  <=>  pi_H(T) in A_g(K),                    (3.3)
```

because the target has N-vector zero.  Equations (3.1)--(3.3) also give

```text
dim Cbar <= (|Q|-1)+2 = |Q|+1,
```

which supplies the missing justification for Fable's bound (5.1).

The smallest exact linear system justified by the current algebra is
therefore

```text
find z in R^2 such that
    partial(z) = 0,
    tau(z)     = 0,
    A_g(z)     = pi_H(T).                                  (3.4)
```

A spanning tree of the two-generator Cayley graph parametrizes
`ker(partial)` by exactly `|Q|+1` chord variables; the two independent rows
of `tau` leave `|Q|-1 = 1,469,663` legal degrees of freedom.  No N variable
is needed in (3.4), because the two N-only seed directions correct it
afterwards.  A smaller domain would require new information about
`ker(A_g|K)`.

The exact dual alternative is equally compact:

```text
pi_H(T) notin A_g(K)
iff there exist lambda in (Ybar_3(H1) (+) Ybar_3(H2))^*
and mu in (k^2)^* with
    A_g^*(lambda) = tau^*(mu),
    lambda(pi_H(T)) != 0.                                  (3.5)
```

Here `mu` ranges over a two-dimensional space.  Formula (3.5) is just
`K^perp=im(tau^*)`; it does not presume that the separator is Q-invariant.

## F4. What is missing from the 19-relator shortcut

The 31 coarse-visible compact seed orbits are an exact, if redundant,
generator formulation.  The compact normal-closure theorem gives

```text
K = sum_i R J_q(r_i),
A_g(K) = sum_{i in {3,4,14,16..43}} R A_g(J_q(r_i));
```

the other compact seeds have zero coarse H image.  No extra legal generator
is missing from that formulation.

By contrast, the 19 registered raw Q-relators generate `Z`, not `K`.
They are relations in `Q`, but their chosen lifts generally end at nontrivial
elements of `Gamma` and are not themselves legal words in `Omega`.  Therefore
the phrase "19 registered Q0 relator columns plus a two-dimensional
correction" is not exact if it means freely adjoining those raw columns.
The needed datum is a two-dimensional *constraint*, not two additional H
directions:

```text
tau(J_q(q_j)) = [delta_j] in Gamma/Phi(Gamma),             (4.1)
```

together with the Q-action on `Gamma/Phi(Gamma)`.  The compact defect tails
and marked action relations contain these values, but Section 5.2 does not
materialize (4.1) as a module map.  Once (4.1) is supplied, the 19-relator
Fox matrix, its module syzygies, and `tau=0` give exactly (3.4).  The
two-dimensional endpoint quotient in (4.1) must not be conflated with the
independent two-dimensional N summand in (3.3).

The other matrix which must be explicit for a finite solve is the common
chain map `A_g` (the five induced Q automorphisms and Fox Jacobians).  Equal
kernels prove that such a factorization exists; they do not by themselves
provide its matrix entries.

## F5. No paper-only decision of the full floor follows yet

The supplied invariant/coinvariant information does not decide (3.4).
The 12-key functional is deliberately not Q-invariant: Fable's own short
orbit test finds nonzero pairings for every one of the 31 coarse-visible
seed families.  It therefore cannot annihilate `A_g(K)`.  Nor can one safely
average it to an invariant functional, since the characteristic 3 divides
`|Q|`.

The five-term sequence determines `K` and its codimension, but not the image
of the specific map `A_g|K` or the class of `pi_H(T)` in its cokernel.
Similarly, the dimension of invariant forms expressed through group
cohomology does not by itself yield a physical separator: one still needs
the induced map and the target evaluation in (3.5).  Fable did not compute
the relevant Schur-multiplier direction.  Hence no invariant, coinvariant,
or cohomological shortcut to YES or NO is presently established.

This leaves one narrow exact finite problem, (3.4), rather than a search over
`Delta`.  It should not be reported as executed or decided.

## Claim boundary

- The actual rank-43 and rank-143 spans remain genuine cross-checked span
  prefixes.  The exported functional's values on the stored rank-43 basis,
  target, and remainder are now cross-checked; its annihilation of every
  possible seed-1/seed-2 successor is the audited paper theorem above.
- `T notin V0+D+C_1+C_2` is established at paper level from cross-checked
  finite premises.  The full seed-1+seed-2 lane is closed negatively.
- `T notin V0+D+sum_{i=1}^{43} C_i` is **not** established.  The full coarse
  floor and actual A0 MEMBER/NONMEMBER remain open.
- Nothing is promoted to Lean-verified status.  No COMMON word, compatible
  lift, fake witness, or Ihara witness is obtained.

`FABLE_GAP1_P5_CLOSED_SEED12_OBSTRUCTION_SOUND_COARSE_FLOOR_OPEN`

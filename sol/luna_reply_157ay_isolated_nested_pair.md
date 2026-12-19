# Luna reply 157ay: isolated nested pairs and preservation of the core section

## Verdict boundary

I use the primary paper `papers/2008.00066-what-are-gt-shadows.pdf`.  I
checked the load-bearing statements from page images, not only the broken
text extraction:

* p.29: Definition 3.2 and Proposition 3.3, including
  `N^# = intersection of the objects in GTSh^heart_conn(N)`;
* p.30: the conclusion `N^# <= N`, Corollary 3.5 (cofinality), and the
  statement of Proposition 3.6;
* pp.30--31: the proof of Proposition 3.6 (intersection of two isolated
  objects is isolated);
* pp.31--32: Proposition 3.7 and its restriction to already isolated nested
  objects;
* pp.33--34: Proposition 3.9, especially the construction of an isolated
  subgroup below a characteristic finite-index subgroup and its conclusion
  `K_PB3 <= N`.

The current 157as/157av data provide a B4-normal pair

```
C_E <= C_P <= PB4,
Q := C_P/C_E,
```

where `C_E` and `C_P` are the B4 cores of the two forget-the-fourth-strand
kernels.  They do not provide isolatedness of either core, a nonzero `Q`, or
an isolated ambient `M_B4` containing the pair.

## What the primary propositions actually imply

Write `Iso` for
`NFI_PB4^isolated(B4)`.  Proposition 3.3 says, for every B4-normal
finite-index subgroup `N`, that

```
N^# := intersection { L : L is an object of GTSh^heart_conn(N) }
```

is isolated and `N^# <= N`.  Corollary 3.5 therefore gives an isolated
refinement below any one raw object.  It does not say that the refinement
still meets a prescribed quotient nontrivially, and it does not give an
isolated object above a prescribed raw object.

Proposition 3.6 says only that if `N1,N2` are already in `Iso`, then
`N1 intersection N2` is in `Iso`.  Proposition 3.7 then supplies the ML
reduction homomorphism only for an inclusion of such already-isolated
objects.  Proposition 3.9 starts from a PB3 representation, builds a
characteristic finite-index B4 subgroup, and chooses an isolated subgroup
below it.  Its conclusion is a PB3 restriction inclusion; it does not
preserve a prescribed B4 quotient section.

In particular, the B4 core operation in 157as is a normality operation, not
an isolatedization theorem.

## The sharp operation is not a monotone construction here

For raw inclusions `N1 <= N2`, the only immediate comparison is

```
N1^# <= N1 <= N2.
```

The desired stronger relation `N1^# <= N2^#` would require `N1^#` to lie in
every object of `GTSh^heart_conn(N2)`.  Neither Proposition 3.3 nor
Corollary 3.5 supplies that.  The connected components in the two
definitions are different, and the paper gives no surjectivity or
compatibility statement taking every conjugate of `N2` to a conjugate of
`N1`.  Proposition 3.7 cannot be used to prove the missing inclusion: its
hypothesis already assumes that both endpoints are isolated and nested.

Thus `N |-> N^#` must not be used as a monotone map.  At the level of the
current data, monotonicity is an unproved extra assertion (and is to be
treated as false/UNKNOWN by a fail-closed checker), not a consequence of the
paper.

The smallest valid replacement for mere nesting is the following.  Apply
Corollary 3.5 independently to the two raw objects, obtaining
`H in Iso` with `H <= C_P` and `K0 in Iso` with `K0 <= C_E`, and set

```
K := K0 intersection H.
```

Proposition 3.6 gives `K in Iso` and
`K <= C_E`, `K <= H <= C_P`.  This is a valid isolated nested pair, but it
has no nonzero-section conclusion: `H` may already be contained in `C_E`.
The same warning applies if `H` is written as `C_P^#`; no monotonicity of `#`
rescues the lost section.

## A noncircular finite-separation theorem

The exact replacement that would preserve a section is the following.

**Finite-separation theorem.**  Let `C_E <= C_P` be B4-normal finite-index
subgroups of `PB4`, and let `M` be an isolated B4 object.  Assume there is an
isolated `H` satisfying

```
H <= M,
D := H intersection C_P is not contained in C_E.
```

Then there is an isolated `K` with

```
K <= H <= M,
K <= H intersection C_E,
```

such that

```
W_H := D/(D intersection C_E)
```

is a nonzero B4-stable subquotient of both `C_P/C_E` and `H/K`.

If the stronger inclusion `C_P <= M` is known and one can choose
`H in Iso` with `H <= C_P` and `H not<= C_E`, then `D=H` and the statement
reduces to the simpler condition `H not<= C_E`.

**Proof.**  Since `H` and `C_E` are finite-index B4-normal subgroups,
`H intersection C_E` is in the raw B4 poset.  By Corollary 3.5 choose
`K in Iso` with `K <= H intersection C_E`.  Hence `K <= H <= M`.  The map

```
D/K -> C_P/C_E,
dK |-> d C_E
```

is well-defined and B4-equivariant because `K <= C_E` and `D <= C_P`.
Its kernel is `(D intersection C_E)/K`, and its image is

```
D C_E/C_E ~= D/(D intersection C_E) = W_H.
```

The separation hypothesis makes this image nonzero.  Since `D/K` is a
subquotient of `H/K`, `W_H` is a nonzero B4-stable subquotient of `H/K` and
of `Q=C_P/C_E`.  This proves the claim.  If `Q` is elementary abelian, take
any nonzero irreducible B4-submodule of `W_H`; its preimage gives a chief
subquotient of `H/K`.  No equality `H/K=Q` was used.  QED.

This theorem is deliberately phrased with `D=H intersection C_P`: it does
not silently assume `C_P <= H` or `H <= C_P`.  If the intended construction
does require `H <= C_P`, that is an additional finite inclusion to certify,
not a consequence of Corollary 3.5.

## Why the present pair does not meet the theorem

The current artifacts leave all of the following open:

1. `Q=C_P/C_E` may be zero.  The injection into the 24 conjugate copies of
   `V` only gives an upper container; it does not exhibit a nonzero core
   element.
2. No isolated `H` with `H <= M_B4` and
   `(H intersection C_P) not<= C_E` has been supplied.  Independent
   isolated refinements can all lie inside `C_E`.
3. The proposed `M_B4` has to be an actual isolated B4 object.  The old
   PB3 intersection `K^(9) intersection N_S4` is not such a certificate,
   and Proposition 3.9 cannot promote it merely by taking a B4 core.
4. Even after a subgroup witness is found, the isolatedness of the explicit
   `K` and `H` must be certified in the paper's sense (all charming shadows
   at that target are settled), not inferred from B4-normality.

The exact finite repair certificate is therefore:

```
(a) generators and independent finite-index/B4-normality certificates for
    C_E <= C_P, plus an explicit q in C_P\C_E and the replayed B4 action on
    Q (or a certified nonzero chief subquotient);
(b) a typed isolated ambient M_B4 and an explicit isolated H with
    H <= M_B4 and D=H intersection C_P not<=C_E;
(c) an explicit isolated K <= H intersection C_E, with all three subgroup
    inclusions and the finite quotient maps independently replayed;
(d) the induced B4 action and chief filtration on
    W_H=D/(D intersection C_E), together with the five coface pullbacks.
```

For (b)--(c), a raw `N^#` label is not enough: the certificate must either
replay the finite connected component used in Proposition 3.3 or otherwise
check the settled condition.  If the construction starts from several
isolated upper constraints, their finite intersection is permitted by
Proposition 3.6, but the nonzero separation test must be rerun after the
intersection.

## Consequence for the 325 route

The 325 prime-index step does **not** require `H/K` to equal the raw core
section `C_P/C_E`.  It requires an actual isolated chain `K <= H <= M`, the
paper's functorial ML reductions, and at least 325 distinct, fully replayed
elements of `ML(K)` whose canonical roofs lie in the target image.  A finer
nonzero B4-stable subquotient `W_H` is sufficient as the chief-cell used to
construct those lifts, provided that:

* its action, coface maps, syzygies and correction quotient are those induced
  from the typed `H/K` quotient;
* every counted output is an actual charming/heart/onto, marked and
  representative-independent `ML(K)` witness; and
* its reduction to `ML(H)` and then `ML(M)` is replayed before roof
  deduplication.

An abstract embedding `W_H <= C_P/C_E`, or a zero matrix norm in `W_H`, is not
enough.  It must produce the lossless ML(K) witnesses used in the 325 count.
Once that gate is met, the prime-index argument is unchanged: if
`|ML(M)|=972`, the arithmetic subgroup has order `324`, and the reduction
image is a subgroup containing it, then 325 distinct sound roofs force the
whole 972-element target.  Equality with the raw core quotient is therefore
unnecessary, but a typed induced subquotient and its lift replay are
necessary.

The current pair has none of certificates (a)--(c), so this conclusion is
not yet available.

BLOCKER_ISOLATED_NESTED_PAIR: no certified isolated ambient/separating H and no certified isolated K below H intersection C_E; Corollary 3.5 gives only downward refinements, Proposition 3.6 only intersects already-isolated objects, and neither preserves a nonzero C_P/C_E section.

## Addendum: four-deletion direct-isolation proposal

The proposed bypass is promising, but it has a precise missing naturality
condition.  Let `pi_Q: PB3 -> Q` have kernel `N_Q`, let `d_i: PB4 -> PB3`
delete strand `i`, and put

```
q_i := pi_Q o d_i,
F_Q := (q_1,q_2,q_3,q_4): PB4 -> Q^4,
C_Q := ker(F_Q) = intersection_i d_i^(-1)(N_Q).
```

Assume for this addendum that `F_Q` is onto and that `C_Q` is in
`NFI_PB4(B4)`.  Then the first-isomorphism theorem gives an isomorphism

```
Fbar_Q: PB4/C_Q  -> Q^4.
```

For a charming shadow `S` with target `C_Q`, write its arity-four group map
as `T_S^(4): PB4 -> PB4/C_Q`, and define the four coordinate maps

```
u_(S,i) := pr_i o Fbar_Q o T_S^(4): PB4 -> Q.
```

### The conditional direct theorem

If, for every such `S` and every `i`, there is a **charming PB3 shadow**
`S_i` with target `N_Q`, together with a target automorphism (or inner
conjugacy) `a_(S,i)` of `Q`, such that the equality of homomorphisms

```
u_(S,i) = a_(S,i) o T_(S_i)^(3) o d_i                         (D)
```

holds on all of `PB4`, then B3-isolatedness of `N_Q` implies

```
ker(u_(S,i)) = d_i^(-1)(N_Q).
```

Since `Fbar_Q` is injective,

```
ker(T_S^(4))
 = intersection_i ker(u_(S,i))
 = intersection_i d_i^(-1)(N_Q)
 = C_Q.
```

Every charming shadow at `C_Q` is therefore settled, so `C_Q` is isolated.
The equality in (D) may be weakened to equality up to a target
automorphism/conjugacy because only kernels are used.  Onto-ness of the
coordinate maps follows from the onto `T_S^(4)` and the isomorphism `Fbar_Q`,
but their being *charming PB3 shadows* does not follow from onto-ness.

Thus the proposed argument is a valid theorem **conditional on (D)**.  If it
is established for both `Q=E` and `Q=P`, then `N_E <= N_P` immediately gives
`C_E <= C_P` by taking inverse images and intersections, and both endpoints
are isolated directly.  A separately certified isolated ambient
`M_B4` with `C_P <= M_B4` is still required for the full triple.

### What the primary paper gives, and what it does not give

The page-image audit is decisive here:

* p.18, Proposition 2.11, says that the arity maps are compatible "in some
  sense" with the five maps `phi_123, phi_12,3,4, phi_1,23,4,
  phi_1,2,34, phi_234` and the four lower maps in (A.18)/(A.19);
* p.19, equation (2.38), gives the actual statement for a coface
  `phi: PB_n -> PB_(n+1)`:

  ```
  g^(-1) T^(PB_(n+1))(phi(h)) g = phi(h_tilde),
  ```

  where `h_tilde` represents the lower-arity source map.  This is upward
  coface naturality, and it is only up to a conjugator `g`;
* p.20 uses (2.38) and the five coface pullbacks to characterize the source
  kernel.  No deletion map `d_i: PB4 -> PB3` occurs in that argument;
* pp.48--49, (A.16)--(A.18), define and check homomorphisms only in the
  direction `PB3 -> PB4` (and `PB2 -> PB3`).  The displayed generator table
  contains no `PB4 -> PB3` naturality statement.

Consequently, composing a PB4 source map with a `Q` coordinate produces a
homomorphism `PB4 -> Q`; it does **not** automatically produce a PB3 shadow
after `d_i`.  The target of `T_S^(4)` is `PB4/C_Q`, and the paper also does
not define a deletion functor on this truncated operad quotient.

The generator formulas make the gap concrete.  On p.14 the paper gives

```
T^(PB4)(sigma2) = phi_123(f)^(-1) (sigma2*x23^m) phi_123(f),
T^(PB3)(sigma2) = f^(-1) (sigma2*x23^m) f.
```

After deleting strand 1, the first expression carries the additional
conjugator `d_1(phi_123(f))`; it is not formally the second expression (with
the relabeling) unless a separate finite quotient calculation proves that
the conjugator has the required kernel effect.  The same issue appears on
the pure generators.  This is exactly the missing assertion (D), not a
consequence of `F_Q` being onto.

### Exact repair certificate for the direct lane

The smallest noncircular certificate that would turn the conditional theorem
into a proof is:

```
(D0) N_Q is B3-normal and isolated in a precisely defined PB3 shadow poset;
(D1) C_Q is B4-normal, F_Q is onto, and ker(F_Q)=C_Q is replayed;
(D2) for every charming S at C_Q and each i, a finite witness S_i and
     automorphism/conjugator a_(S,i) satisfy (D) on all PB4 generators,
     with the PB3 hexagons, pentagon/charming, marking, and onto gates
     replayed for S_i;
(D3) an independent finite enumeration proves that the witnesses in (D2)
     cover every charming S at C_Q, not only the genuine/arithmetic ones.
```

Checking (D2) on generators is sufficient only together with a replay of the
PB4/PB3 relations and the quotient maps; checking it on the four coface
images alone is insufficient.  A structural proof that deletion extends to
a marked morphism of the relevant truncated operads would also establish
(D2), but the primary paper does not contain that structure.

If (D0)--(D3) pass for E and P, the isolated pair `C_E <= C_P` is indeed
available without the sharp/refinement loss.  The nonzero-section gate is
still separate: one must compute `C_P/C_E != 0` and exhibit its action.  The
325 route may then use any typed nonzero induced subquotient, as in the main
reply; it does not require `C_P/C_E` to equal `H/K`.

The four-forget surjectivity assertion alone therefore improves the plan but
does not change the current verdict.

ADDENDUM_VERDICT: BLOCKER_ISOLATED_NESTED_PAIR_DIRECT_DELETE_NATURALITY

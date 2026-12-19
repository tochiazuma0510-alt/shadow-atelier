# Luna reply 157ck — B4 surgery, torsor, and one-outside-lift compression

## Verdict

The proposed compression is mathematically valid, but only after an
authenticated arithmetic outside detector is supplied.  At a fixed isolated
stage, one fully typed roof in `I_K \ A` is enough to force `I_K=X`; the
325-roof gate was a membership-free substitute for exactly this fact.  The
proof is ordinary subgroup/coset theory and does not require the paper's
TORSOR or SUBTOR theorem.

The compression also survives the cofinal compactness argument: the outside
seed may vary with the stage.  Once every stage image is all of `X`, one fixes
one roof `x in X\A`, takes its exact finite fibre at every stage, and applies
functorial finite-fibre compactness.  What is not currently available is (i)
an authenticated marked detector for membership in the actual arithmetic
subgroup `A`, (ii) a uniform all-stage typed power/norm construction, and
(iii) a proven globally cofinal B4 chief chain.  Thus this is a genuine
compression of the conditional theorem, not a present B4-B proof.

## 1. Precise one-outside-lift lemma

Let `X` be a finite group, let `A <= I <= X`, assume `[X:A]=3`, and let
`t in I\A`.  Left multiplication gives a bijection

```text
A -> A*t,       a |-> a*t.
```

It is injective by cancellation, so `|A*t|=|A|=324`.  Moreover
`A*t` is disjoint from `A`: if `a*t=a'` with `a,a' in A`, then
`t=a^(-1)a' in A`, contrary to the hypothesis.  Since `A` and `t` are in the
subgroup `I`,

```text
A union A*t subset I,
|A union A*t| = 648 > 324.
```

Equivalently, `A<I`, so `[I:A]>1`; by

```text
[X:A] = [X:I] [I:A] = 3,
```

one has `[I:A]=3`, `[X:I]=1`, and therefore

```text
I = X.
```

No normality of `A` is used.  The required paper hypotheses are only these:

1. `K` and `M` are isolated B4 Main-Line objects, so Proposition 3.7 of the
   primary B4 paper makes `ML(K)`, `ML(M)` finite groups and
   `M_(K,M):ML(K)->ML(M)` a group homomorphism;
2. hence `I_K=im(M_(K,M))` is a subgroup of `X=ML(M)`;
3. arithmetic naturality/Proposition 3.11 gives `A<=I_K`; and
4. the accepted orders give `|X|=972`, `|A|=324`.

The phrase “fully typed” is load-bearing only in proving that the proposed
roof really is `t=M_(K,M)(z)` for some `z in ML(K)`.  Once that is proved,
the displayed coset argument is complete.

The set `A*t` is of course an ordinary left `A`-torsor, but this is not the
paper's TORSOR theorem.  That theorem concerns the settled group acting on a
fixed kernel fibre of `GT(N)`, and SUBTOR concerns images of a subgroup from
an isolated refinement.  Neither theorem is needed here.  They also do not
manufacture `t`, prove `t notin A`, or replace the typed B4 gate.

## 2. Replacement of the 325 gate and fixed-root recovery

Let

```text
M = K_0 >= K_1 >= K_2 >= ...
```

be a nested, genuinely cofinal family of isolated B4 objects with the exact
Main-Line reductions.  Suppose that at each required stage a construction
produces a possibly stage-dependent element

```text
z_j in ML(K_j),
t_j = M_(K_j,M)(z_j) in X\A.
```

The lemma gives `I_(K_j)=X` separately for every `j`.  The elements `t_j`
need not agree and need no transition maps between them: their sole role is
to prove stage surjectivity.

Now choose one fixed `x in X\A`.  Mathematically this choice exists because
`|A|<|X|`; for a lossless certificate one may use the first authenticated
outside roof.  Put

```text
F_j(x) = {g in ML(K_j) : M_(K_j,M)(g)=x}.
```

Since `I_(K_j)=X`, every `F_j(x)` is nonempty.  Proposition 3.7 gives the
functorial transition maps and the composition identity.  A deepest element
at depth `n` reduces to a compatible prefix through every earlier level, so
every finite prefix set is nonempty.  The fibres are finite; hence the
finite-branching tree has an infinite branch.  Cofinality promotes that
branch from the chosen chain to the full isolated inverse system, and
Theorem 3.8/Corollary 3.13 identifies it with a profinite genuine lift of
the fixed `x`.

Thus the per-stage contract really changes from

```text
325 distinct fully typed roofs, with no arithmetic membership test
```

to

```text
one fully typed roof plus an authenticated proof that this roof is outside A.
```

It does not remove any of the following hypotheses: exact isolated objects,
functorial reductions, finite fibres, prefix stability, a uniform statement
at every required stage, and global cofinality.  One outside lift at one
stage is only a finite-stage result.  The restricted dihedral chain recorded
in 157bz is not globally cofinal, so the existing artifacts cannot yet use
this compactness conclusion.

## 3. What the frozen structure does and does not identify about A

Write the accepted marked roof structure as

```text
X = (V semidirect <h>) x <z>,
V = C9 x C9,  |h|=6,  |z|=2,
```

where `h` acts diagonally by a unit `q` of order six modulo 9.  The frozen
group calculation in 157bu gives

```text
[X,X]=V,       Phi(X)=3V,       |Phi(X)|=9.
```

The canonical addendum and accepted arithmetic field package give the
abstract order

```text
|A| = 12*9*9/3 = 324
```

and, at theorem level, the full cyclotomic `U=C6` projection and the external
quadratic factor.  Over `Q(zeta_9)`, the Kummer kernel has order 27 and maps
onto each of the two `C9` factor kernels.  These facts still do not select
the corresponding marked subgroup of the 972 canonical roofs.

### 3.1 The proposed subgroup and `h^2` detector are not valid

One may not identify

```text
A = (V semidirect <h^3>) x <z>.
```

That subgroup has the right scalar order 324, but its projection to the
marked `C6` is only `<h^3>` of order two and its Kummer kernel is all of
`V`, of order 81.  It is incompatible with the accepted full cyclotomic
projection and the order-27 compositum kernel.  It was legitimate in 157bu
only as an abstract countermodel to the much weaker axioms
`A<=I_K<=X` plus the two orders; it is not an identification of the actual
arithmetic image.

In fact the accepted full `C6` projection gives the opposite conclusion
about the suggested element.  Let `B=A intersect (V x <z>)`.  Then
`|B|=324/6=54`, so `B` is an index-three subgroup of the abelian group
`V x C2`.  Therefore

```text
3V x <z> <= B.
```

Choose `(v,h^k,z^e) in A` whose `C6` coordinate is a generator, so
`k=1` or `5`.  Its square is

```text
((1+q^k)v, h^(2k), 1).
```

For either generator `q^k` of `(Z/9)^*`, `1+q^k` is divisible by 3.
The vector term is therefore in `3V<=B` and can be cancelled inside `A`.
Thus `h^(2k) in A`, and hence

```text
h^2 in A.
```

So `h^2 notin A` is not an available outside certificate.  If one declines
to regard the marked cyclotomic projection as authenticated, the conclusion
weakens to “membership of `h^2` is unproved”, never to “outside”.

This does not contradict `|X^2|=243`: because `243` does not divide `324`,
the subgroup generated by all squares is not contained in `A`, so at least
one square value is outside.  That is an existential statement, not an
identifier for which square is outside.  A construction that typed-lifts a
generating set for all of `X^2` could use the older subgroup-order shortcut;
the proposed **one-square** compression still needs the arithmetic detector.

### 3.2 Even the field degrees leave genuine marked ambiguity

Let coordinates on `V` be `(r,s) modulo 9`.  The two scalar-stable subgroups

```text
W_+ = {(r,s): r+s = 0 mod 3},
W_- = {(r,s): r-s = 0 mod 3}
```

both have order 27, contain `3V`, and project onto each `C9` coordinate.
Consequently

```text
A_+ = (W_+ semidirect C6) x C2,
A_- = (W_- semidirect C6) x C2
```

both have order 324, full `C6` and `C2` projections, and the same two degree-9
factor projections with intersection degree three.  They disagree on
membership of marked elements of `V`.  Twisting the chosen complement gives
further marked possibilities.  The scalar `r=3` records the size of the
Kummer relation, not its signed line or its placement in the canonical D972
coordinates.

This is why the order theorem accepted in 157bt does not supersede the
membership gap in 157ae.  A lossless restriction-map/Kummer-relation bridge
to the canonical roof keys is still absent.

### 3.3 The smallest exact surgery detector

Because `A` has prime index, it is maximal.  Hence the finite-group Frattini
subgroup lies in it:

```text
Phi(X)=3V <= A.
```

Therefore membership is detected exactly after the Frattini surgery:

```text
t in A  iff  t*Phi(X) in A/Phi(X),
|X/Phi(X)|=108,  |A/Phi(X)|=36.
```

An authenticated marked subgroup `A/Phi(X)` in this 108-element quotient is
thus sufficient; a 324-row list is not necessary.  But its order 36 alone is
not sufficient.

There is an even smaller equivalent crown description once the full
cyclotomic projection is used.  Such an `A` cannot be normal: a normal
index-three subgroup would contain `[X,X]=V`, and its `C3` quotient would
come from `C6 x C2`, forcing the `C6` projection of `A` to have order two,
contrary to arithmetic surjectivity.  Hence the coset action is a surjection

```text
rho_A : X -> S3,
A = rho_A^(-1)(Stab(point)).
```

A marked `rho_A` together with the distinguished point is an exact Boolean
outside detector.  Equivalently, one may give the marked nonzero linear
Kummer functional on `V/3V` and the complement/coset phase selecting the
stabilizer.  None of those marked data is determined by `|A|=324`, by
`r=3`, or by the abstract isomorphism type of `X`.  Assuming a normal
`C3` quotient would erase precisely the nonnormal possibility forbidden by
the task.

Frattini surgery therefore compresses an already identified arithmetic
subgroup; it does not identify that subgroup.  TORSOR/SUBTOR has the same
limitation: it organizes fibres and orbit sizes after the acting arithmetic
subgroup is known, but supplies no arithmetic membership map.

## 4. Exact one-seed chief-step target

At every chief step `K<=H<=M`, a power/norm construction must output all of
the following as one authenticated object.

1. **Typed source and object data.** Exact isolated B4 manifests for
   `K<=H<=M`, the paper's Main-Line maps, and the authenticated H-level
   source from which the correction starts.
2. **Complete obstruction cancellation.** The actual crossed-cocycle/norm
   identity on every elementary chief component, including Jordan terms and
   a common exponent, or the ordered nonlinear replay for a nonabelian chief
   factor.  A matrix residual or a raw roof power is not enough.
3. **Actual reconstructed element.** A lossless `z in ML(K)`, not just a
   vanishing candidate class, and its exact canonical reduction
   `t=M_(K,M)(z)` in the frozen multiplication convention.
4. **Literal B4 typing.** Both hexagons, marking, onto/charming/heart,
   representative independence, PB3/PB4 relations and syzygies, and the one
   pentagon with all five literal A.18 coface substitutions.  A reverse-rho
   norm, an old rho-orbit 158 ideal, or a finite necessary obstruction alone
   is not the literal A.18 typed gate.
5. **Outside certificate.** Independent replay that `t notin A` using the
   authenticated `A/Phi(X)` subgroup, marked `S3` coset action, or an
   equivalent typed arithmetic restriction map.  Outside status must be
   checked after every moving-root correction and power; it is not preserved
   automatically by powering.
6. **Fail-closed reduction data.** Composition with the previous stage,
   source/target conventions, prefix stability, and digests sufficient for
   an independent checker to reject an untyped, duplicate, or convention-
   shifted roof.

Items 1--4 and 6 are what the power/norm construction must supply.  Item 5
is the irreducible arithmetic input.  The surgery/coset lemma supplies only

```text
t in I_K\A  =>  A union A*t subset I_K  =>  I_K=X.
```

It cannot produce the typed lift, make a necessary A.18 finite obstruction
sufficient, select the arithmetic Kummer line, prove outside status, or prove
cofinality and the uniform induction.

## 5. Shortest honest theorem chain to B4-B

If an exact arithmetic detector and a uniform typed one-seed construction
are available, the shortest chain is:

```text
for every stage j:
  z_j in ML(K_j),  t_j=M_(K_j,M)(z_j) notin A
  => t_j in I_(K_j)\A
  => A < I_(K_j) <= X
  => [X:A]=3 gives I_(K_j)=X;

choose one fixed x in X\A;
I_(K_j)=X for all j => F_j(x) is nonempty and finite for all j;
Main-Line functoriality => every finite compatible prefix exists;
finite-fibre compactness + global cofinality => a full inverse-limit lift of x;
Theorem 3.8/Corollary 3.13 => x is a genuine profinite B4 shadow;
x notin A => the lift is nonarithmetic => B4-B.
```

Different outside seeds at different levels are therefore harmless.  They
are discarded after proving the corresponding stage image is `X`; the
compactness branch is built over the separately fixed roof `x`.

The smallest missing *arithmetic data* is an authenticated marked
`A/Phi(X)<=X/Phi(X)` (or equivalently the marked `S3` coset action and
stabilizer) bound to the canonical 972 roofs.  The smallest missing
*construction theorem* is a uniform rule producing one complete literal-
A.18 typed `ML(K)` element outside that subgroup at every member of a proven
globally cofinal isolated chief system.  Current scalar counts, the abstract
group structure, and the present finite-stage power/norm candidates supply
neither item.

No local GAP, Git, GHA, or implementation action was used.

B4_SURGERY_TORSOR_POWER_CONDITIONAL

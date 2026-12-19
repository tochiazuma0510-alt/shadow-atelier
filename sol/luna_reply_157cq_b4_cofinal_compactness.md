# 157cq: literal B4 chief steps and cofinal compactness

Status: `TERMINAL_CONDITIONAL`.  The paper-level facts and the additional
literal stage hypothesis are separated below.  No unconditional B4-B result
is claimed.

## 1. Exact window poset and reduction direction

Put `G=B4` and `H=PB4`.  In the notation of *What are GT-shadows?*,

```text
NFI_H(G) = { N normal in G : [G:N] is finite and N <= H }.
I4       = { N in NFI_H(G) : N is isolated }.
I4(M)    = { K in I4 : K <= M }.
```

The roof `M` is assumed to be an isolated object.  `Isolated` here is the
paper's isolated GT-shadow condition; an arbitrary finite-index normal
subgroup is not automatically an object of `I4`.

The order is subgroup inclusion.  Thus `K <= N` means that `K` is the finer
and lower window.  The reduction maps go from finer to coarser:

```text
P_{K,N}:  G/K   -> G/N
ML_{K,N}: ML(K) -> ML(N)       (K <= N).
```

For `K <= N <= L`,

```text
ML_{N,L} o ML_{K,N} = ML_{K,L}.                         (1)
```

This is the covariant map on the inclusion poset; it is the bonding direction
when a compatible family is written as an inverse-limit family.

The source facts are Proposition 3.3 and Corollary 3.5 (isolated objects are
cofinal among finite-index normal windows), and Proposition 3.6 (intersections
of isolated windows are isolated), PDF pp. 29--30 of arXiv:2008.00066.
Therefore `I4` is downward directed.  A subfamily `C` of `I4(M)` is cofinal
below `M` only when

```text
for every K in I4(M), there is C in C with C <= K.     (2)
```

A special chain is not cofinal merely because its index tends to infinity.

## 2. Roof images, arithmetic inclusion, and the 325 certificate

For `K in I4(M)`, set

```text
rho_{K,M} = ML_{K,M},
I_K       = image(rho_{K,M}) <= ML(M).                  (3)
```

Under the frozen identification `X=ML(M)`, `|X|=972`, and `|A|=324`, the
index of `A` in `X` is 3.  Once `A <= I_K <= X` is known, `I_K` is either
`A` or `X`.  Thus one element of `I_K \ A`, or 325 distinct **roof images**
in `I_K`, forces `I_K=X`.  325 typed elements of `ML(K)` whose roof images
collide do not force this.

The canonical source checks both required claims:

* Proposition 3.7, PDF pp. 31--32, defines `ML_{K,N}` as a group homomorphism
  in equation (3.6), gives composition in equation (3.7), and identifies the
  map with the projected typed map `P_{K,N} o T_{m,f}` in equation (3.8).
  Hence `I_K` is a subgroup.
* Proposition 3.11, PDF pp. 36--37, gives the commuting arithmetic/natural
  projection diagram; equation (3.18) is the displayed commutation.  If `A`
  is the image at `M` of the same canonical map
  `G_Q -> widehat(GT) -> ML(M)`, the arithmetic `K`-component maps to the
  arithmetic `M`-component.  Hence `A <= I_K`.

The latter inclusion is conditional on using that arithmetic map and the same
marking/type conventions.  An abstract subgroup of order 324 is not covered
by Proposition 3.11 merely because it has that order.

## 3. The weakest terminal hypothesis and a stronger uniform route

For `h in ML(K)`, define `roof(h)=rho_{K,M}(h)`.  `Typed` means literal
membership in the finite-stage `ML(K)`/`GT^diamond(K)` predicate, not merely
an equal Burau or permutation image.  The output must retain the marking and
`m` congruence, charming/onto conditions, representative independence, all
B4 coface/deletion relations, both reduced hexagons, and the pentagon.  A
defect that is only zero modulo a relation is not automatically a typed
correction.

The genuinely weakest hypothesis for the terminal conclusion fixes one target
`x` outside the arithmetic subgroup:

```text
SINGLE(x):
  x is one fixed element of X \ A, and there is a downward-directed cofinal
  family C <= I4(M) such that F_C(x) is nonempty for every C in C.  (4)
```

This asks for one typed lift at each stage for one target only.  It does not
ask for a lift of a specified parent or for lifts of any other roof point.
Sections 5 and 6 prove directly that `SINGLE(x)` implies B4-B.

A stronger, reusable all-roof statement is:

```text
STEP:
  There is a downward-directed cofinal family C <= I4(M) such that
  for every C in C and every x in X, there is a literal typed h_C in ML(C)
  with ML_{C,M}(h_C) = x.                               (5)
```

Equivalently, `I_C=X` for every `C in C`.  The quantifier over `C` includes
arbitrary isolated B4-stable refinements, including entangled kernels.  No
factorisation into coordinate kernels, product presentation of a chief
quotient, or Cartesian choice of distinct `m` residues is allowed.

For a finite chain, (5) is enough: choose a lift at its common finest member
and reduce it to all earlier members.  It does not require a lift of every
preselected parent.  Such a parent-preserving property is stronger and is
not a hypothesis of the terminal compactness theorem.

The 325 certificate proves the stronger `STEP` when, at every `C`, the literal construction
gives 325 distinct roof images and the canonical inclusion `A <= I_C` holds.
Since `[X:A]=3`, this gives `I_C=X`.

If 157co/157cp establish `STEP` by chief steps, their output must be a typed
lift for every target `x` at every arbitrary entangled `C`.  To prove the
terminal theorem for one target, it is enough for the same construction to
establish `SINGLE(x)`.  Neither route needs a lift over every prescribed
parent.  An ambient chief calculation is still insufficient unless it proves
the relevant literal stage statement.

## 4. First-bad refinement and chief factors

Let `K' <= K` be finite-index subgroups normal in `B4`.  Conjugation acts on
the finite quotient `Q=K/K'` by

```text
g . (k K') = (g k g^{-1}) K'.
```

This is well-defined because both subgroups are B4-normal.  A finite
B4-chief series exists by repeatedly taking a minimal nontrivial
B4-invariant normal subgroup of the current quotient.  Its preimages give

```text
K' <= R_0 normal_B4 R_1 normal_B4 ... normal_B4 R_s = K.
```

with each `R_i/R_{i-1}` minimal among nontrivial B4-invariant normal sections.
An abelian section is an elementary abelian p-group and hence a B4-module.
A nonabelian chief factor is generally a direct power of a simple group, so a
module/norm argument needs an additional linearisation theorem.

To reduce a first bad stage to a chief factor while proving `SINGLE(x)` (or
the stronger `STEP`), the following conditions are required:

1. The obstruction to producing a typed lift for a fixed target `x` is a
   finite object `O(K,K';x)` with a B4-equivariant filtration induced by the
   chief series displayed above.
   All coface, hexagon, pentagon, marking, and representative relation
   subgroups are invariant under the same action.
2. The defect of the attempted stage construction descends to the section
   quotients, and the filtration is exact enough that vanishing on every
   section implies vanishing in the full obstruction.  Equality only in a
   Burau target is insufficient.
3. A nonzero defect in a minimal section has an allowed typed B4-equivariant
   correction which produces at least one typed lift at target `x`.  It need
   not lift an arbitrarily prescribed parent.  In particular, zero modulo
   `d_0(QBrun_5)` is not literal identity without this correction theorem.
4. Each section preimage is itself an allowed isolated window, or there is an
   isolation-preserving refinement that retains the nonzero section and
   commutes with every `ML` reduction.  Normality alone does not provide this.

Under 1--4, take the first bad stage in an attempted construction for `x` and
then the least filtration index where its defect is nonzero.  Minimality puts
the defect in one chief section `R_i/R_{i-1}`; condition 3 supplies a typed
lift, contradicting that it was the first bad stage.  This proves the
first-bad reduction conditionally and proves the relevant stage statement, not
a parent-preserving lifting statement.

Without 1--4, the reduction does not follow from finite group theory.
Corollary 3.5 gives an isolated subgroup below a prescribed finite-index
normal subgroup but does not preserve a chosen nonzero chief section.
Proposition 3.6 preserves isolatedness under intersection but does not
preserve a section or obstruction class.  Hence a composition series of
`K/K'` cannot be assumed compatible with literal B4 typing.  The ambient
`C2^24` calculation is not by itself the obstruction object in condition 1;
its identification with the typed correction quotient, full B4 action, and
section-preserving correction remain separate obligations.

## 5. Finite fibres and compactness

Fix `x in X \ A`.  For every `K in I4(M)`, define the finite fibre

```text
F_K(x) = { h in ML(K) : rho_{K,M}(h) = x }.             (6)
```

For `K' <= K`, define

```text
b_{K',K}: F_{K'}(x) -> F_K(x),
b_{K',K}(h) = ML_{K',K}(h).                              (7)
```

Equation (1) makes (7) well-defined and gives

```text
b_{K'',K} = b_{K',K} o b_{K'',K'}  for K'' <= K' <= K.  (8)
```

For a finite chain `M=K_0 >= ... >= K_r` (in `C`, or after choosing a
member of `C` below its finest member), define

```text
P_r(x) = { (h_0,...,h_r) : h_i in F_{K_i}(x),
            b_{K_{i+1},K_i}(h_{i+1}) = h_i }.            (9)
```

`SINGLE(x)` makes `F_{K_r}(x)` nonempty (and the stronger `STEP` does so for
every target).  Choosing one `h_r` and reducing it to all earlier indices
makes `P_r(x)` nonempty.  This is a single common-finer lift,
not a sequence of choices for unrelated parents.  For a countable descending
cofinal chain, the finite prefix sets form a finitely branching tree and
König's lemma gives a coherent branch.

For the full directed system, take the product of the finite fibres over all
`K in I4(M)`.  For every comparable pair impose the closed condition

```text
C_{K',K} = { (h_L)_L : b_{K',K}(h_{K'}) = h_K }.         (10)
```

Consider finitely many conditions and let `S` be all windows appearing in
them.  Downward directedness and cofinality give one `C_S in C` with
`C_S <= K` for every `K in S`.  If `C` is not closed under intersections,
first choose an isolated common refinement in the full poset and then choose
a member of `C` below it.  `SINGLE(x)` gives one typed `h_{C_S} in F_{C_S}(x)`.
Taking `S={K}` in particular shows that every full-system fibre is nonempty.
Set

```text
h_K = b_{C_S,K}(h_{C_S})  for every K in S.               (11)
```

For every listed equation `K' <= K`, (8) gives

```text
b_{K',K}(h_{K'}) = h_K.                                  (12)
```

Thus all finite compatibility conditions are simultaneously witnessed by one
`h_{C_S}`.  This is the finite-intersection argument; it does not replace
coherence by unrelated pairwise liftability.  Compactness of the product of
finite discrete sets then gives

```text
inverse_limit_{K in I4(M)} F_K(x).                        (13)
```

If a compatible family is first constructed only on `C`, extend it to the
full isolated system as follows.  For `K in I4(M)`, choose `C_K in C` with
`C_K <= K`, and put `h_K=b_{C_K,K}(h_{C_K})`.  Two choices agree after taking
a common finer member of `C`, using (8); if they are incomparable, take an
isolated common refinement and use cofinality once more.  The same calculation
proves every comparable-pair equation in the full system.  Without (2), a
family on the selected subsystem proves only survival there.

The paper's inverse-limit theorem (Theorem 3.8; statement and proof across
PDF pp. 33 and 36--38) and the survival formulation (Definition 3.12 and
Corollary 3.13, PDF p. 38) identify this compatible family with a genuine
profinite B4 shadow at the roof, once the required isolated windows are
covered.

## 6. Terminal conditional theorem

Assume the frozen roof data are literal: `M` is an isolated B4 window,
`X=ML(M)` is the typed roof of order 972, `A` is the canonical arithmetic
image at `M` of order 324, and the maps and composition law in Section 1
apply.  Assume the full directed family `I4(M)`, or a cofinal family satisfying
(2).  The weakest terminal assumption is:

* there is one fixed `x in X \ A` for which `SINGLE(x)` holds, with literal
  typed output at every arbitrary entangled member of the cofinal family and
  all marking/coface/hexagon/pentagon/onto/representative gates; if chief
  factors are used, conditions 1--4 in Section 4 are part of that proof.

Then Sections 5 and the source inverse-limit theorem produce a genuine typed
B4 shadow whose `M`-component is this fixed `x`.  Since `x` is outside the
arithmetic image, this is the terminal nonarithmetic conclusion `B4-B`.

The stronger all-roof `STEP` route is sufficient because it implies
`SINGLE(x)` for every `x in X`.  In particular, the 325-at-every-cofinal-stage
route proves `I_C=X` at each stage by Section 2, hence proves `STEP`; Section 5
then supplies the coherent family by common refinements and compactness.  No
preselected parent lift is required.

TERMINAL_CONDITIONAL

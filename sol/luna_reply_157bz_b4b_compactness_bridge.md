# Luna reply 157bz - B4-B one-lift and compactness bridge

## Verdict

The finite-to-profinite implication can be stated exactly, but the current
record does not satisfy its all-level hypotheses.  In particular, a 325 pass
at one finite object is a valid prime-index surjectivity certificate at that
object; it is not by itself a profinite lift.  The currently constructed
all-972 thread is cofinal only in the dihedral refinement subsystem, and the
first B4 chief module is still a candidate rather than a typed Main-Line
chief factor.

The strongest sound result is the following conditional theorem.

> If (M) and a nested cofinal family (K_0=Mgeq K_1geqcdots) are
> isolated PB4 objects, (X=ℓ(K_0)=operatorname{ML}(M)) is the exact
> 972-element roof group, (Aleq X) is the typed arithmetic image of order
> 324, and every stage supplies at least 325 distinct roofs of actual
> (operatorname{ML}(K_j))-elements, then the exact finite reduction maps
> and finite compactness produce a compatible lift of any fixed
> (xin X\setminus A).  That compatible family is a genuine profinite
> shadow.

The quoted theorem is not yet an unconditional B4-B certificate for the
current artifacts.

## 1. What the primary paper actually supplies

I checked the page images of `papers/2008.00066-what-are-gt-shadows.pdf`.
The relevant statements are:

* Proposition 2.22, p. 28, makes the charming shadows a groupoid, with
  composition and inverses.
* Proposition 3.1 and Definition 3.2, pp. 29-30, give finiteness of each
  connected component and define settled and isolated objects.  Proposition
  3.3, Corollary 3.5, and Proposition 3.6 say respectively that isolated
  objects are produced below finite-index objects, that they are cofinal,
  and that finite intersections of isolated objects are isolated.  Thus the
  isolated PB4 poset is directed and cofinal; a selected named family is not
  automatically cofinal in it.
* Proposition 3.7, pp. 31-32, defines the finite group
  (operatorname{ML}(K)=operatorname{GT}^{\diamond}(K)) for isolated (K),
  the homomorphism
  [
       \mathcal M_{K,N}:\operatorname{ML}(K)\longrightarrow
       \operatorname{ML}(N),
  ]
  and the composition identity (3.7) for (K\leq N\leq L).  Equation
  (3.10) proves that this is a group homomorphism, not merely a map of
  finite sets.
* Proposition 3.9, pp. 33-34, gives an isolated PB4 refinement below a
  prescribed finite PB3 kernel.  It does not identify a particular raw PB3
  window with the induced PB3 target of that refinement.
* Proposition 3.11, p. 36, gives the commuting diagram for every
  (widehat{GT})-element and every isolated (K); (3.18) is the pointwise
  commutation identity.  The proof of Theorem 3.8, pp. 36-38, constructs the
  group homomorphism
  [
       \widehat{GT}\longrightarrow
       \varprojlim_{K\in\operatorname{NFI}^{\rm isolated}_{PB_4}(B_4)}
       \operatorname{ML}(K),
  ]
  and proves it is an isomorphism.
* Equation (3.24), Definition 3.12, and Corollary 3.13, p. 38, identify the
  natural finite reduction and say that survival through every lower finite
  object is exactly genuineness.

These statements are the only compactness bridge needed after the exact
finite ML objects and maps have been built.  They do not turn a raw roof
table, a Burau tuple group, or a power residual into an ML object.

## 2. The exact finite sets and bonding maps

Fix one roof element (x\in X), where (X=\operatorname{ML}(M)).  For a
typed isolated (K\leq M), define the finite fibre

\[
 F_K(x):=\{h\in\operatorname{ML}(K):
          \mathcal M_{K,M}(h)=x\}.
\]

For nested isolated objects (K'\leq K\leq M), the transition map is the
restriction

\[
 \rho_{K',K}:F_{K'}(x)\longrightarrow F_K(x),
 \qquad h\longmapsto\mathcal M_{K',K}(h).
\]

It is well-defined because Proposition 3.7 gives

\[
 \mathcal M_{K,M}\circ\mathcal M_{K',K}
 =\mathcal M_{K',M}.
\]

The sets are finite because every (operatorname{ML}(K)) is finite.  A
lossless prefix set at depth (n) is

\[
 P_n(x)=\{(h_0,\ldots,h_n): h_j\in F_{K_j}(x),
       \rho_{K_{j+1},K_j}(h_{j+1})=h_j\text{ for }j<n\}.
\]

For an exact nested chain, nonemptiness of (F_{K_n}(x)) gives a compatible
element of every (P_n(x)) by reducing the deepest element through all
earlier levels.  Hence if every (F_{K_n}(x)) is nonempty, every finite
prefix set (P_n(x)) is nonempty.  The finitely branching tree of all
prefixes then has an infinite branch by the finite-branching Konig lemma.
The branch is a compatible element of the inverse limit.

There are two important qualifications.

1. Mere nonemptiness of unrelated finite lists is insufficient.  For
   arbitrary lists, maps between successive lists can have incompatible
   images, even though every list is nonempty.  A GHA output that only says
   `count > 0` at each depth has not established an inverse limit.
2. Surjectivity of every adjacent fibre map is stronger than necessary for
   the exact fibre construction above.  Total functorial reduction maps plus
   nonempty exact fibres at every depth already make every finite prefix
   nonempty.  If the producer does not expose exact ML fibres and their
   reductions, then it must instead prove finite-prefix nonemptiness (or
   provide surjective bonding maps).  A list of unrelated 325 witnesses at
   different depths cannot replace this.

For the full isolated poset rather than a chain, a cofinal chain is enough:
given an isolated (K\leq M), choose (j) with (K_j\leq K), and define

\[
 h_K:=\mathcal M_{K_j,K}(h_j).
\]

Functoriality makes this independent of the sufficiently deep choice of
(j).  Without a cofinality theorem this construction only gives a point in
the restricted inverse limit.

## 3. Exactly what 325 proves at one stage

For an actual typed isolated (K\leq M), put

\[
 I_K:=\operatorname{im}(\mathcal M_{K,M})\leq X.
\]

The subgroup assertion is a direct consequence of Proposition 3.7.  The
arithmetic inclusion (A\leq I_K) follows from Proposition 3.11, provided
that (A) is the image of the same typed (G_{\mathbb Q}\to\widehat{GT})
map and the object/reduction conventions are identical.  These are theorem
hypotheses, not fields that can be inferred from a row count.

Let (Y_K) be the set of *distinct canonical roofs* obtained by reducing
fully replayed elements of (operatorname{ML}(K)).  If

\[
       Y_K\subseteq I_K,qquad |Y_K|\geq325,
\]

then (I_K\neq A), because (|A|=324).  Since

\[
 [X:A]=972/324=3,
 \qquad A\leq I_K\leq X,
\]

the subgroup interval has only (I_K=A) and (I_K=X).  Therefore

\[
       I_K=X.
\]

This is the exact 325-to-972 implication.  It does not require knowing
which of the 325 rows are arithmetic.  It does require every counted value
to be the roof of a complete typed ML(K) witness; duplicate paths, raw
Burau outputs, matrix residuals, or untyped powers do not count.

At this stage, (325>324) also directly implies that at least one of the
counted roofs lies in (X\setminus A).  Alternatively, after (I_K=X) one
may choose any fixed (x\in X\setminus A) and obtain a nonempty (F_K(x)).
The two statements must not be confused:

* one finite outside lift at one (K) is not yet a profinite lift;
* one compatible lift in the full inverse limit with roof (x\notin A) is
  already terminal.  If
  (I=\operatorname{im}(\widehat{GT}\to X)), then
  (A\leq I\leq X), and the same index-three argument gives (I=X).

To continue after a first chief stage (K_j\), either repeat the 325 gate at
the next exact chief refinement (K_{j+1}), or directly construct a
(K_{j+1})-lift of the *same frozen roof* (x) (and, for a selected path,
an extension of the current prefix).  It is not enough to obtain a different
outside roof at each stage.  If every exact stage has (I_{K_j}=X), then
the fixed (x) has a nonempty fibre at every stage and the preceding
compactness argument applies.

## 4. Chief factor and obstruction module: the strongest supported target

The closest finite elementary extension is the pinned PB3 model

\[
  1\longrightarrow V\longrightarrow E\longrightarrow
  P=\operatorname{PSL}(2,8)\longrightarrow1,
  \qquad |V|=2^6,
\]

with (|E|=32256), (V\simeq C_2^6), and a nonsplit extension.  The
phase-2b record has 432 settled source rows, 54 target keys, and the
(W=K^{(9)}\cap N_E) finite candidate has a 972-element reduction image
with eight source rows per target.  This is a useful PB3 source/module
profile; it is not yet a typed B4 (operatorname{ML}(K)\tooperatorname{ML}(M))
325 certificate.

For the B4 route, the strongest currently supported finite module is the
four-deletion core candidate

\[
       C_P/C_E\simeq V^4\simeq(C_2)^{24},
\]

with the (S_4=B_4/PB_4) coordinate action.  The four-deletion/Goursat and
nonsplitting argument in the accepted core audit removes the diagonal-strip
objection, subject to its finite input receipt.  This is an ambient B4
module candidate, not yet a chief factor.  The first actual B4 chief factor
must be a minimal nonzero B4-stable subquotient of this module (or of the
typed refinement actually selected); it must not be declared to be the raw
six-dimensional (V) without computing the B4 action.

There is an additional typing obstruction.  For a B4 core (C_N), the
induced PB3 subgroup in the 2008 construction is the twenty-condition object

\[
 (C_N)_{PB_3}
 =\bigcap_{i=1}^4\bigcap_{\phi\in A.16}(d_i\circ\phi)^{-1}(N).
\]

For the present (M=K^{(9)}\cap N_{S_4}), the central element (c) is a
strictness witness: ((C_M)_{PB_3}<M).  Thus the canonical 972 (M)-roof
cannot simply be identified with the induced roof of the B4 core.  A new
typed (K\leq H\leq M) triple or a direct ML replay is required before the
(C_2^{24}) module can feed the 325 argument.

The obstruction on which a power may act is also larger than (V) or
(V^4).  At a genuine elementary chief step it must be a fully typed
quotient of a complex of the form

\[
 C^0_{\rm gauge}\longrightarrow C^1_{\rm gen}
 \longrightarrow C^2_{\rm rel}\longrightarrow C^3_{\rm syzygy},
\]

where (C^2_{\rm rel}) contains the PB3/PB4 relation cells, both hexagons,
and the one literal five-coface pentagon word, together with all marking,
onto, representative, and relation-syzygy data.  The five cofaces are not
five independent pentagon equations.  A class in a guessed residual triple
is not enough; vanishing must be equivalent to reconstructing an actual
typed ML(K) element.  This full obstruction quotient and that equivalence
are not supplied by the current C2^6 profile.

## 5. The strongest honest power substitution

Let (V_0) be an actual elementary-abelian chief factor of the typed
obstruction quotient, let (T_y) be the exact action of a typed loop (y),
and let (β_y) be the complete obstruction class.  The required power law is

\[
 [\beta_{y^n}]
   = S_n(T_y)[\beta_y],
 \qquad S_n(T)=1+T+\cdots+T^{n-1}.
\]

If (d=\operatorname{ord}(T_y)) and the coefficient characteristic is (p),
then the universal elementary-factor choice

\[
                 n=p,d
\]

gives (S_n(T_y)=0).  This is valid only after the full crossed-cocycle
identity and the lift/zero-class equivalence have been proved.  For several
chief components, the exponent must be a common multiple of all (p_i d_i)
or the exact per-source class must be checked.

The phase-2b six-dimensional profile has operator orders

\[
        1,2,3,6,9,
\]

and least annihilator observations (2,3,4,6,9,12).  Thus its universal
characteristic-two fallback is

\[
        \{2,4,6,12,18\},
\]

not the older ({2,3,4,7,9\}) proposal.  This numerical profile cannot be
transferred to the B4 chief factor without recomputing the induced action;
for (V^4), the correct order list may change.

For an outside row, the strongest currently supported *candidate* is the
moving-root substitution

\[
       y=a\,x\quad(a\in A),\qquad z=y^n,
\]

where the product is the exact typed groupoid/ML product, (n) is chosen
from the exact norm condition, and (z\notin A) is checked.  Since (A) is
a subgroup, (x\notin A) implies (a x\notin A), but it does not imply
((a x)^n\notin A).  Outside membership must therefore be tested after
powering.  If the roof itself must remain the fixed (x), the conditional
CRT alternative is

\[
       n\equiv1\pmod{\operatorname{ord}(x)},
       \qquad n\equiv0\pmod p,
\]

when these congruences are compatible and the obstruction class is fixed by
the action.  A nested path must additionally preserve the already settled
prefix images, so the modulus is the lcm of all previous roof/action orders.
For (p\mid\operatorname{ord}(x)), CRT does not provide this fixed-roof
choice; the moving-root output and its outside status must be enumerated.

In particular, powering a roof word does not create a lower-level lift.  The
source must already be an element of (operatorname{ML}(K)), and the power
must be replayed through both hexagons, the one pentagon, all five cofaces,
onto/charming/heart, marking, representative independence, and reduction.
There is no additive norm for a nonabelian chief factor (S^t); it requires
an ordered nonlinear correction replay.  The index-three transfer idea can
conditionally absorb elementary factors of characteristic (p\ne3), but it
requires the same missing full typed cohomology comparison and arithmetic
restriction, so it is not an available replacement theorem here.

## 6. Current chain versus the required cofinal chain

The accepted later ledger records the following useful but limited progress.
The repaired family

\[
 D_s=K^{(n_s)}\cap N_{S_4},\qquad
 X_s=D_s\cap W\cap K_2
\]

has a restricted all-972 image and compatible transitions.  The same ruling
also gives an explicit isolated refinement

\[
 L=M\cap N^{\rm cyc}_5
\]

with (c^2\notin L) while (c^2\in X_s) for every (s).  Consequently
(X_s\) is not cofinal in the full isolated refinement poset: it is cofinal
only in the dihedral subsystem.  This is the explicit noncofinality ruling
in ledger R1203, not a generic warning.

The same ruling records that the (k\leq7) chief-event calculations have no
zero-fiber witness, and that the phase-2b/W finite image is a restricted
finite result.  Ledger R1205 records run 31902666498 as still A/B UNKNOWN;
the running GHA job is not an all-depth compactness certificate.  Therefore
the current chain cannot be used to invoke Corollary 3.13 for the full B4
poset.

## 7. Required GHA certificate

A sound finite-stage receipt for the 325 gate should contain at least:

```text
schema = d972-b4b-compactness/v1
roof = exact ML(M) multiplication/inverse table, order 972, digest
arithmetic = typed generators or lossless 324-element list, closure and membership digest
objects = exact isolated K_j <= K_{j-1} <= M manifests and isolated certificates
maps = ML_(K_j,K_{j-1}) and ML_(K_j,M), composition replay and digests
stage_outputs[j] = >=325 distinct canonical M roofs
witness[j][r] = complete ML(K_j) pair/path, source, reduction, all A.18 gates
fibres[j] = exact F_{K_j}(x) records for one fixed x outside A
prefixes[j] = compatible tuples and all reduction edges through depth j
chief = exact B4 action/module, full obstruction quotient, and power trace
checker = independent replay, canonical deduplication, and fail-closed status
```

Each witness must include the complete marked pair, PB3/PB4 relations, both
hexagons, the literal pentagon/cofaces, onto/charming/heart and settled
checks, representative independence, and the exact canonical reduction.
The sorted roof list (or a lossless enumeration from which it is rebuilt) is
required; a digest of an asserted count is not a distinctness proof.

The receipt must reject `raw_power`, `raw_burau`, `matrix_residual`,
`untyped_source`, and `duplicate_roof` records.  It must also expose the
transition maps rather than merely asserting `compatible=true`.

There is a fundamental certificate-size boundary.  A finite GHA receipt can
certify a finite prefix (K_0\geq\cdots\geq K_J).  It cannot, by itself,
certify infinitely many nonempty levels.  To let Sol conclude the inverse
limit from a finite artifact, the receipt must additionally bind a theorem
or machine-checkable induction invariant of the form

```text
UNIFORM_325:
  for every isolated K <= M (or every member of a proven cofinal chain),
  the producer/checker constructs the exact typed stage receipt and its
  reductions are prefix-stable.
```

Equivalently, a finite proof certificate may give a uniform extension rule
which, from every accepted prefix and every next chief label, constructs a
finite child and preserves the full typed gates.  Repeated finite-depth
all-pass observations without this invariant are only finite evidence.  The
current GHA workflow and receipts do not contain such a uniform theorem.

## 8. Final ruling

The one-lift bridge is mathematically settled in the following conditional
sense: one compatible inverse-limit lift of a fixed (x\notin A) is enough;
325 distinct fully typed roofs at each exact stage are enough to make every
stage image equal to (X); and finite exact fibres with functorial reductions
give the compatible branch by Konig compactness.  The first B4 module target
is the (C_2^{24}) four-deletion ambient module, not automatically the raw
(C_2^6) PB3 factor, and the full A.18 obstruction quotient/chief lift is
still missing.

The current restricted all-972 chain is not globally cofinal, and no
uniform typed 325 theorem or full ML witness receipt exists.  Thus the
conditional bridge is ready for a future exact receipt, but the active B4-B
proof is not closed.

B4B_COMPACTNESS_BRIDGE_BLOCKED

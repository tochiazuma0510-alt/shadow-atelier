# Task 825 Sol(max) hostile audit — actual-defect-lane homotopy v527

## Ruling

`PASS_WITH_EXPLICIT_NARROW_REPAIRS`.

V527 gets its main mathematical point right.  For one fixed compatible
target and one fixed coarse solution, full coverage of `ker rE` is
unnecessary.  The only obstruction is the section-independent class

\[
 [\beta_\sigma(u)]\in
 \ker r^E/q'(\ker r^U),
\]

and the pointed lift exists exactly when this class is zero.  The proof of
Theorem 1.1 is correct in both directions.  A mixed `T/H` source tree whose
leaves already lie in the source reduction kernel and whose target replay is
the actual defect gives the needed correction without treating the
source-dependent connection `K_tilde` as a target endomorphism.

The proposed witness-first route is therefore sound as a conditional
strategy.  It is genuinely weaker than the v526 all-kernel route when it
covers only a proper actual-defect class.  It does not yet constitute an
actual R07 selector: the finite symbolic defect compiler, its pre-registered
kernel leaves, its all-owner naturality, and its independent replay remain
open A4/P1 data.

Four narrow repairs are required before citation.

1. Proposition 2.1 must say `1 => 2 => 3`, with converses failing **in
   general**, rather than “strictly decreasing” without qualification.
   The implications can be equalities when `D=ker rE`, when the actual
   defect spans the whole kernel, or in a zero/degenerate case.
2. “Commuting with reduction” preserves `ker rU` only for linear or at least
   zero-preserving source operations.  The exact `T`, `C_hat`, `H`, and
   constructor naturality/zero laws must be stated on the restricted
   admissible source.
3. Equation (5.1) is the load-bearing preimage theorem in disguised target
   syntax.  To be a finite noncircular ABI, `G` must be a pre-registered
   symbolic compiler on the reachable lane, using no leaf created after the
   numerical defect is seen.  Merely asserting a tree for every actual
   defect would hide an infinite sequence of membership searches.
4. The cofinal vector recursion must be connected to the completed
   word-bearing source used by v504, and the owner index `n` must commute
   with the Newton/return depth `r`.  Section 6 currently omits that
   completion/evaluation bridge and the double-index naturality square.

I read the Task825 commission and all seven commissioned inputs in full,
first line to last.  I made no implementation change, production/GHA run,
git operation, heavy computation, or delegation.

## 0. Full-kernel coverage versus the pointed obstruction

Section 0 makes the correct weakening.  Fix a commutative linear square,
a compatible pair `(rho',rho)`, a coarse solution `u`, and a right section
`sigma` of `rU`.  For any source lift `sigma(u)`, the only defect is

\[
 \beta_\sigma(u)=\rho'-q'\sigma(u)\in\ker r^E.
\]

A fine solution above this particular `u` exists if and only if this one
vector belongs to `q'(ker rU)`.  Thus v526's equality
`q'(ker rU)=ker rE` is exact for uniform lifting of all compatible fibres,
but only sufficient, not necessary, for the actual pointed witness.  V527
states this distinction correctly.

For a whole declared lane `L`, the exact closure requirement is

\[
 \beta_\sigma(L)\subseteq q'(K^{\rm adm}_U),
 \qquad
 K^{\rm adm}_U:=\ker(r^U|_{U'_*}),                      \tag{A.1}
\]

together with an emitted way to choose the preimage inside the registered
source.  There is no need to cover target-kernel classes which provably
cannot occur in this lane.  Conversely, observing only the finitely many
defects seen so far does not prove (A.1) for all later refinements; closure
must come from a finite functorial grammar/invariant or from a complete
positive transcript over an actually finite registered universe.

## 1. The pointed criterion and section independence

The exact map types used in Theorem 1.1 are

\[
 q':U'\to E',\quad q:U\to E,
 \quad r^U:U'\twoheadrightarrow U,
 \quad r^E:E'\to E,                                    \tag{A.2}
\]

all `F3`-linear, with

\[
 r^Eq'=qr^U.                                             \tag{A.3}
\]

Neither `q`, `q'`, nor `rE` has to be surjective for the pointed theorem.
Surjectivity of `rU` is used to obtain the linear section; once a particular
source lift of `u` is supplied, even that global assumption can be weakened
to existence of that lift.

The forward calculation is exact: if
`c in ker rU` and `q'c=beta_sigma(u)`, then
`u'=sigma(u)+c` reduces to `u` and maps to `rho'`.  Conversely, any fine
solution gives `c=u'-sigma(u)` with precisely those two properties.  There
is no nonemptiness loophole because both the coarse point and the target pair
are fixed as premises.

Section independence is also correct.  For two right sections,

\[
 (\sigma_1-\sigma_2)(U)\subseteq\ker r^U,
\]

and

\[
 \beta_{\sigma_1}(u)-\beta_{\sigma_2}(u)
 =-q'((\sigma_1-\sigma_2)(u))\in q'(\ker r^U).          \tag{A.4}
\]

Hence vanishing of the obstruction class is independent of `sigma`.
This is independence only in the additive quotient.  A chosen defect
subspace `D`, its typed right inverse, the literal materialization, and a
deterministic selector need not be independent of the section.  Section 2
correctly fixes `sigma`; any receipt must pin it.  If one wants to change
sections while retaining the same `D`, one must additionally prove

\[
 q'((\sigma_1-\sigma_2)(L))\subseteq D
\]

and provide the corresponding source columns.

The text also correctly distinguishes the additive instruction module from
literal word materialization at (1.3).  That distinction must be carried
through Section 5 rather than left only at the one-edge definition.

## 2. Partial right inverse, lane typing, and the non-strict hierarchy

For one edge the partial-homotopy data are correctly typed when

\[
 D\leq K_E:=\ker r^E,
 \qquad h:D\to K^{\rm adm}_U,
 \qquad q'\circ h=\iota_D:D\hookrightarrow E',         \tag{A.5}
\]

and `beta_sigma(L) subset D`.  Here `L` may be an affine set rather than a
subspace.  The maps and subspaces must decompose by the same source/target
sort, side, owner, and filtration grade; a linear combination of incompatible
sorts is not a legal instruction.  Given (A.5), formula (2.3) is correct.

The existence of `h` is not automatic merely because `D` has been named.
It is equivalent to coverage `D subset q'(K_U^adm)`, plus a choice of typed
preimage columns.  Finite dimensionality makes a linear section available
after those columns exist, but does not prove their existence.

Proposition 2.1 overstates strictness.  The safe replacement is:

> For fixed compatible data and a fixed section, conditions 1--3 form the
> implication hierarchy `1 => 2 => 3`, where condition 2 applies only to
> points in its declared lane and condition 3 to the current point.  The
> reverse implications fail in general when `D` or the reached defect class
> is proper.  No strictness is asserted when `D=K_E`, when the current
> defect generates `D`, or in degenerate zero-dimensional cases.

For example, over `F3`, one nonzero selected correction for `beta` already
defines a linear section on `span{beta}`, so conditions 2 and 3 coincide if
that is the declared `D`.  If `D=K_E`, conditions 1 and 2 coincide.  The
intended reduction in quantifier scope remains real, but is not always a
strict logical separation.

## 3. The optional syzygy lemma

Lemma 3.1 is mathematically correct under its stated four surjectivity
assumptions and does not confuse source and target kernels.  Its proof uses

\[
 K_U=\ker r^U,\quad K_E=\ker r^E,
 \qquad Z'=\ker q',\quad Z=\ker q
\]

in the correct places.

The hypotheses are unnecessarily strong.  The forward implication

\[
 r^U(Z')=Z\Longrightarrow q'(K_U)=K_E
\]

uses only `K_E subset im q'`: choose a source preimage of the target-kernel
vector, then lift its coarse syzygy through `Z'`.  The reverse implication
uses only `Z subset im rU`: lift the coarse syzygy to `U'`, then subtract a
source-reduction-kernel vector with the same target value.  Thus the minimal
convenient version is

\[
 \boxed{
 K_E\subseteq\operatorname{im}q',\quad
 Z\subseteq\operatorname{im}r^U
 \quad\Longrightarrow\quad
 [q'(K_U)=K_E\iff r^U(Z')=Z].}                          \tag{A.6}
\]

Full surjectivity of `q'` and `rU` is sufficient for (A.6).  Surjectivity of
`q` and `rE` is not used anywhere in the proof and should be deleted unless
needed elsewhere in the R07 presentation.

For one pointed defect, if a `v'` with `q'v'=beta` is available, put
`z=rUv' in Z`.  Then

\[
 \beta\in q'(K_U)\quad\Longleftrightarrow\quad
 z\in r^U(Z').                                          \tag{A.7}
\]

This is the precise pointed syzygy formulation.  Ordinary cellular
exactness at `C1` still does not establish (A.6) or (A.7); the warning about
relative `H2`/relator identities is correct.

## 4. Kernel preservation by mixed instruction trees

V527 correctly retains the unaggregated eleven-slot owner and correctly
evaluates

\[
 \widetilde K'_j(\llbracket S\rrbracket_U)
\]

on the source child.  It never composes `K_tilde_j` as an endomorphism of
`E_tilde`, so the v523 type error is not reintroduced.

The exact source-kernel used in this section must be

\[
 K^{\rm adm}_U
 =\ker(r^U:U'_*\to U_*),                                \tag{A.8}
\]

not an unspecified kernel in a larger ambient source.  The precise
naturality equations needed for the `T/H` fragment are

\[
\begin{aligned}
 r^UT'_j&=T_jr^U,\\
 r^U\widehat C'_j&=\widehat C_jr^U,\\
 r^UH'_j&=H_jr^U,\\
 r^E\widetilde A'_j&=\widetilde A_jr^E,\\
 r^E\widetilde K'_j&=\widetilde K_jr^U,\\
 r^E\widetilde q'&=\widetilde q r^U,
\end{aligned}                                           \tag{A.9}
\]

Here `T'_j` is the selected source transfer, not a target operator.  Since
`T`, `C_hat`, and `H=C_hat-T` are linear and take zero to zero, (A.9) makes
them preserve (A.8).

For product, inverse, cube, fixed conjugation, relative commutator, and
moving-prefix constructors, naturality alone gives reduction to the
corresponding coarse constructor.  Kernel preservation additionally requires
the coarse constructor evaluated on zero child records to be the zero source
record, with fixed actor/path parameters and all side tags accounted for.
This zero law is true for the intended reduced word constructors only after
it is directly typed; it should be part of hypothesis 3.  Alternatively,
restrict the actual-defect grammar to additions and the linear `T/H` source
operators, using the six-family rows only as their replay certificates.

With these repairs, Theorem 4.1 is a valid structural induction.  If all
leaves are in (A.8), every source node remains there, and v524 Proposition
3.2 gives

\[
 \widetilde q'\llbracket S\rrbracket_U=Q(S).
\]

Combining this independently replayed identity with
`beta_sigma(u)=Q(S)` proves the pointed criterion.

## 4.1. Is Theorem 4.1 circular?

As a conditional theorem, it is not circular: the source tree has concrete
pre-registered leaves, its source and target interpretations are independent,
and both can be replayed.  It is also not by itself a discovery theorem.
Hypothesis 4 contains essentially all of the remaining actual work: it says
that the actual defect is represented by the target interpretation of one of
those source trees.

There are three distinct statuses which must not be merged.

1. Creating a new formal leaf after seeing `beta` and declaring its target
   value to be `beta` is circular and invalid.
2. Finding an already legal source tree after seeing `beta` and directly
   replaying `rU c=0` and `q'c=beta` is a valid positive certificate for that
   one edge, but it is a fresh membership solve, not a closed uniform schema.
3. A pre-registered finite leaf/constructor grammar together with a symbolic
   compiler identity for all reachable lane states is a noncircular closed
   selector and is what Theorems 4.1 and 5.1 need for their advertised
   all-refinement conclusion.

The smallest safe ABI wording is:

> Before numerical defects are inspected, fix the admissible source spaces,
> a finite typed roster of literal leaves whose reductions to zero and
> unaggregated target values are directly replayed, zero-preserving natural
> `T/H` and constructor operations, and a finite deterministic compiler `G`
> on the registered reachable-state grammar.  Prove as a symbolic identity
> for every reachable state `x` that
> `Beta(x)=Q(G(x))`, and prove that the source interpretation of `G(x)` lies
> in the source reduction kernel.  Specialization may inspect the retained
> state `x`, but it may not add a new leaf or source relation.

Under that ABI, Theorem 4.1 is useful: it turns finitely many constructor
identities into all actual pointed preimages.  Without the symbolic identity,
it merely repackages the desired preimage as hypothesis 4.

## 5. Cofinal recursion and literal materialization

The vector-space induction in Theorem 5.1 is correct after the following
facts are made explicit for every adjacent ladder edge:

\[
 r^U_{n+1,n}\sigma_n=1_{U_n},\qquad
 r^E_{n+1,n}\widetilde q_{n+1}
 =\widetilde q_nr^U_{n+1,n},                           \tag{A.10}
\]

`rU` is surjective on the exact admissible source, all `q_n` are the
unaggregated maps of Section 4, and

\[
 r^E_{n+1,n}\rho_{n+1}=\rho_n,\qquad
 \widetilde q_0u_0=\rho_0.                            \tag{A.11}
\]

Equation (5.1), the mixed-tree replay, and the source-kernel check then give
the two induction identities exactly.  The compatible target family in
(A.11) is separate input; it is not determined by the coarse point.

Calling the rule “the same finite schema” is justified only if the finite
edge sorts, leaf tables, compiler cases, and their specialization/naturality
proof really cover every edge.  An infinite list of unrelated `G_n` is not
one finite schema.  Nor is the assertion “for every recursively constructed
`u_n`, (5.1) holds” an independently checkable finite receipt unless it is
proved from a finite reachable-state invariant.

The recursion as displayed constructs compatible **additive instruction
vectors**.  A selected literal spelling for each basis column does not by
itself make arbitrary sums into a compatible nonabelian word family.  The
receipt must additionally fix ordered materialization and prove structural
reduction of the complete word/DAG, or identify `U_n` with v504's canonical
word-bearing `X_n` so that this is already part of equality in `U_n`.
Coefficient `2` must be literal inverse, and all additions must retain source
sort, side, grade, and chronological order.

On the chosen chain, no selector path-independence and no compactness theorem
is required: ordinary induction produces a point of the algebraic inverse
limit.  Extension to a branching refinement poset requires a genuine
inverse-system cocycle

\[
 r^U_{\ell,n}=r^U_{m,n}r^U_{\ell,m},\qquad
 r^E_{\ell,n}=r^E_{m,n}r^E_{\ell,m},                   \tag{A.12}
\]

identity maps, and an actually cofinal ladder.  These functorial equations,
not merely commuting `q` squares, make reduction from different later ladder
owners independent.  If there is no cofinal chain, one instead needs the
finite-fibre FIP hypotheses of v526; arbitrary edgewise selector choices do
not automatically agree around diamonds.

Finite discrete owners make the inverse limit compact and compatible linear
maps continuous.  Those topological facts do not turn the vector family into
v504's completed source without the next bridge.

## 6. The two recursion axes and the missing bridge to v504/v519

The proposed order—first construct the compatible initial member across
owner refinements, then run the Newton/return-depth recursion—is the correct
order.  It is valid only after all three sources are identified in one
double-indexed system.

Let `X_n^r` denote the exact source at owner `n` and depth `r`, with horizontal
reduction and vertical filtration/retyping.  The required square is

\[
\begin{CD}
 X_m^{r+1} @>>> X_m^r\\
 @V{r^X_{m,n}}VV @VV{r^X_{m,n}}V\\
 X_n^{r+1} @>>> X_n^r,
\end{CD}                                                  \tag{A.13}
\]

and, for proof-carrying promotion,

\[
 r^X_{m,n}\operatorname{RetypeZero}_{m,r}(T,\zeta)
 =\operatorname{RetypeZero}_{n,r}
   (r^X_{m,n}T,r\zeta).                                 \tag{A.14}
\]

Return, recorded action, product, inverse, materialization, the v504 physical
maps/remainders, and the v527 defect compiler must commute with these same
horizontal reductions.  The compatible base discrepancy of v519 must be one
retained DAG across owners, not separately chosen Schreier rewrites.

There is also the initial-image bridge already exposed by Task823.  Either
identify `U_n=X_n^0` and `P=lim_n X_n^0`, or provide v524's literal evaluation

\[
 e_n:U_n\to D_n^{\rm rel},\qquad
 r^D_{m,n}e_m=e_nr^U_{m,n},                             \tag{A.15}
\]

with an induced continuous map into v504's `P`.  For the fixed whole-point
word `w_0`, the compatible unaggregated targets must satisfy

\[
 \alpha_n\widetilde q_n=B_ne_n,\qquad
 \alpha_n\rho_n=\Phi_n(w_0).                            \tag{A.16}
\]

Then the output of Theorem 5.1 supplies `p in P` with
`Bp=Phi(w_0)`, exactly v504 (6.1).  Without (A.15)--(A.16), (6.1) of v527
produces only a compatible linearized vector, not the initial member required
by the Newton theorem.

After this bridge, v504 produces compatible ordinary records
`T_{r,n} in X_n^r`.  V519 may then be applied coordinatewise because its
return/actor/product/inverse and `RetypeZero` operations obey
(A.13)--(A.14).  Its separate hypotheses remain indispensable: one compatible
base return-discrepancy record, actual `SOURCE-GRADE-EXACT`, return stability
of every truncated zero fibre, side conditions, and the Cauchy/continuity/
separation assumptions.  V504's `PHYSICAL-JET-SATURATION` does not imply
`SOURCE-GRADE-EXACT`, and neither theorem creates the other's source records.

Thus no new mathematical incompatibility appears between v504 and v519, but
the commuting double-index data and initial-image bridge must be displayed
when asserting (6.1)--(6.2).  Separate naturality along each axis cannot be
silently assumed to make the grid commute.

## 7. Smallest actual R07 witness-first receipt

The full v526 basis cover remains a sufficient fallback.  The smaller actual
receipt does **not** need a basis of all `ker rE`.  It must contain, for every
universal edge sort:

1. immutable typed bases for the reached admissible source blocks and the
   eleven unaggregated target blocks, the exact `q`, `rU`, `rE` matrices, and
   selected section columns with `rU sigma=1`;
2. the canonical compatible target-family rule and a direct replay of the
   pointed defect formula, before aggregation;
3. a pre-registered finite roster of literal source leaves, each with direct
   checks `rU s=0` and its independently computed `q s`, plus complete word,
   path, side, boundary, localization, grade, and owner data;
4. the finite typed `T/H` and required constructor tables, including all
   equations (A.9), zero laws, all eleven occurrence replays, and structural
   word reduction;
5. a deterministic finite compiler `G` and a symbolic/invariant proof of
   `Beta(x)=Q(G(x))` for every reachable lane state, with no new leaf or
   relation depending on the observed numerical `Beta(x)`;
6. an accepted coarse full path-bearing A0 row, followed by independent
   replay of the first and every universal transition case; and
7. the inverse-system, completion/evaluation, and double-index receipts
   (A.12)--(A.16), plus the separately required v504/v519 gates.

The checker must reconstruct the defect, reduction-to-zero, and unaggregated
source image independently.  Producer self-report, a rank count, endpoint or
post-aggregation equality, and an “actual-defect leaf” whose type/image was
declared after `beta` was known are insufficient.  A tree selected after
`beta` can certify one edge only when it is built from the already registered
roster and directly replayed; it does not by itself certify a uniform closed
cofinal compiler.

## 8. Status, replacement claim, and file integrity

The safe replacement for Sections 6 and 8 is:

> Fix a compatible unaggregated target family and a cofinal inverse system of
> exact word-bearing sources.  Assume surjective source reductions, selected
> right sections, and a pre-registered finite natural defect compiler whose
> source tree lies in the source reduction kernel and whose unaggregated
> replay equals every defect on the reachable lane.  Then one coarse solution
> recursively gives a compatible additive source family.  If the structural
> materialization/evaluation bridge identifies that family with an element
> `p in P` satisfying `Bp=Phi(w_0)`, and if the commuting `X_n^r` grid,
> v504 `PHYSICAL-JET-SATURATION`, the v519 compatible base discrepancy,
> `SOURCE-GRADE-EXACT`, return-stability, side, compactness, Cauchy,
> continuity, and separation hypotheses all hold, then the combined
> conditional theorems give one return-fixed coherent relative pro-3 lift.

The corresponding ledger is:

```text
POINTED ONE-EDGE OBSTRUCTION/SECTION INDEPENDENCE:     PAPER-CLOSED
PARTIAL DEFECT-SUBSPACE SELECTOR:                      PAPER-CLOSED, CONDITIONAL
FULL KERNEL COVER NEEDED FOR ONE POINT:                NO
SYZYGY EQUIVALENCE UNDER (A.6):                        PAPER-CLOSED
MIXED TREE => POINTED PREIMAGE:                        PAPER-CLOSED, CONDITIONAL
COFINAL VECTOR RECURSION WITH FINITE COMPILER:         PAPER-CLOSED, CONDITIONAL
ACTUAL R07 DEFECT COMPILER/REACHABLE-CLASS CLOSURE:    OPEN A4/P1 GATE
ACTUAL R07 KERNEL LEAVES/T-H/CONSTRUCTOR RECEIPT:      OPEN A4/P1 GATE
ACTUAL TARGET/MATERIALIZATION/P BRIDGE:                OPEN RECEIPT
ACTUAL COMMUTING OWNER-DEPTH GRID:                     OPEN RECEIPT
ACTUAL FULL COARSE A0 MEMBER:                          OPEN
ACTUAL PHYSICAL-JET/SOURCE-GRADE RECEIPTS:             OPEN A4/P1 GATES
COMPATIBLE R07 LIFT / FAKE / IHARA:                   NOT DECLARED
verified=false
```

The v527 file has a final LF, no CR bytes, and no forbidden control bytes.
Its displayed TeX is materially well formed; in particular it does not
repeat v526/v519's `0x08` corruption.  The curly quotation around the word
“same” is valid UTF-8, not an encoding fault.  No status is promoted to
`verified`, and the open actual receipts are acknowledged.  The only status
overcompression is the Section 8 boxed implication, repaired above.

VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS
verified=false

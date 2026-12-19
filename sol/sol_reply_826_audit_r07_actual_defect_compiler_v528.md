# Task 826 Sol(max) hostile audit — actual-defect compiler v528

## Ruling

`PASS_WITH_EXPLICIT_NARROW_REPAIRS`.

V528 correctly repairs the substantive defects identified in Task825.  Its
pointed obstruction theorem is exact, the hierarchy is no longer falsely
called strictly decreasing, the syzygy lemma uses the correct source and
target kernels, and the compiler is placed before numerical specialization.
The `T/H` fragment is kept two-sorted, zero preservation is separated from
naturality, the compatible target family is an explicit premise, additive
vectors are not silently called literal words, and the owner/depth grid plus
the bridge to `Bp=Phi(w_0)` are now displayed.

The paper implication is therefore sound.  No actual R07 compiler, A0 row,
kernel-leaf table, physical/source-depth receipt, compatible lift, fake, or
Ihara witness follows from v528 alone.

Three narrow repairs remain before citation.

1. A “finite deterministic compiler” must be declared total and terminating,
   with each transition case an explicit finite constructor expression and
   no hidden row-space/preimage oracle.  Finitely many sort names alone do
   not exclude a fresh membership search inside `G`.
2. Section 6 must say that v228 is a **conditional, different-target
   all-rung theorem**, not an already discharged instance of v528's
   unaggregated source-kernel compiler.  The three exact PB endpoint
   identities, actual `M`, boundary chains, nonlinear domain gates, and a
   comparison into the v528 source/target ABI remain required.
3. The current file has no control byte, but it ends with a stray literal
   line `\r`.  Its inline mathematics has also systematically lost the
   `\(...\)` delimiters, five command stems have lost their leading
   backslashes, and three displayed alignments say `qquad` rather than
   `\qquad`.  Those clerical faults should be removed.

I read the Task826 commission and all eight commissioned inputs completely,
first line to last.  I made no implementation change, production/GHA run,
git operation, heavy computation, or delegation.

## 1. Pointed obstruction, section independence, and hierarchy

The square in (1.1) is correctly typed on the exact admissible sources:

\[
 q':U'_*\to E',\qquad q:U_*\to E,
 \qquad r^U:U'_*\twoheadrightarrow U_*,
 \qquad r^E:E'\to E,
\]

with all maps `F3`-linear and `rE q'=q rU`.  The compatible target equations
make

\[
 \beta_\sigma(u)=\rho'-q'\sigma(u)\in K_E.
\]

Theorem 1.1 is exact in both directions.  A correction
`c in K_U^adm` with `q'c=beta` gives the fine point by addition, and any fine
point gives precisely such a `c` by subtraction.  Neither `q`, `q'`, nor
`rE` has to be onto.  Global surjectivity of `rU` is used only to select
`sigma`; for one pointed theorem it may be weakened to one chosen source
lift of `u`.

The quotient in (1.8) is well defined because the commuting square gives
`q'(K_U^adm) subset K_E`.  If `sigma_1` and `sigma_2` are right sections,
their difference lands in `K_U^adm`, and

\[
 \beta_{\sigma_1}(u)-\beta_{\sigma_2}(u)
 =-q'((\sigma_1-\sigma_2)(u)).
\]

Thus the obstruction class and its vanishing are section independent.  V528
also correctly says that a pinned subspace `D`, partial section `h`, literal
spelling, and deterministic selector need not be section independent.

Equation (2.1) is correctly typed as

\[
 h:D\to K_U^{\rm adm},\qquad q'h=\iota_D:D\hookrightarrow E',
 \qquad \beta_\sigma(L)\subseteq D\leq K_E.
\]

The hierarchy (2.3) is now safe: full image coverage implies a partial
section on `D`, and that section handles every current point in its lane.
The reverse implications fail in general but need not fail in every example.
V528 explicitly preserves the equal cases `D=K_E`, a one-defect span, and
dimension zero.

For the first arrow in (2.3), one must retain either finite-dimensional
registered spaces or the ordinary vector-space splitting/choice convention:
surjectivity of `q'|K_U^adm` supplies the linear right inverse on `D` only
after choosing preimages of a basis.  The actual finite certificate must emit
those columns; equality of dimensions or an abstract choice is not a
word-bearing receipt.  This is implicit in the finite-owner setting and
should be explicit when (2.3) is excerpted.

## 2. Minimal syzygy hypotheses and the pointed form

Lemma 2.1 is correct.  With

\[
 Z'=\ker q',\qquad Z=\ker q,
\]

the implication `rU(Z')=Z => q'(K_U^adm)=K_E` uses exactly
`K_E subset im q'`: lift a target-kernel vector to `U'_*`, observe that its
source reduction is a coarse syzygy, then subtract a lifted fine syzygy.
The reverse implication uses exactly `Z subset im rU`: lift a coarse syzygy
to `U'_*`, then subtract a source-reduction-kernel vector with the same
target.  No surjectivity of `q` or `rE` is used.

Under the standing assumption that `rU` is onto, the second inclusion in
(2.5) is automatic.  Keeping both inclusions makes Lemma 2.1 a clean
standalone statement if the standing hypothesis is later weakened.  The
word “minimal” should mean “the two directionwise image hypotheses used by
this proof”; they are not logically necessary for the biconditional to happen
to have the same truth value in every degenerate square.

There is no missing image assumption in (2.7).  The displayed premise
`q'v'=beta` is exactly the needed pointed image hypothesis.  The bare
biconditional is valid even before separately assuming `beta in K_E`; in the
intended pointed-defect application it is clearest to state:

> Let `beta in K_E` and choose `v' in U'_*` with `q'v'=beta`.  Put
> `z=rUv'`; then commutativity gives `z in Z`, and
> `beta in q'(K_U^adm)` iff `z in rU(Z')`.

Indeed, a kernel correction `c` makes `v'-c` a fine syzygy over `z`, and a
fine syzygy over `z` makes `v'-z'` the required kernel correction.  Neither
full `q'` surjectivity nor full relative-kernel coverage is being smuggled
into this pointed form.  The warning that cellular exactness at `C1` does not
automatically lift relator syzygies is correct.

The shortcut may nevertheless be computationally useless unless the
particular `v'` is obtained by an independent structural rule.  Searching
for `v'` after seeing `beta` is another membership problem; the theorem does
not mislabel it as free.

## 3. The finite compiler and the admissible source kernel

Section 3 contains the right noncircular architecture:

- the edge/state sorts, literal source leaves, operations, target
  interpreters, and `G` are registered before the numerical fine defect;
- every leaf has an independently replayed source reduction and
  unaggregated target value;
- `K_tilde'_j` is evaluated on the retained source child and is never a
  target endomorphism; and
- the actual target identity is proved before specialization rather than by
  adding a formal leaf named after `Beta(x)`.

The `T/H` equations are sufficient when “typed” includes identical
homogeneous source domains, codomains, sides, owners, and grade shifts for
`C_hat'_j` and `T'_j`, so that `H'_j=C_hat'_j-T'_j` is actually defined.
The exact naturality equations (3.2) then give

\[
 r^UH'_j=H_jr^U,
\]

and linearity gives `H_j(0)=T_j(0)=C_hat_j(0)=0`.  Hence these operators
preserve the admissible source kernel.  Equation (3.3) has the correct type
`U'_* -> E_tilde'`; it does not assert any composition of two `K_tilde`
maps.

For the six non-linear/literal constructor families, v528 correctly adds the
missing zero law.  Naturality gives

\[
 r^U\llbracket F'(S_1,\ldots,S_t)\rrbracket
 =\llbracket F(r^US_1,\ldots,r^US_t)\rrbracket,
\]

and the separately replayed rule `F(0,...,0)=0`, with fixed actor/path
parameters retained, gives source-kernel preservation.  Naturality alone
would not have sufficed.

There is a small redundancy, not a false implication, in (3.5): it lists
`c(x) in K_U^adm` as part of the finite theorem and Theorem 3.1 then derives
the same fact by structural induction.  The cleaner ABI is:

1. kernel membership is derived uniformly from kernel leaves,
   zero-preserving constructors, and source naturality; and
2. the only separate symbolic target identity is
   `Beta(x)=Q(G(x))`, where `Beta(x)` is explicitly the formula
   `rho'(x)-q'sigma(u(x))` in the pinned target family.

Either formulation is sound if the membership statement in (3.5) is itself
a finite symbolic proof rather than a list of infinitely many checked
states.

The remaining load-bearing repair is to define “finite compiler” strongly
enough.  A counterexample to the current shorthand is one state sort and the
deterministic rule

```text
G(x) := search until the first legal c with rU(c)=0 and q'(c)=Beta(x).
```

This has finitely many sorts and is deterministic, but it is precisely the
unbounded membership search the theorem claims to remove.  Replace the
registration paragraph by:

> `G` is a total terminating structural program over a finite signature.
> Each base and transition clause is an explicit finite expression in the
> preregistered leaves and constructors, contains no rank, membership,
> preimage, or unbounded-search oracle, and is proved to preserve the finite
> reachable-state invariant.  Every specialization produces a finite tree.
> The finitely many symbolic transition identities prove
> `Beta(x)=Q(G(x))` for all reachable states by induction.

With that wording, Theorem 3.1 is useful conditional structural induction,
not a renamed infinite family of solves.  The actual compiler cases and
their replays are still open.

## 4. Cofinal recursion, target input, words, and branching

Theorem 4.1 is algebraically correct.  Equations (4.1) explicitly provide
the right sections, commuting unaggregated squares, compatible target
family, and coarse solution.  Therefore the target family is not inferred
from `u_0`.  Given the compiler identity and source-kernel output at an edge,
(4.3) reduces to `u_n` and maps to `rho_{n+1}`.  Ordinary induction produces
the compatible ladder vector.

No infinite membership search is hidden after the finite theorem only if
the strengthened total compiler above and a finite functorial section schema
cover every edge sort.  An infinite unrelated family of selected `sigma_n`
or `G_n` is not one finite receipt.

V528 now states the word boundary correctly.  Formula (4.3) first lives in
an additive instruction module.  To obtain a literal family, `U_n` must be
the canonical word/DAG owner, or a fixed ordered materialization must commute
with structural reduction.  Coefficient two is literal inverse; equality of
aggregated endpoints does not establish common ancestry.

For a cofinal chain in a refinement poset, selector path independence is not
needed.  The full source and target cocycles, with identities,

\[
 r^U_{\ell,n}=r^U_{m,n}r^U_{\ell,m},\qquad
 r^E_{\ell,n}=r^E_{m,n}r^E_{\ell,m},
\]

make off-ladder reduction independent of the later ladder representative.
Equation (4.5) should be printed separately for `rU`, `rE`, and the
word/materialization owner rather than as an untyped `r` if quoted outside
this paragraph.

Without a cofinal chain, the cited finite-fibre theorem requires a functorial
inverse system of nonempty finite **lane fibres** and surjective bonding maps
on those lane fibres.  A compiler which lifts only one selected point along
one outgoing edge does not supply this branching surjectivity, and arbitrary
choices may disagree around a diamond.  V528 warns about this; the exact
lane-fibre wording should be added to prevent the full-fibre theorem from
being inferred from a pointed path compiler.

## 5. Owner/depth grid and the v504/v519 bridge

Section 5 incorporates the missing Task825 data.  The horizontal owner maps
and vertical depth inclusions form the displayed commuting square, and
`RetypeZero` is required to commute with owner reduction.  In (5.2), `r zeta`
must mean the explicitly induced reduction of the proof certificate,
retaining the same source-grade and side tags; it is not a numerical target
replay.

Return, action, product, inverse, materialization, physical maps, and `G`
are all required to be horizontally natural.  The v519 base discrepancy is
one compatible DAG.  These are exactly the data needed to avoid conflating
owner refinement `n` with Newton/return depth `r`.

The bridge to v504 is also correctly typed.  Either `U_n=X_n^0` and
`P=lim X_n^0`, or (5.3) maps the compatible family into that completed
source.  Then

\[
 \alpha_n\widetilde q_n=B_ne_n,
 \qquad \alpha_n\rho_n=\Phi_n(w_0)
\]

gives `B_n e_n(u_n)=Phi_n(w_0)` at every owner.  Provided `B`, `Phi`, and
the targets are the induced maps on the separated inverse limits—as required
by v504—this is exactly `Bp=Phi(w_0)`, not merely equality at one quotient.

After that initial-image gate, v504 may construct compatible ordinary
records at every depth.  V519 may retype their return partners only under its
separate compatible base discrepancy, `SOURCE-GRADE-EXACT`, truncated-fibre
return stability, side, Cauchy, continuity, separation, and naturality
hypotheses.  V528 lists these separately and does not claim that
`PHYSICAL-JET-SATURATION` implies source-grade exactness.  The order of
composition is sound.

## 6. Exact relation to v228

V528 does not duplicate v228's Neumann proof, and its description of the
load-bearing exact endpoints is correct: an exponent-nine screen or a
first-shadow candidate is not v228 (2.1).  V228's paper theorem says that
one retained word-pair polynomial `M`, **if** all three exact PB endpoint
identities hold, supplies finite PB boundary chains and one compatible
multiplier on the matched relative pro-3 lane; the nonlinear correction
conclusion additionally retains v174's domain hypotheses.

What v228 does not automatically give is v528 (3.5) in the eleven-slot
unaggregated owner.  Its equality is obtained after the three complete PB
boundary quotients:

\[
 e_B-(M\star d)_B=D_{2,B}q_B,
\]

whereas v528 needs one registered source-reduction-kernel tree whose direct
unaggregated target replay is the pointed defect.  A quotient boundary can
vanish while its tagged pre-aggregation representative is nonzero.  To use
v228 as an instance of the v528 compiler, one must additionally compile
`M`, the three `q_B`, and the Neumann partial corrections into the exact
`U_n/X_n` word-bearing source, and replay `rU c=0`, the eleven occurrence
map, materialization, and owner naturality.

Accordingly, replace the first sentence of Section 6 by:

> Conditional on one fixed `M` satisfying all three exact endpoint
> identities, v228 removes rung-by-rung multiplier selection in its matched
> three-block defect quotient.  It is a candidate source of a v528 pointed
> compiler only after the explicit source/unaggregated comparison receipt is
> supplied; it does not itself discharge the actual v528 compiler or A0 gate.

The status line should similarly read

```text
V228 EXACT-ENDPOINT IMPLICATION => ALL MATCHED PRO-3 RUNGS:
    ALREADY PAPER-CLOSED, CONDITIONAL; ACTUAL M/ENDPOINTS/CHAINS OPEN
```

This preserves v228 exactly and does not strengthen a current endpoint or P1
candidate.

## 7. Smallest actual receipt and status boundary

Section 7 is substantially correct.  The smallest witness-first receipt is:

1. immutable admissible source and eleven-slot target bases, exact
   `q_tilde`, `rU`, and `rE` maps, and section columns replaying
   `rU sigma=1` for every universal edge sort;
2. a canonical compatible target-family rule, the explicit symbolic
   `Beta=rho'-q_tilde sigma(u)`, and the accepted coarse A0 row;
3. a target-independent roster of literal source-kernel leaves with direct
   source-reduction and unaggregated-image replay and all owner/path/side/
   grade/boundary/localization fields;
4. homogeneous `T/C_hat/H` columns, all six required constructor rows, zero
   laws, eleven occurrence replays, and full reduction naturality;
5. the total terminating finite compiler, its base/transition cases,
   reachable-state invariant, and symbolic target identities;
6. structural ordered materialization and the full source/target cocycles;
7. the owner/depth grid, evaluation-to-`P` bridge, and the separately
   accepted v504/v519 receipts; and
8. if the v228 route is used, its actual `M`, three exact endpoint receipts,
   finite boundary chains, and the comparison into items 1--7.

Every finite row must be independently replayed.  Producer output remains a
candidate until that happens; rank, endpoint-only, post-aggregation, or
self-declared terminal output is insufficient.  A leaf introduced after
observing the numerical defect is not a registered generator.  Failure to
find the compiler is `UNKNOWN`, not nonexistence and not a reason to promote
the full v526 fallback.

The safe ledger is:

```text
POINTED OBSTRUCTION / SECTION-INDEPENDENT CLASS:       PAPER-CLOSED
FULL => LANE => POINT HIERARCHY:                        PAPER-CLOSED, NON-STRICT
SYZYGY EQUIVALENCE UNDER (2.5):                        PAPER-CLOSED
POINTED SYZYGY FORM WITH beta IN K_E AND v':           PAPER-CLOSED
FINITE TOTAL COMPILER => POINTED PREIMAGE:             PAPER-CLOSED, CONDITIONAL
COFINAL LADDER RECURSION WITH TARGET/WORD DATA:         PAPER-CLOSED, CONDITIONAL
BRANCHING LANE-FIBRE INVERSE LIMIT:                    PAPER-CLOSED, CONDITIONAL
OWNER/DEPTH + P BRIDGE:                                PAPER-CLOSED IMPLICATION; ACTUAL RECEIPT OPEN
V228 EXACT-ENDPOINT ALL-RUNG IMPLICATION:              PAPER-CLOSED, CONDITIONAL
ACTUAL V228 M / THREE ENDPOINTS / q_B:                 OPEN
ACTUAL R07 COMPILER / KERNEL LEAVES / T-H TABLES:      OPEN A4/P1 GATE
ACTUAL TARGET / MATERIALIZATION / OWNER-DEPTH GRID:    OPEN RECEIPT
ACTUAL FULL COARSE A0 MEMBER:                          OPEN
ACTUAL PHYSICAL-JET / SOURCE-GRADE RECEIPTS:           OPEN A4/P1 GATES
COMPATIBLE R07 LIFT / FAKE / IHARA:                   NOT DECLARED
verified=false
```

## 8. Byte and TeX integrity

For the current authoritative v528 bytes:

```text
bytes=15345
LF=455
CR=0
control bytes other than LF/TAB=0
final LF=yes
SHA-256=429ecefdd0cda1d3c82b7a23389bf80c0b92b2525e275e473b1a2459931c7bdf
```

The former `rho_n` control corruption is absent.  There is nevertheless a
literal two-character line `\r` after the candidate token; delete that line.
It is not a CR byte, but it is stray source text.

Inline math delimiters are missing systematically, beginning with
`(k=\mathbf F_3)` at line 14 and continuing through expressions such as
`(r^U)`, `(u')`, `(K_U^{\rm adm})`, `(\rho_n)`, `(U_n=X_n^0)`, and
`(p\in P)`.  Restore these as `\(...\)` throughout, while leaving genuine
English parentheticals alone.  Within that repair, the following five bare
command stems also need their leading backslashes restored:

```text
(widetilde K'_j)             -> (\widetilde K'_j)
(operatorname{Beta}(x))      -> (\operatorname{Beta}(x))   [two occurrences]
(widetilde q'c(x)=Q(G(x)))   -> (\widetilde q'c(x)=Q(G(x)))
(widetilde E_n)              -> (\widetilde E_n)
```

Finally, displayed equations (3.4), (4.2), and (4.4) contain bare `qquad`;
each must be `\qquad`.  The displayed equations are otherwise materially
well formed.  These are clerical repairs, not new mathematical gates.

VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS
verified=false

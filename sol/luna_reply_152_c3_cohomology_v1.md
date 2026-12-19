# Luna reply 152 — exact (k=3), (C_3)-cohomology compression v1

Date: 2026-08-17.  No local GAP process, workflow dispatch, commit, or
push was performed.  The only local checks were Python syntax/static checks.

## Result

The (k=3) relative universe can be compressed exactly to one marked cell.
The frozen raw radix

\[
  \operatorname{Aut}(C_3)^2\times C_3^{,r}\times C_3^2
\]

is replaced by the following complete classification over
(Q=B_3/M), (Q_0=PB_3/M=G_9\times PSL(2,8)):

| datum | exact result |
|---|---:|
| actions (Q\to\operatorname{Aut}(C_3)=C_2) | 2: trivial, parity |
| (dim_{mathbf F_3}H^2(Q,C_3)_{m trivial}) | 0 (1 class) |
| (dim_{mathbf F_3}H^2(Q,C_3)_{m parity}) | 1 (3 classes) |
| marked generating lift orbits | 1, trivial-action branch only |
| frozen-worker cells requiring a fiber scan | 1 |

The unique marked orbit is the exponent-mod-3 quotient of (M).  The
parity-action (H^2) classes are genuine abstract extension classes, but
none admits a marked generating lift from (B_3), so they are not relative
(K\trianglelefteq B_3) cells.

## Mathematical certificate

1. Every map (Q\to C_2) lifts to (B_3\to C_2).  Since
   (B_3^{\rm ab}\cong\mathbf Z), there are exactly two: the trivial map
   and parity (sigma_i\mapsto-1).  Both are trivial on (Q_0).

2. For (G_9\cong C_9^3\rtimes V_4), reduction to (mathbf F_3) and
   (3\nmid|V_4|) give
   
   \[
   H^i(G_9,\mathbf F_3)=H^i(C_3^3,\mathbf F_3)^{V_4}=0
   \quad(i=1,2).
   \]

   The (H^1) summands are the three distinct nontrivial (V_4)-characters.
   In (H^2), both Bockstein and (Lambda^2) summands have no invariant.
   (PSL(2,8)) is perfect with trivial Schur multiplier, hence its
   (H^1,H^2) with trivial (mathbf F_3)-coefficients vanish by the
   universal-coefficient sequence.  Künneth therefore gives
   (H^1(Q_0,mathbf F_3)=H^2(Q_0,mathbf F_3)=0).

3. Apply LHS to (1\to Q_0\to Q\to S_3\to1).  Because the coefficient
   action is trivial on (Q_0), inflation is an isomorphism in degrees 1 and
   2.  With (S_3=C_3\rtimes C_2), the (C_2)-inversion action on
   (H^1(C_3,mathbf F_3)) and (H^2(C_3,mathbf F_3)) is (-1).  Thus

   \[
   H^2(S_3,\mathbf F_3)=0,
   \qquad H^2(S_3,\mathbf F_3^{\rm sign})\cong\mathbf F_3,
   \]

   yielding the two (H^2) entries above (and (H^1) dimensions 0 and 1,
   respectively).

4. The relative marked-lift condition is stronger than abstract extension
   existence.  From (1\to M\to PB_3\to Q_0\to1) and the vanishing above,
   (H^1(M,mathbf F_3)^{Q_0}\cong H^1(PB_3,mathbf F_3)).  In the pure
   pair-generator basis ((x_{12},x_{13},x_{23})), the residual (S_3)-action
   is the permutation module (mathbf F_3^3).  Its invariant line is
   (langle(1,1,1)\rangle), and it has no sign submodule.  This line is the
   exponent character; the apparent separate “central” direction is not a
   second line because (c=x_{12}x_{13}x_{23}) in this basis.  Consequently
   there is one (B_3)-stable index-3 kernel and no parity-action kernel.

   In the split trivial-action extension, the braid lifts
   ((1,\bar\sigma_1),(1,\bar\sigma_2)) generate the unique relative cell.
   The two nonzero scalar choices are identified by
   (operatorname{Aut}(C_3)), giving one marked orbit.  The three parity
   (H^2) classes have no surjective restriction (M\to C_3^{\rm sign}),
   hence no marked generating lift.

## Files and frozen correspondence

* `search/d972_c3_cohomology_v1.g` builds the frozen (Q) presentation and
  target-key order, writes the single (C_3) task
  (`aut_pair_index=0`, `defect_index=0`, `lift_pair_index=4`, i.e. lift digits
  ([1,1])), and calls the frozen literal `shadow-fiber` stage.
* `search/check_d972_c3_cohomology_v1.py` is helper-independent.  It checks
  all classification pins and then requires the worker's exact factor-map,
  pure-order, literal two-hexagon, isolated/settled, and lossless 972-vector
  gates.  It never promotes all-pass to B or infers an outside label.
* `search/d972_c3_cohomology_manifest_v1.json` records the counts, frozen
  worker SHA-256, target digest, and terminal policy.

The raw worker complexity is (36\cdot3^r) labelled cells before duplicate
and marked-orbit tests ((r) is the frozen (Q)-relator count); the
cohomology lane submits exactly one cell plus one 972-fiber scan.

## GAP package audit

The installed `cohomolo` 4.16 documentation (`pkg/cohomolo/doc/cohomolo.tex`)
does provide `CHR`, `FirstCohomologyDimension`,
`SecondCohomologyDimension`, and split/nonsplit extension presentations, but
it requires a finite permutation group and invokes external Unix binaries.
The polycyclic package's cohomology records target pcp/solvable groups and do
not apply directly to the nonsolvable (Q_0) factor.  HAP exposes chain-level
cohomology operations but no marked-extension-orbit API suitable for this
cell.  Therefore no unsupported direct package call is used: the exact LHS
calculation above is the certificate, and the frozen worker is used only for
the finite marked/fiber gates.

## Static checks and status

```text
python -B -m py_compile search/check_d972_c3_cohomology_v1.py
python -B search/check_d972_c3_cohomology_v1.py --selftest
D972_C3_COHOMOLOGY_V1_SELFTEST_PASS {'actions': 2, 'h2_classes': 4,
 'marked_orbits': 1, 'targets': 972}
```

No GHA receipt exists yet, so the finite fiber result is `UNKNOWN_NOT_RUN`.
After GHA, a zero fiber may certify the local A witness only when the
existing outside-label and final-seal gates also pass; an all-pass receipt is
nonterminal.

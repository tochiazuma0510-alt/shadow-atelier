# R07 all-path direct canary induction v509

Author: root Sol / 2026-09-04

Status: paper candidate.  It replaces one expensive generic all-seven replay
per nonzero full-signature bucket by one generic replay per reached seed plus
an exact typed actor recurrence.  It does not alter the exact-key source
track, full eleven-slot signature, precision-two aggregation, or independent
checker.  No fresh rho2 or later claim is made.  `verified=false`.

## 1. Exact conjugate derivative

Let \(F=F(x,y)\), let \(r_s\in F\) be one of the 44 registered seed
relators, and let \(P\in F\) be an actor path.  For one of the eleven typed
occurrences \(o\), write \(\eta_o:F\to Q_o\) for its exact substitution and
marked quotient, and let \(D_o\) be the corresponding Fox gradient.  The
reached-seed gate is

\[
 \eta_o(r_s)=1\qquad(1\leq o\leq11).                    \tag{1.1}
\]

For \(C_{s,P}=Pr_sP^{-1}\), the Fox product and inverse rules give

\[
 \begin{aligned}
 D_o(C_{s,P})
 &=D_o(P)+\eta_o(P)D_o(r_s)
   -\eta_o(Pr_sP^{-1})D_o(P)\\
 &=\boxed{\eta_o(P)D_o(r_s)}.                           \tag{1.2}
 \end{aligned}
\]

The second equality uses (1.1), hence
\(\eta_o(Pr_sP^{-1})=1\).  It is exact in the full group algebra before any
degree truncation.

## 2. Direct all-seven difference is the eleven-occurrence sum

Let \(g\) be the fixed current correction word.  Form the two printed
hexagons and the five-factor printed pentagon from \(gC_{s,P}\), and subtract
the corresponding Fox rows formed from \(g\).  In each printed equation,
every copy of \(C_{s,P}\) has endpoint one by (1.1).  Repeated use of the Fox
product rule therefore cancels all unchanged copies of \(g\) and leaves the
signed, prefixed sum of the eleven occurrence derivatives (1.2).  Thus

\[
 \boxed{
 \mathscr D_{\rm generic}(s,P)=
 \mathscr D_{\rm occ}(s,P)=
 \sum_{o=1}^{11}\epsilon_o L_o\bigl(
       \eta_o(P)D_o(r_s)\bigr)+e(r_s).}                 \tag{2.1}
\]

Here \(L_o\) is the registered occurrence prefix/embedding, \(\epsilon_o\)
includes the printed inverse conventions, and \(e(r_s)\) is the pair of
integral exponent coordinates.  The latter is independent of \(P\), since
conjugation does not change exponent sums.

Equation (2.1) is precisely the identity checked internally by the existing
`direct_column`: its left side constructs the corrected printed equations,
while its `occurrence_column` constructs the right side.  The identity is
universal in \(P\); evaluating both constructions separately for every
reached path is a regression check, not a mathematical premise.

## 3. Four-actor induction

Let

\[
 \Sigma_{11}(P)=(\eta_o(P))_{o=1}^{11}.                 \tag{3.1}
\]

For a letter \(t\in\{x,x^{-1},y,y^{-1}\}\),

\[
 \Sigma_{11}(Pt)=
   (\eta_o(P)\eta_o(t))_{o=1}^{11}.                     \tag{3.2}
\]

Consequently, defining

\[
 A_{s,o}:=D_o(r_s),qquad
 V_{s,o}(P):=\eta_o(P)A_{s,o},                          \tag{3.3}
\]

gives the exact recurrence

\[
 V_{s,o}(Pt)=\eta_o(P)\eta_o(t)A_{s,o}.                 \tag{3.4}
\]

The current trie computes (3.2) from four authenticated atom signatures.
Induction on path length proves (3.1)--(3.4) for every reached exact path.
Combining with (2.1) proves the generic direct/occurrence equality for every
path without a generic printed-equation replay at every bucket.

No six-slot quotient is used: all six E3 and five E4 typed endpoints, signs,
inverse conventions and the repeated occurrence remain in (3.1).  Equal
signatures may still be collected only after exact-key collection and zero
deletion, as in v500/v507.

## 4. Finite executable certificate

For the fixed actual input, the following certificate is sufficient.

1. Reconstruct the exact source vector and exact-key cancellations exactly as
   in v8/v6; retain its authenticated source ancestry.
2. Directly check (1.1) for every reached seed and all eleven occurrences.
3. For every reached seed, call the generic `direct_column` once at empty
   path and compare its complete serialized row with the independently built
   base occurrence column.  There are at most 44 such calls.
4. Build the four atom signatures independently, check identity, inverse and
   noncommuting multiplication anchors, and build every reached trie endpoint
   by (3.2).  Require exact producer/checker equality of the complete trie and
   full typed bucket table.
5. Compute the actual precision-two aggregate from the nonzero full-signature
   buckets, with coefficients in \(\{1,2\}\), and compare all dense lower,
   top and auxiliary coordinates independently.

Item 3 anchors the actual literal dictionary and the two independent direct
implementations.  Items 2 and 4 plus Theorem (2.1) propagate that anchor to
all paths.  Thus the production generic-direct call count is

\[
 \boxed{S=\#\{\text{reached seeds}\}\leq44}             \tag{4.1}
\]

rather than

\[
 G=\#\{\text{nonzero full-signature buckets}\}.         \tag{4.2}
\]

This does not sample the source vector and does not use a bucket
representative as a source word.  It replaces repeated evaluation of one
proved universal identity by an induction receipt.  The independent checker
must implement its own base occurrence row, endpoint multiplication and trie
recurrence; it may not import the producer.

## 5. Scope

The optimization changes only the expensive all-seven *canary*.  The
precision-two physical aggregate over the exact nonzero bucket table remains
complete.  If that aggregate itself becomes the next measured bottleneck, it
requires a separate exact factorization and is not silently removed here.

```text
GENERIC DIRECT / ELEVEN-OCCURRENCE IDENTITY:       PAPER PROOF FOR ALL PATHS
PATH PROPAGATION FROM FOUR ACTORS:                  PAPER PROOF
GENERIC DIRECT CALLS REQUIRED:                     REACHED SEEDS ONLY (<=44)
FULL ELEVEN-SLOT SIGNATURE/TRIE:                    RETAINED
EXACT SOURCE VECTOR/ANCESTRY:                       RETAINED
PRECISION-TWO BUCKET AGGREGATION:                   RETAINED COMPLETE
CURRENT V14 IMPLEMENTATION:                        STILL G CALLS / RUNNING
FRESH RHO2 / A0 / COMPATIBLE LIFT / FAKE / IHARA: NOT CLAIMED
verified=false
```

`R07_ALL_PATH_DIRECT_CANARY_INDUCTION_V509_PAPER_CANDIDATE`

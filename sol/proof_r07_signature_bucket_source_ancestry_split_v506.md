# R07 signature-bucket computation / source-ancestry split v506

Author: Sol / 2026-09-04

Status: paper lemma isolating exactly what the A0 full-signature quotient may
and may not forget.  It proves that the quotient is lossless for the direct
H1/H2/pentagon target and gives a canonical exact-key section, while requiring
the original coefficient/path vector to remain the word-bearing source of the
eventual lift.  It does not assert a rho2 terminal, a canonical P1 lift,
physical-jet saturation, a compatible lift, fake, or Ihara witness.
`verified=false`.

## 1. Exact paths and the target quotient

Let (k=\mathbf F_3).  Let (I) be the finite, canonically ordered set of
nonzero exact keys

\[
 i=(s,P),
\]

obtained only after free reduction and exact-key coefficient collection.  Let
(E=k[I]).  For every key retain its literal seed (s), actor path (P),
and coefficient (mu_i\in\{1,2\}).  Write

\[
 \Sigma_{11}(P)=
 (\Sigma_1(P),\ldots,\Sigma_{11}(P))
\]

for the full typed signature: six E3 slots and five E4 slots, including the
repeated occurrence, signs and inverse conventions.

Put

\[
 \pi(s,P)=(s,\Sigma_{11}(P)),\qquad
 \mathcal B=\pi(I),\qquad Q=k[\mathcal B].               \tag{1.1}
\]

Define the collection map

\[
 q:E\longrightarrow Q,qquad e_i\longmapsto e_{\pi(i)}.  \tag{1.2}
\]

Thus the coefficient of a bucket (b\in\mathcal B) in (q(\mu)) is the
mod-three sum of the exact-key coefficients above (b); zero buckets may be
deleted only after this sum.

Let

\[
 D:E\longrightarrow L                                      \tag{1.3}
\]

be the complete serialized direct H1/H2/five-factor-pentagon column map,
including exponent coordinates.  V500 Theorem 1.1 says

\[
 \pi(i)=\pi(i')\quad\Longrightarrow\quad D(e_i)=D(e_{i'}).
                                                               \tag{1.4}
\]

### Theorem 1.1 (TARGET FACTORIZATION)

There is a unique linear map

\[
 \overline D:Q\longrightarrow L
\]

such that

\[
 \boxed{D=\overline Dq}.                                  \tag{1.5}
\]

Consequently the direct replay may use one column per nonzero bucket, with
its collected coefficient, without changing its target row.  Separately,
v471 Theorem 2.1 proves the same factorization for the precision-two Fox
aggregation.  Combining the two theorems shows that both consumers may use
the same bucket table; the precision-two statement is not being inferred
from v500 alone.

#### Proof

Define (overline D(e_b)=D(e_i)) for any (i\in\pi^{-1}(b)).  This is
well-defined by (1.4), and (1.5) holds on the basis (I).  Linearity proves
the result.  Deleting a zero bucket deletes a zero scalar multiple of one
column and hence changes nothing. \(\square\)

## 2. A canonical target section is not a word identification

For every nonzero bucket let (r(b)\in I) be the exact last-path
representative selected by the fixed canonical exact-key order used in the
v8 producer and v6 checker.  Define

\[
 j:Q\longrightarrow E,qquad j(e_b)=e_{r(b)}.             \tag{2.1}
\]

Then

\[
 qj=1_Q,qquad Dj=\overline D,qquad
 D\mu=Djq\mu.                                             \tag{2.2}
\]

These identities explain exactly why one direct canary per bucket is enough.
They do **not** imply equality of source instructions.  If

\[
 M:E\dashrightarrow \widehat F
\]

denotes ordered literal word materialization, it is nonlinear, and neither

\[
 M(\mu)=M(jq\mu)
 \quad\text{nor}\quad
 q_n(M(\mu))=q_n(M(jq\mu))                               \tag{2.3}
\]

follows from (1.4).  Equal direct target rows do not imply equal universal
Fox differentials, equal global syntax, or equal refinement ancestry.

Hence the canonical representative section is a **target-computation
section only**.  It must never replace the original exact source vector when
forming the literal correction word.

## 3. Lossless two-track certificate

A full-signature A0 certificate is source-lossless when it carries two linked
tracks:

1. the source track: the immutable exact vector
   (mu=\sum_{i\in I}\mu_i e_i), with every literal ((s,P)), its accepted
   ancestry and the parent MEMBER receipt;
2. the computation track: (q\mu), every complete typed signature, the
   deterministic representative (r(b)), and the direct/precision-two
   target computed from (overline D(q\mu)).

The binding condition is the literal equality

\[
 q(\mu)_{,(s,\tau)}
 =\sum_{P:\,\Sigma_{11}(P)=\tau}\mu_{s,P}                \tag{3.1}
\]

for every bucket, reconstructed independently from the source track.  Under
(3.1), Theorem 1.1 proves that the computation track is exactly the target of
the retained source track.  No source equivalence is asserted or needed.

The current v14 producer keeps the immutable Task595 MEMBER parent and its
source-ancestry digest, reconstructs all exact keys before grouping, and emits
all path-signature and bucket rows.  Its independent checker reconstructs the
same objects.  An actual successful payload still has to be audited for the
following final interface:

\[
 \boxed{
 \text{parent exact coefficient/path vector}
 \longleftrightarrow
 \text{emitted source-ancestry identity}
 \longrightarrow
 \text{literal legal instruction compiler}.}             \tag{3.2}
\]

Equation (3.2) is a finite receipt/typing gate.  It is not supplied merely by
the target factorization (1.5).

## 4. Canonical P1 DAG coefficients

The same separation applies after a grade-two MEMBER decision.  Let (V) be
the canonical P1 row space whose ordered rows have a prior-only DAG.  A
coefficient vector (lambda\in k[V]) is expanded by reverse triangular
substitution through the authenticated `origin_reductions` and actor origins.
Because every dependency has a smaller pivot, this expansion terminates and
gives a unique vector on the registered original origins once the pivot
normalization is fixed.

Call this linear expansion

\[
 a:k[V]\longrightarrow E_{\rm origin}.                   \tag{4.1}
\]

An accepted canonical-lift/checker pair proves the algebraic identity between
(lambda) and (a(\lambda)).  To obtain a full path-bearing member one must
then bind each basis vector of (E_{\rm origin}) to the source track of
Section 3 and compile that exact vector to the literal legal instruction
grammar.  The signature representative section (j) is not used in (4.1).

Thus bucket coalescence cannot erase the information needed by the explicit
lift, provided downstream code retains the original parent vector and uses
the prior-only P1 ancestry rather than substituting representative paths as
new source words.

## 5. Exact frontier

```text
FULL-SIGNATURE DIRECT TARGET FACTORIZATION:             PAPER PROOF (v500 + here)
PRECISION-TWO TARGET FACTORIZATION:                     PAPER PROOF (v471)
CANONICAL BUCKET SECTION PRESERVES TARGET ROWS:          PAPER PROOF
CANONICAL BUCKET SECTION PRESERVES LITERAL WORDS:        NO / NOT USED
LOSSLESS CERTIFICATE REQUIRES ORIGINAL EXACT VECTOR:     PAPER REQUIREMENT
ACTUAL V14 TWO-TRACK TERMINAL AND INDEPENDENT REPLAY:     RUNNING
ACTUAL CANONICAL P1 DAG LIFT:                            OPEN / RERUN REPAIR
EXACT ORIGIN-TO-LITERAL LEGAL COMPILER:                  OPEN FINITE GATE
FULL PATH-BEARING INITIAL MEMBER:                        NOT YET ACCEPTED
COMPATIBLE R07 LIFT / FAKE / IHARA:                      NOT DECLARED
verified=false
```

`R07_SIGNATURE_BUCKET_SOURCE_ANCESTRY_SPLIT_V506_PAPER_CANDIDATE`

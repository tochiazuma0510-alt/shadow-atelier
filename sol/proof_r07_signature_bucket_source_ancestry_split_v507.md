# R07 signature-bucket/source-ancestry split: finite-scope repair v507

Date: 2026-09-04

This note is the finite-scope repair of v506 requested by the hostile audit in
Task783.  It does not replace the literal-materialization gate and does not
claim an A0, compatible lift, fake, or Ihara terminal.

## 1. Two distinct target factorizations

Keep the notation of v506.  Let

\[
 I=\{(s,P)\},\quad E=k[I],\quad
 \pi(s,P)=(s,\Sigma_{11}(P)),\quad
 \mathcal B=\pi(I),\quad Q=k[\mathcal B],
\]

and let \(q:E\to Q\) collect exact keys into full typed eleven-slot signature
buckets.  V500 proves constancy on every fibre of \(\pi\) for the complete
direct H1/H2/five-factor-pentagon row, including exponent coordinates.
Therefore there is a unique

\[
 \overline D_{\rm dir}:Q\longrightarrow L_{\rm dir},\qquad
 D_{\rm dir}=\overline D_{\rm dir}q.                 \tag{1.1}
\]

Separately, v471 Theorem 2.1 proves the reached-seed precision-two Fox
aggregation factorization

\[
 \overline D_{\leq2}:Q\longrightarrow L_{\leq2},\qquad
 D_{\leq2}=\overline D_{\leq2}q.                     \tag{1.2}
\]

No precision-two assertion is deduced from v500.  The notation
\(\overline D\) in v506 must be read as the pair
\((\overline D_{\rm dir},\overline D_{\leq2})\).

## 2. Support-restricted computation section

For a fixed exact vector \(\mu\in E\), set

\[
 \mathcal B_\mu=\operatorname{supp}(q\mu),\qquad
 Q_\mu=k[\mathcal B_\mu].
\]

For each \(b\in\mathcal B_\mu\), let \(r_\mu(b)\) be the last exact path in
the canonical sorted exact-key order used by the v14 workflow's v8 producer
and v6 checker.  Define

\[
 j_\mu:Q_\mu\longrightarrow E,\qquad
 j_\mu(e_b)=e_{r_\mu(b)}.                              \tag{2.1}
\]

Then, with \(\iota_\mu:Q_\mu\hookrightarrow Q\),

\[
 qj_\mu=\iota_\mu,
 \qquad
 D_*j_\mu=\overline D_*\iota_\mu,
 \qquad
 D_*\mu=D_*j_\mu(q\mu)                               \tag{2.2}
\]

for \(*\in\{\mathrm{dir},\leq2\}\), where \(q\mu\) is regarded as an
element of \(Q_\mu\) in the last expression.

Proof.  Every basis vector selected by \(j_\mu\) lies in the required fibre,
so the first identity follows on basis vectors.  Equations (1.1)--(1.2) give
the second identity, and the third follows by applying it to \(q\mu\).
This is exactly the domain emitted after zero-bucket deletion.  No
representative for a cancelled bucket is required.  \(\square\)

The section \(j_\mu\) is only a target-computation section.  In particular,

\[
 M(\mu)=M(j_\mu q\mu)
\]

is neither asserted nor used for ordered literal materialization \(M\).

## 3. Exact scope of the two-track certificate

The computation is lossless with respect to bucket compression only when its
source track remains the authenticated pair

\[
 (\text{Task601 parent bytes and ancestry},\ \mu),        \tag{3.1}
\]

and the bucket table is derived from that exact vector.  The present v8/v6
pair reconstructs \(\mu\) transiently from the pinned Task601 artifact and
independently checks exact-vector-to-bucket binding.  It does not make the
Task640 output self-contained: durability requires retaining the
content-addressed parent bytes, or copying an equivalent exact-vector and
ancestry receipt into the final certificate.

The pair authenticates the upstream ancestry digest but does not newly replay
the ancestry-to-leaf semantics.  Thus its proven conditional interface is

\[
 \text{authenticated Task601 exact vector}
 \longrightarrow
 \text{full-signature buckets and both target rows}.       \tag{3.2}
\]

The next finite interface is still

\[
 \boxed{
 \text{exact origin/path vector plus ancestry}
 \longrightarrow
 \text{ordered legal R07 literal instruction DAG}.}        \tag{3.3}
\]

It must preserve coefficient two, all eleven occurrence paths,
side/boundary/localization gates, a common legal owner, and reduction
compatibility.  Neither a representative bucket path nor equality of target
columns proves (3.3).

## 4. Conditional P1 statement

A fixed prior-only normalized pivot DAG gives a terminating selected
normal-form map

\[
 a:k[V]\longrightarrow E_{\rm origin}.                    \tag{4.1}
\]

This is deterministic relative to the authenticated pivot basis and origin
registry; it is not an intrinsic uniqueness theorem for origin
representations.  An accepted P1 producer/checker receipt is still required.
After that, every selected origin in \(a(\lambda)\) must be bound to (3.1) and
compiled by (3.3).  The computation section \(j_\mu\) is not used in this
source construction.

## 5. Fixed frontier after Task783

```text
DIRECT FULL-SIGNATURE TARGET FACTORIZATION:       PASS (v500 + v507 scope)
PRECISION-TWO TARGET FACTORIZATION:               PASS SEPARATELY (v471)
NONZERO-SUPPORT COMPUTATION SECTION:              PASS
GLOBAL SECTION FROM EMITTED TABLE:                NOT CLAIMED
BUCKET REPRESENTATIVES IDENTIFY SOURCE WORDS:     NO / NOT USED
BUCKET INFORMATION-LOSS OBJECTION:                CLOSED CONDITIONALLY ON RETAINED EXACT SOURCE TRACK
TASK640 SOURCE TRACK SELF-CONTAINED:               NO
ANCESTRY-TO-LEAF SEMANTIC REPLAY IN V8/V6:        NO
ACTUAL CANONICAL P1 LIFT:                         OPEN / v7 AUDIT-RERUN
EXACT ORIGIN-TO-LITERAL COMPILER RECEIPT:         OPEN FINITE GATE
SAME-OWNER MATERIALIZABILITY / A4:                OPEN
FULL PATH-BEARING INITIAL MEMBER:                 NOT YET ACCEPTED
COMPATIBLE R07 LIFT / FAKE / IHARA:               NOT CLAIMED
verified=false
```

`R07_SIGNATURE_BUCKET_SOURCE_ANCESTRY_SPLIT_V507_FINITE_SCOPE_REPAIR`

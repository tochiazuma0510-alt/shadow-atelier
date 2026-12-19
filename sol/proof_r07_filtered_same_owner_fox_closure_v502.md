# R07 filtered same-owner Fox closure v502

Author: Sol / 2026-09-04

Status: paper refinement of v388--v389, v392, and v501.  It records the
filtration power which was suppressed in the unfiltered divisor roster.
For a depth-(d) source, every literal moving-prefix or ordered-product Fox
divisor has a source representative in (J^{d+1}P), not merely somewhere in
(JP).  Hence an authenticated full-action same-owner square sends the
transport and nonlinear remainder into the depth-(d+1) actual image used by
v501.  The statement is conditional on the physical same-owner descent and
materialization ABI; it does not infer them from endpoint equality.  It also
does not supply the initial full path-bearing member.  No compatible lift,
fake certificate, or Ihara witness is declared.  `verified=false`.

## 1. The filtered divisor identities

Let (k=\mathbf F_3), let (Lambda=k[[\Gamma]]) be the completed actor
algebra, and let

\[
 J=\ker\bigl(\Lambda\longrightarrow k[[\overline\Gamma]]\bigr)
 \tag{1.1}
\]

be its closed relative ideal.  Put (P=\Lambda^r), with the closed
(J)-adic filtration.  All products and spans below are completed.

### Lemma 1.1 (ONE EXTRA RELATIVE PREFIX RETAINS THE OLD DEPTH)

If (a,b\in\Lambda) have the same coarse image and (m\in J^dP), then

\[
 \boxed{(a-b)m\in J^{d+1}P.}                              \tag{1.2}
\]

If (q_1,\ldots,q_s\in\ker(\Gamma\to\overline\Gamma)),
(p_j=q_1\cdots q_j), and (m_j\in J^dP), then

\[
 \boxed{
  \sum_{j=1}^s(p_{j-1}-1)m_j\in J^{d+1}P.}                \tag{1.3}
\]

Both conclusions persist for convergent sums and inverse limits of the
displayed finite expressions.

#### Proof

The first hypothesis says (a-b\in J), so (1.2) is the defining product
(J J^dP\subseteq J^{d+1}P).  Every (p_{j-1}) has trivial coarse image,
and hence (p_{j-1}-1\in J), which proves (1.3) term by term.  The powers
(J^eP) are closed and multiplication is continuous, so passage to limits
preserves the inclusions.  \(\square\)

The content is elementary but load-bearing: applying v388 only after
forgetting the factor (m\in J^dP) proves membership in (JP) and loses the
power needed for a Newton recursion.

### Lemma 1.2 (FILTERED ORDERED FOX DIVISOR)

Let (delta) be a crossed Fox path and suppose that literal correction
words (c_1,\ldots,c_s) materialize source pieces
(m_1,\ldots,m_s\in J^dP) through the same occurrence owner.  Then the
source instruction for

\[
 \delta(c_1\cdots c_s)-\sum_{j=1}^s\delta(c_j)             \tag{1.4}
\]

has a representative in (J^{d+1}P).

The same is true after any fixed left occurrence prefix, for inverse slots,
and for a difference of fixed and moving prefixes with the same coarse
image.

#### Proof

The exact crossed-product identity is

\[
 \delta(c_1\cdots c_s)-\sum_j\delta(c_j)
 =\sum_j(c_1\cdots c_{j-1}-1)\delta(c_j).                 \tag{1.5}
\]

The source counterpart of its (j)-th term is
((c_1\cdots c_{j-1}-1)m_j), so Lemma 1.1 puts their sum in
(J^{d+1}P).  A fixed left prefix changes only the left coefficient.
The inverse identity
(delta(c^{-1})=-c^{-1}delta(c)) and
(c^{-1}-1=-c^{-1}(c-1)) has the same property.  For two prefixes, use
the ordered difference formula v388 (2.1); every differing factor has equal
coarse image, and (1.2) retains the (J^dP) source factor.  \(\square\)

This is the filtered version of v388 Theorems 2.1 and 3.1.  No two
occurrence actions have been identified: the identities are applied to each
retained literal path before aggregation.

## 2. Descent through the actual owner

At a base (w), let

\[
 B_w:P\longrightarrow L_{\rm amb}                        \tag{2.1}
\]

be the complete eleven-occurrence first-difference map.  Retain the fine
tagged source and the full actor quotient of v392.  We use the following
single physical condition.

### Definition 2.1 (FILTERED SAME-OWNER ABI)

`FILT-OWNER` means that, compatibly on the inverse system:

1. v392's fine tagged replay, full-action aggregation descent, and
   materialization square hold for the complete H1/H2/printed-A.18 owner;
2. the relative ideal is retained, and its path-bearing divisor evaluator is

   \[
    \Sigma_w=\left.B_w\right|_{JP};                       \tag{2.2}
   \]

3. a literal source piece in (J^dP) is materialized with that same source
   piece and actor path, so the identities in Lemma 1.2 descend without
   replacing it by an endpoint-equal representative; and
4. all maps are continuous and commute with reduction.

This condition includes occurrencewise semilinearity.  It does not demand a
common action on the eleven target components: factorization happens in the
full tagged source, and only the authenticated v392 quotient is aggregated.

### Proposition 2.2 (FILTERED DIVISOR CAPTURE)

Under `FILT-OWNER`, every aggregate literal divisor of Lemma 1.2 formed from
depth-(d) source pieces belongs to

\[
 \boxed{B_w(J^{d+1}P).}                                  \tag{2.3}
\]

#### Proof

Lemma 1.2 supplies a tagged source divisor (r\in J^{d+1}P).  V392's
same-owner square identifies its physical aggregate with
(Sigma_w(r)); equation (2.2) makes this (B_w(r)).  Continuity gives the
completed statement.  \(\square\)

The proposition does not say that an arbitrary ambient vector in
(J^{d+1}L_{\rm amb}) is in the actual image.  It applies only to the
literal divisors whose source ancestry was retained.

## 3. Transport and exact nonlinear closure

Let (u) be an accumulated relative correction and write
(B_{wu}=B_w+T_{w,u}).  V357 gives (T_{w,u}) as the sum of the eleven
moving-prefix differences.

### Theorem 3.1 (TRANSPORT IS ACTUAL-IMAGE VALUED)

Under `FILT-OWNER`, for every (d\ge0),

\[
 \boxed{T_{w,u}(J^dP)\subseteq B_w(J^{d+1}P).}             \tag{3.1}
\]

#### Proof

In each occurrence, the fixed and moving prefixes have the same coarse
image.  Keep the depth-(d) source argument attached, apply the prefix part
of Lemma 1.2 before aggregation, and then use Proposition 2.2.  Summing the
eleven tagged terms proves (3.1).  \(\square\)

Now let (c_d(t)) be v369's ordered materialization of
(t\in J^dP), and define the exact remainder at (w) by

\[
 \epsilon_d(w,t)=
 \Phi(wc_d(t))-\Phi(w)-B_w(t).                            \tag{3.2}
\]

### Theorem 3.2 (EXACT ACTUAL-IMAGE REMAINDER CLOSURE)

Assume `FILT-OWNER`, v369's depth-preserving common-word materialization,
and the frozen printed factor order.  Assume also v356 for the exceptional
first class-two term and v266 Lemma 5.1 for later new-new terms.  Then every
remainder requested by the registered Newton recursion satisfies

\[
 \boxed{\epsilon_d(w,t)\in B_w(J^{d+1}P).}                \tag{3.3}
\]

#### Proof

Choose the ordered finite-source approximations used in v369 Theorem 3.1.
Subtracting the literal first difference leaves exactly three kinds of
terms.

1. A correction leaf preceded by a moving rather than frozen prefix.  This
   is a prefix divisor on a depth-(d) source piece and lies in (2.3).
2. A correction leaf preceded by one or more earlier new factors in the
   same printed product.  The exact difference is (1.5), so its complete
   aggregate again lies in (2.3).
3. A term with at least two new appearances after class collection.  The
   exceptional first class-two value is zero by v356.  At every subsequent
   registered step, v266 places it beyond the immediately requested layer;
   retaining its ordered Fox ancestry expresses it by the same source
   divisors of Lemma 1.2, now of depth at least (d+1), so Proposition 2.2
   places it in (B_w(J^{d+1}P)) (in fact often deeper).

Multiplication, inversion, conjugation, and the eleven occurrence maps
create no fourth kind: structural induction on the frozen instruction tree
uses the crossed product and inverse identities at each node.  Complete PB
boundaries and localization are applied only after this tagged expansion by
`FILT-OWNER`.  Sum the finitely many printed terms, then pass to the v369
inverse limit using closedness.  This proves (3.3).  \(\square\)

The appeal to v266 in item 3 is only a depth estimate.  Actual-image
membership comes from the retained source divisor and Proposition 2.2; it is
not inferred from ambient depth.

## 4. Consequence for the one-member theorem

Let (B=B_{w_0}), (N=B(P)), and (N_d=B(J^dP)) as in v501.  Theorem 3.1
and v501 Theorem 2.1 imply inductively that every moved derivative has

\[
 B_w(J^dP)=N_d.                                           \tag{4.1}
\]

Combining this equality with Theorem 3.2 gives

\[
 \epsilon_d(w,t)\in N_{d+1}.                             \tag{4.2}
\]

Thus `FILT-OWNER` discharges v501 conditions (2.1) and (3.3).  Once one
complete initial path-bearing member

\[
 \Phi(w_0)\in B(P)                                       \tag{4.3}
\]

is supplied, v501's fixed filtered section and Neumann recursion construct
one coherent relative pro-(3) lift on all registered refinements.

The logical compression is therefore

\[
 \boxed{
 \text{one full initial member}+\text{one filtered same-owner ABI}
 \Longrightarrow\text{all registered pro-3 refinements}.} \tag{4.4}
\]

It is not “one successful endpoint stage implies every stage.”  The second
premise is an equality of complete path-bearing maps, with compatible
reductions and retained filtration; a single endpoint projection cannot
establish it.

## 5. Finite authentication boundary

The new mathematics eliminates a membership solve at every depth.  The
remaining owner gate is an identity check, not a growing closure search.
For each finite generator coordinate it is enough to authenticate:

1. v392 full-action aggregation on the free seed basis and marked actor
   generators, including all eleven tags, inverse slots, signs, boundaries,
   localization, and printed order;
2. the same-owner materialization equality on those generators;
3. the primitive relative-ideal columns
   ((k_j-1)e_a) with their uncollapsed actor paths; and
4. reduction compatibility of the canonical formulas and manifests.

Linearity, Lemmas 1.1--1.2, and continuity then extend those identities to
every (J^dP).  A finite test at one unrelated quotient is insufficient;
the point is that the checked evaluator is the one compatible formula whose
reductions define the inverse-limit owner.

For R07 the immediate data path is:

```text
A0 fresh rho2 / first actual MEMBER:                 RUNNING
P1 canonical 8,059-row path lift:                    IMPLEMENTATION ACTIVE
FULL-ACTION SAME-OWNER GENERATOR REPLAY:              NOT YET ACCEPTED
FILTERED PREFIX/CROSS POWER BOOKKEEPING:              PAPER PROOF (THIS NOTE)
PER-RUNG FRESH MEMBERSHIP SOLVES AFTER OWNER ACCEPTS:  NOT NEEDED
COMPATIBLE RELATIVE PRO-3 LIFT:                       CONDITIONAL
MIXED-PRIME / PERFECT-CORE / SETTLEMENT:              SEPARATE
FAKE / IHARA WITNESS:                                 NOT DECLARED
```

`R07_FILTERED_SAME_OWNER_FOX_CLOSURE_V502_PAPER_GRADE`

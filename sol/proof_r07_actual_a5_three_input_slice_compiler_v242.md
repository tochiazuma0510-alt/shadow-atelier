# R07 actual A5 three-input slice compiler v242

Author: Sol / 2026-08-28

Status: paper production theorem and exact certificate contract.  V238 gives
the endpoint-zero affine slice and v239 fixes the actual row signs.  This note
joins those results to the word-independent A4 kernel and proves that A5 can
be executed by one finite, word-bearing invariant closure in the full Fox
cokernel.  The closure is performed before the non-equivariant printed block
sum, in the eleven-occurrence space; this supersedes any reading of v238
Section 4 which closes already block-summed endpoint rows.  The original
target need not be a cycle.  No actual A2/A3/A4 terminal, pointed multiplier,
compatible lift, fake certificate, or Ihara witness is declared.
`verified=false`.

## 1. Four authenticated objects, three mathematical inputs

Retain the first relative Frattini edge

\[
 F(x,y)\twoheadrightarrow\Delta _1\twoheadrightarrow\Delta _0,
 \qquad K=\ker(\Delta _1\to\Delta _0),
\tag{1.1}
\]

and put

\[
 A=\mathbf F_3[\Delta _1],\qquad
 I=\ker(A\to\mathbf F_3[\Delta _0]).
\tag{1.2}
\]

The actual A5 computation has three mathematical inputs, although their
provenance uses four accepted packages.

1. **Endpoint base point.**  A positive A2+A3 package supplies the eleven
   occurrence vector \(w\), the block target \(\bar\epsilon _1\), and a
   literal roof-fibre coefficient

   \[
    \widetilde\kappa _0
      =\sum_g\lambda_g(s(g)[x,y]^3-s(g)),
    \qquad \Phi(\kappa _0)=\bar\epsilon _1.
   \tag{1.3}
   \]

2. **Complete relative ideal generators.**  A positive A4 package supplies
   a word-bearing basis \(s_1,\ldots,s_t\) of \(K\), with complete source
   words and successor-row ancestry.  Hence

   \[
    I=\sum_{i=1}^t A(s_i-1).
   \tag{1.4}
   \]

3. **Actual pointed rows.**  The actual task193 affine arithmetic together
   with the accepted task192 word supplies, in the full three-block Fox
   cokernel \(Z^{\rm full}_1\),

   \[
    d_1=-\mathscr D_1(g_{760}),
    \qquad
    e_1=-\beta^{193}_1=-\mathscr D_1(f).
   \tag{1.5}
   \]

The first mathematical input is represented by accepted A2 and A3 receipts;
this is why the executable dependency cone has four packages.  No package may
be replaced by a SELFTEST object or by a same-schema object bound to a
different task192 word.

## 2. Literal coefficient action in the full cokernel

Let \(u,v\in F\) be retained source words and let \([r]\in
Z^{\rm full}_1\) be a block-tagged Fox row.  Define

\[
 (u-v)[r]=\rho_1(u)[r]-\rho_1(v)[r].
\tag{2.1}
\]

Each translate in (2.1) is computed before quotient reduction, through all
three printed blocks, and is then reduced by the complete translated PB3/PB4
boundary family.  Since presentation boundaries form an \(A\)-submodule,
(2.1) is independent of the chosen representative of \([r]\).

### Lemma 2.1 (NONCYCLE ROWS ARE VALID INPUTS)

Formula (2.1) is well defined for every row in \(Z^{\rm full}_1\); it does
not require \(D_1[r]=0\).  In particular every A4 coefficient term

\[
 g(s_i-1)=gs_i-g
\tag{2.2}
\]

acts literally on \(d_1\), even when
\(D_1d_1=1-R(g_{760})\ne0\).

#### Proof

The cellular identity \(D_1D_2=0\) implies that the left group action
preserves \(\operatorname{im}D_2\), so it descends from \(C_1\) to
\(C_1/\operatorname{im}D_2\).  Being in \(\ker D_1\) is not part of that
quotient construction.  Linearity then gives (2.1)--(2.2). \(\square\)

As a separate audit, endpoints must obey

\[
 D_1((u-v)d_1)
 =\rho_1(u)(1-R(g_{760}))
  -\rho_1(v)(1-R(g_{760})).
\tag{2.3}
\]

This identity catches a consumer which silently replaces \(d_1\) by a
cycle.

## 3. The finite joint closure

Define first the occurrence-valued action map

\[
 \widehat\Phi:I\to\widehat E_1,
 \qquad \widehat\Phi(\theta)=\theta\odot w,
\tag{3.1}
\]

and only then the printed block map

\[
 \Phi=C\widehat\Phi:I\to E_1^{\rm blk}.
\tag{3.2}
\]

The occurrence-dependent action makes \(\widehat E_1\) an \(A\)-module, but
\(C\) is only \(\mathbf F_3\)-linear and is not asserted to be
\(A\)-linear.  Therefore define the load-bearing lifted joint map

\[
 \widehat\Psi:I\to Z_1^{\rm full}\oplus\widehat E_1,
 \qquad
 \widehat\Psi(\theta)=(\theta d_1,\theta\odot w).
\tag{3.3}
\]

For each A4 kernel word form the occurrence-level seed

\[
 \widehat v_i=\widehat\Psi(s_i-1)
 =\bigl((s_i-1)d_1,\ (s_i-1)\odot w\bigr).
\tag{3.4}
\]

Close the span of the \(\widehat v_i\) under the simultaneous action of
\(x^{\pm1},y^{\pm1}\).  Every rank-raising row retains a coefficient
ancestry

\[
 \theta_j=\sum_\ell a_{j\ell}\,g_{j\ell}(s_{i(j,\ell)}-1),
 \qquad \widehat\ell_j=\widehat\Psi(\theta_j).
\tag{3.5}
\]

### Theorem 3.1 (FINITE COMPLETE A5 JOINT IMAGE)

When the invariant queue exhausts,

\[
 \boxed{
 \widehat L:=\operatorname{span}_{\mathbf F_3}
                     \{\widehat\ell_j\}
   =\operatorname{im}\widehat\Psi.}
\tag{3.6}
\]

No enumeration of \(\Delta _1\), \(I\), or the elements of \(K\) is
required.

#### Proof

Equation (1.4) writes every \(\theta\in I\) as a sum of marked translates
of the \(s_i-1\).  The map \(\theta\mapsto\theta d_1\) is \(A\)-linear, and
the eleven separate occurrence actions make
\(\theta\mapsto\theta\odot w\) \(A\)-linear.  Thus applying a marked
translate to (3.4) gives the two coordinates of
\(\widehat\Psi(g(s_i-1))\).  Hence the invariant closure contains
\(\operatorname{im}\widehat\Psi\).  Conversely every queued row is obtained
from (3.4) by those operations and therefore lies in the image.  Finite
dimension makes a rank-raising queue terminate and proves (3.6).
\(\square\)

It would be invalid to replace the second coordinate of (3.4) by its block
sum and then act on that sum: two occurrence coordinates in the same printed
block generally have different conjugated actions.  The map \(C\) is applied
only after each occurrence action has been completed.

The proof uses only queue exhaustion.  A word-radius stop or resource cap is
`UNKNOWN_RESOURCE`, not completeness.

## 4. Extracting the endpoint-zero slice with ancestry

Write the terminal occurrence-level joint basis as

\[
 \widehat\ell_j=(z_j,\widehat\eta_j)
      =\widehat\Psi(\theta_j),
 \qquad 1\le j\le m.
\tag{4.1}
\]

Compute a complete nullspace basis only after applying the printed block sum
to the occurrence coordinates:

\[
 N=\{a=(a_j)\in\mathbf F_3^m:
             C(\sum_ja_j\widehat\eta_j)=0\}.
\tag{4.2}
\]

For every retained null vector put

\[
 h_a=\sum_ja_jz_j,
 \qquad
 \vartheta_a=\sum_ja_j\theta_j.
\tag{4.3}
\]

Then, exactly as in v238,

\[
 \boxed{
 Hd_1=\operatorname{span}\{h_a:a\in\text{a basis of }N\},
 \qquad H=\ker\Phi.}
\tag{4.4}
\]

An independent checker must prove both containments in (4.4): reconstruct
the complete occurrence-level joint span with a different pivot order,
recompute (4.2), and reduce every producer slice row against the independent
slice and conversely.  A matching rank alone is insufficient.  In particular,
the nullspace is not the kernel of the raw occurrence projection; nonzero
occurrence coordinates which cancel under \(C\) belong to the slice.

Each \(\vartheta_a\) is retained in the literal roof-fibre form (2.2).  Its
endpoint-zero assertion is directly replayed as

\[
 \Phi(\vartheta_a)
   =C(\vartheta_a\odot w)=0,
 \qquad
 \vartheta_ad_1=h_a.
\tag{4.5}
\]

## 5. One target, two exact terminals

From (1.3) and (1.5) form

\[
 \boxed{
 r_0=e_1-\kappa_0d_1
     =-\beta^{193}_1-\kappa_0d_1.}
\tag{5.1}
\]

The target is computed in the full cokernel with complete boundary ancestry;
it is not read from a producer Boolean.

### Theorem 5.1 (ACTUAL A5 SLICE TERMINAL)

Exactly one of the following finite certificates exists.

1. **MEMBER.**  A coefficient vector \((c_a)\) with

   \[
    r_0=\sum_ac_ah_a
       =\theta d_1,
    \qquad
    \theta=\sum_ac_a\vartheta_a\in H.
   \tag{5.2}
   \]

   Then

   \[
    \boxed{\mu_1=\kappa_0+\theta,
    \qquad \mu_1d_1=e_1,
    \qquad \Phi(\mu_1)=\bar\epsilon _1.}
   \tag{5.3}
   \]

2. **NONMEMBER.**  A functional \(\varphi\) annihilating every independently
   regenerated row of \(Hd_1\) and satisfying

   \[
    \varphi(r_0)=1.
   \tag{5.4}
   \]

   This excludes every endpoint-compatible pointed multiplier for the fixed
   task192 lower word.

#### Proof

Finite-dimensional linear algebra gives either membership ancestry or a
separating functional.  Equations (4.4) and (5.1) identify that decision with
the v238 criterion.  In the positive case, (4.5) gives
\(\Phi(\theta)=0\), while (1.3) gives
\(\Phi(\kappa_0)=\bar\epsilon _1\); (5.2) gives the pointed equality.
This proves (5.3).  Applying (5.4) to any hypothetical equality proves the
negative statement. \(\square\)

Neither terminal decides exact PB endpoint zero.  MEMBER says only that the
pointed coefficient also passes the complete matching exponent-nine screen.

## 6. Direct A6 handoff

Both summands of \(\mu_1\) carry literal source ancestry:

- (1.3) consists of pairs \(s(g)[x,y]^3-s(g)\);
- every term of \(\theta\) consists of pairs \(gs_i-g\).

Therefore a positive receipt emits directly

\[
 \widetilde\mu_1=\sum_qc_q(U_q-V_q),
 \qquad \rho_0(U_q)=\rho_0(V_q),
\tag{6.1}
\]

after free reduction and coefficient collection.  A6 need only replay the
roof-fibre partition with task198 and bind the same literal polynomial to A7.
No successor-element roster, second blind word search, or Neumann power of an
auxiliary \(\beta\) occurs on this branch.

## 7. Minimal production receipt

An acceptable A5 receipt contains at least:

1. exact hashes and positive terminals of the A2, A3, A4, task192, task193,
   and independent-checker objects, all bound to the same roof/tower and
   literal corrected word;
2. the block-tagged rows (1.5), all identities in v239 (4.1), and complete
   boundary reductions;
3. every literal term of (1.3) and its direct \(\kappa_0d_1\) action;
4. the A4 kernel words and every occurrence-level seed (3.4);
5. every rank-raising joint row, pivot, parent/action edge, boundary
   ancestry, and coefficient ancestry (3.4);
6. a complete occurrence-level endpoint transcript, the post-`C` nullspace,
   and a two-way slice comparison;
7. the literal target (5.1) and either (5.2) or (5.4);
8. on MEMBER, all equations (5.3), roof reduction of \(\mu_1\) to zero, and
   the literal pair polynomial (6.1); and
9. mutations of the task193 sign, noncycle endpoint of \(d_1\), one kernel
   word, coefficient order, occurrence tag, premature block summation,
   boundary coefficient, joint action, null vector, target sign, member
   ancestry, and dual pairing.

The independent checker reconstructs the rows from literal words and the
complete boundary oracle.  Hashes authenticate inputs but never replace row,
span, or equality replay.

## 8. Fixed frontier

```text
FULL-COKERNEL ACTION ON NONCYCLE d1:                 PAPER PROOF
A4 K SEEDS GENERATE OCCURRENCE-LIFTED JOINT IMAGE:   PAPER PROOF
POST-C ENDPOINT NULLSPACE GIVES EXACT Hd1 SLICE:     PAPER PROOF
PREMATURE BLOCK-SUMMED ORBIT CLOSURE:                REJECTED
MEMBER ANCESTRY -> POINTED ENDPOINT-COMPATIBLE mu1:  PAPER PROOF
POSITIVE mu1 -> DIRECT ROOF-FIBRE A6 HANDOFF:         PAPER PROOF
ACTUAL A2/A3/A4/TASK193 INPUTS:                       NOT AVAILABLE
ACTUAL JOINT QUEUE / SLICE TERMINAL:                  NOT COMPUTED
ACTUAL mu1 / M / EXACT THREE PB ENDPOINTS:            NOT COMPUTED
COMPATIBLE COFINAL LIFT / FAKE / IHARA:               NOT CONSTRUCTED
```

`R07_ACTUAL_A5_THREE_INPUT_SLICE_COMPILER_V242_PAPER_GRADE`

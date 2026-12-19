# Sol Task807 — hostile audit of recursive affine-return source lift v519

## Ruling

**PASS as a conditional paper theorem.**  V519 repairs the defect isolated
in Task805.  It no longer infers a typed instruction from the bare fact that
a literal word lies in a group kernel.  It assumes one typed base discrepancy
and thereafter constructs every affine partner, averaged correction, and
next discrepancy by return, conjugation, ordered product and inverse applied
to already typed trees.  The only depth promotion is the separately stated
`SOURCE-GRADE-EXACT` retyping gate.

That gate is legitimate under its stated strict reading: `RetypeZero` keeps
the identical literal SLP and all of its owner/path/side tags, assigns no
physical value, and is permitted only after the actual correction-source
grade—not an eleven-occurrence image—has been proved zero.  It is therefore
a proof-carrying coercion of an existing word into the next filtered source,
not v505's adjunction of a new formal preimage.  The actual base certificate
and the actual `SOURCE-GRADE-EXACT`/reduction replay remain open finite ABI
gates; v519 does not pretend to discharge them.

Two harmless textual normalizations should be made when v519 is reused.
The Schreier section must be normalized by \(s(1)=1\), as is conventional,
and v519 (4.1) contains byte `0x08` where `\bigl` was intended.  Also,
“strictly weaker than `PHYSICAL-JET-SATURATION`” is safest read as
“source-only and logically separate”; v504 does not itself prove
`SOURCE-GRADE-EXACT`.  None of these changes the theorem or adds a new
membership gate.

## 1. Exact status of the cited chain

- Task805 accepted v517's affine group formula, characteristic-three
  average, retained-discrepancy induction and inverse-limit argument.  It
  rejected only the unproved lift from a kernel word to a depth-filtered,
  same-owner source record.
- V511 gives a forward compiler from an authenticated normal-relator DAG to
  a direct accumulated-kernel word.  It does not give a typed inverse from an
  arbitrary kernel value.
- V514 returns an already typed tree, with the product reversal retained,
  and materializes the ordered characteristic-three average of existing
  trees.  It does not type a previously unauthenticated whole-point
  discrepancy.
- V504, with the Task770 ruling, applies only after its correction is an
  actual record in \(X^r\).  `PHYSICAL-JET-SATURATION` supplies physical
  Taylor remainder records; it cannot be used to create the source record to
  which the Taylor theorem is to be applied.

V519 respects all four boundaries: \(D_0^\Delta\) is an explicit premise,
the recursive records are built before v504 is invoked, and the source-grade
promotion is not inferred from a physical output.

## 2. Noncommutative identities and factor order

Write

\[
 \Delta_r=w_r^{-1}\mathfrak r(w_r),
 \qquad
 \Theta_{W_r}(T)\longmapsto
 w_r^{-1}\mathfrak r(m(T))w_r.
\]

The actor in v519 (3.3) is correctly \(W_r^{-1}\): since
`Act(P,T)` materializes as \(P\,m(T)P^{-1}\), it gives exactly the displayed
conjugate and not its opposite.

For \(c_r=m(T_r)\), the first ordered record in (3.4) has value

\[
\begin{aligned}
 m(P_r)
 &=w_r^{-1}\mathfrak r(c_r)w_r\,
   w_r^{-1}\mathfrak r(w_r)\\
 &=w_r^{-1}\mathfrak r(c_r)\mathfrak r(w_r)
 =A_{w_r}(c_r).
\end{aligned}
\]

Consequently

\[
 m(E_r)=c_r^{-1}A_{w_r}(c_r)^{-1}.
\]

The order is load-bearing and correct: it is `Inv(T_r)` followed by
`Inv(P_r)`, not the inverse of the product \(T_rP_r\).

Put \(e_r=m(E_r)\) and \(w_{r+1}=w_re_r\).  Before retyping, v519's
three-factor record has value

\[
\begin{aligned}
 m(\widetilde D_{r+1})
 &=e_r^{-1}
   w_r^{-1}\mathfrak r(e_r)w_r
   w_r^{-1}\mathfrak r(w_r)\\
 &=e_r^{-1}w_r^{-1}\mathfrak r(e_r)\mathfrak r(w_r)\\
 &=(w_re_r)^{-1}\mathfrak r(w_re_r)\\
 &=e_r^{-1}A_{w_r}(e_r).
\end{aligned}
\]

Thus the required order is exactly

\[
 E_r^{-1}\,\Theta_{W_r}(E_r)\,D_r^\Delta.
\]

No free words have been commuted.  Only the two adjacent factors
\(w_rw_r^{-1}\) are cancelled, and anti-multiplicativity is used in the
correct order
\(\mathfrak r(w_re_r)=\mathfrak r(e_r)\mathfrak r(w_r)\).

## 3. Active \(\mathbf F_3\) calculation

On \(D_r=C^r/C^{r+1}\), let

\[
 A(d)=\delta_r+\theta_rd,
 \qquad A^2=1.
\]

The class of v519's literal \(E_r\) is

\[
 [e_r]=-d_r-A(d_r)
       =2\bigl(d_r+A(d_r)\bigr)
       ={1\over2}\bigl(d_r+A(d_r)\bigr),
\]

because \(2=-1=1/2\) in \(\mathbf F_3\).  This is the affine midpoint of
the ordinary correction and its returned whole-point partner.  It is fixed:

\[
 A([e_r])=[e_r].
\]

If \(d_r\) is in the active zero fibre, return stability puts \(A(d_r)\)
in the same fibre, so their midpoint cancels the same leading residual.
This uses the physical relation only to establish cancellation; affine
fixedness itself is a correction-layer statement.

For the explicit next-discrepancy tree,

\[
 [m(\widetilde D_{r+1})]
 =-[e_r]+A([e_r])=0\quad\text{in }D_r.                 \tag{A}
\]

Equation (A) proves that the already constructed literal word has zero
active **correction** class.  It uses no physical-image equality.  It does
not, by itself, prove that the record belongs to \(X^{r+1}\); that latter
typing step is exactly the separately assumed `RetypeZero` operation.  V519
keeps these two statements separate.

## 4. `RetypeZero` and the source ABI

The safe and necessary interpretation of `SOURCE-GRADE-EXACT` is the
following implication in the actual registered source:

\[
 T\in X^r,\qquad
 [m(T)]=0\text{ in the authenticated correction-source grade},\qquad
 \text{all retained tags pass}
 \Longrightarrow
 \operatorname{RetypeZero}_r(T,\zeta)\in X^{r+1}.
\]

The output must be the same complete record, apart from its proved depth
type.  In particular it must satisfy

\[
 m(\operatorname{RetypeZero}_r(T,\zeta))=m(T),
\]

retain the same literal DAG, actor paths, side, normalized, boundary and
localization data, have the same value under every later physical evaluator,
and commute with every registered reduction.  “Zero grade” must mean zero
in the exact source filtration whose next term is \(X^{r+1}\); zero after a
physical quotient, an aggregated eleven-slot map, or merely an endpoint
projection is insufficient.

V519 states this as an ABI premise rather than claiming to derive it from
(A).  On that reading it is noncircular.  Unlike v505's `Rem_C`, it neither
creates a new word nor stipulates that a chosen physical target is its image.
It only reclassifies an existing literal word after an independently
checkable source equality.  Because the rule is part of the grammar before
the residual is known, it is target-independent.

The actual finite owner must still prove this exactness and the reduction
square.  If an implementation checked only the group endpoint or the
physical row, the theorem's premise would fail; that would not be a failure
of the conditional theorem.  Similarly, return, `Act`, `Prod` and `Inv`
must be typed operations on all the retained side data, not merely operations
in the ambient free group.  V519 places these requirements in
`SOURCE-GRADE-EXACT` and in Theorem 5.1(2),(4), so they remain honest open
gates.

## 5. Base Schreier rewrite

Let

\[
 u=\ell_1\cdots\ell_k,
 \qquad \ell_i=a_i^{\epsilon_i},
 \qquad h_i=h_{i-1}\psi(\ell_i),\quad h_0=1.
\]

Normalize the transversal by \(s(1)=1\) and put

\[
 q_i=s(h_{i-1})\ell_i s(h_i)^{-1}.
\]

Each \(q_i\) maps to one in \(H\).  The ordered product telescopes literally
in \(F\):

\[
 q_1\cdots q_k
 =s(1)\ell_1\cdots\ell_k s(h_k)^{-1}.
\]

When \(u\in\ker(F\to H)\), \(h_k=1\), so this is exactly \(u\).
Inverse letters are correct as printed.  For \(\ell_i=a^{-1}\), the factor

\[
 s(h)a^{-1}s(ha^{-1})^{-1}
\]

is the inverse of the oppositely oriented Schreier edge, and the same
telescoping calculation applies.  The finite set of these edge words is a
finite generating roster for the direct kernel, so a retained ordered list
is a direct-kernel ancestry certificate.

This does not automatically make the result an element of the particular
registered \(X^0\).  The Schreier edge roster must be admitted as source
leaves or expanded into that owner's registered complete relator roster.
V519 correctly keeps \(D_0^\Delta\in X^0\), its side/normalized/boundary/
localization fields and its reduction data as the actual base hypothesis.
Nor does the rewrite prove preferred-formation membership.

Compatibility requires one retained base DAG whose reductions are replayed;
independently choosing unrelated transversals and rewrites at every finite
level would not suffice.  With that reading of (2.2), one base record really
does suffice.  Every later discrepancy is the explicit recursion above, and
`RetypeZero` keeps that same tree.  There is no hidden depthwise normal-
relator decomposition or kernel-to-source inverse choice.

## 6. Compatibility, Newton use and limit

Assume the ordinary records \(T_r\) are compatible.  Naturality of return,
the recorded actor \(W_r^{-1}\), ordered product and inverse then makes
\(P_r,E_r,\widetilde D_{r+1}\) compatible.  Naturality of the independently
authenticated `RetypeZero` receipt promotes the same compatible tree to
\(D_{r+1}^\Delta\).  No compact choice among unrelated source preimages is
made after the base.

The proof invokes v504 only after \(E_r\in X^r\) has been built.  Its active
class cancels the leading residual, and the still-open
`PHYSICAL-JET-SATURATION` ABI then places the nonlinear physical remainder
one depth deeper.  V504 is not used to construct \(P_r\), \(E_r\), or the
retyped discrepancy.

Since \(e_r\in C^r\), the partial products are Cauchy under the registered
materialization hypothesis.  Since the exact discrepancy at stage \(r\) is
represented by \(D_r^\Delta\in X^r\), it vanishes in every fixed finite
quotient once \(r\) is sufficiently large.  On the inherited cofinal,
separated return-closed tower, continuity gives

\[
 \Phi(w_\infty)=0,
 \qquad \mathfrak r(w_\infty)=w_\infty.
\]

The cofinality/separatedness of the correction filtration and continuity of
return are load-bearing inherited hypotheses and should remain explicit
whenever Theorem 5.1 is excerpted.

The theorem neither constructs the ordinary \(T_r\)'s nor proves the base
source record, `SOURCE-GRADE-EXACT`, the initial A0 member, or actual
`PHYSICAL-JET-SATURATION`.  It asserts no preferred formation ancestry,
compatible R07 lift, fake certificate, or Ihara witness.

## 7. Terminal ruling

NONCOMMUTATIVE_ORDER=PASS
ACTIVE_F3_AFFINE_MIDPOINT=PASS
NEXT_DISCREPANCY_LITERAL_RECURRENCE=PASS
RETYPEZERO=VALID_CONDITIONAL_SOURCE_ABI;ACTUAL_REPLAY_OPEN
BASE_DELTA0_TYPED_RECORD=OPEN_ACTUAL_GATE
LATER_DEPTHWISE_KERNEL_INVERSE_REQUIRED=no
INITIAL_A0/PHYSICAL_JET_SATURATION/COMPATIBLE_LIFT/FAKE/IHARA=NOT_CLAIMED
verified=false
VERDICT=PASS_RECURSIVE_AFFINE_SOURCE_V519

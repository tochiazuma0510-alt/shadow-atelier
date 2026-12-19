# R07 affine-return whole-point Newton symmetrizer v517

Author: root Sol / 2026-09-04

Status: finite paper repair of the rejected all-depth claim in v515.  The
return partner at a Newton step is the returned **whole point**, expressed in
the current right-correction coordinate.  Its active-layer coordinate is
`delta_r + theta_r d_r`, not merely `theta_r d_r`.  Averaging those two actual
truncated solutions gives a return-fixed correction through the next depth.
The construction is a literal word made only from the known partial word,
the ordinary correction, return, inverse and ordered product.  It introduces
no second membership solve.

The theorem remains conditional on v504's actual full path-bearing initial
member and `PHYSICAL-JET-SATURATION` ABI.  It does not supply either premise,
does not promote A0 or a grade-two decision, and declares no compatible R07
lift, fake certificate or Ihara witness.  V515's formula (4.1) is superseded.
`verified=false`.

## 1. Return in a moving right-correction coordinate

Let `F=F(x,y)` be the literal word group and let

\[
 \mathfrak r:F\longrightarrow F
\]

be the return anti-involution of v77, so
`r(uv)=r(v)r(u)` and `r^2=1`.  Work at one registered return-closed finite
window.  Let `w` be the known partial word and let `c` be a legal right
correction, so the updated point is `wc`.

Define the literal affine return partner of `c`, relative to the same base
`w`, by

\[
 \boxed{
 \operatorname{ARet}_w(c)
   :=w^{-1}\mathfrak r(c)\mathfrak r(w).}                \tag{1.1}
\]

This is forced by the update side:

\[
 \boxed{
 \mathfrak r(wc)=w\operatorname{ARet}_w(c).}             \tag{1.2}
\]

It is not the raw returned correction `r(c)`.  The map in (1.1) is an affine
involution on corrections relative to `w`.  Indeed,

\[
 w\operatorname{ARet}_w(\operatorname{ARet}_w(c))
 =\mathfrak r\!\left(w\operatorname{ARet}_w(c)\right)
 =\mathfrak r^2(wc)=wc.                                  \tag{1.3}
\]

Let `C^r/C^{r+1}=D_r` be the active elementary abelian correction layer,
written additively over `k=F_3`.  The Newton invariant at depth `r` includes

\[
 \Delta_w:=w^{-1}\mathfrak r(w)\in C^r,                 \tag{1.4}
\]

which says exactly that `w` is return-fixed modulo the already settled
depth.  Put `delta_r=[Delta_w]`.  Factoring (1.1) gives

\[
 \operatorname{ARet}_w(c)
 =\bigl(w^{-1}\mathfrak r(c)w\bigr)\Delta_w.             \tag{1.5}
\]

Thus on `D_r`, for `d=[c]`,

\[
 \boxed{
 A_{w,r}(d):=[\operatorname{ARet}_w(c)]
             =\delta_r+\theta_{w,r}d,}                  \tag{1.6}
\]

where `theta_{w,r}` is the linear map induced by
`c -> w^{-1}r(c)w`.  Equation (1.3) implies

\[
 \theta_{w,r}^2=1,
 \qquad \theta_{w,r}\delta_r=-\delta_r.                 \tag{1.7}
\]

The translation `delta_r` is allowed to be nonzero.  It is precisely the
deeper return discrepancy which v515 omitted.

### Lemma 1.1 (LITERAL AFFINE PARTNER IS IN THE SAME DIRECT SOURCE)

Assume the registered correction lane is the complete direct accumulated-
kernel lane used by v504, with its return-stable filtration and its stated
relative, side, boundary, normalized and localization conditions.  If
`c in C^r` and (1.4) holds, then

\[
 \boxed{\operatorname{ARet}_w(c)\in C^r.}                \tag{1.8}
\]

The literal constructor (1.1) commutes with every registered reduction.  If
`c` and the two whole points `wc`, `r(wc)` satisfy the registered side and
normalized lane, then (1.8) satisfies those same correction conditions.

#### Proof

Write `U` for the accumulated normal kernel.  Return stability from v514
gives `r(c) in U`; normality gives `w^{-1}r(c)w in U`; and (1.4) puts
`Delta_w` in the active relative kernel.  Their ordered product (1.5) is in
`U`.  Return and conjugation preserve the filtration, so both factors have
depth at least `r`.

The remaining registered conditions are differences of two points in the
same return-stable affine lane: by (1.2), `w ARet_w(c)=r(wc)`.  Hence the
correction from `w` to that returned whole point has the same side, boundary,
normalized and localization type.  Equivalently, for the normalized
homomorphism, the first factor has zero coordinate when `c` does and the
second has coordinate `nu(r(w))-nu(w)=0` on the return-stable lane.

Every operation in (1.1) is literal and pre-existing.  Reduction commutes
with return, inverse and ordered product, proving naturality.  No formal
evaluated-state or remainder node has been introduced.  QED.

The lemma is about the complete direct lane.  A smaller preferred formation
sublane is covered only when its own return/affine-difference closure is
registered; it is not inferred from normality.

## 2. The correct affine average

At the active quotient, write the actual leading residual relative to `w` as

\[
 F_{w,r}(d)=\beta_{w,r}+B_{w,r}d.                        \tag{2.1}
\]

Do not assume an action on the eleven-occurrence target.  Assume only that
the exact truncated zero locus is return-stable.  If an ordinary correction
`d` satisfies

\[
 F_{w,r}(d)=0,                                           \tag{2.2}
\]

then (1.2) and return stability say that the second actual correction
`A_{w,r}(d)` satisfies the same equation.  Define

\[
 \boxed{
 d^{\mathrm{aff}}_+
 :=\frac12\bigl(d+A_{w,r}(d)\bigr)
 =\frac12\bigl(d+\delta_r+\theta_{w,r}d\bigr).}         \tag{2.3}
\]

### Lemma 2.1 (AFFINE-FIBRE AVERAGING)

The class (2.3) cancels the same leading residual and is fixed by the affine
return:

\[
 \boxed{
 F_{w,r}(d^{\mathrm{aff}}_+)=0,
 \qquad
 A_{w,r}(d^{\mathrm{aff}}_+)=d^{\mathrm{aff}}_+.}        \tag{2.4}
\]

#### Proof

Both `d` and `A_{w,r}(d)` lie in the same affine zero fibre of (2.1), so
their average does also.  Using (1.7),

\[
\begin{aligned}
 A_{w,r}(d^{\mathrm{aff}}_+)
 &=\delta_r+\frac12
   (\theta d+\theta\delta_r+d)\\
 &=\frac12(d+\delta_r+\theta d)
  =d^{\mathrm{aff}}_+.
\end{aligned}                                           \tag{2.5}
\]

This uses only that `2` is invertible.  QED.

Over `F_3`, `1/2=2=-1`.  If `c=m(T)` is the ordinary literal correction and
`\hat c=ARet_w(c)`, one registered literal representative of (2.3) is

\[
 \boxed{
 c^{\mathrm{aff}}_+
 :=c^{-1}\widehat c^{-1}
 =c^{-1}\bigl(w^{-1}\mathfrak r(c)\mathfrak r(w)\bigr)^{-1}.} \tag{2.6}
\]

In the active abelian exponent-three layer its value is

\[
 -d-A_{w,r}(d)=2(d+A_{w,r}(d))
 =\frac12(d+A_{w,r}(d)).                                 \tag{2.7}
\]

The displayed factor order is part of the instruction record.  Lemma 1.1
puts both factors in the same legal direct source.  Equation (2.6), unlike
v515 (2.1), includes the whole-point translation `Delta_w`.

## 3. Corrected all-depth Newton induction

Use v504's return-closed cofinal pro-3 tower and depth filtration.  Retain all
of v504 Theorem 6.1's hypotheses: one actual full path-bearing initial member,
the actual word-bearing `PHYSICAL-JET-SATURATION` ABI, strict transported
images, compatible legal sources, Cauchy materialization, continuity and
separation.  Assume also that return preserves the registered whole-point
lane and every exact truncated solution locus.

At depth `r`, maintain the two invariants

\[
 \Phi(w_r)\in N_r,
 \qquad
 \Delta_r:=w_r^{-1}\mathfrak r(w_r)\in C^r.             \tag{3.1}
\]

The second invariant is return fixedness modulo depth `r`, not exact literal
fixedness.  At the base depth it follows from v77: `w_0` and
`r(w_0)` lie over the same coarse R07 point, so their literal quotient is in
the initial relative kernel.  V504 supplies an ordinary depth-`r` correction
`c_r=m(T_r)` whose
class `d_r` kills the current leading residual.  Form, literally,

\[
 \widehat c_r
 :=w_r^{-1}\mathfrak r(c_r)\mathfrak r(w_r),
 \qquad
 e_r:=c_r^{-1}\widehat c_r^{-1},
 \qquad
 w_{r+1}:=w_re_r.                                       \tag{3.2}

### Theorem 3.1 (AFFINE-RETURN PHYSICAL-JET NEWTON LIFT)

Under the preceding hypotheses, the ordinary v504 Newton construction can
be replaced at every depth by (3.2).  The result satisfies

\[
 \boxed{
 \Phi(w_{r+1})\in N_{r+1},
 \qquad
 w_{r+1}^{-1}\mathfrak r(w_{r+1})\in C^{r+1}.}          \tag{3.3}

The compatible Cauchy product `w_infinity` consequently has zero actual
residual and is return-fixed in the inverse limit.

#### Proof

The ordinary updated point `w_r c_r` is a solution modulo depth `r+1`.
Return stability and (1.2) show that

\[
 \mathfrak r(w_rc_r)=w_r\widehat c_r                    \tag{3.4}
\]

is a second solution in the same truncated fibre.  Lemma 2.1 says that the
active class of `e_r` both cancels the same leading residual and is fixed by
the affine return.  Lemma 1.1 and (2.6) give its literal same-owner legal
materialization.

Apply v504 Lemma 4.1 to this legal correction.  Its complete nonlinear
Taylor remainder is represented in the same owner one depth deeper, so the
first inclusion in (3.3) follows exactly as in v504 (6.4).  Affine fixedness
of the active class means

\[
 \mathfrak r(w_re_r)\equiv w_re_r\pmod {C^{r+1}},       \tag{3.5}

which is the second inclusion in (3.3).  No claim of an exact nonabelian
word equality is needed.  The possible difference in (3.5) is the next
literal translation `Delta_{r+1}` and is retained in the next use of (3.2),
rather than discarded.

All constructors in (3.2) commute with the registered reductions.  Thus the
v504 compact-fibre argument supplies compatible histories, and increasing
depth makes their product Cauchy.  For every fixed finite quotient, (3.3)
makes both the residual and the return discrepancy eventually zero.
Continuity, cofinality and separatedness give

\[
 \Phi(w_\infty)=0,
 \qquad \mathfrak r(w_\infty)=w_\infty.                 \tag{3.6}
\]

QED.

## 4. No second symmetric membership search

The valid statement is fibrewise and affine.  For a fixed partial word `w`
and cancellation target, let

\[
 Z_{w,r}=\{d\in D_r:F_{w,r}(d)=0\}.                     \tag{4.1}
\]

If `Z_{w,r}` is stable under `A_{w,r}`, then the averaging retraction

\[
 \operatorname{Av}_{w,r}(d)
 =\frac12(d+A_{w,r}(d))                                 \tag{4.2}
\]

maps `Z_{w,r}` onto its affine-return fixed part.  Therefore

\[
 \boxed{Z_{w,r}\ne\varnothing
 \Longrightarrow Z_{w,r}^{A_{w,r}}\ne\varnothing.}     \tag{4.3}

If an ordinary filtered selector for these actual fibres is continuous, its
composition with (4.2) is a continuous filtered affine selector.  Formula
(2.6) keeps it word-bearing.  This proves a pointwise coverage statement; it
does not assert the false unrestricted equality `q(U^+)=C^+` from coverage
alone and does not require a globally serialized involution on the physical
target.

Thus the return-fixed choice is derived from the same ordinary member.  The
additional finite authentication is structural: replay the returned whole
point on the registered update side and its literal reduction ancestry.  It
is not a second image-membership solve.

## 5. Exact source compiler and claim boundary

Given the known partial SLP `W_r` and ordinary correction SLP `T_r`, the
new constructor is the finite instruction tree

```text
AffineReturnPartner(W_r,T_r)
  = Prod(Inv(W_r), Return(T_r), Return(W_r))

AffineReturnAverage(W_r,T_r)
  = Prod(Inv(T_r), Inv(AffineReturnPartner(W_r,T_r))).
```

It uses no formal physical value and no post-hoc eleven-occurrence preimage.
V511/v514 normality authenticates the direct accumulated-kernel owner;
v504's one universal instruction is then specialized to the eleven
occurrences.  The actual finite replay must still bind the update side,
prefixes, return order, normalized pair, PB/hexagon/A.18 aggregation and
reduction naturality.

The corrected ledger is:

```text
V515 PURE-LINEAR REPEATED AVERAGE:                  REJECTED / SUPERSEDED
WHOLE-POINT AFFINE PARTNER delta_r + theta_r d_r:  PAPER-CLOSED BY (1.1)-(1.7)
LITERAL SAME-DIRECT-SOURCE PARTNER:                PAPER-CLOSED BY LEMMA 1.1
AFFINE FIXED CANCELLING AVERAGE:                   PAPER-CLOSED BY LEMMA 2.1
NO SECOND SYMMETRIC MEMBERSHIP SOLVE:              CONDITIONAL PAPER-CLOSED
UNSYMMETRIZED v504 => RETURN-FIXED v504:           CONDITIONAL PAPER-CLOSED
INITIAL FULL PATH-BEARING A0 MEMBER:               OPEN / AUDIT-RUN TRACK
ACTUAL PHYSICAL-JET-SATURATION:                    OPEN A4/P1 GATE
PREFERRED FORMATION-SUBLANE AFFINE CLOSURE:        SEPARATE IF REQUIRED
COMPATIBLE R07 LIFT / FAKE / IHARA:                NOT CLAIMED
verified=false
```

`R07_AFFINE_RETURN_WHOLE_POINT_NEWTON_SYMMETRIZER_V517_CANDIDATE`

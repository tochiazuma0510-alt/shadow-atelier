# R07 recursive affine-return source lift v519

Author: root Sol / 2026-09-04

Status: repair of the source-typing defect found by Task805 in v517.  The
affine partner is not admitted merely because its ambient word lies in a
group kernel.  Instead one base return discrepancy is supplied as a typed
direct-source record, and every later discrepancy is constructed recursively
from already typed records.  Promotion by one depth is an independently
checkable **source-grade zero** retyping, not a physical-image membership
claim.

This removes an infinite family of new source-membership choices.  The actual
base discrepancy certificate, the finite source-grade/reduction replay, the
initial A0 member and `PHYSICAL-JET-SATURATION` remain actual gates.  A
preferred formation owner is not claimed.  No compatible R07 lift, fake or
Ihara witness is declared.  `verified=false`.

## 1. Literal direct-source ABI

Let (F=F(x,y)) carry the registered return anti-involution
(mathfrak r), and let

\[
 C^0\supseteq C^1\supseteq C^2\supseteq\cdots,
 \qquad [C^a,C^b]\subseteq C^{a+b},                     \tag{1.1}
\]

be the return- and conjugation-stable correction filtration.  Its active
sections

\[
 D_r=C^r/C^{r+1}                                        \tag{1.2}
\]

are elementary abelian over (mathbf F_3).

At every registered finite quotient let (X^r) be the direct, word-bearing
source records of depth at least (r).  A record retains a literal SLP and
all registered relative, side, normalized, boundary, localization and
reduction tags.  Materialization is denoted

\[
 m:X^r\longrightarrow C^r.                              \tag{1.3}
\]

The following operations are part of the fixed source grammar, before a
residual is supplied.

1. `Return(T)`, with word (mathfrak r(m(T)));
2. `Act(P,T)`, for a recorded ambient actor word (P), with word
   (P,m(T)P^{-1});
3. ordered `Prod` and literal `Inv`;
4. `RetypeZero_r(T,zeta)`, where (T\in X^r) and the certificate
   (zeta) independently replays that the **source** class of (m(T)) in
   (D_r) is zero, together with all side tags.  It returns the same literal
   tree, now typed in (X^{r+1}).

The fourth operation assigns no new word and no physical value:

\[
 m(\operatorname {RetypeZero}_r(T,\zeta))=m(T).          \tag{1.4}
\]

It is allowed only after the ordinary source quotient (C^r/C^{r+1}) has
been replayed.  All four constructors must commute with registered
reduction.  Call this finite structural condition `SOURCE-GRADE-EXACT`.
It is strictly weaker than `PHYSICAL-JET-SATURATION`: it contains no
eleven-occurrence target and no assertion that a residual is in a physical
image.

## 2. One finite base discrepancy certificate

Let (w_0\in F) be the known initial whole-point word.  Return stability of
its coarse R07 point gives the semantic group statement

\[
 \Delta _0:=w_0^{-1}\mathfrak r(w_0)\in C^0.             \tag{2.1}
\]

V517 incorrectly treated (2.1) itself as a source record.  The repaired base
hypothesis is an actual certificate

\[
 \boxed{D_0\in X^0,
 \qquad m(D_0)=w_0^{-1}\mathfrak r(w_0).}                \tag{2.2}
\]

This is a finite source-only task.  In particular it does not require a word
search.  For a finite marked quotient (F\twoheadrightarrow H), fix a
Schreier transversal (s:H\to F).  Reading a kernel word (u) from left to
right and retaining its successive endpoints writes it, by telescoping, as
an ordered product of the finite Schreier words

\[
 s(h)a^\epsilon s(ha^\epsilon)^{-1},
 \qquad h\in H,quad a\in\{x,y\},quad\epsilon\in\{1,-1\}. \tag{2.3}
\]

When (u\in\ker(F\to H)), the final endpoint is one, so the product (2.3)
is literally (u).  Applying this deterministic rewrite to (Delta _0)
supplies a direct-kernel DAG; the normalized, side and reduction fields in
(2.2) are then separate finite replays.  Equation (2.3) does not put the
record in a preferred formation subkernel.

## 3. Recursive partner without a new kernel inverse

Assume at depth (r) that

\[
 D_r^{\Delta}\in X^r,
 \qquad m(D_r^{\Delta})=
 \Delta_r:=w_r^{-1}\mathfrak r(w_r),                    \tag{3.1}
\]

and that the ordinary v504 correction is already a typed record

\[
 T_r\in X^r,qquad c_r=m(T_r).                           \tag{3.2}
\]

For any typed record (T), define the source conjugate

\[
 \Theta_{W_r}(T)
 :=\operatorname {Act}(W_r^{-1},\operatorname {Return}(T)). \tag{3.3}
\]

Its literal value is (w_r^{-1}\mathfrak r(m(T))w_r).
Now define, in the displayed noncommutative order,

\[
 \begin{aligned}
 P_r&:=\operatorname {Prod}
       (\Theta_{W_r}(T_r),D_r^{\Delta}),\\
 E_r&:=\operatorname {Prod}(\operatorname {Inv}(T_r),
                             \operatorname {Inv}(P_r)).
 \end{aligned}                                          \tag{3.4}
\]

### Lemma 3.1 (TYPED AFFINE PARTNER)

The records in (3.4) lie in the same direct source (X^r), and

\[
 \boxed{
 m(P_r)=A_{w_r}(c_r)
 =w_r^{-1}\mathfrak r(c_r)\mathfrak r(w_r),
 \qquad
 m(E_r)=c_r^{-1}A_{w_r}(c_r)^{-1}.}                     \tag{3.5}
\]

#### Proof

Using (3.1), the first materialization is

\[
 w_r^{-1}\mathfrak r(c_r)w_r\,
 w_r^{-1}\mathfrak r(w_r)
 =w_r^{-1}\mathfrak r(c_r)\mathfrak r(w_r).             \tag{3.6}
\]

The second identity follows from the ordered inverse records in (3.4).
Every factor is obtained from records already in (X^r) by the fixed return,
actor, product and inverse constructors.  Thus no inverse map from a group
kernel or physical target has been used.  QED.

On (D_r), write the affine return as

\[
 A_{w_r,r}(d)=\delta_r+\theta_r d.                       \tag{3.7}
\]

If the ordinary correction class (d_r) cancels the active defect, return
stability makes (A_{w_r,r}(d_r)) a second point of the same affine zero
fibre.  Since (1/2=2=-1) in (mathbf F_3), (3.5) has class

\[
 [m(E_r)]
 =-d_r-A_{w_r,r}(d_r)
 ={1\over2}\bigl(d_r+A_{w_r,r}(d_r)\bigr),              \tag{3.8}
\]

which is both cancelling and fixed by (A_{w_r,r}).

## 4. The next discrepancy is already a literal source tree

Put (e_r=m(E_r)) and (w_{r+1}=w_re_r).  Before any depth promotion define

\[
 \widetilde D_{r+1}:=
 \operatorname {Prod}igl(
   \operatorname {Inv}(E_r),
   \Theta_{W_r}(E_r),
   D_r^{\Delta}\bigr)\in X^r.                           \tag{4.1}
\]

### Lemma 4.1 (EXACT DISCREPANCY RECURRENCE)

\[
 \boxed{
 m(\widetilde D_{r+1})
 =w_{r+1}^{-1}\mathfrak r(w_{r+1})
 =e_r^{-1}A_{w_r}(e_r).}                                \tag{4.2}
\]

Moreover its source class in (D_r) is zero.

#### Proof

Materializing (4.1) and using (3.1) gives

\[
 e_r^{-1}w_r^{-1}\mathfrak r(e_r)w_r
 w_r^{-1}\mathfrak r(w_r)
 =e_r^{-1}w_r^{-1}\mathfrak r(e_r)\mathfrak r(w_r),     \tag{4.3}
\]

which is both expressions in (4.2).  By (3.8), the active class of (e_r)
is fixed by the affine map (A_{w_r,r}).  Hence the class of the last term
of (4.2) is

\[
 -[e_r]+A_{w_r,r}([e_r])=0.                             \tag{4.4}
\]

This is an equality in the correction source grade, not merely after the
physical eleven-occurrence map.  QED.

Let (zeta_r) be the independently replayed source-grade equality (4.4)
and the retained side tags.  `SOURCE-GRADE-EXACT` now defines

\[
 \boxed{
 D_{r+1}^{\Delta}:=
 \operatorname {RetypeZero}_r(\widetilde D_{r+1},\zeta_r)
 \in X^{r+1}.}                                          \tag{4.5}
\]

Equations (1.4) and (4.2) give the induction invariant (3.1) at (r+1).
The important point is that (4.5) does not ask for a new normal-relator
preimage of (Delta_{r+1}): its complete literal tree has already been
constructed in (4.1).  Only its zero leading **source** coordinate is
authenticated.

## 5. All-depth affine source theorem

### Theorem 5.1 (ONE BASE SOURCE LIFT SUFFICES)

Assume:

1. the base certificate (2.2);
2. `SOURCE-GRADE-EXACT` and reduction naturality for the fixed direct source;
3. at every depth, an ordinary typed v504 correction (T_r\in X^r);
4. return stability of the exact truncated solution fibre and its registered
   side conditions; and
5. v504's separate `PHYSICAL-JET-SATURATION`, compactness, Cauchy and
   continuity hypotheses.

Then (3.3)--(4.5) construct, without any later source-membership choice, a
compatible typed affine-return correction (E_r\in X^r) and the next typed
discrepancy (D_{r+1}^{\Delta}\in X^{r+1}) at every depth.  The Cauchy product

\[
 w_\infty=w_0e_0e_1e_2\cdots                            \tag{5.1}
\]

has zero physical residual and is return-fixed.

#### Proof

Start with (2.2).  Lemma 3.1 constructs the legal affine partner and average
from the ordinary correction and the already typed discrepancy.  Equation
(3.8) gives the same leading cancellation, so v504 puts the physical
residual one step deeper.  Lemma 4.1 and (4.5) construct and type the next
return discrepancy one step deeper.  Induction supplies all records.

Every constructor and `RetypeZero` certificate commutes with reduction, so
the same recursion gives compatible histories.  Since (e_r\in C^r), the
product is Cauchy.  At every fixed finite quotient, the v504 residual and
the discrepancy (4.2) eventually vanish.  Continuity, cofinality and
separatedness yield

\[
 \Phi(w_\infty)=0,
 \qquad \mathfrak r(w_\infty)=w_\infty.                 \tag{5.2}
\]

QED.

The theorem does not derive the ordinary corrections in item 3 or physical
saturation in item 5.  Its gain is exact: Task805's apparently new affine
source lift at every depth is reduced to one base record (2.2) and the
source-only grade-zero receipts (4.4).

## 6. Finite actual gate and claim boundary

For the actual R07 lane the added audit is finite and target-independent:

1. Schreier-rewrite the literal base word
   (w_0^{-1}\mathfrak r(w_0)), and replay its direct-kernel and side tags;
2. check return, arbitrary recorded conjugation, product and inverse on the
   direct word-bearing owner;
3. check that the source filtration admits the same-tree retyping (1.4) after
   a zero grade receipt, and that this commutes with reduction; and
4. test (3.5) and (4.2) on one noncommuting symbolic fixture, preserving the
   displayed order.

No eleven-occurrence residual is used in steps 1--4.  The latter remains the
separate v504/A4/P1 gate.

```text
V517 AFFINE ALGEBRA AND LITERAL ORDER:                 RETAINED
V517 KERNEL MEMBERSHIP => SOURCE RECORD:               WITHDRAWN
ONE BASE DELTA_0 DIRECT-SOURCE RECORD:                 FINITE ACTUAL GATE
ALL LATER DELTA_r LITERAL TREES:                       PAPER-CLOSED BY (4.1)
PROMOTION DELTA_r -> DEPTH r+1:                        SOURCE-GRADE-EXACT GATE
NEW SOURCE MEMBERSHIP SOLVE AT EVERY DEPTH:            NOT REQUIRED
ORDINARY A0 / PHYSICAL-JET SATURATION:                 STILL OPEN ACTUAL GATES
PREFERRED FORMATION OWNER:                             NOT CLAIMED
COMPATIBLE R07 LIFT / FAKE / IHARA:                    NOT CLAIMED
verified=false
```

`R07_RECURSIVE_AFFINE_RETURN_SOURCE_LIFT_V519_CANDIDATE`

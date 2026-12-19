# R07 return-closed normal-kernel symmetrizer v514

Author: root Sol / 2026-09-04

Status: paper corollary of v77, v400, v511 and v513. On a return-closed
accumulated window it constructs the return partner and the characteristic-
three symmetric correction inside the same direct relative source, with
literal word ancestry and compatible reduction. It closes the source-
legality part of v400's doubled instruction gate. It does not prove the
actual symmetric physical-image equality, filtered saturation, a compatible
lift, fake, or Ihara. `verified=false`.

## 1. Return stability of the accumulated kernel

Let \(\mathfrak r:F(x,y)\to F(x,y)\) denote the canonical return on literal
words. It may reverse an ordered product; the only properties needed here are
that it is involutive on the registered word syntax and preserves inverse.

At a return-closed accumulated finite window, write

\[
 \Psi_n:F(x,y)\twoheadrightarrow H_n,
 \qquad U_n=\ker\Psi_n.                                  \tag{1.1}
\]

Return closure means that the returned list of every registered arity-three,
arity-four, arity-five and marked evaluation is again a coordinate of the
same accumulated joint image. Equivalently, there is an involutive coordinate
transport \(\rho_n\) with

\[
 \Psi_n(\mathfrak r(w))=\rho_n(\Psi_n(w))                \tag{1.2}
\]

for every literal word \(w\), where \(\rho_n(1)=1\). V77 supplies a cofinal
return-closed refinement, so (1.2) does not discard an inverse-limit gate.

### Lemma 1.1 (RETURN-STABLE NORMAL KERNEL)

\[
 \boxed{\mathfrak r(U_n)=U_n.}                           \tag{1.3}
\]

#### Proof

If \(w\in U_n\), equations (1.1)--(1.2) give

\[
 \Psi_n(\mathfrak r(w))=\rho_n(1)=1.
\]

Thus \(\mathfrak r(U_n)\subseteq U_n\). Apply the same argument again and use
\(\mathfrak r^2=1\) for the reverse inclusion. \(\square\)

This is a statement about the complete accumulated kernel. It does not say
that a preferred formation sublane is return-stable unless that smaller lane
is separately registered.

## 2. A finite return-closed word roster

Let \(\mathcal R_n=(r_1,\ldots,r_s)\) be any complete literal relator roster
with

\[
 \langle\!\langle\mathcal R_n\rangle\!\rangle_F=U_n.    \tag{2.1}
\]

Adjoin the returned literals once:

\[
 \mathcal R_n^{\pm\mathfrak r}
 :=\mathcal R_n\cup\mathfrak r(\mathcal R_n).            \tag{2.2}
\]

By Lemma 1.1 every new relator lies in \(U_n\), while (2.1) is still
contained in the new normal closure. Hence

\[
 \boxed{
 \langle\!\langle\mathcal R_n^{\pm\mathfrak r}
 \rangle\!\rangle_F=U_n.}                               \tag{2.3}
\]

The v511 syntax on (2.2) is visibly closed under return: return a tree by
returning each actor and relator leaf, reversing each ordered product as
prescribed, and commuting with inverse. Therefore a reached tree \(T\) and
its returned tree \(\mathfrak rT\) are two explicit literal trees in the same
finite source owner. No inverse map from a physical vector is involved.

For the at-most-44 first-rung roster, (2.2) has at most 88 named leaves. This
is an upper bound, not a demand to recompute an invariant closure: coincident
returned leaves may be identified only after their literal evaluations are
checked.

## 3. Literal characteristic-three averaging

Consider an adjacent elementary-abelian relative layer

\[
 D_{n+1,n}=\Psi_{n+1}(U_n)=\ker(H_{n+1}\to H_n),         \tag{3.1}
\]

written additively over \(k=\mathbf F_3\). Return induces an involution
\(\theta_D\) on this layer. Let \(T\) be a word-bearing relative instruction
with value \(d\), so \(\mathfrak rT\) has value \(\theta_Dd\).

Define the symmetric instruction coefficient record

\[
 T_+:={1\over2}(T+\mathfrak rT)
     =2(T+\mathfrak rT).                                 \tag{3.2}
\]

Coefficient two is materialized as literal inverse. One fixed ordered word
representative of (3.2) is therefore

\[
 \operatorname{Mat}(T_+)
 :=m(T)^{-1}m(\mathfrak rT)^{-1}.                        \tag{3.3}
\]

Both factors lie in \(U_n\) by v511 and Lemma 1.1, so (3.3) lies in \(U_n\).
Its value in the abelian exponent-three layer is

\[
 -d-\theta_Dd=2(d+\theta_Dd)
 ={1\over2}(d+\theta_Dd).                               \tag{3.4}
\]

### Theorem 3.1 (WORD-BEARING RETURN SYMMETRIZER)

The instruction (3.2)--(3.3) is an explicit direct-relative source record,
and its layer value is return-fixed:

\[
 \boxed{
 \operatorname{ev}(T_+)\in D_{n+1,n}^{+}
 :=\ker(\theta_D-1).}                                   \tag{3.5}
\]

If \(T\) has normalized exponent zero, then so does (3.3). If \(T\) is the
literal actor-commutator of v513, normalized exponent zero is automatic for
both terms.

#### Proof

Source membership and (3.4) were proved above. Applying \(\theta_D\) to the
last expression in (3.4) merely exchanges its two summands, proving (3.5).
The normalized exponent map is additive and is preserved by the registered
return coordinate transport; hence it vanishes on (3.3) when it vanishes on
the two factors. For commutators use v513 Corollary 2.2. \(\square\)

The literal word (3.3) need not be fixed as a nonabelian free word. The
correction required by v400 is a fixed value in the current elementary layer,
and (3.5) proves exactly that statement without making a false word identity.

## 4. Compatibility under every refinement

On the return-closed cofinal tower, literal return commutes with reduction:

\[
 r_D\theta_{D,n+1}=\theta_{D,n}r_D.                     \tag{4.1}
\]

If \(T=(T_n)\) is one compatible instruction history, then its returned
history and its symmetric history are compatible:

\[
 r_D\operatorname{ev}_{n+1}(T_{+,n+1})
 =\operatorname{ev}_n(T_{+,n}).                         \tag{4.2}
\]

Indeed, apply (4.1) to (3.2). Thus the return symmetrizer is one formula on
the inverse system, not a family of unrelated finite choices. The roster
doubles once by (2.2); it does not grow with the depth of the instruction or
with the target residual.

## 5. Exact effect on v400 and v504

V400's class-specific direct certificate asks for a pair
\((T,\mathfrak rT)\), their relative legality, and

\[
 B\operatorname{ev}(T_+)=-\beta_+.                      \tag{5.1}
\]

For the complete formation-free domain (3.1), Sections 1--4 now supply the
pair, its literal ancestry, relative-kernel membership, normalized-exponent
gate and compatible reduction. Therefore the source-legality portion of the
v400 certificate is paper-closed. It does not require A4 to enumerate an
additional return closure.

Equation (5.1) remains substantive. It evaluates both returned words through
the complete eleven-occurrence operator at the return midpoint. Neither
normality nor averaging proves that a particular defect lies in this
symmetric image. The current finite consumer must still:

1. bind the actual \(\chi_{07}\) defect to \(\beta_+\);
2. replay \(B\operatorname{ev}(T)\) and
   \(B\operatorname{ev}(\mathfrak rT)\) in all eleven slots;
3. check (5.1), PB/hexagon/boundary/localization gates and EOF; and
4. retain the same ancestry through the targeted higher-grade decisions.

For v504, (3.3) supplies a legal returned source constructor. It does not by
itself prove the depth-raising physical remainder identity or the full
`PHYSICAL-JET-SATURATION` ABI.

```text
RETURN-STABLE ACCUMULATED KERNEL:                   PAPER-CLOSED BY (1.3)
FINITE RETURN-CLOSED RELATOR OWNER:                 PAPER-CLOSED BY (2.3)
LITERAL F3 RETURN-SYMMETRIC RELATIVE CORRECTION:    PAPER-CLOSED BY (3.3)-(3.5)
ALL-REFINEMENT SOURCE COMPATIBILITY:                PAPER-CLOSED BY (4.2)
V400 SOURCE-LEGAL RETURN PAIR:                      PAPER-CLOSED (DIRECT ROUTE)
ACTUAL SYMMETRIC PHYSICAL IMAGE EQUALITY:           OPEN
PHYSICAL-JET SATURATION:                            OPEN
COMPATIBLE R07 LIFT / FAKE / IHARA:                NOT CLAIMED
verified=false
```

`R07_RETURN_CLOSED_NORMAL_KERNEL_SYMMETRIZER_V514`

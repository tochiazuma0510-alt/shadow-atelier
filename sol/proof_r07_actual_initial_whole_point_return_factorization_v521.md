# R07 actual initial whole-point return factorization v521

Author: root Sol / 2026-09-04

Status: candidate specialization of v519--v520 to the actual R07 carrier.
It fixes the previously abstract symbol `W0`: the initial whole point is the
frozen 760-letter R07 base followed by the eventual accepted full A0
correction, not the present grade-one correction root alone.  It also shows
that its return discrepancy is obtained by one closed literal factorization,
so a second source-word search after A0 is unnecessary.

The current Task625 root `C_1` is only the correction completed through
precision one.  No full A0 terminal, compatible lift, fake or Ihara witness
is asserted here.  `verified=false`.

## 1. The three distinct roots

Let

\[
 G:=\operatorname{Lit}(g_{760})\in F(x,y)
\tag{1.1}
\]

be the frozen 760-letter base word.  Its accepted shelf binding is the named
nonarithmetic row-36/R07 carrier; the literal-word digest used by the physical
owner is

```text
length                         760
canonical word SHA-256         518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d
```

The accepted Task625/Task601 correction prefix has roots

\[
 C_T=\operatorname{OrderedProduct}(3317\text{ terms}),\qquad
 C_{<1}=\operatorname{RegisteredPriorProduct}(2622\text{ terms}),
\]

and

\[
 C_1=\operatorname{Compose}(C_{<1},C_T).                \tag{1.2}
\]

Equation (1.2) is a correction SLP.  It is not the whole point and, because
the later positive grades are still undecided, it is not yet the full A0
correction.

Write `C_A0` for the exact ordered correction root which will be obtained
only if every remaining A0 grade returns MEMBER with accepted literal
ancestry.  It extends (1.2) in the registered right-update order.  The actual
base point for the v504/v519 Newton recursion is then

\[
 \boxed{W_0:=\operatorname{Compose}(G,C_{A0}),\qquad
        w_0=\operatorname{red}(g_{760}c_{A0}).}          \tag{1.3}
\]

This is the same `g760, correction_word, corrected_word` convention of v416:
the correction is multiplied on the right.  Substituting `C_1` for `C_A0`
in (1.3) gives a legitimate precision-one partial point, but not the initial
full solution required by v504.

## 2. One fixed base-return leaf

Let \(\mathfrak r\) be the registered return anti-involution.  Define

\[
 \Delta_G
 :=\operatorname{Prod}(\operatorname{Inv}(G),
                         \operatorname{Return}(G)),
 \qquad
 \operatorname{word}(\Delta_G)=g_{760}^{-1}\mathfrak r(g_{760}).
                                                               \tag{2.1}
\]

The roof value of `g760` is R07.  V77 Proposition 1.2 and (1.10)--(1.12)
make return preserve that R07 fibre.  Therefore, for the initial coarse
evaluation \(\Psi_0\),

\[
 \Psi_0(\Delta_G)=1,
 \qquad \Delta_G\in U_0:=\ker\Psi_0.                   \tag{2.2}
\]

Adjoin `DeltaG` and its returned literal to any complete relator roster
\(\mathcal R_0\) for \(U_0\):

\[
 \mathcal R_0^G
 =\mathcal R_0\cup\{\Delta_G,\mathfrak r(\Delta_G)\}.
                                                               \tag{2.3}
\]

Exactly as in v520 Lemma 3.1,

\[
 \boxed{\langle\!\langle\mathcal R_0^G\rangle\!\rangle_F=U_0.}
                                                               \tag{2.4}
\]

Thus `Rel(DeltaG)` is one fixed redundant source leaf which can be
authenticated before the full A0 correction is known.  It is not an
additional physical generator.

## 3. Closed factorization of the actual base discrepancy

For an arbitrary literal correction tree \(A\), put

\[
 \Theta_G(A)
 :=\operatorname{Act}(G^{-1},\operatorname{Return}(A)),
\tag{3.1}
\]

so its materialization is
\(g_{760}^{-1}\mathfrak r(a)g_{760}\).  Define

\[
 \boxed{
 \operatorname{BaseDelta}(A)
 :=\operatorname{Prod}\bigl(
     \operatorname{Inv}(A),\Theta_G(A),
     \operatorname{Rel}(\Delta_G)\bigr).}              \tag{3.2}
\]

### Lemma 3.1 (EXACT WHOLE-POINT FACTORIZATION)

For every \(A\), in the displayed noncommutative order,

\[
 \boxed{
 m(\operatorname{BaseDelta}(A))
 =(g_{760}a)^{-1}\mathfrak r(g_{760}a).}                \tag{3.3}
\]

#### Proof

Return is an anti-involution, so
\(\mathfrak r(g_{760}a)=\mathfrak r(a)\mathfrak r(g_{760})\).
Materializing (3.2) gives

\[
 a^{-1}g_{760}^{-1}\mathfrak r(a)g_{760}
 g_{760}^{-1}\mathfrak r(g_{760})
 =a^{-1}g_{760}^{-1}\mathfrak r(a)\mathfrak r(g_{760}),
\]

which is (3.3). \(\square\)

### Proposition 3.2 (NO POST-A0 SOURCE SEARCH)

Assume an accepted full A0 positive supplies a typed direct-source record
\(C_{A0}\in X^0\), with its exact ordered SLP and reduction/side tags.  On a
return-closed direct source, (3.2) gives a typed record

\[
 D_0^\Delta:=\operatorname{BaseDelta}(C_{A0})\in X^0
\tag{3.4}
\]

whose value is exactly

\[
 m(D_0^\Delta)=w_0^{-1}\mathfrak r(w_0).                \tag{3.5}
\]

#### Proof

The record `Inv(C_A0)` is typed by inverse closure.  Return closure types
`Return(C_A0)`, and normality types its conjugate by the fixed ambient word
`G`.  The last factor is the fixed typed redundant leaf from (2.4).
Products preserve the direct source.  Lemma 3.1 gives (3.5). \(\square\)

The proposition is stronger than adjoining the as-yet-unknown whole defect
as a new leaf after A0: only the fixed `DeltaG` leaf is added, while the
variable part is built functorially from the already accepted A0 tree.

## 4. Reduction and source-grade compatibility

Every constructor in (3.2) is one of the v519/v520 literal constructors.
For a registered reduction \(r\), provided `G` and `DeltaG` carry their
fixed reductions,

\[
 r\,\operatorname{BaseDelta}(A)
 =\operatorname{BaseDelta}(rA).                        \tag{4.1}
\]

At later Newton depths, v520's exactified `RetypeZero` acts on the already
constructed discrepancy tree and leaves it unchanged.  Consequently the
base construction (3.4) and the later recurrence

\[
 E_r^{-1}\Theta_{W_r}(E_r)D_r^\Delta                  \tag{4.2}
\]

form one reduction-natural literal recursion.  There is no separate
kernel-to-source inverse either at the base or at a later depth.

For the normalized exponent, if the full A0 receipt gives
\(\nu(C_{A0})=0\) and return preserves the registered normalized pair, then
all three factors of (3.2) have total normalized exponent zero.  Other
side/boundary/localization tags are not inferred from (2.2); they remain the
finite structural replays required by v520.

## 5. Exact implementation handoff and boundary

An eventual base receipt needs only:

1. authenticate the exact `g760` word and replay its R07 roof value;
2. construct and authenticate `Return(G)` and `DeltaG` from (2.1), including
   the coarse-kernel and returned-leaf receipts;
3. consume the accepted final A0 correction root `C_A0`, not merely the
   current `C_1` prefix;
4. emit the three-child tree (3.2), preserving the right-update convention;
5. independently replay (3.3), normalized/side tags, and reduction (4.1).

This is linear in the two input DAGs and adds no orbit enumeration, physical
column, membership search, or Schreier transversal.

```text
ABSTRACT W0 IN V520:                              SPECIALIZED BY (1.3)
CURRENT TASK625 C1:                               ACCEPTED GRADE-ONE CORRECTION PREFIX
CURRENT C1 AS FULL INITIAL WHOLE POINT:           FORBIDDEN
FIXED G760 RETURN-DEFECT WORD:                    EXPLICIT BY (2.1)
FULL-A0 ROOT -> BASE RETURN DISCREPANCY:           CLOSED FORM BY (3.2)
SECOND POST-A0 SOURCE MEMBERSHIP SEARCH:          NOT REQUIRED
ACTUAL FULL A0 ROOT:                              OPEN
SOURCE-GRADE/REDUCTION/SIDE SERIALIZATION:        FINITE REPLAY OPEN
PHYSICAL-JET-SATURATION:                          OPEN A4/P1 GATE
COMPATIBLE R07 LIFT / FAKE / IHARA:              NOT YET
verified=false
```

`R07_ACTUAL_INITIAL_WHOLE_POINT_RETURN_FACTORIZATION_V521_CANDIDATE`

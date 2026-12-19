# Full-pair restriction action canary and quarantine v84

Author: Sol / 2026-08-26

Status: the cohomological action lemma is a paper proof.  The independent
finite replay is partial and its typed verdict is `UNKNOWN`.  This note
quarantines, but does not refute, the candidate signed transgression ranks
and zero-restriction claim of the v81 addendum.  `verified=false`.  No
actual A.18 class or Ihara witness is declared.

## 1. The quotient action is not optional bookkeeping

Let \(H\lhd P\), let \(V\) be a left \(P\)-module, and use inhomogeneous
one-cocycles

\[
 z(h_1h_2)=z(h_1)+h_1z(h_2).
\tag{1.1}
\]

For \(p\in P\), define

\[
 (T_pz)(h)=p\,z(p^{-1}hp).
\tag{1.2}
\]

### Lemma 1.1 (THE CORRECT LHS QUOTIENT ACTION)

Formula (1.2) preserves cocycles and coboundaries, satisfies

\[
 T_pT_q=T_{pq},
\tag{1.3}
\]

and the induced action on \(H^1(H,V)\) factors through \(P/H\).
More precisely, for \(h_0\in H\),

\[
 T_{h_0}z-z=\delta(z(h_0)),
\qquad (\delta v)(h)=hv-v.
\tag{1.4}
\]

#### Proof

Using normality of \(H\) and (1.1),

\[
\begin{aligned}
(T_pz)(h_1h_2)
 &=p z(p^{-1}h_1h_2p)\\
 &=p z(p^{-1}h_1p)
   +h_1p z(p^{-1}h_2p),
\end{aligned}
\]

so \(T_pz\) is a cocycle.  Direct substitution proves (1.3), and the
same formula sends \(\delta v\) to \(\delta(pv)\).

For \(p=h_0\in H\), expand

\[
\begin{aligned}
h_0z(h_0^{-1}hh_0)
 &=h_0\{-h_0^{-1}z(h_0)
        +h_0^{-1}z(h)+h_0^{-1}h z(h_0)\}\\
 &=z(h)+h z(h_0)-z(h_0).
\end{aligned}
\]

This is (1.4), so inner representatives from \(H\) act trivially on
cohomology. \(\square\)

### Corollary 1.2 (ORDER-THREE CANARY)

If \(P/H\cong C_3\) and \(rH\) generates it, the matrix \(U\) induced by
\(T_r\) on any basis of \(H^1(H,V)\) must satisfy

\[
 \boxed{U^3=I.}
\tag{1.5}
\]

Indeed \(r^3\in H\), hence \(T_r^3=T_{r^3}\) is the identity on
cohomology by Lemma 1.1.  Failure of (1.5) invalidates every downstream
normalized-bar \(Q\)-cohomology, transgression-sign, and LHS-filtration
calculation built from that matrix.

## 2. Independent replay result

The independent report

`sol/luna_reply_162_field_outer_full_pair_return_crosscheck_v1.md`

rebuilt the frozen groups and the 49-dimensional field-outer module without
reading the addendum's matrices.  It reproduced, for both candidate
subgroups,

\[
 |H|=81,
 \quad \dim B^1(H,V)=43,
 \quad \dim H^1(H,V)=15,
 \quad \dim H^1(D,V)=14,
\tag{2.1}
\]

and the raw restriction rank

\[
 \operatorname{rank}\bigl(H^1(H,V)\to H^1(D,V)\bigr)=3.
\tag{2.2}
\]

Its attempted quotient action, however, gave

\[
 \operatorname{rank}(U-I)=9,
 \qquad
 \operatorname{rank}(U^3-I)=9.
\tag{2.3}
\]

Equation (2.3) violates Corollary 1.2.  The checker therefore correctly
stopped before assigning a typed LHS verdict.

This does not show that the addendum's zero map is false.  It shows that
the independent replay has not yet reached the object on which that
statement is defined.  The likely fault domain is exactly the direction of
conjugation, the coefficient action, or quotient reduction in (1.2), and a
versioned v2 replay has been requested with (1.2)--(1.5) as hard gates.

## 3. Quarantine decision

Until an independent implementation passes (1.5), the following v81
addendum outputs are not admissible premises for the R07 lift theorem:

\[
 (r_L^+,r_L^-)=(0,1),
\tag{3.1}
\]

\[
 5\leq\dim K^2(P_0,H_0;V)^+\leq8,
 \qquad
 4\leq\dim K^2(P_0,H_0;V)^-\leq7,
\tag{3.2}
\]

and

\[
 \operatorname{im}\left[
 K^2(P_0,H_0;V)\longrightarrow K^2(R,D;V)
 \right]=0.
\tag{3.3}
\]

Their present grade is

```text
ORIGINAL ADDENDUM:                 FINITE CANDIDATE
INDEPENDENT REPLAY:                PARTIAL; TYPED VERDICT UNKNOWN
SAFE COMBINED STATUS:              QUARANTINED / UNKNOWN
```

The earlier independently cross-checked finite group structure, the two
explicit maps, and the raw dimensions in (2.1)--(2.2) remain usable at
their stated grades.  No signed LHS conclusion follows from them alone.

## 4. Effect on the actual-class route

The formal implication in
`sol/proof_r07_actual_class_full_pair_restriction_v83.md`, Theorem 3.1,
is unchanged: a **proved** zero restriction map would kill a cyclic class
which has been losslessly bound to it.  But (3.3) is not presently proved,
and the literal R07 normalized Brunnian obstruction has not yet been
compared with ordinary relative group cohomology in any case.

Therefore the current actual-class priority is the direct v72 object

\[
 o_{\rm Br}=[\beta+\mathscr P(c_0)]
 \in Z_3^{\rm rel}/\mathscr P(\ker E),
\tag{4.1}
\]

computed from the actual word at a matched diagram-chief edge.  This direct
finite obstruction and its correction formula do not depend on (3.1)--
(3.3).  The full-pair route may become an additional eliminator after both
the action canary and the chain-level A.18 comparison are supplied; it is
not currently the load-bearing route to a witness.

The fixed restart state is thus

```text
DIRECT NORMALIZED BRUNNIAN ACTUAL CLASS:      ACTIVE MAIN LINE
FULL-PAIR SIGNED LHS / CYCLIC RESTRICTION:    QUARANTINED UNKNOWN
FULL-PAIR-to-A18 CHAIN COMPARISON:             OPEN
IHARA WITNESS:                                NOT DECLARED
```


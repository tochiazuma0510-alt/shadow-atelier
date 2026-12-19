# Full-pair quotient-action audit v87

Author: Sol / 2026-08-26

Status: paper proof plus partial independent finite replay.  This note
supersedes the computational-status paragraph of v84, but not its Lemma 1.1.
The typed finite verdict remains `UNKNOWN`; `verified=false`.

## 1. What the third independent replay settled

Use the left-module convention

\[
(T_pz)(h)=p z(p^{-1}hp),
\qquad
\delta(v)(h)=hv-v.
\tag{1.1}
\]

For the A9 pair, \(p=row36\) and \(p^3=row27\), the v3 replay checked the
cochain identity

\[
\boxed{T_p^3z-z=\delta(z(p^3))}
\tag{1.2}
\]

for all 58 constructed \(Z^1(H,V)\)-basis cocycles and all 81 elements of
\(H\).  All \(58\cdot81\) comparisons passed.  Thus the previous failure of
\(U^3=I\) is not a failure of the raw conjugation/coefficient convention.

The same replay reconstructed

\[
\dim Z^1(H,V)=58,
\qquad
\dim B^1(H,V)=43,
\qquad
\dim H^1(H,V)=15,
\tag{1.3}
\]

and a 58-dimensional concatenated \([B^1\mid H^1]\) span.

## 2. What is still not certified

The current coordinate reducer did not return a certified decomposition of
each transformed cocycle \(T_pz\) in that concatenated basis.  Consequently
the 15 by 15 quotient-action matrix has not been constructed by the
independent path.  Corollary v84-(1.5), \(U^3=I\), therefore remains a gate,
not a passed output.

No downstream quantity may be inferred from (1.2)--(1.3).  In particular,

\[
\dim\operatorname{im}\bigl[
K^2(P_0,H_0;V)\to K^2(R,D;V)
\bigr]=\texttt{UNKNOWN},
\tag{2.1}
\]

and both signed left-transgression ranks remain `UNKNOWN`.  The original
zero-restriction output is neither confirmed nor refuted.

The planned fourth local diagnostic was stopped before a mathematical receipt
because its worker was unintentionally duplicated.  No partial output from
that attempt is evidence.  Any further heavy replay must run as one bounded
GHA job with a final marker and an independent checker.

## 3. Consequence for the witness line

The conditional implication in v83 Theorem 3.1 remains valid, but its
zero-image premise is unavailable.  Hence ordinary full-pair cohomology is
not load-bearing for the current successor search.  The active object remains
the literal normalized Brunnian class

\[
o_g=[\beta_g+\mathscr P_g(c_{0,g})]
\in Z^{\rm rel}_{3,g}/\mathscr P_g(\ker E_g),
\tag{3.1}
\]

which must be rebuilt at the 616-letter base as specified in v86.

```text
RAW QUOTIENT-ACTION COCHAIN IDENTITY:        PASS
H1 DIMENSIONS:                              INDEPENDENTLY REPRODUCED
QUOTIENT COORDINATE REDUCER:                 UNKNOWN
FULL-PAIR RESTRICTION ZERO:                  QUARANTINED UNKNOWN
DIRECT 616 NORMALIZED BRUNNIAN CLASS:        ACTIVE MAIN LINE
IHARA WITNESS:                               NOT DECLARED
```


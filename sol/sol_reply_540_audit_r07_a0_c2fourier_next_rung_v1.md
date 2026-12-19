# Task 540 independent audit — the post-PSL504 \(C_2^2\)-Fourier rung

verified=false (no Lean proof is supplied).

## Executive ruling

The order-2016 Fourier reduction is mathematically sound, conditional on the
pinned finite data and on an audited Task538 trivial-sector MEMBER payload.
In particular, the uncomputed map \(\tau_{Q_1}\) is not needed if the
computation starts from the 44 **literal legal** compact relators: normal
generation proves that their correlated source-action closure is exactly the
legal correction image.

Two repairs are required before v438 is an implementation theorem.

1. The bound 6,180 is correct for three separately initialized character
   closures, but is not the sharp joint bound. Three separate closures start
   with \(3\cdot44=132\) rows and give at most 6,180 attempts. A single joint
   nontrivial projector starts with 44 rows and gives at most **6,092**
   attempts. Source actors never move one source character into another;
   only the occurrence maps relabel the target characters, and therefore the
   three nontrivial sectors must still be solved jointly after aggregation.
2. In Section 4, the augmentation ideal \(J\subset k[G9']\) is not literally
   the whole kernel in \(k[Q_0]\). The kernel is the extended two-sided ideal
   \(\mathcal I=k[Q_0]J=Jk[Q_0]\). Moreover, the degree-\(d\) correction domain
   must include all legal lower-degree null directions whose **output** starts
   in degree \(d\); replacing it by only \(\mathcal I^d\) times a chosen source
   basis can lose valid lifts. With the corrected domain, the 24-step claim
   is sound.

No order-2016 computation is reported here. In particular, this audit does
not promote A0 MEMBER/NONMEMBER, COMMON, compatible lift, fake, Ihara, or
Lean verification.

## F1. \(G9'\), the parity quotient, and characteristicity

Write

\[
 D_9^3=(C_9^3)\rtimes C_2^3,
 \qquad R=C_9^3,
\]

and let \(\epsilon:D_9^3\to C_2^3\) be reflection parity. For the frozen
marked generators,

\[
 \epsilon(X)=(0,1,1),\qquad \epsilon(Y)=(1,0,1).
\]

These two vectors are independent, so the parity image of
\(G9=\langle X,Y\rangle\) has order four. Hence

\[
 |\ker(\epsilon|_{G9})|=2916/4=729.                 \tag{F1.1}
\]

The parity target is abelian, so \(G9'\leq\ker(\epsilon|_{G9})\). The pinned
derived-series sizes give \(|G9'|=729\), and therefore equality holds. On the
other hand, \(\ker(\epsilon|_{G9})=G9\cap R\), while \(|R|=9^3=729\). Thus

\[
 G9'=\ker(\epsilon|_{G9})=R\cong C_9^3,\qquad
 G9/G9'\cong C_2^2.                                  \tag{F1.2}
\]

This is a proof from the stated inputs; the abstract facts “abelian of order
729” alone would not prove \(C_9^3\). The marked embedding and the parity
kernel order are load-bearing.

For characteristicity, \(G9\) is solvable and \(P=PSL(2,8)\) is nonabelian
simple, so in \(Q_0=P\times G9\),

\[
 \operatorname{Rad}(Q_0)=1\times G9.
\]

The radical is characteristic. Its derived subgroup is characteristic in
the radical, and characteristicity is transitive. Consequently

\[
 1\times G9'=(1\times G9)'\operatorname{char}Q_0.       \tag{F1.3}
\]

Every registered occurrence map which is an automorphism of \(Q_0\) therefore
preserves it. No choice of the degree-27 orbit or of a complement is involved.

## F2. Fourier splitting with the actual six-tag correction map

Put \(N=G9'\), \(A=G9/N\), \(Q_1=Q_0/(1\times N)=P\times A\), and
\(k=\mathbf F_3\). For \(\lambda\in\widehat A\), set

\[
 e_\lambda=\frac1{4}\sum_{a\in A}\lambda(a)^{-1}a
           =\sum_{a\in A}\lambda(a)a.
\]

The second equality is valid because \(4=1\) in \(k\) and every character is
\(\{\pm1\}\)-valued. Since \(A\) is central in \(Q_1\), these are central
orthogonal idempotents and

\[
 k[Q_1]=\bigoplus_{\lambda\in\widehat A}k[P]e_\lambda. \tag{F2.1}
\]

Let \(\alpha_o\) be one of the five occurrence automorphisms. Directly from
the definition of the idempotent,

\[
 \alpha_o(e_\lambda)
 =e_{\lambda\circ(\alpha_o^A)^{-1}}.                  \tag{F2.2}
\]

The inverse in (F2.2) is essential. For the left-prefix Fox convention of
Fable v2, the occurrence map is \(\alpha_o\)-semilinear. Right multiplication
by a Fox-Jacobian entry, left multiplication by the fixed occurrence prefix,
and the PB3 regular-coordinate normal map all preserve the two-sided ideal
selected by the central target idempotent. Thus, slot by slot,

\[
 \widetilde A_o(e_\lambda z)\ \text{has target character}\ 
 \lambda_o=\lambda\circ(\alpha_o^A)^{-1}.              \tag{F2.3}
\]

This remains true for the **correlated** action. If the common source
conjugator has image \((p,a)\in P\times A\), the \(o\)-slot sees its own
prefix-conjugated \(P\)-translation, but its \(A\)-scalar is

\[
 \lambda_o(\alpha_o^A(a))=\lambda(a),                 \tag{F2.4}
\]

the same scalar in all six tags. Hence the six tags may not be given six
independent \(A\)-choices.

Every \(\alpha_o^A\) fixes the trivial character and permutes the three
nontrivial characters. Therefore the occurrence-separated map, followed by
the fixed signed aggregation, has the two-block form

\[
 e_{\mathbf1}(\text{source})\longrightarrow
 e_{\mathbf1}(\text{target}),\qquad
 (1-e_{\mathbf1})(\text{source})\longrightarrow
 (1-e_{\mathbf1})(\text{target}).                     \tag{F2.5}
\]

More explicitly, label a character by \((u,v)\in\mathbf F_2^2\), with
\(\lambda_{u,v}(aX+bY)=(-1)^{ua+vb}\). In the occurrence order
\((f_{xy},f_{xz},f_{yz},f_{ux},f_{uy})\), (F2.2) transports the label as

\[
 (u,v),\quad (u,u+v),\quad (u+v,u),\quad
 (v,u+v),\quad (u+v,v),                               \tag{F2.6}
\]

respectively. These are obtained by inverting the five displayed
substitution matrices, not by guessing a target label.

It does **not** in general have three independent nontrivial blocks after
physical aggregation: different occurrences permute the three target labels
differently. The nontrivial part is one joint system.

The extra coordinates cause no exception. PB3 central augmentation is zero
on a nontrivial idempotent because
\(\sum_{a\in A}\lambda(a)=0\). Normalized exponent is conjugation-invariant,
so for a compact correction class \(m\),

\[
 \nu(e_\lambda m)=\Big(\sum_{a\in A}\lambda(a)\Big)\nu(m)=0
\]

for nontrivial \(\lambda\), whereas \(e_{\mathbf1}\) retains \(\nu(m)\).
Thus (F2.5) holds for the actual augmented compact-seed image, not merely for
the bare Fox module.

Finally, the quotient map \(k[P\times A]\to k[P]\) restricts to an isomorphism
\(k[P]e_{\mathbf1}\to k[P]\), because it sends \(e_{\mathbf1}\) to 1 and all
nontrivial idempotents to 0. It intertwines the seeds, occurrence maps,
prefixes, aggregation, target, and normalized exponent. Hence the trivial
sector really is the Task538 \(P\)-floor, conditional on successful audit of
that payload.

## F3. Why no new \(\tau_{Q_1}\) computation is logically needed

Let \(F=F(x,y)\), let \(\Omega=\ker(F\to\Delta)\), and let
\(\Omega_1=\ker(F\to Q_1)\). Then
\(\Gamma_1=\Omega_1/\Omega=\ker(\Delta\to Q_1)\). Write

\[
 Z_1=H_1(\Omega_1;k),\qquad
 \tau_1:Z_1\longrightarrow H_1(\Gamma_1;k).
\]

The homology five-term sequence gives

\[
 K_1:=\ker\tau_1
 =\operatorname{im}\bigl(H_1(\Omega;k)\to H_1(\Omega_1;k)\bigr). \tag{F3.1}
\]

Let \(r_1,\ldots,r_{44}\) be the pinned compact relators and
\(j_i=J_{Q_1}(r_i)\). Theorem 1.1/v397 says
\(\Omega=\langle\!\langle r_1,\ldots,r_{44}\rangle\!\rangle_F\).
For every \(w\in\Omega\), choose a normal-generation expression

\[
 w=\prod_\ell d_\ell r_{i_\ell}^{\epsilon_\ell}d_\ell^{-1}.
\]

Since every factor maps to 1 in \(Q_1\), Fox additivity in left-prefix
coordinates gives

\[
 J_{Q_1}(w)=\sum_\ell\epsilon_\ell\,q_1(d_\ell)j_{i_\ell}. \tag{F3.2}
\]

Conversely, each summand in (F3.2) is the Fox class of a literal conjugate in
\(\Omega\). Combining (F3.1) and (F3.2),

\[
 \boxed{K_1=\sum_{i=1}^{44}k[Q_1]\,j_i},\qquad
 e_\lambda K_1=\sum_{i=1}^{44}k[P]e_\lambda j_i.       \tag{F3.3}
\]

The four actors \(x^{\pm1},y^{\pm1}\) generate the \(Q_1\)-action. Closing
the 44 occurrence-separated seed rows under their correlated twisted action
therefore gives exactly \(\widetilde A(K_1)\), and aggregating afterwards gives
exactly the projected legal correction image. A kernel of
\(\widetilde A\) does not harm this equality of images.

Accordingly, the unknown dimension and action of \(H_1(\Gamma_1;k)\), and an
explicit matrix for \(\tau_1\), are unnecessary for this compact-generator
route. They would be required for a chord-basis/all-cycle formulation.

There is still a certificate gate, but it is not a new \(\tau_1\) gate: an
independent checker must bind and replay that all 44 literal words lie in
\(\Omega\) and normally generate it, and that the actor operations are the
same correlated literal conjugations. A bare list of 44 untyped rows, with
no endpoint/normal-generation authority, would not justify (F3.3).

## F4. Dimensions and attempt bounds

The cellular chain spaces in one \(A\)-character are

\[
 C_{1,\lambda}\cong k[P]^2,\qquad C_{0,\lambda}\cong k[P].
\]

The full marked Cayley graph is connected, so its \(H_0\) is the trivial
\(Q_1\)-module. All of \(H_0\) lies in the trivial \(A\)-character. Thus for
nontrivial \(\lambda\), the boundary \(C_{1,\lambda}\to C_{0,\lambda}\) is
surjective and

\[
 \dim Z_{1,\lambda}=2\cdot504-504=504.                \tag{F4.1}
\]

Consequently the following v438 bounds are correct:

\[
\begin{array}{rcl}
\text{six-tag occurrence ambient}&=&3\cdot6\cdot2\cdot504=18,144,\\
\text{two-block physical ambient}&=&3\cdot2\cdot2\cdot504=6,048,\\
\text{legal correction rank}&\leq&3\cdot504=1,512.
\end{array}                                             \tag{F4.2}
\]

There is no missing augmentation or normalized-exponent dimension in
(F4.2): both vanish in the nontrivial part.

There are two valid initialization conventions.

* Separate-character implementation: insert the at most 44 rows
  \(e_\lambda j_i\) for each of the three nontrivial \(\lambda\). If the total
  retained rank is \(r_{\rm nt}\le1512\), the usual four-actor bound is

  \[
    3\cdot44+4r_{\rm nt}\le132+6048=\boxed{6180}.
  \]
* Joint implementation: insert only the 44 rows
  \((1-e_{\mathbf1})j_i\). Full actor invariance supplies every group-algebra
  linear combination, hence supplies the individual \(e_\lambda\) projections
  as well. The sharper bound is

  \[
    44+4r_{\rm nt}\le44+6048=\boxed{6092}.
  \]

No actor maps an \(e_\lambda\) source row to an \(e_{\lambda'}\) source row
with \(\lambda'\ne\lambda\), because the source idempotents are central.
Character “mixing” occurs only when the five semilinear occurrence maps put
the six tags into differently relabelled **target** sectors and the tags are
then aggregated. This is why separate source closures are allowed but three
independent physical membership tests are not.

The counts above treat one already-formed Fourier-projected row as one
insertion attempt. A literal replay of such a row contains four conjugate
terms; that primitive-term cost should be reported separately and must not be
silently identified with the row-attempt count.

## F5. Theorem 3.1 and its NONMEMBER implication

Let \(M_0,M_{\rm nt}\) denote the trivial and joint nontrivial parts of the
legal compact correction space, and \(V_0,V_{\rm nt}\) the corresponding
parts of the physical target. Including normalized exponent in \(V_0\),
F2 proves

\[
 \Phi(M_0)\subseteq V_0,\qquad
 \Phi(M_{\rm nt})\subseteq V_{\rm nt},\qquad
 M=M_0\oplus M_{\rm nt},\quad V=V_0\oplus V_{\rm nt}.  \tag{F5.1}
\]

For \(T=T_0+T_{\rm nt}\), it follows immediately that

\[
 T\in\Phi(M)\iff
 \bigl(T_0\in\Phi(M_0)\ \text{and}\ T_{\rm nt}\in\Phi(M_{\rm nt})\bigr). \tag{F5.2}
\]

Therefore, once the trivial payload is independently audited as MEMBER,
joint nontrivial MEMBER is equivalent to full order-2016-floor MEMBER.
This is an iff only for that floor, not for A0.

If \(\ell_{\rm nt}\in V_{\rm nt}^*\) annihilates the **complete aggregated
joint** image \(\Phi(M_{\rm nt})\) and
\(\ell_{\rm nt}(T_{\rm nt})\ne0\), extend it by zero on \(V_0\). The extension
annihilates the entire order-2016 correction image and separates its target.
Composing with the A0-to-floor quotient, which already kills the registered
PB3/PB4 boundary subspace, gives an exact A0 NONMEMBER obstruction in the
registered universe. A functional annihilating only three separately
truncated bases, without an exhausted correlated closure and aggregation,
would not suffice.

On a MEMBER side, idempotent coefficients are literal-replayable. Choose
fixed source words mapping to the four elements \((1,a)\in P\times A\). Then
\(e_\lambda j_i\) is the \(\mathbf F_3\)-linear sum of the four corresponding
literal conjugates. A coefficient \(2=-1\) is implemented by an inverse (or
two copies). Products of such correction words add their Fox rows because
all factors map to the identity. Thus there is no compatibility obstruction
between the four sectors at the order-2016 linear floor. The chosen lifts,
sign representatives, and product order must nevertheless be pinned, because
they affect the residual in the next, \(3\)-primary, lift.

## F6. Correct augmentation ideal and the finite filtered lift

Let \(R_0=k[Q_0]\), \(R_1=k[Q_1]\), and \(N=G9'\cong C_9^3\). Define

\[
 J=\ker(k[N]\xrightarrow{\mathrm{aug}}k),\qquad
 \mathcal I=R_0J=JR_0.
\]

Normality of \(N\) makes \(J\) conjugation-stable, so \(\mathcal I\) is
two-sided, and the standard coset-basis argument gives

\[
 \mathcal I=\ker(R_0\to R_1),\qquad
 \mathcal I^d=R_0J^d=J^dR_0.                           \tag{F6.1}
\]

Choose generators \(t_1,t_2,t_3\) of \(N\), and put \(u_i=t_i-1\). Then

\[
 k[N]\cong k[u_1,u_2,u_3]/(u_1^9,u_2^9,u_3^9).
\]

The monomial \(u_1^8u_2^8u_3^8\) is nonzero and has degree 24, while every
degree-25 monomial vanishes. Hence

\[
 J^{24}\ne0,\quad J^{25}=0,\qquad
 \mathcal I^{24}\ne0,\quad\boxed{\mathcal I^{25}=0}.    \tag{F6.2}
\]

Thus the numerical nilpotence claim is correct after replacing the ambiguous
\(I\) by the extended kernel ideal \(\mathcal I\).

Here is the exact replacement for v438 (4.3). Let \(\mathcal M\) be the
\(\mathbf F_3\)-space of legal correction classes generated by literal compact
conjugates at \(Q_0\), let \(A:\mathcal M\to V_{\rm reg}\) be the coarse
regular-coordinate correction map, and retain \(\nu:\mathcal M\to k^2\).
Filter every regular target copy by
\(F^dV_{\rm reg}=\mathcal I^dV_{\rm reg}\). Define

\[
 D_d=\{\delta\in\mathcal M:\nu(\delta)=0,\ A(\delta)\in F^dV_{\rm reg}\}.
                                                               \tag{F6.3}
\]

Then \(A\) induces

\[
 B_d:D_d/D_{d+1}\longrightarrow
       F^dV_{\rm reg}/F^{d+1}V_{\rm reg}.               \tag{F6.4}
\]

If \(c_d\) kills the target modulo \(F^d\), let \(\beta_d\) be its residual
class in \(F^d/F^{d+1}\). The next exact condition is

\[
 -\beta_d\in\operatorname{im}B_d.                       \tag{F6.5}
\]

A solution updates \(c_d\) without changing any lower degree. Failure of
(F6.5) gives a genuine upstairs NONMEMBER dual. Any exact solution differs
from \(c_d\) by an element of \(D_d\), so this test neither loses nor adds
solutions. Iterating \(d=1,\ldots,24\) reaches equality in \(R_0\) by
(F6.2).

The important repair is that \(D_d\) is filtered by the **output condition**.
It contains lifts of kernels from all previous degrees. In general it need
not equal \(\mathcal I^d\mathcal M\), and fixing one order-2016 solution then
allowing only visibly degree-\(d\) source coefficients can yield a false
NONMEMBER.

An exact implementation must retain at least the following twisting data.

1. A fixed \(N\)-normal form and the monomial bases
   \(u_1^{a_1}u_2^{a_2}u_3^{a_3}\), \(0\le a_i\le8\). The grade dimensions
   are the coefficients of \((1+t+\cdots+t^8)^3\).
2. Either an audited complement \(A\to G9\), or a frozen transversal together
   with its \(N\)-valued multiplication cocycle. The associated graded sees
   the quotient action, but higher-degree residual propagation sees the
   cocycle.
3. The conjugation action of \(Q_1\) on \(N\). The \(P\)-factor acts
   trivially; the marked parity generators act on rotation exponents as
   \(\operatorname{diag}(1,-1,-1)\) and
   \(\operatorname{diag}(-1,1,-1)\), with the stated \(X,Y\) convention.
4. For every occurrence automorphism, both its quotient action and its exact
   restriction to \(N\), including any \(N\)-valued crossed term caused by a
   non-preserved transversal. On \(u\)-coordinates one must use the full
   truncated substitution
   \(u_i\mapsto\prod_j(1+u_j)^{m_{ji}}-1\), not only its degree-one matrix,
   when propagating later residuals.
5. The left-prefix Fox convention, all six signs and \(g_{760}\) prefixes,
   the inverse character transport (F2.2), and occurrence separation until
   after transport. Normalized exponent remains a degree-zero constraint.
6. The affine solution/nullspace ancestry at every earlier grade, so that
   \(D_d\), rather than only \(\mathcal I^d\mathcal M\), is represented.

## F7. Fastest exact next computation and minimum certificates

The fastest exact immediate next computation is the order-2016 joint
nontrivial Fourier closure. It reuses the 504-state \(P\) arithmetic and the
Task538 six-tag machinery, avoids both a 2,017-chord \(\tau_{Q_1}\) build and
enumeration of the 2,916-element fibre, and has the sharper joint bound 6,092.
Acceptance must remain conditional on Task539's audit of the trivial payload.

If this rung is MEMBER, the exact tower should be retained rather than jumping
immediately to an opaque full-\(Q_0\) solve:

\[
 2016\longrightarrow 54,432\longrightarrow1,469,664.
\]

Indeed \(N^3\cong C_3^3\) is characteristic, and both successive kernels
\(N/N^3\) and \(N^3\) are \(C_3^3\). Their augmentation ideals have
nilpotence index \(7\), so the same corrected relative construction uses at
most six positive grades at each of the two transitions. This gives an exact
early discriminator and matches Fable v2's middle rung. The direct 24-grade
\(C_9^3\) ladder is also exact; the staged route is the recommended first
implementation because each obstruction layer has elementary-abelian kernel.
No runtime claim beyond that structural comparison is promoted here.

For either the 2016 run or a later relative rung, the common input payload
must bind the marked group law, the 44 literal words and normal-generation
authority, the five occurrence maps, all six correlated tags/prefixes/signs,
the PB3 normal map, normalized exponents before reduction, the target, and
the exact left/right convention. For the 2016 Fourier run it must additionally
bind the \(A\)-basis, all four character idempotents, the inverse character
transport table, and literal source-word lifts of \((1,a)\).

Minimum terminal payloads are:

* **MEMBER:** an exhausted actor-closed occurrence basis; a target reduction
  in the **aggregated physical** image; source-side coefficients/provenance
  for every used basis row (not only physical image coefficients); and a DAG
  expanding every Fourier projector and actor path into literal compact-seed
  conjugates. Combined with the audited trivial DAG, a checker must replay
  one full order-2016 correction, its zero normalized exponent, and its exact
  target equality. This literal ancestry is required to form the next-rung
  residual.
* **NONMEMBER:** an explicit dual on the 6,048-coordinate joint nontrivial
  physical space which annihilates every final aggregated basis row and pairs
  nontrivially with the target, together with an actor-closure exhaustion
  receipt. An independent checker must rebuild the rows, reduce every actor
  image into the final basis, and replay both dual pairings. Extending this
  dual by zero on the trivial sector is then the A0 obstruction of F5.

At later filtered rungs a MEMBER payload must additionally retain a literal
correction and the full affine nullspace ancestry through every grade; a
NONMEMBER payload must give the first failed-grade dual and prove it
annihilates the full \(B_d(D_d)\), including inherited lower-grade kernels.

## Claim-status ledger

* **Previously cross-checked finite inputs (used, not recomputed here):** as
  recorded by the supplied audits, the frozen marked
  \(Q_0=P\times G9\) construction, its orders/derived sizes and \(D_9^3\)
  marking, and the materialized 44-word compact roster. The normal-generation
  equality itself is the v397 paper theorem conditional on those presentation
  pins.
* **Paper consequences conditional on those pins:** F1–F6, including
  \(G9'=C_9^3\), characteristic descent, the two-block Fourier split,
  (F3.3), all dimension bounds, Theorem 3.1's repaired formulation, and
  \(\mathcal I^{25}=0\).
* **Candidate machine facts awaiting the designated independent replay:**
  Task538's PSL504 MEMBER ancestry and ranks; the Q0/Q1 occurrence,
  \(\tau\), and \(A_g\) data from Fable v2 insofar as they are consumed as
  executable payload rather than as stated premises; and every future
  order-2016 row/rank/terminal result. Task538's producer/checker agreement is
  evidence, but Task539 is the requested acceptance audit.
* **Still open:** the order-2016 nontrivial membership test, both higher
  rungs, the full \(Q_0\) coarse floor, and all A0/COMMON/compatible-lift/fake/
  Ihara conclusions.

C2FOURIER_SOUND_AFTER_REPAIR

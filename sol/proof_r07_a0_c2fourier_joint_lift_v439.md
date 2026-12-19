# R07 A0: audited joint (C_2^2)-Fourier lift after the PSL504 floor (v439)

Author: Sol / 2026-09-03

Status: corrected paper theorem.  This supersedes the implementation wording
of v438 after independent Task540 verdict
`C2FOURIER_SOUND_AFTER_REPAIR`.  It turns the next order-2016 necessary floor
into one finite joint nontrivial-character closure with at most 6,092 row
attempts.  It does not decide that floor, full A0, COMMON, a compatible lift,
fake, or Ihara.  `verified=false`.

## 1. Characteristic quotient

The pinned finite group is

\[
 Q_0=P\times G9,qquad P\cong PSL(2,8),qquad |G9|=2916.
\]

In the frozen embedding (G9\le D_9^3=(C_9^3)\rtimes C_2^3), the marked
generators have reflection parities

\[
 \epsilon(X)=(0,1,1),\qquad \epsilon(Y)=(1,0,1).
\]

Their image has order four, so its kernel in (G9) has order (729).
Since the pinned derived series has orders (2916,729,1), and the parity
kernel is contained in the rotation subgroup (C_9^3),

\[
 N:=G9'=C_9^3,qquad A:=G9/N\cong C_2^2.                 \tag{1.1}
\]

The solvable radical (1\times G9) is characteristic in (Q_0); hence its
derived subgroup (1\times N) is characteristic too.  All five registered
occurrence automorphisms descend to

\[
 Q_1:=Q_0/(1\times N)=P\times A,qquad |Q_1|=2016.       \tag{1.2}
\]

On the marked (A)-basis ((\bar X,\bar Y)), their substitutions are

```text
(X,Y), (X,X+Y), (Y,X+Y), (X+Y,X), (X+Y,Y).
```

## 2. Semilinear Fourier split

Put (k=\mathbf F_3).  For each character
(lambda:A\to\{1,-1\}\subset k^\times), define

\[
 e_\lambda=\frac1{4}\sum_{a\in A}\lambda(a)^{-1}a
           =\sum_{a\in A}\lambda(a)a.                  \tag{2.1}
\]

The (e_\lambda) are central orthogonal idempotents of (k[Q_1]).  If
(\alpha_o) is an occurrence automorphism, then

\[
 \alpha_o(e_\lambda)
   =e_{\lambda\circ(\alpha_o^A)^{-1}}.                  \tag{2.2}
\]

Thus a source-(\lambda) row is transported in slot (o) to target
character (lambda_o=\lambda\circ(\alpha_o^A)^{-1}).  For a common source
actor ((p,a)\in P\times A), every slot has the same scalar because

\[
 \lambda_o(\alpha_o^A(a))=\lambda(a).                  \tag{2.3}
\]

The six occurrence translations remain correlated.  The fixed
(g_{760})-prefix in each slot must also retain its (A)-scalar in the
transported target character; it is not merely a (P)-translation.
Aggregation is performed only after these six transports.

The trivial source character maps only to the trivial target character.
The three nontrivial source characters map jointly to the three nontrivial
target characters.  They do not form three independent physical tests,
because distinct occurrences permute their target labels differently.
PB3 central augmentation and normalized exponent occur only in the trivial
part: for nontrivial (lambda),

\[
 \sum_{a\in A}\lambda(a)=0,qquad \nu(e_\lambda m)=0.    \tag{2.4}
\]

The trivial part is canonically the audited order-504 floor.

## 3. Why the 44 legal seeds replace a new (\tau_{Q_1})

Let (F=F(x,y)), let (Omega=\ker(F\to\Delta)), and put
(Omega_1=\ker(F\to Q_1)).  The legal relation subspace is

\[
 K_1=\operatorname{im}\bigl(H_1(\Omega;k)
              \longrightarrow H_1(\Omega_1;k)\bigr)
     =\ker\tau_{Q_1}.                                   \tag{3.1}
\]

The compact-presentation theorem v397 gives

\[
 \Omega=\langle\!\langle r_1,\ldots,r_{44}
          \rangle\!\rangle_F.
\]

For a normal-generation expression
(w=\prod_\ell d_\ell r_{i_\ell}^{\varepsilon_\ell}d_\ell^{-1}), Fox
additivity, since every factor is trivial in (Q_1), gives

\[
 J_{Q_1}(w)=\sum_\ell \varepsilon_\ell q_1(d_\ell)
                         J_{Q_1}(r_{i_\ell}).            \tag{3.2}
\]

Conversely every summand is the class of a literal legal conjugate.  Hence

\[
 \boxed{K_1=\sum_{i=1}^{44}k[Q_1]J_{Q_1}(r_i).}         \tag{3.3}
\]

Closing the 44 literal seed rows under the four correlated source actors
(x^{\pm1},y^{\pm1}) therefore gives the complete legal correction image.
No chord basis and no separately materialized (\tau_{Q_1}) is needed.  The
load-bearing executable gate is instead the pinned compact roster and its
normal-generation/endpoint authority.

## 4. Exact joint finite test

For a nontrivial source character, the cellular boundary
(k[P]^2\to k[P]) is onto: the Cayley (H_0) is the trivial character only.
Therefore

\[
 \dim_k\ker\partial_\lambda=2|P|-|P|=504.              \tag{4.1}
\]

The joint nontrivial system has the exact safe bounds

\[
 \begin{aligned}
 \text{occurrence ambient}&=3\cdot6\cdot2\cdot504=18,144,\\
 \text{physical ambient}&=3\cdot2\cdot2\cdot504=6,048,\\
 \text{retained correction rank }r_{\rm nt}&\le3\cdot504=1,512.
 \end{aligned}                                         \tag{4.2}
\]

Initialize with the 44 joint rows
((1-e_{\mathbf1})J_{Q_1}(r_i)), rather than 44 rows separately in each
character.  Full actor closure supplies the individual character projectors
because they are group-algebra combinations of the four (A)-translations.
An exhausted queue therefore needs at most

\[
 \boxed{44+4r_{\rm nt}\le44+4\cdot1512=6092}           \tag{4.3}
\]

row attempts.  A three-separate-initialization implementation is also exact
but has the weaker bound (132+6048=6180).

### Theorem 4.1 (audited order-2016 floor)

Assume the trivial character target is MEMBER in its complete audited image.
Then the full order-2016 floor is MEMBER if and only if the joint nontrivial
target lies in the aggregated image of the exhausted closure (4.2)--(4.3).

A joint NONMEMBER dual, extended by zero on the trivial physical sector,
separates the complete order-2016 image.  Composing with the registered A0
quotient gives full A0 NONMEMBER.  A MEMBER gives an explicit order-2016
correction only when both sector payloads are expanded to literal conjugates.

#### Proof

Equations (2.2)--(2.4) split both legal source and physical target into the
trivial and joint nontrivial blocks.  Equation (3.3) identifies the exhausted
compact-seed closure with the complete legal source image.  Membership is
therefore the conjunction of the two block memberships.  The dual statement
is the corresponding direct-sum separation.  For a positive literal replay,
choose pinned source words mapping to the **pure** elements
((1,a)\in P\times A); (2.1) is then a four-term sum of literal conjugates.
All factors are identities in (Q_1), so products add their Fox rows. (square)

## 5. Positive and negative certificates

The independent checker must bind the marked group law, 44 literal words and
normal-generation authority, five occurrence maps, six correlated tags,
all signs and (g_{760}) prefixes including their (A)-parts, PB3 normal
map, normalized exponents, target, character table, inverse transport (2.2),
and pure-(A) word lifts.

For MEMBER it must persist an exhausted occurrence basis, aggregated target
coefficients, complete source ancestry, and one literal order-2016 correction
with zero normalized exponent and exact target replay.  For NONMEMBER it must
persist a dual on all 6,048 joint physical coordinates, prove that it kills
every final aggregated basis row and pairs nontrivially with the target, and
independently replay queue exhaustion.

## 6. Correct higher lift

Let (R_0=k[Q_0]), (R_1=k[Q_1]), and
(J=\ker(k[N]\to k)).  The actual kernel ideal is

\[
 \mathcal I=R_0J=JR_0=\ker(R_0\to R_1),qquad
 \mathcal I^d=R_0J^d.                                  \tag{6.1}
\]

With (N=C_9^3) and (u_i=t_i-1),

\[
 k[N]=k[u_1,u_2,u_3]/(u_1^9,u_2^9,u_3^9),qquad
 \mathcal I^{25}=0.                                    \tag{6.2}
\]

Let (mathcal M) be the legal compact correction space and
(mathcal A:\mathcal M\to V_{\rm reg}) its coarse regular-coordinate map.
The correct degree-(d) domain is output-filtered:

\[
 D_d=\{\delta\in\mathcal M:\nu(\delta)=0,
                   \mathcal A(\delta)\in\mathcal I^dV_{\rm reg}\}. \tag{6.3}
\]

It is not generally only (mathcal I^d\mathcal M): all lower-degree kernel
directions must survive.  The next map is

\[
 B_d:D_d/D_{d+1}\longrightarrow
       \mathcal I^dV_{\rm reg}/\mathcal I^{d+1}V_{\rm reg}.        \tag{6.4}
\]

Successively solving the actual residual equations for (d=1,\ldots,24)
is exact.  The preferred staged route is

\[
 2016\longrightarrow54,432\longrightarrow1,469,664,     \tag{6.5}
\]

because both kernels are (C_3^3); their augmentation ideals have
nilpotence index seven, so each transition has at most six positive grades.
Every grade must retain the affine nullspace ancestry from all earlier
grades, the quotient action on the kernel, transversal cocycle, exact
occurrence restrictions and full truncated (u)-substitutions.

```text
PSL504 TRIVIAL FLOOR:             CROSS-CHECKED MEMBER; LITERAL PAYLOAD BUILT
ORDER-2016 JOINT NONTRIVIAL TEST: PAPER-CLOSED, <= 6092 ATTEMPTS
ORDER-2016 RESULT:                NOT YET COMPUTED
HIGHER EXACT ROUTE:               2016 -> 54432 -> 1469664, TWO SIX-GRADE LIFTS
FULL Q0 / A0 / COMMON / LIFT:     NOT DECIDED
FAKE / IHARA:                     NOT DECLARED
verified:                         false
```

`R07_A0_C2FOURIER_JOINT_LIFT_V439_PAPER`

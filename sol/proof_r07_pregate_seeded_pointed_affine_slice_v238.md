# R07 pre-gate-seeded pointed affine slice v238

Author: Sol / 2026-08-28

Status: paper specialization of v214, v216, v231.  A positive v216
exponent-nine pre-gate has a canonical literal roof-fibre lift.  After fixing
that lift, the simultaneous pointed/endpoint gate is equivalent to one
membership problem in the endpoint-zero slice of the v214 joint span.  A
positive sliced ancestry is already a finite roof-fibre word-pair polynomial,
so the first-edge v231 compiler uses the direct `beta=0` branch and no
Neumann-power expansion.  No actual A3 terminal, pointed multiplier, exact PB
endpoint, compatible lift, fake certificate, or Ihara witness is declared.
`verified=false`.

## 1. First-edge notation

Put (k=\mathbf F_3), and retain the first matched edge

\[
 F=F(x,y)\mathrel{\mathop{\twoheadrightarrow}^{\rho_1}}\Delta _1
 \mathrel{\mathop{\twoheadrightarrow}^{\pi}}\Delta _0,
 \qquad K=\ker\pi .
\tag{1.1}
\]

Write

\[
 A=k[\Delta _1],\qquad A_0=k[\Delta _0],\qquad
 I=\ker(A\to A_0).
\tag{1.2}
\]

Let (Z) be the first pointed Fox quotient containing the actual rows
(d_1,e_1).  Retain v214's eleven-coordinate endpoint space
\(\widehat E_1\), its printed block map (C), and the actual occurrence
vector (w).  Define

\[
 \Phi:I\longrightarrow E_1^{\rm blk},
 \qquad \Phi(\kappa)=C(\kappa\odot w).
\tag{1.3}
\]

The occurrence-dependent action is applied before (C), as in v214.  The
simultaneous first-edge problem is

\[
 \boxed{\kappa d_1=e_1,\qquad \Phi(\kappa)=\bar\epsilon _1,
        \qquad \kappa\in I.}
\tag{1.4}
\]

V214 Theorem 4.1 proves that (1.4) is one finite joint membership.  The point
of the present note is to use the already scheduled v216 positive before
performing that membership.

## 2. A v216 coefficient has a canonical literal lift

Use

\[
 h=[x,y]=x^{-1}y^{-1}xy,qquad z=h^3.
\tag{2.1}
\]

At the matching exponent-nine quotient, v213--v216 identify

\[
 D_1=\langle x,y\rangle\cong\mathcal H_2(9),\qquad
 z_0=q(z)=(0,0,3),\qquad
 R_0=\langle z_0\rangle.
\tag{2.2}
\]

The word (z) maps to (K), hence to the identity in \(\Delta _0\).  Every
element of (D_1) has the retained normal form

\[
 g=(a,b,r)=x^ay^bh^r,qquad 0\leq a,b,r<9.
\tag{2.3}
\]

Suppose the v216 pre-gate is positive and returns

\[
 \lambda=\sum_g\lambda_g g\in k[D_1],\qquad
 \kappa_D=\lambda(z_0-1),\qquad
 C(\kappa_D\odot w)=\bar\epsilon _1.
\tag{2.4}
\]

For the literal section

\[
 s(a,b,r)=x^ay^bh^r\in F,
\tag{2.5}
\]

define

\[
 \widetilde\kappa _0
   =\sum_g\lambda_g\bigl(s(g)z-s(g)\bigr)\in k[F],
 \qquad
 \kappa_0=\rho_{1,*}(\widetilde\kappa _0)\in A.
\tag{2.6}
\]

### Lemma 2.1 (CANONICAL WORD-BEARING PRE-GATE LIFT)

The coefficient \(\kappa_0\) belongs to (I), its image in (k[D_1]) is
\(\kappa_D\), and

\[
 \boxed{\Phi(\kappa_0)=\bar\epsilon _1.}
\tag{2.7}
\]

Moreover (2.6) is already a finite roof-fibre word-pair expression: every
pair (s(g)z,s(g)) has the same \(\Delta _0\)-value.

#### Proof

Since \(\rho_0(z)=1\),

\[
 \rho_0(s(g)z)=\rho_0(s(g)),
\tag{2.8}
\]

so every difference in (2.6) lies in the source relative ideal and its image
\(\kappa_0\) lies in (I).  Projection to (D_1) sends the same difference
to (g z_0-g), whence (2.4) gives the image \(\lambda(z_0-1)\).  V214
Theorem 2.1 says that the matching endpoint action factors through this
(D_1)-image.  Therefore (2.4) gives (2.7).  Equation (2.8) is exactly the
roof-fibre typing of each literal pair. \(\square\)

This lift does not assert the pointed equation.  It turns the projected A3
seed into a word-bearing base point of the affine space of all endpoint-
compatible coefficients.

## 3. The endpoint-zero slice

Put

\[
 H=\ker\Phi\leq I,
 \qquad
 H d_1=\{\theta d_1:\theta\in H\}\leq Z,
\tag{3.1}
\]

and define the pointed residual at the A3 base point by

\[
 r_0=e_1-\kappa_0d_1.
\tag{3.2}
\]

### Theorem 3.1 (PRE-GATE-SEEDED AFFINE-SLICE CRITERION)

Under Lemma 2.1,

\[
 \boxed{
 \exists\kappa\in I:
   \bigl(\kappa d_1=e_1,\ \Phi(\kappa)=\bar\epsilon _1\bigr)
 \quad\Longleftrightarrow\quad
 r_0\in H d_1.}
\tag{3.3}
\]

If (r_0=\theta d_1) with \(\theta\in H\), then

\[
 \boxed{\mu_1=\kappa_0+\theta}
\tag{3.4}
\]

solves both equations in (1.4).  Conversely, a functional
\(\varphi\in Z^*\) satisfying

\[
 \varphi(Hd_1)=0,qquad \varphi(r_0)=1
\tag{3.5}
\]

excludes every endpoint-compatible pointed coefficient for the fixed actual
rows.

#### Proof

Every coefficient with endpoint \(\bar\epsilon _1\) differs from
\(\kappa_0\) by an element of (H):

\[
 \Phi(\kappa)=\Phi(\kappa_0)
 \quad\Longleftrightarrow\quad
 \kappa=\kappa_0+\theta,quad\theta\in H.
\tag{3.6}
\]

For such a coefficient, the pointed equation is

\[
 e_1=(\kappa_0+\theta)d_1
 \quad\Longleftrightarrow\quad
 r_0=\theta d_1.
\tag{3.7}
\]

This proves (3.3)--(3.4).  Applying (3.5) to (3.7) gives a contradiction,
which proves the obstruction statement. \(\square\)

Thus A3 positive does not prove A5, but it changes A5 from an inhomogeneous
two-coordinate target to a homogeneous endpoint-kernel correction.

## 4. Computing the slice without enumerating the successor

Let (s_1,\ldots,s_t\) be the word-bearing basis of (K) returned by A4.
As in v188 and v214,

\[
 I=\sum_{i=1}^t A(s_i-1).
\tag{4.1}
\]

Define the joint map

\[
 \Psi:I\longrightarrow Z\oplus E_1^{\rm blk},
 \qquad
 \Psi(\theta)=(\theta d_1,\Phi(\theta)),
\tag{4.2}
\]

and its image

\[
 L=\operatorname{im}\Psi
   =A\left\langle
       \bigl((s_i-1)d_1,\Phi(s_i-1)\bigr):1\leq i\leq t
     \right\rangle.
\tag{4.3}
\]

Close the seeds in (4.3) under the exact actions of
\(x^{\pm1},y^{\pm1}\), retaining coefficient ancestry.  This is the same
finite invariant queue as v214; no \(\Delta _1\)-state roster is used.

### Lemma 4.1 (SLICE FROM THE ENDPOINT PROJECTION MATRIX)

Let

\[
 \ell_j=(z_j,\eta_j)=\Psi(\theta_j),qquad 1\leq j\leq m,
\tag{4.4}
\]

be any word-bearing (k)-basis of (L).  If

\[
 N=\left\{(a_1,\ldots,a_m)\in k^m:
             \sum_j a_j\eta_j=0\right\},
\tag{4.5}
\]

then

\[
 \boxed{
 H d_1=\operatorname{span}_k
 \left\{\sum_j a_jz_j:(a_j)_j\in N\right\}.}
\tag{4.6}
\]

For every retained null vector, the coefficient

\[
 \theta=\sum_j a_j\theta_j
\tag{4.7}
\]

is a word-bearing element of (H) and directly replays its pointed row.

#### Proof

By (4.2),

\[
 L\cap(Z\oplus0)
 =\{(\theta d_1,0):\theta\in H\}
 =(Hd_1)\oplus0.
\tag{4.8}
\]

Writing an arbitrary vector of (L) in the basis (4.4), its endpoint
coordinate vanishes exactly when its coefficient vector lies in (4.5).
Taking the pointed coordinate proves (4.6).  The same linear combination of
the retained ancestries gives (4.7), and (4.2) directly gives both the zero
endpoint and pointed replay. \(\square\)

The nullspace computation is ordinary finite (k)-linear algebra after the
joint queue has exhausted.  It neither chooses new group words nor explores
a radius.

## 5. The A6 polynomial is already compiled

Every A4 seed coefficient has literal form

\[
 g(s_i-1)=gs_i-g,qquad \rho_0(gs_i)=\rho_0(g).
\tag{5.1}
\]

Consequently every sliced ancestry \(\theta\) from (4.7) is already a finite
sum of roof-fibre word pairs.  Lemma 2.1 gives the same property for
\(\kappa_0\).  Hence the positive coefficient (3.4) has a literal expression

\[
 \widetilde\mu_1
 =\sum_q c_q(U_q-V_q),
 \qquad \rho_0(U_q)=\rho_0(V_q),
\tag{5.2}
\]

obtained by concatenating the two retained ancestries and collecting
coefficients modulo three.

### Corollary 5.1 (DIRECT BETA-ZERO PAIR COMPILER)

On a positive A3+A5 slice certificate, v231 specializes to

\[
 \alpha=\mu_1,\qquad\beta=0,
 \qquad
 M=\widetilde\mu_1.
\tag{5.3}
\]

Thus no ordered powers of \(\beta\), no (2t)-step Neumann expansion, and no
second word search are required at A6.  The remaining A6 work is to collect
the finite literal pairs, replay their equal roof values with the task198
evaluator, and seal the resulting (M).  A7 must still evaluate that same
literal (M) in exact PB3/PB4; projected endpoint zero alone is not exact
endpoint zero.

#### Proof

Equations (2.6), (4.7), and (5.1) give (5.2) directly.  The simultaneous v214
solution already has (e_1=\mu_1d_1), so the v184/v231 presentation uses
\(\beta=0\).  Substitution in v231 equation (4.1) gives (5.3). \(\square\)

## 6. Production certificate and dependencies

The shortest certificate path after the current gates is:

1. authenticate the A3 positive \(\lambda,\kappa_D\) and build every literal
   pair in (2.6);
2. evaluate those pairs through task198/task193, proving
   \(\kappa_0\in I\), (2.7), and the pointed row \(\kappa_0d_1\);
3. authenticate the A4 word-bearing basis (s_i);
4. construct and exhaust the joint basis (4.3), with complete boundary
   coefficients and literal ancestry;
5. independently compute the endpoint-projection nullspace (4.5), replay all
   slice generators, and compare the resulting (Hd_1) span both ways;
6. decide (r_0\in Hd_1), returning either a complete \(\theta\)-ancestry or
   a separating dual (3.5);
7. on positive, replay \(\mu_1d_1=e_1\),
   \(\Phi(\mu_1)=\bar\epsilon_1\), and the roof-zero coefficient; and
8. emit (5.2) directly for A6.

The first three inputs remain actual dependencies:

```text
A3 positive exact ABI/member certificate,
A4 independently accepted word-bearing K,
actual task193 d1,e1 and task226 endpoint rows.
```

If A3 is negative, the fixed correction stops before A5.  If A3 is bypassed,
v214's unsliced joint criterion remains correct; v238 is an optimization and
certificate strengthening of the scheduled positive branch, not an added
hypothesis on the theorem.

## 7. Fixed frontier

```text
A3 KAPPA_D -> LITERAL ROOF-FIBRE KAPPA_0:       PAPER PROOF
SIMULTANEOUS GATE -> ENDPOINT-ZERO SLICE:       PAPER PROOF
SLICE Hd1 FROM JOINT ENDPOINT NULLSPACE:        PAPER PROOF
POSITIVE A3+A5 MU1 ALREADY HAS PAIR FORM:       PAPER PROOF
A6 NEUMANN-POWER EXPANSION ON THIS BRANCH:      REMOVED
ACTUAL A3 POSITIVE / KAPPA_0:                   NOT COMPUTED
ACTUAL A4 K / TASK193 d1,e1:                    NOT COMPUTED
ACTUAL SLICE MEMBERSHIP / MU1 / M:              NOT COMPUTED
THREE EXACT PB ENDPOINTS:                       NOT COMPUTED
COMPATIBLE LIFT / FAKE / IHARA:                 NOT CONSTRUCTED
```

`R07_PREGATE_SEEDED_POINTED_AFFINE_SLICE_V238_PAPER_GRADE`

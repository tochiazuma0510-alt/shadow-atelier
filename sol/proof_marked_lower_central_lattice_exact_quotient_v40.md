# Exact marked lower-central lattice quotient v40

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Let

$$
q:F\twoheadrightarrow Q
\tag{0.1}
$$

be an epimorphism from a free group to a finite marked quotient, and put
$N=\ker q$.  For every $r\geq1$, define

$$
\Lambda_r=\gamma_rF/\gamma_{r+1}F,
\qquad
M_r(q)=
\operatorname{im}\left(
N\cap\gamma_rF\longrightarrow\Lambda_r\right).
\tag{0.2}
$$

Then there is a canonical integral isomorphism

$$
\boxed{
\Lambda_r/M_r(q)
\cong
\gamma_rQ/\gamma_{r+1}Q.}
\tag{0.3}
$$

In particular, once the lower-central series of the finite marked quotient
stabilizes, the marked correction lattice is the complete free Lie lattice,
integrally and at every prime.  This sharpens the odd-adic fullness theorem
v32 whenever the relevant finite lower-central factor is trivial.

## 1. Exact sequence in one degree

Surjectivity of $q$ gives

$$
q(\gamma_rF)=\gamma_rQ
\qquad(r\geq1).
\tag{1.1}
$$

Hence $q$ induces an epimorphism

$$
q_r:\Lambda_r\twoheadrightarrow
\gamma_rQ/\gamma_{r+1}Q.
\tag{1.2}
$$

### Theorem 1.1 (MARKED-LCS-QUOTIENT)

The kernel of (1.2) is exactly $M_r(q)$.  Therefore

$$
0\longrightarrow M_r(q)
\longrightarrow\Lambda_r
\stackrel{q_r}{\longrightarrow}
\gamma_rQ/\gamma_{r+1}Q
\longrightarrow0
\tag{1.3}
$$

is exact.

#### Proof

Every element of $N\cap\gamma_rF$ maps trivially under $q_r$, so
$M_r(q)\leq\ker q_r$.

Conversely, let $a\in\gamma_rF$ represent a class in $\ker q_r$.  Then

$$
q(a)\in\gamma_{r+1}Q=q(\gamma_{r+1}F).
\tag{1.4}
$$

Choose $b\in\gamma_{r+1}F$ with $q(b)=q(a)$.  The element

$$
ab^{-1}\in N\cap\gamma_rF
\tag{1.5}
$$

has the same class as $a$ in $\Lambda_r$.  Thus every kernel class lies
in $M_r(q)$, proving exactness.  The first isomorphism theorem gives
(0.3). $\square$

No nilpotence, torsion-freeness, or prime-local assumption on $Q$ is used.

## 2. Stabilization criterion

### Corollary 2.1 (LCS-STABLE-FULL)

If

$$
\gamma_rQ=\gamma_{r+1}Q,
\tag{2.1}
$$

then

$$
\boxed{M_r(q)=\Lambda_r.}
\tag{2.2}
$$

If the lower-central series has stabilized at $\gamma_cQ$, then (2.2)
holds for every $r\geq c$.

This conclusion is integral.  In particular it simultaneously removes
the possible $2$-primary discrepancy left open in v32 and all odd-primary
marked-lattice discrepancies.

### Corollary 2.2 (prime-local form)

For every prime $p$,

$$
(\Lambda_r/M_r(q))\otimes\mathbf Z_p
\cong
(\gamma_rQ/\gamma_{r+1}Q)\otimes\mathbf Z_p.
\tag{2.3}
$$

Thus a prime divides the marked-lattice index in degree $r$ precisely when
it divides the order of the finite lower-central factor on the right.
The no-$C_p$-quotient argument of v14 is recovered as a sufficient way to
make the right side $p$-trivial, but (0.3) gives the exact answer.

## 3. Direct products and the R07 quotient

For finite groups $Q_1,Q_2$,

$$
\gamma_r(Q_1\times Q_2)
=
\gamma_rQ_1\times\gamma_rQ_2.
\tag{3.1}
$$

If $P$ is perfect, then $\gamma_rP=P$ for every $r\geq1$, so its
successive lower-central factors are trivial.  If $C$ is abelian, then
$\gamma_rC=1$ for every $r\geq2$.

For the exact R07 marked quotient

$$
Q=(G_{36}\times PSL(2,8))\times C_3,
\tag{3.2}
$$

it follows that, for $r\geq2$,

$$
\gamma_rQ/\gamma_{r+1}Q
\cong
\gamma_rG_{36}/\gamma_{r+1}G_{36}.
\tag{3.3}
$$

V44 computes this lower-central series directly in
$(C_{36}\rtimes C_2)^3$ and proves

$$
\gamma_3G_{36}=\gamma_4G_{36}=C_9^3.
\tag{3.4}
$$

Consequently

$$
\boxed{M_r(q)=\Lambda_r\qquad(r\geq3)}
\tag{3.5}
$$

integrally.  This is now a paper theorem, not a computational antecedent.
The task-162 producer and checker are independently replaying the same
finite lower-central series as a separate check; that replay does not
change the proof status of (3.5).

## 4. Effect on the explicit lifting recursion

Suppose the literal R07 prefix has been solved through degree $r-1$ and
has joint affine residual

$$
\beta_r\in J_r.
\tag{4.1}
$$

A degree-$r$ correction changes it by the homogeneous map

$$
\mathcal D_r:\Lambda_r\longrightarrow J_r.
\tag{4.2}
$$

If $\gamma_rQ=\gamma_{r+1}Q$, Theorem 1.1 says that imposing the exact
finite R07 mark does not shrink the source of (4.2):

$$
\mathcal D_r(M_r(q))=\mathcal D_r(\Lambda_r).
\tag{4.3}
$$

Accordingly, every remaining obstruction in that degree belongs to the
integral relation matrix and its affine residual, not to the marked kernel.
For degree five this cleanly separates the task-162 literal affine
collection from the now-elementary marking question.

This theorem concerns the explicit lower-central recursion.  V17 already
constructs a compatible pronilpotent-null representative by a profinite
idempotent argument, and v18 extends the positive base to all finite
$\mathcal C_S$ quotients.  Neither result, nor the present lattice
isomorphism, absorbs the remaining nonnilpotent $S$-bearing B4 layers.
No cofinal lift or Ihara witness is asserted here.

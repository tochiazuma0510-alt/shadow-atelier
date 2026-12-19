# Luna reply 157o — power iteration versus the joint A.18 defect

## Verdict

**REFUTED as a standalone B4-B mechanism; CONDITIONAL lemma below.**  The
actual GT-shadow composition gives a twisted power norm on the chief kernel,
but powering does not turn the one-variable joint A.18 map into three
independent surjections.  It can kill a residual only when the relevant
typed residual already lies in the kernel of the induced power operator, or
when a power is chosen that may destroy the required outside class.  Neither
condition is supplied by Appendix A.18 or by the current chief audits.

No GAP, heavy computation, implementation, workflow, git, or GHA operation
was used.

## 1. The exact shadow law and its powers

Write λ = 2m+1.  For a practical pair x=(λ,f), define the substitution

\[
 E_x(x_{12})=x_{12}^{\lambda},\qquad
 E_x(x_{23})=f^{-1}x_{23}^{\lambda}f.
\]

The published composition law is (2.21), equivalently

\[
 (\lambda_1,f_1)\circ(\lambda_2,f_2)
 =\bigl(\lambda_1\lambda_2,\ f_1E_{x_1}(f_2)\bigr),
\tag{1}
\]

with the object/source order understood as in the groupoid.  This is the
re-expression of
`m=2*m1*m2+m1+m2` and
`f=f1*f2(x, f1(x)^(-1)y^(2m1+1)f1(x))`, not an analogy with a semidirect
product.  Sources: `papers/txt/2106.06645-gt-shadows-childs-drawings.txt:558-565`
and `papers/txt/2008.00066-what-are-gt-shadows.txt:1725-1751`.

Consequently, for a fixed-object composable shadow x,

\[
 x^n=(\lambda^n,F_n),\qquad
 F_n=\prod_{i=0}^{n-1}E_x^{,i}(f),
\tag{2}
\]

where the factors occur in increasing i from left to right.  Formula (2) is
the exact finite-stage power expression.  In particular, pointwise raising
the entries of (\lambda,f) is not the shadow-group power.

## 2. Chief-factor linearization

Let \(K\triangleleft H\) be consecutive finite B4-stable levels and let
\(V=H/K\) be elementary abelian.  Let k_v denote the kernel shadow
correction represented by \(v\in V\), and define the actual conjugation
action

\[
 \rho_x(v)=x^{-1}k_vx\quad\text{in }V.
\]

This is the action obtained from (1), including the f-dependent
substitution; it is not automatically scalar multiplication by \lambda and
is not automatically the restriction of \(E_x\) in an arbitrary coordinate
section.  Since V is abelian, direct multiplication gives

\[
 (xk_v)^n
 =x^n\,k_{\mathcal N_{x,n}v},
 \qquad
 \mathcal N_{x,n}:=1+\rho_x+\rho_x^2+\cdots+\rho_x^{n-1}.
\tag{3}
\]

This equality is exact in the chief quotient.  It follows by induction from
`(xk)^2=x^2(x^{-1}kx)k`; the ordered product reverses under the alternative
conjugation convention, but reversal is immaterial in the additive V.  Thus
the operator replacing the naive `1+T+...+T^(n-1)` is the norm of the
**shadow-group conjugation action** \(\rho_x\), with the twist forced by the
actual law (1).

Now type the A.18 residual space as

\[
 C=V_{3,14}\oplus V_{3,15}\oplus V_4,
\]

and let \(\Gamma_x\) be the action induced by x on these three transported
fibers, when the five coface maps preserve H and K.  Let

\[
 \Psi_x:V\longrightarrow C
\]

be the true one-variable Jacobian of the two hexagon words and the literal
five-coface pentagon word.  In the compressed notation of the earlier audit,

\[
 \Psi_x(v)=
 \bigl(N_2\lambda_{14}(v),\ N_3\lambda_{15}(v),\ D_{A.18\text{-pent}}(v)\bigr),
\tag{4}
\]

where the third entry may be called \(N_5\lambda_5\) only after an actual
rho/cyclic identity has been proved.  This is precisely the typing in
`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-171` and
`sol/luna_reply_152_b4_chief_obstruction_v2.md:77-127`.

If, and only if, the complete A.18 defect is a first-order crossed cocycle
with respect to \(\Gamma_x\), then

\[
 \beta(x^n)=\mathcal N_{\Gamma_x,n}\,\beta(x),
 \qquad
 D\beta_{x^n}(\mathcal N_{x,n}v)
 =\mathcal N_{\Gamma_x,n}\Psi_x(v),
\tag{5}
\]

where \(\beta=(\beta_2,\beta_3,\beta_5)\) denotes the typed residual
triple.  Equivalently, the power-level correction map for a correction made
before iteration is

\[
 \Psi_{x,n}^{\rm pre}=\mathcal N_{\Gamma_x,n}\circ\Psi_x
                    =\Psi_x\circ\mathcal N_{x,n},
\tag{6}
\]

the equality being the required equivariance of the actual A.18 Jacobian.
Without the crossed-cocycle, coface-typing, and equivariance hypotheses, (5)
and (6) are not available; A.18 itself supplies none of those syzygy data.

Therefore the exact power-level solvability condition is still one joint
condition:

\[
 -\mathcal N_{\Gamma_x,n}\beta(x)
 \in
 \operatorname{im}\bigl(\mathcal N_{\Gamma_x,n}\Psi_x\bigr),
\tag{7}
\]

plus marked, onto, charming, representative-independence, and all five
coface conditions.  It is not three separate norm-surjectivity claims.

## 3. Small obstruction valid already for p not dividing 30

Take the formal central chief model

\[
 V=\mathbf F_p,\quad \rho_x=\Gamma_x=1,quad
 \Psi_x(v)=(2v,3v,5v),
\tag{8}
\]

with p>5 and residual \(\beta=(1,0,0)\).  Each individual multiplier is
invertible, but \(\operatorname{im}\Psi_x\) is the one-dimensional line
spanned by (2,3,5), so \(-\beta\notin\operatorname{im}\Psi_x\).  This is the
same typed countermodel recorded in
`sol/luna_reply_152_b4_chief_obstruction_v2.md:97-127`; it is a formal
countermodel, not a claim that this exact central module occurs in PB4.

For this model, (3) and (5) give

\[
 \mathcal N_{x,n}=n,
 \quad \mathcal N_{\Gamma_x,n}=n,
 \quad \beta(x^n)=n\beta(x).
\]

If p does not divide n, the joint image remains the same one-dimensional
line and the obstruction remains.  If p divides n, the power kills the whole
residual in this toy model, but this is exponent annihilation, not a lift of
the original outside shadow; x^n may have become arithmetic or trivial in the
relevant finite quotient.  No general B4 argument permits choosing the latter
alternative while retaining the outside class.

## 4. Prime cases

* **p not dividing 30.**  The order-2 and order-3 individual averages, and a
  genuine order-5 cyclic average if separately justified, have the usual
  coprime-averaging properties.  This does not make the typed map (4) onto C.
  The power norm may project to fixed vectors, but (7) still has a joint
  cokernel.  The missing A.18 contraction/cocycle theorem is exactly the gap
  identified in the 152 audits.

* **p=2,3,5.**  The corresponding individual norm can vanish on a trivial
  module (`N_r=0` when p=r), so a power norm cannot repair the exceptional
  chief factor by formal averaging.  The obstruction remains the cokernel of
  the full typed map, including the literal pentagon derivative.

* **Nonabelian chief factors.**  There is no additive V and no linear norm.
  The exact replacement for (3) is the ordered product
  \(k\,\rho_x(k)\cdots\rho_x^{n-1}(k)\) in the relevant convention.  The
  joint correction set is the transported nonlinear intersection of the two
  hexagon and one five-coface pentagon equations.  Ordinary H^2 or averaging
  cannot be invoked.  The existence of such factors below a correctly typed
  roof is established as a possibility in
  `sol/luna_reply_152_b4_chief_obstruction_v2.md:182-207`.

## 5. Outside status and lambda normalization

The cyclotomic coordinate obeys \(\lambda(x^n)=\lambda(x)^n\).  This alone
does not preserve nonarithmeticity.  If, in a fixed finite quotient, the
arithmetic shadows form a proven subgroup A and the outside class is measured
in a quotient where x has order d, then a power with \(\gcd(n,d)=1\) preserves
outside status: if x^n were in A, a Bezout inverse power would put x in A.
Powers with a factor of d can instead enter A, and no uniform choice is
available across all finite stages.

Likewise, normalizing \lambda by composing with an arithmetic shadow is
legitimate only after proving that the composition is in the same object,
preserves the charming/onto/representative conditions, and that the relevant
arithmetic image is a normal subgroup (or that the chosen outside quotient is
invariant).  An arbitrary arithmetic left or right factor can change the
outside coset and changes f through the twisted factor \(E_x(f)\) in (1).
The finite-candidate warning in
`sol/luna_reply_152_b4_idrel_implication_audit.md:121-136` applies: shadow
counts or defect data alone do not prove nonarithmeticity.

## 6. Pointwise powers versus power subgroups

The n-fold iteration in (2) is a valid operation inside the GT-shadow
groupoid when sources and targets compose.  It must not be confused with the
pointwise map \(g\mapsto g^n\) on a nonabelian braid or chief group; that map
is generally not a homomorphism.  Nor does the verbal subgroup
\(G^n=\langle g^n:g\in G\rangle\) provide a pointwise n-th-power
decomposition or a common correction for A.18.  The power-tower result in
`sol/luna_reply_157i_power_tower_audit.md:1-6,29-45` establishes a useful
cofinal characteristic family, but explicitly does not establish a GT-shadow
lift, A.18 compatibility, or the B4 terminal conclusion.

## Terminal impact

The strongest exact statement currently justified is the conditional
power-linearization lemma (3)--(7): under a fully typed A.18 crossed-cocycle
and equivariance theorem, powering applies the coupled operator
\(\mathcal N_{\Gamma_x,n}\) to the entire defect and to the image of the
single correction map.  It does not replace that map by three independent
norms.  Since no choice of n is shown to both annihilate the joint cokernel
and preserve the outside/nonarithmetic class at every finite stage, the
proposed route does not close B4-B.

\[
\boxed{\texttt{POWER-JOINT-NORM-INSUFFICIENT; B4-B UNKNOWN}}
\]


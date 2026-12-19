# Luna reply 157q — CRT refinement of power absorption

## Verdict

**CONDITIONAL PASS at one elementary-abelian stage, but not a present B4-B
theorem.**  The CRT idea survives the central countermodel that refuted
157o: when the obstruction is a genuine equivariant crossed-cocycle class,
is fixed by the shadow action, and (p\nmid d), a power

\[
 n\equiv1\pmod d,
 \qquad n\equiv0\pmod p
\tag{CRT}
\]

preserves the exact roof element and kills that class.  The current record
does not prove that the actual A.18 residual triple has the required power
cocycle law, nor that its cokernel is the full deformation obstruction
including all side conditions.  Nonsemisimple/nonabelian stages and
(p\mid d) remain genuine obstructions.  Therefore the proposed finite or
infinite B4-B conclusion remains UNKNOWN.

No GAP, heavy computation, implementation, workflow, git, push, or GHA
operation was used.

## 1. What the exact shadow law gives

For a practical shadow (x=(\lambda,f)), with (\lambda=2m+1), the source
composition law is

\[
 (\lambda_1,f_1)\circ(\lambda_2,f_2)
 =\bigl(\lambda_1\lambda_2,
 f_1E_{x_1}(f_2)\bigr),
\qquad
 E_x(x_{12})=x_{12}^{\lambda},\quad
 E_x(x_{23})=f^{-1}x_{23}^{\lambda}f.
\tag{1}
\]

This is the 
`m=2*m1*m2+m1+m2` and twisted f formula in
`papers/txt/2106.06645-gt-shadows-childs-drawings.txt:558-565`; the groupoid
interpretation and equivalent formula are in
`papers/txt/2008.00066-what-are-gt-shadows.txt:1725-1751`.
Thus

\[
 x^n=(\lambda^n,F_n),
 \qquad F_n=\prod_{i=0}^{n-1}E_x^i(f).
\tag{2}
\]

If (R) is the reduction to the fixed roof and (R(y)=x), then

\[
 R(y^n)=x^n=x
\quad\text{whenever }x^d=1	ext{ and }n\equiv1\pmod d.
\tag{3}
\]

This requires y to be a loop in the same finite-stage shadow groupoid; a
morphism between different objects cannot simply be powered.

## 2. CRT absorption at one elementary-abelian chief step

Let (V=H/K\) be an elementary-abelian (p)-chief factor.  Let (C) be
the fully typed A.18 obstruction space and let

\[
 Q=C/\operatorname{im}\Psi
\]

be the relevant equivariant cokernel, where 

\[
 \Psi(v)=
 \bigl(N_2\lambda_{14}(v),\ N_3\lambda_{15}(v),
 D_{A.18\text{-pent}}(v)\bigr).
\tag{4}
\]

The third component is the literal five-coface pentagon derivative; it may
not be replaced by an order-five norm without an independent identity.  This
is the typed map in
`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-171` and
`sol/luna_reply_152_b4_chief_obstruction_v2.md:77-127`.

Let Γ be the action induced by y on Q.  The exact power-law needed for the
CRT argument is

\[
 [\beta(y^n)]
 =\bigl(1+\Gamma+\cdots+\Gamma^{n-1}\bigr)[\beta(y)]
 \quad\text{in }Q.
\tag{5}
\]

If ([\beta(y)]) is fixed by Γ, (5) becomes

\[
 [\beta(y^n)]=n[\beta(y)].
\tag{6}
\]

For (p\nmid d), CRT supplies n satisfying (CRT), and (6) is zero in the
(\mathbf F_p)-chief cokernel while (3) keeps the exact base element x.
This is a real improvement over the 157o claim: the central model

\[
 Q=\mathbf F_p,
 \quad \Gamma=1,
 \quad [\beta(y)]\ne0,
 \quad p\nmid d
\]

is indeed killed by the CRT power while the reduction remains x.  The old
one-dimensional joint-image countermodel must not be reused to reject this
specific CRT hypothesis.

## 3. What is and is not implied by “class in an equivariant cokernel”

Equivariance and fixedness alone do **not** establish (5).  They say that
Γ acts on Q and fixes the selected class; they do not say that the A.18
defect assignment is a crossed cocycle under the nonlinear composition (1).
The required additional statement is a power-cocycle lemma for the actual
five coface word:

> For every composable y and z at the chief stage, the full typed obstruction
> satisfies ([\beta(y\circ z)]=[\beta(y)]+\Gamma_y[\beta(z)]), with the
> same Γ-action on all three fibers.

The 152 audits explicitly record that the A.18 source supplies the five
homomorphisms and relation words, but no common correction, deformation
cocycle, syzygy complex, or contraction
(`sol/luna_reply_152_b4_chief_obstruction_v2.md:39-75` and
`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:206-225`).  Thus the CRT
lemma is valid only if “actual obstruction class” is strengthened to include
this crossed-cocycle/power identity, not merely a residual triple placed in a
product or an untyped cokernel.

## 4. Does vanishing produce a lower GT-shadow?

Not from the currently named cokernel by itself.  Vanishing of (4) gives a
chief-level solution for the three relation residuals only if the cokernel
was formed from the **full** allowed correction complex.  The correction must
also preserve:

* all five A.18 coface substitutions and their typing;
* the marked cyclotomic equation;
* onto-ness of the shadow map;
* charming/heart conditions;
* representative independence and the prescribed object/source; and
* compatibility with every relation already settled above the chief step.

Accordingly, a sufficient strengthened hypothesis is:

\[
 Q_{\rm full}=C_{\rm full}/\operatorname{im}D,
\]

where (C_{\rm full}) contains the two hexagons, the literal A.18
pentagon, coface compatibility, marking, and side-condition cells, and
where ([\beta]=0) is defined to be equivalent to an allowed lower
GT-shadow lift.  Under that hypothesis, (CRT), (5), and fixedness do yield
the lower lift.  The presently documented (Q=C/\operatorname{im}\Psi) is
not known to equal (Q_{\rm full}), so the unqualified proposal does not yet
produce a GT-shadow.

## 5. Repeated powers and compatible paths

At one fixed roof, (3) is exact.  For a chain of already settled finite
quotients (Q_0\leftarrow Q_1\leftarrow\cdots\leftarrow Q_j), the congruence
must freeze every previously fixed image, not only the D972 element.  If
(e_{j-1}) is an exponent/order multiple for all settled images, the safe
stage-j choice is

\[
 n_j\equiv1\pmod {e_{j-1}},
 \qquad n_j\equiv0\pmod {p_j},
\tag{7}
\]

which exists only when (p_j\nmid e_{j-1}).  The simpler congruence
(n_j\equiv1\pmod d) protects x but need not preserve earlier levels.

Each stage must also use the full-cokernel hypothesis above and produce a
child extending the *current* node.  Existence of unrelated terminal paths
at every depth is not compatibility.  A valid compactness/König argument
requires the finite-stage compatible paths to form a prefix-closed,
finitely-branching tree with nodes at every depth.  Then an infinite branch
exists.  The statement that paths at different terminal depths “need not
agree” is therefore harmless only after this tree construction; it is not a
substitute for it.

## 6. Exceptional actions and factors

**Nonsemisimple action.**  If the class itself is fixed in Q, (6) remains
valid even when Γ has nontrivial Jordan blocks: only the equation
Γ[\beta]=[\beta] is used.  If only a representative residual is fixed,
but its class is not, nilpotent terms in
(1+\Gamma+\cdots+\Gamma^{n-1}) survive and CRT scalar cancellation is
invalid.  Fixedness must be checked in the quotient, not guessed from a
chosen triple.

**p dividing d.**  The congruences (n\equiv1\pmod d) and
(n\equiv0\pmod p) are incompatible.  A minimal countermodel is
(d=p), (Q=\mathbf F_p), Γ=1, and nonzero [β]: every n preserving x
is 1 modulo p, so the class remains nonzero.  Nontrivial action may kill
some classes for other n, but there is no CRT guarantee.

**Nonabelian chief factors.**  There is no β in an α-linear
(\mathbf F_p)-cokernel and no scalar multiplication by n.  Powering gives
an ordered product of conjugates of a kernel correction, and the A.18
conditions form a nonlinear intersection.  A separate nonabelian obstruction
torsor and a power-stable collection theorem would be required.  The
possibility of such factors below the roof is recorded in
`sol/luna_reply_152_b4_chief_obstruction_v2.md:182-207`.

## 7. Order-three best case

Suppose, as an additional theorem, that an outside D972 roof loop x of exact
order 3 exists, that outside status is detected by the roof reduction, and
that the full-cokernel/power-cocycle hypotheses hold at every elementary
chief step.  Then for every (p\ne3),

\[
 n\equiv1\pmod3,
 \qquad n\equiv0\pmod p
\]

preserves x and annihilates any y-fixed chief obstruction class.  In a
finite-depth chain the stronger stage congruence (7) is needed.  With a
prefix-closed finite branching tree, this yields a compatible path through
all elementary factors with (p\ne3).

This is the strongest conditional theorem available from CRT.  It leaves:

1. p=3 chief factors;
2. all nonabelian chief factors;
3. construction and verification of the order-three outside x;
4. the full A.18 deformation/power-cocycle and side-condition theorem; and
5. global nonarithmetic and the compatible-path/tree gates.

Order 3 is therefore a useful reduction of the exceptional-prime support,
not a B4-B proof.  An order-one outside element would make CRT trivial but is
not an outside finite element in the ordinary sense; an order-three element
is the meaningful minimal-support target.

## Terminal impact

The exact corrected statement is:

> **CRT chief-absorption lemma (conditional).**  At a fixed-object
> elementary-abelian p-chief step, assume the full typed A.18 obstruction is
> a Γ-equivariant crossed-cocycle class, its vanishing is equivalent to an
> allowed lower GT-shadow lift, the class is Γ-fixed, and (p\nmid d),
> where d is the order of the settled roof image.  Then a CRT power with
> (n\equiv1\pmod d), (n\equiv0\pmod p) preserves the exact roof image and
> yields the lower lift.

The hypotheses are stronger than the current 152 record.  The sound ledger
status is therefore

\[
\boxed{\texttt{CRT-CHIEF-ABSORPTION-CONDITIONAL; B4-B UNKNOWN}.}
\]

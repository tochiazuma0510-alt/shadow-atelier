# R07 commutator Fox connection survivor v393

> **REJECTED / DO NOT CITE.**  Independent mathematical audit accepted only
> the exact identities in Sections 1--3.  Section 4 incorrectly replaced the
> full enriched relative actor and correction conormal by one endpoint
> elementary-abelian kernel basis, and Section 5 used an untyped homotopy on
> a primitive roster rather than on the closed full-actor submodule.  The
> corrected, deliberately conditional statement is v394.

Author: Sol / 2026-08-30

Status: paper identity isolating the path term which is absent from the
value-level augmentation--commutator formula of v369.  It proves an exact
all-depth recurrence and shows that the obstruction to a purely dihedral
module lift is a finite primitive actor-path connection symbol, not a new
unstructured class at every refinement.  Absorption of that symbol for the
actual \(\chi_{07}\) orbit, the positive A4 word-bearing actor basis and the
initial A0 path-bearing class remain open.  No compatible lift, fake
certificate or Ihara witness is declared.  \(\mathtt{verified=false}\).

## 1. Value differentiation and path differentiation are different

Let \(k=\mathbf F_3\), let \(\Gamma\) be a finite or profinite actor, and
let \(M\) be a complete filtered left \(k[[\Gamma]]\)-module.  Let

\[
 \delta:\Gamma\longrightarrow M,
 \qquad
 \delta(ab)=\delta(a)+a\delta(b)
\tag{1.1}
\]

be a continuous crossed Fox path.  For \(p,u\in\Gamma\), write

\[
 \partial_p(u)=[p,u]=pup^{-1}u^{-1}.
\tag{1.2}
\]

V369 Lemma 2.1 gives, in an elementary-abelian **value** quotient,

\[
 [\partial_p(u)]=(p-1)[u].
\tag{1.3}
\]

The corresponding path identity has an extra term.

### Theorem 1.1 (EXACT COMMUTATOR FOX CONNECTION)

For every \(p,u\),

\[
 \boxed{
 \delta([p,u])
 =(p-1)\delta(u)+\mathcal C(p,u),}
\tag{1.4}
\]

where

\[
 \boxed{
 \mathcal C(p,u)
 =(1-pup^{-1})\delta(p)
 +(1-[p,u])\delta(u).}
\tag{1.5}
\]

Thus (1.3) does not determine the retained Fox path unless the connection
term (1.5) is also controlled.

#### Proof

The inverse rule from (1.1) is
\(\delta(a^{-1})=-a^{-1}\delta(a)\).  Applying the product rule to
\(pup^{-1}u^{-1}\) gives

\[
 \begin{aligned}
 \delta([p,u])
 &=\delta(p)+p\delta(u)
   -pup^{-1}\delta(p)-[p,u]\delta(u)\\
 &=(1-pup^{-1})\delta(p)+(p-[p,u])\delta(u).
 \end{aligned}
\tag{1.6}
\]

Subtracting \((p-1)\delta(u)\) gives (1.5). \(\square\)

The first summand in (1.5) is the path travelled by the actor \(p\).  It is
exactly what an endpoint-only implementation loses.

## 2. The same-depth survivor on the associated graded

Let \(J\) be the relative augmentation ideal.  Assume the registered
strongly central filtration has the dimension-subgroup compatibility used
by the R07 pro-3 lane:

\[
 p-1\in J,
 \qquad
 u-1\in J^r,
 \qquad
 [p,u]-1\in J^{r+1}.
\tag{2.1}
\]

Assume also \(\delta(u)\in J^{r-1}M\), as is appropriate for a Fox
derivative of an element whose value starts in degree \(r\).

### Corollary 2.1 (CONNECTION IS THE ONLY SAME-DEPTH TERM)

Modulo \(J^{r+1}M\),

\[
 \boxed{
 \delta([p,u])
 \equiv
 (p-1)\delta(u)
 -p(u-1)p^{-1}\delta(p).}
\tag{2.2}
\]

Moreover conjugation by \(p\in1+J\) is trivial on
\(J^r/J^{r+1}\), so the connection symbol is

\[
 \boxed{
 [\mathcal C(p,u)]_r
 =-[(u-1)\delta(p)]_r.}
\tag{2.3}
\]

#### Proof

The second term of (1.5) belongs to \(J^{r+1}M\) by (2.1).  The first is

\[
 (1-pup^{-1})\delta(p)
 =-p(u-1)p^{-1}\delta(p),
\tag{2.4}
\]

which has degree \(r\).  Finally
\(p(u-1)p^{-1}-(u-1)\in J^{r+1}\), proving (2.3). \(\square\)

This is the precise obstruction to the tempting assertion
\(\delta(\partial_pu)=(p-1)\delta(u)\).  Pure dihedral antisymmetrization
can kill the return-odd part of (2.3), but it has no formal reason to kill a
return-even actor path \(\delta(p)\).

## 3. Closed formula for a nested relative monomial

Take one seed \(u_0\) and actor words \(p_1,\ldots,p_d\), and define the
v369 materialization recursion

\[
 u_j=[p_j,u_{j-1}]\qquad(1\leq j\leq d).
\tag{3.1}
\]

Assume

\[
 u_j-1\in J^{j+1},
 \qquad
 \delta(u_j)\in J^jM.
\tag{3.2}
\]

Put \(q_j=p_j-1\).

### Theorem 3.1 (ITERATED CONNECTION FORMULA)

In \(J^dM/J^{d+1}M\),

\[
 \boxed{
 \begin{aligned}
 \delta(u_d)
 \equiv{}&q_dq_{d-1}\cdots q_1\,\delta(u_0)\\
 &-\sum_{r=1}^d
 q_dq_{d-1}\cdots q_{r+1}\,
 p_r(u_{r-1}-1)p_r^{-1}\delta(p_r).
 \end{aligned}}
\tag{3.3}
\]

The empty product in the \(r=d\) summand is one.

#### Proof

Corollary 2.1 at the \(r\)-th step gives

\[
 \delta(u_r)
 \equiv q_r\delta(u_{r-1})
 -p_r(u_{r-1}-1)p_r^{-1}\delta(p_r)
 \pmod {J^{r+1}M}.
\tag{3.4}
\]

Substitute (3.4) recursively.  When an error in
\(J^{r+1}M\) is multiplied by the remaining
\(q_{r+1},\ldots,q_d\in J\), it lies in \(J^{d+1}M\), so every discarded
term is legitimate.  The result is (3.3). \(\square\)

The first line of (3.3) is the value-module monomial used by v369.  The
second line is the complete same-depth path correction.  It is determined
by the actor paths already present at the finite step; no new arbitrary
choice appears at higher depth.

## 4. Reduction to a finite primitive connection roster

At a finite elementary-abelian edge let

\[
 K=\ker(\Gamma\to\overline\Gamma)
 =\langle k_1,\ldots,k_t\rangle_k
\tag{4.1}
\]

be a word-bearing basis, and let \(u_1,\ldots,u_r\) be the free relative
seed roster.  The degree-one connection is the bilinear map

\[
 \boxed{
 \kappa:
 (J/J^2)\otimes_k
 \langle [u_a-1]\rangle_k
 \longrightarrow \operatorname {gr}M,
 \qquad
 [k_j-1]\otimes[u_a-1]
 \longmapsto-[(u_a-1)\delta(k_j)].}
\tag{4.2}
\]

Conjugated and inverse choices change (4.2) only by the registered left
action and the exact inverse Fox rule.  Since \(J\) is generated as a left
ideal by the primitive differences \(k_j-1\), Theorem 3.1 shows that every
same-depth connection term at every nested depth is generated from the
finite word-bearing roster

\[
 \boxed{
 \mathcal G_{\rm conn}
 =\{[(u_a-1)\delta(k_j)]:
      1\leq j\leq t,\ 1\leq a\leq r\}.}
\tag{4.3}
\]

Here “generated” is in the associated-graded module with the literal
occurrence transports retained.  It is not an endpoint statement and does
not assert that the columns in (4.3) vanish.

#### Proof

The primitive generation of \(J\) is v388 Theorem 1.1.  Expand each
\(q_j\) in (3.3) through that roster.  Equation (2.3) makes the new term at
one step bilinear in the value class of \(u_{j-1}-1\) and the actor-path
class of \(p_j\).  Expanding the former through the already accumulated
left-ideal monomial and the latter through the word-bearing basis (4.1)
expresses every summand as an associated-graded left translate of (4.3).
The exact conjugation and inverse rules are v388 (2.3) and Theorem 3.1.
\(\square\)

The seed index \(a\) is essential, exactly as in the correction of the
rank-one divisor roster in v388.

## 5. The correct infinite relative-dihedral extension

Let \(E\) denote the supported-loop/boundary operator and
\(\mathscr P\) the physical pentagon residual operator on the full tagged
inverse-limit complex.  A relative-dihedral homotopy which treats only the
value monomial in the first line of (3.3) is incomplete.  A sufficient
extension is a continuous graded homotopy \(h_{\rm conn}\), compatible with
reduction, whose image is legal and for which

\[
 E h_{\rm conn}=0,
 \qquad
 \mathscr P h_{\rm conn}(g)=g
 \quad(g\in\mathcal G_{\rm conn})
\tag{5.1}
\]

after the literal eleven-occurrence aggregation.  Linearity, primitive
generation and Theorem 3.1 then absorb every connection summand at every
depth.  The remaining difference from the exact word replay gains one
filtration step and is handled by the existing filtered Neumann/Newton
recursion.

Full-action equivariance in v392 is a stronger sufficient condition: it
absorbs (4.3) by making the tagged-to-full aggregation a module map.  For an
explicit \(\chi_{07}\) witness one may instead prove (5.1) only on the
closed class-specific orbit generated by its actual defect.  This is the
precise sense in which the required generalization is

\[
 \text{dihedral antisymmetrizer}
 \quad+\quad
 \text{field-outer/full-path connection homotopy}.
\tag{5.2}
\]

The actual columns (4.3) cannot be bound until A4 supplies the authenticated
word-bearing actor/kernel roster and legal closure.  A0 supplies the separate
initial full path-bearing membership.  Neither running computation is
replaced by this theorem.

~~~text
VALUE-LEVEL AUGMENTATION--COMMUTATOR IDENTITY:       v369 PAPER PROOF
EXACT FOX CONNECTION FORMULA:                        PAPER PROOF
ALL-DEPTH SAME-LAYER SURVIVOR CLOSED FORM:            PAPER PROOF
SURVIVOR REDUCED TO K-BASIS x SEED FINITE ROSTER:    PAPER / PHYSICAL ABI CONDITIONAL
PURE DIHEDRAL RETURN-ODD PART:                        PRIOR PAPER ROUTE
FIELD-OUTER CONNECTION HOMOTOPY ON ACTUAL ROSTER:    OPEN
POSITIVE A4 WORD-BEARING ROSTER / LEGAL CLOSURE:     UNKNOWN_RESOURCE
INITIAL FULL PATH-BEARING CLASS:                      OPEN (A0 RUNNING)
COMPATIBLE LIFT / FAKE / IHARA WITNESS:               NOT CONSTRUCTED
~~~

\(\mathtt{R07\_COMMUTATOR\_FOX\_CONNECTION\_SURVIVOR\_V393\_AUDIT\_CANDIDATE}\)

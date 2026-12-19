# Exact relative-formation correction domain v37

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Put

$$
S=PSL(2,8)
\tag{0.1}
$$

and let $\mathcal C_S$ be the class of finite groups having no composition
factor isomorphic to $S$.  For the free profinite group
$\widehat F=\widehat{F(x,y)}$, define

$$
\Pi_S
:=
\ker\left(\widehat F\longrightarrow F^{\mathcal C_S}\right).
\tag{0.2}
$$

V33 proved that every finite evaluation of $\Pi_S$ is contained in the
$S$-formation residual.  The converse is also true:

$$
\boxed{\psi(\Pi_S)=R_S(G)}
\tag{0.3}
$$

for every continuous epimorphism $\psi:\widehat F\twoheadrightarrow G$
with $G$ finite.  Consequently the exact correction domain which also
fixes a coarser marked quotient is

$$
\boxed{
\psi\bigl(\Pi_S\cap\ker\psi_0\bigr)
=
R_S(G)\cap\ker\pi,}
\qquad \psi_0=\pi\psi.
\tag{0.4}
$$

This turns the relative-dihedral correction kernel into a finite,
intrinsic subgroup at every stage.  It also supplies the
residual-supported correction branches left conditional in v33.

## 1. Exact image of the pro-formation kernel

For a finite group $G$, recall

$$
R_S(G)=
\bigcap_{\substack{K\triangleleft G\\G/K\in\mathcal C_S}}K.
\tag{1.1}
$$

### Theorem 1.1 (REL-FORM-IMAGE)

For every continuous epimorphism

$$
\psi:\widehat F\twoheadrightarrow G
\tag{1.2}
$$

onto a finite group,

$$
\psi(\Pi_S)=R_S(G).
\tag{1.3}
$$

#### Proof

V33 Lemma 1.1 gives

$$
\psi(\Pi_S)\leq R_S(G).
\tag{1.4}
$$

The subgroup $\psi(\Pi_S)$ is normal in $G$.  Moreover

$$
G/\psi(\Pi_S)
\cong
\widehat F/
\bigl(\Pi_S\ker\psi\bigr)
\tag{1.5}
$$

is a finite quotient of
$\widehat F/\Pi_S=F^{\mathcal C_S}$.  It therefore belongs to
$\mathcal C_S$.  By the definition (1.1), every normal subgroup with
$\mathcal C_S$ quotient contains $R_S(G)$; in particular,

$$
R_S(G)\leq\psi(\Pi_S).
\tag{1.6}
$$

Equations (1.4) and (1.6) prove (1.3). $\square$

### Corollary 1.2

The kernel $\Pi_S$ lies in the closed derived subgroup:

$$
\boxed{\Pi_S\leq[\widehat F,\widehat F].}
\tag{1.7}
$$

#### Proof

Every finite abelian group belongs to $\mathcal C_S$.  Hence every finite
abelian quotient of $\widehat F$ kills $\Pi_S$.  Their inverse limit is the
profinite abelianization, whose kernel is the closed derived subgroup.
$\square$

Thus every relative-formation correction automatically preserves the
commutator-word part of charmingness.

## 2. Exact marked correction fibre

Let

$$
\psi:\widehat F\twoheadrightarrow G,\qquad
\pi:G\twoheadrightarrow G_0,\qquad
\psi_0=\pi\psi.
\tag{2.1}
$$

### Theorem 2.1 (REL-MARKED-DOMAIN)

One has

$$
\boxed{
\psi\bigl(\Pi_S\cap\ker\psi_0\bigr)
=
R_S(G)\cap\ker\pi.}
\tag{2.2}
$$

#### Proof

The forward inclusion follows from Theorem 1.1 and
$\psi_0=\pi\psi$.  Conversely, take

$$
r\in R_S(G)\cap\ker\pi.
\tag{2.3}
$$

Theorem 1.1 supplies $k\in\Pi_S$ with $\psi(k)=r$.  Then

$$
\psi_0(k)=\pi(r)=1,
\tag{2.4}
$$

so $k\in\Pi_S\cap\ker\psi_0$ and $r$ lies in the left side of (2.2).
$\square$

This equality includes all Goursat coupling automatically.  It must not be
replaced by a direct product of the two visible kernels.

### Theorem 2.2 (prescribed residual fibre)

In the setting of (2.1), let

$$
\delta\in R_S(G_0).
\tag{2.5}
$$

Then

$$
\boxed{
\psi\bigl(\{k\in\Pi_S:\psi_0(k)=\delta\}\bigr)
=
\{r\in R_S(G):\pi(r)=\delta\}.}
\tag{2.6}
$$

Both sides are nonempty.

#### Proof

Formation residuals commute with epimorphic images, so

$$
\pi(R_S(G))=R_S(G_0).
\tag{2.7}
$$

Choose $r\in R_S(G)$ over $\delta$.  Theorem 1.1 gives $k\in\Pi_S$
with $\psi(k)=r$, and then $\psi_0(k)=\delta$.  This proves nonemptiness
and the reverse inclusion in (2.6).  The forward inclusion is immediate
from Theorem 1.1. $\square$

The right side of (2.6) is a coset of

$$
R_S(G)\cap\ker\pi.
\tag{2.8}
$$

Thus prescribing a relative simple-factor value changes the exact
correction subgroup of Theorem 2.1 into one explicit finite affine coset.

## 3. Application to the relative-dihedral representative

V18 writes

$$
F_e^{\mathcal C}=F_eu_e,
\qquad u_e\in\Pi_S,
\tag{3.1}
$$

where $F_e$ is arithmetic and $F_e^{\mathcal C}$ has the exact R07 or R40
marked value.

Let $q_0$ be that fixed finite marked quotient.  At a finite refinement,
let

$$
q:\widehat F\twoheadrightarrow Q,\qquad
\pi:Q\twoheadrightarrow Q_0,\qquad q_0=\pi q.
\tag{3.2}
$$

The permitted relative corrections which preserve the coarse mark have
the exact finite value set

$$
\boxed{
W_Q^{\mathrm{rel}}
:=
R_S(Q)\cap\ker\pi
=
q\bigl(\Pi_S\cap\ker q_0\bigr).}
\tag{3.3}
$$

Thus every element of $W_Q^{\mathrm{rel}}$ has a profinite commutator-word
representative which is invisible in every $\mathcal C_S$ quotient and
fixes the coarse R07/R40 mark.

For a typed $B_4$ window, take $Q$ to be the induced finite word-value
quotient of $F_2$.  The two hexagon evaluations and all five pentagon
cofaces of every $k\in\Pi_S$ lie in the corresponding formation residuals
by v33 Lemma 1.1.  Hence multiplication by a correction from (3.3)
preserves the invariant

$$
\text{relative word}\equiv\text{arithmetic word}
\pmod{\text{formation residual}}
\tag{3.4}
$$

simultaneously in all seven relation slots.

For the direct-product marked quotient of v18,

$$
Q_0=D\times S,\qquad D\in\mathcal C_S,
\tag{3.5}
$$

one has $R_S(Q_0)=1\times S$.  The required relative value

$$
\delta_e=q_S(F_e)^{-1}q_S(a_e)
\tag{3.6}
$$

therefore belongs to $R_S(Q_0)$.  Instead of first choosing one $u_e$,
Theorem 2.2 gives the complete finite candidate coset at every refinement:

$$
\boxed{
\mathcal U_Q(\delta_e)
=
\{r\in R_S(Q):\pi(r)=(1,\delta_e)\}.}
\tag{3.7}
$$

Every point of this coset is the value of one
$u\in\Pi_S$ with the required coarse coordinate.  The literal relative
candidate is then $F_eu$.

### Corollary 3.1 (residual-supported obstruction tree)

After fixing one relative representative $F_e^{\mathcal C}=F_eu_e$ from
v18, there is a cofinal typed restricted obstruction tree in which every
further cumulative correction belongs to

$$
\Pi_S\cap\ker q_0.
\tag{3.8}
$$

At each finite node its correction-value domain is computed exactly by
(3.3), and every relation defect stays in the doubly supported target

$$
\text{Brunnian image}\cap\text{$S$-formation residual}.
\tag{3.9}
$$

An infinite compatible branch in this subtree gives an original
$\widehat{GT}$ lift of the pinned nonarithmetic row, hence an Ihara
witness.

The converse is not asserted: a lift may use corrections outside $\Pi_S$.
Therefore emptiness of this restricted subtree is not a fake certificate.

### Theorem 3.2 (exact simultaneous coface domain)

Fix one finite typed window.  List every homomorphism at which the
correction word occurs in the two hexagons and ordered pentagon as

$$
\psi_i:\widehat F\longrightarrow G_i,
\qquad 1\leq i\leq m.
\tag{3.10}
$$

Include the coarse marked map $q_0:\widehat F\twoheadrightarrow Q_0$, and
form the joint image

$$
\Psi=(q_0,\psi_1,\ldots,\psi_m):
\widehat F\twoheadrightarrow
H\leq Q_0\times\prod_{i=1}^mG_i.
\tag{3.11}
$$

Let $\pi_0:H\twoheadrightarrow Q_0$ be the first projection.  Then the
exact set of simultaneous evaluation tuples of relative corrections
which preserve the mark is

$$
\boxed{
\Psi\bigl(\Pi_S\cap\ker q_0\bigr)
=
R_S(H)\cap\ker\pi_0.}
\tag{3.12}
$$

#### Proof

The map $\Psi$ is an epimorphism by the definition of $H$, and
$q_0=\pi_0\Psi$.  Apply Theorem 2.1. $\square$

Equation (3.12) retains every Goursat and coface correlation.  In
particular, the coordinates on the right must not be selected
independently.  Conversely, every tuple in the displayed finite subgroup
comes from one common

$$
k\in\Pi_S\cap\ker q_0.
\tag{3.13}
$$

Thus an exact finite solver may construct the joint image $H$, compute its
formation residual, enumerate the subgroup in (3.12), and apply the literal
ordered relation formulas.  This has no encode/decode gap between an
arity-four correction tuple and one PB3 word: membership in the joint image
is precisely the common-word condition.

### Theorem 3.3 (prescribed simultaneous coface fibre)

Keep the joint image (3.11), but start with the arithmetic representative
$F_e$ and prescribe the required coarse correction value
$\delta_e\in R_S(Q_0)$.  Then

$$
\boxed{
\Psi\bigl(\{u\in\Pi_S:q_0(u)=\delta_e\}\bigr)
=
\{h\in R_S(H):\pi_0(h)=\delta_e\}.}
\tag{3.14}
$$

This set is nonempty.  If $h_e$ is any one of its points and
$C=R_S(H)\cap\ker\pi_0$, it is exactly the affine coset

$$
h_eC=C h_e.
\tag{3.15}
$$

#### Proof

Apply Theorem 2.2 to the epimorphism $\Psi:\widehat F\twoheadrightarrow H$
and the quotient $\pi_0:H\twoheadrightarrow Q_0$.  The fibre is a left
and right coset of $C$ because $C$ is the kernel of
$\pi_0|_{R_S(H)}$. $\square$

Thus the literal finite candidates $F_eu$ can be enumerated without first
choosing a profinite lift $u_e$.  Equation (3.14) still retains all coface
correlations: every displayed tuple is the value of one common word $u$.

## 4. Compatibility under refinement

For every epimorphism of finite groups

$$
\alpha:G'\twoheadrightarrow G
\tag{4.1}
$$

formation residuals commute with the quotient:

$$
\alpha(R_S(G'))=R_S(G).
\tag{4.2}
$$

This follows directly from the quotient argument in v33 (3.2).  In the
two-generated marked setting it also follows from Theorem 1.1 by composing
a free epimorphism onto $G'$ with $\alpha$.

For arbitrary abstract marked diagrams, (4.2) alone does not imply that
the restricted map

$$
R_S(G')\cap\ker\pi'
\longrightarrow
R_S(G)\cap\ker\pi
\tag{4.3}
$$

is onto.

In the present relative construction the diagrams are not arbitrary.
Fix

$$
K_0=\Pi_S\cap\ker q_0
\tag{4.4}
$$

once and for all.  If a finer joint image $H'$ maps onto $H$, both with
the same coarse $Q_0$ coordinate, then

$$
C'=\Psi'(K_0)=R_S(H')\cap\ker\pi_0',
\qquad
C=\Psi(K_0)=R_S(H)\cap\ker\pi_0.
\tag{4.5}
$$

Since $\Psi=\alpha\Psi'$, one gets the stronger exact statement

$$
\boxed{\alpha(C')=C.}
\tag{4.6}
$$

Thus the raw relative correction domains have surjective transition maps.
There is no separate compatibility obstruction before the relations are
imposed.

After imposing the two hexagons, ordered pentagon, descent, and side gates,
let $Z'\subseteq C'$ and $Z\subseteq C$ be the corresponding solution
sets.  The map $Z'\to Z$ need not be onto.  These finite solution sets,
not the raw domains, form the load-bearing obstruction tree.

Because $K_0$ is compact, the inverse images in $K_0$ of the finite-depth
solution sets are clopen.  If these sets are nonempty at every depth, they
form a nested family and have nonempty intersection.  Equivalently, an
infinite compatible branch gives one inverse-limit correction.  This is
the precise compactness statement needed for the positive relative branch;
it does not require choosing unrelated finite corrections and hoping that
they glue.

## 5. What is now reduced to finite equations

The relative-formation part of the construction is complete:

$$
\begin{array}{c|c}
\text{datum}&\text{exact finite description}\\ \hline
\text{unmarked relative values in }G&R_S(G)\\
\text{values preserving }G_0&
R_S(G)\cap\ker(G\to G_0)\\
\text{commutator/charming word gate}&\text{automatic by (1.7)}\\
\text{support of all relation values}&\text{formation residual}\\
\text{support of pentagon defect}&
\text{Brunnian}\cap\text{formation residual}.
\end{array}
\tag{5.1}
$$

What remains at each finite stage is not the existence of profinite words
with the desired relative values.  It is the simultaneous zero problem
for the two hexagons and ordered pentagon on the exact finite domain
(3.3), together with descent, onto, and transition compatibility.

V35 reduces small active nonabelian layers to $PSL(2,8)^t$; v36 removes
central abelian layers immediately above a pure $PSL(2,8)^t$ core.  These
reductions make the remaining finite solver sharply typed, but do not yet
prove that every finite fibre is nonempty.

No fake certificate or Ihara witness is asserted in this note.

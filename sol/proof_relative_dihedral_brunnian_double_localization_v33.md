# Relative-dihedral and Brunnian double localization v33

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

V18 constructs the relative-dihedral word

$$
F_e^{\mathcal C}=F_e u_e,
\qquad u_e:=d_{\delta_e}
\tag{0.1}
$$

where $F_e$ is an arithmetic $\widehat{GT}$ word and $u_e$ is invisible in
every finite group having no $PSL(2,8)$ composition factor.  V25 places
every pentagon defect in the finite Brunnian image.

The two statements combine inside an arbitrary finite $PB_4$ window, even
when that window itself contains $PSL(2,8)$.  The defect lies in the
intersection of two canonical normal subgroups:

$$
\boxed{
D(F_e^{\mathcal C})
\in
B_J\cap R_S(R_J).}
\tag{0.2}
$$

Here $B_J$ is the finite Brunnian image and $R_S(R_J)$ is the
$PSL(2,8)$-formation residual defined below.  Thus the literal defect of
this relative word can have a nonzero Brunnian chief component only when
that component is genuinely coupled to the $PSL(2,8)$ residual.  Merely
placing that simple factor somewhere else in the ambient group is not
enough.

## 1. The formation residual

Put

$$
S=PSL(2,8)
\tag{1.1}
$$

and let $\mathcal C_S$ be the formation of finite groups with no
composition factor isomorphic to $S$.  For a finite group $G$, define

$$
R_S(G)
=
\bigcap_{\substack{K\triangleleft G\\G/K\in\mathcal C_S}}K.
\tag{1.2}
$$

It is characteristic in $G$, and $G/R_S(G)\in\mathcal C_S$.  The latter
claim follows because $\mathcal C_S$ is closed under finite subdirect
products: the diagonal map

$$
G/R_S(G)\longrightarrow
\prod_{G/K\in\mathcal C_S}G/K
\tag{1.3}
$$

is injective.

### Lemma 1.1 (universal residual location)

Let

$$
d\in\ker\bigl(\widehat F\longrightarrow F^{\mathcal C_S}\bigr),
\qquad F=F(x,y).
\tag{1.4}
$$

For every homomorphism $\psi:\widehat F\to G$ to a finite group,

$$
\boxed{\psi(d)\in R_S(G).}
\tag{1.5}
$$

#### Proof

For each $K\triangleleft G$ with $G/K\in\mathcal C_S$, the composite

$$
\widehat F\stackrel{\psi}{\longrightarrow}G\longrightarrow G/K
\tag{1.6}
$$

factors through the pro-$\mathcal C_S$ completion and hence kills $d$.
Thus $\psi(d)$ belongs to every $K$ in (1.2).  $\square$

## 2. Relation defects are residual-supported

Let $F_e$ be the arithmetic word used in v18 and put
$u_e=d_{\delta_e}$ for the element of (1.4) chosen there.  (This notation
avoids collision with v18's $d_e$, which denotes the pure dihedral
reduction of the marked row.)  Thus

$$
F_e^{\mathcal C}=F_eu_e.
\tag{2.1}
$$

Consider any finite quotient $G$ in which one of the two hexagon words is
evaluated.  Modulo $R_S(G)$, every occurrence of $u_e$ is trivial by
Lemma 1.1.  Therefore the hexagon residual of $F_e^{\mathcal C}$ has the
same image as the hexagon residual of $F_e$, which is the identity.  Hence

$$
\rho_1(F_e^{\mathcal C}),\rho_2(F_e^{\mathcal C})
\in R_S(G).
\tag{2.2}
$$

Now let

$$
J\triangleleft B_4,\qquad J\leq PB_4,\qquad
R_J=PB_4/J
\tag{2.3}
$$

be an arbitrary finite original $B_4$ window.  Each of the five coface
maps followed by $PB_4\to R_J$ is a homomorphism from $\widehat F$ to
$R_J$.  Lemma 1.1 puts all five values of $u_e$ in $R_S(R_J)$.
Modulo this characteristic normal subgroup, the ordered pentagon word for
$F_e^{\mathcal C}$ is therefore the ordered pentagon word for $F_e$ and is
the identity.  Thus

$$
D(F_e^{\mathcal C})\in R_S(R_J).
\tag{2.4}
$$

Both $F_e$ and $u_e$ lie in the closed commutator subgroup; for $u_e$ this
was v18 Corollary 1.2.  Hence $F_e^{\mathcal C}$ satisfies the
commutator-word condition underlying charmingness.  (No onto assertion is
being made here.)  BRUN-DEF therefore gives

$$
D(F_e^{\mathcal C})\in B_J,
\qquad
B_J=\operatorname{Brun}_4J/J.
\tag{2.5}
$$

Equations (2.4)--(2.5) prove (0.2).

### Corollary 2.1

If

$$
B_J\cap R_S(R_J)=1,
\tag{2.6}
$$

then the ordered pentagon for the relative-dihedral word is automatic in
$R_J$, even if $R_J$ itself has $S$ as a composition factor.

This strictly extends the direct use of v18, which required the entire
ambient group to lie in $\mathcal C_S$.

## 3. Chief-layer dichotomy

Refine the finite Brunnian group $B_J$ by chief factors for the relevant
finite $B_4$-group.  More precisely, at one stage put

$$
G=R_J/L,\qquad V=N/L\triangleleft G,
\tag{3.1}
$$

where $V$ is a minimal nontrivial normal subgroup of $G$.  Formation
residuals commute with epimorphic images:

$$
R_S(R_J/L)=R_S(R_J)L/L.
\tag{3.2}
$$

Indeed, the right side is contained in every normal subgroup of $G$ with
$\mathcal C_S$ quotient, while quotienting $G$ by the right side gives a
quotient of $R_J/R_S(R_J)\in\mathcal C_S$.

Since $R_S(G)$ is characteristic, the intersection

$$
V\cap R_S(G)
\tag{3.3}
$$

is normal in the acting group.  Minimality gives

$$
\boxed{
V\cap R_S(G)=1
\quad\text{or}\quad
V\leq R_S(G).}
\tag{3.4}
$$

Apply this to the image of the *literal* relative word
$F_e^{\mathcal C}$.  If its pentagon is already trivial in $G/V$, its new
residual lies both in $V$ and in $R_S(G)$ by (2.4) and (3.2).  In the first
case of (3.4) that residual is forced to be the identity.  Only the second
case can carry a nontrivial pentagon defect.

### Theorem 3.1 (ACTIVE-RELATIVE-DEFECT)

In the chief decomposition of the literal defect
$D(F_e^{\mathcal C})$, every Brunnian chief step outside the induced
formation residual is pentagon-trivial.  The only chief factors which can
support this defect are those contained in the residual at that quotient
stage.

The same statement remains true along any correction branch for which
all correction values entering the two hexagons and five pentagon cofaces
stay inside the corresponding formation residual.  Existence of such a
residual-supported correction at every stage is an additional lifting
problem; it is not asserted by this theorem.

The phrase \"contained in the residual\" is essential.  An active abelian
factor may itself be a $C_p$ factor: it can be dragged into $R_S(G)$ by
a nonsplit or nontrivial extension coupled to an $S$ layer.  The theorem
does not falsely claim that every active chief factor is isomorphic to
$S$.

## 4. Side gates at an active layer

Modulo $R_S(G)$, the word $F_e^{\mathcal C}$ and the arithmetic word $F_e$
induce the same endomorphism.  Therefore descent and automorphism are
already settled outside the residual.  At an active minimal normal layer
$V\leq R_S(G)$, v27 applies after the candidate word map has been proved
to descend:

1. every nonabelian $V$ is contained in the commutator subgroup, so
   charming imposes no correction restriction;
2. a nonsplit extension has automatic onto once descent and the lower
   automorphism are known;
3. a split extension then needs only the one-bit test that the
   endomorphism is nontrivial on $V$.

These side-gate reductions do not solve the three relation equations at an
active layer.  They show that the unresolved nonlinear computation is
confined simultaneously by

$$
\boxed{
\text{Brunnian support}
\quad\cap\quad
\text{$PSL(2,8)$-formation-residual support}.}
\tag{4.1}
$$

## 5. Consequence for the relative-dihedral program

For a general finite window, v25 had left the entire $B_J$ as the
pentagon target.  The literal defect of the explicit relative-dihedral
representative lies in the smaller canonical group

$$
B_J^{\mathrm{active}}
:=B_J\cap R_S(R_J).
\tag{5.1}
$$

Thus one may discard, before evaluating the literal nonlinear defect,
every chief layer whose intersection with the induced residual is
trivial.  At the remaining layers one evaluates the abelian ONE-STEP-REL
matrix or the literal nonabelian residual map, followed by the v27 one-bit
onto gate when needed.  Turning those finite-stage solutions into one
cofinal correction branch additionally requires residual-supported
transition compatibility.

This theorem does not prove that $B_J^{\mathrm{active}}$ is always trivial,
solvable, or abelian.  Nor does it make four-forget windows cofinal.  It is
a genuine reduction for the explicit relative representative.  It does
not by itself localize every other representative of the marked fibre, so
it is not yet a fake certificate.  An Ihara branch would follow if the
remaining doubly supported defects in (5.1) were killed compatibly; a fake
certificate would still have to exclude the full typed lift fibre.

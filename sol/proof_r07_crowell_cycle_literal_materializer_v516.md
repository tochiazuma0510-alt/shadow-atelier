# R07 Crowell-cycle literal materializer v516

Author: root Sol / 2026-09-04

Status: paper theorem replacing only the circular *literal materialization*
step in rejected v505.  A vector in the standard two-generator Fox cycle
module has a legal normal-kernel word representative, constructively from a
complete relator roster.  If the vector lies in the augmentation ideal times
the relation module, it has a representative made from literal actor
commutators and therefore has exact exponent sum zero.  This turns a proposed
physical remainder preimage into a finite source-cycle and same-owner replay;
it does not prove that the return-even physical survivor has such a preimage.
The actual A0 member and A4/P1 replay remain open.  No compatible lift, fake,
or Ihara witness is declared.  `verified=false`.

## 1. The standard source cycle module

Let

\[
 F=F(x,y)\mathop{\twoheadrightarrow}^{\psi}H,
 \qquad U=\ker\psi,
 \qquad k=\mathbf F _3.                                  \tag{1.1}
\]

Write \(X=\psi(x)\), \(Y=\psi(y)\), and evaluate the left Fox gradient in
the group algebra of \(H\):

\[
 \nabla_H(w)=
 \left(\overline{\frac{\partial w}{\partial x}},
       \overline{\frac{\partial w}{\partial y}}\right)
 \in k[H]^2.                                             \tag{1.2}
\]

Put

\[
 D_{1,H}:k[H]^2\longrightarrow k[H],\qquad
 D_{1,H}(a,b)=a(X-1)+b(Y-1).                             \tag{1.3}
\]

The fundamental Fox identity gives

\[
 D_{1,H}\nabla_H(w)=\psi(w)-1.                           \tag{1.4}
\]

In particular, every \(u\in U\) gives a cycle.  Conjugation through \(F\)
makes

\[
 M_H:=U/U'U^3=H_1(U;k)                                  \tag{1.5}
\]

a left \(k[H]\)-module.

### Theorem 1.1 (MOD-THREE CROWELL--MAGNUS ISOMORPHISM)

Fox differentiation induces a natural isomorphism

\[
 \boxed{
 \overline\nabla_H:M_H\mathop{\longrightarrow}^{\sim}
 \ker D_{1,H}.}                                         \tag{1.6}
\]

If \(H\) is finite, both spaces have dimension \(|H|+1\).

#### Proof

The integral relation sequence for the free presentation (1.1) is

\[
 0\longrightarrow U/U'
 \mathop{\longrightarrow}^{\nabla_H}\mathbf Z[H]^2
 \mathop{\longrightarrow}^{D_{1,H}}I_H
 \longrightarrow0,                                     \tag{1.7}
\]

where \(I_H\) is the integral augmentation ideal.  The first map is the
Magnus embedding and its image is the kernel of the second map.  As an
abelian group, \(I_H\) is free.  Hence
\(\operatorname {Tor}_1^{\mathbf Z}(I_H,k)=0\), so tensoring (1.7) with
\(k\) preserves injectivity on the left.  Tensoring
\(0\to I_H\to\mathbf Z[H]\to\mathbf Z\to0\) also identifies
\(I_H\otimes k\) with the augmentation ideal of \(k[H]\).  Therefore the
resulting kernel is exactly (1.3), while

\[
 (U/U')\otimes k=U/U'U^3.
\]

This proves (1.6).  If \(H\) is finite, \(D_{1,H}\) maps onto the
\((|H|-1)\)-dimensional augmentation ideal, so
\(2|H|-(|H|-1)=|H|+1\).  \(\square\)

This is the source-side theorem already used in T34-J4.  It concerns one
two-generator source before the eleven occurrence specializations; applying
it separately in eleven targets would not give a common correction word.

## 2. A coefficient certificate compiles to a literal word

Let

\[
 \mathcal R=(r_1,\ldots,r_s)\subset F,
 \qquad \langle\!\langle\mathcal R\rangle\!\rangle_F=U. \tag{2.1}
\]

For each \(h\in H\), retain a marked word \(\widetilde h\in F\) mapping to
\(h\).  Define

\[
 C_H:k[H]^s\longrightarrow\ker D_{1,H},\qquad
 e_{h,i}\longmapsto h\,\nabla_H(r_i).                   \tag{2.2}
\]

### Lemma 2.1 (COMPLETE RELATOR-COLUMN MAP)

The map \(C_H\) is onto.  Given a finite coefficient record

\[
 z=\sum_j\epsilon_jh_j\nabla_H(r_{i_j}),
 \qquad \epsilon_j\in\{1,-1\},                          \tag{2.3}
\]

the ordered literal SLP

\[
 \boxed{
 \operatorname {Mat}(z)=
 \prod_j^{\longrightarrow}
 \widetilde h_j r_{i_j}^{\epsilon_j}\widetilde h_j^{-1}}
                                                               \tag{2.4}
\]

lies in \(U\) and satisfies

\[
 \boxed{\nabla_H(\operatorname {Mat}(z))=z.}             \tag{2.5}
\]

Coefficient \(2\in k\) is represented by the inverse word.  No search
through words of \(U\) is required.

#### Proof

The classes of all conjugates of the normal generators (2.1) generate
\(U/U'\), and hence generate \(M_H\) over \(k\).  Under (1.6), conjugation
by \(\widetilde h\) sends the class of \(r_i\) to
\(h\nabla_H(r_i)\), proving surjectivity of (2.2).  More explicitly, because
\(r_i\) maps to one in \(H\), the exact Fox conjugation identity gives

\[
 \nabla_H(\widetilde h r_i\widetilde h^{-1})
 =h\nabla_H(r_i).                                       \tag{2.6}
\]

Every factor in (2.4) maps to one, so the Fox product rule is additive on
the whole ordered product; inverse changes the sign.  This proves (2.5).
Normality gives membership in \(U\).  \(\square\)

Thus an independently checked coefficient vector in (2.2) is already a
finite literal-word certificate.  The coefficients may be stored as a DAG;
flattening the possibly long free word is unnecessary.

## 3. The relative-ideal part has an exact-zero commutator compiler

Let \(I\triangleleft k[H]\) be the augmentation ideal.  For \(g\in F\) and
\(u\in U\), use the convention

\[
 [g,u]=gug^{-1}u^{-1}.                                  \tag{3.1}
\]

In \(M_H\),

\[
 \boxed{[g,u]=(\psi(g)-1)[u].}                          \tag{3.2}
\]

The left side is a literal word in \(U\), and its two integer exponent sums
are exactly zero.

### Proposition 3.1 (AUGMENTATION-IDEAL MATERIALIZER)

Every explicitly given element of \(IM_H\) has a literal representative
which is an ordered product of actor commutators (3.1) and their inverses.
Every such representative has exact normalized exponent zero.  More
generally, a coefficient record in \(I^dM_H\) is represented by depth-\(d\)
nested actor commutators, with the outer coefficient acting outermost.

#### Proof

Every \(\lambda\in I\) has the finite expression

\[
 \lambda=\sum_{h\ne1}a_h(h-1),\qquad a_h\in k.          \tag{3.3}
\]

Represent each module element occurring in a finite expression for
\(IM_H\) by Lemma 2.1 and replace each \((h-1)[u]\) by (3.1).  Products and
inverses realize addition and negation in \(M_H\).  A commutator has exact
integer exponent vector zero, so the ordered product does also.  Iterating
(3.2) proves the assertion for \(I^d\).  \(\square\)

This proposition is the noncircular source operation missing from v505.  It
does not declare that an arbitrary target vector is in the image: first a
single source relation-module vector must be produced.

## 4. Naturality through a marked tower

Suppose a marked quotient \(H'\twoheadrightarrow H\) is induced by the same
free group \(F\).  Put \(U'=\ker(F\to H')\), so \(U'\subseteq U\).  Reduction
of group-algebra coefficients and inclusion of kernels give a commutative
square

\[
 \begin{CD}
 U'/[U',U']U'^3 @>{\overline\nabla_{H'}}>>
       \ker D_{1,H'}\\
 @VVV @VVV\\
 U/U'U^3 @>{\overline\nabla_H}>>
       \ker D_{1,H}.
 \end{CD}                                                \tag{4.1}
\]

### Lemma 4.1 (UNIQUE CLASS COMPATIBILITY)

If \((z_n)\) is a compatible family of standard source Fox cycles, then
the classes \(\overline\nabla_{H_n}^{-1}(z_n)\) are compatible.  If each
\(z_n\) is supplied by one compatible finite relator/actor coefficient
record, formulas (2.4) and (3.1) give compatible instruction DAGs.  More
generally, finite nonempty coefficient fibres give one compatible family by
the compact finite-intersection argument.

#### Proof

Naturality of Fox derivatives proves (4.1).  Injectivity in Theorem 1.1
makes the preimage class unique, hence compatible.  A compatible coefficient
record uses the same word constructors and therefore reduces literally.
For the last assertion, impose the word, coefficient, cycle and reduction
equalities through the first \(m\) levels.  A witness at the top of any
finite prefix reduces to all lower levels, so the associated finite cylinder
sets are nested and nonempty.  Compactness of their product gives a point in
their intersection.  \(\square\)

This is compatibility of elementary relation classes and instruction values;
it is not a claim that independently chosen flattened free words are equal.

## 5. Exact replacement for the rejected v505 step

At a finite R07 refinement, the physical evaluator has eleven semilinear
occurrence maps followed by the fixed H1/H2/A.18 aggregation.  Let

\[
 A_n:\ker D_{1,H_n}\longrightarrow L_n                \tag{5.1}
\]

denote its restriction to the *one common standard source cycle module*, if
and only if the actual same-owner square has been authenticated.  No common
action on the eleven target components is asserted.

### Theorem 5.1 (SOURCE-CYCLE MATERIALIZATION CRITERION)

Let \(\epsilon_n\in L_n\) be one physical Taylor or transport remainder.
Suppose a finite certificate supplies a single vector \(z_n\) such that

\[
 \boxed{
 D_{1,H_n}z_n=0,
 \qquad A_nz_n=\epsilon_n.}                              \tag{5.2}
\]

If the required direct source is normalized-zero, suppose in addition that
\(z_n\in IM_{H_n}\), with its coefficient expression retained.  Then
\(\epsilon_n\) has a literal normal-kernel, same-owner preimage; in the
normalized case it has the exact-zero commutator preimage of Proposition
3.1.  Compatible certificates give compatible preimages by Lemma 4.1.

#### Proof

The first equality in (5.2) and Theorem 1.1 put \(z_n\) in the actual
relation module of \(U_n\).  Lemma 2.1 materializes it by one word before
any occurrence specialization.  The authenticated definition (5.1) then
turns the second equality into the required physical equality.  Proposition
3.1 supplies the normalized version, and Lemma 4.1 supplies compatibility.
\(\square\)

The theorem is not the circular instruction used in v505.  V505 introduced
a primitive `Rem_C` whose value was declared to be \(\epsilon_n\).  Here the
producer must emit ordinary two-generator coordinates \(z_n\), pass the
independent Fox boundary equation, express the same coordinates in the
pre-existing relator columns, and replay all eleven physical images.  Each
step can fail independently.

Conversely, Theorem 5.1 does **not** show that a formal eleven-component
remainder possesses such a common \(z_n\).  Finding (or proving a uniform
formula for) that vector is exactly the physical return-even/full-\(P_0\)
image gate left after the relative-dihedral antisymmetrizer.  Applying
Theorem 1.1 separately to eleven occurrence cycles would not solve it.

## 6. Consequence for the current A0/P1/A4 frontier

The canonical P1 cache is intended to provide standard precision-two source
rows together with their Task554 relator/actor ancestry.  Once its actual
replay is accepted, a downstream grade-two MEMBER coefficient vector need
not launch a new word search: substitute its P1 DAG coefficients into
(2.4), or into (3.1) on the relative-ideal part, and replay the resulting one
instruction in all eleven slots.

For the all-depth theorem, the finite actual gate can now be stated without
the rejected formal constructor:

1. construct the common source-cycle \(z\) for each generator remainder;
2. check \(D_1z=0\) and, where required, \(z\in IM_H\);
3. check the same-owner physical equality \(Az=\epsilon\); and
4. retain the relator/actor coefficients and reduction square.

Structural induction and v504 then handle every derived depth.  Step 3 is
still substantive; in particular this note does not turn a value-only
dihedral section into the missing field-outer preimage.

```text
STANDARD SOURCE FOX CYCLE = MOD-3 RELATION MODULE:       PAPER-CLOSED
FINITE CYCLE COEFFICIENTS -> LITERAL NORMAL-KERNEL SLP:  PAPER-CLOSED
I*M SOURCE -> EXACT-ZERO COMMUTATOR SLP:                 PAPER-CLOSED
COMPATIBILITY OF SOURCE CYCLE CLASSES:                   PAPER-CLOSED
V505 FORMAL PRIMITIVE REMAINDER:                         REJECTED / NOT USED
COMMON SOURCE-CYCLE + SAME-OWNER REPLAY => MATERIALIZED: PAPER-CLOSED
ACTUAL P1 SOURCE-CYCLE REPLAY:                           RUNNING
ACTUAL RETURN-EVEN/FULL-P0 SOURCE VECTOR z:              OPEN
ACTUAL SAME-OWNER ELEVEN-OCCURRENCE EQUALITY:            OPEN A4/P1
INITIAL FULL PATH-BEARING A0 MEMBER:                     OPEN
COMPATIBLE R07 LIFT / FAKE / IHARA:                      NOT CLAIMED
verified=false
```

`R07_CROWELL_CYCLE_LITERAL_MATERIALIZER_V516_PAPER_CANDIDATE`

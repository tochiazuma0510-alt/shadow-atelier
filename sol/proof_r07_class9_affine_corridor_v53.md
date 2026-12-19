# R07 class-nine affine corridor v53

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This theorem uses the all-prime pronilpotent point of v46 and the exact
marked-lattice theorem v40/v43.  It is independent of the numerical
class-five producer.  It constructs an integral finite-stage word, not an
all-finite Ihara witness.

Let

$$
q:\widehat F_2\twoheadrightarrow
Q=(G_{36}\times PSL(2,8))\times C_3
\tag{0.1}
$$

be the R07 marked quotient, and let $f_0=f_{07}^{(4)}$ be the exact-marked
base of v11.  Thus

$$
q(f_0)=R07,
\qquad
f_0\text{ satisfies the two hexagons and literal A.18 through degree }4.
\tag{0.2}
$$

Then there is an ordinary finite word $f_{\le9}\in[F_2,F_2]$ such that

$$
\boxed{
q(f_{\le9})=R07
}
\tag{0.3}
$$

and the original two hexagons and printed ordered pentagon hold modulo
degree ten.  Equivalently, R07 has an exact marked relation lift through
nilpotency class nine.  On every finite nilpotent quotient of class at
most nine to which the induced word map descends, that endomorphism is
automatically onto.

The important point is not merely the bound nine.  All degrees $5$ through
$9$ form one **integral affine corridor**.  The first possible nonlinear
interaction between two unfrozen correction variables has degree
$5+5=10$.

## 1. The exact correction group through degree nine

Regard the ordinary free group $F_2$ as dense in its profinite completion,
and put $N=\ker(q|_{F_2})$.  Define

$$
A:=\gamma _5F_2/\gamma _{10}F_2.
\tag{1.1}
$$

Since

$$
[\gamma _5F_2,\gamma _5F_2]\leq\gamma _{10}F_2,
\tag{1.2}
$$

$A$ is a finitely generated torsion-free abelian group: its degree
filtration has the free-abelian Hall layers
$\gamma_rF_2/\gamma_{r+1}F_2$ for $5\le r\le9$.  V40 and v43 give

$$
\operatorname{im}
\left(N\cap\gamma _rF_2\longrightarrow
\gamma _rF_2/\gamma _{r+1}F_2\right)
=\gamma _rF_2/\gamma _{r+1}F_2
\qquad(r\ge3).
\tag{1.3}
$$

Successively lift the degree-$5,6,\ldots,9$ coordinates.  Formula (1.3)
shows by downward correction that

$$
N\cap\gamma _5F_2\longrightarrow A
\quad\text{is onto.}
\tag{1.4}
$$

Choose a basis $a_1,\ldots,a_d$ of $A$ and exact-mark representatives

$$
w_i\in N\cap\gamma _5F_2,
\qquad
w_i\bmod\gamma _{10}F_2=a_i.
\tag{1.5}
$$

For $z=(z_1,\ldots,z_d)\in\mathbf Z^d$ put, in this fixed order,

$$
f(z)=f_0w_1^{z_1}\cdots w_d^{z_d}.
\tag{1.6}
$$

The order is irrelevant modulo $\gamma _{10}$ by (1.2), but fixing it
makes (1.6) an ordinary literal word.  Every $f(z)$ has exact mark R07.

## 2. The affine-window lemma

Let $B$ be the direct sum of the degree-$5$ through degree-$9$ residual
lattices for the two literal hexagons and the ordered five-coface
pentagon.  These are torsion-free finitely generated abelian groups.  For
the free-group hexagon targets this is the Hall basis theorem.  For the
pentagon target $K(0,5)$ it is the integral almost-direct lower-central
splitting proved in v12, Lemma 2.1 and (2.5).

### Lemma 2.1 (AFFINE-CORRIDOR)

There are $b\in B$ and a homomorphism of abelian groups

$$
D:A\longrightarrow B
\tag{2.1}
$$

such that the joint residual of (1.6), modulo degree ten, is exactly

$$
\boxed{\operatorname{Res}_{<10}(f(z))=b+D(z).}
\tag{2.2}
$$

In particular, after bases are chosen, (2.2) is one integer matrix
equation.  It simultaneously includes every earlier kernel gauge; none is
frozen before the higher residuals are imposed.

#### Proof

Every occurrence of the correction word in a hexagon or coface is obtained
by a group homomorphism followed, possibly, by conjugation with a fixed
braid word.  It sends $\gamma _5$ into $\gamma _5$.  Two variable
occurrences therefore have commutator in $\gamma _{10}$:

$$
[\phi(w),\psi(w')]\in\gamma _{10}.
\tag{2.3}
$$

Consequently all variable occurrences commute with one another in the
truncated residual group.  They need not commute with the frozen factors.
Moving a variable occurrence through a frozen factor only applies the
fixed conjugation automorphism of
$\gamma _5/\gamma _{10}$, which is additive.  Thus collecting the printed
ordered relation word separates it into its fixed residual and a product
of fixed automorphic images of the variable class.  The latter is a group
homomorphism $A\to B$ because its values commute by (2.3).  This gives
(2.2) without reordering any two frozen A.18 factors.

Equivalently in filtered Lie language, an individual substituted
$\log f$ depends linearly on the correction.  Every BCH monomial containing
two variable inputs has degree at least $5+5=10$; monomials containing one
variable and any number of frozen degree-three inputs remain linear in
that variable.  This also shows precisely why the affine assertion stops
before degree ten. $\square$

The lemma is an integral group statement.  It does not infer integral Hall
coordinates from a rational BCH calculation.

## 3. The profinite point forces an integral point

V46 supplies one profinite commutator $f_{\rm nil}$ with exact mark R07,
the same jet as $f_0$ through degree four, and zero original-GT residual in
every finite nilpotent quotient.  In the class-nine pronilpotent quotient,
therefore,

$$
f_0^{-1}f_{\rm nil}\in\widehat A.
\tag{3.1}
$$

By (1.4), the chosen exact-mark representatives $w_i$ give a surjection
after profinite completion onto $\widehat A$.  Hence the class of this
difference has coordinates

$$
\widehat z\in\widehat A\cong\widehat{\mathbf Z}^{\,d}.
\tag{3.2}
$$

The product of the $w_i$ with these profinite exponents has exactly the
same class-nine correction coordinate as $f_0^{-1}f_{\rm nil}$.  Relation
evaluation modulo degree ten depends only on that coordinate.  Since the
relations for $f_{\rm nil}$ vanish in every finite nilpotent quotient, and
the residual lattices inject into their profinite completions, (2.2) gives

$$
b+D(\widehat z)=0
\quad\text{in }B\otimes\widehat{\mathbf Z}.
\tag{3.3}
$$

Use the elementary Smith lemma: if an integer matrix equation $Dz=-b$
has a solution in $\widehat{\mathbf Z}^{d}$, then it has a solution in
$\mathbf Z^d$.  Indeed, Smith normal form says that profinite solvability
forces every invariant factor to divide the corresponding integer entry,
and forces every zero-row entry to vanish.

Choose the resulting $z\in\mathbf Z^d$ and set

$$
f_{\le9}:=f(z).
\tag{3.4}
$$

Equations (1.5)--(1.6) give its exact R07 mark, and (2.2) gives all three
literal relations modulo degree ten.  Whenever its word map descends to a
finite nilpotent quotient, it induces the identity on the Frattini
quotient and is therefore onto.  This proves (0.3).

## 4. Relation to the class-five and class-six computations

The class-five matrix $D_5$, its primitive kernel

$$
(2,-4,3,4,1,-2),
\tag{4.1}
$$

and the augmented class-six matrix of v51 are the first two diagonal
blocks of $D$ after a degree-filtered basis is chosen.  A sequential
producer may therefore extract a solution degree by degree only if it
retains every kernel parameter from all earlier blocks.  A block producer
may instead solve the single matrix (2.2).

An independently replayed class-five word remains valuable: it fixes a
small explicit base point and turns the existence theorem into printable
coordinates.  It is not logically needed for the class-nine existence
statement.

## 5. Exact boundary

At degree ten, commutators between two degree-five correction occurrences
can contribute.  The relation system can then be genuinely quadratic in
the retained degree-five gauges, and profinite solvability alone no longer
implies integral solvability.  This note makes no nonlinear Hasse claim
beyond the affine corridor.

More importantly, every quotient used here is nilpotent.  The unresolved
condition for an Ihara witness remains the finite nonnilpotent
$PSL(2,8)$-bearing B4 relation fibre (or the equivalent cofinal local
hypotheses of v50).  Therefore this theorem proves neither a fake
certificate nor an Ihara witness.

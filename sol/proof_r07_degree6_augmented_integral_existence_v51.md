# R07 degree-six augmented integral existence v51

Author: Sol / 2026-08-25

Status: conditional paper-proof candidate; `verified=false`,
`cross_checked=false`.  The condition is the independently replayed
class-five literal prefix stated in (0.2).  The proof does not use the
producer's degree-six coordinates.

Let

$$
q:\widehat F_2\twoheadrightarrow
Q=(G_{36}\times PSL(2,8))\times C_3
\tag{0.1}
$$

be the exact R07 marked quotient.  Assume that the task-162 class-five
word survives its independent literal replay, so that there is an exact
marked prefix

$$
q(f_5)=R07,
\qquad
f_5\text{ satisfies both hexagons and literal A.18 modulo degree }6.
\tag{0.2}
$$

In the frozen degree-five Hall basis, the homogeneous relation map has
rank five on six columns.  Write its primitive kernel generator as

$$
k=(2,-4,3,4,1,-2).
\tag{0.3}
$$

The sign of $k$ is immaterial.  Then there are integers $t$ and
$C_6\in\Lambda_6\cong\mathbf Z^9$ such that, after exact-mark tail
surgery, the word

$$
f_6=f_5\,w_k^t\,w_6(C_6)
\tag{0.4}
$$

has exact R07 mark and satisfies the original two hexagons and literal
ordered pentagon modulo degree seven.  Here $w_k$ is any exact-mark
degree-five word representing $k$, and $w_6(C_6)$ is an exact-mark
degree-six word representing $C_6$.

Thus the degree-six mechanical job is not an obstruction search.  It is
the extraction of an integral point whose existence is already forced by
the all-prime pronilpotent solution v46.  This theorem does not determine
the integers $t,C_6$, and it does not address a nonnilpotent B4 window.

## 1. Exact marked representatives

Put $N=\ker q$ and

$$
\Lambda_r=\gamma_rF_2/\gamma_{r+1}F_2.
\tag{1.1}
$$

V40 and v44 prove

$$
M_r(q):=\operatorname{im}(N\cap\gamma_rF_2\to\Lambda_r)
=\Lambda_r
\qquad(r\ge3).
\tag{1.2}
$$

Equivalently, v43 gives a constructive exactifier: every raw degree-$r$
Hall word can be multiplied by a tail in $\gamma_{r+1}F_2$ so that its
finite mark becomes trivial without changing its degree-$r$ class.

Choose an exact-mark word

$$
w_k\in N\cap\gamma_5F_2
\tag{1.3}
$$

whose degree-five class is (0.3).  Since $k$ lies in the homogeneous
degree-five relation kernel, every

$$
f_t:=f_5w_k^t,
\qquad t\in\mathbf Z,
\tag{1.4}
$$

retains the exact mark and continues to solve all three relations through
degree five.

Likewise, for every $C\in\Lambda_6$ choose

$$
w_6(C)\in N\cap\gamma_6F_2
\tag{1.5}
$$

with degree-six class $C$.  No marked sublattice restriction remains in
degrees five or six.

## 2. The one remaining degree-five gauge enters degree six linearly

Let $J_6$ be the direct sum of the two degree-six hexagon target lattices
and the degree-six literal five-coface target lattice.  Denote the actual
joint residual of $f_t$ by

$$
\beta_6(t)\in J_6.
\tag{2.1}
$$

### Lemma 2.1 (one-degree affine gauge)

There is a fixed $\delta_6\in J_6$ such that

$$
\boxed{\beta_6(t)=\beta_6(0)+t\delta_6
\qquad(t\in\mathbf Z).}
\tag{2.2}
$$

#### Proof

Work in the relevant nilpotent braid quotients modulo degree seven.  Every
occurrence of $w_k$ starts in degree five.  Products or commutators of two
such occurrences start in degree ten.  A commutator with the degree-three
part of the already fixed GT word starts in degree eight.  Neither can
contribute in degree six.

Conjugation by the fixed degree-one braid generators does contribute to
degree six, but it acts linearly on the two consecutive associated-graded
classes.  The degree-five contribution of inserting $w_k^t$ is
$t\mathcal D_5(k)=0$.  What remains in degree six is therefore the sum of
$t$ identical first variations, including the intrinsic degree-six class
of the chosen exactifier tail of $w_k$.  This is (2.2).  The argument uses
the printed order of all five A.18 factors and makes no commutative
reordering of those factors. $\square$

By continuity, (2.2) also holds for $t\in\widehat{\mathbf Z}$ after
completion: the ordinary integers are dense and all word maps involved
are continuous.

Let

$$
\mathcal D_6:\Lambda_6\longrightarrow J_6
\tag{2.3}
$$

be the homogeneous degree-six relation map.  Multiplication by (1.5)
changes (2.1) by $\mathcal D_6(C)$.  Consequently the exact class-six
problem is the single augmented integral equation

$$
\boxed{
\delta_6t+\mathcal D_6(C)=-\beta_6(0),
\qquad (t,C)\in\mathbf Z\oplus\mathbf Z^9.}
\tag{2.4}
$$

This is the reason a computation which freezes the displayed class-five
coefficient vector too early can report a spurious degree-six obstruction:
the kernel gauge $t$ is part of the genuine lifting variable.

## 3. A local-to-integral lemma for integer matrices

### Lemma 3.1 (profinite integral descent)

Let $A$ be an integer matrix and $b$ an integer column.  If

$$
Az=b
\tag{3.1}
$$

has a solution $z\in\widehat{\mathbf Z}^{\,n}$, then it has a solution
$z\in\mathbf Z^n$.

#### Proof

Take Smith normal form $UAV=\operatorname{diag}(d_1,\ldots,d_s,0,\ldots,0)$
with $U,V$ unimodular.  Put $b'=Ub$.  Solvability in every $\mathbf Z_p$
forces every zero-row coordinate of $b'$ to vanish and forces

$$
v_p(b'_i)\ge v_p(d_i)
\qquad\text{for every prime }p\text{ and }i\le s.
\tag{3.2}
$$

Hence $d_i\mid b'_i$ in $\mathbf Z$.  Solving the diagonal system and
then applying $V$ gives an integral solution. $\square$

Equivalently, finitely generated abelian groups inject into their
profinite completions; there is no extra integer-matrix solution visible
only adelically.

## 4. Supply of a profinite solution from v46

V46 constructs one profinite commutator $f_{\rm nil}$ with

$$
q(f_{\rm nil})=R07
\tag{4.1}
$$

which satisfies the original GT equations in every finite nilpotent
quotient and agrees with the fixed marked base through degree four.  Its
degree-five correction is therefore a solution of the same literal
degree-five affine equation as (0.2).

The integral degree-five map has rank five and primitive rank-one kernel
$\mathbf Zk$.  After completion its kernel is
$\widehat{\mathbf Z}k$.  Since $f_5$ is one integral solution, the
degree-five coordinate of $f_{\rm nil}$ has the form

$$
C_5+\widehat t\,k,
\qquad \widehat t\in\widehat{\mathbf Z}.
\tag{4.2}
$$

The degree-six coordinate of the difference supplies some
$\widehat C_6\in\widehat{\mathbf Z}^{\,9}$.  Because $f_{\rm nil}$ is an
exact nilpotent GT solution, Lemma 2.1 gives

$$
\delta_6\widehat t+
\mathcal D_6(\widehat C_6)=-\beta_6(0)
\quad\text{in }J_6\otimes\widehat{\mathbf Z}.
\tag{4.3}
$$

Apply Lemma 3.1 to the augmented matrix

$$
[\,\delta_6\mid\mathcal D_6\,].
\tag{4.4}
$$

It yields an integer pair $(t,C_6)$ satisfying (2.4).  Exactify the two
source words as in Section 1.  Equation (2.4) then proves that (0.4)
solves all literal relations modulo degree seven, while both correction
words lie in $N$ and hence preserve R07.  This proves the theorem.

The induced endomorphism has identity action on abelianization.  On every
finite nilpotent quotient this makes it onto (equivalently, it is onto on
each Frattini quotient), so the nilpotent side gate is preserved as well.

## 5. Computational contract and boundary

The extraction job should therefore compute, in genuine integral Hall
coordinates,

1. $\beta_6(0)$ from the direct literal relations of the frozen $f_5$;
2. $\delta_6=\beta_6(1)-\beta_6(0)$ using one exact-mark representative
   of the kernel word $w_k$;
3. the homogeneous matrix $\mathcal D_6$;
4. one Smith solution of the augmented equation (2.4);
5. a direct group-level replay of the resulting word.

Failure to find the promised integer point is an integrity failure in the
coordinates, exactifier, or relation order, not a negative obstruction
verdict, provided the class-five premise (0.2) and v46 inputs remain in
force.

The proof is special to the next degree: it uses that the only earlier
gauge begins in degree five, so quadratic self-interactions start above
degree six.  It does not assert an integer Hasse principle for arbitrary
nonlinear higher-degree systems.  It also lives entirely in the
pronilpotent axis.  No all-finite cofinal lift, fake certificate, or Ihara
witness is asserted.

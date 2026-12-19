# Relative primary power interpolation v56

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This is the explicit form of the coprime gluing mechanism behind v55.  It
applies to arbitrary finite relation-complete $p$-group windows over one
fixed, possibly nonnilpotent, coarse quotient.

## 1. The explicit finite-word theorem

Let $F$ be a group and let

$$
\alpha:F\longrightarrow A
\tag{1.1}
$$

be a fixed coarse quotient map.  The group $A$ need not be soluble or
nilpotent.  For distinct primes $p\in P$, let

$$
\Phi_p:F\longrightarrow E_p
\tag{1.2}
$$

be homomorphisms to finite $p$-groups.  Fix $g\in A$ and $t_p\in E_p$.
Assume that for each $p$ one has an explicit word $w_p\in F$ satisfying

$$
\alpha(w_p)=g,
\qquad
\Phi_p(w_p)=t_p.
\tag{1.3}
$$

Then one can construct, using only multiplication, inversion, integer
powers and ordinary Chinese remaindering, one explicit word $W_P\in F$
such that

$$
\boxed{
\alpha(W_P)=g,
\qquad
\Phi_p(W_P)=t_p\quad(p\in P).}
\tag{1.4}
$$

No commutativity of $F$, of $A$, or of the correction words is assumed.

### Construction

Order the primes as $p_1,\ldots,p_r$ and put $W_1=w_{p_1}$.  Suppose
$W_{j-1}$ has been constructed.  Set

$$
d_j=W_{j-1}^{-1}w_{p_j}\in\ker\alpha.
\tag{1.5}
$$

Let

$$
M_{j-1}=\operatorname{lcm}_{i<j}\exp(E_{p_i}),
\qquad
n_j=\exp(E_{p_j}).
\tag{1.6}
$$

These two integers are coprime.  Choose any integer $a_j$ satisfying

$$
a_j\equiv0\pmod {M_{j-1}},
\qquad
a_j\equiv1\pmod {n_j},
\tag{1.7}
$$

and define

$$
\boxed{W_j=W_{j-1}d_j^{a_j}.}
\tag{1.8}
$$

The balanced representative of the CRT class may be used to shorten the
printed word; negative exponents are allowed.

### Proof

Equation (1.5) gives $\alpha(d_j)=1$, so (1.8) retains the exact coarse
mark $g$.  For $i<j$, the first congruence in (1.7) gives

$$
\Phi_{p_i}(d_j)^{a_j}=1,
$$

and therefore $\Phi_{p_i}(W_j)=\Phi_{p_i}(W_{j-1})=t_{p_i}$.  For the
new prime, the second congruence gives

$$
\begin{aligned}
\Phi_{p_j}(W_j)
 &=\Phi_{p_j}(W_{j-1})\Phi_{p_j}(d_j)^{a_j}\\
 &=\Phi_{p_j}(W_{j-1})\Phi_{p_j}(d_j)\\
 &=\Phi_{p_j}(w_{p_j})=t_{p_j}.
\end{aligned}
\tag{1.9}
$$

Induction proves (1.4).  Notice that only powers of the single discrepancy
$d_j$ occur at step $j$; distinct corrections are never commuted past one
another. $\square$

For two primes this is the particularly transparent formula

$$
\boxed{
W_{p,q}=w_p\bigl(w_p^{-1}w_q\bigr)^a,
\qquad
a\equiv0\pmod{\exp E_p},
\quad
a\equiv1\pmod{\exp E_q}.}
\tag{1.10}
$$

This is a word-level formula, not merely an existence argument via a
subdirect product.

## 2. Relation-complete encoding

A nonlinear ordered relation must not itself be treated as a homomorphism.
Instead, put every primitive occurrence of the variable word into the key.
For example, a literal R07 canary uses a product of homomorphisms of the
form

$$
w\longmapsto w(a,b).
\tag{2.1}
$$

The relation-complete $p$-key contains:

1. the source value of $w$ in the marked $p$-quotient;
2. the values under theta and tau when these are not already determined by
   the source value;
3. all five ordered PB4 coface values;
4. any further primitive word occurrence used by a side predicate.

Their product is a homomorphism $\Phi_p$ to a finite $p$-group.  Equality
of this whole tuple forces equality of the printed noncommutative relation
word, with no factor reordering.  Encoding only the source value is
insufficient; this is the correction made in v55 to v54.

The onto and charming gates are not polynomial residual coordinates.
They are preserved when the assembled source value is the same as the
local positive value and the joint source image has the required derived
and product structure.  Those finite group assertions must be proved
separately, as they are for the frozen row-36 $p=2,3$ canaries.

## 3. Cofinal consequence over a fixed coarse factor

Suppose now that, for every prime $p$, one has one coherent relative
$p$-local element $w_p\in\widehat F$ over the same coarse value $g$,
satisfying every $p$-primary relation-complete finite window.  For any
finite collection of windows, only finitely many primes occur.  The product
of $A$ with the finitely many selected targets is finite.  For each
occurring $p$, density of $F$ in $\widehat F$ supplies an ordinary word
having the same selected images as $w_p$.  Apply Section 1 to those
ordinary representatives.  Thus every finite collection of the closed conditions

$$
\alpha(w)=g,\qquad \Phi_{p,L}(w)=t_{p,L}
\tag{3.1}
$$

has a solution in the profinite completion of $F$.

Compactness then gives one profinite word satisfying all conditions (3.1)
simultaneously.  Equivalently, on a nested finite ladder one may print a
finite word at each rung by (1.8); all printed words have the prescribed
same value on every earlier registered quotient, even though their literal
spellings need not be prefixes of one another.

This removes a genuine compatibility problem: prime-local words over a
common nonnilpotent head do not need to be guessed so that their spellings
match.  Their discrepancies lie in $\ker\alpha$, and the CRT powers make
the required primary coordinates orthogonal while retaining the head
exactly.

## 4. Application and exact boundary for R07

For v55 take

$$
E_p=Q_p\times Q_{4,p}^{5},
\tag{4.1}
$$

with the source and five coface maps.  If $w_2$ and $w_3$ are the frozen
words from `P2R00004` and `P3R00023`, put

$$
d=w_2^{-1}w_3.
\tag{4.2}
$$

After computing the two finite orders

$$
o_2=|\langle\Phi_2(d)\rangle|,
\qquad
o_3=|\langle\Phi_3(d)\rangle|,
\tag{4.3}
$$

one may use the sharper congruences

$$
a\equiv0\pmod{o_2},
\qquad
a\equiv1\pmod{o_3}
\tag{4.4}
$$

instead of the full group exponents.  The concrete combined word is then

$$
\boxed{w_{23}=w_2d^a.}
\tag{4.5}
$$

This turns the next mechanical task into two element-order computations
and one direct replay, not a search through the product group.

The theorem also explains exactly how far the relative-dihedral method can
be made uniform.  Every relative layer whose complete new evaluation
kernel is nilpotent splits into its primary factors and is assembled by
(1.8).  Repeated refinements at the same prime are supplied coherently by
the pro-$p$ lift before CRT assembly.

What remains outside this theorem is a relative kernel with a nonabelian
simple section, in particular an active $PSL(2,8)^t$ strip, or a finite
window for which the five coface maps have not been shown to descend.
Power interpolation cannot separate two such same-prime/non-primary
constraints.  Those are precisely the nonnilpotent B4 component and typing
gates treated in v48--v52.  Hence v56 substantially enlarges the explicit
lift, but by itself declares neither a fake certificate nor an Ihara
witness.

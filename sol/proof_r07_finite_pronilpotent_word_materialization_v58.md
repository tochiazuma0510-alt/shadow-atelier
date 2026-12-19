# R07 finite pronilpotent word materialization v58

Author: Sol / 2026-08-25

Status: paper-proof consequence of v46; `verified=false`,
`cross_checked=false`.  This note separates two meanings of an explicit
lift: a compatible word value at every finite rung, versus one discrete word
solving an infinite torsion-free nilpotent quotient.

Let $f_{\rm nil}\in[\widehat F_2,\widehat F_2]$ be the v46 element.  It has
exact R07 mark in

$$
q:\widehat F_2\twoheadrightarrow
Q=(G_{36}\times PSL(2,8))\times C_3
\tag{0.1}
$$

and satisfies the two original hexagons, the printed ordered pentagon, and
the nilpotent side gate in every finite nilpotent quotient.

Then every finite collection of such nilpotent windows has an ordinary
finite signed commutator word which realizes exactly the same complete
tuple of values as $f_{\rm nil}$.  Along a nested cofinal list of finite
nilpotent windows these words give a compatible explicit lift at every
rung.

## 1. Finite tuple materialization

Fix finitely many finite nilpotent source and relation targets.  Include in
one map every primitive evaluation needed by the printed formulas: the
source value, theta/tau occurrences, and all five ordered coface values.
Together with the exact mark (0.1), this gives a continuous map

$$
\Psi:\widehat F_2\longrightarrow J
\tag{1.1}
$$

to a finite group $J$, namely the actual image in the product of the
registered targets.

### Lemma 1.1 (FINITE-WORD-MATERIALIZE)

There is an ordinary word $w_J\in[F_2,F_2]$ such that

$$
\boxed{\Psi(w_J)=\Psi(f_{\rm nil}).}
\tag{1.2}
$$

#### Proof

The ordinary free group $F_2$ is dense in $\widehat F_2$.  Since $J$ is
finite and discrete, the image of $F_2$ under $\Psi$ is the whole image of
$\widehat F_2$.  Thus some ordinary word has the value in (1.2).

Moreover $f_{\rm nil}$ lies in the closed commutator subgroup, so its image
lies in $J'$.  The image of $[F_2,F_2]$ under the epimorphism
$F_2\twoheadrightarrow J$ is exactly $J'$.  Hence the representative can
be chosen in $[F_2,F_2]$. $\square$

Because every primitive occurrence has been included in $\Psi$, equation
(1.2) preserves the noncommutative printed order rather than only the final
residual.  It also preserves the exact R07 mark.  Charming follows from the
commutator choice.  The finite nilpotent onto gate depends only on the same
source coordinates and is therefore preserved.

## 2. Compatible representatives on a cofinal finite ladder

Let

$$
J_1\longleftarrow J_2\longleftarrow J_3\longleftarrow\cdots
\tag{2.1}
$$

be nested joint finite relation-key images, each containing $Q$ and all
earlier registered coordinates.  Apply Lemma 1.1 to the cumulative map
$\Psi_n:\widehat F_2\to J_n$ and choose

$$
w_n\in[F_2,F_2],
\qquad
\Psi_n(w_n)=\Psi_n(f_{\rm nil}).
\tag{2.2}
$$

For $m\le n$, reduction of (2.2) to $J_m$ gives

$$
\Psi_m(w_n)=\Psi_m(f_{\rm nil})=\Psi_m(w_m).
\tag{2.3}
$$

Thus the word values are automatically compatible at every earlier rung.
The literal spellings of $w_n$ need not be prefixes, and no greedy choice
of spelling is required.

This is constructive: enumerate the finite Cayley graph of $J_n$ using the
two marked generators and retain predecessor edges.  A path to
$\Psi_n(f_{\rm nil})$ prints a signed source word.  If a commutator spelling
is required directly, perform the same construction in $J_n'$ using images
of a finite commutator generating list.  Large Cayley materializations are
mechanical GHA jobs, not new mathematical searches.

## 3. Relation to v53 and the exact boundary

V58 is stronger than a bounded-degree statement in one direction and
weaker in another.

- It works at every **finite** nilpotent window and gives compatible exact
  word values on an arbitrary finite cofinal ladder.
- It does not give one ordinary discrete word which is already an identity
  in the infinite torsion-free quotient $F_2/\gamma_{n+1}F_2$.

V53 supplies the latter stronger integral statement through class nine.
Beyond degree nine the integral residual equations can be nonlinear, so
density in a profinite completion cannot be used to assert an integral
solution in the infinite torsion-free quotient.

Most importantly, v46 controls nilpotent relation evaluators.  Lemma 1.1
cannot insert an unproved nonnilpotent $PSL(2,8)$-bearing B4 relation value
into $\Psi$: density materializes a value already known to exist; it does
not manufacture the missing value.  Therefore v58 completes the uniform
explicit-word interpretation on the pronilpotent axis but does not close
the nonnilpotent B4 component, a fake certificate, or an Ihara witness.

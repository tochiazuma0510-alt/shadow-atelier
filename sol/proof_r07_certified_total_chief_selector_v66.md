# R07 certified total chief selector v66

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This note proves a total finite-stage **decision selector**.  At every typed
coupled chief step it returns either the next literal correction or a complete
finite obstruction for that prefix.  It does not assert that the obstruction
branch never occurs, and therefore does not yet prove the 972 witness.

## 1. Typed row-9 correction domain

Use the accumulated row-9-marked evaluation ladder of v64--v65.  Thus

$$
\Psi_n^{(9)}:\widehat F_2\twoheadrightarrow H_n^{(9)},
\qquad U_n^{(9)}=\ker\Psi_n^{(9)},
\tag{1.1}
$$

the kernels are nested, and the quotient between consecutive joint images is

$$
\pi_{n+1,n}:H_{n+1}^{(9)}\twoheadrightarrow H_n^{(9)}.
\tag{1.2}
$$

The joint image is required to contain every evaluation used by the two
hexagons, the ordered five-coface pentagon, descent, charming, onto, and the
row-9 mark at level $n$.  The complete value domain for a correction which is
invisible through the preceding level is therefore

$$
\boxed{
D_{n+1,n}^{(9)}
=\Psi_{n+1}^{(9)}(U_n^{(9)})
=\ker\pi_{n+1,n}.}
\tag{1.3}
$$

It is essential that (1.3), rather than only a formation residual or a
coordinatewise product of coface kernels, be used.  This keeps the common-word
condition and includes every legal row-9-preserving correction.

Fix signed-word shortlex on $F_2$.  By v64, every
$d\in D_{n+1,n}^{(9)}$ has a shortlex-least representative

$$
\omega_n(d)\in F_2\cap U_n^{(9)},
\qquad \Psi_{n+1}^{(9)}(\omega_n(d))=d.
\tag{1.4}
$$

Order the finite domain by these representatives:

$$
D_{n+1,n}^{(9)}=\{d_1<d_2<\cdots<d_N\}.
\tag{1.5}
$$

Let $f$ be an admissible row-9 prefix through level $n$.  Define
$P_{n+1}(f,d_i)\in\{0,1\}$ by literal evaluation of all level-$n+1$ gates on
$f\omega_n(d_i)$.  Since the joint image contains every required evaluation,
this bit depends only on the displayed finite data.

## 2. A closed finite formula

Write

$$
p_i=P_{n+1}(f,d_i),
\qquad
s_i=p_i\prod_{j<i}(1-p_j),
\qquad
\delta=\prod_{i=1}^{N}(1-p_i).
\tag{2.1}
$$

Exactly one $s_i$ equals one when a correction exists: it is the first
passing index.  If no correction exists, every $s_i$ is zero and
$\delta=1$.  Hence the literal word

$$
\boxed{
\kappa_{n+1}^{\rm fin}(f)
=\prod_{i=1}^{N}\omega_n(d_i)^{s_i}}
\tag{2.2}
$$

is the shortlex-first passing correction whenever $\delta=0$.  Only one
factor in (2.2) is nontrivial, so no commutativity is being assumed.

Define the certified selector

$$
\operatorname{CSel}_{n+1}(f)=
\begin{cases}
(\mathsf{CORRECTION},\kappa_{n+1}^{\rm fin}(f)),&\delta=0,\\
(\mathsf{OBSTRUCTION},\mathcal O_{n+1}(f)),&\delta=1.
\end{cases}
\tag{2.3}
$$

Here $\mathcal O_{n+1}(f)$ contains:

1. pins for the typed map (1.2), the complete kernel (1.3), and the ordering
   (1.5);
2. a coverage/uniqueness certificate for all $N$ values;
3. for every $d_i$, the first failed literal gate and the exact finite
   evaluation witnessing that failure;
4. a digest of the complete pass-bit vector $(p_1,\ldots,p_N)$.

An independent replay of these data proves that the correction fibre of this
particular prefix is empty.  A restricted-lane failure is not accepted as
$\mathcal O_{n+1}(f)$.

### Theorem 2.1 (CERTIFIED-TOTAL-CHIEF-SELECTOR)

For every finite typed row-9 coupled chief step and every admissible prefix
$f$ through its coarse level, (2.3) terminates and returns exactly one of the
following:

1. a literal word in $F_2\cap U_n^{(9)}$ which extends $f$ through the next
   level; or
2. a complete finite certificate that no row-9-preserving correction of $f$
   exists in the full domain (1.3).

In particular the selector has no mathematical `UNKNOWN` outcome at a fixed
finite step.

#### Proof

The group $D_{n+1,n}^{(9)}$ is finite, and (1.4) is obtained by a terminating
breadth-first enumeration in the finite joint image.  Every predicate in
$P_{n+1}$ is a finite group equality or a finite side-gate computation.
Therefore all $p_i$ are decidable and (2.1)--(2.3) terminate.

If $\delta=0$, let $r$ be the least index with $p_r=1$.  Then $s_r=1$ and
$s_i=0$ for $i\ne r$, so (2.2) equals $\omega_n(d_r)$.  Equations
(1.3)--(1.4) show that it preserves the old prefix and row 9; $p_r=1$ proves
all new gates.

If $\delta=1$, every $p_i$ is zero.  The coverage certificate says that the
list contains every element of the full legal domain, and each failure record
shows why its element is not a correction.  Thus no legal correction exists.
$\square$

The adjective `closed` in this theorem is literal in the finite-stage sense:
(2.1)--(2.3) are one uniform formula for every chief type.  The size $N$ may
be large, so this is not a claim of polynomial complexity.

## 3. Efficient chief-type realizations

Formula (2.3) is the semantic fallback.  It can be evaluated without scanning
the whole domain on types for which earlier notes give elimination formulas.
The accelerated procedure must nevertheless have exactly the same solution
set as (1.3).

1. **Abelian chief layer.**  Assemble the full coupled affine system
   $Mc=b$ over the appropriate finite field or primary ring.  Canonical
   RREF/Smith reduction returns the first solution with free coordinates
   fixed by the registered order.  Inconsistency returns a dual row
   $\lambda M=0$, $\lambda b\ne0$.
2. **$PSL(2,8)^t$ strip.**  Apply the v52 leaf eliminations, then the
   v57--v59 torus/holonomy trials and Smith solve.  If a residual core remains,
   enumerate that complete core.  Failure is promoted only after coverage of
   the whole core and authentication back into (1.3).
3. **Another nonabelian simple type.**  Use the exact multiplication table to
   solve the full coupled CSP, with shortlex tie-breaking.  Exhaustive CSP
   failure supplies the obstruction branch of (2.3).
4. **Mixed or multiply supported layer.**  Retain every joint constraint.
   Independent choices in the five cofaces are forbidden; elimination or
   enumeration is performed inside the single common-word image (1.3).

Thus an efficient implementation may be casewise, while its correctness is
measured against the one universal selector (2.3).

## 4. Why `always a correction` is a different theorem

Theorem 2.1 always returns an **answer**, not necessarily a correction.  Put

$$
Z_{n+1}^{(9)}(f)
=\{d\in D_{n+1,n}^{(9)}:P_{n+1}(f,d)=1\}.
\tag{4.1}
$$

The stronger correction-only claim is precisely

$$
\boxed{Z_{n+1}^{(9)}(f)\ne\varnothing.}
\tag{4.2}
$$

For an arbitrary locally admissible prefix, (4.2) need not hold: a finite
tree can have an infinite branch and also have dead side branches.  Therefore
choosing the first locally passing child and demanding that it extend forever
is not justified by compactness.

Let $V_n^{(9)}$ be the complete finite frontier of row-9 states compatible
from the seed level, and define the live kernel

$$
L_n^{(9)}=
\{f\in V_n^{(9)}:\text{$f$ has descendants at every finite later depth}\}.
\tag{4.3}
$$

Finite branching proves that every $f\in L_n^{(9)}$ has a child in
$L_{n+1}^{(9)}$: otherwise its finitely many children would all have bounded
heights, and their maximum would bound the height of $f$.  Consequently

$$
\kappa_{n+1}^{\rm live}(f)
=\text{the first correction whose child lies in }L_{n+1}^{(9)}
\tag{4.4}
$$

is a mathematically canonical correction-only selector on the live kernel.
But membership in (4.3) quantifies over every future depth.  Formula (4.4) is
not yet a finite effective construction.

What the relative-dihedral programme still needs is an effectively
recognizable safe class

$$
\varnothing\ne E_n^{(9)}\subseteq L_n^{(9)}
\tag{4.5}
$$

and a locally computable branch of (2.3) satisfying

$$
f\in E_n^{(9)}
\Longrightarrow
f\kappa_{n+1}(f)\in E_{n+1}^{(9)}.
\tag{4.6}
$$

Equations (4.5)--(4.6), not mere finite decidability, are the missing
correction-only totality theorem.

## 5. Complete-frontier consequence

Even without (4.5), the following uniform procedure is complete:

$$
V_{n+1}^{(9)}
=\{f\omega_n(d):f\in V_n^{(9)},\ d\in D_{n+1,n}^{(9)},\
P_{n+1}(f,d)=1\}.
\tag{5.1}
$$

- If (5.1) is empty, the union of the per-prefix certificates in (2.3) is a
  complete obstruction for that exact finite typed window.
- If the finite frontier is nonempty at every depth, Koenig compactness gives
  a compatible infinite branch.  V65 then turns its nested corrections into
  a profinite GT element retaining row 9.
- A STOP for one prefix kills only that prefix.  It is not evidence that the
  entire row-9 frontier is empty.

Thus the uniform finite finder and its negative certificates are complete.
The remaining existence issue is whether the row-9 frontier survives all
depths.  The stronger effective, backtracking-free conclusion additionally
requires a recognizable nonempty safe class (4.5).

## 6. Boundary and relation to the 972 witness

This note establishes the total finite decision selector requested for all
coupled chief types.  It does **not** establish a selector which returns a
correction on every arbitrary prefix, nor does it establish survival of the
row-9 frontier at every cofinal depth.  Hence it makes no new fake/witness
declaration.

The K2 total-fibre candidate reporting support on only 108 roofs is not used
here.  Its typing and generator convention are under independent audit.  The
selector theorem depends only on a correctly typed finite joint image at each
stage and remains valid whether that candidate is confirmed or refuted.

## 7. Sources

- `sol/proof_r07_uniform_nested_correction_product_v64.md`.
- `sol/proof_r07_roof_marked_uniform_selector_v65.md`.
- `sol/proof_relative_formation_residual_exact_correction_domain_v37.md`.
- `sol/proof_r07_psl_strip_leaf_elimination_v52.md`.
- `sol/proof_r07_sylow3_torus_linearization_v57.md`.
- `sol/proof_r07_sylow3_torus_holonomy_v59.md`.

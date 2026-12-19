# R07 characteristic-three PSL diagonal-strip elimination (v79)

Date: 2026-08-25

Status: paper proof.  This note proves an unconditional representation-
theoretic elimination theorem for the pure diagonal
\(PSL(2,8)\)-strip lane.  It does not assert that every future R07 block is
of this lane, and it does not declare an Ihara witness.

## 0. Purpose and result

V70 and v77 left two abstract return-even possibilities in characteristic
three:

\[
 J_7\text{ with trivial head},\qquad
 J_8\text{ with sign head}.
\tag{0.1}
\]

Those possibilities occur for arbitrary \(D_{18}\)-modules, as the v78
countermodels show.  They do **not** occur in the same way on the actual
simple \(3\)-modular modules of

\[
 S=PSL(2,8),
\tag{0.2}
\]

nor on tensor powers obtained from a pure diagonal \(S\)-strip.  The main
conclusion is

\[
 \boxed{K^+(V)=0}
\tag{0.3}
\]

for every irreducible pure-diagonal-strip module \(V\) described in
Theorem 4.1 below.  Here

\[
 K^+(V)=
 \ker\!\left(H^2(C_9,V)\longrightarrow H^2(C_3,V)\right)^{s}
\tag{0.4}
\]

and \(s\) is the return reflection.  Thus the return midpoint kills the
entire ordinary relative obstruction on this lane; no block-by-block
head-sign receipt is needed there.

The proof is not a finite census.  It uses the official characteristic-three
module roster only to identify the simple \(S\)-modules; the return and
tensor assertions are proved below from the nine-point permutation module
and the stable Green ring of \(D_{18}\).

## 1. The dihedral indecomposables and the relative line

Put

\[
 k=\mathbf F_3,\qquad
 P=\langle g\rangle\cong C_9,\qquad
 H=\langle g^3\rangle\cong C_3,
\tag{1.1}
\]

and

\[
 D=P\rtimes\langle s\rangle,
 \qquad s^2=1,\qquad sgs=g^{-1}.
\tag{1.2}
\]

Write \(J=g-1\).  For \(1\leq \ell\leq9\) and
\(\varepsilon\in\{+1,-1\}\), let \(J_\ell^\varepsilon\) denote the
standard \(kD\)-module whose underlying \(kP\)-module is

\[
 k[J]/(J^\ell)
\tag{1.3}
\]

and on which

\[
 s f(J)=\varepsilon f\!\left((1+J)^{-1}-1\right).
\tag{1.4}
\]

Thus \(s\) has sign \(\varepsilon\) on the head.  V70 gives

\[
 K(M):=
 \ker\!\left(H^2(P,M)\longrightarrow H^2(H,M)\right)
 =\frac{\ker J\cap J^6M}{J^8M}.
\tag{1.5}
\]

For one indecomposable, \(K(J_\ell^\varepsilon)\) is nonzero only for
\(\ell=7,8\).  V77 gives the return sign on its one-dimensional relative
line:

\[
 s|_{K(J_\ell^\varepsilon)}
   =\varepsilon(-1)^{\ell-1}.
\tag{1.6}
\]

In particular

\[
 K^+(J_7^-)=0,
 \qquad K(J_9^\varepsilon)=0.
\tag{1.7}
\]

## 2. The actual seven- and twenty-seven-dimensional modules

Let \(\Omega=\mathbf P^1(\mathbf F_8)\), so \(|\Omega|=9\), and put

\[
 M=k[\Omega],\qquad
 A=\ker(M\xrightarrow{\rm sum}k),\qquad
 T=k\!\left(\sum_{\omega\in\Omega}\omega\right).
\tag{2.1}
\]

Because \(9=0\) in \(k\), one has \(T\leq A\).  The permutation heart is

\[
 W=A/T,
 \qquad \dim_kW=7.
\tag{2.2}
\]

The characteristic-three decomposition table of \(L_2(8)\), together
with the ATLAS representation record, identifies \(W\) with the absolutely
irreducible seven-dimensional module.  The remaining nontrivial simple
modules over an algebraic closure are three defect-zero modules of
dimension nine.  Over \(\mathbf F_3\) those three form the irreducible
twenty-seven-dimensional module.  For \(L_2(8):3\), the simple
\(\mathbf F_3\)-modules have dimensions \(1,7,27\), with the
twenty-seven-dimensional module in a defect-zero block.

Choose a nonsplit torus \(P=C_9\leq S\).  It acts regularly on \(\Omega\),
so

\[
 M|_P\cong kP=J_9,
 \quad A=JM,
 \quad T=J^8M,
 \quad W|_P\cong J/J^8\cong J_7.
\tag{2.3}
\]

Choose the reflection \(s\in N_S(P)=D_{18}\).  Modulo \(J^2M\),

\[
 sJs^{-1}=g^{-1}-1\equiv-J\pmod{J^2}.
\tag{2.4}
\]

Hence \(s\) acts by \(-1\) on the head \(J/J^2\), and therefore

\[
\boxed{W|_D\cong J_7^-.}
\tag{2.5}
\]

The same conclusion holds for an order-nine subgroup of \(S:3\) not
contained in \(S\).  An order-nine permutation of the nine-point set is a
nine-cycle, so (2.3)--(2.5) apply verbatim.  Its normalizer is the ATLAS
subgroup \(9:6\), whose involution induces inversion; multiplying that
involution by a power of \(g\) does not change its action on \(J/J^2\).

This also follows directly from the official Brauer-homomorphism table:
the \(P\)-fixed line of the seven-dimensional module is the nontrivial
one-dimensional module for \(N_S(P)/P\cong C_2\).

### Proposition 2.1 (SINGLE-PSL-FACTOR)

Let \(V\) be a simple \(\mathbf F_3S\)-module, or a simple
\(\mathbf F_3[S:3]\)-module, and let \(P\) be any displayed order-nine
subgroup having a return reflection \(s\).  Then

\[
 \boxed{K^+(V)=0.}
\tag{2.6}
\]

#### Proof

For the trivial module, \(J^6V=0\), so (1.5) is zero.  For the
seven-dimensional module, (2.5) and (1.7) give the claim.

Every defect-zero module is projective.  Restriction of a projective
module to \(P\) remains projective, because \(kS\) and \(k[S:3]\) are
free as right \(kP\)-modules.  A projective \(kP\)-module is free, hence a
sum of \(J_9\)'s, and (1.7) applies.  In particular the
twenty-seven-dimensional module restricts to three copies of \(J_9\).
\(\square\)

The point of Proposition 2.1 is stronger than a dimension count.  The
abstract even \(J_7^+\) countermodel of v78 is not the seven-dimensional
\(PSL(2,8)\)-module: the latter is canonically \(J_7^-\).

## 3. Tensor powers of the permutation heart

A diagonal copy of \(S\) in a direct power produces tensor products of
simple modules.  It is therefore not enough to treat one copy of \(W\).
This section proves that every tensor power is still return-even safe.

Put

\[
 B=J_2^-.
\tag{3.1}
\]

The projective cover calculation in \(kD\) gives, for
\(1\leq\ell\leq8\),

\[
 \boxed{\Omega(J_\ell^\varepsilon)
       =J_{9-\ell}^{\,\varepsilon(-1)^\ell}}
 \quad\text{in the stable category.}
\tag{3.2}
\]

Indeed, quotient \(J_9^\varepsilon\) by \(J^\ell\).  The kernel has head
\(J^\ell\), on which the reflection sign is
\(\varepsilon(-1)^\ell\).  In particular

\[
 \Omega^2(J_\ell^\varepsilon)=J_\ell^{-\varepsilon},
 \qquad W=J_7^-=\Omega(B).
\tag{3.3}
\]

The following three elementary tensor rules are sufficient:

\[
\begin{aligned}
 B\otimes J_1^\varepsilon
   &\cong J_2^{-\varepsilon},\\
 B\otimes J_2^\varepsilon
   &\cong J_1^\varepsilon\oplus U_3,\\
 (B\otimes U_3)|_P
   &\cong\text{a direct sum of }J_3\text{'s}
   \quad\text{if }U_3|_P\text{ is such a sum}.
\end{aligned}
\tag{3.4}
\]

For the second line, the underlying cyclic calculation is
\(J_2\otimes J_2=J_1\oplus J_3\).  With both heads negative, the
one-dimensional summand is spanned by

\[
 Jv\otimes w-v\otimes Jw
\tag{3.5}
\]

and has reflection sign \(-1\); twisting the second factor gives the
general sign in (3.4).  For the third line, \(J_3\) is free over
\(kC_3\), and \(J_2\otimes J_3=2J_3\).

Induction using (3.4) gives the following stable form.  Terms denoted
\(U_r\) restrict to sums of \(J_3\)'s:

\[
 B^{\otimes r}\simeq_{\rm st}
 \begin{cases}
   J_1^{(-1)^m}\oplus U_r,&r=2m,\\
   J_2^{(-1)^{m+1}}\oplus U_r,&r=2m+1.
 \end{cases}
\tag{3.6}
\]

For a group algebra, tensoring with \(\Omega(k)\) realizes the syzygy
functor stably.  Therefore (3.3) gives

\[
 W^{\otimes r}\simeq_{\rm st}\Omega^r(B^{\otimes r}).
\tag{3.7}
\]

If \(r=2m\), the exceptional term in (3.6) becomes

\[
 \Omega^{2m}\!\left(J_1^{(-1)^m}\right)=J_1^+.
\tag{3.8}
\]

If \(r=2m+1\), it becomes

\[
 \Omega^{2m+1}\!\left(J_2^{(-1)^{m+1}}\right)=J_7^-.
\tag{3.9}
\]

Every summand coming from \(U_r\) has cyclic length three or six after
applying \(\Omega^r\).  Projective errors have length nine.  None of those
lengths contributes to (1.5).

### Theorem 3.1 (DIAGONAL-HEART-TENSOR)

For every \(r\geq0\),

\[
 \boxed{K^+(W^{\otimes r})=0.}
\tag{3.10}
\]

More precisely, up to projective summands and relative-safe lengths
three and six, the restriction to \(D\) contains \(J_1^+\) for even
\(r\), and \(J_7^-\) for odd \(r\).  Thus no \(J_8\) occurs and every
\(J_7\) relative line is return-odd.

#### Proof

Equations (3.6)--(3.9) give the asserted stable decomposition.  Formula
(1.5) is zero on projectives and on lengths \(1,3,6\); its only possible
line here is the \(J_7^-\) line, which is odd by (1.6). \(\square\)

## 4. Pure diagonal PSL strips

Let \(\overline k\) be an algebraic closure of \(k\).  Every irreducible
\(\overline k[S^t]\)-module is an external tensor product

\[
 V_1\boxtimes\cdots\boxtimes V_t
\tag{4.1}
\]

of irreducible \(\overline kS\)-modules.  Let a diagonal strip
\(S\to S^t\) have, in every nontrivial coordinate, an automorphism of
\(S\).  Its Sylow \(C_9\) and return reflection therefore restrict in each
nontrivial coordinate to a conjugate of the pair used in Section 2.

If some \(V_i\) is a defect-zero nine-dimensional module, its restriction
to \(P\) is projective.  Tensoring a projective \(kP\)-module with any
finite \(kP\)-module is projective: with the diagonal action,
\(kP\otimes U\) is carried to a free module by
\(x\otimes u\mapsto x\otimes x^{-1}u\).  Hence that case has \(K=0\).

Otherwise all nontrivial factors are copies of \(W\), and Theorem 3.1
applies.  Extension of scalars is faithful and commutes with the kernels,
images, quotient, and order-two fixed part in (0.4), so descent from
\(\overline k\) to \(k\) preserves the vanishing.

### Theorem 4.1 (PSL-DIAGONAL-STRIP-EVEN-VANISHING)

Let \(V\) be an irreducible \(\mathbf F_3[S^t]\)-module and restrict it to
the \(D_{18}\) in a pure diagonal \(S\)-strip.  Then

\[
 \boxed{K^+(V)=0.}
\tag{4.2}
\]

The same holds for any direct sum of such modules and for any obstruction
quotient which is, as an \(S^t\)-module, a direct sum of copies of one such
\(V\).

#### Proof

The scalar-extension argument above proves the irreducible case.  Formula
(1.5) and taking \(s\)-fixed points commute with finite direct sums.  The
last assertion is therefore immediate. \(\square\)

There is a useful isotypic criterion for the last clause.  If all terms in
one typed correction block are finite direct sums of a fixed irreducible
\(S^t\)-module \(V\), and every Fox, coface, deletion, and syzygy map is
\(S^t\)-equivariant, then every kernel, image, and resulting normalized
obstruction quotient is again a direct sum of copies of \(V\).  Indeed
\(V^{\oplus n}\) is a semisimple module, so all its submodules and
quotients are semisimple and isotypic.  Theorem 4.1 then applies directly
to the normalized quotient, not merely to the ambient coefficient space.

## 5. Consequence for the R07 successor theorem

Combine Theorem 4.1 with the return midpoint of v77 and the successor
kernel theorem of v78.  On every actual abelian block for which

1. the fixed residual-bearing quotient is a pure diagonal
   \(PSL(2,8)\)-strip isotypic block, and
2. the literal common-word A.13--A.15/A.18 comparison identifies its
   normalized class with (1.5),

the complete post-midpoint relative class vanishes identically.  Therefore

\[
 \boxed{\text{that block is universally correction-only on the relation lane}.}
\tag{5.1}
\]

This is a real reduction of the v78 receipt.  For this lane one no longer
needs the actual \(J,S,\beta\) matrices, a Jordan decomposition, the
head-sign list, or the solve \(J^8u=\beta\).  Representation theory proves
the result for every residual at once.

The remaining abelian structural question is no longer "what signs may an
arbitrary \(D_{18}\)-module have?"  It is the sharper group-theoretic
question:

\[
 \boxed{\text{Does every fixed active R07 obstruction block come from a
 pure diagonal }PSL(2,8)\text{ strip?}}
\tag{5.2}
\]

Moving factor orbits are already correction-only by v69--v70.  A positive
answer to (5.2), together with the literal normalized-complex comparison,
closes the entire characteristic-three abelian lane.

## 6. Sharp boundary: why the word "pure" is necessary

The theorem must not be extended to an arbitrary \(C_9\)-action obtained
by mixing a faithful order-nine coordinate with a coordinate on which the
same generator has only order three.

Restrict the seven-dimensional heart along \(C_9\twoheadrightarrow C_3\).
As a cyclic module it is

\[
J_7|_{C_3}\cong J_3\oplus J_2\oplus J_2.
\tag{6.1}
\]

In the basis \(1,J,\ldots,J^6\), the three \(C_3\)-chains start in
degrees \(0,1,2\).  Since the faithful heart has head sign \(-1\), their
head signs are respectively \(-,+,-\).  Thus the two \(J_2\) summands in
(6.1) have opposite reflection signs.

The two \(J_2\) heads have opposite reflection signs.  Tensoring a faithful
\(J_7^-\) with the \(J_2^+\) summand gives stably

\[
 J_7^-\otimes J_2^+
 \simeq_{\rm st}
 \Omega(J_2^-\otimes J_2^+)
 \supset J_8^-.
\tag{6.2}
\]

By (1.6), \(J_8^-\) has a return-even relative line.  Thus a solvable
order-three twist cut away from its surrounding \(PSL\) strip can recreate
the abstract obstruction.  It must be retained in the same induced/direct
block or treated by the actual class selector; it cannot be discarded by
the simple-module roster alone.

This counterexample also shows exactly what the next proof must do: prove
pure diagonal-strip support for the fixed part, or dovetail every mixed
order-three coordinate with its full adjacent block.  It does not require
restarting the abstract \(J_7/J_8\) classification.

## 7. Source boundary

The module roster and defect data are recorded independently in:

1. the GAP Character Table Library data entry
   `ctbllib/data/ctbline1.tbl`, entries `MBT("L2(8)",3,...)` and
   `MBT("L2(8).3",3,...)`;
2. the official ATLAS of Group Representations page for \(L_2(8)\), which
   records characteristic-three modules of dimensions \(7,9,9,9,27\),
   and for \(L_2(8):3\), dimensions \(7,27\):
   `https://brauer.maths.qmul.ac.uk/Atlas/v3/lin/L28/`;
3. the official RWTH decomposition tables (their first-page images were
   checked):
   `https://www.math.rwth-aachen.de/~moc/decomposition/tex/L2%288%29/L2%288%29mod3.pdf`
   and
   `https://www.math.rwth-aachen.de/~moc/decomposition/tex/L2%288%29/L2%288%29.3mod3.pdf`;
4. the official RWTH Brauer-homomorphism table, printed page 14, whose
   \(L_2(8)\), characteristic-three row records that the fixed line of the
   seven-dimensional simple is nontrivial for the normalizer quotient:
   `https://www.math.rwth-aachen.de/~Natalie.Naehrig/brauerhom.pdf`.

The PDF row was checked against the page image, not only extracted text.
No finite census, GAP execution, GHA run, git operation, or Lean claim is
used in the proof.

CAMPAIGN_STATUS: PSL3 SINGLE-FACTOR RETURN-EVEN KERNEL ZERO PAPER_PROOF

CAMPAIGN_STATUS: PSL3 PURE-DIAGONAL TENSOR STRIP ZERO PAPER_PROOF

CAMPAIGN_STATUS: MIXED ORDER9/ORDER3 STRIP REMAINS OPEN

CAMPAIGN_STATUS: ORIGINAL COFINAL EXPLICIT R07 LIFT NOT YET CONSTRUCTED

CAMPAIGN_STATUS: IHARA WITNESS NOT YET DECLARED

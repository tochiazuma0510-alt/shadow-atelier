# R07 mixed-strip classification and the full-Sylow relative gate (v81)

Date: 2026-08-25

Status: paper proof. Sections 1--3 are unconditional modular-
representation calculations. Section 4 is an unconditional relative-
cohomology theorem. Applying them to a literal PaB chief edge requires the
typing predicate isolated in Section 5. This note does not declare either a
cofinal R07 lift or an Ihara witness.

## 0. Why the cyclic calculation has to be sharpened

V79 proves that a pure diagonal \(PSL(2,8)\)-strip has no return-even
\(C_9/C_3\) obstruction. It would be convenient to infer that chief
irreducibility forces every actual strip to be pure. Section 3 gives an
honest counterexample to that inference: an irreducible
\(\mathbf F_3[PSL(2,8)^2]\)-module can contain a mixed
order-nine/order-three \(J_8^{-}\) survivor.

This note therefore makes two non-repeating advances.

1. It classifies exactly which mixed tensor blocks survive the return.
2. It replaces the one-generator screen \((C_9,C_3)\) by the possible
   full relative obstruction pair

   \[
      (P_0,H_0),\qquad |P_0|=243,\quad |H_0|=81,
      \qquad P_0/H_0\cong C_3,
   \]

   where \(P_0\) is the pointed Sylow-three group containing R07 and
   \(H_0=P_0\cap\rho^{-1}(A)\) is its arithmetic intersection at the K2
   roof.

The Lyndon--Hochschild--Serre sequence gives a finite freeness test that
kills every class in the full relative kernel. A mixed line visible on one
\(C_9\) need not extend to that full kernel. This is a new route, not a
claim that the finite test already passes at every actual PaB edge.

## 1. Exact mixed \(D_{18}\)-tensor classification

Put

\[
 k=\mathbf F_3,\qquad
 D=\langle g,s\mid g^9=s^2=1,\ sgs=g^{-1}\rangle,\qquad J=g-1.
\]

Write \(J_\ell^\varepsilon\), \(1\leq\ell\leq9\) and
\(\varepsilon\in\{+,-\}\), for the uniserial \(kD\)-module of cyclic
length \(\ell\) and head sign \(\varepsilon\). The return-even relative
functor from v70 and v77 is

\[
 K^+(M)=
 \left(
   \frac{\ker J\cap J^6M}{J^8M}
 \right)^s .
\tag{1.1}
\]

The previously proved calculation is

\[
 K(J_\ell^\varepsilon)\neq0
 \Longleftrightarrow \ell\in\{7,8\},\qquad
 s|_{K(J_\ell^\varepsilon)}
 =\varepsilon(-1)^{\ell-1}.
\tag{1.2}
\]

Let

\[
 F=J_7^-
\tag{1.3}
\]

be the restriction of the seven-dimensional permutation heart of
\(S=PSL(2,8)\) along a faithful nonsplit torus, as proved in v79.

Let \(U\) be any \(kD\)-module on which \(g^3=1\). It factors through
\(D_6=C_3\rtimes C_2\), and has an indecomposable decomposition

\[
 U\cong
 \bigoplus_{\varepsilon=\pm}
 \left(J_1^\varepsilon\right)^{m_{1,\varepsilon}}
 \oplus
 \left(J_2^\varepsilon\right)^{m_{2,\varepsilon}}
 \oplus
 \left(J_3^\varepsilon\right)^{m_{3,\varepsilon}} .
\tag{1.4}
\]

Here the \(J_3^\varepsilon\) are projective over \(kC_3\).

### Theorem 1.1 (MIXED-STRIP-PARITY-CLASSIFIER)

For every \(r\geq0\),

\[
 \boxed{
 \dim_kK^+(F^{\otimes r}\otimes U)=
 \begin{cases}
   0,&r\ \text{even},\\[2mm]
   m_{1,-}+m_{2,+},&r\ \text{odd}.
 \end{cases}}
\tag{1.5}
\]

Thus a nonfaithful side creates a return-even survivor only when the
number of faithful heart factors is odd. Its complete dangerous part is

\[
 J_1^-\quad\text{or}\quad J_2^+
\tag{1.6}
\]

on the nonfaithful side.

#### Proof

V79 Theorem 3.1 gives, in the stable category of \(kD\),

\[
 F^{\otimes r}\simeq_{\mathrm{st}}
 \begin{cases}
   J_1^+\oplus U_r,&r\ \text{even},\\
   J_7^-\oplus U_r,&r\ \text{odd},
 \end{cases}
\tag{1.7}
\]

where the summands of \(U_r\) have cyclic length three or six; omitted
summands are projective of length nine.

Tensoring a projective \(kC_9\)-module with any module remains
projective. A length-three summand tensored with \(U\) is projective over
the quotient \(kC_3\), hence is a sum of length-three summands as a
\(kC_9\)-module. A length-six summand is a \(kC_9\)-syzygy of a
length-three summand. Stable tensor-syzygy compatibility therefore makes
its tensor product with \(U\) a sum of length-six summands, modulo
projectives. All these terms are invisible to (1.1).

For even \(r\), the exceptional term in (1.7) is just \(U\), whose
lengths are at most three.

For odd \(r\), first

\[
 J_7^-\otimes J_1^\varepsilon=J_7^{-\varepsilon}.
\tag{1.8}
\]

By (1.2), this contributes to \(K^+\) precisely when
\(\varepsilon=-1\). Next, \(J_7^-=\Omega(J_2^-)\), while the stable
tensor rule proved in v79 is

\[
 J_2^-\otimes J_2^\varepsilon
 \simeq_{\mathrm{st}}J_1^\varepsilon.
\tag{1.9}
\]

Consequently

\[
 J_7^-\otimes J_2^\varepsilon
 \simeq_{\mathrm{st}}\Omega(J_1^\varepsilon)
 =J_8^{-\varepsilon}.
\tag{1.10}
\]

Its relative-line sign is
\((-\varepsilon)(-1)^7=\varepsilon\), so it contributes to \(K^+\)
precisely when \(\varepsilon=+1\). Finally,
\(J_7^-\otimes J_3^\varepsilon\) has only relative-safe length-six
terms by the preceding syzygy argument. Adding multiplicities proves
(1.5). \(\square\)

## 2. The mixed heart family

Let \(a\in S\) have order nine and let \(r\in S\) be an involution with
\(rar=a^{-1}\). On the seven-dimensional heart \(W\), the faithful pair
\((a,r)\) gives \(J_7^-\).

Let the same abstract \(D\) act instead through \((a^3,r)\). As a cyclic
\(C_3\)-module,

\[
 W|_{\langle a^3\rangle}\cong J_3\oplus J_2\oplus J_2.
\tag{2.1}
\]

The length-three summand has negative head sign and the two length-two
summands have opposite head signs. Equivalently,

\[
 \boxed{
 W|_{\langle a^3,r\rangle}
 \simeq_{\mathrm{st}}J_2^+\oplus J_2^-.}
\tag{2.2}
\]

Indeed, the \(a^3\)-fixed socle in \(J_7^-\) is generated in degrees
\(4,5,6\), on which \(r\) has leading signs \(-,+,-\), and the trace of
\(r\) on \(J_7^-\) is \(-1\). This forces the stated heads.

Put \(C=J_2^+\oplus J_2^-\) in the stable category of \(kD_6\). The
rule

\[
 J_2^\alpha\otimes J_2^\beta
 \simeq_{\mathrm{st}}J_1^{-\alpha\beta}
\tag{2.3}
\]

gives, by induction,

\[
 C^{\otimes b}\simeq_{\mathrm{st}}
 \begin{cases}
  2^{b-1}(J_2^+\oplus J_2^-),&b\ \text{odd},\\
  2^{b-1}(J_1^+\oplus J_1^-),&b\ \text{even},
 \end{cases}
 \qquad b\geq1.
\tag{2.4}
\]

### Corollary 2.1 (HEART-MIXED-MULTIPLICITY)

If a \(D_{18}\)-subgroup acts on a tensor product of hearts with \(r\)
faithful order-nine coordinates and \(b\geq1\) order-three coordinates
as above, then

\[
 \boxed{
 \dim K^+=
 \begin{cases}
   0,&r\ \text{even},\\
   2^{b-1},&r\ \text{odd}.
 \end{cases}}
\tag{2.5}
\]

A defect-zero simple factor faithful at order nine makes the whole
tensor \(C_9\)-projective. If such a factor occurs only on the
order-three side, it is \(C_3\)-projective and the same syzygy argument
makes it safe. Trivial factors contribute their actual return signs
through the \(J_1^\pm\) terms already covered by Theorem 1.1.

## 3. Chief irreducibility does not remove the mixed survivor

Embed \(D_{18}\) in \(S^2\) by

\[
 g\longmapsto(a,a^3),\qquad s\longmapsto(r,r).
\tag{3.1}
\]

The first coordinate makes \(g\) have order nine, and both coordinates
are inverted by \(r\). Since \(W\) is absolutely irreducible, the
external tensor product

\[
 V=W\boxtimes W
\tag{3.2}
\]

is an irreducible \(k[S^2]\)-module. Nevertheless (2.2) and Theorem 1.1
give

\[
 J_7^-\otimes J_2^+
 \simeq_{\mathrm{st}}
 J_8^-\oplus(\text{relative-safe terms}),
\tag{3.3}
\]

and \(J_8^-\) has return sign \(+1\) on its relative line. Hence

\[
 \boxed{K^+(V)\neq0.}
\tag{3.4}
\]

This is an honest \(PSL(2,8)^2\)-module countermodel. Consequently none
of chief irreducibility, the simple 3-modular roster, midpoint return
symmetry, or the cyclic \(C_9/C_3\) calculation alone finishes the
all-stage proof. The pure-strip hypothesis in v79 is load-bearing.

## 4. The full-Sylow relative kernel

Let \(P\) be a finite 3-group, let \(H<P\) have index three, and let
\(V\) be a finite-dimensional \(kP\)-module. Then \(H\lhd P\) and

\[
 Q=P/H\cong C_3.
\tag{4.1}
\]

Define

\[
 K^2(P,H;V)=
 \ker\!\left(H^2(P,V)\longrightarrow H^2(H,V)\right).
\tag{4.2}
\]

The seven-term Lyndon--Hochschild--Serre exact sequence contains

\[
 H^1(H,V)^Q
 \xrightarrow{d_2}
 H^2(Q,V^H)
 \longrightarrow
 K^2(P,H;V)
 \longrightarrow
 H^1\!\left(Q,H^1(H,V)\right)
 \xrightarrow{d_2}
 H^3(Q,V^H).
\tag{4.3}
\]

This is the correct enlargement of the cyclic screen. Restriction of a
class in (4.2) to a cyclic subgroup \(C\leq P\) mapping onto \(Q\)
lands in the v70 cyclic kernel; the converse need not hold.

### Theorem 4.1 (FULL-SYL-RELATIVE-VANISHING)

If both \(Q\)-modules

\[
 V^H,\qquad H^1(H,V)
\tag{4.4}
\]

are free over \(kQ\cong kC_3\), then

\[
 \boxed{K^2(P,H;V)=0.}
\tag{4.5}
\]

#### Proof

Free \(kQ\)-modules are projective, so their positive-degree
\(Q\)-cohomology vanishes. Thus the two groups adjacent to the middle
kernel in (4.3),

\[
 H^2(Q,V^H)
 \quad\text{and}\quad
 H^1\!\left(Q,H^1(H,V)\right),
\]

are zero. Exactness forces (4.2) to vanish. \(\square\)

The hypothesis is a finite Jordan test. If \(q\) generates \(Q\), a
\(kQ\)-module \(M\) is free exactly when all Jordan blocks of \(q-1\)
have length three, equivalently

\[
 \dim M=3\,\operatorname{rank}(q-1)^2.
\tag{4.6}
\]

If (4.6) fails, (4.3), including its two transgressions, remains an exact
finite computation of the kernel. Failure of the sufficient test is not
a nonzero-obstruction verdict.

### Corollary 4.2 (EXPLICIT FULL-SYL SELECTOR)

Fix bases, normalized bar resolutions, and deterministic right inverses
on the images of \(q-1\) and \(1+q+q^2\) for the two free modules in
(4.4). Given an \(H\)-null cochain for a class in (4.2), filtration of
the normalized LHS bar double complex and back-substitution with those
right inverses returns a deterministic \(P\)-null cochain.

#### Proof

Freeness gives contracting homotopies in every positive \(Q\)-degree.
Starting with the supplied \(H\)-null cochain, apply them in increasing
total degree. The only possible residuals are the two middle
positive-degree groups killed in Theorem 4.1. Fixed bases and fixed right
inverses make every step deterministic. \(\square\)

## 5. Application contract for the actual R07 tower

At the K2 roof, R07 lies in the unique Sylow-three subgroup \(P_0\) of
order \(243\) from v60. Let

\[
 \rho:GT_3(K2)\twoheadrightarrow X
\]

be the pinned roof map. For the actual nonnormal index-three arithmetic
subgroup \(A<X\), put

\[
 H_0=P_0\cap\rho^{-1}(A).
\tag{5.1}
\]

The action on the three cosets of \(A\) maps \(P_0\) onto the unique
\(C_3\leq S_3\), because R07 lies outside the chosen arithmetic
subgroup. Its point stabilizer inside that \(C_3\) is trivial. Therefore

\[
 |H_0|=81,\qquad H_0\lhd P_0,\qquad P_0/H_0\cong C_3.
\tag{5.2}
\]

Let \(\widetilde A\leq GT_3(K2)\) be the corresponding arithmetic image.
Then

\[
 \boxed{H_0\leq\widetilde A.}
\tag{5.3}
\]

Indeed, for \(h\in H_0\), choose
\(\widetilde a\in\widetilde A\) over \(\rho(h)\in A\). The pointed
Sylow power formula of v60, applied inside \(\widetilde A\), gives a
3-element over the same roof point. Since the unique Sylow-three group is
\(P_0\) and \(\rho|_{P_0}\) is an isomorphism onto the roof Sylow, that
3-element is uniquely \(h\).

Since R07 has order nine and maps nontrivially to \(P_0/H_0\),

\[
 \boxed{
 \langle R07\rangle\cap H_0=\langle R07^3\rangle,\qquad
 \langle R07\rangle/\langle R07^3\rangle
 \xrightarrow{\sim}P_0/H_0.}
\tag{5.4}
\]

For a literal abelian PaB chief edge, define P0-A18-TYPED to mean:

1. the full pointed \(P_0\)-action and arithmetic \(H_0\)-action are
   defined before the desired fine outside lift and act by chain maps on
   the complete return-closed common-word relation complex;
2. the canonical joint residual is a single class in
   \(K^2(P_0,H_0;V)\), rather than three unrelated residual coordinates;
3. the given arithmetic lift supplies its \(H_0\)-null cochain;
4. a full null cochain decodes to one admissible common-word correction
   and can be replayed through marking, reduction, charming, and onto.

### Theorem 5.1 (FULL-SYL ABELIAN EDGE)

At a P0-A18-TYPED edge, if

\[
 V^{H_0}\quad\text{and}\quad H^1(H_0,V)
\tag{5.5}
\]

are free \(\mathbf F_3[P_0/H_0]\)-modules, then the whole abelian
relation obstruction vanishes and Corollary 4.2 returns an explicit legal
successor.

#### Proof

Theorem 4.1 kills the typed relative class. Corollary 4.2 gives the
deterministic null cochain, and clauses 3--4 of the typing predicate
decode and replay it. \(\square\)

This theorem states precisely how a mixed cyclic \(J_8^-\) can
disappear: it can be visible after restriction to

\[
 (\langle R07\rangle,\langle R07^3\rangle)
\tag{5.6}
\]

without extending to the full pair \((P_0,H_0)\). Conversely, a nonzero
full relative kernel is not removed by v79; then the actual A.18 class,
rather than only its module type, has to be used.

## 6. Exact remaining datum and non-repetition rule

The next abelian datum is no longer an unrestricted enumeration of all
\(J_7/J_8\) head signs. It is the finite record

    FULL_SYL_RELATIVE_BLOCK_V1:
      generators and relations for P0 and H0;
      typed matrices on the actual normalized Brunnian block V;
      bases for V^H0 and H^1(H0,V);
      quotient-C3 Jordan ranks and, only on failure, the two d2 maps;
      common-word decoding and replay receipt.

For a pure diagonal PSL strip, v79 closes the cyclic screen already. For
a mixed strip, Theorem 1.1 first deletes every safe constituent, and
Theorem 5.1 is applied only to the small return-even remainder. The
abstract \(J_7/J_8\) classification must not be restarted.

The actual P0-A18 typing and matrices are not yet serialized. Nor does
this note solve the nonabelian incidence cores or split-onto gates from
v77.

## 7. Frozen roof pair: what the finite audit does and does not prove

The finite roof audit

    sol/luna_reply_162_full_sylow_relative_structure_v1.md

uses the frozen 972-row law. For each of the two still-possible arithmetic
subgroups \(A_9,A_{12}\), it reports

\[
 |P_0|=243,\qquad |H_0|=81,\qquad
 P_0/H_0\cong C_3,
\tag{7.1}
\]

and, with \(R=\langle\mathrm{row36}\rangle\cong C_9\),

\[
 R\cap H_0=R^3\cong C_3.
\tag{7.2}
\]

The extension \(1\to H_0\to P_0\to C_3\to1\) is nonsplit in both
cases. More importantly, an exhaustive frozen-table homomorphism scan
found no pair retraction

\[
 r:(P_0,H_0)\longrightarrow(R,R^3),
 \qquad r|_R=1_R.
\tag{7.3}
\]

The scan found 27 homomorphisms \(P_0\to R\), none fixing row 36. These
counts were independently replayed in

    sol/luna_reply_162_full_sylow_pair_retraction_crosscheck_v1.md

from a separately implemented \(243\times243\) Cayley table.  The replay
also gives

\[
 |P_0'|=9,\qquad P_0/P_0'\cong C_3^3,\qquad
 \mathrm{row36}^3=\mathrm{row27}\in P_0'.
\tag{7.4}
\]

Thus every homomorphism \(P_0\to C_9\) factors through \(C_3^3\), has
image in the target \(C_3\), and cannot fix the order-nine element row 36.
The pair-retraction verdict is therefore cross-checked, not Lean-verified.

### Lemma 7.1 (PAIR-RETRACTION INFLATION TEST)

If a pair retraction (7.3) existed and a \(P_0\)-module were inflated
along \(r\) from an \(R\)-module \(V\), then inflation would give a split
injection

\[
 K^2(R,R^3;V)\lhook\joinrel\xrightarrow{\ r^*\ }
 K^2(P_0,H_0;V),
\tag{7.5}
\]

split by restriction along \(R\hookrightarrow P_0\).

#### Proof

Functoriality of group cohomology for the two group pairs gives both maps.
Since \(r|_R=1_R\) and \(r(H_0)\leq R^3\), their composite on relative
classes is the identity. \(\square\)

Thus the honest cyclic mixed survivor of Section 3 cannot be promoted to a
full-Sylow counterexample by this simplest retraction-and-inflation
construction on either roof candidate. This is genuine evidence for using
the full pair. The converse of Lemma 7.1 is false in general: absence of a
retraction does not imply \(K^2(P_0,H_0;V)=0\). One must still compute the
actual \(H_0\)-action and the two transgressions in (4.3), or prove the
freeness criterion.

### Lemma 7.2 (DERIVED-TRIVIAL BLOCK ELIMINATION)

Let \(V\) be any \(kP_0\)-module on which \(P_0'\) acts trivially, and let
\(g=\mathrm{row36}\). Then

\[
 (g-1)^3V=0
 \quad\text{and hence}\quad
 K^+(V)=0
\tag{7.6}
\]

for the cyclic pair \((\langle g\rangle,\langle g^3\rangle)\).

#### Proof

The cross-checked relation \(g^3\in P_0'\) implies that \(g^3=1\) on
\(V\). In characteristic three,

\[
 (g-1)^3=g^3-1=0.
\]

Thus \(J^6V=0\), so the numerator
\(\ker J\cap J^6V\) in (1.1) is zero. \(\square\)

Consequently every block whose \(P_0\)-action factors through the
abelianization \(P_0/P_0'\cong C_3^3\) is uniformly safe. A dangerous
mixed \(J_7/J_8\) block must carry a genuinely nontrivial action of the
nine-element derived subgroup \(P_0'\). The next finite action record can
therefore be restricted first to that derived-active part.

### Corollary 7.3 (INNER PSL BLOCK ELIMINATION)

Let \(S=PSL(2,8)\). If the \(P_0\)-action on a coefficient block factors
through a homomorphism

\[
 \varphi:P_0\longrightarrow S^t
\tag{7.7}
\]

and the ordinary \(S^t\)-module action, then the block is uniformly
relative-safe.

#### Proof

A Sylow-three subgroup of \(S\) is the cyclic nonsplit torus \(C_9\).
Every 3-subgroup of \(S^t\) is therefore contained in an abelian group
\(C_9^t\). Hence \(\varphi(P_0)\) is abelian and
\(\varphi(P_0')=1\). Lemma 7.2 applies. \(\square\)

Thus the mixed countermodel of Section 3 cannot extend to the full roof
group through an inner \(S^t\)-action. A still-dangerous PSL-coupled block
must use a nontrivial factor-permutation or field-outer component in
\(\operatorname{Aut}(S^t)\). Nontrivial factor orbits belong to the
induced/moving lane of v69--v70. The fixed remainder is therefore reduced
to the field-outer, derived-active lane.

The frozen roof table supplies a finite candidate showing that this last
lane is not empty.  Put

\[
 T=\langle a,b\mid a^9=b^3=1,\ bab^{-1}=a^4\rangle
 \cong C_9\rtimes C_3
\tag{7.8}
\]

and let \(s\) act on \(T\) by

\[
 sas^{-1}=a^{-1},\qquad sbs^{-1}=b.
\tag{7.9}
\]

This is the subgroup \(9{:}3\) in the normalizer
\(9{:}6\leq P\Gamma L(2,8)\) of a nonsplit torus; \(b\) is field-outer
and \(s\) is the inner torus reflection.  Let
\(\alpha(p)=c_\infty p c_\infty^{-1}\) be the frozen return involution on
\(P_0\).

### Proposition 7.4 (FROZEN FIELD-OUTER FULL-ROOF COUNTERMODEL)

Conditional on the independently replayed frozen-map data in

    sol/luna_reply_162_p_to_9by3_return_profile_v1.md

and its helper-independent two-map cross-check

    sol/luna_reply_162_field_outer_two_maps_crosscheck_v1.md

there are homomorphisms \(\phi_9,\phi_3:P_0\to T\), equivariant for
\(\alpha\) and conjugation by \(s\), with the following lexicographically
first generator images.  For
\((x_1,x_2,x_3)=(\mathrm{row1},\mathrm{row9},\mathrm{row656})\) and
\(g=\mathrm{row36}\),

\[
\begin{array}{c|ccc|c|c}
 &x_1&x_2&x_3&g&\phi(P_0')\\ \hline
\phi_9&1&a&b^2&a^4&\langle a^3\rangle\\
\phi_3&1&a^3&1&a^3&1
\end{array}
\tag{7.10}
\]

In particular \((\phi_9,\phi_3):P_0\to T^2\) extends the order profile
\((9,3)\) of Section 3 to an honest \(P_0\)-action compatible with the
return.  If \(W\) denotes the seven-dimensional characteristic-three
heart of the natural nine-point permutation module for
\(P\Gamma L(2,8)\), and

\[
 V_{\mathrm{mix}}=W\boxtimes W
\tag{7.11}
\]

is pulled back along \((\phi_9,\phi_3)\), with return \(s\boxtimes s\),
then

\[
 \boxed{\dim_k K^+(V_{\mathrm{mix}})=1.}
\tag{7.12}
\]

#### Proof

The finite datum asserts, for every \(p\in P_0\),

\[
 \phi_i(\alpha(p))=s\phi_i(p)s^{-1}\qquad(i=9,3),
\]

so the stated \(P_0\)-action and return form a genuine semidirect-product
module.  Since \(a^4\) is again a generator of \(\langle a\rangle\), the
first heart restricts along \((a^4,s)\) as \(J_7^-\).  By (2.2), the
second restricts along \((a^3,s)\), stably, as
\(J_2^+\oplus J_2^-\).  Theorem 1.1, with one faithful factor and one
copy of \(J_2^+\), gives (7.12).  Finally
\(\phi_9(P_0')=\langle a^3\rangle\neq1\), so this module evades Lemma 7.2,
and the occurrence of \(b^2\) in \(\phi_9(P_0)\) shows exactly why
Corollary 7.3 does not apply. \(\square\)

The two maps were each replayed against all 59,049 products of \(P_0\)
and all 243 return equations by two independent implementations.  The
second checker reconstructed the roof table and both maps directly from
the frozen word-key artifact and shared neither the producer nor its map
output.  Thus the explicit two-map datum has grade
`CROSS_CHECKED; verified=false`.  The enumeration of all 99
return-equivariant homomorphisms remains a one-implementation candidate
and is not used in Proposition 7.4.  The implication from the two maps to
(7.12) is the paper proof above, not a Lean verification.

Proposition 7.4 is a countermodel only to an automatic elimination based
on the abstract \(P_0\)-action and return.  It does **not** assert that
\(V_{\mathrm{mix}}\) occurs in an actual A.18 chief kernel, and it does
not construct a nonzero class in \(K^2(P_0,H_0;V_{\mathrm{mix}})\).
The full-pair restriction and transgression may still kill its cyclic
line.  Thus the next decisive calculation is now class-specific: for
each actual \(H_0\), determine \(V_{\mathrm{mix}}^{H_0}\),
\(H^1(H_0,V_{\mathrm{mix}})\), and the maps in (4.3), and separately bind
or exclude this action in the actual A.18 occurrence roster.

The first part of that finite profile is now available in

    sol/luna_reply_162_field_outer_full_pair_profile_v1.md

and its return and cyclic-comparison addendum is

    sol/luna_reply_162_field_outer_full_pair_return_addendum_v1.md

for both frozen candidates \(H_0=H_{A9},H_{A12}\).

### Proposition 7.5 (FIELD-OUTER FULL-PAIR NONVANISHING BOUND)

Conditional on that independently computed finite profile, the two
\(kQ\)-modules in (4.4) are

\[
 V_{\mathrm{mix}}^{H_0}\cong J_1^6,\qquad
 H^1(H_0,V_{\mathrm{mix}})
 \cong J_1^5\oplus J_2^5
\tag{7.13}
\]

for either \(H_0\), where \(Q=P_0/H_0\cong C_3\).  In particular neither
module is free.  More sharply,

\[
\begin{aligned}
\dim H^1(H_0,V_{\mathrm{mix}})^Q&=10,&
\dim H^2(Q,V_{\mathrm{mix}}^{H_0})&=6,\\
\dim H^1(Q,H^1(H_0,V_{\mathrm{mix}}))&=10,&
\dim H^3(Q,V_{\mathrm{mix}}^{H_0})&=6.
\end{aligned}
\tag{7.14}
\]

If \(r_L,r_R\) are the ranks of the two transgressions flanking the
relative kernel in (4.3), then

\[
 \dim K^2(P_0,H_0;V_{\mathrm{mix}})
 =16-r_L-r_R.
\tag{7.15}
\]

Consequently

\[
 \boxed{4\leq
 \dim K^2(P_0,H_0;V_{\mathrm{mix}})
 \leq16.}
\tag{7.16}
\]

The normalized-bar return action on the four terms in (4.3) further has
the candidate eigenspace profile

\[
\begin{array}{c|cc}
 &+&-\\ \hline
H^1(H_0,V_{\mathrm{mix}})^Q&4&6\\
H^2(Q,V_{\mathrm{mix}}^{H_0})&3&3\\
H^1(Q,H^1(H_0,V_{\mathrm{mix}}))&5&5\\
H^3(Q,V_{\mathrm{mix}}^{H_0})&3&3
\end{array}
\tag{7.17}
\]

and hence, without knowing either transgression,

\[
\boxed{
2\leq\dim K^2(P_0,H_0;V_{\mathrm{mix}})^+\leq8,
\qquad
2\leq\dim K^2(P_0,H_0;V_{\mathrm{mix}})^-\leq8.}
\tag{7.18}
\]

#### Proof

The decomposition (7.13) is the finite input.  For \(Q=C_3\) in
characteristic three, every \(J_1\) or \(J_2\) contributes one dimension
to each positive cyclic cohomology group, while the invariant dimension
of \(J_1^5\oplus J_2^5\) is ten.  This gives (7.14).
Exactness of (4.3) gives a short exact sequence from the cokernel of the
left transgression to \(K^2\), followed by the kernel of the right
transgression.  Hence

\[
 \dim K^2=(6-r_L)+(10-r_R),
\]

which is (7.15).  Each transgression has a six-dimensional target, so
\(0\leq r_L,r_R\leq6\), proving (7.16). \(\square\)

For the return refinement, exactness splits by the involution because
the characteristic is three.  In either sign, the left middle term in
(7.17) has dimension three.  The kernel of the right map from a
five-dimensional eigenspace to a three-dimensional eigenspace has
dimension at least two; the cokernel on the left has dimension between
zero and three.  This proves (7.18) from the finite profile, independently
of the transgression ranks.

This has the same finite grade as its input:
CANDIDATE_INDEPENDENT_CHECKER_PASS; cross_checked=false;
verified=false.  It proves that the full-Sylow freeness theorem cannot
be the universal elimination mechanism for the explicit field-outer
module: its full relative kernel is necessarily nonzero.

The addendum determines one of the two transgressions and the map back to
the cyclic pair.

### Proposition 7.6 (THE CYCLIC SURVIVOR DOES NOT COME FROM THE FULL PAIR)

Conditional on the addendum, the left transgression has return-signed
ranks

\[
 (r_L^+,r_L^-)=(0,1).
\tag{7.19}
\]

Consequently, for either frozen \(H_0\),

\[
\boxed{
5\leq\dim K^2(P_0,H_0;V_{\mathrm{mix}})^+\leq8,
\quad
4\leq\dim K^2(P_0,H_0;V_{\mathrm{mix}})^-\leq7,
\quad
9\leq\dim K^2(P_0,H_0;V_{\mathrm{mix}})\leq15.}
\tag{7.20}
\]

Let

\[
(R,D)=(\langle row36\rangle,\langle row36^3\rangle).
\]

Then the natural restriction map satisfies

\[
\boxed{
K^2(P_0,H_0;V_{\mathrm{mix}})
\longrightarrow K^2(R,D;V_{\mathrm{mix}})
\quad\text{has image }0.}
\tag{7.21}
\]

In particular, the one-dimensional cyclic return-even line singled out
in (7.12) is not the restriction of a full-pair relative class.

#### Proof

The normalized five-term calculation identifies the kernel of the left
transgression with the image of
\(H^1(P_0,V)\to H^1(H_0,V)^Q\).  The latter image has signs \((4,5)\),
whereas the source has signs \((4,6)\), proving (7.19).  Substitution into
the signwise version of (7.15), with the right signed ranks between zero
and three, gives (7.20).

For the target cyclic pair, the addendum computes
\(V^D\) as free over \(k[R/D]\), so its two outer LHS terms vanish.  The
target relative kernel therefore has only the \(E_\infty^{1,1}\) piece,
of dimension two with signs \((1,1)\).  The induced map on the source and
target \(E_2^{1,1}\) terms is the zero matrix.  Naturality of the LHS
filtration now forces the total restriction image to be zero. \(\square\)

The grade is
`CANDIDATE_INDEPENDENT_CHECKER_PASS; cross_checked=false;
verified=false`.  Proposition 7.6 closes the particular inflation route
from the cyclic countermodel: the full-pair constraint excludes that
line.  It does **not** make the full-pair kernel vanish; (7.20) leaves a
large return-even source invisible to the cyclic screen.  Nor does it say
that the actual common-word residual represents a nonzero class.  The
remaining question is now the actual A.18 class and occurrence, not the
cyclic restriction map.

There is also a typing boundary. At a later chief edge, the roof group
\(P_0\) need not act on the new kernel unless its action descends through
the current coarse shadow. A current coarse Sylow group \(P_n\) does act
canonically, but there are two different candidate subgroups:

\[
 P_n\cap r_n^{-1}(A)
 \quad\text{and}\quad
 P_n\cap A_n^{\mathrm{arith}}.
\tag{7.22}
\]

The first has the roof index-three meaning but need not consist of
directions already known to lift arithmetically. The second is
arithmetically liftable but need not have index three or be normal in
\(P_n\). They may not be identified without proof.

Consequently the noncircular later-stage form of Theorem 5.1 requires an
explicit subgroup \(H_n\lhd P_n\) which simultaneously has
\([P_n:H_n]=3\) and a supplied \(H_n\)-null lift. Constructing such a pair,
or replacing Theorem 4.1 by the appropriate nonnormal relative theorem, is
part of the open all-stage argument. The fixed pair \((P_0,H_0)\) is the
proved base case only. This prevents the full-Sylow proposal from hiding
the desired lift in a presumed section.

CAMPAIGN_STATUS: MIXED PSL HEART RETURN-EVEN MULTIPLICITY CLASSIFIED PAPER_PROOF

CAMPAIGN_STATUS: PURE-STRIP-ONLY EXTENSION REFUTED BY HONEST PSL2 MODULE

CAMPAIGN_STATUS: FULL-SYLOW RELATIVE VANISHING TEST PAPER_PROOF

CAMPAIGN_STATUS: FROZEN ROOF PAIR RETRACTION ABSENT CROSS_CHECKED

CAMPAIGN_STATUS: ROOF DERIVED-TRIVIAL MIXED BLOCKS UNIFORMLY SAFE PAPER_PROOF

CAMPAIGN_STATUS: ROOF INNER PSL MIXED BLOCKS UNIFORMLY SAFE PAPER_PROOF

CAMPAIGN_STATUS: ROOF FIELD-OUTER TWO-MAP DATUM CROSS_CHECKED

CAMPAIGN_STATUS: ROOF FIELD-OUTER MIXED BLOCK CONSEQUENCE PAPER_PROOF

CAMPAIGN_STATUS: FIELD-OUTER FULL-PAIR KERNEL NONZERO FINITE_CANDIDATE

CAMPAIGN_STATUS: CYCLIC-LINE FULL-PAIR RESTRICTION ZERO FINITE_CANDIDATE

CAMPAIGN_STATUS: FIELD-OUTER ACTUAL A18 CLASS OPEN

CAMPAIGN_STATUS: ACTUAL FULL-SYL A18 TYPING AND MODULE MATRICES OPEN

CAMPAIGN_STATUS: ORIGINAL COFINAL EXPLICIT R07 LIFT NOT YET CONSTRUCTED

CAMPAIGN_STATUS: IHARA WITNESS NOT YET DECLARED

# Literal R07 base-change and actual-class retarget theorem v86

Author: Sol / 2026-08-26

Status: the affine base-change statements below are paper proofs.  The finite
facts quoted in Section 4 are preliminary independent audit outputs and do not
constitute a completed 616-letter scan.  `verified=false`.  No cofinal lift or
Ihara witness is declared.

## 1. The two fibres which must not be confused

Let

\[
1\longrightarrow K\longrightarrow E_3\xrightarrow{\pi}Q_0
\longrightarrow1
\tag{1.1}
\]

be the frozen coarse source extension.  If two literal base words have values
\(g_0,g_1\in E_3\) with \(\pi(g_0)=\pi(g_1)\), then v85 proves

\[
g_0K=g_1K=\pi^{-1}(\pi(g_0)).
\tag{1.2}
\]

This identifies the **source-value fibre**.  It does not identify the affine
relation problems based at \(g_0\) and \(g_1\).  Those problems contain the
literal two-hexagon and ordered five-coface values of the base word.

At one abelian diagram-chief factor, write the complete linearized problem at
a base \(g\) as

\[
L_g:C_g\longrightarrow Y_g\oplus Z_g,
\qquad
b_g=(h_g,\beta_g),
\tag{1.3}
\]

where the first block of \(L_g\) is the two-hexagon derivative \(E_g\), the
second is the literal A.18 derivative \(\mathscr P_g\), and a correction
coordinate \(c\) succeeds precisely when

\[
L_gc=-b_g.
\tag{1.4}
\]

All multiplication-side, inverse, coface-order and word-section choices are
part of (1.3).

## 2. Exact transport criterion

### Theorem 2.1 (AFFINE-CHAIN-TRANSPORT)

Let \((L_0,b_0)\) and \((L_1,b_1)\) be two problems of the form (1.3).  Suppose
there are isomorphisms

\[
T:C_0\xrightarrow{\sim}C_1,
\qquad
S:Y_0\oplus Z_0\xrightarrow{\sim}Y_1\oplus Z_1
\tag{2.1}
\]

such that

\[
\boxed{L_1T=SL_0,\qquad b_1=Sb_0.}
\tag{2.2}
\]

Then \(T\) is a bijection between the complete solution sets:

\[
\{c:L_0c=-b_0\}\xrightarrow{\sim}
\{c':L_1c'=-b_1\}.
\tag{2.3}
\]

Conversely, a proposed linear transport \((S,T)\) cannot be used to inherit
relation verdicts unless both identities in (2.2) have been proved.  Equality
of the coarse source value, equality of a roof key, or a permutation of the
set (1.2) proves neither identity.

#### Proof

For every \(c\in C_0\), (2.2) gives

\[
L_1(Tc)+b_1=S(L_0c+b_0).
\tag{2.4}
\]

Since \(S\) is injective, the left side vanishes if and only if the right
side does.  Since \(T\) is bijective, this proves (2.3).  The converse warning
is simply the fact that (2.4), rather than (1.2), is the identity needed to
transport a zero residual. \(\square\)

### Corollary 2.2 (BASE DEFECT IS LOAD-BEARING)

Even when the correction vector space and its ordered generators are reused,
one must recompute \(b_g\).  Moreover, if the Fox/A.18 derivative is evaluated
at the base word, one must also recompute \(L_g\); replacing only a constant
named `FIXED_WORD` is not a certificate for (2.2).

## 3. Relation with the normalized Brunnian actual class

Splitting (1.4) into its two blocks gives

\[
E_gc=-h_g,
\qquad
\mathscr P_gc=-\beta_g.
\tag{3.1}
\]

If the first equation is soluble, choose a certified \(c_{0,g}\) and put

\[
H_g=\ker E_g,
\qquad
o_g=[\beta_g+\mathscr P_g(c_{0,g})]
\in Z^{\rm rel}_{3,g}/\mathscr P_g(H_g).
\tag{3.2}
\]

By v72, (3.2) is the actual normalized Brunnian obstruction.  Thus an exact
retarget does not ask whether an old successful row number still succeeds.
It rebuilds \(E_g,\mathscr P_g,h_g,\beta_g\), computes (3.2), and, when the
class is zero, materializes

\[
c_g=c_{0,g}-S_g(\beta_g+\mathscr P_g(c_{0,g})),
\qquad \mathscr P_gS_g=1.
\tag{3.3}
\]

This is also the precise finite meaning of "identify the actual class".  It
requires no unproved identification with ordinary group cohomology.

## 4. Application to the 616-letter branch

Let \(g_{20}\) be the old 20-letter base used by the 157d relative-Frattini
line, and let \(g_{616}\) be the value of

\[
w_{23}=w_2(w_3^{-1}w_2)^8.
\tag{4.1}
\]

The current independent audit finds:

1. the two bases agree at the frozen coarse PSL/G9 projection;
2. their fine \(E_3\) values differ;
3. among the complete 27-point coarse q3 source fibre, index 2 aligns the
   fine \(E_3\) value (on either multiplication side);
4. no one of those 27 translations aligns all five \(E_4\) coface values;
5. for index 2, four of the five coarse coface coordinates remain nontrivial
   (only slot 3 agrees).

Items 3--5 are a direct failure of the naive choice \(S=T=1\) in (2.2).
They do **not** prove that the 616-letter branch has no correction.  They prove
that the old positive q3 index, old Fox right-hand side, frozen inverse tuple,
or old target-6 dual certificate cannot be inherited.

For the existing target-6 column-generation engine, an authenticated retarget
must therefore regenerate at least:

\[
\begin{gathered}
\text{the target-6 words and normalized inverse fibre},\quad
\text{the source-preflight anchor and fixed }B_1,\\
\text{the initial target, all 109 raw gradients/parents},\quad
\text{and every hash or validator literal derived from }g_{20}.
\end{gathered}
\tag{4.2}

The sparse reducer, correlation algorithm, transaction discipline and the
registered 108 seed family may be reused as algorithms/data types after their
new inputs pass authentication.  The 108 seeds are only a registered positive
family, not the full relative-Frattini quotient \(J_H/J_\Phi\).

## 5. Typed outcomes of the retargeted finite experiment

The 616-letter computation has exactly the following safe interpretations.

* A replayed solution in the registered family is an explicit one-edge
  successor for that finite branch, after the marking/charming/onto gates pass.
* A dual separator after complete \(D_2\) column generation excludes solutions
  only in the registered 108-seed correction family at the pinned roof and
  target.  It is not a full-\(H_3\) or global obstruction.
* Exhausting the old 4096-word dictionary without a solution is
  `UNKNOWN`, because that dictionary is not \(J_H/J_\Phi\).
* None of these finite outcomes identifies (4.1) with the projection of the
  abstract profinite \(F_{07}^{\mathcal C}\), or proves all-stage naturality.

The fixed frontier is therefore

```text
616 COARSE q3 SOURCE FIBRE:                  COMPLETE (27)
OLD-BASE RELATION-VERDICT TRANSPORT:          REFUTED
616 NORMALIZED BRUNNIAN CLASS (3.2):          NOT YET COMPUTED
616 REGISTERED-FAMILY SUCCESSOR:              IN PROGRESS / UNKNOWN
FULL RELATIVE-FRATTINI SUCCESSOR TOTALITY:     OPEN
COFINAL COMPATIBLE R07 LIFT:                  NOT YET CONSTRUCTED
IHARA WITNESS:                                NOT DECLARED
```


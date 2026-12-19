# A.18 typed-core audit for the 972 roof (v1)

Date: 2026-08-17  
Scope: paper audit only; no local GAP run.  The only new file written is this
report.

## Verdict first

Let (q:PB_3\twoheadrightarrow Q_0=PB_3/M) be the marked roof quotient,
with

\[
q(x_{12})=X,\qquad q(x_{23})=Y,
\qquad q(x_{13})=X^{-1}Y^{-1} \quad\text{after }q(c)=1.
\]

The accepted roof data give
\(\operatorname{ord}(X)=\operatorname{ord}(Y)=18\) and
\(M_{\rm ord}=18\).  (The \(PSL(2,8)\) components have order \(9\);
the \(G_9\) components make the marked products have order \(18\).)

For
\[
N_3:=\bigcap_{i=1}^4\bigcap_{\phi\in\Phi}
(p_i\phi)^{-1}(M),
\]
the literal A.18 calculation gives
\[
N_3\cap\langle c\rangle=\langle c^{18}\rangle.
\]
Thus the central index is forced:
\[
d=18.
\]

However, the paper formulas alone do **not** prove
\(N_3\cap F_2=M_F\).  The exact statement is
\[
N_3\cap F_2
=\bigcap_{i,\phi}\ker\bigl(q\circ p_i\phi\vert_{F_2}\bigr)
\subseteq M_F.
\]
Equality is precisely the missing all-20 F2 descent gate.  Therefore the
paper does not by itself justify either
\[
PB_3/N_3\cong Q_0\times C_{18}
\quad\text{or}\quad N_{3,\rm ord}=18.
\]

Conditionally, if the all-20 F2 descent gate is supplied, then one does get
\[
N_3=M_F\times\langle c^{18}\rangle,
\qquad PB_3/N_3\cong Q_0\times C_{18},
\qquad N_{3,\rm ord}=18.
\]
This is a conditional theorem, not a paper-only conclusion.

## 1. Literal paper formulas

The PDF page references below are to Dolgushev--Le--Lorenz,
*What are GT-shadows?*, arXiv:2008.00066v2, SHA256
`c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33`
(the canonical SHA256 is
`c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33`).
The PDF image of printed p.44 shows
\[
c=x_{23}x_{12}x_{13}=x_{12}x_{13}x_{23}=(\sigma _1\sigma _2)^3,
\tag{A.5}
\]
and (PB_3=F_2\times\langle c\rangle), with (F_2=\langle x_{12},x_{23}\rangle).

The PDF image of printed p.49 gives the five cofaces:
\[
\begin{array}{c|ccc}
\phi&x_{12}&x_{23}&x_{13}\\ \hline
\phi_{123}&x_{12}&x_{23}&x_{13}\\
\phi_{234}&x_{23}&x_{34}&x_{24}\\
\phi_{12,3,4}&x_{13}x_{23}&x_{34}&x_{14}x_{24}\\
\phi_{1,23,4}&x_{12}x_{13}&x_{24}x_{34}&x_{14}\\
\phi_{1,2,34}&x_{12}&x_{23}x_{24}&x_{13}x_{14}.
\end{array}
\tag{A.18}
\]
The four (PB_2\)-maps in the same image are A.19 and are not the four
deletions (p_i:PB_4\to PB_3) used here.

The defining B3 equations that must be checked for a lift are the literal
paper equations (PDF p.13):
\[
\sigma _1x_{12}^{m}f^{-1}\sigma _2x_{23}^{m}f
=f^{-1}\sigma _1\sigma _2(x_{13}x_{23})^m,
\tag{2.18}
\]
\[
f^{-1}\sigma _2x_{23}^{m}f\,\sigma _1x_{12}^{m}
=\sigma _2\sigma _1(x_{12}x_{13})^m f.
\tag{2.19}
\]
They are equations in (B_3/N_{PB_3}), not merely equations in the
centre-killed (F_2/M_F) factor.  A GT-pair also has to satisfy the full
pentagon (2.20); a charming B3 lift additionally needs the commutator
representative and the onto condition for (T_{m,f}^{PB_3}).

## 2. The twenty centre images

Write (x=x_{12}), (y=x_{23}), and apply the four literal deletions to the
five A.18 rows.  Reducing the target (PB_3/M) with (c=1), the centre word
images are:

\[
\begin{array}{c|ccccc}
p_i\backslash\phi&123&234&12,3,4&1,23,4&1,2,34\\ \hline
1&X&1&1&X^{-1}&Y^{-1}\\
2&X&Y&1&1&Y^{-1}\\
3&X&Y&X^{-1}&1&1\\
4&1&Y&X^{-1}&Y^{-1}&1.
\end{array}
\tag{C}
\]

For example, the ((1,23,4)) row sends the source centre to
(x^{-1}) after using (x_{13}=x^{-1}y^{-1}c), while the identity row
(p_4\phi_{123}) sends (c) to (c).  This is a direct A.5/A.18 word
calculation; it does not use the former “direct/cyclic cancellation” claim.

Since (p_4\phi_{123}=\mathrm{id}_{PB_3}),
\(N_3\subseteq M\).  Since (c\in M) but the table contains (X) and
(Y),
\[
c^n\in N_3
\Longleftrightarrow X^n=Y^n=1
\Longleftrightarrow 18\mid n.
\]
This proves (N_3\cap\langle c\rangle=\langle c^{18}\rangle), hence
the central index (d=18), without a GAP calculation.

For completeness, the corresponding centre-killed (F_2) substitutions
((1=x_{12}), (2=x_{23}), and a minus sign means inverse) are:

\[
\begin{array}{c|c|cc}
i&\phi&h(x_{12})&h(x_{23})\\ \hline
1&123&1&x\\
1&234&x&y\\
1&12,3,4&x&y\\
1&1,23,4&1&x^{-1}\\
1&1,2,34&1&y^{-1}\\
2&123&1&1\\
2&234&1&y\\
2&12,3,4&x&y\\
2&1,23,4&x&y\\
2&1,2,34&1&1\\
3&123&x&1\\
3&234&1&1\\
3&12,3,4&1&1\\
3&1,23,4&x&y\\
3&1,2,34&x&y\\
4&123&x&y\\
4&234&y&1\\
4&12,3,4&x^{-1}&1\\
4&1,23,4&y^{-1}&1\\
4&1,2,34&x&y.
\end{array}
\tag{F}
\]

Table (F) is only the quotient-level substitution table.  It proves the
F2 gate only after every defining relator of (M_F) is shown to map to
the identity in (Q_0); it is not a replacement for the full central
coordinate check.

## 3. What is and is not determined about (N_3\)

Set (A:=N_3\cap F_2).  The identity composite gives (A\subseteq M_F).
For the reverse inclusion, one must prove, for every one of the twenty
composites (h=p_i\phi),
\[
q(h(M_F))=1.
\tag{F2-desc}
\]
Equivalently, all twenty induced substitutions on (F_2) must descend to
the marked finite quotient (Q_0).  The centre table (C) is not a proof of
(F2-desc), and a centre-killed relator check is not a full PB3 check.

If (F2-desc) holds, then (M_F\le N_3), and (c^{18}\in N_3).  Conversely,
for (fc^k\in N_3\), the identity row first gives (f\in M_F), while any
row with centre image (X) or (Y) gives (18\mid k).  Hence in this
conditional branch
\[
N_3=M_F\times\langle c^{18}\rangle,
\quad PB_3/N_3\cong (F_2/M_F)\times C_{18}
\cong Q_0\times C_{18}.
\]

If (F2-desc) fails, then (A<M_F), and the quotient is not determined by
the roof quotient (Q_0).  In particular, one cannot infer a direct product
or compute (N_{3,\rm ord}) from (M_{\rm ord}) alone.  The only unconditional
formula is
\[
N_{3,\rm ord}
=\operatorname{lcm}\bigl(\operatorname{ord}(xN_3),
\operatorname{ord}(yN_3),18\bigr)\ge18.
\]

There is also a separate B3-normality/type gate: an arbitrary intersection
of these preimages is not automatically an object of
\(\mathrm{NFI}_{PB_3}(B_3)\).  Until B3-normality and finite-index typing are
proved, “GT(N3)” and its reduction fibres are not well-typed.

## 4. The 972 lift question

Assume, only for this paragraph, that the conditional branch holds and that
(N_3\) is B3-normal of finite index.  Then the reduction (N_3\le M) has
the same (m)-modulus (18) and the same F2 residue modulus (M_F), so a
base target ([m,f]\in GT(M)) has at most one candidate lift residue
([m,f]_{N_3}).  It is a genuine B3-gentle lift exactly when this candidate
satisfies, in (PB_3/N_3\),

1. both literal hexagons (2.18) and (2.19);
2. the full pentagon (2.20);
3. the charming commutator condition (f\in[F_2,F_2]) modulo (N_{3,F_2});
4. the onto condition for (T_{m,f}^{PB_3}:B_3\to B_3/N_3).

The old direct/cyclic argument verifies at most the (Q_0)-projection of
(2.18)--(2.19).  It does not verify the new (C_{18}) coordinate.  Thus it
cannot establish 972/972 lifts.  In the direct-product branch the precise,
target-independent formulation is:
\[
\text{all 972 fibres are nonempty}
\Longleftrightarrow
\text{the central (C_{18})-defects of (2.18), (2.19), (2.20)
vanish for every }[m,f]\in GT(M),
\]
with charming and onto also holding.  A single nonzero defect gives the
corresponding empty fibre.  No paper argument supplied here proves that all
these defects vanish.

Without (F2-desc), the exact target-independent obstruction is simply
\[
\operatorname{Im}\bigl(GT^{\heartsuit}(N_3)\to GT(M)\bigr)\ne GT(M),
\]
equivalently an empty fibre among the 972 targets; but even defining this map
requires the missing B3-normality/type gates.  Nothing here implies B4
genuineness, a pentagon obstruction for the universal profinite group, or an
A certificate.

## Final classification

* **Proved from A.5/A.18 and the marked roof orders:** (d=18), and
  (N_3\cap\langle c\rangle=\langle c^{18}\rangle).
* **Conditional on the all-20 F2 descent gate:**
  (N_3\cap F_2=M_F), (PB_3/N_3\cong Q_0\times C_{18}), and
  (N_{3,\rm ord}=18).
* **Not proved:** the all-20 F2 descent gate, B3-normality/type, any
  972/972 lift assertion, or any B4 genuine/A conclusion.

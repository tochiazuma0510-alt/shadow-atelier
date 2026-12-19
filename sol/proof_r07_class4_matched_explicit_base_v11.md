# R07 class-4 matched explicit base v11

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`.

This note improves `sol/proof_r07_filtered_normalizer_base_v10.md`.  A single
PSL-trivial seventh-power correction to the conjugator raises the normalizing
commutator from \(\gamma _4F_2\) to \(\gamma _5F_2\).  The resulting explicit
R07 representative agrees with the pure dihedral core through nilpotency
class four.

## 1. Closed words retained from v10

Put

\[
p=k_1,
\qquad q=k_2,
\qquad T=pqp^3,
\qquad V_a=q^{-a}Tq^a.
\tag{1.1}
\]

The marked projective transformations are

\[
T(t)=t+1,
\qquad V_a(t)=t+3^a.
\tag{1.2}
\]

Define

\[
S:=V_2,
\qquad
W:=pV_1,
\qquad
D_7:=q^4V_5,
\qquad
H_0:=V_4WD_7T.
\tag{1.3}
\]

As proved in v10,

\[
S(t)=t+5,
\qquad
H_0(t)=\frac{t}{t+7}.
\tag{1.4}
\]

The PSL image \(p\) is a 7-cycle with two fixed points, hence

\[
q_{PSL}(p^7)=1.
\tag{1.5}
\]

Because \(p=k_1\) already lies in the G36 kernel, multiplication by \(p^7\)
does not alter either the PSL or G36 transformation represented by \(H_0\).

## 2. The seventh-power conjugator correction

Set

\[
\boxed{\widehat H:=p^7H_0}
\tag{2.1}
\]

and

\[
\widehat A:=\widehat H^{-1}T\widehat H.
\tag{2.2}
\]

By (1.5), \(\widehat A\) has the same marked PSL image as the v10 word
\(A=H_0^{-1}TH_0\):

\[
q_{PSL}(\widehat A)(t)=\frac{6t+1}{t+6}.
\tag{2.3}
\]

Consequently

\[
q_{PSL}(\widehat A S)=Y^4,
\qquad
q_{PSL}([\widehat A,S])=Y^{-1}.
\tag{2.4}
\]

Thus the seventh-power correction changes only the free/pro-nilpotent gauge,
not the finite marked target.

## 3. Conjugation jet formula

Let

\[
L=\log T=L_1+L_2+L_3+O(4),
\qquad
G=\log g=G_1+G_2+O(3).
\]

For \(T^g=g^{-1}Tg\),

\[
\begin{aligned}
(\log T^g)_1&=L_1,\\
(\log T^g)_2&=L_2-[G_1,L_1],\\
(\log T^g)_3&=L_3-[G_1,L_2]-[G_2,L_1]
+\frac12[G_1,[G_1,L_1]].
\end{aligned}
\tag{3.1}

Every word under consideration has degree-one part proportional to \(X\), so
the brackets \([G_1,L_1]\) and the final double bracket vanish.

For a word in \(p,q\) with exponent ledger \((e,f)\), v10 gives

\[
G_1=-4(e+f)X,
\qquad
G_2=2(e-f)[X,Y].
\tag{3.2}

Also \(T\) has ledger \((4,1)\), hence

\[
L_1=-20X,
\qquad
L_2=6[X,Y].
\tag{3.3}

## 4. Exact cancellation through degree three

The word \(S=V_2=q^{-2}Tq^2\) is the conjugate \(T^{q^2}\).  Its conjugator
ledger is

\[
(e,f)_{q^2}=(0,2).
\tag{4.1}
\]

The v10 ledger of \(H_0\) is

\[
(e,f)_{H_0}=(17,8).
\]

After (2.1),

\[
\boxed{(e,f)_{\widehat H}=(24,8).}
\tag{4.2}
\]

Subtracting the degree-three formulas (3.1) for the two conjugators gives a
multiple of \([X,[X,Y]]\).  For a general ledger \((e,f)\) in place of
\(\widehat H\), its coefficient is, up to the common sign determined by the
subtraction order,

\[
\begin{aligned}
&[-4(e+f-2)X,,6[X,Y]]
+[2(e-f+2)[X,Y],,-20X]\\
&\hspace{25mm}=16(e-4f+8)[X,[X,Y]].
\end{aligned}
\tag{4.3}

For (4.2),

\[
24-4\cdot8+8=0.
\tag{4.4}

Therefore

\[
\log\widehat A
\equiv\log S
\pmod{\text{degree }\ge4}.
\tag{4.5}

The logarithm of their commutator has no components of degrees two, three,
or four.  Since the graded quotients of a free group are torsion-free,

\[
\boxed{
v_{(4)}:=[\widehat A,S]\in\gamma _5F_2.
}
\tag{4.6}

This is the load-bearing class-4 matching statement.

## 5. Explicit class-4 matched R07 representative

Define

\[
\boxed{
f_{07}^{(4)}:=\chi_{07}[\widehat A,S],
}
\tag{5.1}

with the closed substitutions (1.1), (1.3), (2.1), and (2.2).  Equations
(2.4) and the G36-kernel property give

\[
q(f_{07}^{(4)})=(g_{07},1,0),
\tag{5.2}

the exact R07 K2 class.  Equation (4.6) gives the stronger congruence

\[
\boxed{
f_{07}^{(4)}\equiv\chi_{07}\pmod{\gamma _5F_2}.
}
\tag{5.3}

In particular, using v6,

\[
\boxed{
\log f_{07}^{(4)}=h_3+O(5)
}
\tag{5.4}

with no degree-four term.  Therefore both canonical hexagons of
\(f_{07}^{(4)}\) lie in \(\gamma _5F_2\), exactly as for the pure core.  Its
ordered pentagon agrees with that of the core through degree four under every
filtration-preserving coface map.

The v8/v9/v10 gauges remain useful destructive controls:

\[
\begin{array}{c|c}
\text{gauge}&\text{first correction degree}\\ \hline
\text{v8 raw-}u&2\text{ with coefficient }320\\
\text{v9 first kernel-only}&3\text{ with coefficient }-48[X,[X,Y]]\\
\text{v10 conjugate-involution}&4\\
\text{v11 seventh-power matched}&\ge5.
\end{array}
\tag{5.5}

This is an explicit R07 representative matched to the pure core through class
four.  The two canonical hexagons therefore pass through class four.  The
ordered pentagon still requires the exact class-4 replay already isolated in
v6; only after that replay passes may one call this a complete GT lift through
class four.  It is not yet a solution at all cofinal levels.

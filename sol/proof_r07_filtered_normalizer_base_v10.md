# R07 filtered normalizer base v10

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`.

This note improves the preferred gauge of
`sol/proof_r07_core_respecting_explicit_base_v9.md`.  The v9 correction lies
in \(\gamma _3F_2\); the construction below lies in \(\gamma _4F_2\).  Hence
it preserves the complete degree-three Malcev term of the pure R07 core.

## 1. Translation and affine words

Retain the notation of v9:

\[
p=k_1,
\qquad q=k_2,
\qquad T=pqp^3,
\qquad V_a=q^{-a}Tq^a.
\tag{1.1}
\]

On \(\mathbf P^1(\mathbf F_8)\),

\[
T(t)=t+1,
\qquad V_a(t)=t+3^a.
\tag{1.2}
\]

In particular put

\[
S:=V_2,
\tag{1.3}
\]

so that

\[
S(t)=t+5,
\qquad q_{PSL}(S)=s_0.
\tag{1.4}
\]

As before,

\[
W:=pV_1,
\qquad W(t)=t^{-1}.
\tag{1.5}
\]

Define a scaling by seven and a conjugator by

\[
D_7:=q^4V_5,
\qquad
H:=V_4WD_7T.
\tag{1.6}
\]

Indeed \(q^4(t)=7t+2\), while \(V_5(t)=t+2\), so

\[
D_7(t)=7t.
\tag{1.7}
\]

Successively,

\[
t\xmapsto{V_4}t+7
\xmapsto{W}\frac1{t+7}
\xmapsto{D_7}\frac7{t+7}
\xmapsto{T}\frac{t}{t+7}.
\]

Thus

\[
H(t)=\frac{t}{t+7}.
\tag{1.8}
\]

## 2. Two conjugate involutions whose product is \(Y^4\)

Set

\[
A:=H^{-1}TH.
\tag{2.1}
\]

Conjugating the translation \(T(t)=t+1\) by (1.8) gives

\[
A(t)=\frac{6t+1}{t+6}.
\tag{2.2}
\]

Both \(A\) and \(S\) are involutions.  Their product is

\[
A(t)\xmapsto{S}A(t)+5
=\frac{3t+2}{t+6},
\tag{2.3}
\]

which is exactly the marked transformation \(Y^4\).  Therefore define

\[
R:=AS.
\tag{2.4}
\]

Then

\[
q_{PSL}(R)=Y^4,
\qquad
q_{PSL}(S)=s_0,
\qquad
[Y^4,s_0]=Y^{-1}.
\tag{2.5}
\]

There is also an exact simplification in the free group:

\[
[R,S]=[AS,S]=[A,S].
\tag{2.6}
\]

No involution relation for the free words is used in (2.6); it is the general
identity \([ab,b]=[a,b]\).

## 3. Filtration calculation

The two kernel words have degree-two Malcev expansions

\[
\log k_1=-4X+2[X,Y]+O(3),
\qquad
\log k_2=-4X-2[X,Y]+O(3).
\tag{3.1}
\]

This follows directly from the signed words by the degree-two BCH area sum.
Since their linear parts are collinear, a word with exponent ledger
\((e_p,e_q)\) has

\[
\log w
=-4(e_p+e_q)X
+2(e_p-e_q)[X,Y]
+O(3).
\tag{3.2}
\]

Conjugation does not change the exponent ledger.  Hence

\[
\begin{array}{c|cc}
 &e_p&e_q\\ \hline
T&4&1\\
S=V_2&4&1\\
A=H^{-1}TH&4&1\\
R=AS&8&2.
\end{array}
\tag{3.3}
\]

Equations (3.2)--(3.3) give

\[
\begin{aligned}
\log A&=-20X+6[X,Y]+O(3),\\
\log S&=-20X+6[X,Y]+O(3),\\
\log R&=-40X+12[X,Y]+O(3).
\end{aligned}
\tag{3.4}
\]

Thus the degree-one and degree-two parts of \(\log A\) and \(\log S\) are
identical.  The logarithm of their commutator (2.6) has no terms of degrees
two or three.  Since the graded quotients of the free group are torsion-free,

\[
\boxed{v_\dagger:=[R,S]=[A,S]\in\gamma _4F_2.}
\tag{3.5}
\]

For comparison, the v8 gauge begins in degree two with coefficient \(320\),
and the v9 gauge has

\[
\log v_*=-48[X,[X,Y]]+O(4).
\tag{3.6}
\]

The latter follows from v9's ledgers
\((17,5)\), \((4,1)\) and (3.2).  Thus (3.5) is a strict filtration
improvement, not just a shorter word choice.

## 4. Preferred filtered R07 base

Define

\[
\boxed{
f_{07}^{\dagger}:=\chi_{07}[A,S],
}
\tag{4.1}

where every factor is the closed word (1.1), (1.3), (1.5), (1.6), and
(2.1).  All of \(A,S\) lie in the G36 kernel, and C3 is abelian.  Hence

\[
q([A,S])=(1,Y^{-1},0),
\qquad
q(f_{07}^{\dagger})=(g_{07},1,0),
\tag{4.2}

the exact R07 class.

By v6,

\[
\log\chi_{07}=h_3+O(5),
\qquad h_3=[X+Y,[X,Y]].
\]

Combining this with (3.5) gives the important filtered conclusion

\[
\boxed{
\log f_{07}^{\dagger}=h_3+O(4).
}
\tag{4.3}
\]

More precisely, its degree-three term is exactly \(h_3\); its degree-four
term is the as-yet uncomputed leading term of \([A,S]\).  Therefore both
degree-three hexagon rows and the degree-three linear pentagon remain blind,
just as for the pure core.  The first genuinely new datum is the joint
degree-four residual of (4.1).

This is the preferred explicit base for the next computation.  It is still a
B3 representative, not an all-level compatible lift.


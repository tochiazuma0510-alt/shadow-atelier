# R07 fully explicit literal base lift v8

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`.

This note supersedes the remaining-search paragraph of
`sol/proof_r07_explicit_normalizer_lift_v7.md`.  No BFS choice is needed: the
normalizer lift has a closed finite word in the two pinned G36-kernel words.

## 1. Inputs

Let

\[
\chi=\chi_{07}=[x,y][y,y^{-1}x^{-1}]^{-1},
\qquad
u=\chi^{-1}f_{07}^{\rm raw}.
\tag{1.1}
\]

The marked values are

\[
q(\chi)=(g_{07},Y,0),
\qquad
q(u)=(1,Y^{-1},0),
\tag{1.2}
\]

where

\[
g_{07}=[[4,0],[32,0],[0,0]],
\qquad
Y=(2,6,7,5,8,4,1,9,3).
\tag{1.3}
\]

The two pinned G36-kernel words and their PSL images are

\[
\begin{aligned}
k_1&=x^{-1}yx^{-2}y^{-1}x^{-1},
&p&=(5,1,4,8,7,6,3,2,9),\\
k_2&=x^{-1}y^{-1}x^{-2}yx^{-1},
&q&=(1,9,6,3,4,2,5,8,7).
\end{aligned}
\tag{1.4}
\]

All permutations use the right-action convention
\(i^{ab}=(i^a)^b\).

## 2. A closed word for the inversion involution

Direct multiplication gives

\[
t_1:=pqp^3=(1,3,2,5,4,7,6,9,8).
\tag{2.1}
\]

In the projective-line labelling this is the characteristic-two translation
\(a\mapsto a+1\).  Also

\[
q^2=(1,7,2,6,3,9,4,8,5),
\qquad
q^{-2}=(1,3,5,7,9,4,2,8,6).
\tag{2.2}
\]

Therefore

\[
q^{-2}t_1q^2
=(1,7,6,9,8,3,2,5,4)
=:s_0.
\tag{2.3}
\]

Equivalently the following literal free word has PSL image \(s_0\):

\[
\boxed{
S:=k_2^{-2}k_1k_2k_1^3k_2^2.
}
\tag{2.4}
\]

Because \(k_1,k_2\) lie in the G36 kernel, so does \(S\).  Its C3 coordinate
need not be prescribed.

The permutation \(s_0\) is an involution and reverses the 9-cycle \(Y\):

\[
s_0^2=1,
\qquad s_0Ys_0=Y^{-1}.
\tag{2.5}
\]

Consequently

\[
\boxed{[Y^4,s_0]=Y^8=Y^{-1}}.
\tag{2.6}
\]

Equations (2.1)--(2.6) are a nine-point multiplication table proof; no
classification theorem or search-exhaustiveness claim is required.

## 3. The fully explicit R07 representative

From (1.2),

\[
R:=u^{-4}
\quad\Longrightarrow\quad
q(R)=(1,Y^4,0).
\tag{3.1}
\]

Set

\[
v:=[R,S]=[u^{-4},k_2^{-2}k_1k_2k_1^3k_2^2].
\tag{3.2}
\]

Both \(R\) and \(S\) have trivial G36 image, and C3 is abelian.  By (2.6),

\[
q(v)=(1,Y^{-1},0).
\tag{3.3}
\]

Thus

\[
\boxed{
\widetilde f_{07}
=\chi_{07}
\Big[(\chi_{07}^{-1}f_{07}^{\rm raw})^{-4},
k_2^{-2}k_1k_2k_1^3k_2^2\Big].
}
\tag{3.4}
\]

Its marked value is exactly

\[
q(\widetilde f_{07})=(g_{07},1,0)=q(f_{07}^{\rm raw}).
\tag{3.5}
\]

Moreover \(\chi_{07}\) and \(v\) are literal commutators, so

\[
\boxed{\widetilde f_{07}\in[F_2,F_2]}.
\tag{3.6}
\]

This proves the existence of a fully explicit literal B3 representative of
R07 without invoking a finite-search output.  Free reduction, word length,
SHA-256, and independent marked replay remain certificate work, not missing
mathematics.

## 4. Relation to the all-level lift

The constant-core branch can now be based on the fixed finite word (3.4):

\[
f_n=\widetilde f_{07}c_n,
\qquad
c_n\in(K2)_{F_2}\cap[F_2,F_2].
\tag{4.1}
\]

At each chief refinement, one chooses

\[
c_{n+1}=c_nw_{n+1}
\tag{4.2}
\]

with the **same** \(w_{n+1}\) solving the two canonical hexagons and ordered
pentagon, plus all side gates.  Thus the earlier ambiguity about a literal
starting lift is closed.  What remains open is the joint solvability and
compatibility of (4.2) at every cofinal stage.

The next exact datum is the first nonzero canonical residual of (3.4).  If a
complete typed correction fibre at that degree is empty, R07 is a dead/fake
branch.  If compatible nonempty fibres persist on a cofinal nested ladder,
the inverse limit gives the candidate Ihara witness.


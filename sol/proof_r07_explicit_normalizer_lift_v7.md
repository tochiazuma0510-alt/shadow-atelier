# R07 explicit normalizer lift v7

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`.

This note strengthens `sol/proof_r07_cofinal_branch_attempt_v6.md`.  The
normalizing commutator search is reduced from an arbitrary \(504^2\) search to
one canonical BFS target in the 504-element marked \(PSL(2,8)\).

## 1. Fixed marked data

Use

\[
\chi=\chi_{07}=[x,y][y,y^{-1}x^{-1}]^{-1},
\]

and let \(f^{\rm raw}_{07}\) be the immutable R07 word with SHA-256

```text
6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00
```

from
`search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json`.  Put

\[
u:=\chi^{-1}f^{\rm raw}_{07}.
\tag{1.1}
\]

The marked calculations in v6 give

\[
q_{G36}(u)=1,
\qquad q_{PSL}(u)=Y^{-1},
\qquad q_{C_3}(u)=0,
\tag{1.2}
\]

where

\[
Y=(2,6,7,5,8,4,1,9,3)
\tag{1.3}
\]

in the right-action one-line convention.  Notice that \(u\) need not lie in
\([F_2,F_2]\); its role below is only as the first entry of a commutator.

## 2. A canonical inversion involution

The cycle of \(Y\) is

\[
Y=(1\ 2\ 6\ 4\ 5\ 8\ 9\ 3\ 7).
\tag{2.1}
\]

Define

\[
s_0=(2\ 7)(3\ 6)(4\ 9)(5\ 8)
=(1,7,6,9,8,3,2,5,4).
\tag{2.2}
\]

Direct permutation multiplication gives

\[
s_0^2=1,
\qquad s_0Ys_0=Y^{-1}.
\tag{2.3}
\]

Moreover \(Y\) is an element of order \(q+1=9\) in the natural projective
action of \(PSL(2,8)\).  The normalizer of this nonsplit torus is dihedral of
order \(18\); its nontrivial Weyl element acts by inversion.  Hence the nine
reflections of the cycle (2.1), including the explicitly pinned \(s_0\), lie
in the marked \(PSL(2,8)\).  This membership will also be independently
certified by the finite BFS below, so no classification fact is load-bearing
for the final certificate.

## 3. The normalizing commutator

Since \(s_0\) inverts \(Y\),

\[
[Y^a,s_0]=Y^{2a}
\tag{3.1}
\]

for the convention \([a,b]=aba^{-1}b^{-1}\).  Taking \(a=4\) gives

\[
\boxed{[Y^4,s_0]=Y^8=Y^{-1}}.
\tag{3.2}
\]

By (1.2), the explicit free word

\[
R:=u^{-4}
\tag{3.3}
\]

lies in the G36 kernel and has PSL image \(Y^4\).

The ordinary preregistration pins the two G36-kernel words

\[
k_1=x^{-1}yx^{-2}y^{-1}x^{-1},qquad
k_2=x^{-1}y^{-1}x^{-2}yx^{-1},
\tag{3.4}
\]

whose PSL projections generate the full 504-element group.  Therefore a
right-Cayley BFS supplies a concrete word

\[
S=S(k_1^{\pm1},k_2^{\pm1})
\quad\text{such that}\quad
q_{PSL}(S)=s_0.
\tag{3.5}
\]

Every such \(S\) remains in the G36 kernel.  Its C3 value is irrelevant to a
commutator.  Set

\[
v:=[R,S]=[u^{-4},S].
\tag{3.6}
\]

Then (3.2)--(3.5) imply

\[
q_{G36}(v)=1,
\qquad q_{PSL}(v)=Y^{-1},
\qquad q_{C_3}(v)=0.
\tag{3.7}
\]

Finally define

\[
\boxed{
\widetilde f_{07}:=\chi\,[u^{-4},S],
\qquad
\widetilde u_{07}:=[u^{-4},S].
}
\tag{3.8}
\]

Both factors in (3.8) are literal commutator words, and their marked product
is

\[
q_2(\widetilde f_{07})
=\bigl([[4,0],[32,0],[0,0]],1,0\bigr),
\tag{3.9}
\]

the exact R07 class.  Thus (3.8) is the promised constructive literal
commutator lift once the single BFS word \(S\) is printed.

## 4. Size and determinism of the remaining search

Let

\[
p=q_{PSL}(k_1),\qquad q=q_{PSL}(k_2).
\]

Enumerate the marked group by right-Cayley BFS with fixed step order

```text
p, p^-1, q, q^-1
```

and stop when \(s_0\) is first reached.  At most 504 states and 2016 directed
edges are inspected.  This is a small local exact calculation, not a heavy
GHA job.  The output is the signed \(k_1,k_2\)-word for \(S\), followed by
literal substitution of (3.4), free reduction of (3.8), and independent
marked replay.

The complete typed correction fibre may be large; that later stage may be
sent to GHA under the parent-broker rules.  No workflow modification is
needed or authorized by this note.

## 5. Effect on the cofinal construction

After (3.8), the unknown compatible sequence can be written without the raw
BFS representative:

\[
f_n=\chi\,[u^{-4},S]c_n,
\qquad
c_n\in(K2)_{F_2}\cap[F_2,F_2]
\tag{5.1}
\]

on the constant-core \(s=0\) branch.  The exact one-step equations of v6 §7
then determine \(c_{n+1}=c_nw_{n+1}\) jointly from the two hexagons and the
ordered pentagon.

What (3.8) proves is an explicit literal **B3 base representative** of R07.
It does not prove that every joint correction equation has a solution.  A
single empty complete typed fibre kills this branch; a compatible branch on a
cofinal nested ladder would yield the desired profinite lift.


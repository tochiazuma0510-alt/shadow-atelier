# R07 compatible cofinal branch construction — first exact obstruction analysis v6

Author: Sol / 2026-08-25

Status: paper-proof candidate. No Lean certificate; `verified=false`.

This note continues `proof_r07_constant_core_relative_lift_v5.md` and
`proof_relative_dihedral_b3_and_b4_small_window_v3.md`.  It does **not**
assert existence of a compatible branch or an Ihara counterexample.  Its
purpose is to put the first correction step in the right free-group
representative and to determine what the class-4 calculation can and cannot
see.

## 0. Result in one page

Put

\[
[a,b]=aba^{-1}b^{-1},\qquad z=y^{-1}x^{-1},\qquad
\chi=\chi_{07}=[x,y][y,z]^{-1}.
\]

The following statements are proved below.

1. There is an exact free-group identity
   \[
   \boxed{\chi=[[x,y],x^{-1}y^{-1}]},
   \]
   hence \(\chi\in\gamma _3F_2\).
2. In the completed free Lie algebra, with \(X=\log x\), \(Y=\log y\),
   \(A=[X,Y]\), and \(S=X+Y\),
   \[
   \boxed{\log\chi=[S,A]+O(5)}.
   \]
   In particular the degree-4 component is exactly zero.
3. For the **canonical** simplified hexagon order in the Week-1 definition,
   \[
   \boxed{\chi\theta(\chi)\in\gamma _5F_2},\qquad
   \boxed{\tau^2(\chi)\tau(\chi)\chi\in\gamma _5F_2}.
   \]
   Thus class 4 cannot kill the R07 core by either hexagon.  The second
   statement is not a telescoping identity; it uses the filtered degree-4
   contribution of \(\tau\) and Jacobi.
4. The immutable BFS word representing R07 has exponent sums
   \((-8,-4)\).  It represents a charming class in the finite quotient, but
   it is not itself a word of \([F_2,F_2]\).  Before a constructive
   \(\lambda=1\) lift is attempted, it must be replaced by an explicit word
   \(\widetilde f_{07}\in[F_2,F_2]\) in the same marked K2 class.  The
   existing marked data reduce this normalization to one finite commutator
   search in \(PSL(2,8)\).
5. Once normalized, the next lift \(f'=fw\) is governed by two exact
   correction identities, together with the ordered pentagon equation.  At
   an elementary abelian chief factor these form **one joint affine system**;
   separate solvability of its three rows is insufficient.

Consequently the class-4 computation is favourable but is not a compatible
cofinal lift.  The first executable step is the construction of
\(\widetilde f_{07}\), followed by exact residual measurement and full typed
fibre enumeration at the first degree where a residual is nonzero.

## 1. Canonical equations and an erratum to task 161

The canonical simplified B3 equations for \(f\in[F_2,F_2]\) are

\[
H_\theta(f):=f\theta(f)=1,
\tag{1.1}
\]

\[
H_{\tau,m}(f):=\tau^2(g)\tau(g)g=1,
\qquad g=y^m f,
\tag{1.2}
\]

where

\[
\theta(x)=y,\quad\theta(y)=x,\qquad
\tau(x)=y,\quad\tau(y)=y^{-1}x^{-1}.
\tag{1.3}
\]

These are the orders recorded in `docs/week1-定義ノート.md`.  The formulas
`theta(f)*f`, `g*tau(g)*tau^2(g)`, and `g=f*y^m` in the first version of
task 161 are not the canonical source formulas.  Reversing (1.2) is not an
innocent display change.  All calculations below use (1.1)--(1.3).

For R07, \(m=0\), so (1.2) is

\[
H_\tau(f)=\tau^2(f)\tau(f)f.
\tag{1.4}
\]

## 2. The core is an exact weight-three commutator

Let \(a=[x,y]\), and use the convention \(a^h=h^{-1}ah\).  Directly,

\[
[y,z]
=y(y^{-1}x^{-1})y^{-1}(xy)
=x^{-1}y^{-1}xy
=a^{yx}.
\tag{2.1}
\]

Therefore

\[
\begin{aligned}
\chi
 &=a(a^{yx})^{-1}\\
 &=a(x^{-1}y^{-1})a^{-1}(yx)\\
 &=[a,x^{-1}y^{-1}]
 =[[x,y],x^{-1}y^{-1}].
\end{aligned}
\tag{2.2}
\]

Since \(a\in\gamma _2F_2\), (2.2) gives

\[
\chi\in[\gamma _2F_2,F_2]=\gamma _3F_2.
\tag{2.3}
\]

This is stronger and cleaner than recognizing weight three only after a
Magnus expansion.

## 3. Malcev logarithm through degree four

Work in the degree-completed free Lie algebra over \(\mathbf Q\).  Put

\[
X=\log x,\quad Y=\log y,\quad A=[X,Y],\quad S=X+Y,
\quad h_3=[S,A].
\tag{3.1}
\]

Let

\[
U=\log[x,y],\qquad V=\log(x^{-1}y^{-1}).
\]

The BCH commutator and product formulas give

\[
U=A+\frac12[S,A]+O(4),
\qquad
V=-S+\frac12A+O(3).
\tag{3.2}
\]

By (2.2), \(\chi=[e^U,e^V]\).  Since \(U\) starts in degree two,

\[
\log\chi=[U,V]+\frac12[V,[U,V]]+O(5).
\tag{3.3}
\]

The degree-three term is

\[
[A,-S]=[S,A]=h_3.
\tag{3.4}
\]

There are only two possible degree-four contributions.  They cancel:

\[
\left[\frac12h_3,-S\right]
=\frac12[S,h_3],
\qquad
\frac12[-S,h_3]
=-\frac12[S,h_3].
\tag{3.5}
\]

The term \([A,\frac12A]\) is zero.  Hence

\[
\boxed{\log\chi=h_3+O(5)}.
\tag{3.6}
\]

In particular, the R07 core is a discrete realization, through class four,
of the classical unique degree-three hexagon direction \(h_3\).

## 4. Both canonical hexagons are blind through class four

### 4.1 The \(\theta\)-hexagon

Swapping \(X,Y\) fixes \(S\) and sends \(A\) to \(-A\).  Therefore

\[
\theta_*(h_3)=-h_3.
\tag{4.1}
\]

By (3.6), and because BCH brackets of degree-three terms begin in degree six,

\[
\log\bigl(\chi\theta(\chi)\bigr)=h_3-h_3+O(5)=O(5).
\]

Thus

\[
\boxed{H_\theta(\chi)=\chi\theta(\chi)\in\gamma _5F_2}.
\tag{4.2}
\]

### 4.2 The \(\tau\)-hexagon

Here it is essential not to replace \(\tau\) by its associated-graded map.
The filtered logarithmic action is

\[
\tau_\bullet(X)=Y,
\qquad
\tau_\bullet(Y)=\log(y^{-1}x^{-1})
=-S-\frac12A+O(3).
\tag{4.3}
\]

Put

\[
p=[X,A],\qquad q=[Y,A],\qquad h_3=p+q.
\tag{4.4}
\]

From (4.3), keeping all terms of degree at most four,

\[
\tau_\bullet(h_3)
=-p+\frac12[X,q]+O(5),
\tag{4.5}
\]

and applying \(\tau\) once more,

\[
\tau_\bullet^2(h_3)
=-q-\frac12[Y,p]+O(5).
\tag{4.6}
\]

The degree-three terms in
\(\tau_\bullet^2(h_3)+\tau_\bullet(h_3)+h_3\) cancel.  Its degree-four
part is

\[
\frac12\bigl([X,q]-[Y,p]\bigr)
=\frac12[[X,Y],A]
=\frac12[A,A]
=0,
\tag{4.7}
\]

where the middle equality is Jacobi.  Again, BCH cross-brackets start in
degree six.  Therefore

\[
\boxed{H_\tau(\chi)=\tau^2(\chi)\tau(\chi)\chi
\in\gamma _5F_2}.
\tag{4.8}
\]

Equation (4.8) is only a class-4 statement.  The forward product
\(\chi\tau(\chi)\tau^2(\chi)\) may telescope for a coboundary-shaped word,
but that is not the canonical order (1.4), and it is not used here.

## 5. Pentagon status

The degree-three linear pentagon is blind to the direction \(h_3\); this is
the `D3-BLIND` calculation recorded in
`docs/notes/hs_prop7_translation_v1.md`.  Hence the ordered pentagon defect of
the core has no degree-three term.

The p=7 class-4 calculation recorded in `sol/sol_reply_106_math33.md`
(`PRE-1`, corrected `PRE-2'`) is strong evidence that the corresponding
class-4 representative also passes the ordered pentagon in that particular
window.  It is not, by itself, an integral all-prime theorem: conventions,
coface order, and reduction to that p=7 quotient must still be replayed.

Accordingly the safe ledger is

\[
\begin{array}{c|c}
\text{relation for }\chi & \text{proved depth}\\ \hline
H_\theta & \gamma _5\\
H_\tau & \gamma _5\\
\text{ordered pentagon} & \text{degree 3 vanishes; degree 4 exact replay pending.}
\end{array}
\tag{5.1}
\]

No pentagon identity in \(PB_4\), and no global lift, is claimed here.

## 6. The R07 word must first be normalized in the free group

The immutable R07 source word in the ordinary receipt is

```text
[1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-1,-1,2,-1,-1,
 -2,-1,-1,-2,-1,-1,2,-1,1,2,1,1,-2,1,-1,-2,-1,-1,2,-1]
```

with SHA-256

```text
6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00
```

Its exponent sums are

\[
\operatorname{ab}(f_{07}^{\rm raw})=(-8,-4).
\tag{6.1}
\]

Thus it is not literally in \([F_2,F_2]\).  This does not contradict the
ordinary receipt: the producer's `charming_commutator` gate says that the
**finite quotient class** lies in the derived subgroup.  It does not assert
that the chosen BFS preimage is a free commutator word.

Let

\[
q_2:F_2\twoheadrightarrow F_2/(K2)_{F_2}.
\]

For every surjection \(q:G\twoheadrightarrow Q\), one has
\(q([G,G])=[Q,Q]\).  Since the R07 class is charming, there therefore exists

\[
\widetilde f_{07}\in[F_2,F_2]
\quad\text{with}\quad
q_2(\widetilde f_{07})=q_2(f_{07}^{\rm raw}).
\tag{6.2}
\]

The next subsection makes this existence proof constructive up to a
504-element commutator search.  The computation must output one explicit
reduced word and independently replay (6.2) in every marked K2 factor.  Define

\[
\widetilde u_{07}:=\chi^{-1}\widetilde f_{07}.
\tag{6.3}
\]

Both factors in (6.3) are literal elements of \([F_2,F_2]\), and their
dihedral coordinates agree, so

\[
\widetilde u_{07}\in K^{(36)}_{F_2}\cap[F_2,F_2].
\tag{6.4}
\]

For a constructive \(s=0\), \(\lambda=1\) branch, it is then legitimate and
useful to restrict subsequent corrections to

\[
c_n\in (K2)_{F_2}\cap[F_2,F_2]
\quad\text{modulo the finer kernel}.
\tag{6.5}
\]

This is a restrictive constant-core subbranch.  The full R07 B4 fibre still
quantifies over all allowed \(s\) and correction classes and applies the
charming gate; death of (6.5) alone does not prove death of the full fibre.

### 6.1 A pinned single-commutator normalizing route

Write \(Y\) also for the marked image of the free generator \(y\) in
\(PSL(2,8)\).  The ordinary preregistration fixes the right-action
permutations

\[
X=(8,5,2,1,9,7,4,3,6),\qquad
Y=(2,6,7,5,8,4,1,9,3)
\tag{6.6}
\]

in one-line, one-based notation.  Direct multiplication with
\(i^{ab}=(i^a)^b\) gives

\[
q_{PSL}([x,y])=(4,7,8,9,5,6,1,2,3),
\]

\[
q_{PSL}([y,z])=(1,4,3,6,9,7,8,5,2),
\]

and hence

\[
q_{PSL}(\chi)=Y.
\tag{6.7}
\]

All arrays in (6.6)--(6.7), as well as the multiplication convention, are
reproducible from
`search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json` and its pinned
producer `search/d972_rung_ordinary_idx3_producer_v2.py`.

Together with the dihedral calculation and the abelian C3 factor, this says

\[
q_2(\chi)=
\bigl([[4,0],[32,0],[0,0]],Y,0\bigr),
\tag{6.8}
\]

whereas R07 is

\[
\bigl([[4,0],[32,0],[0,0]],1,0\bigr).
\tag{6.9}
\]

Thus \(\chi\) alone is **not** the full K2 representative; its only missing
correction is \((1,Y^{-1},0)\).

The same immutable preregistration fixes two Schreier words

\[
k_1=x^{-1}yx^{-2}y^{-1}x^{-1},\qquad
k_2=x^{-1}y^{-1}x^{-2}yx^{-1},
\tag{6.10}
\]

equivalently the signed lists

```text
k1 = [-1, 2,-1,-1,-2,-1]
k2 = [-1,-2,-1,-1, 2,-1].
```

Both lie in the marked G36 kernel.  Their images in
\(PSL(2,8)\times C_3\) are

\[
\begin{aligned}
q(k_1)&=((5,1,4,8,7,6,3,2,9),1),\\
q(k_2)&=((1,9,6,3,4,2,5,8,7),1),
\end{aligned}
\tag{6.11}
\]

and the preregistered closure has order
\(1512=504\cdot3\).  Hence it is all of
\(PSL(2,8)\times C_3\), and its derived subgroup is
\(PSL(2,8)\times1\).

It follows that there are words \(R,S\in\langle k_1,k_2\rangle\) with

\[
q_{PSL}([R,S])=Y^{-1}.
\tag{6.12}
\]

For existence of a **single** commutator one may use the commutator theorem
for finite nonabelian simple groups; here it can instead be proved and made
explicit by the exhaustive \(504^2\) table.  Since \(R,S\) lie in the G36
kernel, and since a commutator has zero C3 image,

\[
v:=[R,S]
\quad\Longrightarrow\quad
q_2(v)=(1,Y^{-1},0).
\tag{6.13}
\]

Consequently

\[
\boxed{
\widetilde f_{07}=\chi\,[R,S],
\qquad
\widetilde u_{07}=[R,S].
}
\tag{6.14}
\]

This is a deterministic explicit-lift recipe, not merely an abstract
surjectivity argument.  What remains is to choose and certify one concrete
pair \((R,S)\); a right-Cayley BFS ordering of the 504 PSL elements makes the
choice canonical.

## 7. Exact one-step relative correction equations

Let \(f\in[F_2,F_2]\) be a normalized representative and let \(f'=fw\), where
\(w\) is in the kernel of the current reduction.  Use
\(a^g=g^{-1}ag\).  Direct multiplication gives

\[
\boxed{
H_\theta(fw)
=H_\theta(f)\,
w^{\theta(f)}\theta(w).
}
\tag{7.1}
\]

For \(m=0\), the second hexagon gives

\[
\boxed{
H_\tau(fw)
=H_\tau(f)\,
\tau^2(w)^{\tau(f)f}\,
\tau(w)^f\,w.
}
\tag{7.2}
\]

Indeed, after removing the prefix
\(H_\tau(f)=\tau^2(f)\tau(f)f\), the remaining factor is

\[
f^{-1}\tau(f)^{-1}\tau^2(w)\tau(f)\tau(w)fw,
\]

which is exactly the right-hand correction factor in (7.2).

The ordered pentagon supplies a third, five-coface correction equation.
Equations (7.1), (7.2), and that ordered equation are precisely the R07
specialization of `ONE-STEP-REL`.  If the relevant chief factor \(A_n\) is
elementary abelian, conjugation and cofaces induce linear maps and the lift is
equivalent to one affine system

\[
d_{\alpha,s_n}(\bar w_n)=-\beta_{\alpha,s_n},
\qquad
\alpha\in\{\theta,\tau,P\},
\tag{7.3}
\]

plus the unit, charming, onto, typing, and reduction gates.  The same
\(\bar w_n\) must solve all three rows.  At a nonabelian chief factor the
equations remain finite and exact but nonlinear.

Thus the relative dihedral theorem does make the explicit lift tractable: it
turns each refinement into a finite correction problem.  It does not supply
the solution of (7.3) for free.

## 8. Exact relation to the existing C-13 death certificate

The R07 reduction at the G9 roof is

\[
(m,G_9,PSL,C_3)
=\bigl(0,[[4,0],[5,0],[0,0]],1,0\bigr),
\tag{8.1}
\]

which is the same displayed roof key as the fixed-base C-13 input
(historical one-based roof row 37, zero-based row 36, exponent 2, empty
correction).

This coincidence is useful but is not yet a theorem identifying the two
correction fibres.  The following implication is the exact negative bridge
that would suffice.

**Conditional bridge-kill lemma.**  Suppose there is a typed B4-normal window
\(J_*\le K2\) such that:

1. its exact reduction target is the R07 class (8.1);
2. its relevant canonical coface residual maps to the C-13 fixed
   `target6 = hexagon_1_coface_0` class; and
3. every legal R07 correction in \(\mathcal B_{J_*}(R07)\) maps, soundly, into
   the over-approximating correction space used by C-13, with boundaries
   mapped into the registered full \(D_2\)-image.

Then C-13 nonmembership implies

\[
\mathcal B_{J_*}(R07)=\varnothing.
\tag{8.2}
\]

**Proof.**  A typed R07 solution would, by assumptions 2--3, express the
C-13 target as an allowed correction plus a full boundary.  C-13 proves that
no such expression exists even in the larger correction space, a
contradiction.  Enlarging the correction space is safe in this NO direction.
\(\square\)

Only a sound map is needed for the negative implication; completeness would
be needed to transport a positive solution in the reverse direction.  At
present the required TYPE-M/roof-key/coface soundness bridge has not been
proved, so (8.2) must not yet be inferred from C-13.  This is exactly where
the existing finite death certificate could decide R07 once the typed
dictionary is closed.

## 9. Present terminal and next constructive step

The current state is

\[
\begin{array}{c|c}
\text{item} & \text{status}\\ \hline
\chi=[[x,y],x^{-1}y^{-1}] & \text{paper proof}\\
\log\chi=h_3+O(5) & \text{paper proof}\\
\text{two canonical core hexagons mod }\gamma _5 & \text{paper proof}\\
\text{explicit }\widetilde f_{07}\in[F_2,F_2] & \text{to construct}\\
\text{ordered pentagon at the first informative degree} & \text{open}\\
\text{first complete typed R07 fibre} & \text{open}\\
\text{compatible cofinal }(c_n) & \text{open}\\
\text{Ihara counterexample} & \text{not established.}
\end{array}
\tag{9.1}
\]

The construction should now proceed in this order:

1. independently replay (6.7), find the canonical first pair \((R,S)\)
   satisfying (6.12), and output the explicit normalized word (6.14);
2. compute the exact canonical residuals of
   \(\chi,\widetilde u_{07},\widetilde f_{07}\), without assuming class 4 is
   the first nonzero degree;
3. if class 4 is blind, continue immediately to class 5 and higher until the
   first nonzero joint residual is found;
4. build the smallest typed isolated B4 window detecting that residual and
   enumerate its complete R07 fibre;
5. in parallel, prove the three clauses of the conditional bridge-kill lemma
   so that C-13 can either kill R07 at one finite window or be ruled out as a
   mismatched obstruction.

An empty complete typed fibre at any one stage proves that R07 is a dead/fake
branch.  A survivor at one stage proves only one-window survival.  A compatible
branch through a cofinal nested ladder would produce the desired profinite
lift; only then, together with the already established non-arithmetic status
of row 36, would it become an Ihara non-surjectivity witness.

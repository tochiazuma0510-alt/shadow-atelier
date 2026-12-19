# R07 degree-five 3-adic saturation reduction v14

Author: Sol / 2026-08-25

Status: paper-proof candidate with one explicitly isolated six-column
mod-3 rank gate; `verified=false`, `cross_checked=false` for the new result.

This note strengthens
`sol/proof_r07_scalar_class4_escape_v13.md`.  V13 reduced existence of a
class-five correction in the scalar family to the vanishing of one
3-primary obstruction class.  Here the exact finite marked quotient proves
that the allowed correction lattice itself is already 3-adically full.
Consequently a single computation,

\[
\operatorname{rank}_{\mathbf F_3}\mathcal D_5=5,
\tag{0.1}
\]

would force that 3-primary obstruction to vanish.  The matrix has only six
columns.  No full Reidemeister--Schreier lattice and no heavy B4 computation
is needed for this existence gate.

## 1. A general kernel-lattice lemma

Let \(F=F(x,y)\), let \(q_A:F\twoheadrightarrow A\) be a finite quotient,
and put \(N_A=\ker q_A\).  Define

\[
\Lambda_r(N_A)=
\operatorname{im}\left(
N_A\cap\gamma_rF\longrightarrow
\gamma_rF/\gamma_{r+1}F\right).
\tag{1.1}
\]

### Lemma 1.1 (no \(p\)-quotient implies \(p\)-full LCS lattice)

If \(A\) has no nontrivial finite \(p\)-group quotient, then, for every
\(r\ge1\),

\[
\boxed{
\Lambda_r(N_A)\otimes\mathbf Z_p
=\operatorname{gr}_rF\otimes\mathbf Z_p.}
\tag{1.2}
\]

Equivalently, the finite-index quotient
\(\operatorname{gr}_rF/\Lambda_r(N_A)\) has order prime to \(p\).

#### Proof

The quotient

\[
F/(N_AF^p\gamma_2F)
\tag{1.3}
\]

is both a quotient of \(A\) and an elementary abelian \(p\)-group.  It is
therefore trivial.  Hence the image of \(N_A\) in

\[
F/(F^p\gamma_2F)\cong\mathbf F_p^2
\tag{1.4}
\]

is onto.  Choose \(u,v\in N_A\) whose degree-one classes form a basis of
the right side of (1.4).

For every Hall commutator \(c(x,y)\) of weight \(r\), the element
\(c(u,v)\) lies in

\[
\gamma_r(N_A)\subseteq N_A\cap\gamma_rF.
\tag{1.5}
\]

In \(\operatorname{gr}_rF\otimes\mathbf F_p\), its class is obtained from
the class of \(c(x,y)\) by the invertible linear substitution determined by
the degree-one classes of \(u,v\).  Hall commutators span the free Lie
degree \(r\), so the images of (1.5) span all of
\(\operatorname{gr}_rF\otimes\mathbf F_p\).  Thus
\(\Lambda_r(N_A)\) has full reduction modulo \(p\).  Since both lattices
have the same rank, their index is prime to \(p\), which is (1.2).
\(\square\)

Only the absence of a \(C_p\) quotient is actually needed: every nontrivial
finite \(p\)-group has a nontrivial \(C_p\) quotient.

## 2. Application to the exact R07 marked quotient

The independently reconstructed marked quotient used by the R07 word is

\[
A=G_{36}\times PSL(2,8).
\tag{2.1}
\]

The durable local records are

- `search/b3_gentle_source_census_producer_v1.py`, whose structural output
  identifies the full direct product;
- `sol/luna_reply_159d_b3_gentle_fibre_gate.md`, which gives the independent
  direct-product/Goursat replay;
- `sol/luna_reply_159o_ordinary_idx3_prereg_v1.md` and
  `sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md`, which reconstruct
  \(|G_{36}|=23328\), \(|G_{36}'|=1458\), and
  \(|G_{36}^{\rm ab}|=16\).

The PSL factor is perfect.  Therefore

\[
|A^{\rm ab}|=16,
\tag{2.2}
\]

so \(A\) has no nontrivial \(C_3\), hence no nontrivial 3-group, quotient.

The complete auxiliary mark in v8--v13 is

\[
q:F\longrightarrow A\times C_3.
\tag{2.3}
\]

Let \(N=\ker q\) and \(N_A=\ker q_A\), where \(q_A\) forgets the last
factor.  The last coordinate in (2.3) is abelian, so

\[
\gamma_rF\subseteq\ker(F\to C_3)
\qquad(r\ge2).
\tag{2.4}
\]

It follows that

\[
N\cap\gamma_rF=N_A\cap\gamma_rF
\qquad(r\ge2).
\tag{2.5}
\]

Apply Lemma 1.1 with \(p=3\).  For the exact correction lattice of v13,

\[
\Lambda_5=L_5(q),
\tag{2.6}
\]

we obtain the unconditional paper conclusion

\[
\boxed{
\Lambda_5\otimes\mathbf Z_3
=\operatorname{gr}_5F_2\otimes\mathbf Z_3.}
\tag{2.7}
\]

Thus the finite marked kernel contributes no 3-primary index at degree five,
despite the presence of elements of 3-power order inside the finite target.
The relevant distinction is between 3-torsion subgroups and 3-group
**quotients**.

## 3. The remaining six-column gate

Let

\[
\mathcal D_5:\operatorname{gr}_5F_2\longrightarrow J_5
\tag{3.1}
\]

be the integral joint map of v12--v13.  Its rational rank is five.  Suppose
that

\[
\operatorname{rank}_{\mathbf F_3}(\mathcal D_5\bmod3)=5.
\tag{3.2}
\]

Then some \(5\times5\) minor of its integral matrix is a 3-adic unit.  Hence
\(\mathcal D_5(\operatorname{gr}_5F_2\otimes\mathbf Z_3)\) is a saturated
rank-five direct summand of its rational column span inside
\(J_5\otimes\mathbf Z_3\).  Combining this with (2.7) gives

\[
\mathcal D_5(\Lambda_5\otimes\mathbf Z_3)
=\mathcal D_5(\operatorname{gr}_5F_2\otimes\mathbf Z_3)
\tag{3.3}
\]

and the saturation quotient \(T_5\) of v13 has no 3-primary part.
In particular,

\[
\boxed{(\alpha_5)_{(3)}=0.}
\tag{3.4}
\]

V13 Theorem 4.1 then yields:

### Theorem 3.1 (conditional only on the explicit mod-3 rank gate)

If (3.2) holds, there exist integers \(n\equiv1\pmod9\), \(b\), and
\(c_5\in\gamma_5F_2\cap\ker q\) such that

\[
f_b^{\,n}c_5
\tag{3.5}
\]

has the exact R07 marked value and satisfies both canonical hexagons and the
ordered pentagon modulo \(\gamma_6\).

The proof is now entirely integral: (2.7) eliminates a 3-primary kernel
index, (3.2) eliminates a 3-primary Smith divisor of the relation map, and
the scalar congruence \(n\equiv1\pmod9\) absorbs all remaining
prime-to-three Smith divisors by the Chinese remainder theorem.

## 4. Honest outcomes of the mod-3 replay

The exact matrix has six columns, so the next computation is small and must
remain local.

\[
\begin{array}{c|c}
\text{result}&\text{conclusion}\\ \hline
\operatorname{rank}_{\mathbf F_3}\mathcal D_5=5&
\text{R07 scalar class-five existence follows by Theorem 3.1}\\
\operatorname{rank}_{\mathbf F_3}\mathcal D_5<5&
\text{the saturation shortcut fails; compute the actual }\alpha_5
\end{array}
\tag{4.1}
\]

A rank drop is not a nonexistence result: the particular residual class can
still vanish in the larger mod-3 cokernel.  Conversely, rank five proves
existence but does not by itself print the shortest literal correction word;
the global HNF/SNF and source-word reconstruction in task 162 v7 remain the
next certificate step.

Neither outcome decides the cofinal B4 lift or Ihara non-arithmeticity.

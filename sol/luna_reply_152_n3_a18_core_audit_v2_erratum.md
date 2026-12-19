# Erratum: the (N_3=M_F\times\langle c^{18}\rangle) branch

Date: 2026-08-17.  This is a versioned correction to
`sol/luna_reply_152_n3_a18_core_audit_v1.md`; v1 is not modified.  The audit
is paper-level and uses no local GAP computation.

## Corrected verdict

The previous Section 4 incorrectly listed the pentagon among the conditions for a
B3-gentle lift.  A B3-gentle shadow requires the two full hexagons, a
commutator (charming) representative, and the unit/onto condition; it does
not require the B4 pentagon.  The 2024 gentle paper states exactly these
conditions in its definition of `GT(N)` (printed PDF p.1--2, equations
(1.5)--(1.7)); its PDF SHA256 is
`4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab`.
The pentagon is retained only for the separate B4 `GTpr(N)` condition in
2008.00066, printed PDF p.13, (2.20).

Conditionally assume all of the following:

* the twenty-map F2 descent gate gives (N_3\cap F_2=M_F);
* (M\trianglelefteq B_3) is finite index, and (C_M) and (N_3) are the
  exact coface kernels defined below; and
* every roof row under discussion has a representative
  (f\in[F_2,F_2]) and already satisfies the roof hexagons and onto map.

Then

\[
 N_3=M_F\times\langle c^{18}\rangle,
 \qquad PB_3/N_3\simeq Q_0\times C_{18}.
\]

In this branch the *new* (C_{18})-coordinates of both hexagon defects are
zero for every such roof row.  Thus every row satisfying the stated roof
typing has a B3-gentle candidate; this is not an unconditional statement
about all 972 labels, because the three hypotheses above must first be
certified for those labels.

For the separate B4 question, the ordered five-coface pentagon has trivial
image in each of the four (Q_0) deletion coordinates.  Consequently its
defect is in (C_M), and is zero in the asserted injection
(PB_4/C_M\hookrightarrow Q_0^4).  This is a one-window quotient statement,
not a global B4/cofinal or A/B conclusion.  Outside that typed quotient a
pentagon defect can still be nonzero.

## 1. Typing and normality correction

Write (x=x_{12}), (y=x_{23}), and

\[
 C_M:=\bigcap_{i=1}^4p_i^{-1}(M)\le PB_4,
 \qquad
 N_3:=\bigcap_{i=1}^4\bigcap_{\phi\in\Phi}(p_i\phi)^{-1}(M)
      =\bigcap_{\phi\in\Phi}\phi^{-1}(C_M)\le PB_3.
\]

Here \(\Phi=(\phi_{123},\phi_{234},\phi_{12,3,4},
\phi_{1,23,4},\phi_{1,2,34})\) is the literal A.18 list.  If (M) is
normal in (B_3), each (p_i^{-1}(M)) is normal under (PB_4).  A full
B4 conjugation permutes the deleted strand and conjugates the corresponding
PB3 image; hence normality of (M) makes the intersection (C_M) normal in
(B_4).  It has finite index and lies in (PB_4).

The cosimplicial identity used in 2008.00066, Proposition 2.2, equations
(2.6)--(2.9) (printed PDF pp.9--10), says that for an exact B4-normal (C_M),
the intersection of the five coface preimages is normal and finite index in
(B_3).  Thus (N_3) is B3-normal once (C_M) is genuinely the above
coface kernel.  This removes the earlier overbroad arbitrary intersection
is not automatically normal warning; it does not supply the independent
F2 descent equality (N_3\cap F_2=M_F).

In plain terms: the cited proposition supplies B3-normality for this exact
coface construction; it does not prove the separate F2 descent equality.

The A.5/A.18 calculation from v1 remains valid (2008.00066 printed PDF
pp.44 and 49; the formulas were checked against page images):

\[
 N_3\cap\langle c\rangle=\langle c^{18}\rangle.
\]

The marked roof is (q(x)=X,q(y)=Y,q(x_{13})=X^{-1}Y^{-1}), with
\(\operatorname{ord}(X)=\operatorname{ord}(Y)=18\).  Therefore, only after
the F2 descent gate, (PB_3/N_3=Q_0\times C_{18}) follows.

## 2. Literal central-coordinate check for the two hexagons

Use the A.5 direct product (PB_3=F_2\times\langle c\rangle) and the
pairwise linking vector

\[
 \lambda(w)=(\lambda_{12}(w),\lambda_{13}(w),\lambda_{23}(w)).
\]

For (w=w_Fc^k), where (w_F\in F_2=\langle x,y\rangle),

\[
 \lambda_{13}(w)=k,
 \quad \lambda_{12}(w)=\exp_x(w_F)+k,
 \quad \lambda_{23}(w)=\exp_y(w_F)+k.
\]

In particular, (f\in[F_2,F_2]) has zero linking vector.  The A.5
identities needed in the two right-hand sides are

\[
 x_{13}x_{23}=x^{-1}c,
 \qquad x_{12}x_{13}=y^{-1}c.
\]

Let (D_1=L_1R_1^{-1}) and (D_2=L_2R_2^{-1}), with (L_j,R_j) the
left and right sides of the literal 2008.00066 equations (2.18),(2.19),
printed PDF p.13.  The following is the complete central ledger (the
permutation parts cancel before the linking vector is read):

\[
\begin{array}{c|c|c|c}
\text{defect}&\lambda_{13}\text{ of fixed }\sigma,x,y\text{ blocks}&
 \lambda_{13}\text{ of inserted }f^{\pm1}\text{ blocks}&
 \lambda_{13}(D_j)\\ \hline
D_1&0&0&0\\
D_2&0&0&0
\end{array}
\]

Here fixed block = 0 is the A.5 normal-form calculation with (f=1):
the two sides of each hexagon reduce to the same braid.  For the second
column, the linking vector is additive with the strand permutation action;
each inserted (f^{\pm1}) has zero vector, and conjugating a zero vector
still gives zero.  This is the crossing/linking-vector version of the same
A.5 normal-form check, and it is independent of (m).

The roof hexagon gives (q(D_j)=1).  Hence in the conditional product
quotient (Q_0\times C_{18}), (D_j) is a central element (c^{k_j}) times
an (M_F)-element.  The ledger gives (k_j=\lambda_{13}(D_j)=0), so

\[
 D_1,D_2\in M_F\le N_3.
\]

Thus there is no residual (C_{18}) obstruction in either full hexagon.
This conclusion is target-independent for all correctly typed roof rows; it
does not prove the omitted F2 descent gate or create a representative
(f\in[F_2,F_2]) when the roof supplies only a quotient-level commutator.

## 3. Onto closes in the product branch

Put (u=2m+1).  The standard calculation following (2.18),(2.19) in
2008.00066 gives

\[
 T_{m,f}(c)=c^u.
\]

Because (u\in(\mathbb Z/18)^\times), the central map (c\mapsto c^u)
is an automorphism of (C_{18}).  The roof onto map induces an automorphism
of the finite (Q_0) factor (equivalently, its finite source and target
quotients have the same order and the induced map is onto).  Since (f,x,y
lie in (F_2), the restriction has no central mixing, and the induced map
has the product form

\[
 \overline T_{m,f}=\overline T_{F_2}\times[c\mapsto c^u]
 :Q_0\times C_{18}\longrightarrow Q_0\times C_{18}.
\]

It is therefore onto (indeed an automorphism).  This is the correct onto
argument for B3-gentle; no pentagon is used.

## 4. Fresh ordered pentagon calculation in the four deletion coordinates

The literal 2008.00066 pentagon is, in the displayed order,

\[
 \phi_{234}(f)\,\phi_{1,23,4}(f)\,\phi_{123}(f)
 =\phi_{1,2,34}(f)\,\phi_{12,3,4}(f) \pmod{C_M}.
\tag{P}
\]

For (h_{i,\phi}=p_i\phi), the exact A.18/deletion substitutions on
((x,y)), with `I` the identity, `1` the trivial map, and (C_w) a map
whose image is contained in \(\langle w,c\rangle\), are:

\[
\begin{array}{c|ccccc}
i&234&1,23,4&123&1,2,34&12,3,4\\ \hline
1&I&C_{x^{-1}}&C_x&C_{y^{-1}}&I\\
2&C_y&I&1&1&I\\
3&1&I&C_x&I&1\\
4&C_y&C_{y^{-1}}&I&I&C_{x^{-1}}
\end{array}
\tag{D}
\]

This is the literal order, not a cyclic rearrangement.  A commutator maps
to (1) under every (C_w) or trivial row, while an identity row maps it
to (f) (central twists cancel because its two exponent sums are zero).
Applying (p_i) to the two sides of (P) therefore gives exactly

\[
\begin{array}{c|c|c}
i&\text{left side}&\text{right side}\\ \hline
1&f\cdot1\cdot1&1\cdot f\\
2&1\cdot f\cdot1&1\cdot f\\
3&1\cdot f\cdot1&f\cdot1\\
4&1\cdot1\cdot f&f\cdot1
\end{array}
\]

Thus every coordinate is the identity defect.  Under the stated typed
injection (PB_4/C_M\hookrightarrow Q_0^4), the pentagon defect is zero in
the quotient.  Equivalently it lies in (C_M).  This is the corrected
replacement for the earlier unsupported direct/cyclic cancellation sentence.  It is not a proof of the pentagon in (PB_4/M), nor of a B4
isolated object, cofinality, or any finite A/B certificate.

The preceding sentence means only that the ordered direct/cyclic shortcut has
been replaced by the displayed four-coordinate calculation.

## Final status

* **Corrected:** B3-gentle uses hexagons + charming/commutator + unit/onto;
  pentagon is not a B3-gentle gate.
* **Conditional result:** in (N_3=M_F\times\langle c^{18}\rangle), both full
  hexagon (C_{18}) defects vanish, and onto is closed by the product
  automorphism argument.
* **B4 one-window result:** the ordered pentagon has four identity deletion
  coordinates and hence vanishes in (PB_4/C_M\hookrightarrow Q_0^4), under
  the stated typing.
* **Not claimed:** that the all-20 F2 descent gate holds, that all 972 rows
  satisfy the hypotheses, that the quotient is isolated/cofinal, or that any
  B/A conclusion follows.

Source PDF SHA256: 2008.00066,
`c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33`.


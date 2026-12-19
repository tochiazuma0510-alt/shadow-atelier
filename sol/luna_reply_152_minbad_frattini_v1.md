# Luna reply 152 — minimal-bad chief step versus Frattini replacement

Date: 2026-08-17  
Scope: the proposed Frattini compression/absorption lemma only. No GAP or
production computation was used.

## Verdict

The proposed implication is false at the level at which Gaschütz and
projective/Frattini generation apply:

\[
\text{non-Frattini chief step} + \text{onto generation}
\not\Longrightarrow
\text{joint A.13--A.15/A.18 relation lifting}.
\]

Nor is there a general theorem which replaces an arbitrary first bad chief
step by a Frattini chief step inside the fixed finite (B_4)-refinement
diagram. A Frattini cover is a new source extension in general; its
projectivity does not give an extension from the prescribed source, and it
does not preserve the typed coface relations.

The exact status is therefore

\[
\boxed{\texttt{NONFRATTINI\_ABSORPTION\_REFUTED\_AS\_AN\_INFERENCE;}
\quad\texttt{FRATTINI\_COMPRESSION\_UNPROVED; B4-B UNKNOWN}.}
\]

This refutes the proposed shortcut, not the global B4-B statement. A genuine
B4 counterexample would require a quotient whose five actual A.18 equations
have the obstruction below; none is claimed here.

## 1. What the Frattini input actually says

For a finite epimorphism (\pi:E\twoheadrightarrow Q), the Frattini-cover
condition is

\[
\ker\pi\leq\Phi(E).
\]

Its content is the generating-set equivalence

\[
X\text{ generates }E\quad\Longleftrightarrow\quad
\pi(X)\text{ generates }Q.
\]

This is the Gaschütz/Frattini statement. It says nothing about a word
relation in a prescribed lift. In particular, it cannot turn a nonzero value
of a typed pentagon or hexagon word into the identity.

The same distinction persists for universal Frattini covers. Projectivity
produces a weak solution after replacing the source by a Frattini cover; it
does not produce a map from the original fixed source satisfying the marked
coface equations. Ershov--Fried, *Frattini Covers and Projective Groups
Without the Extension Property*, Math. Ann. 253 (1980), Lemma 1.2 and
Theorem 2.1, make exactly this distinction: generation lifts, whereas the
extension property for the same source can fail.

## 2. A precise finite countermodel to “generation implies joint relation lift”

Let

\[
 E=C_{30}\times C_7,
 \qquad Q=C_{30},
 \qquad V=1\times C_7,
\]

and let (\pi:E\to Q) be projection. Write (q) for a generator of
(C_{30}), (t=(q,0)), and let (v\in\mathbf F _7) denote the correction
to (t), so (t_v=(q,v)). Put three fixed marked constants

\[
 A_2=(q^{-2},1),\qquad A_3=(q^{-3},0),\qquad A_5=(q^{-5},0).
\]

At the quotient (Q), all three typed relations hold:

\[
 q^2q^{-2}=q^3q^{-3}=q^5q^{-5}=1.
\]

In (E), the actual lifted relation residuals are

\[
 R_2(t_v)=t_v^2A_2=(1,2v+1),\qquad
 R_3(t_v)=t_v^3A_3=(1,3v),
\]
\[
 R_5(t_v)=t_v^5A_5=(1,5v).
\]

There is no (v\in\mathbf F _7) for which all three residuals vanish: the
second equation forces (v=0), while the first then equals (1\ne0). Yet
each equation separately is solvable, since (2,3,5\in\mathbf F _7^\times).
Equivalently, the joint correction map is

\[
 \Psi:\mathbf F _7\longrightarrow\mathbf F _7^3,
 \qquad v\longmapsto(2v,3v,5v),
\]

and ((-1,0,0)\notin\operatorname{im}\Psi). The marked generators (t) and
((1,1)) generate (E), and their images generate (Q). Thus the generation
test passes while the simultaneous relation test fails.

This is a genuine finite group-word model, not merely a dimension count. It
is deliberately a model of the first-order typed correction problem, not a
claim that these constants are already an actual PB\(_4) A.18 quotient. It
decisively refutes the inference from Gaschütz/projectivity to joint relation
lifting.

The model is also non-Frattini:

\[
 \Phi(E)=\Phi(C_{30})\times1,
 \qquad V\not\leq\Phi(E).
\]

Thus the failure occurs in a split (hence maximally non-Frattini) extension;
it is not caused by a hidden nonsplit extension class.

## 3. Why the actual A.13--A.15/A.18 equations do not repair this

The primary GT-shadow source defines the two hexagons (2.6), (2.7) and the
pentagon (2.8), with the five PB\(_3\to\)PB\(_4\) maps supplied by (A.18)
(Dolgushev--Le--Lorenz, 2008.00066, pp. 7--8 and Appendix A.4, pp. 48--49).
The child-drawings paper records the exact reduction of the hexagons to
(A.13) and (A.17) on p. 34; the page-image check confirms the signs and the
definitions

\[
 x=x_{12},\quad y=x_{23},\quad z=y^{-1}x^{-1},\quad w=x^{-1}y^{-1}.
\]

At an abelian chief factor (V=H/K), choose a lift of the good-level marked
pair and write the three residuals (order (2), order (3), and the typed
five-coface/pentagon residual) as (\beta_2,\beta_3,\beta_5). If
\(\alpha_r\) is the action of the corresponding marked element on (V),
then a correction (u\in V) changes the residuals through the actual A.18
transport maps (\lambda_r):

\[
 \Psi_V(u)=
 \bigl(N_2\lambda_2(u),N_3\lambda_3(u),N_5\lambda_5(u)\bigr),
 \qquad
 N_r=1+\alpha_r+\cdots+\alpha_r^{r-1}.
\]

The necessary and sufficient chief-step condition is

\[
 (-\beta_2,-\beta_3,-\beta_5)\in\operatorname{im}\Psi_V. \tag{C}
\]

For (p\nmid30), each individual (N_r) is onto its fixed subspace by
averaging. This only proves the three separate statements; it does not prove
that (C) holds. The finite model above is exactly the case of trivial action
and identity transports. The missing B4 theorem would have to prove, from the
literal A.13--A.15/A.18 formulas, that the actual defect triple is a cocycle
in a common complex and that its class lies in \(\operatorname{im}\Psi_V\).
No such cocycle identity or contracting homotopy is present in (A.13)--(A.18).

For a nonabelian chief factor (S^t), the replacement for (C) is the
transported intersection

\[
 \bigcap_{r=2,3,5}\{u\in S^t:(u a_r)^r=1\},
\]

plus the marked, representative, onto, and charming conditions. Frattini
generation still addresses only the onto part.

## 4. Why a Frattini replacement is not automatic

The simplest internal obstruction is already finite:

\[
 1\longrightarrow C_p\longrightarrow C_p\longrightarrow1.
\]

The kernel is a chief factor and is non-Frattini because
\(\Phi(C_p)=1\). There is no proper nonzero subgroup below it inside this
finite refinement diagram, so there is no internal Frattini chief step to
which it can be compressed. Replacing it by

\(C_{p^2}\twoheadrightarrow C_p\)

changes the source extension; it is not a compression of the original fixed
chief step. A universal Frattini construction is allowed to make precisely
this kind of source change, so it cannot establish the fixed-(PB_4) lifting
claim.

For the B4 poset, the cited isolatedization result (Dolgushev--Le--Lorenz,
Corollary 3.5, p. 30) gives a smaller isolated refinement, not a Frattini
refinement. It also does not identify the source fiber of a fixed marked pair
or preserve a chosen A.18 correction. Consequently “pass to an isolated
subgroup” and “pass to a Frattini chief extension” are distinct operations.

One monotonicity fact is valid and useful: if (K'\le K\le H) and no
compatible marked lift exists at (K), then no compatible lift exists at
(K'), because any lift at (K') would project to one at (K). This does
not produce a (K') for which (K/K') is Frattini, and no cofinality of such
Frattini refinements in the typed isolated (B_4) poset has been proved.

## 5. Exact theorem still required

The first-bad-step route can be closed only with an additional typed theorem
of the following form.

**A18 chief absorption theorem (required).** For every first B4-stable chief
step (K<H\le M), every good marked/charming/onto pair at (H), and its
actual five A.18 transports:

1. the defect is a cocycle in a common typed relation complex;
2. its class vanishes in the chief correction cokernel (C), including
   characteristics (2,3,5);
3. the corrected pair remains representative-independent, onto, and charming;
4. the assertion is stable under passage to the cofinal isolated refinements;
5. for (S^t), the corresponding nonlinear transported intersection is
   nonempty.

Gaschütz, Schur--Zassenhaus, and projective Frattini covers supply none of
items 1--5. Until this theorem, a first non-Frattini bad step cannot be
discarded and B4-B remains UNKNOWN.

Status: `NONFRATTINI_GENERATION_DOES_NOT_LIFT_TYPED_RELATIONS;`
`NO_FRATTINI_COMPRESSION_THEOREM; B4-B UNKNOWN`.

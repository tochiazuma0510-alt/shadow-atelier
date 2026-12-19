# Luna reply 152 — B4 joint-cocycle audit (v1)

Date: 2026-08-17  
Scope: the elementary-abelian chief-factor lifting step for the actual
A.13--A.15 PaB relations and the A.18 PB3-to-PB4 cofaces.  No GAP or heavy
computation was run.  This is a mathematical/type audit, not a terminal
B4-A/B claim.

## Verdict

The three residuals can be placed in one **typed PaB deformation complex**
after the coface-compatible chief-factor data and all relation syzygies have
been supplied.  They cannot currently be replaced by one ordinary

\[
H^2(A_5,V),\quad H^2(S_5,V),\quad H^2(D_5,V),\quad\text{or }H^2(S_3,V)
\]

class.  Those groups act on labels/cell orbits; they do not identify the
PB3 and PB4 coefficient fibers or supply the A.18 transport maps.  The
closest exact obstruction presently available is the affine joint equation

\[
\omega\in\operatorname{im}(d_1),
\qquad
\omega=(\omega_{14},\omega_{15},\omega_{13}),
\tag{J}
\]

with two hexagon components in a PB3 chief fiber and one pentagon component
in a PB4 chief fiber.  In the one-common-correction notation used in the
chief audit this is the joint norm-cokernel condition

\[
[-\beta _2,-\beta _3,-\beta _5]=0
\quad\text{in }\operatorname{coker}\Psi_V,
\qquad
\Psi_V(v)=
\bigl(N_2\lambda _2(v),N_3\lambda _3(v),N_5\lambda _5(v)\bigr),
\tag{K}
\]

but the last shorthand is legitimate only after the actual A.18 pentagon
linearization has been identified with the displayed order-five transport.
Therefore the proposed “one common finite-symmetry H^2” route is not a
proved route, and (p\notin\{2,3,5\}) is not by itself a global B4 lifting
theorem.

## 1. What the primary source actually types

The source is *What are GT-shadows?*, Appendix A.3--A.4.  The page images
were checked, not only the damaged text extraction:

| source relation | PaB arity / target fiber at a chief step | exact source anchor |
|---|---|---|
| A.13 | pentagon, arity 4; residual in a PB4/normal-section fiber (V_4) | PDF p. 47; text lines 3930--3939 |
| A.14 | first hexagon, arity 3; residual in a PB3 fiber (V_{3,14}) | PDF pp. 47--48; text lines 3941--3968 |
| A.15 | second hexagon, arity 3; residual in a PB3 fiber (V_{3,15}) | PDF p. 48; text lines 3970--3994 |
| A.18 | five homomorphisms (\phi_i:PB_3\to PB_4) | PDF p. 49; text lines 4050--4092 |

Theorem A.1 (PDF p. 48; text lines 3997--3999) says that PaB is generated
as an operad in groupoids by \(\alpha,\beta\), and every relation is a
consequence of A.13--A.15.  It does **not** give a finite projective
resolution, an identity-among-relations list, or a comparison with the
cohomology of a finite relabelling group.

For reference, the five A.18 maps on
\((x_{12},x_{23},x_{13})\) are:

\[
\begin{array}{c|ccc}
\phi_{123}&x_{12}&x_{23}&x_{13}\\
\phi_{234}&x_{23}&x_{34}&x_{24}\\
\phi_{12,3,4}&x_{13}x_{23}&x_{34}&x_{14}x_{24}\\
\phi_{1,23,4}&x_{12}x_{13}&x_{24}x_{34}&x_{14}\\
\phi_{1,2,34}&x_{12}&x_{23}x_{24}&x_{13}x_{14}.
\end{array}
\tag{A18}
\]

The main text makes the same type separation explicit: a GT-pair satisfies
(2.18) and (2.19) in (PB_3/N_{PB_3}), while (2.20) is in (PB_4/N)
(text lines 880--929).  Thus “hexagon--hexagon--pentagon” is not three
relations in one pre-existing finite group with one coefficient module.

## 2. The exact typed chief-factor equation

Let (H\supset K) be consecutive B4-stable normal levels, and assume the
coface restrictions are defined.  Write

\[
V_3=H_3/K_3,\qquad V_4=H_4/K_4
\]

for the elementary-abelian chief fibers in the PB3 and PB4 targets.  They
are coefficient diagrams, not automatically the same vector space.  The
A.18 maps induce linear maps on these fibers only after checking

\[
\phi_i(H_3)\subseteq H_4,
\qquad
\phi_i(K_3)\subseteq K_4
\quad (i=1,\ldots,5).
\tag{T}
\]

For a fixed good quotient pair \((m,\bar f)\), choose a lift (f_0).  The
three relation evaluations have the typed form

\[
\omega_{14}=W_{14}(m,f_0)\in V_{3,14},\qquad
\omega_{15}=W_{15}(m,f_0)\in V_{3,15},
\]

\[
\omega_{13}=W_{13}\bigl(m;(\phi_i(f_0))_{i=1}^5\bigr)
\in V_4.
\tag{R}
\]

Here (W_{13}) is the actual pentagon word (2.20), transported using the
five raw A.18 maps.  The order-five symbol in the chief shorthand is a
possible cyclic/rho reduction of this word; it must not silently replace
the A.18 word.

The honest first-order correction map is the Fox/Jacobian of these three
typed words at the quotient pair:

\[
d_1:C^1_{\rm gen}\longrightarrow
C^2_{\rm rel}:=V_{3,14}\oplus V_{3,15}\oplus V_4,
\tag{C1}
\]

where (C^1_{\rm gen}) is the space of allowed corrections to the marked
generator/morphism data.  If only one representative correction
\(v\in V_3\) is allowed, then

\[
d_1(v)=
\left(
 N_2\lambda_{14}(v),
 N_3\lambda_{15}(v),
 D_{A.18\text{-pent}}(v)
\right).
\tag{C2}
\]

The first two entries reduce to the familiar order-2 and order-3 norms.
The third is the linearization of the five-factor A.18 word; only with an
independently proved rho identity may it be written as (N_5\lambda_5(v)).
The correction criterion is exactly (J), together with the marked
cyclotomic equation, onto-ness, charming/heart conditions, and
representative independence.

For comparison, in the notation of the previous chief audit,

\[
a_2=f_0\theta,\qquad a_3=(y^m f_0)\tau^{-1},qquad
a_5=f_0\rho^{-1},
\]

\[
\beta_r=a_r^r,\quad
N_r=1+\alpha_r+\cdots+\alpha_r^{r-1},
\quad \alpha_r=\operatorname{Ad}(a_r)|_V.
\]

Then (C2) specializes to the joint map \(\Psi_V\) in (K).  This is a
useful compressed calculation, not a proof that (V_3=V_4) or that the
pentagon derivative is the third cyclic norm.

## 3. What a genuine PaB cochain complex would require

One may formally build a deformation complex for the truncated operad in
groupoids.  In a standard generator/relation resolution its first terms
have the shape

\[
C^0_{\rm gauge}
\xrightarrow{d_0}
C^1_{\rm gen}
\xrightarrow{d_1}
C^2_{\rm rel}
\xrightarrow{d_2}
C^3_{\rm syzygy}.
\tag{P}
\]

The terms must contain, respectively, object/gauge corrections, corrections
to the \(\alpha,\beta\) and marked/coface data, the A.13--A.15 relation
fibers (plus coface compatibility cells), and all identities among those
relations.  The last term is essential: Theorem A.1 gives relation
generation, not the syzygies needed to define a finite (d_2).

If (T), all operadic compatibility cells, and a complete syzygy resolution
are supplied, then the lifted relation evaluation gives

\[
d_2\omega=0,
\qquad [\omega]\in H^2(C^\bullet).
\]

In that fully typed complex, vanishing of this class is equivalent to a
correction modulo (d_1) (subject to the non-linear side conditions).  The
usual roles are: (H^2) controls existence/obstruction, while (H^1)
controls the ambiguity of solutions modulo gauge.  Without (d_2) and the
coface cells, the residual triple is only an element of the product in
(C1); calling it an (H^2) class is not justified.

This is the closest correct “one cocycle” replacement.  It is a PaB
relation-complex statement, not a finite (A_5/S_5) statement, and no
finite contraction for (P) is presently in the record.

## 4. Why the proposed finite symmetry groups do not close the gap

The candidate groups have the following legitimate averaging fact:

\[
p\nmid |G|\quad\Longrightarrow\quad H^i(G,W)=0\quad(i>0)
\]

for every finite-dimensional \(\mathbf F_pG\)-module (W).  Thus
\(p\notin\{2,3,5\}\) is enough for (G=A_5,S_5,D_5,S_3), whose orders
factor only into (2,3,5).  This is a theorem about ordinary finite-group
cohomology, not yet about (P).

The required comparison data are absent:

1. A5/S5 relabelling acts on puncture labels, but does not identify the
   PB3 fibers (V_{3,14},V_{3,15}) with the PB4 fiber (V_4).
2. D5 and S3 are boundary/cell stabilizers.  Local averaging separately
   solves stabilizer cochains; it does not make the intersection of the
   three correction equations surjective.
3. A finite symmetry action must preserve the actual A.18 maps and the
   chief subgroups, not merely the unordered cell labels.  This is exactly
   the missing condition (T) plus equivariance of (d_1,d_2).
4. To infer (H^2(C^\bullet)=0) from (H^2(G,W)=0), one needs an explicit
   G-equivariant chain contraction or a quasi-isomorphism from (P) to the
   standard bar complex of (G).  Neither follows from Theorem A.1.

There is also no reason for the relevant finite quotient to have order
coprime to (p).  The marked pure roof used in the D972 work has order

\[
1,469,664=2^5\,3^8\,7
\]

in the recorded finite model (see
`sol/luna_reply_152_b4_semantic_bridge.md`, lines 85--114).  If its action
is part of the controlling coefficient data, (p=7) is not removed by the
condition (p\nmid30).  This is a type/order warning, not a constructed
PB4 counterexample.

Even before considering that model, the joint-norm issue blocks the proposed
argument.  For trivial action on (V=\mathbf F_p), (p\nmid30), the map

\[
v\longmapsto(2v,3v,5v)
\]

has one-dimensional image in a three-dimensional target.  Each individual
norm is onto, but a single common correction cannot realize an arbitrary
triple.  This is a warning model, not an assertion about the actual B4
chief module; it shows precisely why three separate averaging arguments do
not prove (J).

## 5. Exceptional and non-linear layers

At (p=2,3,5), the corresponding individual norm cokernels may survive,
and the joint class is still a cokernel of the full typed map, not a direct
sum of three independent classes.  A proof must calculate the actual A.18
transport and the syzygy differential at those primes.

For a nonabelian chief factor, no linear (\mathbf F_p)-complex is available
without further choices.  The exact replacement is the transported
intersection

\[
\mathcal O_r(a_r)=\{v:(v a_r)^r=1\},\qquad
\mathcal O_2\cap\mathcal O_3\cap\mathcal O_5,
\]

with the same A.18, marked, onto, and representative conditions.  Ordinary
H^2-vanishing cannot be invoked for this intersection.

## 6. Minimum receipt for a future common-cocycle claim

A claim that the chief obstruction is one finite-group H^2 class should be
accepted only with all of the following raw, replayable data:

- the A.13--A.15 relation words and the five A.18 substitutions, not only a
  relator digest;
- explicit (V_3,V_4), quotient actions, and maps satisfying (T);
- the full generator/relation Jacobian (d_1), including the actual
  five-coface pentagon derivative;
- all relation syzygies and an independently checked (d_2d_1=0), followed
  by (d_2\omega=0);
- a finite group (G), its action on every typed fiber, and a raw
  G-equivariant contraction or chain comparison proving the relevant H^2
  vanishes;
- marked, onto, charming/heart, and representative-independence checks.

Until these gates exist, the sound status is

\[
\boxed{\texttt{JOINT_COCYCLE_NOT_IDENTIFIED; GLOBAL B4 UNKNOWN}.}
\]

The only unconditional elementary-abelian conclusion supplied by the
current data is the explicit typed joint obstruction (J)/(K).  It neither
proves global B4-B nor yields a B4-A witness.

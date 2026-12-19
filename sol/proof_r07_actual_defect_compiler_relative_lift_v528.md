# R07 actual-defect compiler relative lift v528

Author: root Sol / 2026-09-04

Status: corrected successor to v527 after the Task825 hostile audit.  The
pointed obstruction and the finite-compiler implication are paper results.
Their application to R07 is conditional on the actual word-bearing receipts
listed below.  This note neither turns an endpoint candidate into A0 nor
declares a compatible lift, fake certificate, or Ihara witness.
`verified=false`.

## 1. The exact pointed obstruction

Let (k=\mathbf F_3), and let

\[
\begin{CD}
 U'_* @>{q'}>> E'\\
 @V{r^U}VV       @VV{r^E}V\\
 U_*  @>{q}>> E
\end{CD}                                                   \tag{1.1}
\]

be a commutative square of typed (k)-linear maps.  The starred spaces are
the exact admissible instruction sources, not larger ambient modules.  Assume
that (r^U) is onto and choose a linear section

\[
 \sigma:U_*\longrightarrow U'_*,\qquad r^U\sigma=1.
                                                               \tag{1.2}
\]

Fix targets and a coarse solution satisfying

\[
 r^E\rho'=\rho,\qquad qu=\rho.                              \tag{1.3}
\]

Put

\[
 K_U^{\rm adm}=\ker(r^U:U'_*\to U_*),\qquad
 K_E=\ker r^E,
\]

and define

\[
 \beta_\sigma(u)=\rho'-q'\sigma(u)\in K_E.                 \tag{1.4}
\]

### Theorem 1.1 (pointed relative obstruction)

There is a fine solution (u'\in U'_*) with

\[
 r^Uu'=u,\qquad q'u'=\rho'                                  \tag{1.5}
\]

if and only if

\[
 \boxed{\beta_\sigma(u)\in q'(K_U^{\rm adm}).}             \tag{1.6}
\]

If (c\in K_U^{\rm adm}) and (q'c=\beta_\sigma(u)), then

\[
 \boxed{u'=\sigma(u)+c.}                                   \tag{1.7}
\]

#### Proof

For such a (c), reduction of (1.7) is (u), and its target is
(q'\sigma(u)+\beta_\sigma(u)=\rho').  Conversely, for a solution (u'),
the element (c=u'-\sigma(u)) lies in (K_U^{\rm adm}) and has image
(\rho'-q'\sigma(u)).  This proves both directions.  \(\square\)

The obstruction class

\[
 [\beta_\sigma(u)]\in K_E/q'(K_U^{\rm adm})                \tag{1.8}
\]

does not depend on the section: two sections differ by a map into
(K_U^{\rm adm}), and their defects differ by its (q')-image.  A chosen
defect subspace, literal selector, and spelling can still depend on the pinned
section; (1.8) asserts only additive obstruction-class independence.

## 2. The correct hierarchy and the syzygy shortcut

Let (L\subseteq q^{-1}(\rho)) be a declared reachable lane and let
(D\le K_E).  A class-specific partial homotopy is a typed linear map

\[
 h:D\longrightarrow K_U^{\rm adm},\qquad q'h=\iota_D,
 \qquad \beta_\sigma(L)\subseteq D.                        \tag{2.1}
\]

It gives the selector

\[
 \operatorname{Lift}(u)=
 \sigma(u)+h\bigl(\beta_\sigma(u)\bigr).                  \tag{2.2}
\]

The three useful conditions form only the implication hierarchy

\[
 q'(K_U^{\rm adm})=K_E
 \quad\Longrightarrow\quad
 \text{(2.1) on a declared lane}
 \quad\Longrightarrow\quad
 \text{(1.6) for the current point}.                      \tag{2.3}
\]

The reverse implications fail in general when the actual defect class is
proper.  No strictness is asserted: the conditions can coincide when
(D=K_E), when one actual defect spans (D), or in a zero-dimensional case.
Thus the full-kernel cover of v526 is an exact all-fibre certificate, but it
is not necessary for one R07 witness.

There is also a useful full-kernel syzygy test.  Put

\[
 Z'=\ker q',\qquad Z=\ker q.                              \tag{2.4}
\]

### Lemma 2.1 (minimal syzygy equivalence)

Assume

\[
 K_E\subseteq\operatorname{im}q',\qquad
 Z\subseteq\operatorname{im}r^U.                          \tag{2.5}
\]

Then

\[
 \boxed{q'(K_U^{\rm adm})=K_E
 \quad\Longleftrightarrow\quad r^U(Z')=Z.}                \tag{2.6}
\]

#### Proof

Suppose first that (r^U(Z')=Z).  Given (e'\in K_E), choose (v'\) with
(q'v'=e').  Commutativity puts (r^Uv'\in Z), so choose (z'\in Z')
with (r^Uz'=r^Uv').  Then (v'-z'\in K_U^{\rm adm}) and maps to (e').

Conversely, let (z\in Z) and choose (v'\) with (r^Uv'=z).  Then
(q'v'\in K_E).  Full relative-image equality gives (c\in K_U^{\rm adm})
with (q'c=q'v').  Hence (v'-c\in Z') reduces to (z).  \(\square\)

For one pointed defect, if (v'\) with (q'v'=\beta) is already available
and (z=r^Uv'\), the same subtraction proves the sharper equivalence

\[
 \boxed{\beta\in q'(K_U^{\rm adm})
 \quad\Longleftrightarrow\quad z\in r^U(Z').}             \tag{2.7}
\]

Ordinary exactness of a cellular complex at (C_1) does not by itself prove
(2.6) or (2.7); lifting identities among relators is a relative-(H_2) or
syzygy issue.  This shortcut may replace A4/P1 only after the actual map in
(2.6) or the actual class in (2.7) has been proved.

## 3. A finite symbolic compiler, not infinitely many searches

Work before aggregation in the eleven-slot target

\[
 \widetilde E'=\bigoplus_{o=1}^{11}E'_o{}^{\rm tag},
 \qquad \widetilde q':U'_*\longrightarrow\widetilde E'.   \tag{3.1}
\]

Before inspecting any numerical fine defect, register:

1. finitely many edge and reachable-state sorts;
2. a finite roster of literal source leaves (s_a\in K_U^{\rm adm}), with
   independent source-reduction and unaggregated-target replays;
3. typed source operations, their target interpreters, and their reduction
   naturality and zero laws; and
4. a deterministic symbolic compiler (G) on the reachable-state grammar.

For the v524 transfer/connection fragment the exact naturality data include

\[
\begin{aligned}
 r^UT'_j&=T_jr^U,&
 r^U\widehat C'_j&=\widehat C_jr^U,&
 r^UH'_j&=H_jr^U,\\
 r^E\widetilde A'_j&=\widetilde A_jr^E,&
 r^E\widetilde K'_j&=\widetilde K_jr^U,&
 r^E\widetilde q'&=\widetilde q r^U,
\end{aligned}                                             \tag{3.2}
\]

where

\[
 \widetilde q'T'_j=\widetilde A'_j\widetilde q',\qquad
 H'_j=\widehat C'_j-T'_j,
 \qquad \widetilde q'H'_j=\widetilde K'_j                \tag{3.3}
\]

on the retained admissible source.  The connection interpreter is applied to
the source value of its child; (widetilde K'_j) is not a target
endomorphism.

All linear operations in (3.2) take zero to zero.  For product, inverse,
cube, fixed conjugation, relative commutator, and moving-prefix constructors,
the registered coarse constructor with zero child records must itself be the
zero source record, with fixed actors and all side/path tags retained.  This
zero law, not naturality alone, preserves (K_U^{\rm adm}).

Let (x) be a symbolic reachable state.  Write

\[
 c(x)=\llbracket G(x)\rrbracket_U,qquad
 Q(G(x))=\llbracket G(x)\rrbracket_E.                    \tag{3.4}
\]

The load-bearing finite theorem to replay is the symbolic identity

\[
 c(x)\in K_U^{\rm adm},\qquad
 \boxed{\operatorname{Beta}(x)=Q(G(x))}                  \tag{3.5}
\]

for every state sort and transition case.  Specialization may read the
retained state (x); it may not add a leaf or source relation after seeing
the numerical value of (operatorname{Beta}(x)).

### Theorem 3.1 (actual-defect compiler gives a pointed preimage)

Assume the registered leaf checks, constructor equations, zero laws, and the
finite symbolic identity (3.5).  Then for every reachable specialization,

\[
 c(x)\in K_U^{\rm adm},\qquad
 \widetilde q'c(x)=\operatorname{Beta}(x).                \tag{3.6}
\]

Consequently, when (operatorname{Beta}(x)=\beta_\sigma(u)), formula

\[
 u'=\sigma(u)+c(x)                                       \tag{3.7}
\]

is the required fine lift.

#### Proof

Structural induction on the finite grammar gives kernel membership from the
leaf checks and zero-preserving naturality.  V524's unaggregated mixed-tree
replay, using (3.2)--(3.3) for (T/H) nodes and the registered direct row for
each other constructor, gives
(widetilde q'c(x)=Q(G(x))).  Apply (3.5) and Theorem 1.1.  \(\square\)

Finding and replaying one tree after observing one defect is a valid
one-edge certificate, but not this theorem's uniform compiler.  Assertion of
(3.5) without finite state sorts and transition cases merely renames an
infinite family of membership problems.

## 4. Cofinal recursion on exact word-bearing sources

Let (0<1<2<\cdots) be a registered cofinal ladder in an inverse system.
At level (n), use exact word-bearing sources (U_n), unaggregated targets
(widetilde E_n), compatible targets (\rho_n), and reductions satisfying

\[
\begin{aligned}
 r^U_{n+1,n}\sigma_n&=1,&
 r^E_{n+1,n}\widetilde q_{n+1}
   &=\widetilde q_nr^U_{n+1,n},\\
 r^E_{n+1,n}\rho_{n+1}&=\rho_n,&
 \widetilde q_0u_0&=\rho_0.                             
\end{aligned}                                             \tag{4.1}
\]

Assume one finite compiler schema covers every edge sort and, for the
recursively reached state (x_n), proves

\[
 \rho_{n+1}-\widetilde q_{n+1}\sigma_n(u_n)
 =Q_{n+1}(G(x_n)),qquad
 c_n:=\llbracket G(x_n)\rrbracket_U
 \in\ker r^U_{n+1,n}.                                   \tag{4.2}
\]

Define

\[
 \boxed{u_{n+1}=\sigma_n(u_n)+c_n.}                     \tag{4.3}
\]

### Theorem 4.1 (one point to a cofinal compatible family)

For all (n),

\[
 r^U_{n+1,n}u_{n+1}=u_n,qquad
 \widetilde q_nu_n=\rho_n.                              \tag{4.4}
\]

Thus ((u_n)) is a compatible point of the inverse limit.  No fresh
membership search occurs after the finite compiler theorem (4.2).

#### Proof

Theorem 3.1 and Theorem 1.1 give (4.4) at each edge.  Induction beginning at
(u_0) gives the family.  \(\square\)

If the registered refinement category branches, its reductions must satisfy
the full cocycle equations

\[
 r_{\ell,n}=r_{m,n}r_{\ell,m}                            \tag{4.5}
\]

and the ladder must actually be cofinal.  Then reduction from a sufficiently
late ladder level defines every off-ladder coordinate independently of the
choice of that late level.  Selector path-independence is not separately
needed.  Without a cofinal chain, use the finite-fibre inverse-limit theorem
with its full functorial and surjectivity hypotheses; unrelated edgewise
choices do not automatically agree around diamonds.

The phrase “word-bearing” in this theorem requires either that (U_n) itself
has canonical ordered materialization and structural reduction, or an
explicit materialization map with those properties.  Coefficient (2) is
materialized as literal inverse, and compatible additive coordinates alone
are not treated as compatible nonabelian words.

## 5. The owner-depth grid and the bridge to v504/v519

Owner refinement and Newton depth are different indices.  Let (X_n^r) be
the exact source at owner (n) and correction depth (r).  The required
double system contains the commuting squares

\[
\begin{CD}
 X_m^{r+1} @>>> X_m^r\\
 @V{r^X_{m,n}}VV @VV{r^X_{m,n}}V\\
 X_n^{r+1} @>>> X_n^r
\end{CD}                                                  \tag{5.1}
\]

and the proof-carrying retyping naturality

\[
 r^X_{m,n}\operatorname{RetypeZero}_{m,r}(T,\zeta)
 =\operatorname{RetypeZero}_{n,r}
   (r^X_{m,n}T,r\zeta).                                  \tag{5.2}
\]

Return, actor action, product, inverse, materialization, the physical maps,
and the compiler (G) commute with the same horizontal reductions.  The
v519 base return discrepancy is one compatible DAG, not an unrelated
Schreier choice at every owner.

To enter v504, either identify (U_n=X_n^0) and
(P=\varprojlim_nX_n^0), or provide compatible evaluation maps

\[
 e_n:U_n\longrightarrow X_n^0,qquad
 r^X_{m,n}e_m=e_nr^U_{m,n}.                              \tag{5.3}
\]

For the fixed initial whole-point word (w_0), the unaggregated target
family must also satisfy

\[
 \alpha_n\widetilde q_n=B_ne_n,qquad
 \alpha_n\rho_n=\Phi_n(w_0).                            \tag{5.4}
\]

Equations (4.4), (5.3), and (5.4) then give an element (p\in P) with

\[
 \boxed{Bp=\Phi(w_0),}                                  \tag{5.5}
\]

which is exactly the initial-image premise of v504 Theorem 6.1.

Subject separately to actual `PHYSICAL-JET-SATURATION`, all v504 compactness,
strictness, side, Cauchy and continuity hypotheses, and the v519 compatible
base discrepancy, `SOURCE-GRADE-EXACT`, return-stability, separation and
naturality hypotheses, the ordinary corrections from v504 and the affine
return recursion from v519 give one return-fixed coherent relative pro-3
lift.  Neither theorem creates the other's source records.

## 6. Relation to the already proved v228 jump

This note does not restart the earlier Neumann argument.  V228 already gives
one concrete way to discharge an all-rung pointed compiler on the matched
relative pro-3 lane:

\[
 \text{accepted first-shadow ancestry}
 \longrightarrow M
 \xrightarrow{\eta_{H1}=\eta_{H2}=\eta_P=0}
 \text{one universal word-pair identity}
 \longrightarrow \text{all pro-3 rungs}.                \tag{6.1}
\]

The exact three PB endpoints in (6.1), not one quotient screen, are the
load-bearing finite success.  V191/v194/v198/v228 then supply the universal
boundary and Neumann compiler without searching each rung.  V528 isolates
the more general pointed relative-image statement needed to connect that
mechanism, or a v524 (T/H) compiler, to exact owner refinements and the
physical source.  Full (\ker r^E) coverage is only the v526 fallback.

## 7. Smallest actual R07 receipt and current boundary

The witness-first route now asks for, for every finite universal edge sort:

1. exact admissible source and eleven-slot target bases, the maps
   (q,r^U,r^E), and selected section columns;
2. a canonical compatible target-family rule and the direct pointed defect;
3. preregistered literal source-kernel leaves with independently computed
   images and complete owner/path/side/grade/boundary/localization tags;
4. finite (T/H) and constructor tables satisfying (3.2)--(3.3), zero laws,
   all eleven occurrence replays, and structural reduction;
5. the finite reachable-state compiler and a symbolic proof of (3.5);
6. an accepted full path-bearing A0 row and independent replay of every
   transition case; and
7. the inverse-system, materialization, owner-depth, v504, and v519 receipts
   in Sections 4--5.

A producer-selected rank, endpoint-only equality, post-aggregation equality,
or an “actual-defect leaf” declared after the defect is observed is not this
receipt.  If the finite compiler cannot be proved, the strong fallback is the
full unaggregated relative-kernel basis cover of v526.

~~~text
POINTED ONE-EDGE OBSTRUCTION:                         PAPER-CLOSED
SECTION-INDEPENDENT OBSTRUCTION CLASS:                PAPER-CLOSED
PARTIAL DEFECT-CLASS SELECTOR:                        PAPER-CLOSED, CONDITIONAL
FULL KERNEL COVER NEEDED FOR ONE POINT:               NO
MINIMAL SYZYGY EQUIVALENCE:                           PAPER-CLOSED
FINITE SYMBOLIC COMPILER => POINTED PREIMAGE:         PAPER-CLOSED, CONDITIONAL
COFINAL RECURSION FROM ONE COARSE POINT:               PAPER-CLOSED, CONDITIONAL
V228 EXACT-ENDPOINT => ALL PRO-3 JUMP:                 ALREADY PAPER-CLOSED
ACTUAL R07 COMPILER / KERNEL LEAVES / T-H TABLES:      OPEN A4/P1 GATE
ACTUAL TARGET / MATERIALIZATION / OWNER-DEPTH GRID:    OPEN RECEIPT
ACTUAL FULL COARSE A0 MEMBER:                          OPEN
ACTUAL PHYSICAL-JET / SOURCE-GRADE RECEIPTS:           OPEN A4/P1 GATES
COMPATIBLE R07 LIFT / FAKE / IHARA:                   NOT DECLARED
verified=false
~~~

R07_ACTUAL_DEFECT_COMPILER_RELATIVE_LIFT_V528_PAPER_CANDIDATE
\r


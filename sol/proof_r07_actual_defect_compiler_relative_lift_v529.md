# R07 actual-defect compiler relative lift v529

Author: root Sol / 2026-09-04

Status: citation-ready paper successor to v528, incorporating every narrow
repair in the Task826 hostile audit.  The pointed obstruction theorem and the
finite-compiler implication are paper results.  Their R07 application remains
conditional on the actual word-bearing receipts in Section 7.  This note does
not turn an endpoint candidate into A0 and does not declare a compatible lift,
fake certificate, or Ihara witness.  verified=false.

## 1. Exact pointed obstruction

Let \(k=\mathbf F_3\), and consider a commutative square of typed \(k\)-linear
maps on the exact admissible instruction sources

\[
\begin{CD}
 U'_* @>{q'}>> E'\\
 @V{r^U}VV       @VV{r^E}V\\
 U_*  @>{q}>> E .
\end{CD}                                                   \tag{1.1}
\]

Assume \(r^U\) is onto and choose a linear section

\[
 \sigma:U_*\longrightarrow U'_*,\qquad r^U\sigma=1.       \tag{1.2}
\]

Fix targets and a coarse solution satisfying

\[
 r^E\rho'=\rho,\qquad qu=\rho.                             \tag{1.3}
\]

Set

\[
 K_U^{\rm adm}=\ker(r^U:U'_*\to U_*),\qquad K_E=\ker r^E
\]

and

\[
 \beta_\sigma(u)=\rho'-q'\sigma(u)\in K_E.                \tag{1.4}
\]

### Theorem 1.1 (pointed relative obstruction)

There is a fine solution \(u'\in U'_*\) with

\[
 r^Uu'=u,\qquad q'u'=\rho'                                \tag{1.5}
\]

if and only if

\[
 \boxed{\beta_\sigma(u)\in q'(K_U^{\rm adm}).}            \tag{1.6}
\]

If \(c\in K_U^{\rm adm}\) and \(q'c=\beta_\sigma(u)\), then

\[
 \boxed{u'=\sigma(u)+c.}                                  \tag{1.7}
\]

#### Proof

For such a \(c\), reduction of (1.7) is \(u\), and its target is
\(q'\sigma(u)+\beta_\sigma(u)=\rho'\).  Conversely, if \(u'\) satisfies
(1.5), then \(c=u'-\sigma(u)\) lies in \(K_U^{\rm adm}\) and has image
\(\rho'-q'\sigma(u)\).  \(\square\)

The quotient obstruction

\[
 [\beta_\sigma(u)]\in K_E/q'(K_U^{\rm adm})               \tag{1.8}
\]

is well-defined because \(q'(K_U^{\rm adm})\subseteq K_E\).  It is independent
of the section: two sections differ by a map into \(K_U^{\rm adm}\), and the
two defects differ by its \(q'\)-image.  A pinned lane, partial selector, and
literal spelling may still depend on the chosen section.

## 2. Pointed, lane, and full conditions

Let \(L\subseteq q^{-1}(\rho)\) be a declared reachable lane and
\(D\leq K_E\).  A class-specific partial homotopy is a typed linear map

\[
 h:D\longrightarrow K_U^{\rm adm},\qquad q'h=\iota_D,
 \qquad \beta_\sigma(L)\subseteq D.                        \tag{2.1}
\]

It gives

\[
 \operatorname{Lift}(u)
 =\sigma(u)+h\!\left(\beta_\sigma(u)\right).               \tag{2.2}
\]

In the finite registered setting, preimages of a fixed basis of \(D\) are
part of the finite receipt.  Thus

\[
 q'(K_U^{\rm adm})=K_E
 \Longrightarrow
 \text{(2.1) on the declared lane}
 \Longrightarrow
 \text{(1.6) at the current point}.                        \tag{2.3}
\]

The reverse implications fail in general, but equality cases are allowed.
For example, \(D=K_E\), one defect spanning \(D\), or zero-dimensional spaces
can make adjacent conditions coincide.  Hence v526 is an exact all-fibre
fallback, not a necessary condition for one R07 witness.

Put

\[
 Z'=\ker q',\qquad Z=\ker q.                               \tag{2.4}
\]

### Lemma 2.1 (directionwise syzygy equivalence)

Assume

\[
 K_E\subseteq\operatorname{im}q',\qquad
 Z\subseteq\operatorname{im}r^U.                           \tag{2.5}
\]

Then

\[
 \boxed{q'(K_U^{\rm adm})=K_E
 \quad\Longleftrightarrow\quad r^U(Z')=Z.}                 \tag{2.6}
\]

These are exactly the two directionwise image hypotheses used by the proof;
they are not claimed logically necessary in every degenerate square.

#### Proof

Assume \(r^U(Z')=Z\).  For \(e'\in K_E\), choose \(v'\) with \(q'v'=e'\).
Then \(r^Uv'\in Z\), so choose \(z'\in Z'\) with \(r^Uz'=r^Uv'\).
Consequently \(v'-z'\in K_U^{\rm adm}\) and \(q'(v'-z')=e'\).

Conversely, take \(z\in Z\) and choose \(v'\) with \(r^Uv'=z\).
Then \(q'v'\in K_E\).  Full relative-image equality gives
\(c\in K_U^{\rm adm}\) with \(q'c=q'v'\).  Thus \(v'-c\in Z'\) and
\(r^U(v'-c)=z\).  \(\square\)

For the pointed form, let \(\beta\in K_E\), choose \(v'\in U'_*\) with
\(q'v'=\beta\), and put \(z=r^Uv'\in Z\).  The same subtraction gives

\[
 \boxed{\beta\in q'(K_U^{\rm adm})
 \quad\Longleftrightarrow\quad z\in r^U(Z').}              \tag{2.7}
\]

This shortcut is useful only if \(v'\) comes from an independent structural
rule.  Searching for \(v'\) after observing \(\beta\) is another membership
problem.  Ordinary exactness at cellular \(C_1\) alone proves neither (2.6)
nor (2.7); relator syzygies are load-bearing.

## 3. Total finite compiler on the actual defect lane

Work before aggregation in the eleven-slot target

\[
 \widetilde E'=\bigoplus_{o=1}^{11}E'_o{}^{\rm tag},
 \qquad \widetilde q':U'_*\longrightarrow\widetilde E'.   \tag{3.1}
\]

Before numerical specialization of the fine defect, register:

1. finitely many edge sorts and reachable-state sorts;
2. a finite roster of literal source leaves
   \(s_a\in K_U^{\rm adm}\), with independent source-reduction and
   unaggregated-target replay;
3. a finite typed constructor signature, its target interpreters, reduction
   naturality, and zero laws;
4. a reachable-state invariant; and
5. a total terminating structural program \(G\) over that finite signature.

Every base and transition clause of \(G\) must be an explicit finite
constructor expression in preregistered leaves.  No clause may call a rank,
membership, preimage, satisfiability, or unbounded-search oracle.  Termination
and preservation of the finite reachable-state invariant are proved once.
Every specialization therefore produces a finite instruction tree.

For the v524 transfer/connection fragment, the homogeneous source domains,
codomains, owner, side, and grade shifts are part of the types, and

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
 H'_j=\widehat C'_j-T'_j,\qquad
 \widetilde q'H'_j=\widetilde K'_j.                        \tag{3.3}
\]

The connection interpreter \(\widetilde K'_j\) is evaluated on the retained
source child; it is not a target endomorphism.  Linear constructors preserve
zero.  For product, inverse, cube, fixed conjugation, relative commutator, and
moving-prefix constructors, one separately replays that zero child records,
with all fixed actor/path/side tags retained, give the zero coarse source
record.  Naturality alone is not a zero law.

For a symbolic reachable state \(x\), write

\[
 c(x)=\llbracket G(x)\rrbracket_U,\qquad
 Q(G(x))=\llbracket G(x)\rrbracket_E.                      \tag{3.4}
\]

Kernel membership is derived uniformly by structural induction from the
kernel leaves and zero-preserving naturality.  The separately replayed
symbolic target identity is

\[
 \boxed{\operatorname{Beta}(x)=Q(G(x))},\qquad
 \operatorname{Beta}(x)=\rho'(x)-q'\sigma(u(x)).           \tag{3.5}
\]

The finitely many base and transition identities establish (3.5) for every
reachable state.  Specialization may read \(x\); it may not add a leaf,
relation, or transition after inspecting \(\operatorname{Beta}(x)\).

### Theorem 3.1 (actual-defect compiler gives a pointed preimage)

Under the registered leaf checks, constructor equations, zero laws,
termination, reachable-state invariant, and finite identities (3.5), every
reachable specialization satisfies

\[
 c(x)\in K_U^{\rm adm},\qquad
 \widetilde q'c(x)=\operatorname{Beta}(x).                 \tag{3.6}
\]

Therefore, when \(\operatorname{Beta}(x)=\beta_\sigma(u)\),

\[
 u'=\sigma(u)+c(x)                                        \tag{3.7}
\]

is the required fine lift.

#### Proof

Structural induction on the finite tree gives source-kernel membership from
the leaf checks, zero laws, and source naturality.  The same induction, using
(3.2)--(3.3) for \(T/H\) nodes and the registered direct target equation for
each other constructor, gives
\(\widetilde q'c(x)=Q(G(x))=\operatorname{Beta}(x)\).
Theorem 1.1 finishes the proof.  \(\square\)

A tree found only after observing one numerical defect is a valid one-edge
certificate, not this uniform theorem.  Finitely many sort names do not help
if a transition hides a fresh membership search.

## 4. Cofinal recursion on word-bearing sources

Let \(0<1<2<\cdots\) be a registered cofinal ladder.  At level \(n\), use
exact word-bearing sources \(U_n\), unaggregated targets
\(\widetilde E_n\), compatible targets \(\rho_n\), and

\[
\begin{aligned}
 r^U_{n+1,n}\sigma_n&=1,&
 r^E_{n+1,n}\widetilde q_{n+1}
   &=\widetilde q_nr^U_{n+1,n},\\
 r^E_{n+1,n}\rho_{n+1}&=\rho_n,&
 \widetilde q_0u_0&=\rho_0 .
\end{aligned}                                             \tag{4.1}
\]

Assume one total finite compiler schema covers every edge sort and proves,
for the recursively reached state \(x_n\),

\[
\begin{aligned}
 \rho_{n+1}-\widetilde q_{n+1}\sigma_n(u_n)
   &=Q_{n+1}(G(x_n)),\\
 c_n:=\llbracket G(x_n)\rrbracket_U
   &\in\ker r^U_{n+1,n}.
\end{aligned}                                             \tag{4.2}
\]

Define

\[
 \boxed{u_{n+1}=\sigma_n(u_n)+c_n.}                        \tag{4.3}
\]

### Theorem 4.1 (one point to a cofinal compatible family)

For every \(n\),

\[
 r^U_{n+1,n}u_{n+1}=u_n,\qquad
 \widetilde q_nu_n=\rho_n.                                \tag{4.4}
\]

Hence \((u_n)\) is a compatible inverse-limit point and no fresh membership
search occurs after the finite compiler theorem.

#### Proof

Theorem 3.1 and Theorem 1.1 give (4.4) on each edge; induction from \(u_0\)
gives the family.  \(\square\)

For a branching refinement category, write the cocycle equations separately:

\[
\begin{aligned}
 r^U_{\ell,n}&=r^U_{m,n}r^U_{\ell,m},\\
 r^E_{\ell,n}&=r^E_{m,n}r^E_{\ell,m},\\
 r^W_{\ell,n}&=r^W_{m,n}r^W_{\ell,m}.
\end{aligned}                                             \tag{4.5}
\]

Here \(r^W\) is structural word/materialization reduction.  A cofinal chain
then defines every off-chain coordinate independently of the later chain
representative.  Without a cofinal chain, the alternative compactness theorem
requires a functorial inverse system of nonempty finite lane fibres and
surjective bonding maps on those lane fibres.  A selector for one point along
one outgoing edge does not imply this branching surjectivity.

Word-bearing means either that \(U_n\) is a canonical ordered word/DAG owner
or that a fixed ordered materialization commutes with structural reduction.
Coefficient \(2\) is literal inverse.  Equal aggregated coordinates alone do
not prove common ancestry.

## 5. Owner depth versus Newton depth

Let \(X_n^r\) denote owner \(n\) and correction depth \(r\).  The double
system contains

\[
\begin{CD}
 X_m^{r+1} @>>> X_m^r\\
 @V{r^X_{m,n}}VV @VV{r^X_{m,n}}V\\
 X_n^{r+1} @>>> X_n^r
\end{CD}                                                  \tag{5.1}
\]

and proof-carrying retyping naturality

\[
 r^X_{m,n}\operatorname{RetypeZero}_{m,r}(T,\zeta)
 =\operatorname{RetypeZero}_{n,r}
   (r^X_{m,n}T,r^\zeta_{m,n}\zeta).                       \tag{5.2}
\]

The certificate reduction \(r^\zeta\) preserves source grade, side, and path
tags.  Return, actor action, product, inverse, materialization, physical maps,
and \(G\) commute with horizontal reduction.  The v519 base discrepancy is
one compatible DAG rather than unrelated Schreier choices.

To enter v504, either identify \(U_n=X_n^0\) and
\(P=\varprojlim_nX_n^0\), or give

\[
 e_n:U_n\longrightarrow X_n^0,\qquad
 r^X_{m,n}e_m=e_nr^U_{m,n}.                               \tag{5.3}
\]

For the fixed initial whole-point word \(w_0\), also require

\[
 \alpha_n\widetilde q_n=B_ne_n,\qquad
 \alpha_n\rho_n=\Phi_n(w_0).                              \tag{5.4}
\]

Then (4.4), (5.3), and (5.4), interpreted in the separated inverse limits,
give \(p\in P\) with

\[
 \boxed{Bp=\Phi(w_0).}                                    \tag{5.5}
\]

This is exactly v504's initial-image premise.  Subject separately to the
actual PHYSICAL-JET-SATURATION, compactness, strictness, side, Cauchy,
continuity, and the v519 compatible base-discrepancy, SOURCE-GRADE-EXACT,
return-stability, separation, and naturality receipts, v504 and v519 yield a
return-fixed coherent relative pro-\(3\) lift.  Neither paper manufactures the
other's source records.

## 6. Exact relation to v228

V228 is a conditional theorem on a different, matched three-block defect
target.  Conditional on one fixed multiplier \(M\) satisfying all three exact
PB endpoint identities, it removes rung-by-rung multiplier selection:

\[
 M
 \xrightarrow{\eta_{H1}=\eta_{H2}=\eta_P=0}
 \text{one matched word-pair identity}
 \longrightarrow \text{all matched relative pro-\(3\) rungs}.       \tag{6.1}
\]

This implication is already paper-closed, including its finite boundary and
Neumann construction, subject to v174's nonlinear domain hypotheses.
However, the actual \(M\), all three exact endpoint identities, their PB
boundary chains, and the comparison into v529's unaggregated source/target
ABI remain open.

Indeed v228 proves, in each complete PB boundary quotient,

\[
 e_B-(M\star d)_B=D_{2,B}q_B,                              \tag{6.2}
\]

whereas Theorem 3.1 needs a registered source-kernel tree whose direct
eleven-slot replay is the pointed defect.  A tagged pre-aggregation vector may
be nonzero although its boundary quotient is zero.  To instantiate v529 from
v228 one must compile \(M\), the three \(q_B\), and the Neumann corrections
into the exact word-bearing source and replay source reduction, all eleven
occurrences, materialization, and owner naturality.

Thus v228 is a candidate source for the actual compiler, not a discharged
instance of the v529 compiler and not an accepted A0 row.

## 7. Smallest actual R07 receipt and status

For each finite universal edge sort, the witness-first route requires:

1. immutable admissible source and eleven-slot target bases; exact
   \(\widetilde q,r^U,r^E\); and section columns replaying \(r^U\sigma=1\);
2. a canonical compatible target rule, the explicit
   \(\operatorname{Beta}=\rho'-\widetilde q'\sigma(u)\), and the accepted
   coarse A0 row;
3. target-independent literal source-kernel leaves with direct source
   reduction, unaggregated image replay, and complete owner/path/side/grade/
   boundary/localization fields;
4. homogeneous \(T/\widehat C/H\) columns, the six constructor families,
   zero laws, eleven occurrence replays, and full reduction naturality;
5. the total terminating finite compiler, every finite base/transition
   expression, reachable-state invariant, and symbolic target identities;
6. structural ordered materialization and source/target/word cocycles;
7. the owner-depth grid, evaluation into \(P\), and accepted v504/v519
   physical/source-grade receipts; and
8. if the v228 route is used, its actual \(M\), three endpoint receipts,
   finite boundary chains, nonlinear domain gates, and source-ABI comparison.

Every finite row must be independently replayed.  A producer-selected rank,
endpoint-only equality, post-aggregation equality, or a leaf created after
observing the defect is insufficient.  Failure to find a compiler is UNKNOWN,
not nonexistence.

~~~text
POINTED OBSTRUCTION / SECTION-INDEPENDENT CLASS:       PAPER-CLOSED
FULL => LANE => POINT HIERARCHY:                        PAPER-CLOSED, NON-STRICT
SYZYGY EQUIVALENCE UNDER (2.5):                        PAPER-CLOSED
POINTED SYZYGY FORM WITH beta IN K_E AND v':           PAPER-CLOSED
FINITE TOTAL COMPILER => POINTED PREIMAGE:             PAPER-CLOSED, CONDITIONAL
COFINAL LADDER RECURSION WITH TARGET/WORD DATA:         PAPER-CLOSED, CONDITIONAL
BRANCHING LANE-FIBRE INVERSE LIMIT:                    PAPER-CLOSED, CONDITIONAL
OWNER/DEPTH + P BRIDGE:                                PAPER-CLOSED IMPLICATION; ACTUAL RECEIPT OPEN
V228 EXACT-ENDPOINT ALL-RUNG IMPLICATION:              PAPER-CLOSED, CONDITIONAL
ACTUAL V228 M / THREE ENDPOINTS / q_B:                 OPEN
ACTUAL R07 COMPILER / KERNEL LEAVES / T-H TABLES:      OPEN A4/P1 GATE
ACTUAL TARGET / MATERIALIZATION / OWNER-DEPTH GRID:    OPEN RECEIPT
ACTUAL FULL COARSE A0 MEMBER:                          OPEN
ACTUAL PHYSICAL-JET / SOURCE-GRADE RECEIPTS:           OPEN A4/P1 GATES
COMPATIBLE R07 LIFT / FAKE / IHARA:                   NOT DECLARED
verified=false
~~~

R07_ACTUAL_DEFECT_COMPILER_RELATIVE_LIFT_V529_PAPER_CANDIDATE

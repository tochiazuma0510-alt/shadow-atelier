# Luna reply 152 — B4 chief-factor obstruction audit (v1)

Date: 2026-08-16

## Verdict

The B4 contrapositive can be reduced, at a first bad finite B4-stable refinement, to a simultaneous lifting problem for the order-2, order-3, and order-5 equations. The exact obstruction is a class in a joint norm cokernel. This is stronger and more precise than saying “the obstruction is in H^2”.

The calculation also gives a sharp negative result about the often suggested shortcut:

- if the residual chief factor has characteristic \(p\nmid 30\), each one of the three cyclic equations can be solved separately by averaging;
- that fact alone does not solve the three equations with one common correction, and does not prove a B4 lift;
- the missing ingredient is an explicitly typed B4/A.18 equivariant lifting complex (including the coface transport maps), together with a contraction or an equivalent surjectivity theorem for its joint norm map.

For \(p=2,3,5\), the individual norm cokernels remain possible, and the current D972/Q0 and fixed-158 receipts do not provide the missing typed action. I found no paper-level typed counterexample and no global B4 theorem. The logically correct status is:

\[
\boxed{\text{B4-A/B global adjudication: UNKNOWN.}}
\]

No GAP or production computation was used here.

## 1. First-bad refinement and chief factor

Let \(M\) be the marked roof and let \(K\lneq H\leq M\) be B4-stable finite-index normal subgroups, with \(H\) the last good level in a minimal-counterexample argument. Write

\[
1\longrightarrow V=H/K\longrightarrow
E_K=PB_4/K\longrightarrow E_H=PB_4/H\longrightarrow1. \tag{1}
\]

After taking a minimal B4-stable normal section, \(V\) is characteristically simple: either an elementary abelian \(p\)-group (a finite \(F_p\)-module), or a direct power \(S^t\) of a nonabelian finite simple group. The quotient \(E_H\) still carries the marked B4 data; it is not legitimate to replace it by an untyped abstract finite quotient.

Fix a good-level pair \((m,f_0)\) and a chosen lift of its representative to \(E_K\). The two gentle equations are the order-2 and order-3 components of paper equations (2.18) and (2.19). The fifth equation is the B4 pentagon (2.20), and may be written as the five-coface defect only after using the typed A.18 bridge. On the PENT-FORM' route the corresponding word is

\[
\widetilde D(f)=
 f(x_{45},x_{34})^{-1}
 f(x_{12},x_{15})^{-1}
 f(x_{23},x_{34})
 f(x_{45},x_{51})
 f(x_{12},x_{23}). \tag{2}
\]

The distinction matters: docs/notes/b4_direct_adjudication_feasibility_v1_2.md:153--173 proves the unconditional PENT-FORM' statement for \(\widetilde D\), while the reduction to a chosen PENT_W word requires the additional typed condition recorded there. Every finite lifting receipt must name which of (2.20), \(\widetilde D\), or PENT_W it actually replays.

For the common-action notation, let

\[
a_2=f_0\theta,\qquad
a_3=(y^m f_0)\tau^{-1},\qquad
a_5=f_0\rho^{-1},
\]

with the convention adjusted to the representative used by the A.18 cofaces. Their residual defects are

\[
\beta_2=a_2^2,\qquad
\beta_3=a_3^3,\qquad
\beta_5=a_5^5\in V. \tag{3}
\]

For an abelian chief factor put
\(\alpha_r=\operatorname{Ad}(a_r)|_V\) and
\(N_r=1+\alpha_r+\cdots+\alpha_r^{r-1}\). The equations imply
\(\alpha_r^r=1\) and \(\beta_r\in V^{\alpha_r}\). If a correction \(v\in V\) is made to the lifted representative, the individual residuals become

\[
(va_r)^r=N_r(v)+\beta_r. \tag{4}
\]

In the actual B4 system the same correction is transported through the relevant coface maps. Denote those linear transport maps by \(\lambda_r\) (they are part of the typed A.18 data, not an automatic identity map). The joint correction map is therefore

\[
\Psi_V:V\longrightarrow
 V^{\alpha_2}\oplus V^{\alpha_3}\oplus V^{\alpha_5},
 \qquad
 v\longmapsto
 \bigl(N_2\lambda_2(v),N_3\lambda_3(v),N_5\lambda_5(v)\bigr). \tag{5}
\]

The exact chief-factor criterion is

\[
\boxed{\quad
\text{a compatible lift exists at this chief step}
\iff
[(-\beta_2,-\beta_3,-\beta_5)]=0
\text{ in }\operatorname{coker}\Psi_V .
\quad} \tag{6}
\]

Changing the initial lift changes the defect triple by an element of \(\operatorname{im}\Psi_V\), so (6) is independent of that choice. This is the usable obstruction statement. It explicitly includes the simultaneous nature of the equations and prevents an \(H^2\) slogan from hiding the coupling.

A typed B4 proof must additionally verify: coface compatibility of the \(\lambda_r\), the marked \(m\)-equation, onto-ness and representative independence, and that the corrected pair remains in the required charming/heart domain. Equation (6) by itself is only the chief-factor step.

## 2. What \(p\nmid 30\) does and does not prove

For a single cyclic equation of prime order \(r\in\{2,3,5\}\), if \(p\nmid r\), the norm has the splitting

\[
N_r=r\,e_r,\qquad
e_r=r^{-1}(1+\alpha_r+\cdots+\alpha_r^{r-1}),
\]

where \(e_r\) is the projector onto \(V^{\alpha_r}\). Thus \(N_r:V\to V^{\alpha_r}\) is onto. Equivalently, the individual cyclic obstruction is absorbed. The same statement follows group-theoretically from Schur--Zassenhaus for an individual coprime cyclic extension.

It does not follow that the joint map (5) is onto. Even the untyped trivial-action model

\[
V=\mathbf F_p,\qquad
\Psi(v)=(2v,3v,5v),\qquad p\nmid30
\]

has a two-dimensional cokernel, so the defect \((1,0,0)\) cannot be removed by one common \(v\). This is a warning model, not a PB4 counterexample; it proves exactly why “average each equation” is not a B4 theorem.

A valid conditional absorption lemma is the following.

**Conditional \(p\nmid30\) lemma.** Suppose the actual A.18 coface transports make (5) a finite B4-equivariant cochain complex, the defect triple is a cocycle in that complex, and the complex admits a B4-equivariant contracting homotopy obtained by averaging over the finite relabelling group (whose order has only primes \(2,3,5\)). If \(p\nmid30\), the cocycle is a coboundary, hence (6) vanishes.

The proof is the Reynolds-operator argument: division by the relevant group orders is legal in \(F_p\), and the averaged homotopy commutes with the B4 action. What is missing in the present record is the typed complex itself: no verified \(\lambda_r\), cocycle identity, or contracting homotopy has been supplied for the actual B4 equations. Therefore \(p\nmid30\) is a conditional reduction, not a completed global B4 result.

## 3. Exceptional characteristics

For an elementary abelian \(V\), the residual terms are

\[
\begin{array}{c|c|c}
p & \text{equation} & \text{possible individual quotient}\\ \hline
2 & \text{theta/order 2} & V^{\alpha_2}/N_2V\\
3 & \text{tau/order 3} & V^{\alpha_3}/N_3V\\
5 & \text{five-coface/pentagon} & V^{\alpha_5}/N_5V .
\end{array}
\]

The joint class is still in \(\operatorname{coker}\Psi_V\), not in the direct sum of these three displayed quotients: one correction must solve all three equations and the coface transports can couple them.

The finite pure roof used in the D972 calibration has order

\[
|Q_0|=1,469,664=2^5\,3^8\,7
\]

(as recorded in sol/luna_reply_152_b4_semantic_bridge.md:85--114). Its order has no factor \(5\), so an ordinary extension of that particular finite quotient by a 5-group splits by Schur--Zassenhaus. This says nothing about the B4-equivariant pentagon section: the action of the coface/permutation data and the marked equations must still be shown to preserve a section. It also says nothing about arbitrary lower refinements whose quotient need not be \(Q_0\).

The fixed-158 universal-group lane only supplies the mask quotient and its reported kernel abelianization \(C_9^{10}\); it does not eliminate the exceptional chief factors in a B4-stable refinement and does not supply the typed \(\lambda_r\). In particular, it cannot be used as a p=2/p=3 substitute for the chief-factor proof. The earlier C2^6 and ESCAPE controls are B3 or finite diagnostic controls, not this missing B4 theorem.

For a nonabelian chief factor \(V=S^t\), replace (4) by the exact nonlinear sets

\[
\mathcal O_r(a_r)=
 \{v\in V:(v a_r)^r=1\},\qquad r=2,3,5. \tag{7}
\]

The B4 lift test is the transported intersection of the three sets, together with the marked equation, onto condition, representative independence, and heart/charming conditions. Nonemptiness of one \(\mathcal O_r\) is not enough. Schur--Zassenhaus gives an individual complement only under a coprimality hypothesis and does not give a common B4-equivariant complement. No typed nonabelian counterexample has been constructed here.

## 4. Why a fixed-158 identity cannot imply global B4-B

Let \(G=K(0,5)\), let \(I_M\) be the closed normal subgroup generated by all coface images of the roof kernel \(M\), and define \(I_K\) similarly. For \(K\leq M\),

\[
I_K\leq I_M,\qquad
U_K=G/I_K\twoheadrightarrow U_M=G/I_M. \tag{8}
\]

Consequently,

\[
\delta=1\text{ in }U_K
\Longrightarrow
\delta=1\text{ in }U_M, \tag{9}
\]

and the reverse implication is false in general. Thus an all-972 identity in one fixed finite quotient can certify membership in the coarser roof relation, but cannot certify survival through every finer B4 refinement. This is the direction recorded in sol/luna_reply_152_b4_semantic_bridge.md:383--433 and :440--462.

A sound finite B4-A receipt would instead need all of the following:

1. a typed B4-stable isolated \(K\leq M\) (or a separate proof that the chosen finite window is in the required NFI class);
2. a complete target \(s\in GT^\heartsuit(M)\) with all B4 input conditions;
3. the complete source fiber of lifts into \(GT(K)\), including all marked and representative choices;
4. an exact replay of (2.18), (2.19), and (2.20) (or of \(\widetilde D\) with its proved bridge) for every fiber member;
5. an empty fiber, or a nonidentity pentagon defect for every possible fiber member.

Then Corollary 3.13 (papers/txt/2008.00066-what-are-gt-shadows.txt:3014--3030) gives the desired fake/non-survival conclusion.

A fixed-158 nonidentity can replace this only under a separate DEFECT-PERSISTENCE hypothesis: every admissible \(K\)-representative reducing to the roof representative must have the same nonzero typed defect in the \(K\)-quotient, and the coface, onto, and representative-independence conditions must be preserved. A single word, even with a lossless relator replay certificate, does not establish that hypothesis. In particular, a purported implication “fake at K implies the fixed-158 defect is nontrivial” has the quotient direction backwards unless this extra persistence theorem is proved.

## 5. Minimal theorem package still needed

The shortest paper route to a genuine global B4 result is now explicit:

- prove a chief-factor theorem establishing (6) for every B4-stable chief factor, including the p=2,3,5 cases and nonlinear \(S^t\) cases;
- or prove a typed finite-fiber theorem that makes the transported intersection in (7) empty for one refinement (A), or nonempty and compatible for every refinement (B);
- then prove the cofinal/Corollary-5.4 quantifier over all \(K\leq M\), not merely the selected fixed quotient.

Neither alternative is currently present in the D972/Q0 or fixed-158 artifacts. The finite all-pass outputs therefore remain local candidate evidence only.

\[
\boxed{\text{Final status: NO\_TYPED\_COUNTEREXAMPLE;\ NO\_GLOBAL\_PROMOTION;\ UNKNOWN.}}
\]

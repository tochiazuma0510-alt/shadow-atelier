# Pro-relative-dihedral Hensel lift over a cofinal refinement v82

Author: Sol / 2026-08-25

Status: the formal inverse-limit and filtered-lifting statements below are
paper-proof candidates; the application to the actual R07 A.18 tower is
conditional on the five explicitly named uniform typing hypotheses in
Section 3 and on the nonabelian accepted-set condition in Section 6.
`cross_checked=false`, `verified=false`.  No Ihara witness is declared.

This note answers one precise question: can the relative-dihedral lift be
generalized so that one construction survives infinitely many, cofinal
refinements?  The answer is **yes at the level of a typed filtered lifting
theorem**.  The correct extra structure is not another repetition of the
finite dihedral identity.  It is a natural contracting operator for the
literal A.18 correction complex, followed by a convergent product of
successive corrections.

The theorem separates two assertions which must not be confused:

1. one successful finite lift does not force any finer lift;
2. one natural matrix identity, valid after every base change in a cofinal
   tower, does force all abelian chief refinements and makes their
   corrections compatible.

The first assertion remains false in general.  The second is proved here,
subject to actual A.18 typing.

## 1. Input already supplied by the relative-dihedral construction

Put

\[
 S=PSL(2,8),\qquad
 F_e^{\mathcal C}=F_eu_e \quad(e\in\{07,40\}),
\tag{1.1}
\]

where \(F_e\) is an arithmetic word and \(u_e\) is invisible in every
finite group having no \(S\)-composition factor.  V18 proves that the
single profinite word (1.1) has the required marked value and satisfies all
GT relations in every such finite quotient.  V33 proves, in an arbitrary
finite B4 window \(R_J\), that its literal pentagon defect lies in

\[
 B_J\cap R_S(R_J),
\tag{1.2}
\]

the intersection of Brunnian support and the \(S\)-formation residual.
Thus (1.1) is already one fixed starting word for all levels; the remaining
problem is to kill its doubly localized defects without losing
compatibility.

The explicit B3 chain from RUNG-UNIF is useful but does not do this: its
abelianization lattice remains \(2\mathbf Z^2\), so that chain is not
cofinal.  In this note all cofinality statements refer to a nested cofinal
ladder of **original B4 windows**, not to the RUNG-UNIF B3 chain.

## 2. Naturality of the universal correction operator

Let \(I\) be a cofiltered index set.  At level \(i\), let \(\Lambda_i\) be a
finite ring and suppose that for \(j\geq i\) there is a unital quotient map

\[
 q_{ji}:\Lambda_j\longrightarrow\Lambda_i.
\tag{2.1}
\]

Apply \(q_{ji}\) entrywise to matrices and column vectors.  Suppose there
are compatible complexes

\[
 \Lambda_i^3\xrightarrow{\mathbf D_{3,i}}\Lambda_i^6
 \xrightarrow{\mathbf D_{4,i}}\Lambda_i^{10},
\tag{2.2}
\]

meaning

\[
q_{ji}(\mathbf D_{r,j})=\mathbf D_{r,i}\quad(r=3,4).
\tag{2.3}
\]

Let \(\sigma\) be the fixed integer left inverse of the untwisted
arity-\(3\to4\) matrix.  Assume that every \(\sigma\mathbf D_{3,i}\) is
invertible and set

\[
 \Sigma_i=(\sigma\mathbf D_{3,i})^{-1}\sigma.
\tag{2.4}
\]

### Lemma 2.1 (NAT-UU)

For every \(j\geq i\),

\[
 q_{ji}(\Sigma_j)=\Sigma_i.
\tag{2.5}
\]

Consequently, if \(\beta_j\mapsto\beta_i\), then the closed-form
corrections

\[
 \gamma_i=-\Sigma_i\beta_i
\tag{2.6}
\]

are compatible: \(q_{ji}(\gamma_j)=\gamma_i\).

#### Proof

A unital ring map sends an inverse to the inverse of the image.  By (2.3),

\[
q_{ji}(\sigma\mathbf D_{3,j})=
\sigma\mathbf D_{3,i}.
\]

Applying \(q_{ji}\) to (2.4) proves (2.5), and (2.6) then gives the last
claim. \(\square\)

### Corollary 2.2 (completed closed form)

Let \(\Lambda=\varprojlim_i\Lambda_i\), let \(\mathbf D_3\) be the inverse
limit matrix, and put \(A=1-\sigma\mathbf D_3\).  The compatible family of
finite inverses in (2.4) defines

\[
 \Sigma=(\sigma\mathbf D_3)^{-1}\sigma
 \in\operatorname{Mat}_{3\times6}(\Lambda).
\tag{2.7}
\]

If \(A\) is topologically nilpotent, this is the convergent Neumann formula

\[
 \boxed{\displaystyle
 \Sigma=\sum_{n\geq0}A^n\sigma.}
\tag{2.8}
\]

No independent choice of an inverse is made at the finite levels.

#### Proof

The finite inverses are compatible by Lemma 2.1, hence define the inverse
in the inverse-limit ring.  Under topological nilpotence the partial sums
of (2.8) converge, and multiplication by \(1-A=\sigma\mathbf D_3\)
telescopes. \(\square\)

This is the first genuinely infinite improvement over a stagewise
selector: once the matrices and the defect are base-change compatible, the
formula itself makes the corrections compatible.

## 3. The filtered lifting datum

We now isolate exactly what is needed to turn (2.6) into one profinite
word.  Let \(\mathcal U\) be a profinite correction group with a descending
filtration by open normal subgroups

\[
 \mathcal U=\mathcal U^1\supseteq\mathcal U^2\supseteq\cdots,
 \qquad
 \bigcap_{r\geq1}\mathcal U^r=1,
\tag{3.1}
\]

such that \(\mathcal U\cong\varprojlim_r\mathcal U/\mathcal U^r\).  The
correction group is required to lie in the kernel of the fixed marked roof
map, so multiplying by an element of \(\mathcal U\) does not change R07.
In addition, the correction values entering the two hexagons and all five
pentagon cofaces are required to stay in the induced \(S\)-formation
residual.  This is the continuation hypothesis in v33 Theorem 3.1; it
ensures that a correction does not reactivate a chief layer outside
(1.2).

At an abelian active step \(r\), suppose the following data have been
typed:

* a correction-coordinate module \(C_r\cong\Lambda_r^3\), obtained from
  the relevant quotient of \(\mathcal U^r/\mathcal U^{r+1}\);
* a joint two-hexagon/pentagon residual module
  \(R_r\cong\Lambda_r^6\);
* a syzygy module \(S_r\cong\Lambda_r^{10}\);
* maps \(\mathbf D_{3,r}:C_r\to R_r\) and
  \(\mathbf D_{4,r}:R_r\to S_r\);
* for every partial word \(F^{(r)}\) satisfying all relations below this
  layer, a defect \(\beta_r(F^{(r)})\in R_r\).

The datum is called **A.18-Hensel typed** when the following conditions
hold.

**(HT1) Literal linearization.**  If \(w\in\mathcal U^r\) has class
\(\bar w\in C_r\), then, with the fixed multiplication convention,

\[
 \operatorname{Def}_r(F^{(r)}w)
 =\beta_r(F^{(r)})+\mathbf D_{3,r}\bar w.
\tag{3.2}
\]

This is an identity for the actual two hexagons and ordered five-coface
pentagon, not for the left-Fox presentation complex.

**(HT2) Closedness.**

\[
 \mathbf D_{4,r}\mathbf D_{3,r}=0,
 \qquad
 \mathbf D_{4,r}\beta_r(F^{(r)})=0.
\tag{3.3}
\]

**(HT3) Uniform universal splitting.**  With
\(P_r=O_3(E_r)\), \(\Lambda_r=\mathbf F_3[E_r]\), and
\(\mathfrak a_r=I(P_r)\Lambda_r\), both matrices are congruent modulo
\(\mathfrak a_r\subseteq\operatorname{Jac}(\Lambda_r)\) to the fixed
untwisted integer A.18 complex.  Equivalently, one may assume directly the
minimal invertibility conditions

\[
 \sigma\mathbf D_{3,r}\in GL_3(\Lambda_r),
 \qquad
 B_r=(p_{Q_r}\tau_0\mathbf D_{4,r})|_{Q_r}
 \in\operatorname{Aut}_{\Lambda_r}(Q_r),
\tag{3.4}
\]

where

\[
 \Sigma_r=(\sigma\mathbf D_{3,r})^{-1}\sigma,quad
 p_{Q_r}=1-\mathbf D_{3,r}\Sigma_r,quad
 Q_r=\ker\Sigma_r.
\tag{3.5}
\]

**(HT4) Admissible realization.**  The class

\[
 \gamma_r=-\Sigma_r\beta_r(F^{(r)})
\tag{3.6}
\]

has a word representative \(w_r\in\mathcal U^r\) for which all side gates
(marking, charmingness, descent, automorphism/onto, and settlement) are
preserved and all seven relation evaluations remain residual-supported.
For a literally explicit word, a normal-form section
\(s_r:C_r\to\mathcal U^r\) is fixed and one takes
\(w_r=s_r(\gamma_r)\).

**(HT5) Base-change compatibility.**  Whenever the same layer is viewed in
a finer window, its rings, matrices, defects, admissible domains, and
normal-form sections reduce to the coarser ones as in Section 2.

Conditions HT1--HT4 are precisely actual typing, FC-14, FC-13-prime (or
P3-prime), and FC-15, with the word-representative clause made explicit.
HT5 is the missing quantifier which turns a collection of finite solvers
into one solver on an inverse system.

## 4. Infinite abelian refinement theorem

### Theorem 4.1 (PRO-REL-DIH-ABEL)

Let a nested cofinal original-B4 ladder be refined by abelian chief steps,
and let \(F^{(0)}=F_e^{\mathcal C}\).  Suppose that every active step of
this refined ladder is A.18-Hensel typed.  Define recursively

\[
\begin{aligned}
 \beta_r&=\beta_r(F^{(r)}),\\
 \gamma_r&=-(\sigma\mathbf D_{3,r})^{-1}\sigma\beta_r,\\
 w_r&=s_r(\gamma_r),\\
 F^{(r+1)}&=F^{(r)}w_r.
\end{aligned}
\tag{4.1}
\]

Then:

1. \(F^{(r+1)}\) satisfies both hexagons and the ordered pentagon through
   step \(r\), and has the same marked R07 value as \(F^{(0)}\);
2. the partial words are compatible under reduction;
3. the product

\[
 \boxed{\displaystyle
 F^{(\infty)}
 =F_e^{\mathcal C}\,w_1w_2w_3\cdots}
\tag{4.2}
\]

   converges in the profinite correction topology; and
4. \(F^{(\infty)}\) satisfies the defining relations and side gates in
   every window of the cofinal ladder.

In particular, there is no additional problem of choosing a compatible
sequence \((c_n)\) after HT1--HT5 have been proved: (4.1) is that sequence.

#### Proof

The repaired universal-correction theorem gives

\[
 \ker\mathbf D_{4,r}=\operatorname{im}\mathbf D_{3,r},
 \qquad
 \mathbf D_{3,r}\Sigma_r z=z
 \quad(z\in\ker\mathbf D_{4,r}).
\tag{4.3}
\]

Indeed, (3.4)--(3.5) split
\(R_r=\operatorname{im}\mathbf D_{3,r}\oplus Q_r\), and
\(B_r^{-1}p_{Q_r}\tau_0\) is a left inverse of
\(\mathbf D_{4,r}|_{Q_r}\).  Equations (3.3) then force the kernel of
\(\mathbf D_{4,r}\) to be exactly the image of \(\mathbf D_{3,r}\).

Apply (4.3) to \(\beta_r\).  Equations (3.2) and (4.1) give

\[
 \operatorname{Def}_r(F^{(r+1)})
 =\beta_r-\mathbf D_{3,r}\Sigma_r\beta_r=0.
\tag{4.4}
\]

Since \(w_r\in\mathcal U^r\), it is trivial in all previously settled
quotients; hence no earlier relation is changed.  HT4 preserves the side
gates and the marked roof value.  This proves the first assertion by
induction.

The same containment \(w_r\in\mathcal U^r\) shows that the partial products
are Cauchy for (3.1), hence converge to (4.2).  At a fixed finite level all
sufficiently late \(w_r\) vanish, so the image of (4.2) is the already
settled finite partial word.  The relations and side gates are finite and
continuous, and therefore hold at every level.  HT5 and Lemma 2.1 show in
addition that viewing (4.1) through a finer window produces the same
coarse correction; no hidden re-choice occurs.  Cofinality then gives the
claim for the original inverse limit. \(\square\)

### Corollary 4.2 (one universal identity versus one successful stage)

A successful correction at one finite stage is not a hypothesis of
Theorem 4.1 and does not imply its conclusion.  What propagates is the
uniform package HT1--HT5.  Once that package is proved symbolically for
the literal A.18 complex, all abelian chief stages are solved by the same
formula (4.1).

Thus the desired implication has the form

\[
\boxed{
\text{fixed relative word}
+\text{uniform typed A.18 contraction}
\Longrightarrow
\text{one compatible lift through all abelian refinements},}
\tag{4.5}
\]

not

\[
\text{one finite success}\Longrightarrow\text{all refinements}.
\tag{4.6}
\]

## 5. Why pure dihedral antisymmetrization is not enough

Let \(P_0=\langle row1,row9,row656\rangle\) be the frozen order-243 roof
Sylow group and let

\[
T=\langle a,b\mid a^9=b^3=1,\ bab^{-1}=a^4\rangle.
\tag{5.1}
\]

The two explicit return-equivariant maps

\[
\begin{array}{c|ccc|c}
 &row1&row9&row656&row36\\ \hline
\phi_9&1&a&b^2&a^4\\
\phi_3&1&a^3&1&a^3
\end{array}
\tag{5.2}
\]

have now been replayed independently against the complete multiplication
and return tables.  Their existence is cross-checked, not Lean-verified.
Pulling back the two nine-point hearts gives a field-outer mixed module
\(V_{\rm mix}\) with a one-dimensional cyclic return-even relative line.

For either frozen index-three subgroup \(H_0\), a first normalized-bar
profile further gives, as a finite candidate,

    sol/luna_reply_162_field_outer_full_pair_profile_v1.md
    sol/luna_reply_162_field_outer_full_pair_return_addendum_v1.md

\[
V_{\rm mix}^{H_0}\cong J_1^6,
\qquad
H^1(H_0,V_{\rm mix})\cong J_1^5\oplus J_2^5.
\tag{5.3}
\]

The return splits of the four terms flanking the full relative kernel are

\[
\begin{array}{c|cc}
 &+&-\\ \hline
H^1(H_0,V)^Q&4&6\\
H^2(Q,V^{H_0})&3&3\\
H^1(Q,H^1(H_0,V))&5&5\\
H^3(Q,V^{H_0})&3&3
\end{array}
\tag{5.4}
\]

with \(Q=P_0/H_0\cong C_3\).  Exactness alone therefore implies the
candidate bounds

\[
\boxed{
2\leq\dim K^2(P_0,H_0;V_{\rm mix})^+\leq8,
\qquad
2\leq\dim K^2(P_0,H_0;V_{\rm mix})^-\leq8.}
\tag{5.5}
\]

Indeed, in either sign the relative term is an extension of a cokernel of
a map into a 3-dimensional term by a kernel of a map from a 5-dimensional
term to a 3-dimensional term.  The latter kernel has dimension at least
two, giving (5.5), independently of the two transgression ranks.

The same candidate calculation now determines the left signed ranks as
\((0,1)\), sharpening (5.5) to

\[
\boxed{
5\leq\dim K^2(P_0,H_0;V_{\rm mix})^+\leq8,
\qquad
4\leq\dim K^2(P_0,H_0;V_{\rm mix})^-\leq7.}
\tag{5.6}
\]

It also computes, for
\((R,D)=(\langle row36\rangle,\langle row36^3\rangle)\),

\[
\operatorname{im}\!\left(
K^2(P_0,H_0;V_{\rm mix})\longrightarrow
K^2(R,D;V_{\rm mix})\right)=0.
\tag{5.7}
\]

Thus the particular one-dimensional cyclic even line does not extend to
a full-pair class.  This is a positive effect of the full-roof constraint,
but it does not contract the full module: (5.6) leaves at least five
return-even full-pair classes which are invisible to that cyclic screen.

This rules out a universal argument saying that return symmetry or the
operator \(1-\theta\) contracts every abstract relative module.  It does
**not** contradict Theorem 4.1: (5.3)--(5.5) concern an abstract
full-Sylow relative cohomology module, whereas Theorem 4.1 requires the
literal five-coface A.18 complex, its actual closed defect, and
admissibility.  The mixed module has not been bound to an actual A.18
chief occurrence.  Equations (5.6)--(5.7) are one-implementation finite
candidates, not cross-checked or Lean-verified, and they make no claim
about the actual common-word defect.

Accordingly, the infinite generalization must be class-specific at exactly
one point: it must prove HT1--HT5 for the actual \(\chi_{07}\) residual.

## 6. Interleaving nonabelian chief steps

Theorem 4.1 is an abelian-chief theorem.  If a cofinal chief ladder also
contains a nonabelian layer \(N\cong S_0^t\), its correction equation is
the finite nonlinear ONE-STEP-REL map, not (3.2).  Let
\(\mathcal A_r(F^{(r)})\) denote the finite set of admissible,
residual-supported nonabelian corrections which kill both hexagons and the
pentagon and pass the side gate.

### Theorem 6.1 (PRO-REL-DIH-INTERLEAVE)

The recursion (4.1), interleaved at every nonabelian step with a choice
\(w_r\in\mathcal A_r(F^{(r)})\), constructs a compatible cofinal lift if

\[
 \mathcal A_r(F^{(r)})\neq\varnothing
\tag{6.1}
\]

at every encountered nonabelian step.  Conversely, emptiness of the full
typed set (6.1) at a level through which every current branch passes kills
those branches.  Theorem 4.1 supplies nonemptiness and a closed selector
at every abelian step, but does not prove (6.1).

#### Proof

At an abelian step use Theorem 4.1.  At a nonabelian step use the exact
ONE-STEP-REL equivalence.  In either case the correction belongs to the
new transition kernel, so the partial products form a compatible branch.
Completeness and cofinality finish exactly as in Theorem 4.1. \(\square\)

This is the precise remaining separation: a proof of HT1--HT5 would close
the entire abelian dovetail once and for all; a nonabelian accepted-set
theorem is still required before an Ihara witness can be declared.

## 7. R07 application ledger

The current R07 application of the infinite theorem is:

```
FIXED PROFINITE RELATIVE WORD (v18):                 PAPER_PROOF
DEFECT BRUNNIAN + S-FORMATION LOCALIZATION (v33):   PAPER_PROOF
NATURALITY OF THE UU SELECTOR (Lemma 2.1):           PAPER_PROOF
FILTERED INFINITE PRODUCT THEOREM (Theorem 4.1):     PAPER_PROOF
ACTUAL A18 LINEARIZATION / HT1:                      OPEN
UNIFORM D3,D4 RADICAL CONDITION / HT3:              OPEN
ACTUAL SYZYGY AND CLOSEDNESS / HT2:                  OPEN
ADMISSIBLE WORD SECTION / HT4:                       OPEN
ALL-LEVEL BASE-CHANGE TYPING / HT5:                  OPEN
NONABELIAN ACCEPTED-SET NONEMPTINESS / (6.1):        OPEN
COMPATIBLE COFINAL R07 LIFT:                         NOT YET CONSTRUCTED
IHARA WITNESS:                                       NOT DECLARED
```

The next proof target is therefore not another compactness lemma and not
another classification of the 972 roof rows.  It is the following single
uniform statement for the literal word \(F_{07}^{\mathcal C}\):

\[
\boxed{
\text{HT1--HT5 hold at every active abelian chief quotient of }
B_J\cap R_S(R_J).}
\tag{7.1}
\]

If (7.1) is proved, the infinitely many abelian choices are removed by the
closed recursion (4.1).  Only the actual nonabelian sets (6.1) remain
between R07 and a witness.

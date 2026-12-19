# R07 successor kernel, return-even rank, and authenticated block completion (v78)

Date: 2026-08-25

Status: paper proof, conditional only on the already isolated typed A.18
comparison and the ordinary side gates.  This note does not declare an
Ihara witness.

## 0. New delta and scope

The preceding notes already proved the return midpoint on the joint
hexagon/A.18 residual, classified the ordinary relative characteristic-three
kernel, and solved the forest and simple-cycle nonabelian lanes.  This note
does not repeat those arguments.  It addresses the remaining logical
question:

> What exact local statement lets one successful stage propagate to every
> later stage of a cofinal ladder?

There are three new points.

1. The successor implication is equivalent, on a typed fixed
   characteristic-three block, to vanishing of one canonical class in the
   return-even part of the relative obstruction kernel.
2. That entire return-even kernel is computed without a Jordan
   decomposition or a list of head signs, by one basis-free rank formula.
3. A large jump is legitimate only when its full typed endpoint problem is
   safe.  A concrete \(J_7\) dihedral module shows that cofinality or
   regrouping alone cannot make the implication true.

Thus the result below is a genuine propagation theorem, but it also states
exactly which uniform premise still has to be proved on the actual R07
ladder.

## 1. Successor fibres and the no-bypass lemma

Let

\[
  L_0\geq L_1\geq L_2\geq\cdots
\]

be a nested isolated diagram ladder.  Write \(\mathcal X_n\) for the full
pointed, charming, onto, relation-complete shadow fibre at \(L_n\), and

\[
  \rho_{m,n}:\mathcal X_m\longrightarrow\mathcal X_n
  \qquad(m\geq n)
\]

for reduction.  For \(a_n\in\mathcal X_n\), put

\[
  \mathcal F_{m/n}(a_n)
  =\{a_m\in\mathcal X_m:\rho_{m,n}(a_m)=a_n\}.
\tag{1.1}
\]

### Lemma 1.1 (NO-BYPASS)

If \(n<j<m\) and \(\mathcal F_{j/n}(a_n)=\varnothing\), then
\(\mathcal F_{m/n}(a_n)=\varnothing\).

#### Proof

An element \(a_m\in\mathcal F_{m/n}(a_n)\) would project to
\(\rho_{m,j}(a_m)\in\mathcal F_{j/n}(a_n)\), a contradiction. \(\square\)

Consequently a larger jump may package several corrections into one solve,
but it cannot pass through a genuinely empty intermediate fibre.  Any
valid endpoint construction automatically supplies all intermediate
solutions by projection.

For an abelian successor block, use the normalized obstruction class of
v72.  The following predicate records the precise typing needed below.

### Predicate 1.2 (REL-A18-TYPED)

For a return-closed successor block \(L_n/L_m\), the full common-word
deformation problem, including both hexagons, the ordered five-coface A.18
pentagon, coface compatibility, and relation syzygies, is represented by a
finite based complex.  Its normalized obstruction class
\(\omega_{m/n}(a_n)\) satisfies:

1. the known arithmetic restriction is zero;
2. the remaining ordinary relative obstruction is identified
   equivariantly with
   \[
     K(V)=
     \ker\!\left(H^2(C_9,V)\longrightarrow H^2(C_3,V)\right);
   \tag{1.2}
   \]
3. \(\omega_{m/n}(a_n)=0\) if and only if the full relation fibre is
   nonempty; and
4. a chosen coboundary preimage materializes as one literal common-word
   correction whose projections obey all intermediate relation maps.

The side predicates (onto, exact reduction, charming, and representative
independence) are not hidden in (1.2); they are replayed separately.

### Proposition 1.3 (SUCCESSOR-KERNEL)

Assume REL-A18-TYPED.  A successful prefix \(a_n\) extends across the
relation part of the block if and only if

\[
  \omega_{m/n}(a_n)=0\quad\hbox{in }K(V).
\tag{1.3}
\]

If the block endpoint passes the side predicates, it gives a full
successor and, by projection, a compatible point at every intermediate
level.

#### Proof

The equivalence is clauses 2--4 of REL-A18-TYPED.  The statement about
intermediate levels follows from functoriality of the literal relation
maps and Lemma 1.1. \(\square\)

This proposition is the exact form of the required implication
\({\rm SAFE}_n\Rightarrow{\rm SAFE}_{n+1}\).  It is not inferred from the
existence of \(a_n\); it is proved by killing the new class (1.3).

## 2. The return-even kernel without Jordan serialization

Put \(k=\mathbf F_3\), \(C_9=\langle g\rangle\), \(J=g-1\), and let \(V\)
be a finite \(kC_9\)-module.  Thus \(J^9=0\).  The calculation in v70 gives

\[
  K(V)=\frac{N}{B},\qquad
  N=\ker J\cap J^6V,\qquad B=J^8V.
\tag{2.1}
\]

Let \(S\) be the return involution on the typed coefficient module:

\[
  S^2=1,\qquad SgS^{-1}=g^{-1}.
\tag{2.2}
\]

In characteristic three,

\[
  SJS^{-1}=g^{-1}-1
  =-J+J^2-\cdots+J^8
  =Jq(J),
\tag{2.3}
\]

where \(q(0)=-1\), so \(q(J)\) is invertible.

### Lemma 2.1 (RETURN-STABILITY)

Both \(N\) and \(B\) are \(S\)-stable.  Hence \(S\) acts on \(K(V)\).

#### Proof

Equation (2.3) shows that \(S\) preserves \(\ker J\) and every image
\(J^iV\): conjugation sends \(J^i\) to \(J^iq(J)^i\), which has the same
kernel and image data because \(q(J)\) is invertible and commutes with
\(J\).  Apply this for \(i=6,8\). \(\square\)

The midpoint theorem of v77 kills the return-odd component of the joint
residual.  The only possible survivor therefore lies in

\[
  K^+(V,S)=K(V)^S
  =
  \frac{\{v\in N:(S-I)v\in B\}}{B}.
\tag{2.4}
\]

This expression handles stable blocks, exchanged blocks, and mixtures of
isomorphic blocks at once.

Choose full-column-rank basis matrices \(Q_N\) and \(Q_B\) for \(N\) and
\(B\), respectively, and define

\[
  M_+(V,S)
  =
  \left[\,(S-I)Q_N\ \middle|\ -Q_B\,\right].
\tag{2.5}
\]

### Theorem 2.2 (RETURN-EVEN-KERNEL-RANK)

The dimension of the complete return-even successor obstruction space is

\[
 \boxed{
  \dim K^+(V,S)
  =
  \operatorname{nullity}M_+(V,S)-\dim B.}
\tag{2.6}
\]

In particular,

\[
  \operatorname{nullity}M_+(V,S)=\dim B
\tag{2.7}
\]

is a basis-free finite certificate that every return-invariant relative
class vanishes.

#### Proof

Let

\[
  E=\{v\in N:(S-I)v\in B\}.
\]

Writing \(v=Q_Na\), membership in \(E\) is equivalent to the existence of
\(b\) such that

\[
  (S-I)Q_Na-Q_Bb=0.
\tag{2.8}
\]

Because \(Q_B\) has independent columns, \(b\) is unique for each
admissible \(a\).  Thus projection onto the \(a\)-coordinates identifies
\(\ker M_+\) with \(E\), and
\(\dim E=\operatorname{nullity}M_+\).  Since \(B\subseteq E\), quotienting
by \(B\) proves (2.6). \(\square\)

For comparison with v77, on an \(S\)-stable Jordan block \(J_\ell\) whose
head has sign \(\varepsilon\), the relative line has sign
\(\varepsilon(-1)^{\ell-1}\).  Formula (2.6) therefore counts precisely
the trivial-head \(J_7\) lines and sign-head \(J_8\) lines, together with
the invariant combinations of any permuted copies.  It strictly improves
the required input format: a Jordan basis and a block-by-block head-sign
list are unnecessary.  The actual matrices \(J,S\) on the typed quotient
are still necessary.

## 3. Exact finite successor selector

Let \(\beta\in V\) represent the normalized post-midpoint residual.
Before applying the selector, replay the two membership checks

\[
  J\beta=0,\qquad \beta\in J^6V.
\tag{3.1}
\]

They certify that \(\beta\in N\).  Return equivariance gives
\((S-I)\beta\in B\), so \([\beta]\in K^+(V,S)\).

### Theorem 3.1 (EVEN-CLASS-SELECTOR)

Under REL-A18-TYPED, the relation successor is decided by the single
linear system

\[
  J^8u=\beta.
\tag{3.2}
\]

More precisely:

1. if (3.2) has a solution, the fixed first RREF solution, transported
   through the typed materialization map, is a common-word correction;
2. if (3.2) is inconsistent, a row \(\lambda\) with
   \[
     \lambda J^8=0,\qquad \lambda\beta\ne0
   \tag{3.3}
   \]
   certifies a nonzero normalized relative obstruction and an empty
   relation fibre for that prefix; and
3. if (2.7) holds, case 1 occurs for every possible post-midpoint
   residual, so the block is universally correction-only on the relation
   lane.

#### Proof

By (2.1), \([\beta]=0\) exactly when \(\beta\in B=J^8V\), which is exactly
solvability of (3.2).  The finite-dimensional image/left-nullspace
alternative proves the negative clause.  If (2.7) holds, Theorem 2.2 says
\(K^+=0\), and every return-invariant class is zero.  Proposition 1.3
then supplies the literal correction. \(\square\)

If (2.7) fails, this is not yet a failure of the actual R07 prefix.  It
means only that a return-even obstruction is possible.  The actual
\(\beta\) is still decided exactly by (3.2).  This distinction removes the
former ambiguity between a possible \(J_7/J_8\) head and an actual
first-death class.

The full successor additionally requires the side-gate replay.  On a
split abelian edge, the affine detector is evaluated on the solution
fibre of (3.2), using the kernel-basis test of v77.  On a nonsplit edge,
the onto clause is automatic by v27.  No relation-only solution is
silently promoted to a full GT shadow.

## 4. Authenticated large blocks

Call a return-closed consecutive block from \(L_n\) to \(L_m\)
universally rank-safe when:

1. REL-A18-TYPED holds for the whole endpoint problem;
2. its fixed characteristic-three module satisfies (2.7);
3. every other abelian constituent is in one of the already proved direct,
   moving, pronilpotent, or induced correction lanes;
4. every nonabelian constituent has a nonempty exact accepted set; and
5. all split side detectors are nonzero on at least one common relation
   solution.

### Theorem 4.1 (AUTHENTICATED-BLOCK-JUMP)

Every successful prefix at \(L_n\) extends across a universally rank-safe
block to \(L_m\).  The selected endpoint projects to compatible successful
points at every isolated level occurring inside the block.

#### Proof

Theorem 2.2 and Theorem 3.1 solve every fixed characteristic-three
relation obstruction.  The cited selectors solve the other abelian
constituents.  The nonabelian and split hypotheses give a common accepted
point rather than separate relation and onto choices.  Compose the finite
corrections in the printed block order.  REL-A18-TYPED materializes the
result as one endpoint word.  Its projections solve all intermediate
relations and side predicates; otherwise Lemma 1.1 would rule out the
endpoint. \(\square\)

There are two important sufficient mechanisms:

- a full \(J_9\) block has \(N=B\), hence \(K=K^+=0\);
- a genuinely typed induced A.18 block has zero relative class by the
  Shapiro selector of v70.

Neither mechanism may be inferred merely from an injection of a \(J_7\)
or \(J_8\) coefficient space into a larger untyped module.  The endpoint
complex, all five cofaces, and the common-word materialization must be
part of the authenticated block.

## 5. Why cofinal regrouping alone is insufficient

The obstruction to an unconditional big-jump theorem already exists in
the smallest abstract dihedral module.

### Proposition 5.1 (THE \(J_7\) COUNTERMODEL)

Let

\[
  V=k[J]/(J^7),\qquad g=1+J,
\]

and let \(S\) be the algebra involution induced by

\[
  S(J)=(1+J)^{-1}-1=-J+J^2-\cdots+J^6.
\tag{5.1}
\]

Then \(S^2=1\), \(SgS^{-1}=g^{-1}\), and

\[
  \beta=J^6
\]

defines a nonzero return-even class in

\[
  \ker\!\left(H^2(C_9,V)\to H^2(C_3,V)\right).
\tag{5.2}
\]

#### Proof

The substitution (5.1) is inversion on \(g=1+J\), so it is an involution
with the required dihedral relation.  Here

\[
  \beta\in\ker J\cap J^6V,\qquad J^8V=0.
\]

Thus its relative class is nonzero.  Moreover the head vector \(1\) has
return sign \(+1\), and

\[
  S(J^6)=(-1)^6J^6=J^6,
\]

because all higher-degree terms vanish modulo \(J^7\).  Hence the class is
return-even. \(\square\)

Likewise, on \(k[J]/(J^8)\), multiplying the inversion operator by
\(-1\) gives a sign-head return and makes \(J^7\) a nonzero return-even
relative class.  These are abstract obstruction models, not claims that
either model occurs on the actual R07 ladder.

They prove the following sharp limitation:

\[
 \boxed{\text{cofinality + return closure + one successful stage}
 \ \not\Longrightarrow\ \text{all later stages}.}
\tag{5.3}
\]

One must additionally prove (2.7), solve (3.2) for the actual residual, or
authenticate an induced/full-block comparison.  Choosing a farther
endpoint cannot erase a genuinely empty intermediate fibre by Lemma 1.1.

This also explains why a bare Frattini or Gaschütz generating-set lift is
not a substitute.  It does not by itself identify the joint A.18
deformation complex, prove that every actual \(J_7/J_8\) section completes
to \(J_9\), preserve the five cofaces, or discharge the split onto gate.

## 6. One successful stage to all cofinal stages

Call a nested return-closed cofinal ladder successor-safe if every
consecutive block is universally rank-safe in the sense of Section 4.
More generally, it is prefix-safe along a recursively constructed branch
if, whenever the universal rank condition fails, the actual residual
passes (3.2), and every nonabelian and side accepted set used by the branch
is nonempty.

### Theorem 6.1 (ONE-SEED COFINAL PROPAGATION)

Let \(a_0\in\mathcal X_0\) be one successful pointed seed.

1. If the ladder is successor-safe, a fixed ordering of RREF preimages,
   nonabelian accepted roots, and literal word sections recursively
   constructs
   \[
     a_{n+1}\in\mathcal X_{n+1},\qquad
     \rho_{n+1,n}(a_{n+1})=a_n
   \tag{6.1}
   \]
   for every \(n\).
2. The same conclusion holds on a prefix-safe branch.
3. The compatible sequence defines a point in the inverse limit.  If the
   seed is the exact R07 point and its roof is the named nonarithmetic row
   36, that inverse-limit point is the desired Ihara
   non-surjectivity witness.

#### Proof

Apply Theorem 4.1 at stage \(n\).  Its deterministic selector gives
\(a_{n+1}\) and compatibility (6.1).  Induction gives all finite stages.
The nested compatible-product theorem of v64 (equivalently the
stagewise compactness theorem of v73) supplies the inverse-limit point.
The final arithmetic conclusion is v76, conditional on having the
compatible R07 lift just constructed. \(\square\)

Theorem 6.1 is the required mathematical bridge from one successful stage
to all stages.  Its new, finite local premise is (2.7), or the
class-specific solve (3.2), not an unbounded search over all future
corrections.

It does not yet prove that the actual R07 ladder is successor-safe.  The
remaining abelian structural theorem is now exactly:

\[
 \boxed{
 \begin{minipage}{0.84\linewidth}
 Construct a cofinal return-closed typed A.18 ladder on which every active
 fixed characteristic-three block either has
 \(\operatorname{nullity}M_+=\dim J^8V\), has its actual residual in
 \(J^8V\), or is authenticated as an induced block.
 \end{minipage}}
\tag{6.2}
\]

For nonabelian \(PSL(2,8)\) blocks, the separate remaining premise is that
the actual peeled accepted set is nonempty.  V52 and v77 decide forests
and simple cycles once the labelled occurrence roster exists; they do not
assert that all actual cores have those forms.

## 7. Minimal finite receipt and updated boundary

For an active fixed characteristic-three block, the former request for a
Jordan decomposition and all \(J_7/J_8\) head signs can be replaced by the
smaller record

\[
 \boxed{
  (J,\ S,\ \beta,\ Q_N,\ Q_B,\ \text{typed A.18 materialization map}).}
\tag{7.1}
\]

The independent checks are:

1. \(J^9=0\), \(S^2=I\), and (2.3);
2. \(Q_N,Q_B\) have the asserted images;
3. the rank identity (2.6);
4. the actual membership solve (3.2);
5. literal replay of the transported correction and the side detector.

This yields one of three exact outcomes:

\[
\begin{array}{c|c}
\dim K^+=0
  & \text{universal relation successor on this block},\\
\dim K^+>0,\ \beta\in J^8V
  & \text{this actual prefix has a relation successor},\\
\beta\notin J^8V
  & \text{finite first-death certificate for this prefix}.
\end{array}
\tag{7.2}
\]

The current ledger is therefore:

    SUCCESSOR-KERNEL EQUIVALENCE:              COMPLETE_PAPER
    RETURN-EVEN BASIS-FREE RANK FORMULA:        COMPLETE_PAPER
    CLASS-SPECIFIC J8 SELECTOR/FALSIFIER:        COMPLETE_PAPER
    AUTHENTICATED BIG-BLOCK PROPAGATION:         COMPLETE_PAPER
    UNCONDITIONAL COFINAL BIG-JUMP:              FALSE IN ABSTRACT (J7)
    ACTUAL ALL-BLOCK R07 RANK/RESIDUAL RECEIPTS: OPEN
    ACTUAL PSL OCCURRENCE/ACCEPTED-SET RECEIPTS: OPEN
    ONE-SEED-TO-ALL THEOREM:                    COMPLETE UNDER THOSE LOCAL RECEIPTS
    ORIGINAL COFINAL EXPLICIT R07 LIFT:          NOT YET CONSTRUCTED
    IHARA COUNTEREXAMPLE WITNESS:                NOT DECLARED

## 8. Dependencies

1. sol/proof_r07_uniform_nested_correction_product_v64.md:
   compatible finite corrections assemble.
2. sol/proof_r07_roof_marked_uniform_selector_v65.md:
   the roof-marked SAFE selector target.
3. sol/proof_r07_induced_block_dovetail_selector_v70.md:
   the \(C_9/C_3\) kernel, \(J_7/J_8\) support, and induced-block selector.
4. sol/proof_r07_normalized_brunnian_obstruction_selector_v72.md:
   canonical normalized obstruction and typed quotient detection.
5. sol/proof_r07_return_midpoint_psl_cycle_onto_v77.md:
   return midpoint, Jordan return parity, cycle solve, and side detector.
6. sol/proof_r07_arithmetic_named_rows_v76.md:
   the accepted-package-relative nonarithmetic status of row 36.

No GAP, GHA, finite census, git operation, or Lean run was used in this
paper argument.

CAMPAIGN_STATUS: SUCCESSOR RETURN-EVEN KERNEL RANK PAPER_PROOF

CAMPAIGN_STATUS: ONE-SEED COFINAL PROPAGATION CONDITIONAL PAPER_PROOF

CAMPAIGN_STATUS: UNCONDITIONAL BIG-JUMP REFUTED BY ABSTRACT J7 MODEL

CAMPAIGN_STATUS: ACTUAL R07 ALL-BLOCK TYPED RECEIPTS OPEN

CAMPAIGN_STATUS: IHARA WITNESS NOT YET DECLARED

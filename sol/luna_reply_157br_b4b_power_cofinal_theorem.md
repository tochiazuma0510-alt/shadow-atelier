# Luna reply 157br — B4-B power/cofinal theorem audit

## Scope and source check

I read the complete kickoff and the relevant 157 power, 325, chief-factor,
deletion, and cofinality reports.  I also read the complete paper

`C:\Users\81905\Desktop\文献リスト\2607.05283v1.pdf`

(Bharathram–Birman–Brendle, *The Burau representation is faithful for
n = 4*, 7 July 2026).  The decisive pages were checked as page images,
including pp. 1, 3–5, 8, 14, 16–23, and 26.  No local GAP, Git, GHA, or
implementation was used.  Only this reply is written.

The paper is a classical/topological Burau-faithfulness paper.  It is not a
paper about GT-shadows, finite Main-Line groups, profinite completions, or
cofinal finite quotients.  This distinction is decisive below.

## 1. Exact ledger of what the new paper proves

### The Burau statement and the one-way inclusion

The Main Theorem on PDF p. 1 says that the unreduced Burau representation
\(\rho _4:B_4\to GL_4(\mathbb Z[t,t^{-1}])\) is faithful.  The paper also
notes on p. 2 that useful descriptions of the kernel and image remain open;
faithfulness is not a congruence-subgroup or cofinality theorem.

Observation 2.1 on PDF p. 3 is the only direct (B_n\to B_{n+1}) kernel
compatibility statement:

> for the standard disk inclusion (f:B_n\hookrightarrow B_{n+1}),
> Φ\(\in\ker\rho_n\) implies (f(\Phi)\in\ker\rho_{n+1}).

This is one-way preservation of a classical Burau kernel.  It gives neither
a section of a finite quotient map nor a lift of a finite shadow, and it does
not say that an arbitrary (B_{n+1}) element descends to (B_n).

### Forgetting a point and the B4-to-B5 construction

The Birman exact sequence on PDF p. 8 is the mapping-class-group sequence

\[
1\longrightarrow \pi_1(D_{n-1},p)
 \longrightarrow \operatorname{Mod}(D_n,p)
 \longrightarrow \operatorname{Mod}(D_{n-1})
 \longrightarrow 1.
\]

Thus there is a topological forgetful map with a point-pushing kernel.  It is
not the 2008 GT natural map on typed pairs, and the paper does not identify
it with a map on (\operatorname{ML}(K)\), with a PB3/PB4 coface system, or
with a profinite reduction.

Section 6.3 fixes an injection (f:B_4\hookrightarrow B_5) by adding a
marked point (PDF p. 16).  Proposition 6.4 (PDF pp. 17–20) says, under the
extra hypothesis that

\[
\Phi=\Phi'\,\Gamma _1
\]

is a proper product, that there is a push-map \(\Gamma\in K_5\) such that

\[
 f(\Phi)\Gamma
\]

is a proper product and both (f(\Phi)\Gamma) and \(\Gamma) satisfy the
paper's disk-sequence parity condition.  The choice can also arrange the
displayed intersection-number inequality (equation (2) in the proof,
PDF p. 19).

This is a correction by multiplication in a mapping-class group.  In
particular, \(\Gamma\) depends on \(\Phi\); it is not a power of \(\Phi\),
not a homomorphic lift, and not a finite-quotient representative correction.

The remark at the end of the proof (PDF p. 20) is especially important.  The
construction can be iterated to find \(\Gamma_1,\ldots,\Gamma_k\) so that
the corrected (B_{n+k})-braid has parity, but the authors explicitly say
that they cannot guarantee that the product
\(\Gamma_1\cdots\Gamma_k\) itself has parity.  The one-correction argument
is crucial in the (n=4) proof and does not give a uniform iterated lift.

Corollary 6.5 (PDF p. 21) converts the correction into a non-equality of
Moody polynomials, and Theorem 6.6 (same page) proves Burau faithfulness on
\(\mathrm{Brun}_4\).  These are detection results for classical braids.
They contain no GT-shadow lift, chief-factor norm, or inverse-limit assertion.

### What is absent

The paper proves no theorem about:

* braid powers as a lift operation or a power-compatible finite quotient;
* a retraction/deletion commuting with the five GT cofaces;
* the A.13–A.18 typed shadow equations, charmingness, or Main-Line groups;
* profinite completions, (\widehat{GT}), or an inverse limit of finite
  shadow groups; or
* cofinality of Burau specializations/congruence kernels among all finite
  index (B_4)-normal subgroups.

The inclusion in Observation 2.1 is therefore much weaker than the
compatibility needed in the D972 argument.  Faithfulness would at most give
trivial intersection of the relevant classical kernels; it does not give,
for each typed (K\leq M), a Burau kernel contained in (K), nor a typed
lift above a prescribed roof element.

## 2. Test of the proposed D972 chain

Write (X=\operatorname{ML}(M)), let

\[
 r_K:\operatorname{ML}(K)\longrightarrow \operatorname{ML}(M)=X,
 \qquad I_K=\operatorname{im}(r_K),
\]

for the exact isolated-object reduction.  I take the current campaign
premises \(|X|=972\), \(|A|=324\), and (A\leq X) as stipulated for this
audit.  The following is the valid group-theoretic part of the proposed
route.

The exact finite receipt says

\[
 \left|\left\langle x^2:x\in X\right\rangle\right|=243.
\]

The independent checker reached all (972^2) actual pairs; the remaining
problem is only the known wrong serialized pair-count scalar.  If, at some
typed isolated (K), actual ML(K) witnesses establish

\[
 X^2\subseteq I_K,
\]

then (I_K) is a subgroup and (A\leq I_K\leq X).  Since (X^2) has
order 243 whereas (A) has order 324, (X^2\not\subseteq A) by Lagrange.
Thus (I_K\neq A), and the prime-index relation

\[
 [X:A]=3=[X:I_K][I_K:A]
\]

forces (I_K=X).  The same conclusion follows if a fully typed replay
produces any lossless set of at least 325 distinct roof values in (I_K).
No arithmetic row labels are needed for this subgroup step.

The missing implication is the first arrow in the proposed chain.  The
square receipt is an abstract roof-group statement.  It does not provide an
element of \(\operatorname{ML}(K)\) above each square, and a raw square or
power in (X) cannot be promoted to such an element by naming a braid word.
The 972-squared associativity replay validates the finite roof law; it does
not validate a typed finite fibre.

The new paper does not fill this gap.  Its (f:B_4\hookrightarrow B_5) and
Proposition 6.4 supply a dependent push-map correction in (B_5), with a
parity condition on disk sequences.  They do not supply an element of
\(\operatorname{ML}(K)\), a map

\[
\operatorname{ML}(K)\longrightarrow\operatorname{ML}(M),
\]

or a commuting square between this map and the classical inclusion.  The
correction can change with the source and has no asserted compatibility
under refinement.  Hence it supplies neither “typed lifts containing
\(X^2\)” nor the weaker certified 325 set.

The later arrows are conditional, not supplied by the paper.  If every
isolated refinement (K\leq M) had the 325 (or square) gate, the primary GT
results already audited in 157am/157ao would give (I_K=X).  For a nested
cofinal family (K_0\geq K_1\geq\cdots), the finite fibres

\[
F_j(x)=\{h\in\operatorname{ML}(K_j):r_{K_j}(h)=x\}
\]

would then be nonempty and finite, with the actual functorial reduction maps.
König compactness would produce a compatible branch, and the 2008 Theorem
3.8 together with Corollary 3.13 would turn it into a genuine profinite
shadow.  This is a correct conditional deduction; the new Burau paper
proves none of its premises.

## 3. Powers and the strongest uniform lemma available

The strongest useful statement one could try to prove is the following
typed uniform lift theorem.

> **UTL.** For every isolated finite-index (B_4)-normal refinement
> (K\leq M), and every (q\in X^2), the exact 2008 Main-Line map has a
> finite nonempty fibre
> \(F_K(q)\subseteq\operatorname{ML}(K)\) over (q\).  For every further
> isolated (K'\leq K), the actual reduction maps send (F_{K'}(q)) into
> (F_K(q)), preserving the marking, source/target, onto, charming/heart,
> representative-independence, and all A.13–A.18 data.

This one statement is enough: it gives (X^2\subseteq I_K) at every stage,
then the prime-index argument gives (I_K=X), and the finite-fibre tree
gives the cofinal profinite lift of a roof element outside (A).  A fully
replayed 325 set is an alternative finite certificate for the per-level
surjectivity, but it does not remove the need for the actual prefix maps.

Could UTL be proved by a uniform power?  The existing power calculations
show why this is not a formal consequence of the word “power”.  At an
elementary-abelian chief factor (V), the exact linearized operation is an
action norm

\[
 N_n(T)=1+T+\cdots+T^{n-1},
\]

on the complete typed obstruction class, not on three independent residual
coordinates.  A proof would first have to establish the crossed-cocycle and
coface-equivariance identities for both hexagons and the literal
five-coface pentagon, including the gauge and syzygy quotient.  Appendix
A.18 and the new Burau paper do not establish those identities.

The requested prime-to-3 condition is not a general annihilation theorem.
For a characteristic-3 chief factor with trivial action,
\(N_n=n\,\mathrm{id}\), which is nonzero whenever (3\nmid n).  Thus a
prime-to-3 exponent cannot kill an arbitrary characteristic-3 obstruction.
For characteristics different from 3, an exponent may need factors from the
chief characteristic and the action order, while a roof power must also
preserve the required outside-(A) class.  These are separate conditions;
the Burau inclusion supplies none of them.

For a nonabelian chief factor (S^t), there is no additive norm at all.  The
correction is the ordered nonlinear product of transported factors, followed
by a fresh replay of all relations, cofaces, charmingness, and marking.  No
statement in 2607.05283 controls such a factor.  The fact that the current
\(C_2^6\) profile has a finite list of elementary norms is an E-level action
calculation, not a B4 typed chief theorem and not a proof that all later
chief factors are elementary.

Finally, once an actual element of \(\operatorname{ML}(K)\) exists,
functoriality would give (r_{K,M}(h^n)=r_{K,M}(h)^n).  This is only a
compatibility statement about an existing typed element.  It cannot create a
K-level preimage of a roof power.  Proposition 6.4 is weaker still: its
source-dependent \(\Gamma\) has no identified reduction, no common exponent,
and no prefix-preserving choice.  The authors' explicit warning about
iterated corrections on PDF p. 20 rules out treating it as UTL.

## 4. The deletion-core warning

The old four-deletion construction does not identify the 972 (M)-roof with
the exact induced PB3 roof.  For (C_M=\bigcap_i d_i^{-1}(M)), the 2008
induced subgroup is

\[
 (C_M)_{PB_3}
 =\bigcap_{\phi\in\{\text{five A.18 cofaces}\}}
   \bigcap_{i=1}^4(d_i\circ\phi)^{-1}(M)=M^{[4]}.
\]

The central element (c\in M) is a strictness witness, so
\(M^{[4]}<M\).  This is the exact twenty-condition induced object, not a
notation choice.  The Birman forgetful map in the new paper is a topological
point-forgetting sequence and does not remove this strictness or turn the
canonical (M) keys into the induced (C_M) roof.  Any UTL proof must use
the exact typed induced roof (or separately prove a new reduction theorem);
the 972 count cannot be transferred across this mismatch.

## 5. Proof-grade ruling

Granting the campaign premises \(|X|=972\), \(|A|=324\), (A\leq X), the
abstract square calculation and the prime-index argument are sound.  The new
paper is useful for classical Burau faithfulness and for a source-dependent
topological correction, but it does not prove the typed lift/cofinality
statement UTL.  Therefore it cannot close B4-B, and no finite all-pass or
power-spectrum receipt may be promoted to B4-B without UTL (or a direct
finite ML replay proving the same exact fibres).

B4_B_POWER_COFINAL_THEOREM_BLOCKED: UTL — for every isolated B4 refinement K≤M, the exact ML(K)→ML(M) map must have nonempty finite prefix-compatible typed fibres over every q∈X², with all A.13–A.18/charming/heart/onto/marking conditions (and any proposed power/correction valid through every chief factor); the new B5 paper proves no such theorem.

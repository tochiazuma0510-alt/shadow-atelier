# Luna task 157bh — Cohen–Wu (C_2) obstruction versus an actual B4 square lift

You are Luna, acting as an adversarial mathematics auditor.  Do not run local
GAP, git, push, or GHA.  Write only
`sol/luna_reply_157bh_cw_square_lift_audit.md`.

## Objective

Decide whether the following proposed terminal bridge is a theorem or a
category error:

> for every B3-gentle/profinite-gentle element, its square admits an actual
> compatible B4/\widehat{GT} lift, because the four-deletion pentagon defect
> represents a class in \(\pi_4(S^2)\cong C_2\).

If true, prove it with all type/correction/cofinality hypotheses.  If false or
not implied by the cited literature, identify the first exact failed arrow.
Do not promote "a boundary class" to "the braid is the identity".

## Required sources and current inputs

- Primary GT-shadow paper:
  `papers/2008.00066-what-are-gt-shadows.pdf`, especially (2.18)--(2.20),
  Proposition 2.22, Propositions 3.3--3.11, Theorem 3.8, Corollary 3.13,
  and Appendix A.
- Cohen--Wu, *On braid groups and homotopy groups*, Theorem 6.8, with
  \(k=3\):
  \[
  (\Theta_3(F_3)\cap\operatorname{Brun}_4)/
  (\Theta_3(F_3)\cap d_0(\operatorname{QBrun}_5))
  \cong \pi_4(S^2)\cong C_2.
  \]
  Inspect the primary PDF/page image, not a secondary summary.
- `sol/luna_reply_157bb_delete_naturality_exact.md`
- `sol/luna_reply_157bf_power_square_subgroup_v3.md`
- `sol/luna_reply_157am_primary_close_325_gates.md`
- `sol/luna_task_157be_brunnian_c2_bridge.md` (independent concurrent audit;
  do not assume its answer).

## 1. Exact defect and membership

Write the literal pentagon defect for a charming pair \((m,f)\), with the five
A.18 cofaces and the repository's product convention.  Prove or refute:

1. all four strand deletions kill it;
2. it lies in \(\operatorname{Brun}_4\);
3. it lies in the specific nonstandard free subgroup \(\Theta_3(F_3)\), not
   merely in \(P_4\).

Do not confuse disk and spherical Brunnian groups, or \(P_4\) with
\(P_4(S^2)\).

## 2. What Theorem 6.8 actually gives

State the exact numerator, denominator, normality, and group law for \(k=3\).
Check the index shift and the standard fact \(\pi_4(S^2)=C_2\).  Determine
precisely whether squaring a defect gives:

- identity in \(P_4\),
- membership in \(d_0(\operatorname{QBrun}_5)\), or
- only triviality after another quotient.

## 3. Composition/square law

The square roof is the GT-shadow product \((m,f)*(m,f)\), not the word square
\(f^2\).  Derive the defect under the actual composition law.  Prove whether
the Cohen--Wu class is a homomorphism/crossed homomorphism on the gentle
shadow group, and whether the class of the GT square is twice the original
class.  A statement about \(D(f)^2\) alone is insufficient.

## 4. Boundary-to-correction gate (the load-bearing issue)

Prove or refute the equivalence needed at an arbitrary typed isolated finite
B4 refinement \(K\):

\[
 [D]=0\text{ in the Cohen--Wu quotient}
 \quad\Longleftrightarrow\quad
 \exists\text{ a representative/correction over }K
 \text{ satisfying the literal pentagon, both hexagons, marking, charming,
 onto, and the prescribed D972 reduction.}
\]

If a quasi-Brunnian 5-braid supplies the correction, give the exact map from
that braid to a permitted change of \((m,f)\), show it preserves the roof
modulo M, and check representative independence.  If the literature supplies
only a Moore boundary and no such correction map, say so explicitly and give
a countermodel or the smallest missing lemma.  Do not use residual-finiteness
or finite-quotient containment backwards.

## 5. Terminal consequence or sharp blocker

If Sections 1--4 close, formulate a complete cofinal theorem proving that
every element of the finite square-generated subgroup \(X^2\) is in every
typed reduction image \(I_K\).  Then combine
\(|X^2|=243\), \(|A|=324\), and \([X:A]=3\) to derive B4-B, including finite
fibre compactness and Theorem 3.8.

If they do not close, state the strongest sound conclusion and the minimum
additional theorem/computation that would close the bridge.  End with exactly
one of:

- `CW_SQUARE_LIFT_THEOREM_CLOSED`
- `CW_C2_ONLY_NOT_A_TYPED_LIFT`
- `CW_BRIDGE_REFUTED_<short_reason>`


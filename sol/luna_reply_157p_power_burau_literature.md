# 157p primary-source bridge audit: powers, Burau, and B4/B5

## Verdict

**`DOES_NOT_CLOSE_B4_A_OR_B`**.

The strongest genuine bridge found is a conditional cofinality mechanism for
pure-braid profinite power subgroups.  It is not a Burau congruence theorem,
does not produce the D972 roof, and does not solve the compatible five-A.18
lifting problem.  This is a negative audit of the searched sources, not a
nonexistence proof.

## 1. What faithful Burau does and does not imply

The new primary paper proves faithfulness of the unreduced Burau
representation for `B_4` over `Z[t,t^{-1}]` (Bharathram--Birman--Brendle,
arXiv:2607.05283, Main Theorem, PDF p. 1; the local page-image audit used
`C:/Users/81905/Desktop/2607.05283v1.pdf`, pp. 1--5, 17--23, 25).  A
nonidentity braid therefore has a nonzero Laurent-polynomial matrix-entry
difference, and some finite-field evaluation detects it.  This gives
residual separation by the full family of finite specializations.

The required D972 implication is strictly stronger.  For every finite-index
normal `K <= M` (normal in `B_4`) one would need a specialization/congruence
kernel `C_s` satisfying

```text
C_s <= K,
```

with the family restricted to the allowed Burau specializations.  In
topological language, the specialization topology on the relevant `M` must
be cofinal in the full finite-index `B_4`-normal topology.  Faithfulness only
proves `intersection_s C_s = 1`; it supplies neither this containment nor a
congruence subgroup property for the Burau image.  The paper states no such
relative theorem for `M = K^(9) intersect N_S4`.

The paper's Long reduction (PDF p. 2), Moody criteria (p. 5), and the
B4-to-B5 correction (Proposition 6.4, pp. 17--20; Corollary 6.5 and Theorem
6.6, p. 21) are braid-level kernel-detection/faithfulness tools.  They do not
turn specialization kernels into a cofinal family.  In particular, the
paper's p. 20 warning that iterated corrections need not preserve parity is
incompatible with treating the construction as a simultaneous five-coface
correction theorem.

## 2. The genuine power-tower theorem

Nikolov--Segal, *Powers in finite groups*, Groups Geom. Dyn. 5 (2011),
501--507, DOI [10.4171/GGD/136](https://doi.org/10.4171/GGD/136),
[arXiv:0909.4639](https://arxiv.org/abs/0909.4639), gives the following exact
statement:

- Theorem 1: for fixed `d,q`, the q-th-power subgroup of every finite
  d-generator group has uniformly bounded width.
- Corollary 1: in a finitely generated profinite group, the algebraically
  generated q-th-power subgroup is closed.
- Corollary 2: that subgroup is open (using the positive Restricted Burnside
  Problem).

Consequently, for `G_r = widehat(PB_r)`, `P_r(q)=G_r^q` is open,
characteristic, and normal.  For `q_j=lcm(1,...,j)` (or `j!`), the chain is
nested and cofinal: if `K` is open normal and `e=exp(G_r/K)`, then
`P_r(q_j) <= K` once `e | q_j`.  This is a valid power-subgroup cofinality
theorem, but it says nothing about Burau kernels.

The pure coface maps preserve powers.  For the standard A.18 coface
`phi_123: PB3 -> PB4`, the first-three-strands forgetting retraction gives
`p_4 phi_123 = id` (the A.18 formulas are in Dolgushev--Le--Lorenz,
*What are GT-shadows?*, arXiv:2008.00066, Appendix A.18, PDF p. 49;
local text `papers/txt/2008.00066-what-are-gt-shadows.txt:4059-4096`).
Thus the corresponding pure power restriction can be identified, after the
profinite typing is fixed, as the `PB3` power subgroup.  This is the
cofinality-only result recorded in `sol/luna_reply_157i_power_tower_audit.md`.

There are two essential qualifications:

1. The tower is in `widehat(PB_r)`, while a D972 roof is a discrete finite-
   index B4-normal subgroup.  Passing between a roof and its profinite
   closure, and preserving isolatedness, is an additional typing step.
2. Replacing pure powers by full braid powers does not solve the A.18
   restriction.  Full powers can be made pure by taking exponents divisible
   by `exp(S_4)=12`, but the resulting full-power preimage need not equal the
   pure `P_3(q)` subgroup.  The explicit `sigma_1^q=x_12^(q/2)` example in
   `sol/luna_reply_157i_power_tower_audit.md` exhibits the mismatch under
   `PB3 -> PB4`.

## 3. What the GT-shadow primary source supplies

Dolgushev--Le--Lorenz, *What are GT-shadows?*,
[arXiv:2008.00066](https://arxiv.org/abs/2008.00066), defines objects at
finite-index normal `N <= PB4` (Definition 2.9, local text
`:1316-1319`) and explicitly lists the five A.18 homomorphisms (Appendix
A.18, local text `:4059-4096`).  It proves:

- Proposition 2.5 / Proposition 3.9 (local text `:763-768`, `:2563-2605`):
  for a prescribed finite-index subgroup on `PB3` or `PB2`, one can choose an
  isolated finite-index B4-normal subgroup whose restriction is contained in
  that prescribed subgroup;
- Corollary 3.5 (local text `:2394-2405`): isolated objects are cofinal;
- Theorem 3.8 (local text `:2553-2557`): the profinite GT is identified with
  the inverse limit of the Main Line functor.

These are real finite-level/profinite cofinality and inverse-limit results.
They do not assert that a fixed D972 finite roof exists, that a selected
Burau specialization realizes the required subgroup, or that every marked
lift has a compatible nonempty fiber through all five typed cofaces.  The
paper's GT-shadow axioms encode the coface compatibility; they are not a
theorem that an arbitrary finite shadow can be lifted through the five
relations.

No searched primary source supplied the missing statement

```text
every finite-index typed B4 roof below M has a Burau/power refinement whose
five A.18 hexagon/pentagon correction fiber is nonempty and compatible;
```

nor the converse transfer from a bad refinement to a zero-identity Burau
fiber.  Nikolov--Segal gives openness/closedness of a verbal subgroup, not
cohomology vanishing or a lifting theorem.  Dolgushev--Le--Lorenz gives the
GT-shadow groupoid and isolated cofinality, not Burau congruence cofinality or
chief-factor absorption.

## 4. Distinctions that cannot be collapsed

- **Residual finiteness/residual separation:** each nonidentity element is
  detected in some finite quotient.  This is the consequence of faithful
  generic Burau plus finite evaluation; it does not give a kernel contained in
  every prescribed finite-index normal subgroup.
- **Linearity:** the Burau image is linear over a Laurent polynomial ring.
  Linearity supplies standard finite reductions, not a congruence subgroup
  property for this image.
- **Congruence subgroup property/cofinality:** the required relative claim
  is that every relevant finite-index normal subgroup contains a kernel from
  the selected reduction family.  No cited source proves it for B4 Burau or
  for the D972 roof.
- **Subgroup separability:** separating an element from a subgroup in some
  finite quotient is a different quantifier from producing one selected-family
  kernel contained in that subgroup.
- **Goodness/cohomological goodness:** comparison of discrete and profinite
  cohomology, even when available for a braid/pure-braid group, would not by
  itself identify the five A.18 coefficient transports, prove vanishing of
  their joint obstruction, or preserve marking/onto/charming conditions.
- **Power-subgroup openness:** Nikolov--Segal's theorem gives an open verbal
  subgroup and a cofinal power tower.  It does not say that power kernels are
  Burau specialization kernels or that their A.18 lift fibers are nonempty.

## Terminal impact

The power tower closes only the cofinality-only sublemma below a genuinely
typed roof, conditionally on the profinite/discrete restriction and isolated
stage bookkeeping.  The Burau faithfulness theorem gives only residual
separation.  The five typed A.18 correction/lifting theorem, the fixed-roof
existence/identification, and the bad-refinement-to-zero-fiber transfer remain
missing.  Therefore selected q=3/q=4/q=5 finite all-pass or zero-fiber data
remain finite raw-image evidence and cannot be promoted to A or B.

Final status: **`DOES_NOT_CLOSE_B4_A_OR_B`**.

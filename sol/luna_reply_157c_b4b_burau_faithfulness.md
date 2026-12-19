# B4-B faithfulness audit of the new Burau theorem

## Verdict

**`DOES_NOT_CLOSE_B4_B`**.

I visually checked the primary PDF `C:/Users/81905/Desktop/2607.05283v1.pdf`
(pp. 1–5, 17–23, and 25; page images, not text extraction alone), including
the Main Theorem, the Long reduction, Moody's criteria, Proposition 6.4,
Corollary 6.5, Theorem 6.6, and the Long/Long–Paton references.  The theorem
is a genuine and useful faithfulness result, but the earliest missing bridge
for the D972 obligation is **relative cofinality of finite Burau
specialization kernels**.  Even after that bridge, the typed five-coface
chief-factor absorption lemma remains unproved.

## 1. Faithfulness is not specialization cofinality

The paper defines the unreduced Burau representation over
`Z[t,t^{-1}]` and proves that the generic `rho_4 : B_4 -> GL_4(Z[t,t^{-1}])`
is faithful (PDF p. 1).  Thus

`intersection_{finite specializations s} ker(rho_4,s) = {1}`

is a valid residual-separation consequence: a nonidentity matrix entry is a
nonzero Laurent polynomial, and some finite-field evaluation detects it.
This is not the cofinality statement needed below `M`.

The required theorem would be a relative congruence/topology theorem such as

`for every K normal B_4, [B_4:K] < infinity, K <= M,
 there is a finite specialization s with ker(rho_4,s)|_M <= K`,

or, more generally, a finite coefficient-ring congruence kernel with the same
containment.  Equivalently, the topology on `M` induced by all finite Burau
specialization kernels must be cofinal in the full finite-index B4-normal
topology relevant to the isolated refinements.  If the allowed family is
restricted to q=3,4,5 and selected parameters, the assertion is still
stronger.

Faithfulness proves separation of each individual nonidentity braid; it does
not prove that every prescribed finite-index normal subgroup contains one of
these kernels.  No congruence subgroup property for the Burau image, and no
relative version for `M=K^(9) intersect N_S4`, is supplied by the paper.

## 2. The B4-to-B5 push does not transport to the five A.18 cofaces

The paper's Proposition 6.4 (PDF p. 17, with construction on pp. 18–20)
starts with an individual `Phi in B4` admitting a proper product
`Phi=Phi' Gamma_1`.  It embeds `B4` into `B5` by fixing one new marked point
and constructs a push-map `Gamma in K5` so that `f(Phi) Gamma` is a proper
product and the relevant parity condition holds.  Corollary 6.5 (p. 21)
then changes the Moody polynomial, and Theorem 6.6 proves faithfulness on the
Brunnian subgroup; Proposition 1.2 (p. 2) lifts this to faithfulness of B4.

That is not a finite-extension correction map for D972:

* **Typing:** the paper has one `f:B4 -> B5` and one new point.  The D972
  A.18 data are five differently typed maps `PB3 -> PB4`; no commuting
  squares from those five cofaces to one B5 correction are proved.
* **Marking/onto/charming:** `Gamma` is a geometric push chosen from the
  disk sequence and arcs of the particular braid.  The paper does not show
  that it descends through an arbitrary finite B4-normal chief quotient, or
  preserves the marked, onto, charming, representative-independent, and
  isolated conditions.
* **Simultaneity:** the construction replaces the offending four-disks in
  one disk sequence.  The discussion at the end of p. 20 explicitly warns
  that iterating the construction for general `k` does not guarantee that
  the later push maps satisfy the needed parity condition.  This is the
  opposite of a proved simultaneous hexagon/hexagon/pentagon correction for
  five cofaces.
* **Dependence:** the correction depends on the individual braid's proper
  product and disk/arc geometry, not only on a finite shadow, extension, or
  chief factor.  The paper notes on p. 5 that a braid `Phi` uniquely
  determines the relevant arc `beta`, but an arc does not uniquely determine
  `Phi`; representative independence is therefore not supplied.

Consequently Proposition 6.4 is a braid-level faithfulness device, not the
typed chief-factor absorption required by B4-B.

## 3. No bad-refinement-to-zero-fiber implication follows

A bad finite refinement is a failure of existence or compatibility of a
marked GT-shadow lift.  Faithfulness of generic Burau says that a nonidentity
braid is detected somewhere; it does not say that a failed typed lift yields
an element whose A.18 defect becomes the identity in a finite Burau image.
The latter would require at least:

1. the relative specialization-cofinality theorem in §1;
2. an exact identification of the finite Burau fiber with the relevant typed
   GT-shadow fiber, including all five A.18 maps; and
3. a transfer theorem taking a bad refinement to a zero-identity A.18 fiber.

None is in the paper.  Moody's Theorems 2.2 and 2.3 and Corollary 2.4 (PDF
p. 5) detect non-kernel braids from nonzero or changed Moody polynomials;
they do not construct finite GT-shadow lifts or chief-factor corrections.

The converse also needs care.  Nonempty fibers for every selected finite
Burau specialization imply survival at every finite refinement only if those
kernels form a cofinal, finite-intersection-stable family and the fibers are
the same typed fibers under the reduction maps.  Compactness then applies to
the resulting finite-intersection system.  Objectwise nonemptiness at q=3,4,
or q=5 (even at every parameter in a chosen family) is not that hypothesis;
it supplies neither cofinality nor compatible transitions.  The missing
global statement is uniform nonemptiness for every member of a cofinal typed
isolated family, with marking and all five relation conditions preserved.

## 4. What the current finite tests may conclude

The q=3 and q=4 calibrations, and the preregistered q=5 `a=2,4` tests, can
legitimately establish only finite computational facts: exact replay of the
972 frozen roof words, correctness of the selected finite Burau matrices,
finite A.18 defect counts, and (after independent checker agreement) a
candidate zero or nonzero fiber in those particular finite images.

An all-pass result is a finite raw-image all-pass and remains `UNKNOWN`; it
does not prove survival at every finite refinement or B4-B.  A zero fiber can
be a candidate finite obstruction only after the producer/checker semantic
and typing gates pass; it is not by itself a profinite defect or a global A
witness.  The generic theorem upgrades the underlying B4 representation to
faithfulness, but does not upgrade these selected specializations to a
cofinal family.

## 5. Long, Moody, and Long–Paton do not replace the gap

The paper states Long's normal-subgroup result in the strategy on PDF p. 2:
faithfulness on a suitable nontrivial noncentral normal subgroup suffices for
faithfulness on Bn, and the kernel would therefore meet the Brunnian subgroup.
This is a kernel-detection theorem, not a theorem that every finite-index
B4-normal subgroup contains a finite Burau specialization kernel.

Moody's results as stated in the paper (Theorems 2.2–2.3 and Corollary 2.4,
p. 5) are obstruction criteria for individual braids via winding/Polynomials.
Long–Paton and Bigelow supply the disk and combinatorial tools used in those
criteria; the paper does not state a normal-subgroup congruence theorem for
finite Burau specializations.  The bibliography on p. 25 confirms these are
the cited sources, but none supplies the relative cofinality or the typed
five-coface absorption theorem required here.

## Strongest unconditional consequence

The new paper proves generic Burau faithfulness for B4.  Since a nonzero
Laurent-polynomial matrix entry survives at some finite evaluation, it also
gives residual separation by the *full* family of finite specializations.
That is strictly weaker than cofinality of their kernels in the finite-index
B4-normal topology, and much weaker than D972's simultaneous typed
chief-factor absorption.  The D972 status therefore remains:

`DOES_NOT_CLOSE_B4_B; TYPED_CHIEF_ABSORPTION_AND_RELATIVE_SPECIALIZATION_COFINALITY_MISSING.`

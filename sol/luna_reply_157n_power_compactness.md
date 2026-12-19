# Task 157n — PB power-tower compactness audit

## Verdict: CONDITIONAL_PASS

The finite-tree assertion is correct: for a genuinely nested tower of finite
sets of actual GT-shadow objects, with total coherent reduction maps and
nonempty fibers at every level of a cofinal tail, an infinite compatible branch
exists.  Surjectivity of each transition is not needed.  The statement is not
an unconditional B4-A/B terminal proof, however.  In the present record the
typing/cofinality and fiber-preservation hypotheses are conditional, and the
nonempty-fiber premise is precisely the missing global lemma.  Consequently
the terminal status remains `B4-B = UNKNOWN`.

## What the paper supplies

The relevant objects must be the paper's quotient-level objects, not keys in a
finite scan.  Definition 2.6 identifies a GT-pair at (N) with a pair in the
finite quotients

\[
 (\mathbb Z/N_{\rm ord}\mathbb Z)\times(PB_3/N_{PB_3}),
\]

subject to (2.18)--(2.20) (2008 paper, p.13; local text
`papers/txt/2008.00066-what-are-gt-shadows.txt:925-933`).  Definition 2.9
then selects the onto maps (2.33)--(2.35) as GT-shadows (p.17; local text
`:1316-1331`).  Thus (GT^\heartsuit(N)), and any subset (F_j) of it,
is finite once (N) is a typed finite-index normal subgroup.

For (K\leq N), the paper's natural reduction sends the same pair at (K)
to the pair at (N) (equation (3.24), p.38; local text
`:3014-3021`).  Definition 3.12 makes “survives into (K)” precisely
membership in the image of this map (p.38; local text `:3022-3025`).
Corollary 3.13 says that a shadow at (N) is genuine iff it survives into
every finite-index (K\leq N) (p.38; local text `:3026-3030`).

The terms in the proposed (F_j) also require their literal meanings.
Definition 2.19 defines charming by the commutator representative and the
onto (F_2\)-quotient condition (p.25; local text `:2012-2045`), while
Definition 3.2 defines settled by
\(\ker(T^{B_4}_{m,f})=N\), and isolated by settlement of every shadow at
that (N) (p.29; local text `:2312-2324`).  Proposition 3.1 gives finite
connected shadow groupoids (p.29; local text `:2304-2306`).

## The finite-tree proof

The economical correct formulation is the following.  Let

* (K_1\geq K_2\geq\cdots) be a descending chain (so
  (K_{j+1}\leq K_j)) of typed finite-index normal B4 subgroups below a
  typed base (M);
* (F_j\subseteq GT^\heartsuit(K_j)) be finite sets of actual settled,
  charming shadows whose reduction to (M) is the fixed (s);
* (r_j:F_{j+1}\to F_j) be total maps induced by the paper's reductions,
  with the usual composition compatibility; and
* (F_j\neq\varnothing) for every (j) in a cofinal tail.

Make a rooted tree whose level-(j) vertices are the elements of (F_j),
and whose edges are exactly (y\mathrel{\longmapsto}r_j(y)).  Every vertex
is an actual shadow object and every edge is an actual reduction.  A point at
level (n) gives a compatible prefix at all earlier levels by composition;
hence every level of the prefix tree is nonempty.  The tree is finitely
branching because each (F_j) is finite.  König's lemma therefore gives a
branch

\[
 (y_j)_{j\geq j_0}\in\varprojlim_j F_j.
\]

Equivalently, the edge conditions are closed conditions in the compact finite
product \(\prod_jF_j\), and the finite-intersection property follows by
choosing a point at a common deeper level.  No transition is required to be
onto: the proof chooses a branch with arbitrarily deep descendants, rather
than extending every previously chosen vertex.  This is exactly the compactness
point already isolated in `sol/luna_reply_152_b4_global_proof_v1.md:83-101`.

The quantifier “every level of a cofinal tail” matters.  Nonempty fibers only
at arbitrarily deep, unrelated levels do not suffice: for example,
(F_{2n}=\{*\}) and (F_{2n+1}=\varnothing) has arbitrarily deep nonempty
levels but no infinite tower.  A cofinal subsequence is enough only when it is
itself nested and the reductions between its selected levels are defined and
coherent.  Likewise, nonempty sets without total reduction edges are merely
nonempty vertices, not a finite-tree proof.

## Hidden hypotheses and failure modes

1. **Settlement is not automatically preserved at a non-isolated stage.**
   A settled shadow at (K_{j+1}) can reduce to a shadow at (K_j) whose
   source kernel is larger than, or a conjugate of, (K_j); the coarser
   quotient does not force equality with (K_j).  Therefore “reduction maps
   send (F_{j+1}) into (F_j)” is a real hypothesis, not a consequence of
   “typed” alone.  It is automatic if the stages are isolated (every shadow
   there is settled), or it must be proved directly for the selected fibers.
   Charming and onto conditions also need the actual quotient maps; the
   p.25 definition explains why projection to a coarser quotient is plausible,
   but it does not turn an artifact key into a reduction certificate.

2. **Functoriality and object identity are required.**  The (r_j) must be
   maps on the paper's quotient/equivalence classes, not independently chosen
   representatives.  Their compositions must agree with the direct natural
   reductions.  For isolated stages this is the Main Line functor mechanism:
   Proposition 3.7 constructs the finite-group maps and records composition
   (equations (3.6)--(3.7), local text `:2445-2464`).  If the proposed edges
   are only a relation, a finite relational tree can still be used, but its
   edges and compatibility must be explicitly enumerated; “same target key” is
   insufficient.

3. **Cofinality must be in the full typed B4 poset.**  The paper gives
   cofinal isolatedization (Corollary 3.5) and closure under finite
   intersections (Proposition 3.6), pp.29--30; local text `:2394-2410`.
   A raw pure-power tower is not by itself a discrete NFI\(_{PB_4}(B_4))
   tower.  The preceding 157i audit records the needed closure/typing
   correction and says isolatedization is conditional on a genuine typed roof
   (`sol/luna_reply_157i_power_tower_audit.md:81-120`).  It also records that
   isolatedization can change the exact induced PB3 equality.  A chain
   cofinal only among 7-primary or pure-power tests proves survival only in
   that restricted family, not the “every (K\leq M)” premise of Corollary
   3.13.

4. **A branch is a profinite GT object only after the cofinal typed bridge.**
   Theorem 3.8 identifies the profinite GT group with the inverse limit of the
   finite Main Line groups over the isolated poset (p.33; local text
   `:2553-2569`).  Thus a branch through an exact cofinal isolated chain gives
   the required profinite element, and its image at (M) is (s).  If the
   chain is not cofinal in all typed B4 refinements, or if its isolatedization
   changes the marking/fiber, the branch is only a point in a restricted
   projective system.  It cannot be promoted using Theorem 3.8 or Corollary
   3.13.

5. **The branch is per-target, not the A/B dichotomy.**  Even under all of the
   preceding hypotheses, it proves that this fixed (s) survives every
   refinement (by taking a tower stage below any given (K\leq M)), hence is
   genuine by Corollary 3.13.  It does not prove that all D972 target keys are
   genuine, that (P=X), or that the accepted (C_3) dichotomy puts every
   (X\setminus A) row outside the arithmetic set.  The global handoff
   explicitly identifies uniform nonempty fibers with the missing premise
   (`sol/luna_reply_152_b4_global_proof_v1.md:93-101`) and calls the needed
   all-target absorption lemma unproved (`:190-225`).

## Corrected theorem and terminal ruling

The most economical safe theorem is:

> If (M) is a typed B4 roof, (K_1\geq K_2\geq\cdots) is a nested chain
> cofinal in the full finite-index B4 refinements below (M) (preferably in
> the isolated subposet), and (F_j\subseteq GT^\heartsuit(K_j)) are finite
> nonempty fixed-(s) fibers whose actual 2008 reductions are total and
> coherent and preserve settlement, charmingness, onto data, and marking,
> then (arprojlim F_j\neq\varnothing).  Transition surjectivity is not
> required.  If the chain is genuinely cofinal and (s\in GT^\heartsuit(M)),
> this branch makes (s) genuine by Corollary 3.13.

This is a valid conditional compactness lemma, not a proof of its hypotheses.
The current record has not established the typed roof, all-depth nonempty
fibers for the D972 targets, or their preservation under isolatedization.  As
the prior B4 handoff states, the all-target requirement is the
`M-SPECIAL-ABSORPTION` lemma, not a finite all-pass
(`sol/luna_reply_152_b4_global_proof_v1.md:194-220`).  Therefore the precise
terminal impact is:

* per-target: **conditional genuine/profinite lift** if the corrected theorem's
  premises are separately certified;
* global B4-A/B: **no promotion**; `B4-B = UNKNOWN`, and no claim of a global
  B4 witness, all-972 genuineness, or A/B dichotomy is justified.

No “verified” status is claimed.

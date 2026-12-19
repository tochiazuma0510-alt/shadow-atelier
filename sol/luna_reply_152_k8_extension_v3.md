# Luna reply 152 - D972 k=8 complete G9-side classifier v3

Date: 2026-08-17. This is a versioned finite-classification delivery. No
local GAP, workflow edit, commit, push, or dispatch was performed.

## Result

The remaining k=8 extension datum is now a finite, explicit classifier rather
than an (H^{158}) cursor. The classifier uses the corrected five-group
universe and the already proved PSL(2,8) split-centralizing reduction. It
enumerates every marked action (G_9\to\operatorname{Aut}(H)), every outer
action (G_9\to\operatorname{Out}(H)), exact abelian (H^2) classes, and the
nonabelian abstract-kernel lift/central-cocycle cells.

The result is a complete **raw-cell census**. For abelian kernels, the cells
are already quotient by normalized 1-coboundaries for the exact action. For
D8 and Q8, each actual Aut(H)-lift is retained as a raw lift cell and every
central (H^2) class is attached; this is complete without silently
identifying different inner-lift gauges.

## Files

* `search/check_d972_k8_extension_v3.py` is the independent finite
  classifier. It does not import GAP, run GAP, or parse GAP output.
* `search/d972_k8_extension_v3.g` is a GHA-only adapter that invokes that
  classifier and writes one bounded JSON artifact. It never runs the 972
  worker and never performs a finite-all-pass B claim.

The v2 files remain unchanged. The v3 adapter is intended for the existing
`gap-run.yml`; the runner already has Python 3 on the Ubuntu image. No
workflow change is needed.

## Exact reduction to a four-element quotient

Write (A=C_9^3) and (V=V_4). In coordinates

\[
 (a,b)(c,d)=(a+(-1)^b c, b+d),
 \qquad a,c\in(\mathbb Z/9)^3,
\]

where (b,d) are the four even-parity vectors in ((\mathbb F_2)^3). The
literal MakeGn(9) marked generators are

\[
 x=((1,0,0),(0,1,1)),\qquad
 y=((8,1,8),(1,0,1)).
\]

The independent model enumerates all (4\cdot9^3=2916) elements and checks
that x,y generate the whole group. Thus (G_9=A\rtimes V), with V acting by
the two sign vectors ((+,-,-)) and ((-,+,-)).

For any finite (G_9)-module M of 2-power order, multiplication by
(|A|=729) is an automorphism of M. The standard restriction/corestriction
annihilation of positive-degree finite-group cohomology therefore gives

\[
 H^q(A,M)=0\quad(q>0),
 \qquad H^2(G_9,M)\simeq H^2(V,M^A).
\]

The classifier enumerates normalized 2-cocycles on V (only nine variables)
and quotients them by all normalized 1-coboundaries. This is the exact
abelian action/cocycle equivalence, not a heuristic dimension estimate.

## Action and abstract-kernel enumeration

The target groups Aut(H) and Out(H) have cyclic 3-Sylow subgroups (or no
3-part). Since A is a 3-group, its image is either trivial or contained in a
single cyclic C3 block. The classifier enumerates those A images, then all
commuting involution images for V, checks the sign-conjugation relations, and
recovers the marked x,y images.

For D8 and Q8, the outer-action universe is enumerated independently in
Out(H). Every outer action is then matched against all Aut(H)-lifts. An outer
action with no lift is emitted as an abstract-kernel obstruction. For each
actual lift \(\alpha:G_9\to\operatorname{Aut}(H)), the nonabelian extension
cells are exactly

\[
 E_{\alpha,z}=H\times G_9,
 \quad (h,g)(k,l)=(h\,\alpha_g(k)\,z(g,l),gl),
\]

where (z) ranges over the complete central (H^2(G_9,Z(H))) list. Since
Z(D8)=Z(Q8)=C2 and the center action is trivial, this is the same exact
eight-class (H^2(V_4,C_2)) list for every actual lift. No unjustified
linear (H^2(G_9,H)) call is made for a nonabelian kernel.

The completeness point is the usual lift normalization: in any extension,
the conjugation automorphism of a chosen section lift and the enumerated
homomorphic lift (alpha_g) lie in the same inner coset. Multiplying the
section lift by the corresponding kernel element makes its conjugation equal
to (alpha_g). Products of the normalized section lifts then differ from
the normalized lift by an element centralizing H, hence by Z(H); the remaining
associativity condition is exactly the central 2-cocycle equation.

## Static/full Python census observed

The independent Python classifier was run without GAP. The resulting raw
counts were:

| H | outer Hom cells | actual Aut-lifts | raw extension cells | abelian/nonabelian | H2 class counts observed |
|---|---:|---:|---:|---|---|
| C8 | 16 | 16 | 56 | abelian | 2, 8 |
| C4 x C2 | 28 | 28 | 544 | abelian | 8, 16, 64 |
| C2^3 | 652 | 652 | 6392 | abelian | 4, 8, 16, 512 |
| D8 | 4 | 28 | 224 | nonabelian | 8 per lift |
| Q8 | 28 | 124 | 992 | nonabelian | 8 per lift |

The D8 and Q8 runs found no outer action without an Aut(H)-lift in this
model; the receipt still records and checks the obstruction list, so a future
change cannot silently turn a missing lift into an empty class set. The raw
JSON from this local Python run was temporary and is not a repository
artifact; the GHA adapter is the reproducible receipt producer.
The five raw-cell totals sum to 8208 before any optional outer-gauge
deduplication.

As an additional finite canary, a separate BFS replay of every emitted action
pair over all 2916 source elements accepted exactly the same counts (16, 28,
652, 4, 28 outer and 16, 28, 652, 28, 124 actual lifts), with no conflicting
image assignment.

## Preservation of the 972 terminal gate

The classifier is upstream of, and does not weaken, the v2 bridge contract.
Each concrete raw cell must be converted into one frozen `D972_TASK` cell and
then sent through the v2 shadow-fibre bridge. That bridge still requires:

* exactly 972 target keys with the frozen target digest;
* exact fibre vector, isolation, and all-shadows-settled;
* an independently supplied outside label marked non-arithmetic;
* producer/checker agreement and final postcheck seal for a zero fibre.

Only a sealed zero fibre is A-terminal-eligible. A finite all-pass census is
not B evidence.

## GHA recipe (not dispatched)

```text
gh workflow run gap-run.yml --ref <commit-sha> -f script=search/d972_k8_extension_v3.g -f preamble='K8E3_OUTPUT:="ci/out/d972_k8_extension_classification.json";;' -f out_dir=ci/out -f timeout_min=15 -f with_pquot_packages=false
```

Expected runtime is about 2 minutes on the local Python run (the GHA host may
vary); memory was below 100 MiB in the local process. This is a classifier
receipt only. No dispatch was made.

## Checks and hashes

```text
python -B -m py_compile search/check_d972_k8_extension_v3.py
python -B search/check_d972_k8_extension_v3.py --self-test
D972_K8_EXTENSION_V3_STATIC_SELFTEST_PASS groups=5 g9=2916 h2_v4_c2=8
git diff --check -- search/check_d972_k8_extension_v3.py search/d972_k8_extension_v3.g
```

```text
search/check_d972_k8_extension_v3.py
3992222EB1DA152C69E9D835B971DC4F10B42DD92DA06540B64F1C86B6D29918
search/d972_k8_extension_v3.g
82115683CD8AF87170255E9B88C509B1B514B19E5654280EADD0F8C0766C1B0A
```

Final status:

```text
K8_G9_SEMIDIRECT_MODEL_EXACT_2916;
K8_ALL_FIVE_H_AUT_AND_OUT_ACTIONS_ENUMERATED;
K8_ABELIAN_H2_EXACT_MOD_COBoundaries;
K8_NONABELIAN_ABSTRACT_KERNEL_LIFTS_AND_CENTRAL_H2_RAW_CELLS;
K8_P_SPLIT_CENTRALIZING_INHERITED_FROM_V2;
K8_EXACT_972_OUTSIDE_ZERO_GATE_PRESERVED;
K8_FINITE_ALLPASS_NOT_B;
K8_NO_LOCAL_GAP;
K8_NO_WORKFLOW_NO_COMMIT_NO_PUSH_NO_DISPATCH;
```

# B4-B global lift audit: D972 outside versus profinite GT

Date: 2026-08-17  
Scope: paper-only audit. No GAP, workflow, or heavy local computation was used.

## Verdict

No primary source in the repository or in the supplied Desktop literature list gives an explicit profinite (GT) (or (B_4)-inverse-limit) lift of the pinned D972 outside element in (Q_0=G_9\times PSL(2,8)). No source proves that all (B_4)-stable chief refinements have vanishing A.13--A.15/A.18 correction obstruction. Therefore

```
D972_OUTSIDE_PROFINITE_LIFT       = UNKNOWN
ALL_B4_CHIEF_OBSTRUCTIONS_VANISH  = NO THEOREM FOUND
A_OR_B                             = NOT CLAIMED
```

The one-window (C_M) all-pass is only a finite, marked-window statement. It does not supply the compatible data required at every isolated refinement (K\leq M), and it does not identify a D972 outside row with an arithmetic or profinite GT element.

The only unconditional construction available from the cited theory is conditional: if an outside row is first identified as the reduction of a known profinite element (F\in\widehat{GT}), then its reductions at all finite levels are automatically a compatible inverse-limit lift. That identification is absent for the D972 row.

## What the primary sources actually prove

### Universal Ptolemy/GT coherence

Lochak--Schneps, *The universal Ptolemy groupoid and GT*, printed p.329 (PDF p.5), gives the local Thompson presentation

\[
 \langle a,b\mid a^4,b^3,(ab)^5,
 [bab,a^2bab a^2],
 [bab,a^2ba^2bab a^2b^2a^2]\rangle.
\]

On printed p.340 (PDF p.16), their Theorem 4 embeds profinite (GT) into automorphisms of the completed Ptolemy groupoid. On printed p.342 (PDF p.18), Lemma 5 checks that a GT pair preserves the displayed relations; the pentagon check is reduced to the profinite (K(0,5)) pentagon. These are coherence/preservation statements for an already valid GT pair. They are not a finite-chief lifting theorem and do not assert surjectivity of any reduction map to the marked (Q_0).

The exact Desktop source `Desktop literature list/LochakSch.pdf` and the repository copy `papers/lochak-schneps-universal-ptolemy-teichmuller-groupoid.pdf` have SHA256

```
84FCA633D0DE1DFF6BD06BBCA245B617DF93F6312C4546C1A2FDB172EA3A842A
```

The associator/Drinfeld action literature has the same direction of implication. Harbater--Schneps identify the relevant profinite outer action with GT (their global Main Theorem), so an already constructed profinite element acts coherently on all levels. That identification supplies no theorem that a prescribed finite marked Q0 shadow, still less its index-3 outside coset, has a preimage. It also does not identify the A.18 chief residuals with a single solvable extension problem.

Source: `papers/harbater-schneps-2000-TransAMS352-published.pdf`, SHA256

```
5325739A7DCE29B97EC2C46D9F52B07408CDF9B158E22391E66E64A6D4433C8C
```

### The inverse-limit criterion, not finite-stage surjectivity

The 2008 paper, *What are GT-shadows?*, printed p.33 (PDF p.33), Theorem 3.8 identifies profinite (\widehat{GT}) with the inverse limit of the Main Line system. Printed p.38 (PDF p.38), Definition 3.12 defines "survives into (K)" as belonging to the image of the reduction from the finer isolated level, and Corollary 3.13 says, for an isolated PB4 object (N), that a finite shadow is genuine exactly when it survives into every isolated (K\leq N).

This is the required all-refinement criterion. It does not say that the individual maps (GT^\heartsuit(K)\to GT^\heartsuit(N)) are onto, nor that a nonempty fiber at one (M) extends to all (K\leq M). Proposition 3.9 (printed p.33) does construct an isolated B4 refinement below a finite PB3 representation, but it changes the kernel/quotient and does not preserve a selected D972 marking or its outside fiber.

Source: `papers/2008.00066-what-are-gt-shadows.pdf`, SHA256

```
C44EBA890F83C1AC84A44A5B52FD5C6849250B242331D7EAAFF9DD983167FB33
```

### The only relevant positive finite surjectivity theorem is dihedral

In *Non-abelian quotients of GT*, Theorem 4.4 (printed p.19, PDF p.19) proves surjectivity of

\[
 GT(K^{(q)})\longrightarrow GT(K^{(n)})
\]

for the special dihedral kernels (K^{(q)}\leq K^{(n)}), (n,q\geq3), with an explicit arithmetic adjustment of the cyclotomic parameter. The subsequent powers-of-two results (Theorems 5.2--5.7, printed pp.27--28) remain in that dihedral family. They do not cover the marked product (G_9\times PSL(2,8)), its index-3 outside coset, or a B4 five-coface chief step. Applying Theorem 4.4 to D972 would therefore be a type error.

Source: `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf`, SHA256

```
DAFA86C0F9E475800067A27DFEAAF7EF38ABFDC66A5686579AF6C5B9E3A1BCF3
```

### The PSL(2,8) factor-local theorem is negative, not a lift theorem

Guillot's Theorem 1.1 states (GT_1(PSL(2,2^s))=1). At (s=3), this gives the factor-local statement (GT_1(PSL(2,8))=1). It neither computes the marked full (GT^\heartsuit(G_9\times PSL(2,8))), nor produces or excludes an order-3 outside class in the product/extension marking. In particular, it cannot turn the D972 index-3 label into a profinite image.

Source: `papers/delivered/guillot_1604.04415.pdf`, SHA256

```
16A2496E4C4929570BBC8D330070DEA92F0A08CB0D1DAD01A2A9DBCEE834CDEA
```

The Ihara embedding and its finite shadows in the 2024 paper give a source of arithmetic examples, but the cited results do not identify a member of (GT_1\) whose reduction is the D972 outside row. Arithmetic image is not the same assertion as arbitrary finite-shadow realizability.

## The exact conditional construction that would prove B

Let

\[
 \mathcal I_M=\{K:K\text{ is isolated PB4},\ K\leq M\},
\]

with the reduction maps (\pi_{K,L}:GT^\heartsuit(K)\to GT^\heartsuit(L)) for (L\leq K\). Suppose a marked D972 element (g_M\in GT^\heartsuit(M)) is given and, for every (K\in\mathcal I_M), one has (g_K\in GT^\heartsuit(K)) satisfying

\[
 \pi_{K,L}(g_K)=g_L\quad(L\leq K),
 \qquad \pi_{M,K}(g_M)=g_K.
\]

Then ((g_K)_{K\in\mathcal I_M}) is an element of the Main Line inverse limit, hence of (\widehat{GT}) by Theorem 3.8, and its (M)-shadow is exactly (g_M). Corollary 3.13 gives the equivalent "survives into every (K\leq M)" formulation. This is a valid explicit construction only after the entire compatible family has been exhibited; choosing one (g_K) independently at each level is insufficient.

A particularly concrete conditional test is complex conjugation. Under the standard Ihara normalization its profinite image is (Ih(c)=(-1,1)). If the D972 marking proves that its outside row is exactly the reduction of this pair (including the cyclotomic coordinate and the marked (f)-coordinate), then the reductions of (Ih(c)) give the requested lift. No current D972 receipt or paper proves that equality. An index-3 outside label alone is not that equality.

## Why chief, Frattini, and embedding-problem results do not close the gap

For a chief step (K\triangleleft H) with (V=H/K), a proposed correction has to be formulated in the actual marked (B_4) module. Each A.18 transport produces a residual in (V); the correction slots define a map of the form

\[
 D:V^{\text{correction slots}}\longrightarrow
   V^{\text{A.13/A.14/A.15 and five-coface slots}}.
\]

To deduce a universal correction one must prove, for the given typed roof, all of the following: (i) the residual tuple is a closed typed cocycle under the A.18 syzygies; (ii) the correction map is the same map for all five cofaces and all four deletions; (iii) the relevant correction cokernel is zero, or an exact finite dual functional separates a nonzero obstruction; and (iv) representative, onto/charming, and isolated conditions survive the correction. For a nonabelian chief factor (S^t), this is a pointed nonlinear fiber problem, not a vector-space argument.

Frattini/projectivity theorems concern generation or solving a specified extension after the kernel action and extension data are fixed. They do not identify the five typed coface residuals with one extension problem, do not preserve the selected source marking, and do not imply surjectivity of (GT^\heartsuit(K)\to GT^\heartsuit(H)). Thus neither a relative Frattini slogan nor a generic embedding-problem theorem proves the required D972 lift.

Likewise, the cohomology of the Thompson/Ptolemy presentation cannot be substituted for this typed assertion. A presentation Fox complex supplies relations and their syzygies, but it is not a proof that the finite typed correction cokernel vanishes. The one-window (C_M) calculation can show selected residuals vanish at (M); it does not establish the all-(K\leq M) compatible family above.

## Exact status for the D972 (Q_0) lane

The repository records (Q_0=G_9\times PSL(2,8)) with an index-3 outside context, but the paper results above do not provide a marked reduction map from (\widehat{GT}) onto this (Q_0), nor identify a profinite element in that outside coset. The factor theorem for (PSL(2,8)) and the dihedral surjectivity theorem are inapplicable to the full marked B4 object. Existing finite receipts therefore remain finite candidates.

Consequently, a nonzero finite correction residual can become an A certificate only after the exact typed B4 semantic bridge, kernel normality/chief hypotheses, and the finite quotient's required representative/onto/isolated gates are independently established. Conversely, a one-window all-pass cannot become B without the all-refinement survival family or an equivalent cofinal theorem. Neither direction is currently proved.

```
EXPLICIT_OUTSIDE_LIFT       = CONDITIONAL_ONLY
DIHEDRAL_SURJECTIVITY       = NOT_APPLICABLE_TO_Q0
PSL28_FACTOR_GT1            = 1 (factor-local only)
ONE_WINDOW_CM_ALL_PASS      = NOT_GLOBAL_B
NONZERO_OBSTRUCTION         = CANDIDATE_ONLY_UNTIL_TYPED_BRIDGE
```

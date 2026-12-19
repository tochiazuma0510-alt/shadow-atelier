# B4 arithmetic-image conjugation shortcut — independent audit v1

Date: 2026-08-17  
Scope: the proposed converse route for the marked roof (M), with

\[
X:=GT^\heartsuit(M)=GT(M),\qquad
A:=A_{\rm ar}:=\operatorname{Im}(Ih_M),\qquad
I_K:=\operatorname{Im}R_{K,M}.
\]

No local GAP or heavy computation was used.  This is a paper/type audit, not
a claim that the present roof has a proved arithmetic image or a proved
non-normality statement.

## Verdict

```text
CONDITIONAL_CONJUGATION_ARGUMENT       = algebraically sound
ARBITRARY-b-TRANSPORT LEMMA             = not a consequence of 2008
A_arith order/non-normality in actual X = UNKNOWN from current certificates
B4-B from this shortcut                 = UNKNOWN
```

The proposed inclusions do imply normality **if their typed antecedent is
actually supplied**.  The antecedent is the load-bearing part: an arbitrary
finite (b\in GT(M)) is only an automorphism of the quotient at (M); the
2008 construction does not automatically pull it back to a refinement.

## 1. What is valid conditionally

Assume the following data for a fixed isolated (K\le M) and every
(b\in X):

1. (I_K=A).
2. There is an isolated (K^b\le M) whose marked transport is certified and
   whose reduction image is
   [
      I_{K^b}=bI_Kb^{-1}=bAb^{-1}.
   ]
3. There is an isolated (L\le K\cap K^b).

For isolated nested objects, the Main Line functor gives

\[
R_{L,M}=R_{K,M}\circ R_{L,K}
          =R_{K^b,M}\circ R_{L,K^b}
\]

(2008 paper, Proposition 3.7, especially text extract
`papers/txt/2008.00066-what-are-gt-shadows.txt:2453-2474,2541-2549`).
Consequently

\[
 I_L\subseteq I_K\cap I_{K^b}=A\cap bAb^{-1}.                 \tag{1}
\]

Arithmetic naturality supplies the opposite inclusion (A\le I_L): the
Ihara coordinate at (M) is the reduction of the coordinate at (L).  This
is written explicitly for the corresponding GT-shadow reduction maps in the
gentle paper, 2405, Remark 1.5 (`papers/txt/2405.11725-nonabelian-quotients-
gt-elementary.txt:295-304`), and is also the coordinate compatibility in the
2008 inverse-limit construction (Theorem 3.8 proof,
`papers/txt/2008.00066-what-are-gt-shadows.txt:2835-2860`).  Hence

\[
 A\le I_L\le A\cap bAb^{-1},
\]

so (A\le bAb^{-1}).  Since (A) and (bAb^{-1}) are finite conjugate
subgroups of (X), they have equal order; therefore

\[
 bAb^{-1}=A.
\]

If this data exists for every (b\in X), then (A\trianglelefteq X).  Notice
the direction: refinement monotonicity is (I_L\subseteq I_K), not the
reverse.  The required (A\subseteq I_L) comes separately from arithmetic
naturality.

The intersection step itself is available once (K^b) is available:
2008 Proposition 3.6 states that the intersection of two isolated objects is
isolated (`papers/txt/2008.00066-what-are-gt-shadows.txt:2406-2443`).

## 2. Why arbitrary finite-(b) transport is not proved

The original B4 paper gives only the following reduction construction.  For
isolated (K\le M), Proposition 3.7 defines (R_{K,M}) by composing the
canonical quotient (P_{K,M}) with an automorphism of the (K)-quotient
(`...2008.00066-what-are-gt-shadows.txt:2453-2474`).  It proves a homomorphism

\[
GT(K)\longrightarrow GT(M),
\]

not a section (GT(M)\to GT(K)), and not an action of (GT(M)) on all
refinements.

In the groupoid, an element of (GT(M)) is a self-shadow of the single
object (M) when (M) is isolated (Definition 3.2,
`...2008.00066-what-are-gt-shadows.txt:2312-2324`).  Groupoid composition is
defined for arrows whose source and target objects match (Proposition 2.14,
`...2008.00066-what-are-gt-shadows.txt:1734-1767`).  An arbitrary self-shadow
at (M) therefore cannot simply be composed with the quotient map belonging
to a different object (K\le M); the latter is not a groupoid arrow

\[
K\longrightarrow M
\]

(its finite indices generally differ).

The exact missing datum is a marked PaB-compatible transport square.  One
convenient formulation is: for every (b\in GT(M)), produce an isolated
(K^b\le M), a marked isomorphism/transport

\[
\widetilde b_K:
  \mathcal{P}aB_{\le4}/\!\sim_K
       \longrightarrow
  \mathcal{P}aB_{\le4}/\!\sim_{K^b},
\]

and prove the exact equality of truncated-operad maps

\[
 P_{K^b,M}\circ\widetilde b_K
   = b\circ P_{K,M}.                                      \tag{T}
\]

The source/target marking, kernel inclusion (K^b\le M), isolatedness, and
the induced equality (I_{K^b}=bI_Kb^{-1}) must all be part of the receipt.
Without (T), “pullback/transport” is only a label, not an operation supplied
by the paper.

The paper’s survival definition makes the circularity explicit.  A shadow at
(N) survives into (K\le N) exactly when it belongs to the image of the
natural reduction map (`...2008.00066-what-are-gt-shadows.txt:3014-3025`), and
Corollary 3.13 says that a shadow is genuine iff it survives into **every**
finite-index refinement (`...2008.00066-what-are-gt-shadows.txt:3026-3030`).
Thus a theorem giving transport for every (b\in GT(M)) over a cofinal
isolated family would already be a substantial all-refinement survival
theorem.  It is not a formal consequence of isolatedness.

The open status is also recorded directly in Question 4.6: the paper asks
whether, for (K\le N), the natural map of charming shadows

\[
GT^\heartsuit(K)\longrightarrow GT^\heartsuit(N)
\]

can fail to be onto (`...2008.00066-what-are-gt-shadows.txt:3574-3577`).
That question is precisely the obstruction to lifting an arbitrary target
shadow through a selected refinement.  Proposition 3.9 only constructs an
isolated PB4 refinement under a PB3 finite-index subgroup; it gives no
equivariance with respect to an arbitrary (b\in GT(M))
(`...2008.00066-what-are-gt-shadows.txt:2563-2605`).

## 3. The non-circular sufficient replacement

A sufficient replacement for (T) is to start with a **genuine** profinite
element \(\widehat b\in\widehat{GT}_{\rm gen}\), let it act on the marked
PaB system, and prove that it sends (K) to an isolated (K^b\le M) while
fixing the roof object (M).  The compatible quotient maps then give (T) by
naturality.  This is legitimate for an already-genuine (b), but it cannot be
used to prove that an arbitrary (b\in GT(M)) is genuine: that is exactly the
survival issue in Corollary 3.13 and the inverse-limit theorem (Theorem 3.8).

The weakest new lemma needed for the proposed shortcut is therefore the
finite, typed version of (T), for every (b\in X) and every isolated (K\le M)
with (I_K=A):

> **TR-(M) (transport lemma).**  There exist (K^b,L) and raw marked
> truncated-operad maps satisfying (T), (K^b\le M), (L\le K\cap K^b),
> and the replayed image equality (I_{K^b}=bI_Kb^{-1}).

TR-(M) is strictly stronger than the existing reduction-functor theorem
and is not present in the current certificates.  If TR-(M) is proved only
for the (b)'s already known to be genuine, it does not establish the desired
normality of (A) in all of (X).

## 4. Can current certificates decide (A\trianglelefteq X)?

No.  The current roof evidence fixes the scalar cardinality pattern and
conditional Goursat quotient, but not the marked arithmetic subgroup or its
conjugation action.  In particular:

* `sol/luna_reply_152_normal_image_shortcut.md:18-40,180-191,217-233`
  records that reduction-image normality, (A)'s order/non-normality, and
  the shortcut are unproved.
* `sol/luna_reply_152_b4_global_b.md:1337-1369` states that the 972/324
  fibre-product count is conditional and does not determine the arithmetic
  subgroup; `:1433-1447` records `B4_GLOBAL_A_OR_B: UNKNOWN`.
* `provenance/CLAIMS.md:80-81` labels the current C-972 evidence
  `cross-checked(scalar cardinality only)` and explicitly excludes shadow
  uniqueness, full typing, and the relevant marked action.

The finite structural models in the normal-image audit show why order data do
not decide this: an index-3 subgroup of a finite fibre product can be normal
or non-normal with the same factor orders and common quotient.  They are
countermodels to the inference, not claims about the actual GT groups.

The smallest non-normality receipt would therefore need the actual marked
finite group (X), an independently constructed arithmetic image set
(A=Ih_M(G_{mathbf Q})) (not just its asserted order), and explicit
(a\in A), (b\in X) with an independently checked membership failure
(bab^{-1}\notin A).  No such marked pair is present in the current roof
receipts.

## 5. What would make this a genuine B proof

Suppose, in addition to TR-(M), one proves the registered dichotomy for
every isolated (K\le M):

\[
 A\le I_K\le X,\qquad [X:A]=3,
\quad\Longrightarrow\quad I_K\in\{A,X\}.
\]

If (A\) is independently proved non-normal in the **actual marked** group
(X), the conditional conjugation argument rules out (I_K=A) for every
isolated (K\le M).  Hence every isolated reduction is onto.  Cofinality of
isolated objects (2008 Corollary 3.5, `...2008.00066-what-are-gt-shadows.txt:
2394-2400`) plus Corollary 3.13 then gives survival of every (b\in X) into
all refinements, and Theorem 3.8 supplies the compatible inverse-limit/genuine
interpretation.  Only with these extra gates would the route reach global
B (and the intended Ihara conclusion).

At present both load-bearing facts—TR-(M) and non-normality of the actual
arithmetic image—are open.  Therefore the correct result of this audit is
`UNKNOWN`, not B.

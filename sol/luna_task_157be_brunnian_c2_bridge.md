# Luna task 157be — B4 pentagon defect / Brunnian–Moore C2 bridge hostile audit

## 0. Role and scope

You are Luna.  This is a bounded mathematical/finite-group audit in support of the
B4-B route.  Do not claim B4-B unless every gate below is proved.  Do not run local
GAP, do not touch git/GHA, and do not inspect the forbidden Desktop plaintext key
file.  Read `docs/対話帳.md` first and obey `AGENTS.md`.

You may read primary PDFs and make temporary page images outside the repository.
Your only persistent output is:

`sol/luna_reply_157be_brunnian_c2_bridge.md`

No implementation is requested in this task.

## 1. Fixed objects and conventions

Work with the exact pure-braid conventions in
`papers/2008.00066-what-are-gt-shadows.pdf`, especially (2.20), (A.5),
(A.16)--(A.19).  For a charming representative `f in [F2,F2]`, with
`F2=<x12,x23><PB3`, define the literal pentagon defect

```
D(f) = f(x13*x23,x34)^(-1)
       * f(x12,x23*x24)^(-1)
       * f(x23,x34)
       * f(x12*x13,x24*x34)
       * f(x12,x23)
```

in PB4, in precisely the multiplication convention of equation (2.64).  Reconcile
this with (2.20), including orientation; do not silently invert or reorder it.

Use Cohen--Wu, *On braid groups and homotopy groups*, arXiv:0904.0783 / GT
Monographs 13 (2008), especially Definition 6.1, Lemma 6.3, Theorem 6.8, and the
explicit naive-cabling map `Theta_n:F_n -> P_{n+1}` from Sections 2--4.  Verify all
used formulas from PDF page images, not text extraction alone.

## 2. Gate A — Brunnian membership

Prove or refute, generator by generator and with the four exact deletion maps,

`D(f) in Brun_4 = intersection_i ker(d_i:PB4->PB3)`

for every `f in [F2,F2]`.  Give the four deleted words and all cancellations.  State
whether the hexagons, `m`, or only `f(x,1)=f(1,y)=1` are used.

## 3. Gate B — special Theta_3 membership

Decide the much stronger statement

`D(f) in Theta_3(F3) intersection Brun_4`.

This must not be inferred from Brunnian membership.  Give exact words for
`Theta_2(y1),Theta_2(y2)` and `Theta_3(y1),Theta_3(y2),Theta_3(y3)` in the paper's
`x_ij` convention, and either:

* give an explicit word `W_f in F3` with `Theta_3(W_f)=D(f)` for a symbolic free
  word `f`, plus a proof; or
* give a rigorous separating quotient/invariant or explicit counterexample.

Audit carefully the tempting argument that `[F2,F2]` lies in `Theta_2(F2)` because
`Theta_2(y1)=c*x12^-1` and `Theta_2(y2)=c*x23^-1`: endpoint cofaces in the GT
pentagon are not automatically simplicial degeneracies.

## 4. Gate C — what Theorem 6.8 actually yields

Only if Gate B passes, identify the exact class

`omega(f) in (Theta_3(F3) cap Brun_4)/(Theta_3(F3) cap d0(QBrun_5)) ~= pi_4(S2) ~= C2`.

Prove the class is well-defined under the representative changes relevant to a fixed
GT-shadow.  Determine its composition/power law for practical GT pairs.  In
particular, decide whether the square of a charming shadow has zero `omega` after
including the nonabelian action and the exact composition formula for `f`.

Do not replace an equality in PB4 by equality modulo the Moore-boundary subgroup.

## 5. Gate D — finite typed lift, the decisive bridge

This is the decisive point.  Decide whether `omega=0` is **equivalent** to the
following finite lifting assertion, or merely necessary:

For every isolated B4 subgroup `K` below a fixed target and every compatible
charming shadow at the coarser target, one may change the representative within its
fixed PB3 coset (and preserve both hexagons, marking, charming/onto conditions) so
that `D(f) in K`.

If sufficient, give the exact filler/correction construction.  It must explain why an
element of `Theta_3(F3) cap d0(QBrun_5)` can be absorbed by an allowed change of the
single PB3 word `f`; membership in a Moore-boundary subgroup by itself is not enough.
If it is not sufficient, isolate the missing quotient/map as an explicit obstruction.

Also audit the discrete-to-finite/profinite passage: Cohen--Wu explicitly poses the
profinite analogue as a question, so no completion theorem may be assumed without a
separate proof.  A finite-quotient argument is acceptable if written independently.

## 6. Gate E — consequence for the 325 route

State exactly one of:

* `PASS_BRUNNIAN_C2_TYPED_LIFT`: Gates A--D prove that a specified power map
  supplies actual typed ML lifts at every cofinal isolated stage; give the exact power
  and the remaining cardinality premise needed for 325; or
* `PARTIAL_BRUNNIAN_C2_ONLY`: identify precisely which earlier gates pass and why
  no typed lift follows; or
* `REFUTED_BRUNNIAN_C2_ROUTE`: give the first false gate and evidence.

If the route passes, connect it explicitly to the already audited prime-index lemma:
`A subset I_K <= X`, `|A|=324`, `[X:A]=3`, and `|I_K|>=325` imply `I_K=X`.
Do not infer 325 from a power-image count unless all counted elements are actual typed
ML(K) lifts reducing to distinct D972 roof elements.

Also audit the potentially stronger subgroup-generation shortcut.  The recorded D972
structure is

`X ~= ((C9 x C9) semidirect C6) x C2`, with diagonal unit action.

If this structure is at the required proof/measurement tier, compute the subgroup
`X^2=<x^2:x in X>` exactly.  The expected order is 243.  Since an arithmetic subgroup
`A` has order 324, divisibility would force `X^2` not to be contained in `A`; hence
actual typed square lifts for every roof would give `X^2 <= I_K`, and together with
`A <= I_K` and `[X:A]=3` would force `I_K=X`, even though the set of squares itself
has fewer than 325 elements.  Verify every implication and do not assume the structural
isomorphism or the typed square-lift premise.

## 7. Sources and reporting discipline

Use only primary mathematical sources for theorem statements.  Record PDF page
numbers and displayed formulas.  Clearly label new derivations.  End the reply with:

1. verdict token from Section 6;
2. a gate table A--E;
3. the strongest theorem actually proved;
4. the first remaining blocker, if any;
5. whether any numerical/computer claim was used (and its verification tier).

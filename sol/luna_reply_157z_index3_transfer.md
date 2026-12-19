# Luna reply 157z — index-three transfer versus the typed A.18 obstruction

Date: 2026-08-18  
Scope: paper-level mathematical audit only. No GAP, implementation, git, or
GHA was used.

## Verdict

```text
INDEX3_TRANSFER_THEOREM = CONDITIONALLY VALID
FULL_TYPED_X_CLASS_FOR_D972 = NOT SUPPLIED
B4-B = UNKNOWN
```

The exact target theorem is the following conditional statement:

> Let X be a finite group, A <= X a subgroup of index 3, and V a left
> F_pX-module. Suppose the complete marked
> A.13--A.18 lifting problem is represented, with all side conditions, by
> an X-equivariant cochain complex whose obstruction class is identified
> with c in H^n(X,V), n=1 or 2. If a compatible arithmetic lift over A
> makes res_A^X(c)=0, then c=0 whenever p != 3. If vanishing of this
> class is equivalent to an admissible
> marked lift, that lift exists at this chief step.

This is a useful conditional chief-absorption lemma, not a B4--B theorem.

## 1. Restriction/corestriction, including non-normal A

For a finite-index subgroup A <= X, restriction is induced by the
inclusion of bar resolutions and is defined without normality:

\[
 \operatorname{res}_A^X:H^n(X,V)\longrightarrow H^n(A,V).
\]

There is also the transfer/corestriction

\[
 \operatorname{cor}_A^X:H^n(A,V)\longrightarrow H^n(X,V).
\]

It is obtained from the finite coset transfer (equivalently, from
restriction to an induced/coinduced module followed by the trace map). A
choice of coset representatives gives a cochain formula, but changing the
representatives changes it by a cochain homotopy. No quotient action of
X/A is required, so A need not be normal.

The transfer--restriction identity is

\[
 \operatorname{cor}_A^X\operatorname{res}_A^X(c)
   =[X:A] c \qquad(c\in H^n(X,V)).                 \tag{1}
\]

The point requiring care for non-normal A is the conjugation appearing
in the coset sum. For u in X, coefficient-identified conjugation on
inhomogeneous cochains is

\[
 (I_u f)(x_1,\ldots,x_n)
 =u\!\cdot f(u^{-1}x_1u,\ldots,u^{-1}x_nu).        \tag{2}
\]

The map v |-> u.v identifies the conjugate coefficient module with V, and
is X-linear after the conjugated action is used. Hence I_u is a cochain map
and its induced map on H^n(X,V) is the identity:
this is the usual inner-automorphism chain homotopy on the bar resolution,
with the coefficient identification included. The coset expansion of
cor res is therefore a sum of [X:A] copies of the same class, proving (1).
This is the part that would be invalid if one silently treated a non-normal
subgroup as if X/A were a
module or a group.

For (m=[X:A]=3), (1) gives

\[
 3c=\operatorname{cor}(\operatorname{res}c).
\]

If p != 3, multiplication by 3 is invertible in F_p. Thus res(c)=0
implies c=0, in either H^1 or H^2. For p=3, transfer gives no such
implication.

This theorem assumes all of the following: X is an actual group (not only a
list of 972 candidate words), A is an actual subgroup of index three, V is
an actual F_pX-module, and the obstruction is a
class in ordinary group cohomology with restriction equal to the arithmetic
restriction. It does not apply to a product of unrelated residual spaces.

## 2. Class zero is not residual-cochain zero

Let b in Z^n(X,V) be a selected residual cochain. The arithmetic claim
needed for transfer is not merely that each A.18 word can be made zero in
some separately chosen coordinates. It is

\[
 \operatorname{res}b=d u_A
 \quad\text{for one compatible }u_A,
\]

so that res([b])=0 in H^n(A,V). Transfer then proves [b]=0, not b=0 as a
chosen cochain. A global gauge correction u
with (b=du) must still be extracted in the full deformation complex, and
the corrected marked generators, cofaces, and representatives must be
replayed. If the local arithmetic lifts have no common cochain/gauge or do
not satisfy the syzygies, the premise res([b])=0 has not
been established.

## 3. Does the present B4 problem supply H^n(X,V)?

Not on the current record. The closest honest first-order object has

\[
 C^2_{m rel}=V_{3,14}\oplus V_{3,15}\oplus V_4,
\]

where the first two terms are the two PB3 hexagon fibers and V_4 is the
PB4 pentagon fiber. The five A.18 cofaces must induce maps on these fibers,
which requires both phi_i(H_3) subset H_4 and phi_i(K_3) subset K_4 for
every i=1,...,5. The literal five-factor
pentagon derivative cannot be replaced by an order-five norm without a
separate rho identity. These points are recorded in
`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-171`.

A genuine complex would have, at minimum,

\[
 C^0_{\rm gauge}\to C^1_{\rm gen}
 \xrightarrow{d_1} C^2_{\rm rel}
 \xrightarrow{d_2} C^3_{\rm syzygy},
\]

with the A.13--A.15 relation cells, all five coface compatibility cells,
and all identities among relations. Only after d_2 d_1=0 and d_2 omega=0 is
there a cohomology class. The prior audit explicitly concludes that the
residual triple is not yet an H^2 class
(`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:173-213`).

To identify that typed complex with ordinary H^n(X,V), one additionally
needs an X-action preserving every fiber, coface, marking, and syzygy,
plus an equivariant comparison/quasi-isomorphism. The comparison must make
class-zero equivalent to a correction that still satisfies onto-ness,
charming/heart, marking, representative independence, and source/object
conditions. It must also commute with reduction through the cofinal isolated
family and base-change/intersection maps. None of these data is supplied by
the 972 cardinality receipt. The chief audit likewise says that separate
coprime norm solvability does not provide a common correction or contraction
(`sol/luna_reply_152_b4_chief_obstruction_v2.md:69-127`).

Even the hypotheses X has order 972 and A has index 3 remain
putative finite-roof data in the global audit; they do not prove all-refinement
survival or a profinite lift
(`sol/luna_reply_152_b4_global_proof_v1.md:28-47,190-238`).

## 4. Countermodel to the index/data shortcut

Take X=C_3, A=1, and let a source map I_K -> X have image A. Then
A <= image(I_K) and [X:A]=3, but the map is not onto X. Thus these
inclusions and the index do not establish
onto-ness or a lifting property.

For the cohomological part, take V=F_3 with trivial action.
Then

\[
 H^1(C_3,\mathbf F_3)\cong\mathbf F_3,
 \qquad H^1(1,\mathbf F_3)=0.
\]

A nonzero class restricts to zero, exactly showing why p=3 is not absorbed.
Conversely, for p != 3, positive-degree cohomology of C_3 with coefficients
in an F_pC_3-module vanishes by coprime
averaging; the index data themselves therefore do not even produce a
nonzero obstruction class. The model is not a claim about the actual D972
roof; it separates the logical implications that index and containment alone
cannot supply.

## 5. Strongest conditional chief absorption

Assume the full typed comparison in the theorem target exists and class zero
is equivalent to an admissible corrected lift. Then every elementary-abelian
chief obstruction in characteristic

\[
 p\in\{2,5\}\cup\{p>3\}
\]

is absorbed by the index-three transfer argument. In particular this is
stronger than the older (p\nmid30) *separate norm* statement: it includes
characteristic (2) and (5), and all primes larger than (5), because the
only scalar inverted here is the index (3). Characteristic (3) remains
unresolved; transfer is zero there and a genuine typed module/class argument
is still required.

For a nonabelian centerless chief factor S^t, there is no additive F_pX
module and no ordinary H^1/H^2 transfer theorem of this form. The outer
action X -> Out(S^t), together with Z(S^t)=1, can remove central ambiguity
and make a specified lift of an
outer action unique up to the controlled inner ambiguity. It does not produce
existence of a compatible lift, a nonlinear restriction/corestriction
identity, or a splitting of an extension. The required replacement is a
pointed nonabelian obstruction/transport theorem for the three relation
fibers and all five cofaces, with the same marked and onto/charming gates.

## 6. Comparison with the prior shortcuts

The 152 joint-cocycle/chief audits correctly identify the missing typed
complex: separate order-2, order-3, and pentagon averages do not imply that
the residual triple lies in one common image. The 152 global audit makes the
same issue terminal: finite roof all-pass is not all-refinement survival.

The 157w fixed-class power shortcut is conditional on a full typed class and
on its being fixed by the shadow action (for example by a chain homotopy or
inner/gauge naturality). If those hypotheses are present, index-three
transfer is algebraically stronger for elementary factors: it needs no fixed
class under a chosen power and kills every characteristic (p\neq3). It is
not stronger as an available D972 proof, because it requires the same missing
full typed class/comparison, plus an authenticated arithmetic subgroup of
index three and a compatible restriction statement. The index-3 arithmetic
transport audit records that arbitrary finite-shadow transport to refinements,
and the actual arithmetic image/order, are still UNKNOWN
(`sol/luna_reply_152_b4_ar_transport_audit_v1.md:1-18,69-127,190-238`).

Therefore the correct terminal label is:

```text
CONDITIONAL: INDEX3_TYPED_TRANSFER_CHIEF_ABSORPTION
UNRESOLVED: typed comparison, arithmetic restriction, p=3, S^t, and
            cofinal/base-change side conditions
B4-B: UNKNOWN
```

# Direct F6/158: exact implication and the missing lift theorem

## Verdict

The exact six-generator/158-relator calculation is not, by itself, a
finite-word or profinite GT lift and cannot be a terminal B4-B proof. At
most it proves one relation in one fixed quotient. The quotient must first
be identified with the semantic B4 quotient, and the row must separately
pass the two hexagon and onto gates. The direction needed for B4-B is the
opposite one: survival through every finer B4-normal refinement. No such
correction-lifting theorem is currently available.

The safe status of an exact all-pass is:

~~~text
LOCAL_U158_PENTAGON_ONLY
GLOBAL_GT_SURVIVAL_UNKNOWN
~~~

It is not B4-B, genuine, or Ihara-surjective.

For the present receipts, the semantic hypotheses are not all closed, so
even the conditional local label is not emitted: the producer/checker
correctly remains `UNKNOWN_TYPED_BUNDLE`.

## What the fixed presentation can prove

Use these types. Let G = K(0,5) = PB4/Z and F = F2 = <x,y>. Let C_M be
the marked F2-kernel induced by the PB3 object M = K^(9) intersect N_S4.
Let phi_1,...,phi_5 be the five A.18 coface maps and define

~~~text
L_M = normal_closure_G(phi_i(C_M) : 1 <= i <= 5)
U_M = G / L_M
~~~

L_M is the B4/PB4 object. M itself is only the PB3 marked kernel and
must not be labelled B4-stable.

For f in [F,F], the unconditional form of the pentagon is

~~~text
Dtilde(f) = f(x45,x34)^(-1) f(x12,x15)^(-1)
             f(x23,x34) f(x45,x51) f(x12,x23).
~~~

PENT-FORM' proves, for the correctly typed quotient,

~~~text
(2.20) modulo L_M  <=>  Dtilde(f) = 1 in U_M.
~~~

If condition (I) is independently replayed, Dtilde(f) equals the
reverse-rho five-factor norm. Thus an exact identity in the 158
presentation has the following conditional force:

* the 158 presentation is proved equal to G/L_M;
* the row data (m,f) satisfy (2.18) and (2.19) in the marked PB3 quotient;
* the five coface maps, representative independence, and marked onto
  conditions are proved; and
* L_M is a finite-index B4-normal kernel.

Under all four hypotheses, the row is a finite GT-pair, and with onto it
is a finite GT-shadow at this one target. The word f in F2 is already a
finite word; the norm identity does not create a new word. If the quotient
is not proved finite, the conclusion is only a GT-pair relation in the
presented quotient, not a finite GT-shadow.

The fixed identity does not prove Dtilde(f) = 1 in G, in unquotiented PB4,
or in every finite quotient of G. It proves only Dtilde(f) in L_M.

## Why a finer refinement is a different problem

For a finer B4-normal kernel K <= L_M, put U_K = G/K. There is a
surjection U_K -> U_M because K <= L_M. Consequently

~~~text
Dtilde(f) = 1 in U_M  <=>  Dtilde(f) belongs to L_M
~~~

does not imply Dtilde(f) belongs to K or is identity in U_K. The one-way
obstruction direction is useful: a nonidentity in a semantically typed
finite U_M remains nonidentity in every such covering U_K. The converse
is false. For example, G = Z, L_M = 2Z, K = 6Z, and defect 2 already give
identity in G/L_M but not in G/K.

Survival permits a different representative at K, not just the old f.
Therefore even testing the old word at one finer quotient would not by
itself prove failure of survival; all permitted corrections must be tested.
Definition 3.12 and Corollary 3.13 quantify over every K in
NFI_PB4(B4) with K <= M. One local all-pass cannot discharge this
universal quantifier or manufacture a compatible inverse-limit family in
the profinite GT group.

## A.18 and the rho norm

The actual five substitutions are:

~~~text
123       : (x12, x23)
234       : (x23, x34)
12,3,4    : (x13*x23, x34)
1,23,4    : (x12*x13, x24*x34)
1,2,34    : (x12, x23*x24)
~~~

Their product is

~~~text
D_B4(f) = (phi_1,2,34(f) * phi_12,3,4(f))^(-1)
         * phi_234(f) * phi_1,23,4(f) * phi_123(f),
~~~

which is paper equation (2.20). The reverse-rho norm may replace this
product only after the word-level A.18 substitutions and condition (I)
have both been replayed. A comment that the five cofaces are a rho orbit
is not a proof of that identification.

The current typed producer attempts the right row-level separation: its
A.18 candidate rows are at
search/d972_b4_typed_bundle_v2.g:379-417, and its unconditional Dtilde
rows are at :454-501. The same producer records the named M intersection,
complete fibers, and B4/S4 core as blockers at :535-545, and emits
UNKNOWN_TYPED_BUNDLE at :578-602. The independent checker treats
Dtilde/norm equality as local K05 evidence at
search/check_d972_b4_typed_bundle_v2.py:652-676 and emits
global_survival=UNKNOWN at :705-725. These are the correct type
boundaries. The older universal construction at
search/d972_b4_universal_v2.g:143-162 builds the canonical relator family
and rho closure; its comment cannot replace a semantic normal-closure and
equality certificate.

## The correction-lifting equation

Let r_M = [(m,f)] be a local row and K <= L_M a finer target. A candidate
surviving representative has the form

~~~text
f_K = f*c,  c in C_M
m_K = m + t*N_ord(K)
~~~

with the evident congruence to m at M. The correction c may be nontrivial
modulo C_K = C_M intersect K. It must solve simultaneously

~~~text
H1(m_K,f_K) = 1       in the PB3/K quotient
H2(m_K,f_K) = 1       in the PB3/K quotient
Dtilde(f_K) = 1        in U_K
~~~

plus the two onto/settled requirements. H1 and H2 are the two hexagons
(2.18) and (2.19). The local 158 calculation says only that the residual
triple lies in the kernel of U_K -> U_M.

For one finite chief extension

~~~text
1 -> V -> E -> E0 -> 1
~~~

choose arbitrary lifts (m~,f~) of a solved base pair in E0. The raw
residuals are

~~~text
(h1,h2,omega) = (H1(m~,f~), H2(m~,f~), Dtilde(f~)) in V^3,

omega = f~(x45,x34)^(-1) f~(x12,x15)^(-1)
        f~(x23,x34) f~(x45,x51) f~(x12,x23).
~~~

The actual lift question is the nonabelian equation

~~~text
E_(m~,f~)(c,t) = (h1^(-1), h2^(-1), omega^(-1)),
~~~

where E evaluates the three equations after the permitted corrections
f -> f*c and m -> m + t*N_ord. For an abelian chief factor V this is an
affine module equation d_(m~,f~)(c,t) = -(h1,h2,omega). Its obstruction
is the right-hand side in coker(d), with the appropriate twisted
Q-module action. For a nonabelian characteristically-simple V this is a
twisted pointed-set equation, not an automatic H2-vanishing statement.

There is one useful limited solvability lemma. If V is central, every
coface acts identically on an allowed correction v in V, and the correction
has no hexagon side effect, then

~~~text
Dtilde(f~*v) = v * Dtilde(f~).
~~~

The coefficient is -1-1+1+1+1 = 1, so v = omega^(-1) kills the
pentagon residual. In a general abelian chief factor the pentagon linear
part is

~~~text
d5(v) = -alpha45(v) - alpha12(v) + alpha23(v)
        + alpha51(v) + alpha123(v),
~~~

with the base-pair twists included in the alpha maps. Surjectivity of d5,
and simultaneous solvability of both hexagon components, is a sufficient
one-step criterion. The current Q0/M data provide neither these module
maps nor their cokernels. In particular p not dividing 30 alone does not
imply this criterion: Schur-Zassenhaus or averaging applies only after
the exact action and coprime extension hypotheses are established, and it
does not settle p = 2, 3, 5 or nonabelian chief factors.

## The precise theorem still needed for B4-B

The weakest clean replacement for the missing global argument is this
cofinal correction-lifting theorem.

> **CLT.** Let N_M be a proved finite-index B4-normal target obtained from
> the PB3 M by the five A.18 cofaces and the required core. Let C be a
> cofinal directed family of isolated K <= N_M. For every one of the 972
> rows r, let Y_K(r) be the finite set of settled GT-shadows at K reducing
> to r. If every Y_K(r) is nonempty and every transition
> Y_K1(r) -> Y_K2(r), for K1 <= K2, is surjective (equivalently, the
> finite fibers have the needed finite-intersection property), then the
> inverse limit over C is nonempty. Corollary 3.13 then makes r genuine.
> Applying this to all 972 rows gives the global B4-B conclusion.

The chief-factor formulation is equivalent: prove that the affine or
nonabelian correction equation is solvable at every finite chief step and
that the solution maps are onto. Neither formulation follows from an
identity in U_M, and neither is present in the current 158 receipt.

## Exact classification

* Conditional on the semantic gates, an exact run can prove one
  fixed-quotient pentagon relation, and possibly a local finite GT-pair or
  shadow if the quotient is proved finite and all hexagon/onto gates are
  raw-certified.
* It does not prove a word satisfying the equations in full PB4, a lift
  through an arbitrary finer B4-normal kernel, a compatible profinite
  family, genuine survival, global B4-B, or an Ihara conclusion.
* A nonidentity Dtilde in a semantically identified finite quotient can be
  a finite obstruction certificate. If the exact presentation is
  infinite, a separate finite quotient witness is needed.
* Current status is UNKNOWN for the global theorem. No local GAP or
  production computation was run for this audit.

Primary anchors are
docs/notes/b4_direct_adjudication_feasibility_v1_2.md:139-173,194;
papers/txt/2008.00066-what-are-gt-shadows.txt:925-929,1316-1345,2012-2025,3022-3029;
and docs/week1-定義ノート.md:173-179.

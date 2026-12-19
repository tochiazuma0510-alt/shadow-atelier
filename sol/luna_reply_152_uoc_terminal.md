# B4 UOC terminal audit: fixed 6/158 pentagon does not imply all isolated lifts

## Verdict

Even after granting the semantic gates that are still missing in the current D972
code, the implication

  all exact 6/158 reverse-rho norms are 1 in U_M
  => every isolated B4-normal refinement K <= M has a compatible lift

does not follow from the operadic/coface construction. The exact universal
presentation proves a relation in one finite target quotient. A compatible lift is
an element of an inverse system of truncated-operad automorphisms. The missing
statement is precisely a reduction-fiber surjectivity/cofinality theorem.

This is not merely a computational caveat. The direction of the quotient maps is
opposite to the desired lift, and the source paper explicitly leaves the relevant
surjectivity question open in the nonabelian charming setting. The correct result
is therefore a conditional UOC theorem below, together with a precise algebraic
countermodel to the invalid implication. The D972 global B conclusion remains
UNKNOWN.

## 1. Typed objects and arrows

Let G denote the exact K(0,5) six-generator group (before the coface quotient).
For a typed target N in NFI_PB4(B4), let C_N be the marked PB3 relation subgroup
obtained from the five A.18 coface maps, and let

  L_N = normal closure in G of the five coface images of C_N,
  U_N = G/L_N.

This notation is semantic: it is valid only after the A.18 maps, the marked
generator map, and the equality of the finite target kernel with N have been
replayed. The current universal script instead constructs the canonical rho orbit
presentation in search/d972_b4_universal_v2.g:131-160 and evaluates the reverse-rho
word at :215-224. The earlier semantic audit records that the raw A.18 maps and
kernel equality are not yet replayed (sol/luna_reply_152_b4_158_pentagon_semantics.md:
115-165, 179-225).

For K <= M, the coface relation subgroup is smaller:

  C_K <= C_M,       L_K <= L_M,
  q_KM : U_K=G/L_K -> U_M=G/L_M.

The arrow q_KM is the only map forced by the quotient construction. There is no
map U_M -> U_K, and no section of q_KM is supplied by a van Kampen/IdRel proof.
Consequently, if a typed norm defect delta satisfies

  delta in L_M,

then delta=1 in U_M. This says nothing about delta in L_K. Identity in U_K would
require the stronger condition delta in L_K. Thus the finite universal presentation
has a local quotient universal property, not a lifting universal property.

The distinction also applies to the marked pair. A point in GT^heart(M) is a class

  (m mod N_ord(M), f mod N_F2(M)).

A lift to K is not required to use the same word f. Definition 3.12 instead asks
for some (m_K,f_K) in GT^heart(K) whose reduction is the given class. A relation
for one representative f in U_M cannot manufacture f_K, nor its two hexagons,
charming condition, onto condition, and source-settlement.

## 2. What the paper actually proves

The 2008 paper gives the following exact chain of definitions and theorems.

* The introduction defines GT(N) by finite versions of the two hexagons, the
  pentagon, and technical conditions (papers/txt/2008.00066-what-are-gt-shadows.txt:
  321-360). A genuine shadow is one induced by a single element of the profinite
  GT through the commutative diagram there; it is not defined by one finite
  presentation relation.
* Definition 2.19 (txt:2012-2025) defines charming separately from genuine. In
  particular, the pentagon relation is only one ingredient of a charming target.
* For K <= N, Definition 3.12 defines survival as membership in the image of the
  reduction map GT^heart(K) -> GT^heart(N) (txt:3014-3025).
* Corollary 3.13 then states the exact criterion

    r in GT^heart(N) is genuine
    iff r survives into every K in NFI_PB4(B4) with K <= N

  (txt:3022-3030).
* The isolated subposet is cofinal (Corollary 3.5, txt:2394-2400), and its
  Main Line functor ML is defined by the canonical reduction of finite truncated
  operads (Proposition 3.7, txt:2445-2560). Theorem 3.8 identifies the profinite
  GT with the inverse limit of this functor, not with any one finite U_N
  (txt:2641-2683, 2778-3005).

This makes the type mismatch explicit:

  Dtilde=1 in U_M         is an equation in one target quotient;
  genuine at M             is a compatible point of lim_K ML(K).

The former is a necessary local equation after the semantic bridge. The latter is
the global object required by Corollary 3.13.

The source also gives a direct warning against promoting pentagon alone. Section
4.2 records many finite fake GT-shadows: for the Philadelphia target N^(19),
72 shadows exist and only 12 are charming, so at least 60 are fake by
Proposition 2.20 (txt:3482-3490). Section 4.3 records 216 pentagon solutions at
N^(19), but only 36 admit an m satisfying the unit and hexagon conditions
(txt:3508-3539). These are not a D972 counterexample because the non-charming
points are already excluded from GT^heart. They do prove that a pentagon-only
equation cannot imply the typed GT-shadow conditions.

For the stronger charming statement, the paper explicitly asks Question 4.6:
whether there exist K <= N for which GT^heart(K) -> GT^heart(N) is not onto,
equivalently a charming fake shadow (txt:3570-3583). The authors had not found
one. Therefore a D972-specific theorem asserting all such maps are onto would
solve a genuine open phenomenon for that target; it is not a formal consequence
of the 158 relators.

## 3. The strongest valid conditional UOC theorem

Assume the following semantic premises for a fixed D972 row r.

1. M is in NFI_PB4(B4), its five A.18 coface maps and marked F2 target are exact,
   and the 6/158 presentation is exactly U_M.
2. r is a typed element of GT^heart(M), not merely a word whose reverse-rho norm
   is 1. Thus both hexagons, the commutator/unit condition, onto, and the
   representative-independence gates have been replayed.
3. Let I_M be the isolated K in NFI_PB4(B4) with K <= M. I_M is directed and
   cofinal below M by the paper's isolated-cofinal theorem.
4. For every H <= K in I_M, define

     X_r(K) = {s in GT^heart(K) : R_KM(s)=r}.

   The transition maps R_HK restrict to maps X_r(H) -> X_r(K), and every such
   transition is well-defined and onto.

Then r is genuine.

Proof. Each X_r(K) is finite because K is isolated. The onto transitions form a
cofiltered inverse system of nonempty finite sets. The finite-intersection property
in the product of the X_r(K), or equivalently the finite-branching compactness
argument, gives a compatible element (s_K)_K in lim_I_M X_r(K). For an arbitrary
finite-index B4-normal L <= M, choose K in I_M with K <= L. Reduce s_K to L.
If K' <= L is another choice, directedness supplies H <= K,K'; compatibility at H
shows that the two reductions agree. Hence r survives into every L <= M. Corollary
3.13 gives genuineness. ∎

The onto premise can be replaced by an explicitly constructed compatible branch,
but it cannot be replaced by separate nonempty finite-level ledgers. A minimal
finite-set warning is:

  X_r(M)={a,b},  X_r(K)={a'},  R_KM(a')=a.

Both levels are nonempty, but b has no lift. With a descending chain, the same
phenomenon is a branch that dies at a finite level. Compactness only gives a point
after the compatible finite-intersection/onto condition has been established.

For isolated targets, a sufficient target-level formulation is

  R_HK : GT^heart(H) -> GT^heart(K) is onto
  for every isolated H <= K <= M.

It implies onto on each X_r(K): lift an element of X_r(K), then naturality gives
reduction r at M. This is exactly the type of theorem that would close UOC. The
current 6/158 norm ledger proves none of these maps.

## 4. Precise quotient countermodel to the proposed implication

The following is not claimed to be an actual PaB quotient; it is a precise model
of the algebraic data used by the proposed implication and shows why those data
are insufficient. Let

  G=<z> = Z,
  L_M=2Z,
  L_K=6Z,
  delta=z^2.

Label the one nontrivial relation as the first of five coface images and make the
other four coface images trivial. Then

  U_M=G/L_M is C2,       U_K=G/L_K is C6,
  delta=1 in U_M,        delta not=1 in U_K,
  U_K -> U_M is reduction modulo 2.

This obeys the exact normal-closure inclusion used by the 6/158 construction and
has the same arrow direction. It refutes the inference from a finite coface norm
identity to a lift through a finer quotient. To turn it into an actual B4 theorem,
one would need an additional PaB-specific assertion excluding this pattern for all
chief kernels; that assertion is precisely the missing UOC/absorption theorem.

The same obstruction can be stated without the toy group. For an actual K <= M,
the quotient map has kernel L_M/L_K. A row can satisfy

  delta in L_M but delta not in L_K.

The defect is then invisible at M and nonzero at K. The fact that a K lift may use
a different f_K does not repair this: existence of such an f_K is an extra fiber
condition, not a consequence of delta in L_M.

## 5. Current D972 6/158 construction does not supply UOC

Even before the abstract obstruction, the current implementation has a semantic
gap. `search/d972_b4_universal_v2.g:131-160` constructs the canonical six-generator
presentation and a rho orbit of relators; `:215-224` evaluates reverse-rho norms.
It does not enumerate target refinements K, construct the maps R_HK, or retain a
source/target operadic isomorphism for each K. The finite D972 worker's settled/onto
checks are fixed-cell measurements, not a family theorem (see the prior semantic
audit at `sol/luna_reply_152_b4_158_pentagon_semantics.md:85-165`).

Thus there are two independent gates:

  local semantic gate:
    exact U_code = U_M and Dtilde = reverse-rho norm for each eligible row;
  global UOC gate:
    compatible nonempty fibers and onto transitions for all isolated K <= M.

Passing the first gate does not establish the second. A proof-producing IdRel log
would strengthen the first gate by proving delta in L_M; it would not produce the
maps R_HK or a compatible family in the inverse limit.

## 6. Smallest additional premise and terminal classification

The smallest robust premise that turns exact 158 all-pass into terminal B is:

  UOC(M, r):
  M is typed NFI_PB4(B4), r is typed in GT^heart(M), and for the isolated cofinal
  family I_M every transition X_r(H) -> X_r(K), H <= K, is well-defined and onto.

For all 972 rows, require UOC(M,r) row by row, or prove one uniform UOC theorem
for the whole marked row universe. Then the conditional theorem in Section 3 gives
all 972 genuine shadows and a B4-B terminal proof.

Conversely, a finite K with an independently replayed empty fiber X_r(K)=empty is
an A-side non-lift witness once the row and target typing are certified. A nonidentity
norm in U_M is also an A candidate only after proving the semantic bridge and
producing a finite quotient/core certificate. Neither local all-pass nor a finite
number of all-pass refinements is B.

### Final status

  exact fixed-U_M pentagon identities -> local M relation only;
  UOC + compatible onto fibers -> B4-B;
  empty typed fiber or fixed-U_M nonidentity -> A route after semantic gates;
  current D972 assets -> UOC missing, result UNKNOWN.

No local GAP or heavy computation was used.

# Relative cofinality audit for `G=PB4`, `C=C_M`

Date: 2026-08-17  
Scope: paper-level group theory only. No local GAP, implementation, or GHA
was used.

## Executive verdict

The proposed relative-cofinality assertion is **false in general**, and the
usual cofinality of finite-index fully invariant subgroups does not prove it.
The exact finite obstruction is:

> Let `N normal in G` be finite-index with `N <= C`, where `C normal in G`.
> Put `H = G/N` and `A = C/N`. A normal finite-index `W` satisfying
> `C intersect W <= N` and `C W = G` exists if and only if `A` is a normal
> direct factor of `H`: `H = A x D` for some normal `D`.

For fully invariant `W`, this direct-factor condition remains necessary and
needs an additional endomorphism-stable lift condition. Thus the relative
statement needs a direct-product/splitting theorem at every finite
refinement; it is not a consequence of residual finiteness, finite
generation, or ordinary fully-invariant cofinality.

This gives the negative answer to the general question. For the specific
`C_M`, the proper finite test is not merely whether the common quotient is
trivial, but whether `C_M/N` is a typed direct factor of `PB4/N`. A nontrivial
outer action on a finite abelian section, or an indecomposable central chief
extension, is an immediate `PB4/C_M` obstruction. This report does not claim
that one such finite obstruction has already been measured for D972.

## 1. Ordinary fully-invariant cofinality is the wrong statement

For a finitely generated group `G`, finite-index fully invariant subgroups are
cofinal among finite-index normal subgroups. If `K normal in G` has finite
index and `Q=G/K`, define

    U_K = intersection over all homomorphisms phi:G -> Q of ker(phi).

There are finitely many maps `G -> Q`, since `G` is finitely generated. The
identity quotient is among them, so `U_K <= K`. If `a` is an endomorphism of
`G` and `u in U_K`, then `phi(a(u))=1` for every `phi`, because `phi o a` is
again one of the maps in the intersection. Hence `a(U_K) <= U_K`.

Applying this with `K=N` gives `U_N <= N <= C`, and therefore

    C U_N = C,

unless `C=G`. The standard cofinal construction gives the opposite of the
second requirement in the proposed relative statement. Enlarging `U_N` so
that it surjects onto `G/C` is a complement/lifting problem, not a cofinality
argument.

The primary GT-shadow literature has a different cofinality statement. It
defines the typed poset
`NFI_PB4(B4) = {K normal in B4 : [B4:K] finite and K <= PB4}` and proves that
isolated objects are coinitial (Corollary 3.5). This finds a smaller typed
window; it does not produce a subgroup transverse to a fixed `C_M`, and does
not assert a direct-factor decomposition. See
`papers/txt/2106.06645-gt-shadows-childs-drawings.txt` (definition on pp. 3--6
and Corollary 3.5 on p. 30), and the A.18/coface construction in
`papers/txt/2008.00066-what-are-gt-shadows.txt`.

## 2. Exact finite quotient lemma

Assume `C,N,W` are normal in `G`, `N <= C`, and `N` is finite-index. Write
`q:G -> H=G/N`, `A=q(C)=C/N`, and `D=q(W)=WN/N`. Since `N <= C`,

    A intersect D = (C intersect WN)/N,
    A D = C W N/N = C W/N.

For the first identity, if `c in C intersect WN`, write `c=w n` with
`w in W` and `n in N`. Since `c,n in C`, also `w in C`; thus the intersection
is trivial exactly when `C intersect W <= N`. Consequently the two relative
conditions are equivalent to

    A intersect D = 1,       A D = H.                 (2.1)

Both `A` and `D` are normal. Therefore
`[A,D] <= A intersect D = 1`, and (2.1) is exactly

    H = A x D.                                      (2.2)

Conversely, if `H=A x D` with `D` normal, the preimage `W=q^{-1}(D)`
satisfies the two relative conditions. This proves the lemma.

The point is structural: `C W=G` forces a normal complement after passing to
`G/N`; it is not only a generation condition.

The argument uses the typed normality of the `B4`-NFI poset. If `N` is merely
a subgroup of `PB4` and not normal in `B4` (hence not normal in `PB4`), the
quotient/direct-factor reduction is unavailable.

## 3. Minimal counterexample and the PB4 obstruction

The smallest counterexample is

    G=Z,  C=2Z,  N=4Z.

Then `G/N=C4` and `C/N=2Z/4Z=C2`. `C4` has no direct factor `C2`, so the
lemma forbids every `W` with `C intersect W <= 4Z` and `C+W=Z`. Directly,
`C+W=Z` forces `W=mZ` with `m` odd, while
`C intersect W=2mZ` is not contained in `4Z`.

The exact `PB4/C_M` version is finite and typed. For every candidate
`B4`-normal refinement `N <= C_M`, form

    H_N = PB4/N,       A_N = C_M/N.

If `A_N` is not a normal direct factor of `H_N`, then no finite-index
`PB4`-normal, `B4`-normal, or fully invariant `W` can satisfy the relative
conditions. This is the direct analogue of `C2 <= C4`.

Useful fail-fast certificates for failure of direct-factority are:

* a central/indecomposable `C_(p^2)` section in which the image of `A_N` is
  the unique subgroup `p C_(p^2)`;
* a nontrivial outer conjugation action on an abelian `A_N` (in a direct
  product `H_N=A_N x D`, both factors commute, so `H_N` centralizes `A_N`);
* when `A_N` itself is a nontrivial minimal normal elementary-abelian
  subgroup contained in the Frattini subgroup of `H_N`, it has no complement;
  the `minimal` and `whole A_N` qualifications are essential; or
* a non-split/non-direct extension. Schur--Zassenhaus can give a complement
  under coprime hypotheses, but does not force it to centralize `A_N` and
  hence does not prove a direct product.

A direct finite PB4 action test is obtained from

    N_p = [C_M,C_M] C_M^p.                         (3.1)

Under the intended typed premise that `C_M` is finite-index and `B4`-normal,
this is finite-index and `B4`-normal because `C_M` is finitely generated. The
section `A_{N_p}=C_M/N_p` is elementary abelian. If the
finite conjugation action

    PB4/N_p -> Out(C_M/N_p) = GL(C_M/N_p)

is nontrivial, direct-factority is impossible immediately. If it is trivial,
the finite extension still has to be tested for a central/non-split
obstruction; trivial action alone is insufficient (the `C4/C2` model is
already central). This is an obstruction native to `PB4/C_M`, not just an
abstract `Z` analogy. It is a test prescription, not a claim that D972 has
already measured a particular prime `p`.

The D972 roof `M=K^(9) intersect N_S4` does not remove these possibilities.
The A.18 source establishes typed cofaces and inverse-image kernels, not
direct-product splittings for all lower `PB4` chief factors. The selected
pure quotient `Q0=G9 x PSL(2,8)` therefore cannot serve as a universal list
of lower refinements.

In particular, the sentence “a 7-adic verbal `W` has `C_M W=PB4` because the
common quotient is trivial” is an additional finite-quotient claim, not a
formal consequence of the displayed factors of `Q0`. Even if `G9` has no
7-quotient and `PSL(2,8)` is perfect, `PB4/C_M` is a marked subdirect object
inside a product of such factors; a subgroup of a product can have a
7-subgroup and a 7-quotient. The common quotient must be computed/proved for
the actual `PB4/C_M` map. And even if `C_M W=PB4` is proved, the direct-factor
condition above is still required for `C_M intersect W <= N`.

## 4. `B4`-normal versus fully invariant `W`

For a `B4`-normal `W`, the complement `D` in (2.2) must additionally be
stable under the `B4` action on `PB4/N`:

    H_N = A_N x D,   D normal in H_N,   D is B4-stable.       (4.1)

For the fully invariant version, assume first that `N` itself is fully
invariant, so endomorphisms descend to `H_N`. The canonical preimage
`W=q^{-1}(D)` is fully invariant exactly when

    phi_bar(D) <= D for every induced endomorphism phi_bar of H_N. (4.2)

If `N` is only `B4`-normal, endomorphisms need not descend to `H_N`; (4.2)
cannot even be stated without an additional invariant-kernel hypothesis.
One must construct a fully invariant lift directly, which ordinary
cofinality does not provide.

The exact replacement theorem needed by the B4-B route is therefore:

> For every typed `B4`-normal `N <= C_M`, `C_M/N` is a `B4`-stable normal
> direct factor of `PB4/N`, and the complements admit a directed,
> endomorphism-stable choice.

This is strictly stronger than isolated cofinality and remains unproved for
the D972 roof.

## 5. Nontrivial common quotient and compatible non-identity action

For normal `C,W`, put `A=G/(CW)`. The correct quotient formula is the fiber
product

    G/(C intersect W) ~= (G/C) x_A (G/W),             (5.1)

not the full direct product unless `A=1`. If `alpha_C` is the roof action on
`G/C` and `alpha_W` is the action at the `W` level, they paste to (5.1) iff

    alpha_C restricted to A = alpha_W restricted to A.        (5.2)

Thus:

* If the `W` level is the identity, the roof action must itself be identity
  on `A`.
* If `A=C2` as an unmarked abstract group, `Aut(C2)=1`, so ordinary group
  automorphism compatibility is automatic. Marked generators, affine
  translations, and all A.18 cofaces still require separate checking;
  `Aut(C2)=1` is not a marked-operad theorem.
* If `A=C_q` with `q>2`, a cyclotomic roof action typically acts by
  `u=2m+1 mod q`. Identity at `W` requires `u=1 mod q`, not merely that
  `u` be a unit. For `q=3`, this restricts to `m=0 mod 3` and cannot cover
  all charming roof residues.
* A non-identity `W` action can repair compatibility only if the `W` level
  realizes the same action on `A`, with marked and reduction coherence. This
  is an action-lifting theorem, not a consequence of `CW=G`.

So a common `C2` quotient may be harmless at the unmarked group level, but it
does not validate identity-pasting in the typed GT-shadow problem. For odd
common quotients, the cyclotomic action is an immediate restriction.

## 6. Consequences for survival, compactness, and B4-B

If, for every typed refinement `N <= C_M`, one had a `W_N` satisfying the
relative conditions and all A.18/onto/charming requirements, then a roof
shadow at `C_M` and the identity at `W_N` would define a finite lift at
`C_M intersect W_N`; reduction would give a lift at `N`.

That still would not prove a global genuine shadow. One additionally needs:

1. `C_M intersect W_N` to be coinitial in the full typed `B4`-normal
   refinement poset, not only in a selected 7-primary/verbal family;
2. validity of all five A.18 cofaces, marked representative independence,
   `T^(PB4)`/`T^(PB3)` surjectivity, and charming conditions at every level;
3. directed compatibility of complements and lifts under every reduction map
   (objectwise nonemptiness alone is not an inverse-limit point); and
4. a separate arithmetic-image separation theorem after genuineness.

Therefore the current paper-level status is

    RELATIVE_COFINALITY_FALSE_IN_GENERAL
    PB4_DIRECT_FACTOR_GATE_OPEN
    B4-B NOT PROVED

### Primary anchors

* `papers/txt/2106.06645-gt-shadows-childs-drawings.txt`: typed
  `NFI_PB4(B4)` and isolated coinitiality (Corollary 3.5).
* `papers/txt/2008.00066-what-are-gt-shadows.txt`: A.18 cofaces and their
  inverse-image PB3 kernel; no complement theorem.
* `papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt`: finite NFI
  and reduction/groupoid distinctions.
* `docs/notes/d972_phase2_cofinal_execution_v1.md` and
  `docs/notes/cofinality_ledger_draft_v1.md`: project-local separation of
  isolated cofinality from the missing relative/coherent lift theorem.

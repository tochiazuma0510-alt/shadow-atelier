# Luna reply 157cl -- B4 arithmetic Frattini detector audit

## Verdict and scope

The full marked detector is still **missing**: the inspected authenticated
data do not determine either the marked subgroup
`A/Phi(X) <= X/Phi(X)` or its marked `S3` coset action.  I did, however,
recover a useful weaker fact at the accepted theorem-framework level: a
specific pure K9-axis roof key is outside `A` for both surviving Kummer-line
signs.  This is a one-row outside certificate, not a Boolean membership
detector and not yet a typed `I_K` lift.

No local GAP, Git, or GHA was run.  No claim below is called `verified`:
that word remains reserved for a Lean check.

## 1. What is fixed

### Proved or accepted group facts

The accepted marked finite roof is

```text
X = ((V ⋊ C6) × C2),       V = C9 × C9,
|X| = 972,                 Phi(X) = 3V, |Phi(X)| = 9,
|X/Phi(X)| = 108.
```

The calculation of `[X,X]`, `Phi(X)`, and the order is recorded in
`sol/luna_reply_157bu_utl_group_theory.md:58-105`.  The arithmetic image is
the theorem-framework object

```text
A <= I_K <= X,             |A| = 324
```

for each isolated refinement under consideration (`sol/luna_reply_157bt_q5_premise_reconciliation.md:215-246`).
The field/Kummer addendum gives

```text
K = Q(zeta_9),  E = K(root[9](a_mod9)),  F = K(root[9](b_mod9)),
L_9,full = E(i),
|A| = 12*d9*dS4/r,
```

with accepted values `d9=dS4=9` and `r=3`; see
`docs/notes/triad972_canonical_addendum_v2.md:5-40` and the accepted
arithmetic/order reconciliation in `sol/luna_reply_157bt_q5_premise_reconciliation.md:215-246`.
Here and below “accepted” means accepted in the project theorem package, not
Lean-verified.

### Authenticated finite roof data

The source-map-A tuple file has 972 entries and

```text
canonical_bytes_sha256
  = 32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91.
```

The source-map-A receipt says that `can9` is the K9 `f_triple` verbatim and
that `can4` is the degree-9 one-line image obtained by evaluating the marked
S4 word; its relevant JSON fields are
`construction.m0_definition`, `construction.can9_definition`, and
`construction.can4_definition` in
`search/certs/nf972_sourcemap_a_v3_20260804.json:28-45`.
The independent source-map-B receipt and fourth-party comparison give 972
distinct rows, no duplicates, and `set_equal=true`; see
`sol/luna_reply_157bt_q5_premise_reconciliation.md:110-147` and
`search/certs/nf972_crosscheck3_cert_20260804.json:23-35`.

The word artifact binds 972 q5 rows to these keys, with
`frozen_tuple_sha256` equal to the same canonical digest and
`source_target_key_digest=9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`.
It contains no arithmetic membership bit, image subgroup, field kernel, or
marked coset action (`sol/luna_reply_157ae_arithmetic_subgroup_recovery.md:9-25`).

### The arithmetic map versus a row map

The primary definitions do give the typed arithmetic restriction map

```text
a_M = PR_M o Ih : G_Q -> GT(M),
```

and the K9 coordinate note records `Ih_N=PR_N o Ih` and the marked
`Theta_9` coordinate (`docs/notes/r1_k9_bridge_v1.md:14-27,28-60`).  The
primary-paper pages checked for this distinction are 2401.06870, p.20
(Definition 3.13), p.21 (Props. 3.14--3.15), and 2008.00066, p.13
(Eq. (2.20)/Def. 2.6), p.14 (Cor. 2.7), and p.18 (Prop. 2.11).  None of
those formulas, and none of the current JSON schemas, supplies the value of
`a_M` for each canonical D972 key.

## 2. Requirement 1: marked subgroup/coset action

**Result: not determined by the existing authenticated data.**

The current data determine the ambient group, its Frattini quotient, the roof
set, and the arithmetic order.  They do not determine the marked subgroup.
In particular:

1. The semantic manifest's `BQ/M` quotient of order six is an ambient
   quotient.  It is not the coset action `X/A`.  The manifest fields
   `M_normal_in_PB3`, `M_B3_stable`, and the ambient `s3_quotient_order` do
   not assert normality of `A` (`sol/luna_reply_157ae_arithmetic_subgroup_recovery.md:13-25,47-60`).
2. The equality `|A|=324` only gives `|A/Phi(X)|=36`; it does not identify
   which 36 of the 108 quotient elements occur.  The exact missing bridge
   was already isolated as
   `phi_9,phi_S4 : canonical_D972_key -> common typed coordinate group`
   together with both implications between the arithmetic relation and key
   membership (`sol/luna_reply_157ah_arithmetic_key_bridge.md:106-123`).
3. The current canonical conventions are lossless for the finite roof, but
   not arithmetic: `m0` is the K9 `m mod 18`, `can9` is the three fixed K9
   normal-form pairs, and `can4` is the marked S4 permutation.  There is no
   field embedding, selected Kummer root, arithmetic image label, or
   `rho_A` field attached to them.

Thus the two index-three possibilities (normal `C3` quotient or nonnormal
faithful `S3` action) remain distinct.  Index three must not be used to infer
   the action.

## 3. Requirement 2: the `W_+`/`W_-` ambiguity

Let the accepted full cyclotomic projection be the independent
`C6 × C2` projection, and put

```text
W = A ∩ V.
```

Then

```text
|W| = |A|/|C6×C2| = 324/12 = 27.
```

The two factor restriction maps are onto the two order-9 Kummer kernels
under the accepted `d9=dS4=9` package.  Here is the exact reason, and the
scope of that assertion.  Put `C=Q(zeta_36)`.  After the cyclotomic part is
removed, the relevant extensions are the Galois Kummer extensions over `C`;
restriction from
`Gal(L_9,full F/C)` to each factor is onto because each factor is Galois over
`C` and automorphisms extend across a compositum.  The two target translation
groups have order `d9=dS4=9`, so the restrictions are onto `C9` on both
coordinates.  The common Kummer intersection of order `r=3` then gives the
kernel order `9*9/3=27`.  This proves the required surjectivity *provided
the accepted field package is admitted*.  The raw
`triad972_r_measurement_v1` receipt deliberately withholds the interpretation
of its raw order as `d9`; the accepted later theorem ledger, not that raw
receipt alone, is the premise used here.  This is stronger than merely
quoting a degree: it uses the Galois restriction maps in the compositum
`L_9,full F/Q(zeta_36)`.

The elementary subgroup calculation is then exact.  If `W <= C9×C9` has
order 27 and both projections are onto, each projection kernel has order 3,
so `3C9` occurs in each coordinate.  Hence `3V <= W`, and `W/3V` is a line
in `F3^2` whose two coordinate projections are nonzero.  There are exactly
two possibilities:

```text
W_+ = {(r,s) : r+s = 0 mod 3},
W_- = {(r,s) : r-s = 0 mod 3}.
```

This reproduces, and now explains structurally, the ambiguity recorded in
`sol/luna_reply_157ck_b4_surgery_torsor_power.md:207-233`.

### What does not choose the sign

The K9 marked isomorphism is

```text
Theta_9(m,(r^(2k),r^(-2k),r^(kappa(m))))
       = (k mod 9, (2m+1) mod 36),
```

with the unit and C2 coordinates fixed by `chi`; the unknown arithmetic part
is the translation cocycle `t` (`docs/notes/r1_k9_bridge_v1.md:28-60,77-88`).
The S4 comparison note proves only equality of the generated cyclic
subgroups, allowing a unit/orientation change, not equality of a selected
representative (`docs/notes/c1prime_s4_p5prime_closure_v2.md:162-185`).
The current notes and receipts contain no signed Kummer relation with chosen
roots and no restriction-map value attached to a D972 key.  Therefore the
raw degree data and the scalar `r=3` cannot choose `W_+` over `W_-`.

Even after choosing `W`, a complement/coset phase can change the marked
subgroup in the non-pure `C6×C2` layers.  That phase is invisible to the
orders and to the unmarked field-degree formula.  It does not affect the
following pure-axis observation.

## 4. A robust one-row outside certificate (new shortcut)

Although the full Frattini detector is missing, the sign ambiguity is not an
obstruction to finding a pure-axis element outside both lines.  Any
`(u,0)` with `u` a unit modulo 9 reduces to a nonzero axis in `F3^2`, so it is
outside both `W_+` and `W_-`.  Complement twists also cannot change this,
because a pure element belongs to `A` exactly when it belongs to `A∩V=W`.

The exact canonical key is already present.  In the frozen A tuple file it
is zero-based row 18:

```text
[0, [[2,0],[7,0],[0,0]], [1,2,3,4,5,6,7,8,9]]
```

Its serialized v3 form is

```text
(0;2,0,7,0,0,0;1,2,3,4,5,6,7,8,9)
```

The K9 factor certificate identifies this row by
`m=0`, `f_triple=[[2,0],[7,0],[0,0]]`, and `kernel_cert.k=1` in
`certificates/K9.v1.json`; this is the `r^2,r^{-2},r^0` element, and
`2k=2 mod 9` gives K9 affine translation `k=1` under `Theta_9`.
The S4 factor is the settled `m=0`, empty-word row, hence its one-line image
is the identity (`certificates/S4.v2.json`, `settled_detail[0]`).  Therefore,
under the accepted factor-product marking, this key is the pure vector

```text
v = (1,0) in C9 × C9,     h-coordinate = 1,     z-coordinate = 1.
```

It is outside `W_+` and `W_-`, since `(1,0)` is on neither line.  The same
row occurs in the word artifact at zero-based row 18, with q5 word vector

```text
[-2,-2,-1,-1,2,2,1,-2,-1,-1,2,1,1,-2,1,1,1,1,2,1,-2,-2,1,1].
```

I independently replayed this finite identity with a fresh read-only Python
reader (no producer/helper import): compact-JSON sorting of the 972 A-tuples
gave 972 unique rows and SHA-256
`32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`, exactly
the recorded digest.  The displayed key occurred once, at zero-based row 18;
the word artifact contained it once at the same row and carried the same
`frozen_tuple_sha256`.  The independent factor lookup found the K9 certificate
entry at zero-based shadow index 2, with `f_word=x^2 y^-2` and
`kernel_cert.k=1`; the first S4 settled entry was `m=0`, empty word, and
identity witness.  This confirms the key binding and factor identity, but it
does not turn the finite factor certificate into an arithmetic membership
certificate.

This is an exact target key and a theorem-framework-relative outside proof;
it is not a producer-exported arithmetic bit.  The remaining load-bearing
qualification is important: the row is not by itself a witness that it lies
in `I_K` for an isolated refinement.  For the one-lift B4 argument one still
needs a typed source `z in ML(K)` whose reduction is this key, exactly as
`sol/luna_reply_157ck_b4_surgery_torsor_power.md:21-63` requires.

So the shortcut recovers a sign-independent *outside target*, not the full
Frattini detector and not a B4-B proof.

## 5. Requirement 3: algorithm and certificate contract

Because the marked `A/Phi(X)` is not supplied, an actual lossless Boolean
membership table cannot be instantiated from the present files.  Once the
missing marked subgroup or coset action is supplied, the exact algorithm is:

1. Recompute and freeze the 972 tuple digest and the word-artifact key
   digest.  Reject any row-shape, ordering, or digest mismatch.
2. Apply an explicit marked coordinate bridge to each row and reduce
   `X -> X/Phi(X)`.  The quotient has 108 elements and every quotient point
   has exactly nine roof rows.
3. Input either a sorted 36-element table `Abar=A/Phi(X)` or a typed
   `rho_A:X->S3` with its distinguished stabilizer point.  Return
   `member(row) := (q(row) in Abar)` and `outside := not member(row)`.
4. Independently check quotient multiplication, closure and order 36,
   preimage size 324, constant membership on all nine `Phi(X)` fibers, and
   the actual coset action/core.  Do not infer `C3` or `S3` from the index.

The replayable contract should extend the bridge contract in
`sol/luna_reply_157ah_arithmetic_key_bridge.md:129-182` as follows:

```json
{
  "schema": "d972-arithmetic-frattini-detector/v1",
  "roof_tuple_sha256": "32e78ca5...",
  "word_artifact_target_digest": "9c77e676...",
  "coordinate_bridge_digest": "...",
  "phi_size": 9,
  "quotient_size": 108,
  "Abar_order": 36,
  "Abar_sorted_quotient_keys": "...",
  "Abar_digest": "...",
  "membership_972_bits": "...",
  "membership_digest": "...",
  "uniform_phi_fibers": true,
  "preimage_order": 324,
  "rho_A_or_core_coset_certificate": "...",
  "field_and_signed_kummer_bridge_digest": "...",
  "independent_checker_digest": "..."
}
```

The checker must reconstruct the bits from the marked data; a digest emitted
by the producer alone is insufficient.  For the weaker shortcut, a separate
one-row certificate can instead contain the exact key above, the full
cyclotomic projection receipt, `d9=dS4=9`, `r=3`, and the two-line exclusion
calculation.  That certificate is deliberately not labelled a 972-row
membership detector.

## 6. Requirement 4: smallest missing datum and finite plan

### Full detector

The smallest exact missing datum is one of the following equivalent objects:

* a marked subgroup `Abar <= X/Phi(X)` of order 36, together with the
  canonical-key-to-quotient homomorphism; or
* a marked `rho_A:X->S3` and distinguished point, together with that same
  canonical coordinate bridge.

An authenticated 324-key list is larger but also sufficient.  The cheapest
rigorous route is a direct two-factor field/restriction computation over the
accepted compositum, with the Kummer root choices and factor orientations
explicitly pinned.  It must prove both directions: arithmetic images satisfy
the relation, and every key satisfying it is in the arithmetic image.  A
mere `r=3` or a fitted 324-row filter is not enough.

The finite implementation state is small:

```text
972 roof rows,
108 Frattini quotient points,
36 marked quotient elements,
9 rows per quotient point,
at most 108 + 54 factor-coordinate records plus 972 bridge records.
```

An independent Python/Node checker can perform all table and digest checks;
no large profinite computation is needed for this detector.  If the open P4
full-pullback card is used to obtain the S4 arithmetic map, that theorem must
be closed separately (`provenance/LEDGER.md:R1161`).  A direct typed
compositum/restriction certificate could avoid making P4 a prerequisite.

### Weaker one-row route

For the new outside shortcut, the cheapest missing item is smaller still: an
authenticated theorem-level coordinate bridge identifying the displayed key
with the pure K9 axis, plus a typed isolated-refinement source whose reduction
is that key.  The first part is supplied at the accepted factor-marking level
as described in §4; the second part is not present.  Thus this route can
replace the old 325-membership-free gate only after a source lift is supplied.

## 7. Requirement 5: B5 transport

An embedding/stabilization does not transport the detector automatically.  Let
`iota:X4 -> X5` be the proposed marked embedding and let `j` be its induced
quotient map.  The exact hypotheses needed are:

```text
iota is a homomorphism preserving the marked generators and canonical rows;
iota(Phi(X4)) <= Phi(X5), so j:X4/Phi(X4) -> X5/Phi(X5) is well-defined;
iota o a4 = a5 on the common arithmetic/Galois source;
iota^{-1}(A5) = A4;
j^{-1}(A5/Phi(X5)) = A4/Phi(X4).
```

Equivalently on the coset side, there must be a map of marked actions

```text
rho_5 o iota = j_S3 o rho_4
```

that sends the distinguished stabilizer point to the distinguished point.
The Kummer restriction maps, selected roots, unit orientations, and braid
markings must commute with the same diagram.  Under these hypotheses the
preimage of the B5 marked subgroup is exactly the B4 marked subgroup, so the
Boolean detector and the pure-axis outside certificate transport.  Without
them, B5 can preserve only an unmarked finite group; a coordinate rescaling,
axis swap, or complement twist can change the arithmetic stabilizer.

## 8. Status separation

* **Proved elementary facts:** the Frattini quotient test; the order-27
  subgroup classification with two surjective C9 projections; the fact that
  a pure axis is outside both possible lines; the one-row index-three
  subgroup lemma in 157ck.
* **Authenticated/cross-checked finite data:** the 972 tuple set and its
  digests, the factor markings, the displayed row 18, and its word-artifact
  binding.  These artifacts carry no arithmetic membership field.
* **Accepted theorem-framework facts:** the roof structure, the arithmetic
  order/inclusion, the field degrees `d9=dS4=9`, the intersection size `r=3`,
  and the full cyclotomic projection.  These are not Lean-verified here.
* **Candidate/inference only:** the identification of the two Kummer lines
  with `W_+` and `W_-` in the canonical coordinates; it is forced as a set
  of possibilities by the accepted field data, but the sign is not selected.
* **UNKNOWN:** the marked `A/Phi(X)`, the marked `S3` action/core, signed
  Kummer/root orientation, a row-by-row arithmetic restriction map, and a
  typed source lift of the displayed outside key.  Consequently the full
  detector and B4-B terminal proof remain open.

B4_ARITH_FRATTINI_DETECTOR_MISSING

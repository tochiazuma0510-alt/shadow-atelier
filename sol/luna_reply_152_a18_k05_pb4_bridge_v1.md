# A.18 / K(0,5) / PB4 bridge audit v1 — STOP

## Verdict

The requested typed identification is **not established**.  The first concrete
failure is the missing central quotient in `d972_b4_marity_phaseb1_direct_v4.g`:
that file constructs the full pure braid group `PB4fp`, while the canonical
K(0,5) object is

```
K05fp = PB4fp / << Delta4^2 >>,
Delta4^2 = (s1*s2*s3)^4.
```

Consequently the direct-v4 output is not a map involving the canonical H_A
typed quotient.  It is a full-PB4 computation with a later numeric gate.  No
new producer or checker was written, since fabricating this bridge would be a
false identification.

The audited source digests are:

| object | SHA-256 |
|---|---|
| canonical 6/158 input | `c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9` |
| stage2 K05 source | `b2522f7d701525dc81c408d2b37b9fe693f017a11eeafb9333131de8c361daf5` |
| direct-v4 source | `53B61D6F948EFE5D3D5B95A8A31B9BBF372E8BE13A5DC3BED69AE9E55BFFF7A4` |
| 158 relator list | `12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e` |

## 1. What is correct in direct-v4

The PDF page-image audit of Appendix A, pp. 44 and 49, agrees with the source
at the word level.

* With `b1=sigma_1`, `b2=sigma_2`, `b3=sigma_3`, the six marks
  `[X12,X13,X14,X23,X24,X34]` are exactly the A.2 pure-braid words.
* `Index(B4,pb4Sub)=24` is consistent with `PB4=ker(B4 -> S4)`.
* The five `paper` triples in direct-v4 are the literal A.18 triples.  Its
  `canon` reordering is exactly the project order
  `[x12,x13,x14,x23,x24,x34]`.
* For each of the five cofaces, direct-v4 replays the full PB3 relators in
  full `PB4fp`.  Thus it establishes five word-level homomorphism candidates
  `PB3 -> PB4`, not five maps at the K(0,5) quotient level.

These are useful static facts, but they do not identify H_A.

## 2. First broken map: Delta4^2 is absent

In `stage2_k05.g`, the central word is explicitly formed and added as a
relator:

```
Delta2 := (b1*b2*b3)^4;
Delta2img := ImageElm(iso, Delta2);
K05fp := FPB4 / Concatenation(relsPB4, [UnderlyingElement(Delta2img)]);
```

The direct-v4 source stops after

```
PB4fp := Image(iso4);
```

and never defines `Delta2`, `K05fp`, or the quotient map
`PB4fp -> K05fp`.  Its `center` receipt field records the PB3 word
`x12*x13*x23` and a finite permutation image; it does not kill the PB4 full
twist.  Therefore the exact missing relation is
`(s1*s2*s3)^4 = 1` in the target.  A relator-preserving map into the
unquotiented `PB4fp` cannot be substituted for this quotient map.

There is a second, independent presentation gap.  Let

```
P_A := F(X12,X13,X14,X23,X24,X34) / << first 18 rows >>.
```

`d972_b4_158_a18_identity_v1.g` checks that the first 18 rows evaluate to
one in the independently constructed `K05fp`.  Hence, because the marked
six elements generate K05, this gives the direction

```
P_A  -->  K05fp                 (surjective under the marked assignment).
```

It does **not** provide the reverse map `K05fp -> P_A`, a Tietze certificate,
or mutual normal-closure inclusion in the free six-generator group.  The
receipt itself correctly says
`normal_closure.mutual_inclusion_in_F6_certificate = "MISSING"`.
Thus “the first 18 rows are valid in K05” is not an exact identification of
the first-18 presentation with K(0,5).  The full 158-row H_A identification
is even less available: no PB4-to-H_A relator replay and no reverse word map
is supplied.

It is also important that the 158-row A.18 script does **not** assert that
each literal A.18 block evaluates to one in K05.  It compares the candidate
rows with the five current-rho blocks and records group equality of those
rows; its declared scope is `K05_quotient_only`, with no H_A-to-K05
homomorphism claim.  Therefore even the forward evaluation of the full
literal H_A presentation into K05 must not be inferred from that receipt.

## 3. A.18 cofaces: full PB4 only, no quotient descent certificate

The literal A.18 substitutions checked by direct-v4 are, in canonical order,

```
123       : (X12,       X13,       X23)
234       : (X23,       X24,       X34)
12,3,4    : (X13*X23,   X14*X24,   X34)
1,23,4    : (X12*X13,   X14,       X24*X34)
1,2,34    : (X12,       X13*X14,   X23*X24)
```

This agrees with the page-49 A.18 formulas after the documented paper-order
reordering.  However, the check is performed in `PB3fp -> PB4fp`.  It does
not check the additional K05 central relation, nor does it provide a descent
certificate for whatever source quotient is intended.  In particular the
source center word `c3=x12*x13*x23` has the five explicit PB4 images

```
X12*X13*X23
X23*X24*X34
(X13*X23)*(X14*X24)*X34
(X12*X13)*X14*(X24*X34)
X12*(X13*X14)*(X23*X24)
```

and no quotient-level reduction certificate for these images is emitted.
This is a missing typing obligation, not evidence that all five maps descend.

## 4. B4 conjugation and the PB3 intersection

`PB4` being an index-24 subgroup is not the same certificate as an explicit
normal B4 action on H_A.  A typed bridge must give the `sigma_i` conjugation
images of all six pure generators and replay every defining relation (and the
158 normal-closure rows) under that action.  direct-v4 does none of this.
The stage2 `rho` is the five-cycle sphere operation on K05; it is not a
substitute for the B4 conjugation action.  The independent static audit also
labels `coface_A18_and_M_typing` and `B4_S4_core` as `MISSING`.

The direct-v4 joint map has 20 finite blocks and computes a numeric
`CONDITIONAL_SPLIT_NUMERIC_GATE`.  It does not identify its kernel with
`M = K9 intersection N_S4`.  Formally, because a joint map contains the
`hM` coordinate,

```
ker(joint) <= ker(hM),
```

but the needed equality `ker(hM)=M` is not proved.  Therefore the actual
relation of the computed kernel to M is UNKNOWN; the order ratio alone cannot
say “larger” or “smaller”.

## 5. Receipt schema to accept a future bridge

No producer is claimed by this report.  A future producer may be accepted only
under the following versioned schema, with every field lossless and with
`terminal_claim=false` until all gates pass:

```
schema: d972-b4-k05-pb4-bridge/v1
status: STOP_CENTRAL_QUOTIENT_MISSING | STOP_Tietze_MISSING |
        STOP_B4_ACTION_MISSING | K05_TYPED_NONTERMINAL
terminal_claim: false
source_sha256, stage2_sha256, relator_sha256
pb4:
  braid_relators, S4_map, PB4_kernel_certificate, index_24
  marked_xij_order, marked_xij_words
  delta4sq_word, delta4sq_image, central_killed
  F6_to_K05_words, K05_to_F6_reverse_tietze_words
  mutual_inclusion_in_F6
cofaces:
  paper_order_table, canonical_order_table
  PB3_relator_replay, quotient_descent_for_each_coface
  source_center_images, target_reductions
b4_action:
  sigma_images_on_six_marks, braid_relator_replay
  all_158_row_preservation, B4_normality
intersection:
  qM_images, K9_kernel, NS4_kernel, equality_certificate
  joint_kernel_inclusions, zero/identity indices
```

The reverse Tietze words and `central_killed=true` are mandatory: without
them the result is only a one-way finite/presentation replay, not a
PB4/K(0,5) identification.

## Audit boundary

Only static source inspection and the page-image audit were used.  No local
GAP run, workflow dispatch, commit, or push was performed.  Result: **STOP**;
the first missing item is the explicit `PB4fp -> K05fp` central quotient and
the associated reverse presentation bridge.

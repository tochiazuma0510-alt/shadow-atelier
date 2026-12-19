# F2/Q0 adjudicator for the twenty `p_i o phi_j` composites

Date: 2026-08-17  
Execution policy: the new GAP producer was not run locally, as requested.
The independent Python checker selftest was run and passed.

## Deliverables

* `search/d972_b4_cm_npb3_exact_v1.g`
* `search/check_d972_b4_cm_npb3_exact_v1.py`

The producer constructs the compact marked permutation quotient directly
from `MakeGn(9)` and the explicit GF(8) `PSL(2,8)` marking, forms the
27+9 block-sum generators `XM,YM`, and checks order `1469664`.  It then
constructs the marked epimorphism

`F2=<x12,x23> -> Q0=<XM,YM>`

and obtains a finite presentation of `Q0` by
`IsomorphismFpGroupByGenerators`.  Thus the tested kernel is
`M_F=ker(F2 -> Q0)`.  The output is explicitly labelled
`Q0_F2_CENTER_KILLED_ONLY`, with `center_typing=MISSING` and
`pb3_m_claim=false`; it never calls this quotient `PB3/M`.

## Exact word convention and 20 rows

The producer uses the repository's left-to-right product convention.  The
PB4 edge order is

`x12,x13,x14,x23,x24,x34`.

After deleting a strand, the surviving PB3 edge `x13` is represented in
`PB3/<c>` by `x12^(-1) x23^(-1)`, since
`c=x12*x13*x23=1`.  The hardcoded A.18 source words are

```
123       (x12,x23) = ([1],[4])
234       (x12,x23) = ([4],[6])
12,3,4    (x12,x23) = ([2,4],[6])
1,23,4    (x12,x23) = ([1,2],[5,6])
1,2,34    (x12,x23) = ([1],[4,5])
```

Here edge indices are the six entries above, and source F2 letters are
`1=x12`, `2=x23`.  The independent checker reconstructs these formulas
and all four deletions itself.  The expected lossless F2 images, in order
`deletion=1..4`, then `coface=123,234,12,3,4,1,23,4,1,2,34`, are:

| deletion | coface | image of `x12` | image of `x23` |
|---:|---|---|---|
| 1 | 123 | `[]` | `[1]` |
| 1 | 234 | `[1]` | `[2]` |
| 1 | 12,3,4 | `[1]` | `[2]` |
| 1 | 1,23,4 | `[]` | `[-1]` |
| 1 | 1,2,34 | `[]` | `[-2]` |
| 2 | 123 | `[]` | `[]` |
| 2 | 234 | `[]` | `[2]` |
| 2 | 12,3,4 | `[1]` | `[2]` |
| 2 | 1,23,4 | `[1]` | `[2]` |
| 2 | 1,2,34 | `[]` | `[]` |
| 3 | 123 | `[1]` | `[]` |
| 3 | 234 | `[]` | `[]` |
| 3 | 12,3,4 | `[]` | `[]` |
| 3 | 1,23,4 | `[1]` | `[2]` |
| 3 | 1,2,34 | `[1]` | `[2]` |
| 4 | 123 | `[1]` | `[2]` |
| 4 | 234 | `[2]` | `[]` |
| 4 | 12,3,4 | `[-1]` | `[]` |
| 4 | 1,23,4 | `[-2]` | `[]` |
| 4 | 1,2,34 | `[1]` | `[2]` |

The final row in the first coface column is the identity coordinate:
`h_(4,123)=(x12,x23)`, exactly as required for the conditional inclusion
`N_PB3(C_M)<=M` after centre/order typing is supplied.

## What the producer checks

For each of the 20 rows it evaluates both source images in `Q0`.  For every
relator `r` in the independently generated finite presentation of `Q0`, it
stores:

* the original signed relator word;
* the lossless substituted F2 word `h_(i,j)(r)`;
* its one-line permutation image in degree 36;
* the identity bit.

The row is marked `descends` exactly when every relator image is the identity.
This is the finite relation-lifting test for an endomorphism of `Q0`; it is
not a two-generator generation test.

If all 20 rows descend, the producer intersects the 20 kernels in `Q0`.
The identity row then forces the intersection kernel to be trivial, and the
receipt records `kernel_order=1`, `quotient_order=1469664`, and
`COMPUTED_IN_Q0`.  If any row fails, the receipt records the first concrete
`(deletion,coface,relator,image_word,image_perm)` witness and fails closed
with `NOT_AVAILABLE_NON_DESCENDING` for the intersection quotient.  No
strict `PB3/M` claim is emitted in that branch.

## Independent checker result

The checker does not import the GAP producer.  It reconstructs the edge
deletion map, centre-killed `x13` word, all 20 source images, relator
substitution, permutation shape, row identity bits, and the all-descend /
intersection status logic.  Its synthetic positive and negative fixtures
both pass:

`D972_CM_NPB3_EXACT_V1_CHECKER_SELFTEST_PASS`

The command used was:

`python search/check_d972_b4_cm_npb3_exact_v1.py --selftest`

No GAP result is claimed in this report.  The first actual producer receipt
will decide `all_descend`; until then the mathematically valid status is the
centre-killed finite adjudication contract only, not
`N_PB3(C_M)=M` for the full PB3 object.


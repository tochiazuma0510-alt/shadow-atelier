# Corrected PB3/M bridge audit: centre convention and A.18 composites

Date: 2026-08-17  
Correction to the previous bridge note: the Phase-A v2 A13 image was
ordered incorrectly in that note.

## Corrected algebra

With the standard pure marks

`A12=s1^2`, `A13=s2*s1^2*s2^(-1)`, `A23=s2^2`,

the centre is `c=A12*A13*A23`.  Therefore, after killing `c`,

`A13=A12^(-1)*A23^(-1)`.

For `A12 -> XM` and `A23 -> YM`, the correct centre-killed image is

`A13 -> XM^(-1)*YM^(-1)`.

Phase-A v2 instead records `YM^(-1)*XM^(-1)`.  Its displayed product is

`XM*YM^(-1)*XM^(-1)*YM`,

which is not the identity in the nonabelian target in general.  Hence the
v2 `PB3` relator replay cannot be accepted as a proof of the claimed map;
the receipt is structurally suspect and no full `PB3/M` conclusion may be
drawn from it without rerunning the corrected producer.

## Literal centre calculation

The corrected checker
`search/check_d972_b4_cm_npb3_exact_v3.py` derives, rather than hardcodes,
the result from the literal A.18 triples in generator order
`(x12,x13,x23)`:

```
123       ([1],[2],[4])
234       ([4],[5],[6])
12,3,4    ([2,4],[3,5],[6])
1,23,4    ([1,2],[3],[5,6])
1,2,34    ([1],[2,3],[4,5])
```

Each PB4 edge is then sent through the literal deletion map to one of
`x12,x13,x23` (or 1).  For the centre-killed projection only, the resulting
`x13` letter is replaced by `x12^(-1)*x23^(-1)`.  The derived centre-image
table is:

| deleted strand | `123` | `234` | `12,3,4` | `1,23,4` | `1,2,34` |
|---:|---|---|---|---|---|
| 1 | `x` | `c` | `c` | `x^-1` | `y^-1` |
| 2 | `x` | `y` | `c` | `c` | `y^-1` |
| 3 | `x` | `y` | `x^-1` | `c` | `c` |
| 4 | `c` | `y` | `x^-1` | `y^-1` | `c` |

Here the table is a consequence of the three-generator word calculation;
it is not a replacement for the missing Phase-A replay.  It has twelve
nontrivial entries if the corrected quotient has nontrivial `x,y`.

## Corrected verdict

The previous unconditional statement `STRICT_BY_CENTER_WITNESS` is
withdrawn.  The logically valid status is:

* **Current Phase-A v2 artifact:** `PB3/M` bridge **UNPROVED/INVALID AS
  RECORDED**, because the A13 centre relation is ordered incorrectly and
  the producer was not rerun.
* **Corrected exact bridge, if rerun and certified:** `c in M`, and the
  twelve derived nontrivial centre rows would prove
  `N_PB3(C_M)<M` with witness `c`.
* **Q0 `all_descend`:** only an F2 relation-lifting result.  It cannot be
  promoted to a full PB3 endomorphism result until the literal centre image
  is also killed.

The remaining exact bridge gates are: pure-subgroup/kernel identification
inside `B3`, ordered PB3 marking replay, corrected central-word replay,
component surjectivity and exact common-kernel identity, and (for a typed
B4/NFI object) the separate B3/B4 stability gate.  No local GAP result is
claimed here.


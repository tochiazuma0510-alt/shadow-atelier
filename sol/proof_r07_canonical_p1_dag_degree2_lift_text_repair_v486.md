# R07: canonical P1-DAG degree-two lift text repair (v486)

Author: Sol / 2026-09-04

This note makes the exact text repair required by Sol(max) Task716 for v483.
It supersedes only v483 Theorem 3.1 premise 3 and records one translation
source which must not be copied.  Every other definition, proof, count and
claim boundary in v483 is unchanged.  `verified=false`.

## 1. Corrected premise

Replace v483 Theorem 3.1 premise 3 by:

> 3. The raw-origin compiler uses the registered precision-two seed and actor
> arithmetic.  For a new packet origin it applies the complete filtered
> character word-sum `P_lambda` to the complete precision-two old defect,
> checks that its precision-one truncation has exactly the authenticated
> `lambda` packet, and compares those packet bytes.  A v453 homogeneous direct
> slice is used only for a final defect after its complete truncation through
> degree one has been proved zero.

Thus the induction input for a packet origin is

```text
tau(P_lambda full_defect_2)
  = P_lambda tau(full_defect_2)
  = authenticated lambda packet,                       (1.1)
```

not a direct slice of a row whose P1 part is still nonzero.  Equation (1.1),
the exact packet byte gate, and the prior-only DAG reductions give
`tau(raw2(origin_i))=raw1(origin_i)` exactly as used by v483.

## 2. Final-defect direct slice remains valid

After all 8,059 canonical lifts are constructed, each of the 44 seed defects
and `4*8059` actor defects is replayed as a complete filtered row.  V482 plus
the v483 truncation induction prove that this final row is zero through P1.
Only at that point may v453 identify its degree-two character component by the
homogeneous direct slice.  Hence the two operations occur at different types:

```text
new packet raw origin: full filtered P_lambda, P1 packet generally nonzero;
final v474 defect:     direct grade-two slice, truncation through P1 zero.
```

No direct-slice premise is used to prove the packet recursion itself.

## 3. Explicit do-not-copy caveat for the legacy translation source

The legacy translation evidence
`search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` is not conforming at its
`origin_full_lift` call to `full_lower_zero`: that predicate also requires the
degree-one component to vanish, while a new packet leaf is required to retain
its nonzero authenticated P1 packet before `P_lambda` is applied.  Therefore:

```text
Task565 origin_full_lift/full_lower_zero packet branch: DO NOT COPY.
```

It may still be consulted for lower-level arithmetic which is separately
typed and replayed, but it is neither an oracle nor an implementation of the
v483/v486 packet raw-origin clause.

## 4. Repaired theorem statement and boundary

With v483 premises 1--2 and corrected premise 3 above, the same induction
proves for all `0 <= i < 8059`

```text
tau(tilde b_i)=b_i.
```

Consequently all `44+4*8059=32280` final defects have zero truncation through
P1 and admit the v453 direct grade-two slice used by v474.  Task716 found no
other mathematical hole or circularity.

```text
P1 DAG -> CANONICAL DEGREE-TWO LIFT: PAPER-CLOSED UNDER V483+V486 PREMISES
ACTUAL 8,059-ROW LIFT REPLAY:       PENDING
ACTUAL 32,280 DEFECT REPLAY:        PENDING
GRADE-TWO MEMBER/NONMEMBER:         PENDING
A0 / COMMON / COFINAL / FAKE:       NOT DECLARED
IHARA:                              NOT DECLARED
verified:                           false
```

`R07_CANONICAL_P1_DAG_DEGREE2_LIFT_TEXT_REPAIR_V486`

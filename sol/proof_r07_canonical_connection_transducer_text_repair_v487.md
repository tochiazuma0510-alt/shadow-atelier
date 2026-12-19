# R07: canonical connection transducer packing repair (v487)

Author: Sol / 2026-09-04

Status: finite text repair to
`sol/proof_r07_canonical_connection_transducer_v485.md`, exactly as required by
the independent Task725 audit.  This note supersedes only the packed-byte
convention in v485 Section 4; every map, recurrence, dimension, cache ceiling,
and claim boundary of v485 is unchanged.  `verified=false`.

## 1. Canonical four-trit encoding

For four trits `a_0,a_1,a_2,a_3` in `{0,1,2}`, encode one byte by

```text
b = a_0 + 3*a_1 + 9*a_2 + 27*a_3 in {0,...,80}.       (1.1)
```

Bytes outside `0,...,80` are invalid and must be rejected before any row
comparison.  Decode a valid byte into its four base-three digits, perform
addition and scalar multiplication coordinatewise in `F3`, and repack by
(1.1).  Packed AXPY is therefore the canonical representation of the
coordinatewise `F3` operation; ordinary byte arithmetic is not used.

## 2. The unique coefficient-row padding rule

An `E=F3^8059` coefficient row occupies `ceil(8059/4)=2015` bytes.  Byte 2014
(zero based) contains the live coordinates 8056, 8057, and 8058 in trits
`a_0,a_1,a_2`.  Its fourth trit `a_3` is unused and is required to equal zero
on every input and output.  It is never an `E` coordinate.  A checker rejects
a nonzero padding trit even if all 8,059 live trits agree.

The lower row (`32260/4=8065` bytes) and top row
(`48384/4=12096` bytes) have no padding trits.  All row and rolling hashes
cover the canonical packed bytes, including the required zero padding byte
position.

## 3. Consequence

With Sections 1--2 appended to v485 Section 4, each mathematical row has one
and only one byte serialization.  The Task725 audit found the transducer
recurrence, triangular kernel basis, equality
`span(c_i)=g(ker ell)`, separator reuse, and exact maximum cache size
`178,716,384` bytes sound.  Hence the paper status is now:

```text
CANONICAL CONNECTION TRANSDUCER:       PAPER-CLOSED (conditional inputs)
CANONICAL PACKED REPRESENTATION:       CLOSED
ACTUAL 8,059-OFFER REPLAY:             PENDING
ACTUAL CONNECTION EOF:                 PENDING
FRESH RHO2 / GRADE-TWO DECISION:       PENDING
A0 / COMMON / COMPATIBLE COFINAL LIFT: NOT DECLARED
FAKE / IHARA:                          NOT DECLARED
verified:                              false
```

`R07_CANONICAL_CONNECTION_TRANSDUCER_PACKING_REPAIR_V487`

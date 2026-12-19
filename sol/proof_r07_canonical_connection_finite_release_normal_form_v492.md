# R07 canonical connection finite release normal form v492

Author: Sol / 2026-09-04

## Ruling

V485 together with the canonical packing repair v487 proves the required
lower-first connection theorem on paper.  The shortest executable realization
is one deterministic pass over the 8,059 already accepted lift rows.  It does
not require a global `8059 x 96776` matrix, the 32,280 final-defect family, a
separator, or a CEGAR loop.

This note fixes that finite producer boundary so the connection pass can be
implemented immediately after the canonical lift producer and its independent
checker are accepted.

## 1. Immutable input boundary

The producer consumes exactly:

1. the six accepted P1 semantic-v5 receipts and their independent-checker-v3
   result;
2. the accepted canonical degree-two lift manifest, its 8,059-row packed
   cache, its instruction stream, and the later independent lift-checker
   result;
3. the exact source/physical arithmetic files named by the lift manifest; and
4. a new canonical launch manifest binding every preceding file identity,
   byte count, SHA-256, source run/attempt/head, coordinate order, and
   executable hash.

All JSON is canonical ASCII with one final LF.  Every binary input is opened
read-only, registered by resolved path, size, digest and stable file identity,
and rechecked before promotion.  The connection executable evaluates the
registered six-occurrence physical map from the complete precision-two lift
row.  It does not infer a physical row from a P1 rank receipt and does not use
the 40 homogeneous `T/B` tables as a replacement for that source-to-physical
evaluation.

For offer `i`, this evaluation returns exactly

```text
ell_i in F3^32260,   g_i in F3^48384.
```

The split and all coordinate orders are those of v485.  Both parts are
computed before the offer is reduced.

## 2. Single-pass state

At cursor `i`, retain only:

```text
lead -> pivot id,
pivot id -> accepted offer/lower-row offset,
one 2,015-byte coefficient accumulator,
one 8,065-byte lower accumulator,
one 12,096-byte top accumulator,
three append-only packed stores,
one append-only instruction stream.
```

The packed stores are:

```text
coefficient: one 2,015-byte row for every offer,
lower:       one 8,065-byte row for every accepted pivot,
top:         one 12,096-byte row for every offer.
```

Thus the maximum raw packed size is exactly

```text
2,015*8,059 + 8,065*8,059 + 12,096*8,059
  = 178,716,384 bytes.
```

The lift cache remains separately read-only and file-backed.  No decoded
all-row array, relation forest, connection-row list, or dense lower matrix is
resident.

## 3. Exact offer recurrence

Initialize the coefficient accumulator to the unit row `e_i`, and initialize
the other two accumulators to `ell_i` and `g_i`.  Repeatedly find the actual
first nonzero lower coordinate.  If no pivot is registered at that lead, stop.
Otherwise let `p` be the unique pivot id and `a` the current coefficient at its
normalized leading coordinate.  Apply canonical packed AXPY with subtraction
coefficient `a` simultaneously to the coefficient, lower and top
accumulators, and append `(p,a)` to the ordered reduction list.

If the final lower remainder is nonzero with leading value `alpha`, set
`sigma=alpha^{-1}` in `F3`, multiply all three accumulators by `sigma`, and
store them as the new normalized pivot triple.  If the lower remainder is
zero, store the unscaled coefficient accumulator `k_i` and top accumulator
`c_i` as a dependent connection record.  In both cases the coefficient of
`e_i` is still one before possible pivot normalization; no earlier row can
alter it.

This is exactly equations (2.2)--(2.4) of v485.  It gives, for every accepted
pivot,

```text
L_p = ell(u_p),   G_p = g(u_p),
```

and, for every dependent offer,

```text
ell(k_i)=0,   c_i=g(k_i).
```

At EOF, if the lower rank is `r`, require exactly `r` pivot records and
`8059-r` dependent records.  The triangular unit coordinate at each dependent
offer proves that the emitted `k_i` form a basis of `ker(ell)`; consequently
the emitted `c_i` span `g(ker ell)`.  No prior numeric value of `r` is pinned.

## 4. Canonical bytes and records

Every packed byte uses v487's base-three encoding

```text
b=a0+3*a1+9*a2+27*a3,   0 <= b <= 80.
```

Bytes outside `0..80` are rejected.  The unused fourth trit of the final
coefficient byte is zero on every read, AXPY result and write.  Lower and top
rows have no padding.  Hashes cover these canonical bytes.

One flat instruction record binds:

```text
offer index and lift-row SHA,
raw ell_i and g_i SHA,
ordered (pivot id, coefficient) reductions,
kind = pivot or connection,
lead and sigma for a pivot, or exact lower-zero for a connection,
coefficient/lower/top offsets, lengths and SHA,
rank and dependent count after the offer,
rolling predecessor digest.
```

The exact key set and all integer/bool types are checked.  Pivot ids are
insertion ids, not assumed equal to leads or offer indices.  A connection is
emitted even when `c_i=0` or is dependent in the physical top space.

## 5. Durable cursor and bounded failure

At least every 128 offers, finish the current record, flush and `fsync` all
three stores and the instruction stream, then atomically install a small
canonical HEAD.  The HEAD binds generation, previous HEAD digest, next offer,
rank, dependent count, store lengths and prefix digests, instruction EOF
offset, launch hash, and mandatory Linux RSS/wall counters.

Resume authenticates immutable inputs and every durable prefix before reading
offer `next_offer`.  Orphan bytes after the committed offsets are truncated in
the temporary work copy, never interpreted as records.  A cap, interruption,
missing RSS source, or incomplete offer is `UNKNOWN_RESOURCE`; it cannot
produce a connection candidate.

After offer 8,058, flush and `fsync` once more and require:

```text
next_offer=8059,
pivots+connections=8059,
coefficient bytes=16,238,885,
top bytes=97,481,664,
lower bytes=8,065*rank,
instruction rows=8059,
instruction final LF and EOF.
```

Only then emit a manifest with status
`CANONICAL_P1_DAG_DEGREE2_CONNECTION_CANDIDATE`.

## 6. Independent replay boundary

The independent checker may share immutable mathematical input artifacts but
imports neither the producer nor its executable helpers.  It reconstructs
each complete physical offer from the accepted lift row with its own
source/physical arithmetic, replays the ordered packed reductions, and
compares every coefficient, lower-pivot and top row byte.  It also checks all
8,059 lift-row ancestry links, every lead/scale, canonical padding, counts,
prefix hashes and EOF.

The checker then independently confirms that the dependent coefficient rows
have their distinct triangular offer coordinates and that their number is
`8059-rank`.  This promotes the finite connection artifact to the exact family
`g(ker ell)` used by v474.  A producer digest or rank counter alone is not a
cross-check.

## 7. Separation from later work

This pass deliberately stops at connection EOF.  The 32,280 final defects and
the already cross-checked homogeneous `T/B` map artifact are the other inputs
to the later v474 grade-two decision.  Keeping them out of this pass means a
connection failure can be repaired or resumed without rebuilding defect
packets, while a changing separator only rescans the fixed dependent top
rows.

```text
CONNECTION_THEOREM=V485_V487_PAPER_CLOSED_CONDITIONAL
FINITE_RELEASE_NORMAL_FORM=CLOSED
ACTUAL_8059_OFFER_CONNECTION=NOT_RUN
INDEPENDENT_CONNECTION_CHECKER=NOT_RUN
GRADE2_DECISION=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
```


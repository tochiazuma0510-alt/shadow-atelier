# R07 actual P1-to-physical connection adapter (v530)

Author: Sol / 2026-09-04

Status: finite construction on the already fixed first-rung objects.  This
note identifies the exact implementation of the formerly named
`physical_lift.occurrence_aggregation` boundary.  It does not run the 8,059
offers, decide grade two, prove A0, or produce a compatible lift, fake, or
Ihara witness.  `verified=false`.

## 1. The missing boundary is one existing linear map

For one canonical P1 row, use the source coordinate decomposition fixed by
v451, Task565, v483, and the lazy-P1 audit:

```text
d0  in (F3^6048)^4                         width  24,192,
d1  in (F3^18144)^4                        width  72,576,
d2  in (F3^36288)^4                        width 145,152,
aux in F3^8,
total source through degree two                    241,928.
```

The accepted P1 cache supplies the packed `d2` row.  The independently
reconstructed Task554 row supplies the ordered concatenation `(d0,d1,aux)`.
They are separate authenticated grades; neither is inferred from a physical
row.

Let `Agg_le2` be the registered six-occurrence physical aggregation through
degree two.  In the notation of Task565's audited function
`aggregate_precision2`, write

```text
(p0,p1,p2,paux) = Agg_le2(d0,d1,d2,aux),
ell              = concat(p0,p1,paux) in F3^32260,
g                = p2                 in F3^48384.       (1.1)
```

The widths are

```text
dim p0   = 4*2*2*1*504 =  8,064,
dim p1   = 4*2*2*3*504 = 24,192,
dim paux = 4,
dim ell  = 8,064+24,192+4 = 32,260,
dim p2   = 4*2*2*6*504 = 48,384.
```

Equation (1.1), not an inverse lookup and not a stored rank, is the required
owner-produced pair `(ell_i,g_i)` in v474 and v485--v492.

## 2. Explicit occurrence formula

The six tagged source occurrences are processed before aggregation.  For an
occurrence `o`, let `b_o` be its physical block, `s_o in {1,2}` its sign,
`h_o` its fixed prefix affine value, and `tau_o` the registered transport of
the four `C2^2` character labels.  Convert a source character slice at `o`
to the four raw parity slices by the Walsh matrix

```text
W[label,parity] = (-1)^(<label,parity>) in F3.
```

On a raw parity slice, left translation by
`h_o=(q_o,e_o,k_o)` consists of:

1. the permutation `q -> q_o q` of the 504 PSL coordinates;
2. the parity shift by `e_o`;
3. multiplication, truncated in total degree at two, by

   ```text
   E_parity(k_o)=product_j (1+u_j)^(k_o,j) mod (u)^3,
   ```

   where exponent two contributes `1+2u_j+u_j^2`.

Transform back with the same Walsh matrix, multiply by `s_o`, and add into
block `b_o`.  Finally send the six occurrence auxiliaries through the same
signed block table and retain the two normalized exponent auxiliaries.  This
is exactly the finite loop in Task565 `aggregate_precision2`; it is linear in
the complete source row.  The pure homogeneous restriction

```text
Agg_le2(0,0,d2,0)|degree2 = sum_a B_a(d2[a])          (2.1)
```

is independently checked by the actual 40-table Task712 artifact (four
actors and one `B_a`, with transposes, for each character).  Equation (2.1)
is a structural comparison gate.  The homogeneous tables alone must not be
used for a general P1 lift, because the prefix polynomial sends `d0` and
`d1` into the degree-two output.

## 3. Proposition: exact connection input

### Proposition 3.1

For every canonical P1 offer `i=0,...,8058`, applying (1.1) to its complete
authenticated lift produces the maps

```text
ell:E=F3^8059 -> L=F3^32260,
g:E=F3^8059   -> P=F3^48384
```

used in v474 Proposition 1.1.  Feeding those pairs, in offer order, to the
v485/v487/v492 lower-first recurrence emits a triangular basis `(k_i)` of
`ker ell` and companions `c_i=g(k_i)`, hence

```text
span(c_i) = g(ker ell).                               (3.1)
```

#### Proof

The P1 row is a lift through degree two, so its two authenticated parts have
the unique coordinate concatenation in Section 1.  The physical hexagon map
is obtained by substitution, fixed-prefix translation, sign, and addition;
each operation is linear in the Fox row after the group elements and
prefixes are fixed.  The explicit loop of Section 2 is therefore precisely
the physical evaluation of that P1 basis vector.  Projection below degree
two and onto degree two gives (1.1), proving that the resulting columns are
`ell(e_i)` and `g(e_i)`, respectively.  V485 Proposition 2.1 then preserves
these equalities under every synchronized lower reduction and scale.  Its
largest-offer argument proves that the dependent coefficient rows form a
basis of `ker ell`; applying `g` proves (3.1).  QED.

No assumption about the numerical rank of `ell`, and no reconstruction from
`rho2`, occurs in this argument.

## 4. Minimal executable normal form

The targeted owner can close its present stop without a new global matrix.
Construct the immutable arithmetic context once.  At offer `i`:

```text
precision1 = Presentation1._precision_one(i)
(d0,d1,aux) = split_precision1(precision1)
d2          = unpack(cache_row_i).reshape(4,36288)
(p0,p1,p2,paux) = Agg_le2(d0,d1,d2,aux)
ell_i       = concat(p0,p1,paux)
g_i         = p2
connection_transducer.offer(i,ell_i,g_i)
```

The owner itself performs this call immediately after `lift2(i)`.  Public or
manifest input fields named `ell`, `g`, `physical`, or a raw connection row
are forbidden.  The current `lift2` literal/DAG descriptor is attached to the
offer before reduction.

Only one complete source row, one `ell_i`, one `g_i`, and the v492 packed
reduction accumulators need be decoded at once.  The three durable v492 stores
remain bounded by 178,716,384 raw bytes.  There is no resident
`8059 x 241928` array, no dense matrix for `Agg_le2`, no 32,280-defect build,
and no separator loop in this phase.  The arithmetic context, Walsh/transport
tables, PSL permutations, prefix polynomials, and occurrence roster are built
once, not once per offer.

At least every 128 completed offers, the v492 data stores and instruction
stream are flushed and fsynced before an atomic canonical HEAD is installed.
Resume authenticates the exact P1 terminal, cache prefix, Task554 parents,
arithmetic-source pins, coordinate orders, and committed store prefixes, then
continues at `next_offer`.  A partial offer or resource stop is
`UNKNOWN_RESOURCE` and cannot be a connection terminal.

## 5. Independent replay gates

The nonimporting checker reconstructs the arithmetic context from the pinned
source data with its own permutation, Walsh, truncated-polynomial, occurrence,
and packing routines.  It must:

1. compare the pure-grade restriction on all emitted structural table records
   with the accepted Task712 `B_a` artifact;
2. replay (1.1) for all 8,059 P1 rows in chronological order;
3. replay every synchronized coefficient/lower/top reduction and scale;
4. compare every packed coefficient row, lower pivot, top row, instruction,
   rolling digest, count, padding trit, and EOF;
5. prove the distinct triangular offer coordinates and the equality
   `connections=8059-rank`.

Bounded fixtures must include nonzero `d0 -> p1` and `d0,d1 -> p2` prefix
terms, a negative exponent producing `1+2u+u^2`, cancellation between two
occurrences, a lower-dependent/nonzero-top connection, scale two, a zero top
connection, and rejection of a caller-supplied physical row.  A fixture-only
PASS is not an actual connection certificate.

## 6. Consequence and next finite gate

Thus `physical_lift.occurrence_aggregation` is mathematically closed by a
direct composition of already fixed maps.  The outstanding work at this
boundary is finite implementation, the actual 8,059-offer run, and an
independent replay.  Once accepted, v474's connection summand is available
without rebuilding it for each separator.

The other grade-two summand remains separate: the exact 32,280 defect slices
must be generated and actor-closed with the accepted Task712 `T_a/B_a`
tables.  This note does not silently identify that later
`physical_column_generator` with the connection pass.

```text
P1-TO-(ell,g) MATHEMATICS:             CLOSED
CONNECTION TRANSDUCER MATHEMATICS:     V485/V487/V492 CLOSED
ACTUAL 8,059-OFFER CONNECTION RUN:     NOT RUN
INDEPENDENT CONNECTION REPLAY:         NOT RUN
DEFECT/ORBIT PHYSICAL COLUMN GENERATOR: OPEN IMPLEMENTATION
GRADE2 MEMBER/NONMEMBER:               NOT RUN
A0/COMMON/COFINAL/FAKE/IHARA:          NOT DECLARED
verified=false
```

`R07_ACTUAL_P1_PHYSICAL_CONNECTION_ADAPTER_V530_CANDIDATE`

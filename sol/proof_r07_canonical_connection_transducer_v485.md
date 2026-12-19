# R07: canonical packed connection transducer from the P1 lift DAG (v485)

Author: Sol / 2026-09-04

Status: paper construction conditional on the accepted P1 semantic replay and
the actual v483 degree-two lift replay.  It refines the connection part of
v474 into a one-pass, lossless packed transducer.  It does not run that
transducer, produce a fresh residual, decide grade two, or assert A0, COMMON,
a compatible cofinal lift, fake, or Ihara.  `verified=false`.

## 1. Fixed maps and ordered offers

Work over `k=F3`.  Let

```text
E = k^8059,
L = k^32260,
P = k^48384.
```

Use the authenticated global P1 order `i=0,...,8058`.  After the v483 replay,
the canonical precision-two source lift of row `i` is `tilde b_i`.  Applying
the registered physical occurrence map through precision two and separating
lower/auxiliary from homogeneous degree two gives

```text
v_i = (ell_i,g_i) in L direct-sum P.
```

Equivalently, define linear maps

```text
ell:E -> L,  ell(e_i)=ell_i,
g:E -> P,    g(e_i)=g_i.                              (1.1)
```

The maps in (1.1) are not inferred from stored ranks.  Each `v_i` is evaluated
from the complete `tilde b_i`, with all six occurrences, both components, six
coupled degree-two monomials, and the registered PB3/PB4 aggregation.  V483's
literal DAG remains the source ancestry of `e_i`.

## 2. One-pass lower-first recursion

Process the offers in increasing `i`.  Suppose the current normalized lower
pivots are indexed by their insertion ids `p`, and carry triples

```text
(u_p, L_p, G_p) in E x L x P,
L_p=ell(u_p),  G_p=g(u_p).                            (2.1)
```

Reduce `ell_i` against those pivots in the fixed physical-coordinate order.
Let `a_{i,p}` be the coefficients subtracted, in encounter order, and put

```text
r_i = e_i - sum_p a_{i,p}u_p,
R_i = ell_i - sum_p a_{i,p}L_p = ell(r_i),
C_i = g_i   - sum_p a_{i,p}G_p = g(r_i).             (2.2)
```

There are two cases.

1. If `R_i` is nonzero with leading coefficient `alpha_i`, put

   ```text
   sigma_i=alpha_i^{-1} in F3,
   u_new=sigma_i r_i,
   L_new=sigma_i R_i,
   G_new=sigma_i C_i.                                (2.3)
   ```

   Store this normalized pivot triple.
2. If `R_i=0`, put

   ```text
   k_i=r_i in ker(ell),
   c_i=C_i=g(k_i) in P,                              (2.4)
   ```

   and emit the connection record `(i,k_i,c_i)`.

All signs in (2.2) are the actual packed-echelon subtraction convention.  A
leading value two is normalized by `sigma_i=2`; the same scale is applied to
the coefficient, lower, and top rows.  Thus (2.1) remains an equality after
every insertion, rather than only a span equality.

### Proposition 2.1 (transducer invariant)

After every offer, all stored pivot triples satisfy (2.1), every emitted
connection satisfies (2.4), and every coefficient row uses only coordinates
`e_j` with `j` no larger than its offer index.

Proof.  The initial state is empty.  Equations (2.2) follow from linearity of
`ell` and `g` and the induction hypotheses.  Equations (2.3) preserve both
equalities by a common nonzero scalar.  In the dependent case `R_i=0`, so
`ell(k_i)=0`, while the top equation in (2.2) gives `c_i=g(k_i)`.  Every old
`u_p` was created at an earlier offer, hence the support statement is also
preserved.  QED.

## 3. Exact kernel basis, not a sampled connection family

Let `D` be the set of dependent offer indices.  In (2.2), the coefficient of
`e_i` in `r_i` is one, and all other terms have indices smaller than `i`.
Consequently the family `(k_i)_{i in D}` is linearly independent: in a
nontrivial relation, the largest dependent offer index has coefficient equal
to its own nonzero relation coefficient and cannot cancel.

If `r=rank(ell)`, exactly `r` offers are accepted as lower pivots and
`8059-r` are dependent.  Therefore

```text
|D|=8059-r=dim ker(ell).
```

Every `k_i` lies in `ker(ell)`, so independence and the dimension equality
give

```text
(k_i)_{i in D} is a basis of ker(ell),
span(c_i : i in D)=g(ker(ell)).                       (3.1)
```

This recovers the `Conn` term of v474 Proposition 1.1 with literal coefficient
ancestry.  It does not assume that the physical rows `c_i` are independent;
the map `g` may introduce further dependencies.

## 4. Lossless flat cache and exact size

Four trits are packed into one byte.  The exact packed widths are

```text
coefficient row in E: ceil(8059/4) = 2015 bytes,
lower row in L:       32260/4      = 8065 bytes,
top row in P:         48384/4      = 12096 bytes.      (4.1)
```

For each of the 8,059 offers, store exactly one coefficient row: `u_p` for an
accepted offer or `k_i` for a dependent offer.  Store lower rows only for
accepted pivots.  Store exactly one top row per offer: normalized `G_p` for an
accepted offer or connection `c_i` for a dependent offer.  Hence the raw
packed ceilings are

```text
all coefficient rows: 2015*8059  =  16,238,885 bytes,
lower pivot rows:      8065*r     <= 64,995,835 bytes,
all top rows:          12096*8059 =  97,481,664 bytes,
total                              <=178,716,384 bytes. (4.2)
```

The source degree-two lift cache from v483 is separate and file-backed.  During
the transducer pass only one raw `v_i`, one reduction accumulator, and the
packed pivot stores need be mapped; no `8059 x 96776` presentation matrix and
no Python coefficient-pair forest is required.

Each flat record binds:

```text
offer index and kind (pivot/connection),
ordered pivot ids and subtraction coefficients,
lead and sigma for a pivot, or lower-zero for a connection,
packed coefficient/lower/top offsets, lengths and SHA-256,
the v483 lift-row hash and rolling predecessor digest.
```

The checker replays (2.2) coordinatewise and compares the packed rows.  A
digest without those comparisons is not a connection certificate.

## 5. Reusable v474 connection scan

After the one-pass transducer is accepted, a separator `lambda in P*` tests
the complete connection family by streaming exactly the dependent top records:

```text
lambda(c_i)=0 for every i in D.                       (5.1)
```

The lower elimination and source evaluation do not depend on `lambda` and are
therefore not rebuilt when the v474 CEGAR separator changes.  Only the scalar
pairings (5.1) are repeated.  If a pairing is nonzero, the already stored
`c_i` is the exact primal violation to insert into the physical span `S`, and
the stored `k_i` expands it as

```text
c_i = sum_j (k_i)_j g_j.                              (5.2)
```

Combining (5.2) with the v483 literal DAG for every `tilde b_j` supplies the
complete MEMBER ancestry.  It is never necessary to label an anonymous
physical row as a connection.

At a NONMEMBER terminal, (3.1) and complete EOF in (5.1) prove that `lambda`
annihilates `g(ker ell)`.  An interrupted scan or a scan over only accepted
lower pivots proves no such statement and has status `UNKNOWN_RESOURCE`.

## 6. Determinism and independent replay

Fix the global offer order, physical lower coordinate order, pivot insertion
ids, encounter order, and normalization to leading value one.  Then every
quantity in (2.2)--(2.4) is determined.  The transducer has no choice of a
kernel preimage and no result-dependent branch except pivot versus dependency,
which is decided by the exact lower remainder.

An independent checker starts from the raw five P1 artifacts and its own
precision-two source/physical arithmetic.  It reconstructs the v483 lift rows,
then replays all 8,059 offers, every reduction coefficient, every normalized
pivot and every connection to EOF.  It verifies (3.1) through exact pivot and
dependent counts; rank counters alone do not replace row comparison.

## 7. Consequence and claim boundary

Conditional on accepted v482/v483 inputs, v485 closes the paper construction
of v474's sequential `connection_step`: it produces exactly
`g(ker ell)`, retains literal ancestry, and can be reused across separator
passes without repeating the lower closure.

```text
CANONICAL CONNECTION TRANSDUCER:       PAPER-CLOSED (conditional inputs)
EXACT PACKED CACHE CEILING:            178,716,384 bytes
ACTUAL 8,059-OFFER REPLAY:             PENDING
ACTUAL CONNECTION EOF:                 PENDING
FRESH RHO2 / GRADE-TWO DECISION:       PENDING
A0 / COMMON / COMPATIBLE COFINAL LIFT: NOT DECLARED
FAKE / IHARA:                          NOT DECLARED
verified:                              false
```

`R07_CANONICAL_PACKED_CONNECTION_TRANSDUCER_V485_CANDIDATE`

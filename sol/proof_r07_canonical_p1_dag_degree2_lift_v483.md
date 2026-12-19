# R07: canonical degree-two lift from the authenticated P1 DAG (v483)

Author: Sol / 2026-09-03

This note closes the paper construction of the `lift2(i)` operation required
by v474.  It is conditional on the actual five-artifact P1 semantic replay and
its independent checker.  It does not run that replay, construct a fresh
residual, decide grade two, or assert A0, COMMON, a compatible cofinal lift,
fake, or Ihara.  `verified=false`.

## 1. Filtered source and fixed DAG order

Let `M_{<=2}` be the registered precision-two source module and let

```text
tau : M_{<=2} -> M_{<=1}
```

be truncation.  Exact seed evaluation, each of the four source-actor actions,
each full filtered character word-sum, and every linear reduction commute with
`tau`.  The direct homogeneous character slice also commutes with `tau` on a
pure associated-grade row.  These are coefficient truncation statements in
the fixed truncated group-ring arithmetic, not new equivariance assumptions.

Use the v480 global P1 order

```text
old offsets:       0, 505, 1008, 1511,
new-block offsets: 2014, 3523, 5035, 6547,
terminal cursor:   8059.
```

Every normalized P1 row `b_i` has an authenticated topological node

```text
(origin_i, reductions_i, scale_i),
```

where every reduction index is smaller than `i`, `scale_i` is `1` or `2`, and
the declared P1 identity is

```text
b_i = scale_i * (raw1(origin_i) - sum_{j<i} q_ij b_j).       (1.1)
```

Here and below subtraction and coefficients are in `F3`.  The sign in (1.1)
is the packed-echelon convention: stored reduction coefficients are the
coefficients subtracted from the offered row before normalization.

There are two topological regions.

1. The 2,014 old nodes have a projected seed origin or an actor origin whose
   parent is an earlier old row in the same character block.
2. The 6,045 new nodes have either a packet-defect origin among the 8,232 old
   origins or an actor origin whose parent is an earlier new row in the same
   character block.  All old rows precede all new rows.

Thus the stored order is already a well-founded instruction tree; no search or
choice of a preimage is needed.

## 2. Precision-two raw-origin compiler

Assume `tilde b_j in M_{<=2}` has been constructed for every `j<i`.  Define
`raw2(origin_i)` as follows.

### 2.1 Old nodes

- For a projected-seed origin, evaluate that exact seed through precision two
  and apply the pinned character word-sum used by the node.
- For an actor origin `(parent,t)`, apply the exact precision-two source action
  `T_t` to `tilde b_parent`.

### 2.2 New block nodes

- For a packet origin `(lambda,o)`, reconstruct the complete precision-two old
  defect indexed by `o`: evaluate its seed or actor side and subtract the
  authenticated old-row reduction using the already constructed old lifts.
  At this point its degree-zero/lower part is zero, but its degree-one part is
  the generally nonzero four-character packet.  Therefore apply the exact
  **full filtered** character word-sum `P_lambda` to the complete row.  Its
  precision-one truncation must have only the declared `lambda` packet and be
  byte-equal to that packet.  V453 direct slicing is not used here: it applies
  only after all lower degrees have vanished.  All six degree-two monomials
  remain coupled.
- For an actor origin `(parent,t)` in the new block, apply the exact full
  precision-two source action `T_t` to the complete lift of its earlier parent.
  Taking only an action on its homogeneous degree-two component would omit the
  triangular contribution from its precision-one part.

Each clause uses only immutable input data and earlier rows.  In particular, a
new packet origin may refer to all four old grade companions, but never to a
future new row.

The commutation with truncation gives

```text
tau(raw2(origin_i)) = raw1(origin_i).                        (2.1)
```

For packet origins, (2.1) uses the v482 old-lower and direct-packet equalities;
for new actor origins it uses the corresponding actor equality.  This is why a
structural rank receipt alone is insufficient.

## 3. Canonical lift recursion

Define, in increasing global row order,

```text
tilde b_i = scale_i *
            (raw2(origin_i) - sum_{j<i} q_ij tilde b_j).     (3.1)
```

The coefficients, order, scale and origin are exactly those in the
authenticated P1 DAG.  Equation (3.1) is a closed-form algorithm relative to
the finite instruction tree: it performs no linear solve and makes no kernel
choice.

### Theorem 3.1 (canonical P1-DAG lift)

Assume:

1. the five Task554 state bodies/blobs and all 8,059 P1 DAG identities are
   authenticated;
2. the 65,340 v482 componentwise equalities and the exact projector resolution
   are replayed by the producer and an independent checker; and
3. the registered precision-two seed, actor and direct-slice arithmetic is
   used in the raw-origin compiler of Section 2.

Then recursion (3.1) constructs all 8,059 rows and satisfies

```text
tau(tilde b_i) = b_i                  for every 0 <= i < 8059. (3.2)
```

For the fixed raw-origin convention and the fixed authenticated DAG, this
family is unique.

#### Proof

Induct on `i`.  The raw-origin compiler is defined because every referenced
parent and every reduction row has smaller index; packet origins refer only to
the already completed old region.  Apply `tau` to (3.1), use linearity and
(2.1), and then use the induction hypothesis:

```text
tau(tilde b_i)
 = scale_i * (raw1(origin_i) - sum_{j<i} q_ij b_j)
 = b_i
```

by the authenticated node identity (1.1).  This proves existence and (3.2).
Once the raw-origin convention and every earlier lift are fixed, the right side
of (3.1) is fixed, proving the stated recursive uniqueness.  This is not a
claim that `b_i` has a unique lift among all elements of `M_{<=2}`.  QED.

## 4. Streaming realization and exact checks

One source degree-two lift row has `145,152` trits, hence `36,288` packed bytes.
The complete append-only cache therefore has the exact ceiling

```text
36,288 * 8,059 = 292,444,992 bytes.                          (4.1)
```

It need not be resident.  A producer may memory-map completed packed rows and
use one decoded raw row plus one accumulator.  Old and new character blocks
are written in the global order above.  For every append it must record and
check:

1. node index, semantic origin, all prior reduction indices/coefficient values,
   and normalization scale;
2. the complete precision-one truncation, byte-equal to the lazy P1 row;
3. the packed degree-two row byte count, SHA-256 and stable append offset;
4. exact source-coordinate order, six coupled monomials, and EOF;
5. a rolling ancestry digest that binds the existing P1 node and every
   precision-two raw-origin input.

The independent checker reconstructs (3.1) from the raw five artifacts and its
own precision-two arithmetic.  It must compare actual packed row bytes, not
only the rolling digest.  A cap before row 8,059 is `UNKNOWN_RESOURCE`, not a
partial lift certificate.

## 5. Consequence for the v474 defect interface

After Theorem 3.1 has been replayed, every grade-two defect has a canonical
finite expression:

```text
seed s:       direct2(s) - sum_i seed_reduction(s,i) tilde b_i,
actor (i,t): T_t(tilde b_i) - sum_j actor_reduction(i,t,j) tilde b_j.
```

There are exactly

```text
44 + 4*8059 = 32,280                                      (5.1)
```

such defects.  The v482 P1 semantics and (3.2) force every one to have zero
truncation through degree one; only then does v453 allow
`defect_slice(lambda,o)` to return its 36,288-coordinate degree-two character
slice without a filtered word action.  This supplies the paper
construction of both v474 operations

```text
lift2(i),
defect_slice(lambda,o),
```

without a generalized grade framework or a new span search.  It does not prove
that the resulting fresh `rho2` is in the correction image; that is the later
v474 MEMBER/NONMEMBER decision.

## 6. Claim boundary

```text
P1 DAG -> CANONICAL DEGREE-TWO LIFT: PAPER-CLOSED (conditional inputs above)
ACTUAL 8,059-ROW LIFT REPLAY:       PENDING
ACTUAL 32,280 DEFECT REPLAY:        PENDING
GRADE-TWO MEMBER/NONMEMBER:         PENDING
A0 / COMMON / COFINAL / FAKE:       NOT DECLARED
IHARA:                              NOT DECLARED
verified:                           false
```

`R07_CANONICAL_P1_DAG_DEGREE2_LIFT_V483_CANDIDATE`

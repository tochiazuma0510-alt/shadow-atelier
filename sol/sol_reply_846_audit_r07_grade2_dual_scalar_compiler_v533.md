# Sol 846 -- hostile audit of the v533 scalar defect compiler

## Ruling

`VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIR`

The scalar identities, raw-dual argument, complete 32,280-origin scan, and
streaming byte counts are correct under the premises v533 actually states.
The one defect is at the implementation boundary, not in equations
(2.1)--(2.3): the displayed two-operation API does not type or enumerate the
ancestry which v518 later needs.  A narrow receipt/signature repair is required
before implementation; no theorem, roster, or searched universe must change.

This is a conditional paper/static ruling.  It does not accept the Task554/P1
artifacts, build a map artifact, run the P1 cache, materialize a defect, close a
dual orbit, or decide grade two.  `verified=false`.

## 1. Coefficient, sign, slice, and adjoint audit

Fix the tested grade-two character `alpha`.  Expanding v533's notation against
all three v531 cases gives exactly the following coefficient streams over
`F3`.

For a seed `s`, the old coefficient of global row `O[chi]+k` is

```text
old[chi].seed_reductions[s][k],
```

and the new coefficient of `H[mu]+k` is

```text
sum_chi new[mu].origin_reductions[B[chi]+s][k].
```

For an old row `i=O[chi]+p` and actor slot `j`, the old block is

```text
shift_O[chi](old[chi].actor_transitions[p][j]),
```

and every new block `mu` contributes

```text
shift_H[mu](new[mu].origin_reductions[B[chi]+44+4*p+j]).
```

For a new row `i=H[chi]+p`, the only block is

```text
shift_H[chi](new[chi].actor_transitions[p][j]).
```

These are coefficient-for-coefficient v531 (1.1)--(1.3), including all old
and new blocks.  In each case a sparse pair `(k,c)` means the positive
reconstruction coefficient `c` of global P1 row `k`.  Since the defect is
direct side minus that reconstruction, v533's minus sign is forced; neither a
plus sign nor an inverse scale belongs in (2.1) or (2.2).

Taking the `alpha` slice commutes with this finite linear combination after the
v482 and v483/v486 lower-zero gate, so the same global coefficient stream acts
on the values `v_q[k]=<q,b_k^alpha>`.  There is no illicit use of a local old
reduction or of only one target new block.

For the actor direct side,

```text
<q,T_t b_i^alpha> = <T_t^* q,b_i^alpha>.
```

The accepted Task731 repair of the Task712 maps interprets a forward sparse
entry as source-to-destination and its adjoint by coordinate transposition.
It also fixes actor order `(1,-1,2,-2)` and right-extension without reversal.
Thus `v_(T_t^*q)[i]`, not an inverse actor and not a physical action, is the
correct first term of ActorPair.  Task719's earlier v1 release failure was in
source pinning, fixtures, strict metadata typing, and output safety; its
mathematical forward/adjoint direction was preserved and the accepted v2
ruling closes those release defects.

Accordingly Proposition 2.1 is valid exactly as stated, conditional on the
authenticated v531 streams and the accepted lower-zero/map premises.

## 2. Raw dual representatives and strict span increase

V474 requires each accepted orbit basis element to retain two distinct
objects: the normalized pivot used for echelon reduction and the unreduced raw
representative carrying its word.  With its nonreversed tuple convention,

```text
q[alpha,w] = B_alpha^*(lambda) composed with T[alpha,w].
```

Right extension by `t` gives

```text
T_t^* q[alpha,w]
  = B_alpha^*(lambda) composed with T[alpha,w] composed with T_t
  = q[alpha,w+t].
```

Therefore the five vectors in v533 (3.1) are precisely the values of the one
accepted raw representative and its four raw children.  A child is used in
the ActorPair formula even when it reduces dependently in the dual echelon;
that neither drops nor duplicates an actor defect.

For either a seed or actor origin `o`, Proposition 2.1 gives

```text
nonzero scalar = q[alpha,w](d_(alpha,o))
               = lambda(B_alpha T[alpha,w] d_(alpha,o)) != 0.
```

The separator construction has `lambda(S)=0`.  Once the exact raw primal row
on the right is materialized, it cannot lie in `S`; reduction by earlier
pivots and multiplication by a nonzero normalization scale preserve the
nonzero pairing.  Hence the physical span rises strictly.  This argument does
not apply to a normalized dual combination falsely labelled by one word, and
the repaired interface below must make that distinction machine-checkable.

## 3. Roster and EOF audit

The scan order is exact:

```text
44 seeds + 8059 * 4 actors = 44 + 32236 = 32280.
```

For every accepted raw dual pivot it evaluates the 44 SeedPair values, then
for each global row `i=0,...,8058` the four ActorPair values in actor order
`(1,-1,2,-2)`.  The old Task554 prepare roster

```text
4*44 + 4*2014 = 8232
```

is only the old grade-one packet-origin roster and is nowhere substituted for
this EOF.  Thus a character of dual rank `r_alpha` requires exactly
`32280*r_alpha` pairings, in addition to dual FIFO/child and connection EOF.
Only a MEMBER violation may stop the origin scan early; NONMEMBER cannot.

## 4. One-pass value vectors and byte counts

For fixed `alpha` and raw `q`, compute its four adjoint children first.  A
single chronological read of the 8,059 P1 cache rows can then extract the
`alpha` slice of each row and accumulate all five dot products simultaneously.
No random reopening and no eager `32280 x 36288` defect matrix is required.
The five resulting value arrays have exactly

```text
unpacked: 5 * 8059       = 40,295 bytes,
packed:   5 * ceil(8059/4) = 5 * 2015 = 10,075 bytes.
```

The packed figure is a per-vector ceiling; it is correctly stated as an upper
bound.  Likewise one packed 36,288-trit seed slice is 9,072 bytes, so

```text
44 * 9072 = 399,168 bytes per character,
4 * 399168 = 1,596,672 bytes overall.
```

These are payload counts only.  v533 correctly excludes cache backing,
covectors, sparse offsets, decoded scratch, and process overhead from any RSS
claim.  It also explicitly requires one cache pass per raw representative (or
a bounded batch), retains `32280*rank(K_alpha(lambda))` and connection EOF for
NONMEMBER, and permits `UNKNOWN_RESOURCE`; it claims no asymptotic shortcut
for a full negative terminal.

## 5. Exact narrow interface repair

The prose in v533 Section 4 names the right mathematical steps, but Section 6
publishes only

```text
scan_defect_pairings(q) -> EOF or first (a,o,w,scalar),
materialize_violation(a,o,w) -> physical row + literal ancestry.
```

This is under-typed in two linked ways.

First, a bare `q` does not bind the scanned bytes to the raw descriptor
`B_a^*(lambda) T_w`, its adjoint-parent transcript, or the separately stored
normalized pivot.  Second, `physical row + literal ancestry` does not
enumerate the complete v531 source reduction, P1 lift-DAG roots, fixed
projector/actor word, authenticated forward `B_a` map, lower-zero replay, or
the later physical echelon reduction and scale.  Moreover a function with no
`S` argument cannot itself produce the last pivot-reduction transcript.

The smallest repair is to type two joined receipts, without changing any
scalar formula:

1. `scan_defect_pairings(raw_dual)` consumes a sealed descriptor containing
   `(a,w,raw_q,lambda/B_a^* root, adjoint-parent chain)` and a distinct
   normalized-pivot reference.  A violation binds the origin, scalar, and
   exact raw-q digest.
2. `materialize_violation(violation)` returns a raw-source/raw-physical receipt
   containing the seed or `(i,t)` direct descriptor, complete ordered
   `SeedRed` or `ActRed` stream, referenced P1 lift-DAG roots, lower-zero and
   character-projector receipts, nonreversed `w`, the exact Task712-v2 forward
   `B_a` table identity/direction, both row digests, and the direct scalar
   equality.
3. The existing insertion step returns a separately sealed pivot receipt
   binding that raw-physical digest to the current `S` generation, ordered
   prior-pivot coefficients, normalization scale, pivot, and normalized row.
   V518 MEMBER back-substitution consumes the materialization and pivot
   receipts together.

This is one narrow ABI/receipt repair.  It does not authorize eager defect
materialization, normalized-dual word labels, a reduced origin roster, or an
additional theorem premise.

## Claim boundary

```text
SCALAR FORMULAS / SIGN / ADJOINT ORDER:       PAPER-CLOSED, CONDITIONAL
RAW-DUAL NONZERO -> STRICT PHYSICAL RISE:     PAPER-CLOSED, CONDITIONAL
GRADE-TWO ORIGIN COUNT:                       32,280 EXACT
ONE-PASS VALUE-VECTOR REPRESENTATION:         PAPER-CLOSED
LAZY MATERIALIZER ABI:                        REPAIR ABOVE REQUIRED
ACTUAL P1 VALUE-VECTOR PASS:                  NOT RUN
ACTUAL DEFECT / DUAL / CONNECTION EOF:        NOT RUN
GRADE2 MEMBER/NONMEMBER:                      NOT DECIDED
A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED
verified:                                     false
```

No implementation, production computation, GHA dispatch, archive operation,
or git operation was performed.  No candidate file was edited.

PASS_WITH_EXPLICIT_NARROW_REPAIR
IMPLEMENTATION_AUTHORIZATION=AUTHORIZED_ONLY_FOR_THE_V533_SCALAR_COMPILER_WITH_THE_THREE_JOINED_RAW_DUAL_MATERIALIZATION_PHYSICAL_PIVOT_RECEIPTS_SPECIFIED_IN_SECTION_5; all broader grade-two/downstream claims remain forbidden

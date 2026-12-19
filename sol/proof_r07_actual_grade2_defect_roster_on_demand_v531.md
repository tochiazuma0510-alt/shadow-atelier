# R07 actual grade-two defect roster and on-demand column source (v531)

Author: Sol / 2026-09-04

Status: finite specialization of v451, Task565 and v474 to the accepted
Task554/P1 coordinate order.  It fixes the exact global coefficient formulas
and the distinction between the old 8,232 grade-one origins and the required
32,280 grade-two origins.  It does not execute the roster, close an actor
orbit, or decide grade two.  `verified=false`.

## 1. Canonical global P1 presentation

Let `b_0,...,b_8058` be the grade-one basis in the order

```text
old character blocks, then new H^[1] character blocks,
O = (0,505,1008,1511),
H = (2014,3523,5035,6547),
end = 8059.
```

The old ranks are `(505,503,503,503)` and the new ranks are
`(1509,1512,1512,1512)`.  Write `shift_q(e)` for adding `q` to every row id in
an expression and `norm` for exact-key collection modulo three followed by
increasing row-id order.

For old character `a`, let `B_a` be the beginning of its grade-one defect
origin interval:

```text
B = (0,2064,4120,6176),
old origin(a,seed s)       = B[a]+s,                 0 <= s < 44,
old origin(a,pivot p,t_j)  = B[a]+44+4*p+j,          0 <= j < 4,
t = (1,-1,2,-2).
```

Let `old[a]` be the authenticated Task554 old record and `new[c]` the
authenticated new-character block.  The complete global seed reduction is

```text
SeedRed(s) = norm(
  sum_a shift_O[a](old[a].seed_reductions[s])
  + sum_a sum_c shift_H[c](new[c].origin_reductions[B[a]+s])
).                                                        (1.1)
```

For an old P1 row `i=O[a]+p`, the complete actor reduction is

```text
ActRed(i,t_j) = norm(
  shift_O[a](old[a].actor_transitions[p][j])
  + sum_c shift_H[c](
      new[c].origin_reductions[B[a]+44+4*p+j])
).                                                        (1.2)
```

For a new row `i=H[a]+p`, it is

```text
ActRed(i,t_j) = norm(
  shift_H[a](new[a].actor_transitions[p][j])
).                                                        (1.3)
```

These are exactly Task565 `assemble_b1_relations`.  In particular, a local
old-character reduction or one target block's origin reduction is not a
global P1 relation.  Equations (1.1)--(1.3) are determined by immutable raw
state records; a producer-created hash is not their authority.

## 2. The 32,280 complete grade-two defects

Let `tilde b_i` be the canonical lift of `b_i` through degree two.  Let
`Eval_le2(r_s)` be the registered complete evaluation of compact relator
`r_s`, and let `T_t` be the complete filtered source actor before taking the
homogeneous slice.  Define, in this exact order,

```text
D_s       = Eval_le2(r_s) - sum_i SeedRed(s)[i] tilde b_i,
             s=0,...,43,

D_(i,t_j) = T_(t_j)(tilde b_i)
             - sum_k ActRed(i,t_j)[k] tilde b_k,
             i=0,...,8058, j=0,...,3.                    (2.1)
```

The complete precision-one parts of (2.1) are zero by the independently
replayed Task554 P1 semantics, and an actual consumer must compare all 96,776
coordinates with zero.  Therefore each `D_o` has a well-defined pure
degree-two row in

```text
direct_sum_(a in C2^2) V_a,   dim V_a=36,288.
```

Apply the four registered pure-grade projectors only after that zero gate:

```text
d_(a,o) = e_a gr_2(D_o) in V_a.                         (2.2)
```

The projectors have disjoint character support and sum to the identity on the
pure grade, so all four `d_(a,o)` reconstruct `gr_2(D_o)`.  The exact origin
order is

```text
44 seed defects,
then, for each i=0,...,8058, actors (1,-1,2,-2),
origin count = 44+4*8059 = 32,280.                       (2.3)
```

The Task554 prepare roster of size

```text
sum_a (44+4*old_rank[a]) = 8,232
```

is only the old-to-new grade-one packet roster used while constructing P1.
It is not (2.3), and it cannot be used as v474's grade-two defect EOF count.

## 3. Proposition: exact v474 source summand

For character `a`, close the rows (2.2) under the four independently accepted
Task712 actor maps:

```text
H_a = span{ T[a,w] d_(a,o) : o<32280, w an actor word }.
```

Let the accepted Task712 occurrence-first map be
`B_a:V_a -> F3^48384`.  Then the nonconnection summand in v474 is exactly

```text
sum_a B_a(H_a).                                         (3.1)
```

#### Proof

The forty-four equations in (2.1) are precisely the lifted compact relator
relations.  Equations (1.2)--(1.3) enumerate one lifted actor relation for
every P1 basis row and every registered actor, so (2.3) is the complete
`44+4*rank(P1)` presentation-defect roster and contains neither an omitted
family nor an extra projected copy.  The precision-one zero comparison makes
the homogeneous passage valid.  Closing its four character components under
the exact source actors gives the four modules used in v474 Proposition 1.1;
applying the registered physical maps gives (3.1).  QED.

Combined with the v530/v485 connection artifact, the complete physical
correction image is therefore

```text
M2 = span(Conn) + sum_a B_a(H_a).                       (3.2)
```

No occurrence action is applied after physical aggregation.

## 4. On-demand construction and exact EOF contracts

The four full 32,280-row packets need not be resident.  Authenticate and
stream the raw Task554 expression records once into flat offset/coefficient
stores for (1.1)--(1.3).  `defect_slice(a,o)` then:

1. identifies the seed or `(i,t)` from (2.3);
2. obtains only the required P1 lift rows by positioned cache reads;
3. evaluates the direct side of (2.1);
4. applies the exact global reduction;
5. compares every precision-one coordinate with zero;
6. returns only the 36,288-trit row (2.2) plus its complete literal/P1
   ancestry.

For a primal closure, initialize with all 32,280 defects in order and then
offer four actor children of each accepted source pivot.  Exhaustion requires

```text
initial offers=32280,
actor offers=4*rank(H_a),
FIFO empty and all positioned coefficient streams at EOF.              (4.1)
```

For v474's dual orbit, initialize with `q[a,empty]=B_a^*(lambda)`, close it
under the four adjoint actors, and pair every accepted dual pivot with all
32,280 defects.  If its rank is `r_a`, exhaustion requires

```text
dual offers=1+4*r_a,
defect pairings=32280*r_a,
dual FIFO empty, defect scan EOF for every pivot.                        (4.2)
```

Thus a validator default or receipt using `8232*r_a` is incomplete and may
not issue NONMEMBER.  A MEMBER path may stop earlier only after the selected
primal column has been generated from (2.1), mapped through the actual
Task712 table, inserted, and retained with word-bearing ancestry.

## 5. Literal ancestry and independent replay

A seed descriptor retains the literal compact relator and the full
`SeedRed(s)` stream.  An actor descriptor retains `i`, `t`, the P1 lift DAG
root and the full `ActRed(i,t)` stream.  Actor-orbit descendants retain the
nonreversed tuple convention of v474/v518.  Physical normalization records
remain separate from these raw descriptors.

The nonimporting checker reconstructs (1.1)--(1.3) independently from the
five raw Task554 bodies, compares all 44 seed and 32,236 actor expressions,
replays every requested (and at NONMEMBER every) precision-one zero equality,
checks the projector resolution, and uses the cross-checked Task712 maps in
the stated direction.  Hashes, counts, or the old 8,232 roster alone do not
replace those comparisons.

## 6. Consequence and open implementation boundary

This fixes the exact source of every v474 defect/actor physical column and
removes the roster ambiguity in the current targeted consumer.  It is a
finite deterministic compiler from already authenticated raw states and the
P1 lift cache.  The remaining work is implementation, actual replay, and an
independent terminal—not another source theorem.

```text
GLOBAL P1 RELATION FORMULAS:        CLOSED
GRADE2 DEFECT ROSTER:               32,280 EXACT
OLD 8,232-AS-GRADE2-EOF:            FORBIDDEN
ON-DEMAND DEFECT COMPILER:          PAPER-CLOSED
ACTUAL DEFECT/ORBIT REPLAY:         NOT RUN
GRADE2 MEMBER/NONMEMBER:            NOT RUN
A0/COMMON/COFINAL/FAKE/IHARA:       NOT DECLARED
verified=false
```

`R07_ACTUAL_GRADE2_DEFECT_ROSTER_ON_DEMAND_V531_CANDIDATE`

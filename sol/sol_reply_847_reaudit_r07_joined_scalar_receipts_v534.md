# Sol 847 -- narrow re-audit of joined scalar-violation receipts v534

## Disposition

`VERDICT=PASS`

V534 closes exactly the ABI gap isolated by Task846 Section 5.  Its join is

```text
RawDual -> Violation -> RawMaterialization -> PhysicalPivot,
```

with `DualPivot` retained as a separate reduction object referring back to the
same `RawDual`.  No v533 scalar formula, origin order, or NONMEMBER exhaustion
condition is changed.  I found no remaining load-bearing omission within the
commissioned narrow scope.

## 1. Raw dual versus normalized pivot

`RawDual(n,a,w)` binds the separator generation, `lambda` digest, character,
root `B_a^*` table, nonreversed adjoint-parent chain, every actor-table identity
along `w`, and the packed raw `q` location/digest.  Its root and successor
checks reconstruct exactly

```text
q_(a,empty) = B_a^*(lambda),
q_(a,w+t)   = T_(a,t)^* q_(a,w).
```

`DualPivot` is separately sealed and binds its reduction, lead, scale, and
normalized-pivot digest to `raw_dual_sha256`.  Pairing and child-generation
records are expressly required to name `RawDual`, never the normalized row or
an insertion id.  Since the raw record contains `n` and `lambda_sha256`, and
the later physical receipt must use `S_generation_before=n`, the raw and
physical sides are tied to the same separator generation without conflating
their two echelon roles.

This is exactly the v474 distinction: a normalized pivot may be a linear
combination with no single word, while the accepted independent raw offer
retains the word-bearing representative.

## 2. Exact scalar origin and global relation

The scalar HEAD fixes the P1 terminal/cache identity, all five value-vector
digests, independently reconstructible global `SeedRed`/`ActRed` stream
digests, actor order, whole-record cursor, and rolling scalar chain.  The fixed
ordering uniquely means

```text
origin_id=s                         for 0 <= s < 44,
origin_id=44+4*i+j                  for 0 <= i < 8059,
                                    j in actor order (1,-1,2,-2).
```

A violation carries both `origin_id` and its typed seed or `(basis_i,actor)`
descriptor, plus the exact global relation-stream digest.  Materialization
then supplies the complete canonical coefficient stream itself; the checker
reconstructs that stream from the v531 authority rather than trusting the
digest.  Thus the violation cannot be redirected to one of the old 8,232
grade-one packet origins or to a local/one-block reduction.

The zero terminal remains exactly

```text
44 seed pairings + 32,236 actor pairings = 32,280,
```

with cache-pass and coefficient-stream EOF.  Actor scalars use the appropriate
raw child value vector even if that child later reduces dependently as a dual
offer; no actor child is lost or duplicated.

## 3. Materialization and the pairing join

`RawMaterialization` now contains every layer missing from the v533 shorthand:

- the exact compact seed or `(basis_i,t)` direct-side descriptor;
- the complete ordered global reduction and every referenced P1 lift-DAG root;
- independent reconstruction of the full precision-two source row and the
  complete 96,776-coordinate lower-zero comparison;
- the fixed projector receipt and packed 36,288-trit character defect;
- the nonreversed word path with each accepted forward `T` table identity;
- the occurrence-first forward `B_a` identity and raw 48,384-trit physical
  row; and
- independent recomputation of both sides of

```text
<q_(a,w),d_(a,o)> = <lambda,B_a T_(a,w)d_(a,o)>
                   = Violation.scalar in {1,2}.
```

This is sufficient to reverse through `B_a`, the actor path, projector,
complete v531 defect relation, P1 DAG, and literal origin exactly in the order
required by v518.  No inverse physical map or normalized-dual word label is
introduced.

## 4. Physical pivot and strict rise

`PhysicalPivot` separately binds the raw materialization/physical-row digests,
the authenticated current `S` generation and head, rank before, ordered prior
pivot coefficients, actual remainder/lead, normalization scale, normalized
row/pivot, and the new `S` head and rank.  These are precisely the physical
reduction data needed by v518 back-substitution.

Because the separator receipt gives `lambda(S_n)=0`, exact reduction

```text
r = G - sum_p c_p S_p
```

has

```text
lambda(r)=lambda(G)=Violation.scalar != 0.
```

Hence `r` is nonzero and the authenticated echelon transition must satisfy
`rank_after=rank_before+1`.  If the stored row is `sigma*r`, its pairing is
`sigma*Violation.scalar`, not necessarily the unscaled scalar.  V534 states
this distinction explicitly and requires the checker to recompute the scaled
equality.  It therefore avoids the exact false equality warned about in
Task847.

## 5. Independent checking and unchanged boundary

The checker obligations are sufficient and noncircular: independently rebuild
the raw adjoint chain, all five P1 vectors and scalars, the complete v531
relation/lower-zero equality, projector, forward actor path, forward `B_a`,
both scalar pairings, and the current-`S` reduction/scale/rank transition.  Its
failure list rejects a generation mismatch, normalized-dual substitution,
truncated stream, reversed word, wrong table direction, dependent remainder,
or broken digest join rather than promoting any of them to a terminal.

V534 leaves v533 equations (2.1)--(2.3) intact.  For NONMEMBER it still
requires every accepted raw dual pivot to reach all 32,280 scalar records,
coefficient-stream EOF, P1-cache-pass EOF, dual FIFO EOF, and the independent
connection EOF inherited from v474.  The receipts add no eager defect matrix
and no shortcut to a negative result.

## Boundary

```text
V533 SCALAR FORMULAS:                    UNCHANGED; CONDITIONAL PAPER-CLOSED
JOINED RAW-DUAL/MATERIALIZATION/PIVOT ABI: PAPER-CLOSED
ACTUAL IMPLEMENTATION OR CACHE PASS:      NOT RUN
ACTUAL DEFECT/DUAL/CONNECTION EOF:         NOT RUN
GRADE2 MEMBER/NONMEMBER:                   NOT DECIDED
A0 / COMMON / COMPATIBLE LIFT:             NOT DECLARED
FAKE / IHARA:                              NOT DECLARED
verified:                                  false
```

No candidate, implementation, production artifact, GHA state, or git state
was changed.

PASS / IMPLEMENTATION_AUTHORIZED=yes

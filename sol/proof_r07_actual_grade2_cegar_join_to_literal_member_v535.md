# R07 actual grade-two CEGAR join to a literal MEMBER (v535)

Author: root Sol / 2026-09-04

Status: exact composition theorem and production state boundary.  This note
does not run the completed P1 cache, accept the endpoint residual, construct a
physical connection artifact, or decide MEMBER/NONMEMBER.  It identifies the
shortest noncircular route from those finite parents to the v518 literal word.
`verified=false`.

## 1. Fixed parents and the two distinct jobs

Work over `k=F_3`.  Use the fixed physical spaces

```text
L = k^32260,        P = k^48384.
```

The complete P1 parent has 8,059 chronological rows.  For its lower/physical
pair `(ell_i,g_i) in L x P`, lower-first elimination gives a path-bearing list
`Conn` satisfying

```text
span(Conn) = g(ker ell).                              (1.1)
```

This is the sole job of the v530 physical-connection pass.  It does not build
the actor closure and it does not decide the target residual.

Independently, v531 gives exactly 32,280 pure grade-two defect origins

```text
d_(a,o) in k^36288,   a=0,1,2,3,  o=0,...,32279,
```

and the accepted forward tables give

```text
G(a,w,o) = B_a T_(a,w) d_(a,o) in P.                 (1.2)
```

The complete correction image is therefore

```text
M2 = span(Conn) + span{G(a,w,o)}.                    (1.3)
```

Equations (1.1) and (1.2) have different jobs.  `Conn` is constructed once;
the rows (1.2) are constructed only when a scalar violation requests them.
No inverse physical map and no completed primal actor closure are needed for
this targeted route.

## 2. Production state and canonical separator

Let `rho2 in P` be the fixed endpoint residual under test.  Initialize a
path-bearing physical echelon `S_0` by inserting `Conn` in its authenticated
order.  More generally the atomic state at generation `n` is

```text
State_n = (
  rho2_parent,
  Conn_parent,
  S_n packed pivot store and ordered reduction transcript,
  rank(S_n), S_head_n,
  generation=n
),
```

where every pivot retains either a connection origin or a v534
`RawMaterialization` origin.  In particular `S_n <= M2`.

Solve in the registered coordinate order

```text
lambda(S_n)=0,       lambda(rho2)=1.                 (2.1)
```

The separator parent binds the complete file-backed `S_n` roster, rank,
coordinate order, `S_head_n`, `rho2` digest, canonical row-reduction
transcript and the resulting packed lambda.

- If (2.1) is inconsistent, the same elimination transcript expresses
  `rho2` in `S_n`; this is the MEMBER branch.
- If (2.1) is consistent, its canonical solution starts one dual search at
  generation `n`.

No lambda supplied independently of this parent is admissible.

## 3. One separator generation

For each character `a` the root raw dual is

```text
q_(a,empty) = B_a^* lambda.
```

Close the raw representatives under right extension by the four adjoints in
the exact order `(1,-1,2,-2)`.  Raw word nodes and normalized dual pivots are
kept distinct as in v534.  For every accepted raw representative
`q_(a,w)`, the v533/v534 scalar primitive scans the exact origin order

```text
44 seeds, then 4*8059 actors = 32280 origins.          (3.1)
```

There are two possible returns.

1. `ScalarEOF`: every pairing with all defects is zero.  Continue the dual
   FIFO.  Only four exhausted FIFO/child/ScalarEOF transcripts, together with
   connection EOF, can terminate NONMEMBER.
2. `Violation(a,w,o,s)`, `s in {1,2}`: invoke the v531 materializer on the
   named origin and raw word.  It constructs (1.2), proves the 96,776-entry
   lower part is zero, and checks

   ```text
   <q_(a,w),d_(a,o)> = <lambda,G(a,w,o)> = s.         (3.2)
   ```

   Offer `G(a,w,o)` to `S_n` and emit the separate v534 PhysicalPivot.
   Commit the new state as `S_(n+1)` and discard the incomplete dual search;
   the next lambda must be solved against the enlarged span.

The safe durable boundaries are a whole physical-pivot commit, a whole raw
dual insertion, or a whole scalar record.  A resource stop at any other point
rolls back to the preceding boundary and is `UNKNOWN_RESOURCE`, never a
decision.

## 4. Strict-rise and exact decision theorem

### Theorem 4.1 (joined CEGAR terminal)

Assume:

1. the endpoint `rho2`, complete P1, Task554, Task712 and connection parents
   pass their named independent validators;
2. the separator, RawDual/DualPivot, scalar, materialization and physical
   pivot receipts pass the independent v534 replay; and
3. resource limits do not stop the finite loop.

Then the joined state machine returns exactly one of:

```text
MEMBER:    rho2 in M2, with complete path-bearing coefficients;
NONMEMBER: rho2 notin M2, with one separating lambda and four orbit EOFs.
```

It performs at most `48384-rank(S_0)+1` separator solves.

#### Proof

By (1.1), `S_0 <= M2`.  Suppose generation `n` returns a violation.  The
separator kills `S_n`, while (3.2) is nonzero.  Hence `G(a,w,o)` is outside
`S_n`; its authenticated insertion raises rank exactly once and still leaves
`S_(n+1) <= M2`.  Thus there are at most `48384-rank(S_0)` such generations.

If (2.1) becomes inconsistent, exact back-substitution gives `rho2 in S_n`,
hence `rho2 in M2`.  Otherwise, if all connection checks and all four finite
dual orbits end in complete scalar EOFs, v474 Theorem 2.1 says that lambda
kills every generator in (1.3), hence kills `M2`; since
`lambda(rho2)=1`, the target is not in `M2`.  These outcomes are disjoint and
exhaustive under the no-resource-stop hypothesis.  This is v474 Theorem 3.1
with every abstract oracle replaced by the joined v530/v531/v534 receipts.
QED.

## 5. MEMBER gives the explicit literal word

### Theorem 5.1 (actual MEMBER to v518)

Under the MEMBER branch of Theorem 4.1, independent replay of the physical
back-substitution produces an accepted v518 targeted MEMBER ancestry and
therefore one ordered literal relative correction word.

#### Proof

Every `S_n` pivot has exactly one of two origins.

- A connection pivot expands through its dependent P1 offer, lower-first
  reductions and canonical P1 lift DAG.
- A violation pivot expands through PhysicalPivot, RawMaterialization,
  `B_a`, the nonreversed forward actor word, the exact v531 defect relation,
  P1 lift roots and compact relator/basis literals.

Reverse the MEMBER echelon transcript and recursively substitute those two
origin types.  v534 Proposition 5.1 proves that no normalized dual is ever
mislabelled by a raw word, and v518 Theorem 5.1 then compiles the resulting
coefficients to a literal word whose physical grade-two value is `rho2` and
whose lower part is zero.  QED.

Thus A4's full word-independent successor closure is **not** a prerequisite
for the first coarse literal MEMBER.  A4/physical-jet saturation is required
afterwards for the v526/v504 passage from that one coarse member to a
compatible cofinal family.

## 6. No-circularity and remaining finite gates

The direct dependency chain is now:

```text
complete P1
  -> v530 Conn
  -> initialize S and solve separator
  -> v533 scalar violation
  -> v531/v534 on-demand materialization and physical insertion
  -> MEMBER coefficients
  -> v518 literal word.
```

The materializer uses only Task554, the complete P1 cache and accepted
Task712 forward tables.  It does not consume A4, a pre-existing physical
closure, or the desired MEMBER; hence the chain is noncircular.

The remaining actual gates are exactly:

```text
J0  accepted endpoint-rho2 parent and adapter,
J1  cross-checked complete Conn artifact,
J2  implemented/cross-checked v531 RawMaterialization + PhysicalPivot owner,
J3  implemented/cross-checked separator/orbit/CEGAR driver,
J4  one actual MEMBER (or complete NONMEMBER) terminal,
J5  for a cofinal lift only: A4/P1 physical-jet saturation on every edge.
```

At the present checkpoint, the P1 bytes are complete.  J0 has a concrete
endpoint-signature candidate: artifact `9925190479` contains packed
`rho2.bin` of 12,096 bytes with SHA-256
`b41b9e69fc1257bb1542062a2496bc94bd3cbe6b01e03aba653dae2e4af17c2e`
and dense 48,384-coordinate expansion of SHA-256
`abfafbc7521af43c75f1b5a73a6da5d37b90ec1648b649401d684a58cf16752e`.
Its independent endpoint checker compared all 32,260 lower and 48,384 top
coordinates, but its own manifest says `cross_checked=false`,
`direct_occurrence_replay=false` and `A0=false`; it is therefore an exact
target input for a conditional CEGAR run, not yet the accepted J0 premise or
a full A0 point.  J1 is in physical-v4 repair; the scalar half of J3 is in
v13 audit; J2 and the joined driver half of J3 remain implementation gates.
A resource stop preserves all mathematical claims and returns UNKNOWN.

```text
JOINED CEGAR CORRECTNESS/TERMINATION:     PAPER-CLOSED
MEMBER -> V518 LITERAL WORD:              PAPER-CLOSED
FIRST COARSE MEMBER REQUIRES FULL A4:     NO
COFINAL FAMILY REQUIRES SATURATION:       YES
ACTUAL J1--J4 TERMINAL:                   OPEN
FAKE/IHARA:                               NOT DECLARED
verified=false
```

`R07_ACTUAL_GRADE2_CEGAR_JOIN_TO_LITERAL_MEMBER_V535_CANDIDATE`

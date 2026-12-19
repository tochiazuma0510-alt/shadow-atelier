# R07 joined scalar-violation receipts (v534)

Author: root Sol / 2026-09-04

Status: the exact narrow ABI repair required by hostile Task846 for the v533
scalar defect compiler.  This note changes no scalar formula, origin roster,
operator or decision theorem.  It makes a nonzero scalar usable by the v518
literal back-substitution by joining the raw dual, materialized raw row and
physical pivot receipts.  No actual cache pass, grade-two decision, A0,
COMMON, compatible lift, fake or Ihara result is asserted. `verified=false`.

## 1. Sealed raw-dual receipt

Fix one v474 separator generation `n`, its canonical
`lambda in (F3^48384)^*`, and a character `a`.  An accepted dual offer stores
two different objects; they must never be conflated.

The word-bearing object is the canonical record

```text
RawDual(n,a,w) = {
  separator_generation, lambda_sha256,
  character=a,
  B_adj_table_identity,
  word_node=(root | (parent_raw_dual_sha256, appended_actor)),
  actor_table_identities_along_w,
  raw_q_packed_sha256,
  raw_q_packed_offset/length,
  raw_predecessor_sha256
}
```

where the root checker reconstructs

```text
q_(a,empty)=B_a^*(lambda),
```

and a nonroot checker reconstructs

```text
q_(a,w+t)=T_(a,t)^* q_(a,w).                          (1.1)
```

The topological parent chain defines the nonreversed tuple
`w=(t_1,...,t_m)` and therefore

```text
q_(a,w)=B_a^*(lambda) T_(a,t_1)...T_(a,t_m).          (1.2)
```

The reduction object is separately sealed as

```text
DualPivot(raw_dual_sha256, prior_pivot_coefficients,
          remainder_sha256, lead, scale, normalized_pivot_sha256,
          insertion_id, dual_rank_after).
```

It proves only that the raw offer is independent and records the normalized
row used to reduce later offers.  Defect pairings and child generation name
`RawDual`, never the normalized row or its insertion id alone.

## 2. Complete scalar-scan receipt

For a sealed `RawDual(n,a,w)`, one chronological pass over the accepted P1
cache constructs the five value vectors

```text
v_q, v_(T_1^*q), v_(T_-1^*q), v_(T_2^*q), v_(T_-2^*q).
```

The scan HEAD binds the exact P1 terminal manifest/cache digest, all five
packed value-vector digests, the Task554-derived global SeedRed/ActRed stream
digests, actor order `(1,-1,2,-2)`, next origin and a rolling scalar digest.
The only safe cursors are after a whole scalar record.  In the fixed order it
emits

```text
44 SeedPair(q,s),
then ActorPair(q,i,t) for i=0,...,8058 and t=(1,-1,2,-2).
```

An EOF receipt has exactly

```text
raw_dual_sha256,
origins=32280,
seed_pairings=44,
actor_pairings=32236,
next_origin=32280,
coefficient_stream_eof=true,
p1_cache_pass_eof=true,
rolling_scalar_sha256.
```

It certifies zero only if every recorded scalar is zero.  A first-violation
receipt instead has the exact key set

```text
Violation = {
  raw_dual_sha256, character, word_node_sha256,
  origin_id,
  origin_kind=(seed | actor),
  seed | (basis_i,actor),
  scalar in {1,2},
  scalar_prefix_digest,
  p1_cache_manifest_sha256,
  global_relation_stream_sha256
}.
```

For an actor origin the direct value uses the corresponding one of the four
already-computed child vectors, whether or not that child later becomes a
dual pivot.  The violation does not claim a physical row exists until Section
3 is completed.

## 3. Raw source and raw physical materialization

`materialize_violation(Violation)` reconstructs the named v531 defect, never a
row chosen from its digest.  Its sealed result contains the following joined
data.

1. The source-origin record is either the compact relator `s`, or the exact
   pair `(basis_i,t)`.  It binds the direct-side evaluation/lift descriptor and
   the complete canonical `SeedRed(s)` or `ActRed(i,t)` coefficient stream.
2. Every nonzero coefficient names the corresponding global P1 row and its
   authenticated lift-DAG root.  Positioned P1-cache reads reconstruct the
   full reduced source row through degree two.
3. The complete 96,776-coordinate precision-one defect is compared with zero;
   the receipt binds its dense digest, zero count `96776`, and both direct and
   reconstructed-side ancestry.  Character projection is allowed only after
   the fixed four-projector resolution receipt, and yields the packed
   36,288-trit source defect `d_(a,o)` with its own digest.
4. The nonreversed actor chain of `RawDual` is applied in the forward direction
   to obtain `T_(a,w)d_(a,o)`.  Each edge binds the exact accepted Task712-v2
   forward actor table identity.  The accepted occurrence-first `B_a` table is
   then applied once, producing the raw 48,384-trit physical row

   ```text
   G=B_a T_(a,w)d_(a,o).                              (3.1)
   ```

5. The joined receipt binds `raw_q`, `lambda`, `d_(a,o)` and `G`, and records
   the two independently recomputed equal nonzero scalars

   ```text
   <q_(a,w),d_(a,o)> = <lambda,G> = Violation.scalar. (3.2)
   ```

Thus the materialization terminal is

```text
RawMaterialization(
  violation_sha256, source_origin_and_relation,
  ordered_p1_lift_roots, lower_zero_receipt,
  projector_receipt, raw_source_sha256,
  word_path_and_forward_T_tables, acted_source_sha256,
  forward_B_table_identity, raw_physical_sha256,
  scalar_equality_receipt).
```

It contains no physical normalization and makes no assertion about the
current span `S`.

## 4. Separate physical-pivot receipt

Let the materialized raw row be offered to the current authenticated physical
echelon `S_n`, for the same separator generation.  The insertion result is
sealed separately as

```text
PhysicalPivot(
  raw_materialization_sha256,
  raw_physical_sha256,
  S_generation_before, S_head_sha256_before, rank_before,
  ordered_prior_pivot_coefficients,
  remainder_sha256, actual_lead, normalization_scale,
  normalized_row_sha256, pivot_id,
  S_generation_after, S_head_sha256_after, rank_after).
```

It must check

```text
rank_after=rank_before+1,
normalization_scale in {1,2},
lambda(remainder)=lambda(G)=Violation.scalar != 0.    (4.1)
```

The first equality in (4.1) uses `lambda(S_n)=0`, already bound by the
separator receipt.  It prevents a scalar violation from being discarded as a
dependent physical row.  The normalized-row pairing may differ from the raw
scalar by the recorded nonzero normalization scale; the checker recomputes
that scaled equality rather than requiring bytewise equality of the two
rows.

## 5. Joined theorem and MEMBER ancestry

### Proposition 5.1

For every accepted `RawDual`, a nonzero v533 scalar followed by valid
`RawMaterialization` and `PhysicalPivot` receipts increases the v474 physical
span strictly and supplies complete v518 word-bearing ancestry.

**Proof.** Task846 and v533 Proposition 2.1 give

```text
Violation.scalar
 = <q_(a,w),d_(a,o)>
 = <lambda,B_a T_(a,w)d_(a,o)>.
```

The separator kills all rows of `S_n`, while the displayed scalar is nonzero;
therefore (3.1) is outside `S_n`.  Exact echelon reduction preserves its
nonzero pairing and must add one pivot, proving strict increase and (4.1).
The materialization receipt expands (3.1) successively through `B_a`, the
nonreversed actor path, the exact v531 defect relation, the P1 lift DAGs and
the compact relator/basis literals.  The pivot receipt then expands its
normalization and all prior physical reductions.  These are exactly the
reverse layers required by v518, so MEMBER back-substitution can consume the
two receipts without an inverse physical map or an anonymous generated row.
QED.

## 6. Independent checker and failure boundary

The checker shares immutable source artifacts but no producer executable
helper.  It must independently:

1. reconstruct (1.1)--(1.2) and keep raw and normalized dual objects distinct;
2. recompute all five P1 value vectors and every scalar up to the violation or
   all 32,280 values at EOF;
3. rebuild the complete global v531 relation and its 96,776-coordinate zero
   gate;
4. replay the projector, forward actor path and forward `B_a` table entry by
   entry;
5. check both pairings in (3.2); and
6. replay the current-`S` reduction, scale and rank transition in (4.1).

A missing parent, wrong separator generation, normalized-dual word label,
incomplete coefficient stream, early scalar EOF, failed lower-zero equality,
reversed actor word, table-direction mismatch, dependent physical remainder,
or missing joined digest is `REJECTED` or `UNKNOWN_RESOURCE`.  None may be
converted to MEMBER or NONMEMBER.

```text
V533 SCALAR IDENTITIES:                    UNCHANGED; PAPER-CLOSED
RAW-DUAL RECEIPT:                          EXACTLY TYPED
RAW MATERIALIZATION RECEIPT:              EXACTLY TYPED
SEPARATE PHYSICAL-PIVOT RECEIPT:           EXACTLY TYPED
JOINED STRICT-RISE/LITERAL ANCESTRY:       PAPER-CLOSED
ACTUAL IMPLEMENTATION/P1 CACHE PASS:       NOT RUN
GRADE2 MEMBER/NONMEMBER:                   NOT DECIDED
A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA:      NOT DECLARED
verified=false
```

`R07_GRADE2_JOINED_SCALAR_VIOLATION_RECEIPTS_V534_CANDIDATE`

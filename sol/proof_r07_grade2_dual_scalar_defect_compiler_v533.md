# R07 grade-two dual scalar defect compiler (v533)

Author: root Sol / 2026-09-04

Status: exact result-dependent replacement for eagerly materializing all
32,280 source defect rows during a v474 dual scan.  It uses the global
relations fixed in v531 and the actor adjoints fixed by Task712.  It does not
run the actual P1 cache, decide grade two, or prove A0, a lift, fake, or Ihara.
`verified=false`.

## 1. Data and notation

Fix a character `a`.  Let

```text
b_i^a = e_a gr_2(tilde b_i) in V_a,       0 <= i < 8059,
dim V_a = 36288.
```

For a covector `q in V_a*`, define its P1 value vector

```text
v_q[i] = <q,b_i^a> in F3.                              (1.1)
```

Let `R_s=SeedRed(s)` and `R_(i,t)=ActRed(i,t)` be the exact sparse global
coefficient streams of v531 (1.1)--(1.3).  Let

```text
z_s^a = e_a gr_2(Eval_le2(r_s)),
T_t   = Task712's associated-grade actor on V_a.
```

The already established componentwise P1 theorem v482, together with the
canonical-lift truncation theorem v483/v486, proves that all global seed and
actor defects have zero complete precision-one part, conditional on the
accepted semantic and lift receipts.  This logical zero gate remains a
required input; the formulas below do not infer it from a top-degree scalar.

## 2. Exact scalar formulas

For every `q`, seed `s`, row `i`, and actor `t`, put

```text
SeedPair(q,s)
  = <q,z_s^a> - sum_(k,c in R_s) c v_q[k],             (2.1)

ActorPair(q,i,t)
  = v_(T_t^* q)[i] - sum_(k,c in R_(i,t)) c v_q[k].   (2.2)
```

### Proposition 2.1

The formulas are precisely the pairings with the 32,280 v531 defects:

```text
SeedPair(q,s)     = <q,d_(a,s)>,
ActorPair(q,i,t)  = <q,d_(a,i,t)>.                    (2.3)
```

**Proof.** By v531 (2.1), after the lower-zero gate,

```text
d_(a,s) = z_s^a - sum_k R_s[k] b_k^a.
```

Pairing with `q` gives (2.1).  Likewise

```text
d_(a,i,t) = T_t b_i^a - sum_k R_(i,t)[k] b_k^a.
```

The adjoint identity accepted for the full Task712 table gives

```text
<q,T_t b_i^a> = <T_t^*q,b_i^a> = v_(T_t^*q)[i],
```

and linearity gives (2.2). QED.

No physical map and no inverse occurs in this calculation.

## 3. Complete dual scan without an eager defect matrix

Suppose the v474 dual orbit accepts one raw representative `q=q[a,w]`.
Compute, by chronological streaming of the P1 cache,

```text
v_q,
v_(T_1^*q), v_(T_-1^*q), v_(T_2^*q), v_(T_-2^*q).    (3.1)
```

The four children in (3.1) are the same raw actor children already required
by the orbit FIFO; they are used whether or not they become new normalized
dual pivots.  Then scan in the exact global origin order:

```text
44 SeedPair values,
for i=0,...,8058: four ActorPair values in order (1,-1,2,-2).
```

This produces exactly 32,280 scalar tests.  Sparse relation streams are read
by fixed offsets; they need not be expanded into dense 8,059-coordinate rows.
At a zero pass discard the five value vectors and advance to the next raw
dual representative.  A successful NONMEMBER receipt still requires

```text
pairings = 32280 * rank(K_a(lambda))
```

for each character and complete connection EOF.  Thus the compiler changes
representation, not the searched universe or the negative criterion.

The memory needed for (3.1), if stored as unpacked trits, is only
`5*8059=40,295` bytes plus the current covectors and sparse offsets.  Packed,
it is at most `5*2015=10,075` bytes.  The P1 cache remains read-only and
file-backed.  These are row-storage counts, not an RSS promise.

## 4. Lazy primal materialization at the first violation

If every scalar is zero, no primal defect row is needed.  If the first
nonzero scalar occurs at origin `o`, then and only then:

1. reconstruct the corresponding complete v531 direct side;
2. subtract its exact global P1 reduction using positioned cache reads;
3. replay the complete precision-one zero equality;
4. take the `a` character slice;
5. apply the recorded primal actor word `w` in v474's nonreversed convention;
6. apply Task712 `B_a`; and
7. insert that one explicit 48,384-trit physical row into `S` with the full
   origin/reduction/word ancestry.

By Proposition 2.1 the nonzero scalar is the pairing of `lambda` with exactly
this row.  Therefore the row is outside the current span killed by `lambda`,
so the v474 strict-dimension-rise argument remains valid.  V518 then compiles
the retained ancestry to the corresponding literal word on a MEMBER path.

## 5. Seed-side cache and exact costs

The 44 direct seed slices `z_s^a` do not depend on `q`.  They may be generated
once per character from the pinned compact relators and stored canonically in
packed form:

```text
44 * (36288/4) = 399,168 bytes per character,
1,596,672 bytes for all four characters.                (5.1)
```

Alternatively they may be regenerated on demand.  Equation (5.1) is a hard
payload size, not a claim that caching is always faster.

The dominant result-dependent operation is obtaining the five 8,059-value
vectors in (3.1), equivalently applying the transpose of the P1 character
matrix to five covectors.  A consumer must implement this as one sequential
cache pass per raw `q` (or a bounded batch of covectors), not 40,295 separate
cache openings.  This does not guarantee a small dual orbit; an exhausted
large orbit remains honestly expensive and may stop `UNKNOWN_RESOURCE`.

## 6. Checker and receipt boundary

The independent checker reconstructs the global coefficient streams from all
five Task554 bodies, replays the v482/v483 lower-zero premises, independently
computes (1.1), actor adjoints and every scalar in (2.1)--(2.2), and checks the
32,280-per-pivot EOF.  For every emitted violation it also materializes the
full source and physical row and checks the displayed scalar directly.  A
digest or zero count alone is insufficient.

This gives the targeted owner two exact operations:

```text
scan_defect_pairings(q) -> EOF or first (a,o,w,nonzero scalar),
materialize_violation(a,o,w) -> one physical row + literal ancestry.
```

The former is allowed to return NONMEMBER evidence only after complete EOF;
the latter is mandatory before a violation can enlarge the MEMBER span.

```text
ALL 32,280 DEFECT PAIRINGS:          EXACT SCALAR FORMULAS CLOSED
EAGER 32,280 x 36,288 MATRIX:        NOT REQUIRED
SEARCHED ORIGIN UNIVERSE:            UNCHANGED
LAZY FIRST-VIOLATION PHYSICAL ROW:   PAPER-CLOSED
ACTUAL P1 VALUE-VECTOR PASS:         NOT RUN
ACTUAL DEFECT/ORBIT EOF:             NOT RUN
GRADE2/A0/LIFT/FAKE/IHARA:           NOT DECLARED
verified=false
```

`R07_GRADE2_DUAL_SCALAR_DEFECT_COMPILER_V533_CANDIDATE`

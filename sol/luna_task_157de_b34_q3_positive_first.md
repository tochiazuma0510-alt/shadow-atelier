# Luna task 157de — PB4/PB3 q=3 positive-first fast lane

Date: 2026-08-18

## Purpose

Implement a versioned, fail-closed positive-first lane parallel to the already
running 157da PB5 campaign. It must decide the exact same preregistered direct
word universe using one PB4 exponent-three quotient and no PB5 construction.

This lane is an optimization/fallback. Do not edit or weaken the frozen 157da
producer/checker/driver, and do not interfere with GHA run `32130974887`.

## Role and authorized files

You are Luna. Authorized files only:

1. `search/d972_b34_q3_positive_first_v1.g`
2. `search/check_d972_b34_q3_positive_first_v1.py`
3. `search/d972_b34_q3_positive_first_driver_v1.g`
4. `sol/luna_reply_157de_b34_q3_positive_first.md`

No workflow edit, Git/GHA, local GAP, heavy/parallel Python, or modification of
any existing mathematical file. A single lightweight checker self-test is
allowed only if needed; otherwise leave runtime to GHA.

## Frozen reference

The mathematical predicate and direct universe must be extensionally identical
to frozen 157da:

```text
search/d972_b345_q3_chief_v1.g
  459c9b1728316a064644ce2e658c0e09dd06b0722fab3e767aaf6f51ebb91d45
search/check_d972_b345_q3_chief_v1.py
  9864e55f6e0ee1ae8100788e5ba127ef95bffd62535c3aa23a192cde6109cfcb
```

Use a new schema/name; never emit a 157da receipt while omitting its PB5 fields.

## Mathematical construction

Construct the same direct presentations and formula gates, but production makes
exactly one heavy quotient call:

```gap
PqEpimorphism(PB4 : Prime:=3, ClassBound:=4, Exponent:=3)
```

Require ANUPQ 3.3.3, exponent 3, and returned nilpotency class at most 3.
Levi--van der Waerden closes the class-four bound exactly as in 157da.

Let the marked PB4 pair order be
`(12,13,14,23,24,34)`. Recover Pi3[3] from the endpoint insertion image with
indices `(12,13,23) = [1,2,4]`, and construct/check the strand-4 deletion
retraction. Replay the endpoint compositions and bind the theorem
`i^-1 N_4(3)=N_3(3)`. No separate PB3 ANUPQ call is allowed.

Reconstruct the same actual coarse Q0/Q4, no-common-C3 direct pullbacks,
order-27 coarse-trivial correction fibre, normalized GT orbit
`n=0..9`, and complete universe

```text
{1,2,4,5,7,8} x {1..27} = 162.
```

Copy/rederive all exact direct gates without semantic change:

1. roof;
2. full/non-gentle charmingness in the fine Q0 x B(2,3) quotient;
3. two hexagons;
4. direct ordered A.18 pentagon in Q4 x Pi4[3];
5. onto Q0 and B2;
6. Q4/Pi4 settlement, with small-factor structural tests and at most one
   positive global assertion.

Retain fixed-context/onto/settlement caches, bounded canonical power words,
lazy candidate materialization, and first-witness exit. `Dtilde` remains nullable
diagnostic only. Do not construct Q5, Pi5, PB5 pc tables, K5 maps, or typed d2.

## Exact terminals

Use exactly two mathematical terminals plus an honest resource token:

```text
B34_Q3_TYPED_SIGN_EXACT_WITH_WORD_CORRECTION
B34_Q3_DIRECT_162_NEGATIVE_NEEDS_B5_D2
B34_Q3_UNKNOWN_RESOURCE
```

Positive is the same actual finite-stage outside typed lift as 157da's positive
terminal; make that bridge explicit in the receipt/checker. Negative means only
that the complete direct 162 universe failed and PB5 typed d2 is next; it is not
a finite obstruction and not A/B.

## Independent checker

The checker must not trust producer booleans or import/execute the GAP producer.
It may reuse concepts but must independently reconstruct:

- formula/coface/deletion data and canonical JSON digest;
- P/G9/H9 no-C3 proof and all 24 factor memberships;
- Pi4/Pi3 pc collectors and endpoint retraction;
- B2 exact order 27 and equality with exported correction values;
- normalized order-nine GT orbit and every fibre rebase;
- every evaluated candidate's roof/charming/hex/pentagon/onto/settled bitsets,
  including a complete empty settled bitset on negative;
- bidirectional terminal binding.

The checker should use the same bounded small-factor caches and no large Cayley
table. Pin all frozen inputs by SHA.

## Same-job driver

Create a thin selftest/full driver following the proven 157db pattern:

- pin the new producer/checker SHA;
- literal-true XOR mode;
- fixed output `ci/out/d972_b34_q3_positive_first_v1.json`;
- exact-name log/sentinel cleanup;
- Python exit-zero sentinel plus exactly-one marker;
- final markers `B34_Q3_GHA_DRIVER_PASS mode=selftest|full ...`.

No variable shell interpolation and no workflow edit.

## Performance contract

Production must report and enforce:

```text
PqEpimorphism = 1 (PB4 only)
PB5 constructions = 0
PB3 Pq calls = 0
AbelianInvariants = 0
Elements = 1 on proved order-27 kernel only
global Q4/Pi4 IsBijective <= 1 each, positive only
```

Report source-based canary/full estimates, hashes/bytes, and exact generic
`gap-run.yml` inputs. Terminal implementation token:

```text
B34_Q3_POSITIVE_FIRST_READY_FOR_GHA
```

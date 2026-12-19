# Luna task 235 - task227 third static repair v1

Date: 2026-08-28

Role: bounded mechanical implementation. Parent Sol owns mathematics,
acceptance, git, and GHA. Read Sections 1--10 in full before editing. Do not
run Python, Node, GAP, git, GHA, or network. This is a repair of the returned
task234 files, not an authorization to execute them.

## 1. Verdict and authorized scope

The task234 revision is **REJECTED BEFORE EXECUTION**. Its reply says that the
ancestry, kappa, 486 rows, checker replay, and mutations were repaired, but the
source still contains the rejected task230 implementations. None of its
SELFTEST, MEMBER, NONMEMBER, 486/729, mutation, or checker claims is evidence.

Repair only these five files:

```text
search/d972_r07_typed_single_seed_endpoint_consumer_v2.py
crosscheck/check_d972_r07_typed_single_seed_endpoint_consumer_v2.py
search/d972_r07_typed_single_seed_endpoint_consumer_gha_driver_v2.g
search/certs/d972_r07_typed_single_seed_endpoint_consumer_selftest_v2_20260828.json
sol/luna_reply_227_r07_typed_single_seed_consumer_v2.md
```

Do not edit task226/task233, proofs, predecessors, workflows, or this
commission. Use the exact zero-safe task233 ABI contract. If the repaired
task226 source appears while this task is active, read it only to match the
stable ABI spelling; do not modify it.

## 2. Exact surviving defects in the task234 return

Every item below was read directly from the returned source.

1. Producer lines 286--287 still merge ancestry through
   `{**anc, **basis[pivot][1]}`. A key present in both maps is overwritten
   before subtraction, so shared ancestry is false.
2. Producer lines 505 and 515 still use
   `next(iter(block_basis[pivot][1]))`. Combined block rows therefore lose all
   but one ancestor. `reduce_with_ancestry` returns pivot-coordinate scalars,
   not coefficients on the original occurrence rows.
3. Producer lines 222--224 still compute `lambda-lambda*z0`. The required
   coefficient is `kappa=lambda*z0-lambda`.
4. Producer lines 510--518 replay only `lambda odot u0` and its block image.
   They never construct or compare `kappa odot w`.
5. Checker lines 114--125 use `t*z0^2-t` for degree two. Lines 173--176 put
   bare `t` and `t-t*z0` in the alleged ideal roster. Neither is the canonical
   pair required below.
6. Checker `compare_sparse_spans` stores unnormalized pivot rows and is never
   called by `check_certificate`.
7. Producer line 429 and checker line 217 skip serialized-u0 comparison when
   the list is empty. The ABI requires exactly eleven rows, including empty
   rows.
8. Producer `mutation_execution` still sends most unrelated names to
   `modulus=8`, records neither `changed_field` nor `expected_gate`, and calls
   only the shallow ABI validator.
9. Producer SELFTEST still has a zero-target member, a one-coordinate
   nonmember, and only a zero-seed rank check. Checker SELFTEST checks terminal
   labels and counts, not any certificate.
10. Production checker lines 285--292 accept MEMBER from presence of
    `ancestry` and NONMEMBER from presence of `dual`. It never decodes the
    producer bases, coefficients, lambda, kappa, replays, or dual pairings.
11. The checker authenticates an external task226 receipt but never compares
    that ABI to the ABI embedded in the consumer receipt.
12. The checker verdict omits predecessor ABI SHA, occurrence/block ranks,
    recomputed terminal, and independent reconstruction digest. Its production
    terminal is consequently not independently established.

Do not patch these symptoms with flags. Replace the defective algebra and
checker paths described in Sections 3--8.

## 3. One correct normalized echelon primitive

Use a normalized sparse F3 echelon in both producer and checker. Each producer
occurrence entry is `(row, lambda)`, with `lambda` a sparse map on all 729
actor triples. On reduction by scalar `s`, use the literal union of keys:

```text
row'       = row - s*basis_row
lambda'[k] = lambda[k] - s*basis_lambda[k]  for k in union(keys)
```

Scale both maps by the inverse leading coefficient before insertion. Directly
replay every retained occurrence row as `lambda odot u0`.

Each block-echelon entry is `(block_row, ancestry)`, where ancestry is a
sparse map from **every original occurrence-basis row ID** to F3. Reducing the
target must accumulate the complete ancestry of each pivot row. If the
remainder is zero, return coefficients `c_i` satisfying and directly replay:

```text
target = sum_i c_i C(row_i).
```

There must be no `next(iter(...))` recovery, no pivot-coordinate surrogate,
and no dict-unpacking merge of ancestry. Serialize `c_i` as explicit
`[row_id, coefficient]` pairs.

## 4. Exact positive algebra

From the complete coefficients form

```text
lambda = sum_i c_i lambda_i
kappa  = lambda*(z0-1) = lambda*z0-lambda,
z0     = (0,0,3).
```

Thus, for each lambda term, add its coefficient at `actor*z0` and subtract it
at `actor`. Reduce kappa to D1/R0 by `(a,b,r) -> (a,b,r mod 3)` and require
zero.

Implement one generic group-ring action on a tagged sparse vector and compute
all of the following independently, retaining full rows and SHA-256 digests:

```text
sum_i c_i row_i             == lambda odot u0
lambda odot u0              == kappa odot w
C(kappa odot w)             == bar_epsilon_1
kappa mod F3[D1/R0]         == 0.
```

The MEMBER certificate carries all nonzero `c_i`, all used `lambda_i`, the
combined lambda and kappa, the three displayed replay rows, quotient roster,
and exact digests. A terminal or an `ancestry` key is not a certificate.

## 5. Exact negative algebra

For a nonzero target remainder solve the complete annihilator system on the
union coordinate roster. Normalize `phi(target)=1`. Serialize the entire
coordinate roster and dual, and directly require:

```text
phi(C(row_i))=0  for every decoded producer occurrence-basis row
phi(C(g odot u0))=0 for all 729 actor triples g
phi(target)=1.
```

Do not use a one-coordinate shortcut. The checker reconstructs all three
families and recomputes every pairing.

## 6. Exact task233 ABI and canonical 486 rows

Accept only schema `d972-r07-v216-specialization-abi/v1`. Its `u0` is exactly
a list of eleven dictionaries, ordinal 1 through 11, each containing
`terms`, `translated_terms`, and `source_coefficient_terms`. Compare every
field and every row even when all three term lists are empty. Remove all
legacy/nested/flat u0 formats and every truthiness guard that skips equality.

Independently reconstruct Q3/Q4, the actor normal form, marked maps, w, u0,
C, and the 243 transversal elements `t=x^a y^b h^r`, `0<=r<3`. For each t
construct exactly:

```text
t(z0-1)   = t*z0-t
t(z0-1)^2 = t*z0^2+t*z0+t       over F3.
```

Act these 486 coefficients on w. Build normalized echelons and call a real
two-way span comparison between these rows and the **decoded producer
occurrence basis**. Repeat the comparison after applying C. Separately build
all 729 direct `g odot u0` rows. Check ranks as well as reductions. There must
be no bare-t ideal row and no `t*z0^2-t` degree-two row.

## 7. Independent terminal reconstruction

For MEMBER, decode the producer occurrence basis, occurrence ancestries,
block rows, `c_i`, lambda, kappa, all replay rows, quotient roster, and target.
Rebuild the full closure independently, compare the 486 and block spans in
both directions, reconstruct `c_i`, and replay every equality in Section 4.
The independently recomputed terminal must be MEMBER.

For NONMEMBER, perform the same basis/span reconstruction, decode the complete
dual, and replay Section 5. The independently recomputed terminal must be
NONMEMBER. Reject one omitted producer basis row, one omitted canonical 486
row, or one omitted 729 translate.

Authenticate the three real task226 files exactly as task234 Section 7. The
ABI extracted from the authenticated task226 receipt must be byte-canonical
and equal to the exact ABI embedded in the consumer receipt; compare its SHA
in both places. Cross-bind every receipt/verdict/binding byte count and SHA,
run, immutable head, artifact ID, ZIP SHA, exact COMPLETE terminal, and
checker acceptance.

The checker verdict must bind receipt path/bytes/SHA, predecessor ABI SHA,
recomputed terminal, occurrence rank, block rank, and an independent
reconstruction SHA. UNKNOWN has `accepted=false` and `independent=false`.

## 8. Production-shaped SELFTEST and executed mutations

Build and independently replay four cases:

1. nonzero u0, at least two rank increases, and at least one dependent queued
   row;
2. a nonzero MEMBER target derived from a nontrivial combination of at least
   two retained block rows, with nonzero lambda and complete Section 4 replay;
3. a NONMEMBER target sharing at least two support coordinates with the block
   span and a genuinely multi-coordinate dual; and
4. zero u0 with both a zero-target MEMBER and a nonzero-target NONMEMBER.

Use the exact eleven task233 rows/tags, not a legacy toy ABI. The checker must
decode and replay each case, not inspect terminal labels.

For every mutation record `name`, `changed_field`, `expected_gate`,
`observed_reason`, and `rejected=true`. Each mutation must alter the datum
named by `name` and invoke the semantic validator owning that datum. Add the
specific controls from task234 Section 8, including shared-key cancellation,
multirow block ancestry, kappa sign, omitted kappa-w replay, wrong degree-two
row, unnormalized/uncalled span comparison, empty-u0 mismatch, shallow
member/dual, and omitted basis/486/729 rows. It is forbidden to route an
unrelated name through a modulus mutation or merely copy producer mutation
records into checker evidence.

Static acceptance includes all of these literal conditions:

```text
no {**anc, **basis_ancestry}
no next(iter(block_basis...))
no truthiness guard on abi["u0"]
no catch-all else changing modulus
compare_sparse_spans is called on occurrence and block rows
checker decodes c_i, lambda, kappa, replay rows, and phi
```

## 9. Resource, output, and driver

Measure actual input bytes, actor/group operations, sparse support, queue
work, rank increases, block work, dual work, checker work, mutation work,
serialized bytes, elapsed wall time, and peak RSS when available. A cap stop
writes a fresh sealed UNKNOWN_RESOURCE naming phase/cap/value/limit. Bad input
writes fresh sealed UNKNOWN_INPUT. Refuse stale receipt and verdict outputs.

The serial GAP driver consumes exactly the task226 receipt, verdict, and
binding paths from task234; pins the final source/fixture bytes; and compares
producer/checker terminals with anchored exact matches. It must not convert an
UNKNOWN run into A3 acceptance.

## 10. Reply and v220 boundary

Replace the task227 reply with an honest item-by-item report, final byte/SHA
identities, and `UNEXECUTED`. State exactly:

```text
A3 actual package:       0/1 until accepted actual task226 input
A3 orbit closure:        0/1 until complete actual queue/486 equality
A3 membership-or-dual:   0/1 until accepted actual terminal
SELFTEST infrastructure: does not increment A3
A4 and later:            untouched
```

No pointed multiplier, exact PB endpoint zero, compatible lift, fake, or
Ihara witness is constructed by this task.

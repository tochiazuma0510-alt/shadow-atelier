# 159o fixed-row36 independent bridge-checker contract v1

## Outcome

The independent structural baseline is frozen at the producer-receipt firewall.  It reconstructs both prime-local marked common quotients, joint kernels, and complete ordered raw-coordinate universes:

```text
p=2: |Z_2|=32, raw rows=64
p=3: |Z_3|=17,496, raw rows=34,992
```

It does **not** claim that either row universe has been materialized or predicate-evaluated by a producer, and it does not close `CLAIM-COVER-PENT-CANARY-2`.  The quotient-canary verdicts are bound inputs only, not substitutes for row coverage.

Scoped baseline token:

```text
ROW36_BRIDGE_CHECKER_BASELINE_FROZEN__P2_RECEIPT_MANIFEST_TUPLE_REQUIRED
```

Exact first missing datum:

```text
P2_IMMUTABLE_MARKED_QP_JOINT_COLLECTOR_ROW36_RECEIPT_AND_EXECUTION_MANIFEST_TUPLE
```

## Independent reconstruction

Using written-order dihedral multiplication

```text
[a,e]=r^a s^e,
(a,e)(b,f)=(a+(-1)^e b mod n,e+f mod 2),
X=(r,s,s), Y=(rs,r,rs),
```

the checker independently enumerates

```text
|G36|=23,328, |G9|=2,916,
L=ker(G36 -> G9), |L|=8,
|G36'|=1,458, |G36_ab|=16.
```

The eight `L` triples, in frozen base-72 integer-code order, have codes

```text
0, 36, 2592, 2628, 186624, 186660, 189216, 189252.
```

For `p=2`, the independently enumerated kernel of `G36 -> D4^3` has order 729 and the image has order 32.  Evaluating every Hall vector

```text
x^a y^b [y,x]^e [[y,x],x]^d [[y,x],y]^h,
(a,b,e,d,h) in [0,4)^2 x [0,2)^3,
```

in that image gives exactly four compatible vectors for each `L` element.  Thus the maximal common quotient has order 32, `|Z_2|=8*4=32`, and the two central lifts `m=0,18` give 64 rows.

For `p=3`, `|G36_ab|=16` rules out every nontrivial 3-group quotient of `G36`; the common quotient is trivial.  All `8*2,187=17,496` pairs occur, and the two central lifts give 34,992 rows.

The exact joint orders are also reproduced:

| prime | `|Q_p|` | common quotient | `|J_p|` on F2 | PB3 quotient order |
|---:|---:|---:|---:|---:|
| 2 | 128 | 32 | 47,029,248 | 188,116,992 |
| 3 | 2,187 | 1 | 25,713,241,344 | 231,419,172,096 |

The archived row-36 word evaluates to G36 coordinate `[[4,0],[32,0],[0,0]]`, reduces to the frozen G9 coordinate `[[4,0],[5,0],[0,0]]`, and is identity in the independently reconstructed PSL(2,8) factor.  Its Hall coordinates are `(0,0,0,1,1)` for p=2 and `(0,0,1,2,2)` for p=3.

## Canonical ordered rosters

The compact canonical coordinate row is

```text
[m, L_code, L_flat, kernel_Qp_Hall, final_G36_flat, final_Qp_Hall].
```

Rows are ordered by `m=[0,18]`, then increasing `L_code`, then lexicographic Hall vector.  Every coordinate is unique and every row reduces to the exact zero-based row-36 key.

| prime | joint-kernel roster SHA-256 | raw-coordinate roster SHA-256 |
|---:|---|---|
| 2 | `49b02d9302f974c4bb2eb4205f6bba0ff875b183305d4cf0a40b76478975ba8b` | `717c9e294cc764671e05b9aab730f007aeaa29fd0522fbbaf114ef15eaab4bda` |
| 3 | `c1d35f794f7bc325e35b83f4d20fb1f9870d2adc5d33e51406740f0ba82538a1` | `f03e3fd14e9ea6406c580fa9fae918c21fba4d74439d5c7b9f0468cc425a2662` |

The fixed compact pins are unchanged:

```text
full row: 99 bytes, 31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8
key:      43 bytes, 3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac
word:     51 bytes, b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d
```

## Signed-word and predicate contract

The receipt manifest must freeze a marked joint-kernel collector, its pc basis/order, and one signed F2 preimage word for every pc generator before outcomes.  For each coordinate row, its canonical source word is

```text
free_reduce(archived_row36_word + kernel_collector_normal_form_expansion).
```

The later checker will independently verify every collector generator in G36, PSL(2,8), and `Q_p`, reconstruct the complete kernel normal-form bijection, and require the receipt word to equal this expansion.  This collector/preimage table is precisely the execution datum that cannot be fabricated from the already frozen cardinality proof.

The same exact signed word and word digest must feed all of the following; coordinate substitution or a second Dpap-only representative is forbidden:

1. exact reduction to row 36;
2. `u=2m+1`, the unit gate, and exact full-joint derived-subgroup membership;
3. `f*theta(f)=1`, with `theta(x)=y`, `theta(y)=x`;
4. `tau2(y^m f)*tau(y^m f)*(y^m f)=1`, with `tau(x)=y`, `tau(y)=y^-1 x^-1` and `tau2(x)=y^-1 x^-1`, `tau2(y)=x`;
5. onto for `x -> x^u`, `y -> f^-1 y^u f` in the full marked joint quotient;
6. all five literal identity-serialized A.18 cofaces and the literal Dpap residual in `PB4/D4_p(PB4)`.

The paper Dpap factors are

```text
phi12_3_4^-1, phi1_2_34^-1, phi234, phi1_23_4, phi123,
```

and the frozen native written evaluation is their full reversal.  The broader quotient commutator instrument remains a separate ledger and cannot populate the actual-target defect fields.

## Receipt and destructive contract

Each prime needs a separate receipt.  It must materialize every kernel and raw row, canonical word and digest, all predicate fields, exclusive rejection reason, exact Q4 defect coordinates, complete histograms/rosters/digests, and

```text
raw_count = evaluated_count = expected_count,
no omission, no duplicate, every row reduces to the frozen key.
```

The checker contract rejects at minimum: one omission; one duplicate; p2 with a trivial/direct-product common quotient; changed Hall coordinate or marked generator; row 35/37 or one-based substitution; changed central lifts; missing isolation or `H_p^diamond=H_p`; charming without onto; either hexagon omitted; different row words for predicates and Dpap; reversed word/permutation multiplication; changed/mixed A.18 serialization; reversed Dpap order; receipt/aggregate mutation; quotient-canary substitution for row `CLAIM-COVER`; and any K2/another-prime/all-prime relabelling.

Seven structural mutants executable before receipt handoff were rejected.  The word/predicate/destructive remainder stays fail-closed until an immutable tuple is supplied.

## Firewall and requested handoff

No new row36 producer receipt, manifest, source, helper, preregistration, effective source, report, or log was opened or imported.  No Git, GHA, GAP, workflow, or es7ops action was taken, and `sol/sol_reply_159_iv.md` was not edited.

Please hand off **p2 only** next, as exactly:

```text
receipt path + byte count + SHA-256
execution manifest path + byte count + SHA-256
```

After the p2 versioned verdict is sealed, request the analogous p3 tuple separately.

## Versioned artifacts and tests

- Checker contract: `crosscheck/check_d972_row36_bridge_contract_v1.py`, 30,290 bytes, SHA-256 `ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b`.
- Baseline: `crosscheck/d972_row36_bridge_baseline_v1_20260824.json`, 14,624 bytes, SHA-256 `5ba6067d3ea9899c582dc1842636599505fa4aadee966d4d9c4e7b13e21785a1`, self-digest `a839db3808c3c58396f36a5afb6279ea8f7230f07fe06b700232c0d2ec9c32f3`.

AST parsing, upstream bind-before-parse checks, internal self-digest replay, both roster reconstructions, and all pre-receipt destructive selftests pass.  Two complete baseline runs were byte-identical.

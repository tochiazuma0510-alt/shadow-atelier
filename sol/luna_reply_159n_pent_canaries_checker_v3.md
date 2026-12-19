# Luna checker 159n/159o v3 -- isolation and complete raw row-36 fibres

## Outcome

The independent pre-receipt baseline now closes the isolation and abstract
raw-fibre questions for

```text
K1 = K^(36) cap N_S4,
J_p = K1 cap D4_p(PB3),  p in {2,3}.
```

Both `J_2` and `J_3` are isolated, and their paper `diamond` operation is the
identity: `J_p^diamond=J_p`.  The maximal common marked quotient of `K1` and
`D4_p(PB3)` has order 32 for p=2 and order 1 for p=3.  The complete abstract
raw fibres above the exact zero-based row-36 seed have respectively 64 and
34,992 distinct keys.

This is a pre-receipt checker-only result.  No Stage0 producer receipt has
been opened, so no literal candidate word, hexagon/charming/onto gate, or
pentagon residual has been compared with the producer.  Consequently this
report emits no `PENT_*`, `RUNG_*`, interleave-ready, blindness, or `K2`
selection token.

```text
V3_ISOLATION_AND_FULL_RAW_FIBRES_FROZEN__STOPPED_AT_RECEIPT_FIREWALL
```

## Author separation

The v3 checker imported only the hash-bound v2 checker lineage.  It bound the
accepted pre-existing K36, N_S4, and Q0 evidence before parsing and visually
checked the cited paper pages.  It did not open or import any new Stage0
producer source, helper, report, receipt, or manifest.

| frozen input | bytes | SHA-256 |
|---|---:|---|
| `crosscheck/check_d972_pent_interleave_canary_v2.py` | 29,177 | `171c631559a4b51cd65b90d42f0f7002a56d3b3fd8cc11bce1a5fcfc9b9e69fd` |
| `crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v2_20260824.json` | 86,235 | `3e7780760e2b046125b927540ce18229fe7777bb848a641c94256c8ffe8257b8` |
| `certificates/K36.v1.json` | 727,834 | `feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719` |
| `search/certs/d972_h1_ns4_v1_20260813.json` | 5,920 | `a100893d151b4f4885bab8d950d09fc9d7b875d5651481ae9496f6edc93c8292` |
| `ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json` | 231,570 | `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72` |
| `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` | 710,490 | `dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3` |
| `papers/2401.06870-gt-shadows-gentle-version.pdf` | 500,548 | `4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab` |

The p=2 and p=3 Jennings semantics, literal paper residual, wrong-order and
deletion mutants, original-W2 rejection, raw-Lie calibration-only label,
commutator instrument, separately gated charming+onto subset, Brunnian
witness, and p-specific containment remain exactly the sealed v2 semantics;
v3 does not relax them.

## Isolation proof

The visually checked pages 17--18 of the 2024 dihedral paper state Lemma 4.2
and Theorem 4.3: every charming pair at `K^(n)` has source `K^(n)`, and
`K^(n)` is isolated.  Thus `K^(36)` is isolated.  As a data cross-check, its
frozen receipt has 34,992 raw pairs, 216 shadows, and zero kernel-certificate
failures.

The checker independently rebuilt the marked degree-9 permutation quotient
`P=PSL(2,8)`.  It enumerated all 3,024 eligible `(m,f)` pairs, replayed both
hexagons and onto, and used the full marked Cayley graph to check that every
surviving generator assignment is a well-defined automorphism.  Exactly 54
survive and all 54 are settled, agreeing with the frozen N_S4 receipt.  Hence
`N_S4` is isolated.

The visually checked page 21 of the 2024 gentle-shadow paper states
Proposition 3.15: a finite intersection of isolated objects is isolated.
Therefore

```text
K1 = K^(36) cap N_S4
```

is isolated.

For either prime, the Zassenhaus subgroup

```text
D4_p(PB3) = product_{i*p^j >= 4} gamma_i(PB3)^(p^j)
```

is fully invariant and finite index.  It is B3-normal because PB3 is
characteristic in B3.  The restriction of a target shadow is the PB3
endomorphism

```text
x -> x^(2m+1),  y -> f^-1 y^(2m+1) f,  c -> c^(2m+1).
```

Full invariance makes this descend to `PB3/D4_p`; a shadow is onto, and an
onto endomorphism of a finite group is an automorphism.  Its source kernel is
therefore exactly `D4_p(PB3)`, proving that this object is isolated.  A second
application of Proposition 3.15 proves `J_p` isolated.  By Definition 3.13,
its connected component is the singleton `{J_p}`, so the Proposition 3.14
construction gives `J_p^diamond=J_p`; there is no hidden index enlargement.

## K1 and the maximal common marked quotients

The checker reconstructed

```text
G36 = <(r,s,s),(rs,r,rs)> <= D36^3
```

without using the producer.  It obtained order 23,328, marked orders `(36,36)`,
derived order 1,458, and abelianization order 16.  The marked P factor has
order 504 and is perfect.  The marked image in `G36 x P` is subdirect; by
Goursat, its common quotient would be both solvable and perfect, hence trivial.
Thus

```text
PB3/K1 = F2/K1_F2 = G36 x PSL(2,8),
|PB3/K1| = 11,757,312,  (K1)_ord = 36.
```

For p=2, the checker traversed all 23,328 vertices and all 93,312 oriented
edges of the marked G36 Cayley graph.  Reidemeister--Schreier edge defects in
`Q2_2=F2/D4_2(F2)` have four distinct images; their normal closure has order
4.  The resulting maximal common marked quotient has:

| invariant | value |
|---|---:|
| order | 32 |
| derived order | 2 |
| abelianization order | 16 |
| marked orders | `(4,4)` |

The baseline contains its complete degree-32 right-regular marked permutation
model, whose operation-model digest is
`16b7961296e44cb51f9ed23c0316589046caf7d63e4f7824543fd22550245ac0`.

For p=3, every common quotient is a 3-group.  The perfect P factor maps
trivially to it.  Since `G36_ab` has order 16, a nontrivial map from G36 to a
3-group is impossible: every nontrivial finite 3-group has nontrivial
abelianization.  Hence the maximal common marked quotient is trivial.

The exact intersection orders are:

| prime | common quotient | `|PB3/J_p|` | `|F2/(J_p cap F2)|` | `[K1:J_p]` | `[K1_F2:(J_p)_F2]` |
|---:|---:|---:|---:|---:|---:|
| 2 | 32 | 188,116,992 | 47,029,248 | 16 | 4 |
| 3 | 1 | 231,419,172,096 | 25,713,241,344 | 19,683 | 2,187 |

These are measured fibre-product orders, not the old naive intersection bound.

## Complete abstract raw fibre above zero-based row 36

The exact target seed has `m=0 mod 18`, G9 coordinate
`((4,0),(5,0),(0,0))`, and identity P coordinate.  Reduction G36 to G9 gives
exactly eight G36 lifts.  The two `m mod 36` lifts are `0` and `18`.  For each
G36 lift, compatibility with Q2 contributes `|Q2|/|common quotient|` choices.
Therefore:

| prime | exact formula | materialized | unique | contiguous IDs | key-list SHA-256 |
|---:|---:|---:|---:|---:|---|
| 2 | `2*8*(128/32)=64` | 64 | 64 | yes | `ea0a6371bfedd5b21b620d850fc562328dd5b16449f16a099d9a0bf8d2052402` |
| 3 | `2*8*(2187/1)=34,992` | 34,992 | 34,992 | yes | `c8e2cef32182ea3b3a4844df04d659ec04adba99d9aec017a6486cf016448f2b` |

Each materialized key is

```text
(candidate_id, m mod 36, G36-lift index, canonical Jennings-Q2 index).
```

The baseline includes all keys, all eight G36 lifts, the complete canonical Q2
coordinate tables, and their coverage digests.  Fibre-product maximality shows
that every listed compatible key exists and no other reduction key exists.

This closes the abstract raw universe only.  The immutable producer receipt
must still supply one literal word for each key.  The checker will evaluate
that same word in G36, P, Q2, both literal hexagons, charming, onto, and the
frozen-order `Dpap` computation in Q4.  Missing words, duplicate/omitted keys,
representative changes between gates, or digest-only group claims fail closed.

## Routing and exact blocker

- Blindness remains prime-local; no p=2 observation is promoted to p=3 or all
  class-3 primes.
- The p=2 common quotient is nontrivial and is replayed separately from the
  trivial p=3 common quotient.
- No canary receipt may name `K2`; isolation/cost/fairness adjudication remains
  with the parent.
- `RUNG-LADDER` remains `PROVISIONAL_UNFROZEN`.
- Neither a negative nor a positive fibre outcome is available before all
  literal words and gates are replayed against an immutable producer receipt.

The exact first missing datum is

```text
IMMUTABLE_STAGE0_PRODUCER_RECEIPT_AND_MANIFEST_PATHS_BYTES_SHA256
```

Only those two path/bytes/SHA-256 tuples should cross the author-separation
firewall.  The checker will bind both files before parsing.

## Reproduction and artifact pins

The final v3 command was run twice after the last code edit.  The runs took
11.16 s and 11.19 s and produced byte-identical output.  Static UTF-8/BOM,
trailing-whitespace, AST, JSON self-digest, contiguous-ID, uniqueness, and
coverage-digest audits passed.  No GAP, GHA, git, workflow, or es7ops action was
used.

```powershell
python crosscheck/check_d972_pent_interleave_canary_v3.py `
  --baseline-out crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v3_20260824.json
```

| v3 artifact | bytes | SHA-256 |
|---|---:|---|
| `crosscheck/check_d972_pent_interleave_canary_v3.py` | 28,236 | `c1ed5823d3667b521205edb94508ad55d017328f1f60d534ef6517162e6ff0cd` |
| `crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v3_20260824.json` | 676,127 | `d232dfb851b9ff0918e056fa9936aa1c36de84f3d91320941bbe0ae850535de1` |

The baseline self-digest is
`14ae757d19c12df5fb2f9a471072ca263a6805ad9643ab1a0809451e6c784a71`.
The report's own byte count and hash are supplied after close to avoid a
recursive self-hash claim.

```text
V3_ISOLATION_AND_FULL_RAW_FIBRES_FROZEN__STOPPED_AT_RECEIPT_FIREWALL
```

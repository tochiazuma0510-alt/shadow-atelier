# 159o fixed-row36 p2 typed-section cross-check v4

## Verdict

The p2 fixed-row36 claim-cover gate now passes independently:

```text
PENT159O_ROW36_P2_CROSSCHECK_PASS__CLAIM_COVER_CLOSED
```

The embedded v8 typed bridge closes the v3 convention stop without changing or reversing any abstract signed F2 word.  The unchanged v5 64-row ledger and all outcome semantics were replayed again.  This is a prime-local p2 cross-check only: no p3, K2, mode, all-prime, or Lean-verified conclusion is emitted.

## Immutable bind

All four authorized producer outputs were bound by byte count and SHA-256 before parsing:

- v5 receipt: `ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_receipt_v5_20260824.json`, 218,337 bytes, SHA-256 `a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1`.
- v5 manifest: `ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_manifest_v5_20260824.json`, 5,213 bytes, SHA-256 `e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216`.
- v8 derivation receipt: `search/certs/d972_row36_pent_bridge_p2_derivation_receipt_v8_20260824.json`, 219,905 bytes, SHA-256 `cb3ff5ad7e9b19680d0395f35150f883689e140e410e88a2fbb0c9973f9c3e1b`.
- v8 derivation manifest: `search/certs/d972_row36_pent_bridge_p2_derivation_manifest_v8_20260824.json`, 3,223 bytes, SHA-256 `93040e4716ded3d9daf185b6d39ad1c78079aa3ca1e103efcb177a8dbdda6f1a`.

The embedded certificate canonically serializes to 216,819 bytes and SHA-256 `885e37db6ad2974a789e13f03146ff7c5fa008998d80e27d80c79fb5fc6daecb`, exactly matching both v8 pins.  No standalone v8 or v7 certificate was opened.

## Typed opposite-group adjudication

The prior v3 mismatch compared two different typed permutation products.  V8 freezes a single global bridge:

```text
RightActionPerm9:  (a star_R b)[i] = b[a[i]]
PermConv9:         (a o b)[i]      = a[b[i]]
beta:              identity on stored one-line arrays,
                   beta(a star_R b) = beta(b) o beta(a).
```

Thus `beta` is an anti-isomorphism into the opposite of the standard left-function array group.  A standard left-function parser iterates factors from last to first to serialize the same GAP right-action product.  That parser iteration is not a reversal of the abstract source word.

The checker independently anchored the arrays at the marked PSL(2,8) generators and verified the bridge on:

- all 23,328 deterministic G36 BFS base states;
- all 93,312 signed outgoing BFS edges;
- all six positive/negative Schreier block fields;
- all 96 typed row fields;
- the separately frozen noncommuting factor-pair and first-block canaries.

There are no state, edge, block, row, or coordinate-bridge mismatches.  The v3 pattern—six block and 96 row differences under naive standard-left written-order parsing—is explained exactly by `beta`; all corresponding right-action values agree.  G36 and Q2 retain natural written-order multiplication, and the same fixed signed word is evaluated in all three components.

For the first noncommuting block

```text
[-1,2,-1,-1,-2,-1]
```

the GAP right-action value remains

```text
[5,1,4,8,7,6,3,2,9],
```

while the deliberately wrong naive standard-left written-order diagnostic is

```text
[1,9,6,3,4,2,5,8,7].
```

The values are distinct, and `(-x) star_R y` is also distinct from `y star_R (-x)`, so the bridge is not being accepted through a commuting accident.

## Section and row replay

The independent construction again reproduces:

- the complete 23,328-state right-Cayley FIFO BFS in step order `[1,-1,2,-2]`;
- exact G36 state-roster SHA-256 `240e6e05a389c69976e44b0cb4a241de8b63f7ef7015f6e1d12d10292a4d5bcc`;
- selected Schreier edges `(9,20,-1)`, `(10,23,-1)`, `(13,25,1)`;
- closure ladder `14 -> 1008 -> 2016` and all 2,016 residual paths;
- all 32 canonical section words and digest-roster SHA-256 `8d552b6657fbb71490fa0bad4891d03d4d553c80d94ffecab28622f7c15702cc`;
- both central-lift copies of every word in the complete 64-row v5 ledger;
- every exact row-36 reduction and unchanged same-word predicate/coface/Dpap use.

The corrected v2 ruling remains in force: the 30-letter `W00001` is a valid deterministic base lift; equality to the archived 20-letter witness is not required.

The full semantic ledger independently retains:

```text
raw/unit:       64/64
charming:       16
hexagon 3.10:    8
hexagon 3.11:    4
onto/survivors:  4
reasons:        48 charming, 8 h3.10, 4 h3.11, 4 pass
```

All four actual survivors have identity literal Dpap residual.  Across the 64-row over-universe there are eight Dpap classes of multiplicity eight and eight identity rows; that over-universe is not substituted for the actual-survivor gate.

Consequently the complete p2 row universe has `raw_count=evaluated_count=expected_count=64`, no omission or duplicate, exact reduction for every row, independently derived canonical words, and independently replayed outcomes.  `CLAIM-COVER-PENT-CANARY-2` is cross-checked.

## Supersession and scope

This verdict supersedes the p2 row36 v1, corrected-v5 v2, and derivation v3 verdicts.  Specifically:

- the v1 identity-word objection remains withdrawn;
- the v2 section-certificate stop is closed by the embedded deterministic section;
- the v3 PSL datum is resolved by one explicit typed anti-isomorphism applied consistently, not by a component-only source-word reversal.

This does not name K2 or infer p3/all-prime blindness.  P3 row36 remains a separate immutable handoff and separate verdict.

## Artifacts and tests

- Checker: `crosscheck/check_d972_row36_bridge_p2_derivation_v4.py`, 38,370 bytes, SHA-256 `597b9e387a5e843eaabaf5dee5ce88988220700928f05d234635b127b3bef1ef`.
- Verdict: `crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_derivation_v4_20260824.json`, 47,365 bytes, SHA-256 `5d79230c88dded6532fecb1b37e544b1e1c5b654303630ed5398c063a416db69`.
- Verdict self-digest: `c45c637182f7c1bd3feb7c513f97ef684e5062326e716274750f6e2f1e1f72d9`.

AST parsing passed.  Two complete executions were byte-identical; the self-digest recomputes exactly.  A wrong-file bind was rejected before parsing and produced no verdict.

## Firewall

No standalone certificate, v7 receipt/manifest, producer source, helper, preregistration, effective source, report, log, GAP worker/result, or other-prime artifact was opened or imported.  No Git, GHA, GAP, workflow, or es7ops action was taken, and `sol/sol_reply_159_iv.md` was not edited.

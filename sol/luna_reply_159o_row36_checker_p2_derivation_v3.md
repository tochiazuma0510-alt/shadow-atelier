# 159o fixed-row36 p2 section-derivation cross-check v3

## Verdict

The corrected arbitrary-base-lift contract is frozen and the overstrong v1 identity-row requirement is withdrawn.  The v7 embedded section algorithm independently reconstructs the entire intended section, including all 32 exact v5 canonical words.  The v7 certificate nevertheless fails closed because its intermediate PSL replay fields use reversed-word evaluation while the certificate declares right-Cayley append/written order.

Overall token:

```text
PENT159O_ROW36_P2_CROSSCHECK_STOP__DERIVATION_REPLAY_MISMATCH
```

`CLAIM-COVER-PENT-CANARY-2` therefore remains open.  No p3, K2, mode, all-prime, or Lean-verified conclusion is emitted.

## Corrected contract and v5 adjudication

The corrected v2 contract accepts any explicitly declared deterministic base lift whose joint image, exact reduction, section derivation, and same-word uses can be independently replayed.  It does **not** require the identity-kernel representative to equal the archived 20-letter word.

Accordingly:

- `IDENTITY_KERNEL_CANONICAL_WORD` is withdrawn completely;
- the current 30-letter `W00001` is accepted as a valid candidate base lift;
- the retained legacy check ID `KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT` now means an independently replayable, manifest-bound finite-section derivation certificate, not the particular `archived_word + kernel collector expansion` section;
- the v5 tuple by itself has exactly one remaining failure: the absent section derivation certificate.

The 30-letter word and archived word have the same independently computed G36, PSL(2,8), and Q2 images; their quotient therefore lies in the independently bound `H2=K1 intersection D4_2` bridge.  Their five Q4_2 coface values and literal Dpap residual also agree.  The earlier identity-word objection is not used anywhere in this verdict.

## Immutable inputs

All four producer outputs were bound by byte count and SHA-256 before parsing:

- v5 receipt: `ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_receipt_v5_20260824.json`, 218,337 bytes, SHA-256 `a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1`.
- v5 manifest: `ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_manifest_v5_20260824.json`, 5,213 bytes, SHA-256 `e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216`.
- v7 derivation receipt: `search/certs/d972_row36_pent_bridge_p2_derivation_receipt_v7_20260824.json`, 98,365 bytes, SHA-256 `1eab7c226f04d650f880a16b8d412bdf1b76120f26b0ea8ca6c2252536025219`.
- v7 derivation manifest: `search/certs/d972_row36_pent_bridge_p2_derivation_manifest_v7_20260824.json`, 2,419 bytes, SHA-256 `442f2594e566ca5142fa2da88b378ff37e3a21944bd2e0f8dad9d8cfbabb55f3`.

The embedded certificate canonically serializes to 96,216 bytes and SHA-256 `d118b46671b4d71ed0a6d60bee8f58bc6bdd716d90ac55a0bab97570a8118e41`, exactly matching both v7 pins.  The separately named certificate file was not opened.

## Independently matching construction

Without producer code, the checker reconstructed:

1. the right-Cayley FIFO BFS of G36 with signed step order `[1,-1,2,-2]`;
2. all 23,328 states and the exact ordered state-roster digest `240e6e05a389c69976e44b0cb4a241de8b63f7ef7015f6e1d12d10292a4d5bcc`;
3. the first-outside-closure Schreier scan in G36 discovery/step order;
4. exactly the three claimed source edges `(9,20,-1)`, `(10,23,-1)`, `(13,25,1)` and positive words

```text
[-1,2,-1,-1,-2,-1]
[-1,-2,-1,-1,2,-1]
[2,2,1,2,2,-1]
```

5. closure orders `14`, `1008`, and `2016`, followed by all 2,016 residual-group BFS paths;
6. every one of the 32 signed block paths, concatenations, free reductions, words, and word digests;
7. exact equality of those 32 words with both central-lift copies in the v5 64-row ledger;
8. every section word's G36, Q2, PSL, row-36 reduction, predicate, five-coface, and Dpap use under the independent semantic replay.

All structural section mismatches are empty.  The ordered word-digest list and its SHA-256 `8d552b6657fbb71490fa0bad4891d03d4d553c80d94ffecab28622f7c15702cc` match exactly.  The v5 raw-roster and complete-row-ledger pins also match.

The full v5 semantic ledger independently retains its prior results: 64/64 rows; sequential counts `64,16,8,4,4`; exclusive reasons `48/8/4/4`; four actual survivors; and identity literal Dpap residual for all four survivors.

## Exact first mismatch

The first failing datum is v7 Schreier block 1 `positive_replay.psl_one_line` for signed word

```text
[-1,2,-1,-1,-2,-1].
```

The values are:

```text
declared:                       [5,1,4,8,7,6,3,2,9]
literal written-order replay:  [1,9,6,3,4,2,5,8,7]
reversed-word replay:           [5,1,4,8,7,6,3,2,9]
```

Thus the declared field equals the reversed-word evaluation exactly.  The same pattern occurs in all six nontrivial positive/negative Schreier block PSL fields and all 96 audited row base/residual PSL fields.

This is not accepted as a harmless coordinate rename.  The certificate explicitly declares right multiplication and `word(next)=word(current)||[signed_letter]`; its G36 construction and derived signed words use that append order, while the PSL diagnostic fields alone reverse it.  No single homomorphism or anti-isomorphism is declared and applied consistently across G36, PSL, Q2, source words, residual multiplication, and replays.

The external seven-coordinate Q2 labels remain collision-free against 202 independent semantic observations, covering 36 distinct elements.  They do not repair the explicit PSL contradiction, and the producer pc-coordinate digest is not identified with the independent Jennings basis.

Required repair: issue a new immutable p2 derivation receipt+manifest with every intermediate replay evaluated in the literal written order, or freeze one explicit global bridge and apply it consistently to every component and operation.  The already matching three block words and 32 final canonical words need not change.  Do not advance to p3 row36 handoff before this p2 certificate closes.

## Versioned artifacts

Corrected contract lineage:

- Contract checker: `crosscheck/check_d972_row36_bridge_contract_v2.py`, 14,787 bytes, SHA-256 `e23d78a6d359b6608bcaff563408164976d3f8b45296378e17415c049c0be196`.
- Baseline: `crosscheck/d972_row36_bridge_baseline_v2_20260824.json`, 17,339 bytes, SHA-256 `9d0ad21560b046fd5cd1c9687c8db0904b87683f066c0c15e19ec24d0bfb4051`, self-digest `3c941bd7c7e13114cb95320bc3f6e54b7045f36adbfbd45b35c105b9124d95ba`.
- Corrected v5 checker: `crosscheck/check_d972_row36_bridge_p2_v2.py`, 16,549 bytes, SHA-256 `a63428c964934581e5822b2543a8cd4cf2e7bad57fb7460ee65c3f6edce4702f`.
- Corrected v5 verdict: `crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v2_20260824.json`, 22,643 bytes, SHA-256 `78564d2198a623b7ac71c25632adaa75bdad19329423c725c2308d9713a95a3f`, self-digest `a708f6d590cf1779ea9573d3fc8def48e895005098d0413b87d4882c010c1c90`.

V7 replay lineage:

- Checker: `crosscheck/check_d972_row36_bridge_p2_derivation_v3.py`, 46,645 bytes, SHA-256 `d8c7b0ff05c8762e72224ec0b5fbdc3b2adae164abbe43be91e307c749aa5f84`.
- Verdict: `crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_derivation_v3_20260824.json`, 72,490 bytes, SHA-256 `46f9d4648bfcbbf7873d026dc94c43fa522ffcb1ff4ad133130df1f46235fee5`, self-digest `7c4a1177b6750694a87d0995c8596a351177085bc9b71be2f7d82632e7977866`.

AST checks pass.  The corrected baseline and complete v7 replay were each rerun and were byte-identical; all self-digests recompute exactly.  The v7 checker intentionally exits nonzero on the scoped STOP.

## Firewall

No standalone certificate, producer source, helper, preregistration, effective source, report, log, GAP worker/result, or other-prime artifact was opened or imported.  No Git, GHA, GAP, workflow, or es7ops action was taken, and `sol/sol_reply_159_iv.md` was not edited.

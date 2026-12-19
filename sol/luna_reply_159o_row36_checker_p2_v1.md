# 159o fixed-row36 p2 independent cross-check v1

## Verdict

The immutable p2 receipt and execution manifest bind exactly, and every independently replayable structural and semantic check passes.  The overall verdict is nevertheless fail-closed:

```text
PENT159O_ROW36_P2_CROSSCHECK_STOP__COLLECTOR_CANONICALITY_CONTRACT_MISSING
```

The receipt does not freeze enough data to derive its claimed canonical signed words independently.  Therefore the 64-row numeric ledger remains a producer candidate and `CLAIM-COVER-PENT-CANARY-2` is **not** cross-checked.

No p3, K2, mode, all-prime, or Lean-verified conclusion is emitted.

## Immutable bind

The checker bound both files by byte count and SHA-256 before JSON parsing:

- Receipt: `ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_receipt_v5_20260824.json`, 218,337 bytes, SHA-256 `a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1`.
- Execution manifest: `ci/row36_p2_v6_artifacts_32666403445/d972_row36_pent_bridge_p2_manifest_v5_20260824.json`, 5,213 bytes, SHA-256 `e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216`.
- Run: `32666403445`.

A wrong-file substitution was rejected at binding and produced no verdict file.

## Exact first mismatch

The first failing check is:

```text
KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT
```

The frozen contract defines each canonical source word as

```text
free_reduce(archived_row36_word + kernel collector normal-form expansion).
```

The receipt's `marked_joint_kernel` object contains only

```text
construction, full_roster, order, roster_sha256
```

but independent derivation requires all four missing data:

```text
pc_basis_order
pc_generators_with_signed_F2_preimage_words
row_normal_form_exponents
canonical_word_derivation
```

This is load-bearing, not merely a schema omission.  The identity-kernel row has zero collector exponents, so its canonical word must equal the archived row-36 word.  The independently required and receipt words are instead:

```text
required: [-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1]
receipt:  [1,1,1,1,-2,-2,-2,-2,1,-2,1,1,2,2,-1,-1,-2,-1,2,2,1,2,2,-1,-1,2,-1,-1,-2,-1]
```

Thus the second and only other failure is `IDENTITY_KERNEL_CANONICAL_WORD`.

Required repair: issue a new immutable p2 receipt+manifest that freezes the collector basis/order, a signed F2 preimage for every pc generator, each row's normal-form exponents, and the canonical-word derivation.  The identity-kernel canonical word must obey the zero-expansion rule above.  The quotient canary need not be rerun.

## Scoped replay that passed

Apart from the two canonicality failures, all 23 remaining checks pass:

- literal A.18 preserves both PB3 relators under all five cofaces; the old reversal mutant is rejected;
- `|G36|=23,328`, `|G36'|=1,458`, and `|G36_ab|=16`;
- the p2 maximal common marked quotient has order 32, the joint kernel has 32 rows, and the complete raw universe has 64 unique ordered rows;
- raw roster SHA-256 is `717c9e294cc764671e05b9aab730f007aeaa29fd0522fbbaf114ef15eaab4bda`;
- the independently enumerated full solvable joint factor has order 93,312, derived subgroup order 5,832, and abelianization order 16;
- the marked PSL(2,8) permutations are independently reconstructed as `x=[8,5,2,1,9,7,4,3,6]` and `y=[2,6,7,5,8,4,1,9,3]`;
- all 64 supplied word candidates map to their declared G36, Q2, and PSL coordinates and reduce exactly to row 36;
- the same supplied word is used by the complete predicate and Dpap replays;
- gate counts are raw 64, charming 16, hexagon 3.10 eight, hexagon 3.11 four, onto four; exclusive reasons are 48/8/4/4;
- the four actual survivors are rows 0, 3, 60, and 63 (zero-based), and all four have identity Dpap residual;
- over all 64 rows the Dpap residual has eight semantic classes of multiplicity eight and eight identity rows; literal and wrong-order residuals coincide on this particular p2 fibre, so this row ledger alone is not the order discriminator;
- isolation/diamond pins, aggregates, exact digests, and the declared destructive controls all replay.

These passes establish a scoped 64-row coordinate/predicate/Dpap replay only.  They do not authenticate the receipt's choice of canonical source representative and therefore cannot close row `CLAIM-COVER`.

## Artifacts and tests

- Checker: `crosscheck/check_d972_row36_bridge_p2_v1.py`, 41,912 bytes, SHA-256 `90826e8246bf74508fceffe05c0a7bfa6733fcbecf670422aa09560a2395757d`.
- Verdict: `crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v1_20260824.json`, 15,846 bytes, SHA-256 `d7952be62729584044defd9060d69851bb35563650069ddf2ca63757ed586a4f`.
- Verdict self-digest: `895b5cf3d59b2e933df5b4ccd7ddbf7966d741191afdb24df515fa2389a64273`.

AST parsing passed.  Two full bounded runs were byte-identical.  The verdict self-digest independently recomputes exactly.  The checker intentionally exits nonzero on the scoped STOP.

## Firewall

No producer source, helper, preregistration, effective source, report, run log, worker result, or other-prime artifact was opened or imported.  No Git, GHA, GAP, workflow, or es7ops action was taken, and `sol/sol_reply_159_iv.md` was not edited.  Do not advance to p3 row36 handoff until a repaired p2 tuple closes this canonicality stop.

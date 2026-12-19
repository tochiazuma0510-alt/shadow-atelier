# Luna task 157ae — authenticated D972 arithmetic subgroup recovery audit

Role: Luna provenance/data auditor. Do not modify implementation, run local
GAP, git, push, or GHA.

The moving-root power game needs an authenticated subgroup `A<=X` inside the
972-element roof shadow group, not a guessed 324-row subset. Search the
repository's accepted theorem K3/A5 materials, frozen certificates,
`provenance/CLAIMS.md`, semantic-M receipts, and prior replies for explicit
arithmetic generators or a lossless row-by-row arithmetic embedding into the
same canonical D972 keys used by the current roof artifact.

Determine one of:

1. a complete already-authenticated generator/list plus an exact bridge to the
   current 972 keys;
2. exact finite data from which such a bridge can be reconstructed without
   number-theoretic assumptions, stating the missing implementation only; or
3. a precise irreducible missing comparison theorem/data item.

Do not infer membership from cardinality 324. Audit whether the subgroup is
normal, its core and coset action (C3 or S3), only if the authenticated data
actually permit it. Write `sol/luna_reply_157ae_arithmetic_subgroup_recovery.md`
with file/line evidence, hashes where relevant, and a fail-closed verdict.

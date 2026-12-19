# Luna task 774 — A4 bordered resume reached-path repair v4

Role: Luna (implementation).  Read the complete Task766 hostile audit before
editing.  Its verdict is controlling: v50 is not dispatchable and all six
Task556 semantic blockers remain open on reached production paths.

## 1. Inputs

Read, first to last:

1. `sol/sol_reply_766_audit_r07_a4_bordered_resume_v50.md`
2. `sol/sol_reply_556_audit_r07_a4_bordered_resume_snapshot_v1.md`
3. `sol/proof_r07_boundary_quotient_bordered_echelon_v434.md`
4. producer v27 and v28
5. checker v37 and v38
6. driver v49 and v50

The live v50 SHA is
`2f0bf83b5f23fa2e7d20caaaa410c576eaed1046014df26369ae3d9bae1b475e`;
the different hash in Task763 is reply-only metadata drift.

## 2. Required versioned outputs

Create only:

- `search/d972_r07_word_independent_successor_kernel_v29.py`
- `crosscheck/check_d972_r07_word_independent_successor_kernel_v39.py`
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v51.g`
- `sol/luna_reply_774_r07_a4_bordered_resume_repair_v4.md`

Do not overwrite frozen predecessors.  Preserve v434 mathematics, candidate
order, roster, caps, row-26 authority, and claim boundary.

## 3. Exact reached-path repairs

Close the six Task766 blockers on the installed production call graph:

1. Bind every row record/event/query/terminal to the one expected `R:<row>`
   derived from the authenticated cursor.  Reject mixed IDs even after a
   terminal reset.
2. In the physical replay pass, validate each candidate against the current
   reducer and insert an accepted row immediately before the next candidate.
   Advance authenticated query state.  Reconstruct and compare the complete
   HEAD (cursor, open query, ranks, counters/digests, epoch, record/event/dual
   counts and completion state); a resealed forged HEAD must fail.
3. Keep one packed B owner plus immutable K, one current body/row and bounded
   scratch.  Do not retain full query target/word/bridge in per-shard metadata
   or a duplicate metadata list.  Use at most two shard decodes: envelope pass,
   then one validate-and-apply pass.  Emit true boundary and combined scales;
   they are not interchangeable.
4. RESOURCE must authenticate/materialize the ordinary continuation, archive
   identity, physical HEAD/tail/chain, counters/authority and exact no-progress
   relation, while avoiding K construction.  Return the checkpoint type the
   inherited checker actually consumes and reach a typed `UNKNOWN_RESOURCE`.
5. Remove row-27-only checker gates.  Authenticate a genuine row-27 origin
   snapshot rather than manufacturing one from final EOF.  Reach restore over
   two physical rows and a final positive EOF with coherent queries/counters.
6. Independently rebuild nonempty K from the word/raw grammar with checker-side
   arithmetic (`rho0`, `rho1`, discrepancy and rows).  Do not copy producer K
   or positive subobjects and compare them back.  Reach the actual positive
   main route and full B+K comparison.

Also bind route selection to the authenticated status, terminal, completeness
and checkpoint type before entering RESOURCE or positive logic.

## 4. Bounded evidence and performance

Add bounded reached-path controls for every counterexample in Task766:
mixed row ID, sequential duplicate/coset, honest R:28, forged HEAD, migrated
2/1 scales, RESOURCE downstream type, genuine two-row restore/final EOF,
fabricated K, and the actual positive main route.  Fixture constants do not
count as coverage; report call counters for installed production functions.

No real archive, production search, GHA, git, network, or delegation.  Do not
introduce multiprocessing, a third shard pass, full-chain rebuild per
candidate, duplicate packed owner, or heavy SELFTEST.  Prefer one coherent
state-machine repair over wrapper patches.

Report exact byte identities and tests, then end with
`READY_FOR_SOL_AUDIT=yes` only if all six reached paths close; otherwise give
one precise remaining blocker and `READY_FOR_SOL_AUDIT=no`.

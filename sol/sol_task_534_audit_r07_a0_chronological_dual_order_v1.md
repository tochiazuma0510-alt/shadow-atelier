# Sol task 534 -- A0 chronological dual-order audit

Role: independent Sol(max) mathematical/code audit.  Do not edit implementation,
dispatch GHA, or run a heavy local production replay.  Reply only to
`sol/sol_reply_534_audit_r07_a0_chronological_dual_order_v1.md`.

## Frozen question

The current A0 physical echelon inserts rows chronologically.  In
`search/d972_r07_a0_pb34_direct_quotient_owner_v12.py`, `add` reduces a new
row through `self.order` and appends its pivot, but `dual` back-solves through
`sorted(self.order, reverse=True)`.  The accepted rank143 checkpoint has 100
new distinct pivots, all `Q/block1/b`, but they are not lexicographically
monotone (45 adjacent inversions).

Audit whether the produced current dual is guaranteed to annihilate every
chronological basis row.  For a generic incremental echelon, determine the
correct back-substitution order and give a tiny explicit F3 counterexample if
the current code is unsound.  Then inspect the actual checker chain used for
run 33579991982 and run 33630254997: say explicitly whether it independently
checks all-basis annihilation after every appended row, or merely reconstructs
the same dual digest/state.

## Exact scope boundary

1. Distinguish three claims:
   - each stored literal row is genuine and rank-raising under chronological
     reduction;
   - the target remainder / zero test is sound;
   - the stored dual/profile and dual-guided selector are sound.
2. Do not demote genuine independent literal rows without a reason.  State
   whether rank143 remains a valid span prefix even if the dual is wrong.
3. If possible without heavy replay, inspect stored pivot/source metadata or
   the existing 695 MB rank43 profile checkpoint to decide whether the actual
   rank143 dual demonstrably fails annihilation.  If not, mark the actual
   annihilation question UNKNOWN while still deciding the generic code issue.
4. Recommend only the smallest mathematically necessary repair.  No broad
   refactor, self-test expansion, or performance redesign.
5. Use candidate/cross-checked/verified terminology exactly.  No fake, COMMON,
   NONMEMBER, lift, or Ihara promotion.

Relevant artifacts:

- `sol/sol_reply_530_audit_r07_a0_rank143_artifact_v1.md`
- rank143 checkpoint:
  `C:/Users/81905/AppData/Local/Temp/shadow-atelier-a0-33579991982-8968159ab3654d3c9d9e24831dc42aa8/d972_r07_a0_actual_tau_free_rank_ladder_v11_output.checkpoint`
- rank43 profile checkpoint:
  `C:/Users/81905/AppData/Local/Temp/a0-profile-33391325650-d356d095c0564a4c90c19a637dddee9f/d972_r07_a0_actual_dual_weight_profile_v1_output.checkpoint`
- active lazy run head `22eec63821ec4b64e5030b7a48dcb28480c910e8`, run
  `33630254997`.

Return one of:

- `DUAL_ORDER_SOUND`, or
- `DUAL_ORDER_REPAIR_REQUIRED`,

with the exact claim-boundary consequence.

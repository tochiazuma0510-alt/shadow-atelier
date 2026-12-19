# Task 589: independent audit of v461 Fox-jet transparency

Role: Sol(max), mathematical adversarial audit only.  Do not edit the proof,
implementation, workflows, GHA, or Task565.

Read in full:

- `sol/proof_r07_fox_jet_transparent_normalizer_v461.md`
- `sol/proof_r07_explicit_normalizer_words_v459.md`
- `sol/proof_r07_uniform_coarse_tower_normalizer_v460.md`
- `sol/proof_r07_first_rung_seven_functional_legality_v457.md`
- `sol/proof_r07_instruction_tree_relative_layer_lift_v395.md`
- `sol/sol_reply_585_audit_r07_explicit_normalizer_words_v1.md`
- `sol/sol_reply_586_audit_r07_uniform_coarse_tower_normalizer_v1.md`

Audit every numbered section, especially:

1. whether zero in `H1(R_Q;F3)` is legitimately zero as the Cayley-graph Fox
   cycle used by every registered occurrence;
2. whether `(quotient value, Fox row)` equality is a congruence for all typed
   instruction-tree contexts without making v394's rejected common-action
   identification;
3. whether the actual linearized physical operator really factors through
   those separate occurrence jets, so (4.2) follows;
4. whether `S_Q=K_Q` and the claim that only five legality rows remain at
   order 54432 follow constructively;
5. whether the reduction-compatibility statement (5.1) needs an additional
   hypothesis or weakening; and
6. whether any statement accidentally reaches below `Omega_0`, proves the
   v395 relative-kernel equality, or changes the A0/v220 numerator.

Return exactly one of `PASS`, `PASS_AFTER_REPAIR`, or `FAIL`.  If repair is
needed, give exact replacement language but do not edit v461.  Record byte
counts and full SHA-256 hashes.  Write only
`sol/sol_reply_589_audit_r07_fox_jet_transparent_normalizer_v1.md`.

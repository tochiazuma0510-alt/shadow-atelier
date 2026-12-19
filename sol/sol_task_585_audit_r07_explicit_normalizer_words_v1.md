# Task 585 — adversarial audit of explicit normalized-kernel words v459

Role: independent Sol(max) mathematical auditor.  Read every section of this
task and write only
`sol/sol_reply_585_audit_r07_explicit_normalizer_words_v1.md`.  Do not edit the
proof, implementation, workflows, or launch GHA.

Audit `sol/proof_r07_explicit_normalizer_words_v459.md` against the pinned
sources it cites, especially:

- `scratchpad/a0_v2_words.json` and `scratchpad/a0_v2_words.py`;
- `scratchpad/a0_paper_delta_v2.g` and its output;
- the exact quotient tower in
  `sol/fable_reply_r07_a0_paper_closure_v2_addendum.md` plus errata;
- v457/v458 definitions of `J`, `nu`, `Omega`, and `Omega_2`.

## Required checks

1. Independently reconstruct/free-reduce
   `r_x=q_1 q_6^(-2) q_7^4 q_9` and
   `r_y=q_8^(-1) q_4^(-1)` from the pinned nineteen-word roster.  Recompute
   their exponent vectors, lengths, and compact-JSON SHA-256 values, then do
   the same for `c_x=r_x^9`, `c_y=r_y^9`.
2. Check the group inclusions exactly: each `q_j in Omega_0`,
   `Theta(Omega_0)=Gamma`, `Omega_0 subset Omega_2`, and the cited
   `Exp(Gamma)=9`.  Decide whether these facts really imply the *literal*
   ninth powers lie in `Omega`, not merely in an abelianized kernel.
3. Check (without assuming the conclusion) that in
   `H_1(Omega_2;F_3)`, `[r_i^9]=0`, and that the rung map called `J` is the
   relevant inclusion on first homology.  Challenge characteristic, action,
   and right/left Fox convention issues.
4. Check `nu(c_x)=e_x`, `nu(c_y)=e_y`, hence `e2=2`, and all stated dimension,
   five-row, and deficit-three consequences against v457.
5. State whether this genuinely supplies the two literal adjustment words
   missing in v458.  Do not confuse this normalization lemma with the still
   open physical fibre or A0.

Return exactly one verdict: `PASS`, `PASS_AFTER_REPAIR`, or `FAIL`.  Give exact
minimal repairs for any defect.  Record proof/reply sizes and SHA-256 hashes.
`verified` remains false absent Lean.

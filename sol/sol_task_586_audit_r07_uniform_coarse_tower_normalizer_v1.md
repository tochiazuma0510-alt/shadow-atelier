# Task 586 — audit the uniform coarse-tower normalizer v460

Role: independent Sol(max) mathematical auditor.  Read
`sol/proof_r07_uniform_coarse_tower_normalizer_v460.md`, v459, and Task585's
reply in full.  Write only
`sol/sol_reply_586_audit_r07_uniform_coarse_tower_normalizer_v1.md`; do not
edit proofs, code, workflow, or run GHA.

Decide whether the same literal `c_x,c_y` really lie in `ker J_Q` for every
quotient `Q` of `Q0`, including the exact 504, 2016, 54432, and Q0 floors.
Check every kernel-inclusion direction, the induced homology maps, the
closed-form selector `N(c)`, and its compatibility as floors change.  Challenge
the claim that no stage-dependent choice remains for normalized exponent.
Also enforce the boundary: this must not be called a full cofinal/profinite
relative-dihedral homotopy or a physical/A0 solution.

Return `PASS`, `PASS_AFTER_REPAIR`, or `FAIL`, with only necessary repairs.
Record proof/reply sizes and SHA-256; `verified=false`.

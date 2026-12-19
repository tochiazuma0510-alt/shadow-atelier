# Sol(max) Task624: targeted dual decision immediately after fresh rho2

Role: Sol mathematical auditor.  No implementation, production, GHA, git,
or broad literature search.  Read the complete inputs below and answer the
single forward question: after Task623 supplies an independently accepted
fresh `rho2 in F3^48384`, can grade two be decided exactly by a residual-
targeted primal/dual computation without first materializing the full
target-independent Task565 physical closure?

Write only
`sol/sol_reply_624_audit_r07_rho2_targeted_dual_decision_v1.md`.

## Required inputs

Read completely:

- `sol/proof_r07_grade1_to_grade2_split_presentation_handoff_repair_v451.md`;
- `sol/proof_r07_grade2_streamed_transcript_and_walsh_factorization_v452.md`;
- `sol/proof_r07_grade2_direct_character_slice_v453.md`;
- `sol/sol_reply_568_audit_r07_a0_grade2_prebuild_v1.md`;
- `sol/sol_reply_570_audit_r07_grade2_streamed_transcript_v1.md`;
- `sol/sol_reply_571_audit_r07_grade2_direct_character_slice_v1.md`;
- `sol/proof_r07_endpoint_signature_precision2_consumer_v471.md`;
- the grade-two implementation surfaces in
  `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py`, but only as needed
  to determine the exact offer/action/boundary operators.

## Exact question

Let `M2 <= F3^48384` be the canonical physical grade-two correction image
defined by v451/Task565, including both direct H2 images and lower-dependent
connection rows.  For one authenticated residual `rho2`, determine whether
the dichotomy

```text
rho2 in M2: return exact literal coefficient ancestry;
rho2 not in M2: return an exact lambda with lambda(M2)=0, lambda(rho2)!=0
```

can be reached by demand-driven column/row generation, transpose closure,
Krylov/orbit closure, or another exact finite construction which touches only
the part forced by `rho2`, rather than building all of M2 first.

The reply must:

1. state and prove the precise finite-dimensional correctness theorem;
2. distinguish a genuinely smaller exact algorithm from merely hiding the
   same full closure behind an oracle;
3. preserve all six monomials, occurrence coupling, lower-first companion
   coefficients/scales, and literal ancestry needed on MEMBER;
4. give a fail-closed stopping rule: only an exhausted exact invariant space
   may yield NONMEMBER; resource exhaustion is UNKNOWN;
5. identify the minimal authenticated inputs which a future Luna
   implementation would need and whether existing Task565 code can provide
   them without its known Task568 blockers;
6. give honest worst-case and result-dependent time/memory bounds; and
7. end with one of `TARGETED_DUAL_PAPER_GO`, `TARGETED_DUAL_NO_ADVANTAGE`, or
   `TARGETED_DUAL_BLOCKED`, with no grade/A0/fake/Ihara overclaim.

Prefer a constructive theorem and an immediately implementable exact
operator interface.  Do not spend time re-auditing row 36, the 648 labels,
Task601, or unrelated A4 code.


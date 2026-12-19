# Sol Task 546 — independent bounded audit of the A4 bordered-echelon resume

Role: Sol(max), mathematical and adversarial implementation audit only. Read
every numbered section in order. Do not edit implementation files, run the
841-MB production artifact, dispatch GHA, commit, push, or use es7ops. Write
only `sol/sol_reply_546_audit_r07_a4_bordered_echelon_resume_v1.md`.

## 1. Frozen scope

Read in full:

1. `sol/luna_reply_533_r07_a4_bordered_echelon_resume_v1.md`;
2. `sol/luna_task_533_r07_a4_bordered_echelon_resume_v1.md`;
3. `sol/sol_reply_532_audit_r07_a4_row27_resource_artifact_v1.md`;
4. `sol/proof_r07_a4_bordered_echelon_resume_v434.md` if present;
5. the four Task533 deliverables named in its reply;
6. only the directly pinned prior proof/audit inputs needed to check the
   claimed transport.

Freeze exact byte counts and SHA-256 values. Preserve the ruling that run
33579631937 has zero durable row27 progress and that its physical state is
only an index-consistent resume candidate until full chain authentication.

## 2. Mathematical audit

Check that the bordered construction represents one immutable materialized
boundary owner plus streamed deltas, without changing the exact physical
membership problem. Prove or refute the coefficient-ledger reconstruction,
the distinction between the strict scale-1 frozen migration gate and the
normalized scale-2 post-base insertion, the dual pullback, and base-plus-delta
resume. Check that no accepted K row, correlation across six occurrences,
pivot order, or row27 candidate can be lost or duplicated.

## 3. Adversarial implementation audit

Inspect the actual reachable production call graph, not unused helper
definitions. In particular check:

- the archived ZIP/head/shard chain must be authenticated before its data is
  trusted, and the stated release/run/head identities are fail closed;
- production does not rebuild or simultaneously retain the former duplicate
  112,355-row boundary store;
- ordinary HEAD/delta commit order is crash safe and row27 is not advanced
  before a completed query is durably sealed;
- RESOURCE and positive terminals are mutually exclusive and checker output
  cannot be fabricated by a fixture branch;
- no unnecessary full-copy, quadratic materialization, full archive extract,
  SELFTEST, or other avoidable slow path is reachable in production;
- peak-memory reasoning is explicit enough to decide whether the same 8-GB
  failure mechanism has actually been removed.

Use only bounded compile/fixture/static checks. Do not download or expand the
841-MB asset. Mutate temporary copies outside the repository if a small
negative control is useful.

## 4. Verdict and next action

Return one of `A4_BORDERED_RESUME_GO`,
`A4_BORDERED_RESUME_PASS_AFTER_REPAIR`, or `A4_BORDERED_RESUME_STOP`, listing
only concrete mandatory repairs. Separately state whether it is safe for the
parent to commit/push/dispatch the exact driver, and give the smallest next
production action. Do not promote A4 progress, fake, Ihara, or verification.
End with `verified=false`.

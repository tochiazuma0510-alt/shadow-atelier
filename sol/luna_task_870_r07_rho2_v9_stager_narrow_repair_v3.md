# Luna Task 870 -- rho2-v9 stager single-defect repair v3

You are Luna.  This is a deliberately tiny release repair.  Read completely
`sol/sol_reply_837_audit_r07_targeted_grade2_rho2_v9_fixture_repair_v8.md`
and the current
`search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py`.

Create only:

1. `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py`;
2. `sol/luna_reply_870_r07_rho2_v9_stager_narrow_repair_v3.md`.

Do not edit the v2 file, either grade-two validator, a workflow, or any other
file.  Do not use git, credentials, GHA, or the production artifact.

Repair exactly Task837's sole blocker: in the production-default
`contract is None` path, compute `staged_output_bytes` over receipt records,
not dictionary keys.  Prefer the already selected local `records` and sum
`records.values()`.  Make no unrelated hardening or refactor.

Run external-pycache syntax compilation and the existing bounded selftest.
Add one bounded public default-branch regression fixture that reaches the
ordinary `stage_flat(input, output, acquisition)` call with `contract=None`,
requires successful return after promotion, exact output roster/bytes, and
the expected byte count, and also retains the existing-destination rejection.
The fixture must not be selectable by the production CLI.

Report exact command results and byte/LF/SHA-256 receipts.  Preserve all
grade/A0/COMMON/cofinal/fake/Ihara/cross_checked/verified claims as false.
End with either

```text
R07_RHO2_V9_STAGER_V3_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker.

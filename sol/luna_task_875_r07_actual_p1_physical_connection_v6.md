# Luna Task 875 -- physical-connection two-line release repair v6

You are Luna. Read completely:

- `sol/sol_reply_874_audit_r07_actual_p1_physical_connection_v5.md`;
- `sol/luna_reply_872_r07_actual_p1_physical_connection_v5.md`;
- the complete v5 producer/checker/workflow.

Repair exactly the two fatal Task874 blockers. Do not revisit the gates which
passed, redesign arithmetic, add general hardening, run production/GHA, use
git/credentials, or touch unrelated files.

Create only:

1. `search/check_d972_r07_canonical_p1_physical_connection_v6.py`;
2. `.github/workflows/d972-r07-canonical-p1-physical-connection-v6.yml`;
3. `sol/luna_reply_875_r07_actual_p1_physical_connection_v6.md`.

Continue to use the unchanged v5 producer with its frozen receipt.

## Required repairs

1. In the independent checker, define and use its own exact physical
   coordinate-index formula required by `occurrence_records`; do not import or
   call the producer.  The ordinary production call chain
   `PhysicalSourceAdapter.__init__ -> validate_complete_task712_maps ->
   occurrence_records` must execute on a bounded production-shaped fixture
   and compare the complete map.  A missing/changed local index calculation
   must make that regression fail.
2. Fix only the stray indentation in the workflow's `Prepare canonical launch
   and fresh/resume boundary` Python heredoc.  Extract the exact parsed heredoc
   body after YAML block indentation and compile/execute it against bounded
   dependency-injected metadata, so ordinary `bash -n` cannot hide another
   Python indentation failure.
3. After the final checker/workflow bytes are frozen, refresh every affected
   checker/workflow byte/LF/SHA receipt. Keep the unchanged v5 producer receipt
   exact. Re-run immutable-source preflight against all final files.

Run external-pycache compile, checker selftest, the unchanged producer
selftest, YAML parse, all workflow shell `bash -n`, exact embedded-Python
compile, and a bounded complete production-call-chain map comparison. No
production artifact. Report exact command results and final receipts.

End with either

```text
R07_ACTUAL_P1_PHYSICAL_CONNECTION_V6_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. `SAFE_TO_DISPATCH_GHA=no` until a new Sol(max)
audit. All connection/grade2/A0/COMMON/cofinal/fake/Ihara/cross_checked/
verified claims remain false.

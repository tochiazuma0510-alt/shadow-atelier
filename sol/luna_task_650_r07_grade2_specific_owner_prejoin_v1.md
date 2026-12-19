# Luna Task650 — grade-two-specific owner/checker pre-join implementation

## Role and scope

You are Luna. Implement only the finite pre-join work authorized by
`sol/sol_reply_647_r07_task640_to_v474_grade2_launch_contract.md`, sections 1--7,
especially steps 2--7 at lines 649--668. Read that reply in full before editing.

Task640's real `rho2` artifact is not yet accepted. Therefore this task must not
invent, guess, or embed result-dependent run/artifact/hash values. Leave one
explicit fail-closed immutable join slot for step 8. The workflow must remain
inert. Do not edit or rehabilitate Task565 and do not build a generic grade-e
framework.

## Required deliverables

Create one versioned grade-two-specific producer, one independently
reconstructed nonimporting checker, and one inert bounded GHA workflow. Choose
clear new v1 paths and list them in the reply. The implementation must realize
the exact interfaces, coordinate orders, source-parent gates, replay duties,
streaming/resource envelope, checkpoint taxonomy, MEMBER/NONMEMBER semantics,
and live-validator mutations specified by Task647.

In particular:

1. Ingest the exact Task554 prepare/four-block presentation parents and close
   every structural, 44-seed, `4*8059` actor, normalization, independence, DAG,
   and v451 preflight gate required by Task647. Do not treat Task565 output as
   an authority.
2. Implement producer-side precision-two arithmetic plus `Presentation1`,
   `lift2`, `connection_step`, one requested `defect_slice`, forward/adjoint
   maps, packed echelon/pairing, raw ancestry, canonical separator, and the
   CEGAR/checkpoint state machine exactly as contracted.
3. Reconstruct all semantic arithmetic and maps independently inside the
   checker: it must import/execute neither the producer nor Task565 nor a shared
   executable helper. Tiny tests must drive the same validators used by the
   production path.
4. Include every mutation family named in Task647 lines 658--665 and prove by
   serial selftest output that each is rejected. Include exact checkpoint/resume
   validation, literal MEMBER expansion, the four-orbit NONMEMBER replay, EOF
   checks, and fail-closed `NOT_READY`/`UNKNOWN_RESOURCE` routing.
5. Respect the 7-GiB envelope by streaming/mapping packed live families; never
   form Python object forests or retain a duplicate dense 329-MB basis. Add
   honest progress counters and bounded checkpoint cadence. Do not run the
   heavy production search locally.
6. The workflow is success-only for a terminal artifact and checkpoint-only on
   a resource cap. It must contain an explicit inert guard and a fail-closed
   missing-Task640-join gate. Do not dispatch it.

## Bounded validation

Run only bounded serial local checks: syntax compilation, producer selftest,
checker selftest/mutations, safe YAML parsing, forbidden import/exec scan, and
an inert-guard check. No parallel local Python and no production-scale run.

If some contracted component cannot honestly be completed in this task, mark
it `NOT_READY` with the exact missing finite datum or code path. Do not replace
it with a toy/synthetic production validator and do not broaden the design.

## File contract

Besides the three new implementation files, write only
`sol/luna_reply_650_r07_grade2_specific_owner_prejoin_v1.md`. Do not modify any
other worktree file. The reply must contain:

- exact paths, byte sizes, LF line counts, and SHA-256 values;
- source/parent pins actually enforced;
- bounded commands and exact outcomes;
- mutation count and live-validator coverage;
- memory/checkpoint/progress design;
- a checklist against Task647 steps 2--7;
- a precise list of the still-empty Task640 step-8 join fields;
- final marker `READY_FOR_SOL_STATIC_AUDIT` or `NOT_READY`.

This is implementation candidate work only; do not call it cross-checked or
verified.

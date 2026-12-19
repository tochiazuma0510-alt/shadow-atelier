# Luna task 157ct - CANCELLED / fixed row-18 Theta / Moore / horn decision

`CANCELLED_SUPERSEDED`: do not execute this task.  The researcher directed
that the already settled proof chain must not be reopened.  The active work is
implementation of the literal typed stage lift from the frozen
surgery+torsor+power design, not another audit of its mathematical premises.

## Role and no-repeat rule

You are Luna.  This is a narrow continuation from the already completed
audits, not a restart.  Read these replies in full first:

- `sol/luna_reply_157be_brunnian_c2_bridge.md`
- `sol/luna_reply_157bh_cw_square_lift_audit.md`
- `sol/luna_reply_157ck_b4_surgery_torsor_power.md`
- `sol/luna_reply_157cl_b4_arithmetic_frattini_detector.md`
- `sol/luna_reply_157cq_b4_cofinal_compactness.md`
- `sol/luna_reply_157cr_b5_kernel_surgery.md`

The general implication `D([F2,F2]) subset Theta_3(F3)` was already refuted,
and a Moore boundary was already shown not to be an arbitrary typed PB3
correction.  Do not repeat those conclusions.  The only new question is the
single canonical outside target below.

Do not run local GAP or Python.  Do not run Git or GitHub Actions.  You may
use light read-only file inspection and primary-PDF page images.  Modify only
`sol/luna_reply_157ct_row18_theta_horn.md`.

## Frozen target

Use zero-based roof row 18 exactly:

```text
m = 0
key = [0, [[2,0],[7,0],[0,0]], [1,2,3,4,5,6,7,8,9]]
f word = [-2,-2,-1,-1,2,2,1,-2,-1,-1,2,1,1,-2,1,1,1,1,2,1,-2,-2,1,1]
```

Under the accepted marking this is the pure axis `(1,0)`, outside every
allowed arithmetic line.  By the corrected compactness theorem, it is enough
to lift this one fixed target independently at every cofinal isolated stage;
no preselected parent lift is required.

## Exact questions

1. Form the literal discrete pentagon defect `D(f)` using the five A.18
   substitutions and the exact product/inverse order from the primary paper.
   Decide specifically whether this `D(f)` lies in
   `Theta_3(F3) intersect Brun_4`.  The old counterexample `f0` is irrelevant
   unless its separator also evaluates nonzero on this exact row-18 defect.
2. Prefer a paper proof or a lossless finite certificate.  If exact subgroup
   membership is algorithmically decidable by Artin combing, a retraction,
   Moore decomposition, or a faithful normal form, write that algorithm and
   prove both acceptance and rejection meanings.  A finite-degree Magnus
   pass is not a membership proof; a nonzero separating functional is a valid
   rejection proof.
3. If membership holds, compute its exact class in

   ```text
   (Theta_3(F3) intersect Brun_4) /
   (Theta_3(F3) intersect d0(QBrun_5)) ~= C2.
   ```

   Then audit the *actual GT-shadow square* at `m=0`, not the naive word
   square.  Decide whether the composition law induces addition of this
   fixed class and whether the row-18 square has Moore-boundary defect.
4. If the fixed square is a Moore boundary, test the narrower horn question:
   can the particular filler be converted, using the B5 paper's explicit
   push/surgery maps, into one permitted PB3 representative correction at an
   arbitrary finite typed stage while preserving the row-18 roof reduction,
   both hexagons, all five cofaces, marking, charming/onto, and settlement?
   This must be an explicit map/identity for this target, not the already
   rejected general assertion.
5. If a machine decision is needed, specify the smallest GHA-only
   implementation contract (producer, genuinely independent checker,
   workflow): exact inputs and hashes, exact normal form/subgroup certificate,
   mutation tests, terminal meanings, and resource bound.  A positive
   certificate must explain why it yields a uniform typed operation for
   arbitrary isolated refinements; otherwise label it only a discrete or one-
   stage result.

The desired positive chain is:

```text
fixed row-18 typed square/horn lift at every isolated stage
  -> SINGLE(row18) on a cofinal family
  -> common-refinement FIP and compactness (157cq)
  -> B4-B.
```

End with exactly one token:

- `ROW18_THETA_HORN_CLOSED`
- `ROW18_THETA_HORN_GHA_DECISION_READY`
- `ROW18_THETA_HORN_REJECTED`
- `ROW18_THETA_HORN_BLOCKED`

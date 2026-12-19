# Luna task 157cs - CANCELLED / pure-axis universal typed lift / gauge audit

`CANCELLED_SUPERSEDED`: do not continue this audit.  Replies 157w, 157z,
157be, 157bh, and 157ck already fixed the relevant mathematical frontier.
Per researcher direction, the proof chain is frozen and the active task is
implementation of its literal typed stage lift only.

## Role and scope

You are Luna.  This is a bounded exact audit of the remaining B4-B step.
Do not run GAP, Python, Git, or GitHub Actions.  Modify only
`sol/luna_reply_157cs_pure_axis_universal_gauge.md`.

Read the canonical GT-shadow definitions from the local primary PDF by page
image where a formula matters, plus these local records in full:

- `sol/luna_reply_157cl_b4_arithmetic_frattini_detector.md`
- `sol/luna_reply_157ck_b4_surgery_torsor_power.md`
- `sol/luna_reply_157cq_b4_cofinal_compactness.md`
- `sol/luna_reply_157cr_b5_kernel_surgery.md`
- `sol/luna_reply_157w_fixed_obstruction_class.md`
- `sol/luna_reply_157z_index3_transfer.md`
- the frozen 972-key and word artifacts cited by reply 157cl
- the literal B4/A.18 definitions and coface/deletion conventions used by the
  current v2 obstruction workflow

Do not confuse this target with the unrelated order-five automorphism `rho`
audited by `d972_b4_rho_inner_audit_v1.py`.

This line was already audited in replies 157w and 157z.  Do not restart that
audit or repeat its conditional inner-invariance and transfer theorems.  Treat
them as the established starting point.  Report only the delta created by the
new 157cq observation: a preselected parent need not lift, and one fixed
outside roof point surviving independently at every cofinal stage is enough.
If that weakening does not close the old typed-innerness gap, say so briefly
and move immediately to the exact remaining stagewise construction.

## Frozen target and terminal implication

The target is zero-based roof row 18

```text
[0, [[2,0],[7,0],[0,0]], [1,2,3,4,5,6,7,8,9]]
```

with word

```text
[-2,-2,-1,-1,2,2,1,-2,-1,-1,2,1,1,-2,1,1,1,1,2,1,-2,-2,1,1].
```

Under the accepted factor marking it is the pure axis `(1,0)` and is outside
every possible arithmetic subgroup `A` of the frozen type.  By reply 157cq,
it is enough to produce one literal typed lift of this target independently
at every member of a downward-directed cofinal isolated family.  A lift of a
preselected parent is not required.

## Concrete question

Decide whether this pure-axis roof element is forced to lift through every
isolated B4 refinement because its action is induced by a fixed inner, gauge,
or natural-transformation operation on the full typed B4/PaB diagram.

The word `inner` must be typed precisely: distinguish conjugation in one
finite quotient, inner automorphisms of B4/PB4, objectwise gauge in PaB, and a
boundary in the complete A.18 deformation/correction complex.  Only an
operation which preserves the marking, both hexagons, the five literal
cofaces/pentagon, representative independence, and onto condition counts.

## Required work

1. Write the exact `T_{m,f}` formulas and all B3/B4 maps used for row 18,
   with left/right conjugation and coface conventions fixed from the primary
   source.  Identify the exact `m=0,f` representative at the roof.
2. Test on paper whether the induced map is conjugation by a fixed braid or
   an objectwise PaB gauge transformation.  If yes, give the conjugators at
   every object and prove naturality under all relevant cofaces/deletions.
   If no, give the earliest exact quotient or relation which obstructs it.
3. Translate the same question into the complete correction complex
   `C0 -> C1 -> C2 -> C3`: compute the row-18 class modulo gauge and relation
   boundaries.  State whether it is universally zero, universally available,
   or genuinely extension-dependent.  A Burau-only equality is insufficient.
4. If a universal operation exists, prove directly that for every isolated
   `K <= M` it gives a literal `h_K in ML(K)` reducing to row 18.  Then invoke
   reply 157cq to close B4-B, with no stronger parent-preserving hypothesis.
5. If the direct gauge claim fails, combine an arithmetic typed base lift
   with the user-proposed surgery + torsor operation and determine the exact
   finite equation whose solution changes the roof by the pure-axis coset
   while killing all literal defects.  Explain whether the B5 no-go in 157cr
   applies or whether this is a different horn/gauge correction.
6. If one finite computation can decide the remaining question, specify a
   lossless GHA-only producer/checker contract: exact inputs, finite universe,
   pass/fail meaning, mutation tests, and why a positive result is uniform in
   arbitrary isolated refinements rather than only one first layer.  Do not
   implement or run it in this task.

Do not treat a special non-cofinal chain, a coarse `C2^6` identity operator,
or one ambient `C2^24` layer as a universal proof.  Conversely, do not demand
coherent parent lifts after the common-refinement compactness theorem removed
that unnecessary condition.

End with exactly one token:

- `PURE_AXIS_UNIVERSAL_LIFT_CLOSED`
- `PURE_AXIS_UNIVERSAL_LIFT_FINITE_DECISION_READY`
- `PURE_AXIS_UNIVERSAL_LIFT_BLOCKED`

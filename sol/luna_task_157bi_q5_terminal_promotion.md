# Luna task 157bi — q5 Burau zero-fiber terminal promotion audit

You are Luna, acting as an adversarial mathematical auditor.  Do not run local
GAP, git, push, GHA, or edit implementation.  Write only
`sol/luna_reply_157bi_q5_terminal_promotion.md`.

## Objective

The parent has launched the repaired `d972-burau-tuple-v4` workflow.  Decide in
advance exactly what a q=5 receipt with
`CANDIDATE_B4_A_BURAU_FINITE_ZERO_FIBER` would prove, and close every bridge
needed to promote it to the terminal 972-roof A alternative if possible.  A
candidate label is not a theorem.

Read the current v4 producer/checker/workflow and the relevant prior audits,
especially:

- `sol/luna_reply_152_b4_a_terminal_bridge.md`
- `sol/luna_reply_152_a18_defect_to_b4a_v1.md`
- `sol/luna_reply_152_b4_typed_promotion.md`
- `sol/luna_reply_156b_burau_lowmem_impl.md`
- `sol/luna_reply_156d_burau_v3_audit.md`
- `sol/luna_reply_156e_burau_v3_repair.md`
- `sol/luna_reply_157bg_burau_tuple_v4_workflow_repair.md`
- primary formulas in `papers/2008.00066-what-are-gt-shadows.pdf`.

## Required gates

1. Identify the exact finite group/subgroup, kernel, PB4 quotient, five A.18
   maps, and the eight representative corrections scanned in each row.  State
   whether all permitted representatives over a genuine finite B4-normal
   refinement are exhausted, rather than merely a chosen affine subset.
2. Prove or refute that a zero identity-defect fibre for one roof row is a
   literal pentagon zero-fibre at an object `K in NFI_PB4(B4)`, with both
   hexagons, marking, charming and onto conditions retained.  Do not infer
   subgroup normality, finite index, source typing, or isolatedness from a
   matrix computation.
3. If the raw q5 target is not itself a typed/isolated object, determine whether
   taking B4 core and then isolated refinement preserves the zero fibre.  Pay
   attention to the direction of quotient maps; only downward persistence of a
   failed lift may be used when proved.
4. Connect one sound failed outside row to the index-3 dichotomy.  Specify
   whether one failed row forces the entire genuine image to be the arithmetic
   subgroup of order 324, hence all 648 outside rows A(fake), and list every
   cardinality/subgroup premise used.
5. If promotion is blocked, give the smallest additional replay or theorem
   needed and say whether the current v4 receipt already contains the raw data
   to construct it without a new heavy computation.

End with exactly one token:

- `Q5_ZERO_FIBER_TERMINAL_A_IF_OBSERVED`
- `Q5_ZERO_FIBER_NEEDS_<short_reason>`
- `Q5_ROUTE_REFUTED_<short_reason>`


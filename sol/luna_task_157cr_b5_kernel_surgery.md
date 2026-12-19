# Luna task 157cr — B5 kernel surgery for the remaining B4 chief defect

## Role and source

You are Luna.  Read the full local paper
`C:/Users/81905/Desktop/文献リスト/2607.05283v1.pdf`, especially Observation
2.1 and Section 6.3 (Proposition 6.4, Corollary 6.5, and the proof of the main
theorem).  Confirm every formula used from page images, not text extraction
alone.  Also use the exact B4 Main-Line definitions and existing literal A.18
five-coface notes in this repository.

Do not run GAP, Python, Git, or GHA.  Modify only
`sol/luna_reply_157cr_b5_kernel_surgery.md`.

## Concrete question

The paper uses the standard inclusion `i:B4 -> B5` and a push-map correction
`Gamma in K5`, with forgetting/deletion `d5` satisfying `d5 o i=id` and
`d5(Gamma)=1`.  Determine whether this can be adapted to the B4 shadow lift
problem as a **kernel surgery**:

```text
given a partially lifted B4 pair Phi,
choose Gamma in ker(d5),
solve all coupled five-coface/hexagon defects for i(Phi)*Gamma upstairs,
then delete strand 5, retaining the original marked B4 roof downstairs.
```

This is aimed specifically at the sign-module countermodel in reply 157co
and the coupled-chief gap in reply 157cp, not at Burau faithfulness itself.

## Required work

1. Write the exact braid maps and multiplication conventions used in the
   paper.  State precisely which maps are group homomorphisms and on which
   pure/full braid subgroups deletion is defined.
2. Translate the paper's correction into PB4/PB5 Artin generators and the
   five literal A.18 cofaces.  Identify the exact correction fibre/torsor in
   `ker(d5)` and its action on the three complete residuals (two hexagons and
   one five-coface pentagon), including marking/onto constraints.
3. Decide whether the kernel correction supplies the missing common
   correction direction which excludes or kills the F3 sign-module
   obstruction from 157co.  Give an explicit operator/identity, not an
   analogy to parity.
4. Prove a uniform elementary-chief absorption lemma if possible.  Treat
   p=2, p=3, p=5 separately and explain how it combines with the axis /
   moving-reflection outside selector without changing the roof reduction.
5. For nonabelian `S^t`, decide whether ordered kernel surgery plus five
   conjugate correction slots is surjective, or reduce it to one exact finite
   word map.  Do not linearize a nonabelian factor.
6. If the paper does not itself imply the needed identity, isolate the
   smallest additional braid/operad lemma and either prove it directly from
   Artin relations or state one bounded exhaustive finite contract whose
   positive result is sufficient for the literal typed chief step.

End with exactly one token:

- `B5_KERNEL_SURGERY_CLOSED`
- `B5_KERNEL_SURGERY_FINITE_DECISION_READY`
- `B5_KERNEL_SURGERY_BLOCKED`

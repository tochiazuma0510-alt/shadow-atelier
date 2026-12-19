# Sol Task 547 — independent audit of the canonical PSL504 payload

Role: Sol(max), independent mathematical/adversarial audit. Process all
numbered sections in order. Do not edit producer/checker/certificate, commit,
push, dispatch GHA, or use es7ops. Write only
`sol/sol_reply_547_audit_r07_a0_psl504_canonical_payload_v1.md`.

## 1. Inputs and claim boundary

Read in full:

1. `sol/luna_task_545_r07_a0_psl504_payload_canonical_repair_v1.md`;
2. `sol/luna_reply_545_r07_a0_psl504_payload_canonical_repair_v1.md`;
3. `sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md`;
4. the Task545 producer, independent checker and v3 certificate;
5. the pinned v2 certificate and `scratchpad/a0_v2_words.json`.

Freeze final byte counts/SHA-256. This audit may promote only the canonical
PSL504 literal payload. It must not promote full Q0, order 2016, A0, COMMON,
compatible lift, fake, Ihara, or Lean verification.

## 2. Mathematical replay

Independently check that free reduction and F3 collection map exactly the 553
raw terms to the claimed canonical list, without changing the represented
literal correction. Rebuild the marked PSL504 and degree-36 actions. Check
all six occurrence identities for 44 compact seeds and every canonical
literal conjugate, normalized exponents with exact divisibility, the full
PSL504 target replay, both actual PB3 Fox/Tietze boundary relations and actor
equivariance, and the Q0 residual support/distribution/digest and zero PSL504
projection.

Pay special attention to the three prior defects: source y versus PB3 b must
not be conflated; the degree-36 coarse augmentation is one scalar coordinate;
and all degree-36 actions must use degree-36 permutations.

## 3. Checker independence and negative controls

Determine whether the checker reconstructs the facts rather than trusting
the certificate or importing the producer. Confirm that its alternate group
enumeration/pivot convention is genuine where relevant. Run producer/checker
only sequentially and only after no other repository Python production is
active. Re-run the six small mutations, ensuring that the two word mutations
are distinct actual tests and every mutation reaches a named semantic gate.
Reject stale receipt hashes or a validator that only compares a duplicated
constant.

## 4. Verdict

Return exactly one principal verdict:
`PSL504_CANONICAL_PAYLOAD_PASS`,
`PSL504_CANONICAL_PAYLOAD_PASS_AFTER_REPAIR`, or
`PSL504_CANONICAL_PAYLOAD_FAIL`. State whether the v3 payload may replace v2
as the pinned trivial-sector input to Task542. List concrete limitations and
end with `verified=false`.

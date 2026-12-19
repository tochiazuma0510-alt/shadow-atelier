# Luna Task 542 — exact joint C2^2-Fourier floor at order 2016

Role: Luna implementation/computation only. Process every numbered section in
order. Do not change files outside the four designated outputs in section 8.
Do not commit, push, dispatch GHA, use es7ops, or run more than one local
Python process. This is the bounded next quotient, not a resurrection of the
old full-Q0 closure.

## 1. Read and freeze the theorem and payload

Read in full:

1. sol/sol_reply_540_audit_r07_a0_c2fourier_next_rung_v1.md
2. sol/proof_r07_a0_c2fourier_joint_lift_v439.md
3. sol/sol_reply_539_audit_r07_a0_psl504_member_v1.md
4. sol/luna_reply_541_r07_a0_psl504_member_payload_lift_v1.md
5. search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json
6. search/d972_r07_a0_psl504_occurrence_floor_v1.py
7. search/check_d972_r07_a0_psl504_occurrence_floor_v1.py
8. sol/proof_r07_compact_extension_presentation_a0_seed_reduction_v397.md
9. sol/luna_reply_411_r07_a0_compact_pc_invariant_owner_v1.md

Pin every consumed file by exact SHA-256 in the new certificate. Require the
44-relator digest
7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8.
Task541 is being independently audited in parallel, so consume its literal
terms as a pinned candidate input and do not silently promote its status.

## 2. Construct the exact quotient Q1

Construct Q1 = PSL(2,8) x A with A = F2^2 and |Q1| = 2016, marked by
x -> (q_x,(1,0)) and y -> (q_y,(0,1)).

Use the pinned first 9 points for the PSL component and independently verify
that the degree-36 G9 parities are x:(0,1,1), y:(1,0,1), and induce the
stated F2^2 basis. Check the five occurrence substitutions and compute their
matrices and inverses over F2, rather than hard-coding only the resulting
character permutation. Enumerate the 504 PSL elements deterministically and
find shortest deterministic words representing all four pure elements
(1,a) of Q1. Re-evaluate every such word in both components.

## 3. Joint nontrivial-character source

Use the three nonzero characters
lambda_l(a) = (-1)^(l dot a) in F3.

For occurrence o, transport the source character exactly as
lambda -> lambda o (alpha_o^A)^-1. Keep the source-character label until
after actor closure. A common source actor must act in all six tags with:

- the occurrence-specific PSL left translation;
- the common scalar lambda(actor_A);
- no mixing of source-character blocks.

Build one joint initial row for each of the 44 legal compact relators:
(1-e_triv) J_Q1(r_i). Do not initialize 132 unrelated rows. In literal terms
over F3, 1-e_triv = 2 times the sum of the three nonidentity A-elements.

The nontrivial occurrence ambient has exactly
3*6*2*504 = 18,144 coordinates; the constant PB3 coordinate and both
normalised-exponent coordinates vanish here. Close under exactly the four
correlated source actors x,x^-1,y,y^-1. Queue exhaustion is mandatory and
must enforce:

- retained rank <= 1512;
- attempted rows <= 44 + 4*1512 = 6092.

No 1,469,664-state enumeration, no chord basis, no tau construction, no
boundary closure and no heuristic cutoff are allowed.

## 4. Aggregation and exact target

Aggregate only after occurrence transport. Use the same six signed H1/H2
formula as Task538, but retain:

- target character lambda o (alpha_o^A)^-1;
- the PSL left shift from the fixed g760 occurrence prefix;
- the scalar of that prefix's A component in the transported target
  character.

The joint physical coordinates are exactly
(target_character, H1_or_H2, b_or_c, PSL_state), hence
3*2*2*504 = 6,048. Directly Fourier-project the two base hexagon targets
from Q1. Require the trivial projection to reproduce the audited Task538
target, and require for every one of the 44 seeds that the aggregated seed
row equals the direct difference between the corrected and base physical
words in all three nontrivial characters.

Exhaust the occurrence closure, aggregate every retained row, exhaust the
physical image and decide exact membership of the joint target.

## 5. Terminal certificates

For NONMEMBER, persist a complete sparse dual on the 6,048 physical
coordinates, its nonzero target pairing, and enough deterministic closure
data for an independent rerun to prove it kills every final image row.
This is a candidate finite-quotient obstruction; do not call it adopted A0
NONMEMBER before independent Sol audit.

For MEMBER, persist coefficients and complete ancestry. Expand the
nontrivial correction to literal conjugates using the pure-A words and
1-e_triv = 2 times the sum over a != 0. Expand each Task541 PSL504 literal
term through e_triv = sum over a in A using the same pure-A words.
Determine conjugator concatenation order by direct Q1 replay, combine equal
literal terms mod 3, and require:

1. every base relator and final conjugate is an identity in Q1;
2. the full literal correction has normalised exponent (0,0);
3. its direct full-Q1 six-occurrence aggregate equals the full target;
4. its trivial character equals the pinned Task541 solution and its joint
   nontrivial character equals the newly solved system.

Then lift these same literal terms through the pinned degree-36 Q0 marking
and materialise only the canonical sparse residual
T_Q0 - A_g^Q0(z_1). Persist its support, coefficient distribution and
SHA-256 plus a deterministic reconstruction recipe, but not the huge body.
Require its projection to Q1 to be literally zero. Do not solve the
order-54432 or full-Q0 residual in this task.

## 6. Independent checker

Create a checker that does not import the producer or any new shared helper.
Use a different PSL enumeration/pivot convention. Rebuild from frozen word
and group inputs:

- Q1 and the pure-A words;
- the character table and all inverse transports;
- all 44 joint seed rows, four actor actions and exhausted closure;
- six-prefix aggregation including A scalars;
- target and every direct seed identity;
- the terminal MEMBER payload or NONMEMBER dual.

For MEMBER, independently replay the final literal correction in Q1 and
recompute the Q0 residual support/digest and zero Q1 projection. For
NONMEMBER, independently replay exhaustion, annihilation and target pairing.
Run only a small mutation suite covering one semantic group/character field,
one terminal payload field and one downstream flag. No long SELFTEST or
large mutation campaign.

## 7. Runtime discipline

Compile first, then run producer and checker sequentially with unbuffered
progress at least every 256 attempts or 30 seconds. Measure wall time and
peak RSS if readily available. This bounded system should remain local while
it is small. If either process exceeds 15 minutes or approaches 8 GB, stop
with a typed UNKNOWN_RESOURCE, preserve a resumable compact state if useful,
and report to the parent; do not start parallel workers or redesign the
mathematics. The parent alone may prepare or dispatch GHA.

## 8. Designated outputs and reply

Create only:

1. search/d972_r07_a0_c2fourier_joint_floor_v1.py
2. search/check_d972_r07_a0_c2fourier_joint_floor_v1.py
3. search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json
4. sol/luna_reply_542_r07_a0_c2fourier_joint_floor_v1.md

The reply must state exact commands, timings, sizes/SHA-256 values, all
ranks/attempt counts, terminal, certificate checks and mutations. End with:

PSL504 TRIVIAL FLOOR: [pinned input status]
ORDER-2016 JOINT NONTRIVIAL FLOOR: [candidate/cross-check status]
ORDER-2016 FULL FLOOR: [status]
ORDER-54432 / FULL Q0: NOT DECIDED
A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED
verified=false

On any semantic mismatch, stop with UNKNOWN_SEMANTIC and keep every
downstream claim false.

## 9. Parent runtime addendum

Task540 F4 also proves an equivalent block-local implementation. To avoid
dense elimination across three disjoint source-character blocks, Luna may
initialize 44 rows separately in each of the three source characters, close
three width-6,048/rank-at-most-504 source systems, and then combine all their
aggregated rows in one joint physical membership test. In that implementation
the exact attempt bound is 3*44+4*1512 = 6,180 rather than 6,092. Target
character transport and physical aggregation remain joint. This addendum
supersedes only the 44-row/6,092 implementation constraint; every semantic,
ancestry, terminal and independent-check requirement above remains in force.

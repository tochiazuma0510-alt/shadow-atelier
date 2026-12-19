# Sol Task 549 — independent audit of the order-2016 literal MEMBER

Role: Sol mathematical auditor. Process every numbered section in order.
This is an audit, not an implementation task. Change only the designated
reply in section 8. Put any independent checker in `%TEMP%`; do not import the
producer or a new shared helper. Do not use GHA, git, es7ops, or parallel local
compute. Ask the parent before starting Python because another audit may still
hold the single-process slot.

## 1. Freeze the candidate under audit

Read in full:

1. `sol/luna_task_542_r07_a0_c2fourier_joint_floor_v1.md`
2. `sol/luna_reply_542_r07_a0_c2fourier_joint_floor_v1.md`
3. `sol/proof_r07_a0_c2fourier_joint_lift_v439.md`
4. `sol/sol_reply_540_audit_r07_a0_c2fourier_next_rung_v1.md`
5. `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md`
6. `sol/sol_reply_544_audit_r07_a0_relative_fibre_echelon_v1.md`
7. `sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md`
8. `sol/luna_reply_545_r07_a0_psl504_payload_canonical_repair_v1.md`

Candidate outputs are frozen at:

```text
search/d972_r07_a0_c2fourier_joint_floor_v1.py
  bytes 26235
  sha256 6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba
search/check_d972_r07_a0_c2fourier_joint_floor_v1.py
  bytes 8539
  sha256 abd8279e14b673ad1e1b197a9a29bb1ecefe5546762a81d314d50ccf89d90dd0
search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json
  bytes 3954347
  sha256 e55b7dfa5a0876054b05259f115266c0b2651431f1f2670efe85e9b34c94222b
sol/luna_reply_542_r07_a0_c2fourier_joint_floor_v1.md
  bytes 2896
  sha256 70d5e6a0a4ddc2fd612c789ff2f986b14fa777b4c03657b1824e0e55a29f8de1
```

If any differ, stop and report the moving input. Pin all additional
load-bearing frozen inputs used by the candidate and the audit.

## 2. Audit the finite marked group and target conventions

Independently recover the marked `Q1=PSL(2,8) x C2^2`, order 2016, from the
degree-36 permutations and the first nine points. Check the four pure-A words,
all six substitutions, inverse character transports, prefix shifts/scalars,
the signed H1/H2 aggregation, relator roster/digest, and exact left/right word
convention. Check that the target is the negative of the two base hexagon
words in the registered physical convention.

## 3. Decide whether the literal witness directly proves MEMBER

The final checker does not independently rebuild the complete 1,509-rank
occurrence closure. Determine explicitly whether that omission prevents the
positive MEMBER conclusion. The intended proof shortcut is:

1. all 3,936 coefficient-bearing conjugates are legal compact-seed relators
   and identities in Q1;
2. their exact signed six-occurrence physical aggregate equals the order-2016
   target;
3. their normalized exponent and PB3-extra coordinates have the required
   values.

If those facts are independently replayed, they are a direct preimage and
establish MEMBER without redoing the discovery closure. In that case, label
the ranks/attempt counts as producer telemetry rather than independently
cross-checked facts. If any extra coordinate is merely asserted rather than
derived, state the exact missing calculation and issue STOP or a precise
conditional verdict; do not bury it in a packaging comment.

## 4. Independently replay the positive payload

Run the frozen official checker once, sequentially, after parent permission.
Then independently reconstruct enough arithmetic to check, without producer
imports:

- relator indices, conjugator words and coefficients of all 3,936 terms;
- every relator and conjugate evaluates to identity in Q1;
- literal term count and digest;
- exact full-Q1 target equality, including PB3 central augmentation and both
  normalized exponent coordinates;
- trivial-character projection agrees with the accepted PSL504 payload and
  all three nontrivial sectors give the new correction;
- direct lift through Q0 produces residual support 511,576, coefficient
  distribution `{1:255518,2:256058}`, digest
  `19e8f27d5c655f8043d82ebc9546b57940b4b842bf6b569da994cb7f8ec89dd9`,
  whose full projection to Q1 is zero.

Do not materialize a new large repository artifact. A bounded `%TEMP%` replay
or a line-by-line mathematical reduction using independently written routines
is sufficient. If recomputing all residual entries is the only expensive
step, the frozen official checker plus an independent sample is not by itself
enough for cross-checked status: report the distinction exactly.

## 5. Audit producer/checker semantics

Check for hard-coded pass fields, circular validation, wrong action order,
wrong occurrence prefix, dropped character scalars, aggregation before
closure, lost ancestry, or incorrect use of Task541. Confirm the official
checker pins its producer and frozen inputs. Audit its actual mutation
validator; a mutation must fail through the same acceptance predicate, not a
manual Boolean disconnected from acceptance.

The task instruction requested independent closure reconstruction. If the
direct literal witness is valid, distinguish clearly:

- MEMBER itself: can be cross-checked by direct replay;
- discovery ranks/exhaustion: remain telemetry unless independently rebuilt;
- completeness/NONMEMBER capability of the checker: not established by a
  positive-only shortcut.

Do not demand the large closure replay merely for ceremony if the direct
preimage settles membership.

## 6. Negative tests and claim boundary

Run only a small semantic mutation suite. At minimum mutate one coefficient
or word, one marked-group/character datum, and one downstream flag, through
the actual validation path. Confirm all false downstream flags remain false.

No order-54,432 positive grade, full-Q0, A0, COMMON, compatible cofinal lift,
fake, or Ihara statement follows from order-2016 MEMBER alone.

## 7. Verdict

Give separate findings for:

1. finite group/transport/target;
2. legal literal preimage and exact target replay;
3. PB3 augmentation and normalized exponents;
4. Q0 residual and zero Q1 projection;
5. mutation behavior and frozen pins;
6. rank/exhaustion telemetry;
7. exact downstream boundary.

The strongest possible status is `cross-checked`, never `verified`.

## 8. Designated reply

Write only:

`sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md`

Record exact commands, runtimes, independently recovered values and hashes.
End with exactly one of:

`ORDER_2016_LITERAL_MEMBER_PASS`

`ORDER_2016_LITERAL_MEMBER_PASS_WITH_TELEMETRY_LIMIT`

`ORDER_2016_LITERAL_MEMBER_STOP`

then `verified=false`.

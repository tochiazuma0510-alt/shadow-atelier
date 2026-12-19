# Sol Task 558 — independent audit of the A0 first-grade engine v2

Role: Sol(max), independent code and mathematical audit only. Process every
numbered section in order. This is deliberately a narrow production-release
audit: do not redesign the proof, request a larger test campaign, implement
repairs, use GHA, git, es7ops, or another agent. Change only the designated
reply in section 8. Temporary bytecode/cache must live outside the repository.

## 1. Read and freeze the complete implementation contract

Read in full:

1. `sol/luna_task_554_r07_a0_first_rung_grade1_character_blocks_v2.md`
2. `sol/luna_reply_554_r07_a0_first_rung_grade1_character_blocks_v2.md`
3. `search/d972_r07_a0_first_rung_grade1_v2.py`
4. `search/check_d972_r07_a0_first_rung_grade1_v2.py`
5. `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md`
6. `sol/proof_r07_a0_affine_truncated_two_rung_engine_v443.md`
7. `sol/proof_r07_filtered_transition_defect_closure_v444.md`
8. `sol/proof_r07_first_rung_character_blocks_coupled_monomials_v446.md`
9. `sol/proof_r07_first_rung_character_projector_word_repair_v447.md`
10. `sol/proof_r07_first_rung_six_grade_index_repair_v449.md`
11. `sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md`
12. `sol/sol_reply_553_audit_r07_a0_character_blocks_coupled_monomials_v1.md`
13. `sol/sol_reply_555_audit_r07_a0_six_grade_schedule_v1.md`

Freeze and recompute these three implementation receipts before auditing:

```text
producer  114922 bytes
          df3aea9f49f5f76cd52f10923a38f75072eb2fc9cd4808578259ee48c4129ee4
checker    55010 bytes
          a11824ff42602698219ccd130e1a03d1fd4dcdc76a3cbece4a9ed816e0ac050d
reply      12957 bytes
          31a61f24d36ef0369b066b6948fadefef01f37e64d075c24244f60cb89523b62
```

If any differs, return STOP rather than silently auditing another snapshot.
Confirm that no real Task554 certificate exists.

## 2. Audit exact affine and Fourier semantics

Independently derive v443 (3.1) for one raw affine row and compare it to the
producer's `evaluate_occurrence_pair`, `act_pair`, and `aggregate_pair`.
Check quotient order, right-parity sign action, PSL left maps, occurrence
character transport, and the lower-to-grade term from an actor or physical
shift. In particular audit the frozen regression example

```text
seed=3, conjugator=[-2], tag=0, component=0,
raw=(psl 1, parity (1,0), kernel (1,0,0), coefficient 1),
Y^-1 actor=(psl 4, parity (0,1), kernel (1,2,1)), shift=identity.
```

The product must land at PSL index 14, parity `(1,1)`, kernel `(2,1,2)`, and
the `(character (0,1), eta_1, PSL 14)` coefficient must be 1. Check that
direct and induced character contributions are added in F3 and that neither
can overwrite a contribution routed from another source character. Check the
same issue independently in the checker. Reject a checker that merely calls
or copies the producer's evaluator.

## 3. Audit the paired lower presentation and four source closures

Trace the real `--prepare` path, not only fixture constants. Confirm that it:

- authenticates and canonicalizes the 3,936-term order-2016 preimage to the
  exact 2,622-term list and directly replays the lower target;
- evaluates and projects all 44 seeds with four legal source-word character
  projectors while keeping the three monomials coupled;
- constructs each deterministic lower closure with all four actors;
- carries the identical row operations into the lift;
- retains every dependent seed defect and all four actor-transition defects
  for every old pivot;
- routes each complete defect, without an illegal monomial split, into all
  four immutable 18,144-coordinate packets;
- persists sufficient compact ancestry and transition data for the next
  grade.

Then trace `--block`: every packet row must be reduced, the queue must be
exhausted under all four associated-grade actors, and a completed/resumed
block must be bound to the exact prepare manifest. An incomplete closure may
only yield UNKNOWN, never NONMEMBER.

## 4. Audit the lower-first physical fibre and both terminals

Trace the real `--merge` path. Confirm that exactly four sealed blocks are
required and that the joint 24,192-coordinate fibre contains:

1. all aggregated lifted-old rows, with every zero-lower connection retained;
2. all aggregated coupled defect-basis rows;
3. the actual canonical residual only after the fibre is complete.

For MEMBER, check compact DAG coefficient recovery, character-projector
literal ancestry, zero lower/PB3/exponent change, direct precision-one
literal replay, and persistence of the degree-two residual and reusable
presentation. For NONMEMBER, check that a complete dual annihilates every
legal row and pairs nontrivially with the residual. Resume from a provisional
merge must execute the same finalizer; no provisional or fixture terminal may
be mistaken for a mathematical terminal.

## 5. Audit checker independence and terminal coverage

The checker must not import the producer or a new shared helper. For MEMBER,
confirm that its independent raw affine/Fox replay alone establishes the
literal equality. For NONMEMBER, confirm that it independently rebuilds the
canonical residual, all four lower closures, all 44 seed reductions, all four
transitions per old pivot, every defect packet, all four new closures, the
lower-first connections, dual annihilation, and nonzero pairing. Look for a
stored-rank-only or digest-only shortcut that could accept an incomplete
roster.

## 6. Audit resume, memory, and avoidable slow paths

This section is load-bearing but bounded. Check that every phase uses atomic
body-before-HEAD writes and authenticates schema, parent digest, dimensions,
blob size and blob digest on resume. Check that the implementation does not
retain duplicate dense rows in event/DAG records, decode all packet rows into
a second in-memory copy, cache a full literal map per pivot, repeatedly sort
all pivots in the reducer, or use full 54,432-element group tables. Confirm
that packed-owner memory is proportional to the stated ranks and widths and
that progress/RSS/resource caps are reached on production paths.

Do not reject merely because the honest rank/runtime is unknown before the
first GHA run, and do not demand a speculative optimization. Report only a
concrete correctness, resume, memory, or asymptotic defect that is visible in
the frozen code. State whether this snapshot is safe to dispatch in the
preregistered `prepare -> four blocks -> merge -> checker` graph.

## 7. Bounded execution policy and verdict

You may run, serially, only:

```powershell
$task558Cache = Join-Path $env:TEMP 'task558_pycache'
$env:PYTHONPYCACHEPREFIX = $task558Cache
python -B -m py_compile search/d972_r07_a0_first_rung_grade1_v2.py search/check_d972_r07_a0_first_rung_grade1_v2.py
python -B -u search/d972_r07_a0_first_rung_grade1_v2.py --fixture
python -B -u search/check_d972_r07_a0_first_rung_grade1_v2.py --fixture
```

Do not run real prepare, blocks, merge, the 56-second calibration, a mutation
campaign, or parallel Python. Give exactly one primary verdict:

- `FIRST_GRADE_ENGINE_V2_PASS`
- `FIRST_GRADE_ENGINE_V2_PASS_AFTER_REPAIR`
- `FIRST_GRADE_ENGINE_V2_STOP`

A repair verdict may state an exact minimal patch, but do not modify the code.

## 8. Designated reply and claim boundary

Create only:

`sol/sol_reply_558_audit_r07_a0_first_rung_grade1_engine_v2.md`

Record all frozen hashes, equation/path findings, bounded commands and output,
specific performance findings, residual risks, and dispatch readiness. End
with the primary verdict and:

`FIRST-GRADE MEMBERSHIP: NOT COMPUTED`

`ORDER-54,432 / FULL-Q0 / A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED`

`verified=false`

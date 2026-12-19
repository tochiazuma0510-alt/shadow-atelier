# Luna task 434 - A0 quotient-weighted compact column generation v1

Implement the smallest executable first round of
`sol/proof_r07_a0_quotient_weighted_actor_column_generation_v409.md`.
This is a new standalone physical column generator.  It must not wait for or
modify the running sequence-65 occurrence continuation/probe, and it must not
resume the full occurrence BFS.  The purpose of v1 is to replace that BFS by
one exact physical dual, v404 boundary separation, and the 44-seed weighted
correction oracle.

## 1. Allowed outputs

Create only:

1. `search/d972_r07_a0_quotient_weighted_colgen_v1.py`
2. `crosscheck/check_d972_r07_a0_quotient_weighted_colgen_v1.py`
3. `search/d972_r07_a0_quotient_weighted_colgen_gha_driver_v1.g`
4. `sol/luna_reply_434_r07_a0_quotient_weighted_colgen_v1.md`

Do not modify v12, task179, their checkers, a workflow, v220, an earlier
proof/task/reply, or any receipt.  Do not run production locally.  No commit,
push, dispatch, download, release operation, or checkpoint migration belongs
to this Luna task.

## 2. Reuse the two accepted engines; do not copy them wholesale

Byte-pin and import the current task431/v12 producer for:

- exact runtime/bootstrap and the compact `pres["relators"]` roster;
- `Quotient`, `PackedEchelon`, target construction, `seed_v12`, `aggregate`,
  `action_row`, and the v404 `action_support_hits` path;
- normalized exponent handling and final exactification conventions.

Byte-pin and import task179 only for the authenticated task176 linked-section
engine and the already tested v142/v143 fibre/global candidate schedules.
Do not use task179's full two-plus-two-plus-eleven boundary correlation; its
production run spent 19,200 seconds there.  Do not use its 6,441 relation
roster.  The only correction seeds are the current at-most-44 compact literal
relators loaded through the v12 bootstrap.

Use imports/composition or a short adapter.  Do not copy either 52 KB or
90 KB owner into the new file.

## 3. Exact quotient-dual adjoint gate

For a quotient physical dual `lambda_q`, compute the raw physical functional

```text
lambda_raw = Q_ph^*(lambda_q)
lambda_raw(v) == lambda_q(Q_ph(v))
```

for all raw coordinates used by the correction formula.  A primal sparse
section (`normal_section`) is not this adjoint and is forbidden as a
substitute.

Implement the adjoint from the explicit v401/v402 triangular normal maps.
It may be streamed into the task179-style occurrence correlation compiler.
Global `tau` contributions must be retained and counted separately; if v1
does not yet have a complete bounded representation for a nonzero `tau`
dual, stop with

```text
UNKNOWN_RESOURCE:quotient_adjoint_tau
```

before making any zero-correlation or NONMEMBER claim.  The same fail-closed
rule applies to any adjoint expansion cap.

Mandatory bounded fixtures:

1. for every quotient key kind (`b,c,u0,u1,tau` on PB3 and
   `b,c,p,q,r,u0,u1,tau` on PB4, plus both normalized exponent keys), compare
   the implemented adjoint pairing with direct `lambda_q(Q_ph(v))` on
   deterministic raw singleton and small sparse rows;
2. include central exponents 0, 1, and 2 and predecessor/successor orbit
   cases;
3. reject a mutation which replaces the adjoint by `normal_section`;
4. reject omitted and wrong-sign `tau` terms.

These are seconds-scale algebraic fixtures.  Do not enumerate E3, E4,
`Q0`, or `Delta` for them.

## 4. One complete dual-guided loop

Start with an empty physical echelon.  Optionally insert the 44 identity-
conjugator compact columns as a cheap deterministic seed batch, but do not
construct occurrence descendants.  Build the exact current target in the
v12 physical quotient.

For each nonzero target remainder:

1. construct an exact quotient dual with target pairing normalized to one;
2. run the unchanged v404 six-action support oracle first; add its first
   directly replayed ACTIVE row and restart;
3. if v404 is empty, form the adjoint raw dual and compile, for each of the
   at-most-44 compact relators, the complete eleven-occurrence merged formula

   ```text
   F_i(delta) = K_i + sum c_(j,t) 1[pi_j(delta)=t];
   ```

4. run the exact v143 schedule with kernel orders
   `(9,9,9,9,9,1,1,1,3,3)` and `|Delta|=357128352`;
5. on a proposed hit, construct the literal conjugate
   `delta_word * relator_i * delta_word^-1`, call the v12 direct
   eleven-occurrence/quotient path, and require both

   ```text
   formula_scalar == pair(lambda_q, direct_quotient_column) != 0
   ```

   before insertion;
6. store source family `DIRECT_CORRECTION` with compact seed index, literal
   `delta_word`, all ten coordinate blobs, direct row digest, and scalar;
7. checkpoint after every strict rank rise.

For `K=0`, complete fibre-union exhaustion is an exact zero for that one
seed.  For `K!=0, W<|Delta|`, use the `W+1` distinct-state theorem.  For
`K!=0, W>=|Delta|`, v1 may use a registered fair global prefix, but any cap
is `UNKNOWN_RESOURCE`, never zero.  Merge equal `(coordinate,target)` terms
modulo three before computing `W`.

The preferred v1 outcome is one of:

- `COMMON_CANDIDATE` with the strict replay payload;
- `UNKNOWN_PROGRESS` after at least one authenticated direct correction rank
  rise and a durable physical checkpoint;
- `UNKNOWN_RESOURCE` with the exact first missing adjoint/fibre datum; or
- `NONMEMBER_CANDIDATE` only when v404 is empty and all 44 formulae have
  completed their exact v143/fallback zero schedules.

Do not label an empty capped scan NONMEMBER.  Do not call a fixture result an
A0 result.

## 5. Positive reconstruction

Extend only the new wrapper's source replay to understand
`DIRECT_CORRECTION`.  For every selected coefficient, rebuild the literal
conjugate; coefficient two means its inverse.  Then apply the same v399,
v403, and v406 gates as v12:

- exact integer exponent pair `(0,0)`;
- identity in every joint state;
- fresh unquotiented all-seven/eleven-occurrence Fox replay;
- quotient correction sum equality;
- selected six-action rows replayed separately; and
- target plus correction plus actions exactly zero.

The independent checker must rebuild selected direct columns from literal
words and raw receipts.  It may trust neither producer formula targets nor
the producer's adjoint expansion.  A positive checker does not need to rerun
the discarded search.  A negative candidate does require complete independent
reconstruction of every one of the 44 zero formulae and is lower priority
than the positive/progress path.

## 6. Resource and visibility contract

Use a single sparse physical owner.  Do not retain occurrence pivots,
occurrence descendants, or a second full echelon.  Print at least every 60
seconds and at every rank rise:

```text
physical_rank
physical_payload_nnz
target_remainder_nnz
dual_support
adjoint_support_pb3 / adjoint_support_pb4 / adjoint_tau_terms
seed_cursor / K / merged_target_count / W / schedule
candidate_count / direct_active_count
rss_bytes / elapsed_seconds / checkpoint_seq
```

The checkpoint contains the physical pivot rows, source records, target
reduction state, current dual digest, exact seed/fibre/global cursors, and
all formula/roster pins.  It must be resumable without loading an occurrence
checkpoint or reconstructing a full boundary closure.  Cap owner RSS below
4.8 GB and write the durable checkpoint before returning a resource terminal.

## 7. Bounded local gates and reply

Run only seconds-scale local checks:

- AST/compile without repository bytecode;
- the adjoint fixtures and mutation rejects in Section 3;
- a toy all-eleven merge with a repeated coordinate and mod-three
  cancellation;
- `K=0`, `K!=0/W<Delta`, and fail-closed `W>=Delta` selector fixtures;
- one toy rank rise and checkpoint/resume;
- checker self-test and semantic mutations; and
- `git diff --check` on the four allowed outputs.

Report exact bytes/SHA-256, pins reused, elapsed fixture time, whether the
actual `tau` branch is implemented or fail-closed, and the precise production
command/preamble.  List every untouched running A0 file explicitly.  Do not
describe v1 as COMMON, cross-checked production, fake, or an Ihara witness.


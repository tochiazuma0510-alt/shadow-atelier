# Luna task 237 - task232 actual successor-kernel repair v1

Date: 2026-08-28

Role: bounded mechanical implementation. Parent Sol owns mathematics,
acceptance, git, and GHA. Read Sections 1--10 completely. Do not run Python,
Node, GAP, git, GHA, or network.

## 1. Verdict and authorized scope

The task232 return is **REJECTED BEFORE EXECUTION**. It implements a toy but
not the commissioned production map. Repair only the original five task232
files:

```text
search/d972_r07_word_independent_successor_kernel_v1.py
crosscheck/check_d972_r07_word_independent_successor_kernel_v1.py
search/d972_r07_word_independent_successor_kernel_gha_driver_v1.g
search/certs/d972_r07_word_independent_successor_kernel_selftest_v1_20260828.json
sol/luna_reply_232_r07_word_independent_successor_kernel_v1.md
```

Do not edit task198, task226/task227, proofs, predecessors, workflows, or this
commission. The task232 Sections 3--10 contract remains mandatory.

## 2. Exact defects in the returned source

1. Production lines 569--573 unconditionally return
   `TASK198_RELATOR_DAG_NOT_STAGED`. No relator defect, boundary membership,
   closure, or K row is computed.
2. Authentication looks for `receipt.result.Delta0.presentation`. The actual
   accepted task198 schema stores `Delta0`, `bridge`, and `evaluator` at the
   top level. Thus even the presentation input can never pass.
3. `exact_contexts` and `build_typed_successors` are metadata/toy routines,
   not successor evaluations. Their `pp` concatenates left then right, while
   the frozen paper product is reverse displayed order. Their PB4 source
   words use generator numbers 1--3 where the exact pure generators are
   A12=1,A13=2,A14=3,A23=4,A24=5,A34=6.
4. The production path never imports or reconstructs the pinned task179
   affine/relative-Frattini arithmetic. There is no E3/E4 successor value,
   translated PB boundary oracle, or roof action.
5. Echelon insertion has incorrect ancestry: after reducing a source by
   existing rows it adds the old coefficients instead of subtracting and
   scaling them. The stored ancestry does not replay the normalized row.
6. `complete_membership` labels one mixed coefficient map as
   `boundary_coefficients`; it does not separate complete-boundary and K-row
   coefficients or replay either family.
7. The toy boundary keys are disjoint from the toy defect keys, so the claimed
   nontrivial boundary equality is not exercised.
8. Mutations toggle an independent table of Booleans. They do not mutate the
   certificate or invoke any semantic validator.
9. The checker independently rebuilds only the toy rank. In production it
   trusts `presentation_rows`, `word_bearing`, and queue labels; it does not
   rebuild a single actual defect, boundary, action, span, ancestry, or dual.
10. No actual checkpoint can exist because there is no actual work phase.

## 3. Exact task198 input ABI

Authenticate the canonical accepted task198 receipt and sidecars exactly as
the driver stages them. The receipt itself has top-level fields:

```text
schema == d972-r07-seven-context-roof-presentation/v1
status == COMPLETE
terminal == ROOF_BRIDGE_ISOMORPHISM
Delta0.presentation.rows             exactly 6,441 literal rows
Delta0.presentation.normal_closure_exact == true
Delta0.marked_generators == {x:[1],y:[2]}
bridge, evaluator, input, resource, self_digest_sha256.
```

Do not look under a nonexistent `result`. Check the complete row digest,
chunks, row order, normal-closure/order fields, `Delta0.order`, bridge ledger,
ten-coordinate evaluator ABI, source pins, receipt seal, and external
receipt/member/verdict/run/head/artifact/checker bindings. Return the actual
receipt/presentation/evaluator objects from authentication, not only counts.

## 4. Pinned affine successor arithmetic

Pin and load the exact task179 producer
`search/d972_r07_positive_common_word_colgen_v1.py` and the independently
checked arithmetic sources used by final task193. Use its real APIs and
conventions (`build_runtime`, Q3/Q4 groups, typed row keys,
`boundary_source`, `translated_boundary`, `boundary_oracle`, exact sparse
echelon), or reproduce them literally inside task232. A metadata dictionary is
not a successor.

Use right-to-left `PP(A,B)=B+A`. The ten source pairs are literally:

```text
E3: ([1],[3]), ([1],z), ([3],z), (u,[1]), (u,[3])
    z=PP([1],[3])^-1, u=PP([3],[1])^-1

E4: ([4],[6]),
    (PP([1],[2]),PP([5],[6])),
    ([1],[4]),
    (PP([2],[4]),[6]),
    ([1],PP([4],[5])).
```

These are the exact contexts 21,22,23,24,25,1,27,21,26,28. Tag all ten
copies before direct sum. For each pair, substitution maps a signed F2 word
to a signed PB3/PB4 word. Construct its actual affine successor value and its
roof reduction. Directly test multiplication, inverse, crossed order,
substitution, kernel exponent three, and E3-C21/E4-C21 separation.

## 5. Complete lazy boundary-plus-K oracle

For each of the 6,441 top-level task198 presentation rows:

1. substitute its literal F2 word into all ten pairs;
2. evaluate the actual affine successor in every tagged coordinate;
3. require all ten roof reductions to be identity;
4. retain the raw tagged translation chain as `b_j` and its literal word.

Use the complete translated PB3/PB4 boundary family in every tagged
coordinate. It may be generated lazily by the exact support-times-occurrence
dual correlation of task179/task193; a sampled roster is forbidden.

One membership query against `B_complete+Span(K_rows)` repeats:

```text
reduce candidate against retained B and K rows;
if zero: return separated B coefficients and K coefficients, with replay;
else build a dual annihilating every retained row;
query the complete boundary oracle;
if an active boundary exists: insert its full row and continue;
if no active boundary exists: serialize the full zero-correlation proof and
                              normalized nonzero target pairing.
```

Because an active boundary pairs nontrivially with the current dual, it is
independent of the current total span. Retain exact insertion ancestry. Never
silently insert a boundary row after declaring a K row independent.

## 6. Actual invariant closure and word ancestry

Process all 6,441 defects in order with the complete oracle. A nonmember
defect is a new quotient-K direction; normalize it while preserving:

```text
literal relator/conjugator linear ancestry;
raw vector;
boundary reduction coefficients;
prior K-row coefficients;
normalized representative.
```

Every ancestry row operation uses the union of all keys, correct subtraction,
and pivot scaling. Direct replay means the literal conjugated-relator
combination evaluates to the stored representative modulo the serialized
complete-boundary coefficients.

Enqueue each new K row. Act through exact conjugation by source
`x,x^-1,y,y^-1` in every one of the ten affine coordinates, query the same
complete oracle, and enqueue only a new quotient direction. Stop only when the
queue is empty.

The terminal certificate must replay all 6,441 initial containments and all
four translates of every retained K row. It also compares the final K span
with an independently built reverse-order span in both directions modulo
complete boundaries.

## 7. Word-bearing K output

For rank t, emit every item required by task232 Section 7: literal source
ancestry, ten successor values and roof identities, boundary/K membership
receipts, order-three, pairwise commutation, source-generator action matrices
and inverse products, `|K|=3^t`, and nilpotence bound `2t+1`. The source word
for each relator conjugate is explicit; a path label or row digest is not a
word.

Export an evaluator which reduces a supplied roof-trivial source word (in
particular `[x,y]^3`) to K-basis coordinates with a complete boundary
receipt. This is needed by A5; it does not consume task192.

## 8. Independent checker and real mutations

The checker must independently load/authenticate task198, rebuild the actual
ten substitutions and affine successors, all 6,441 defects, its own complete
lazy boundary oracle, and reverse-pivot/reverse-relator closure. Compare spans
both ways modulo boundaries. Decode and replay every producer membership,
negative correlation, ancestry word, action matrix, order-three/commutation,
rank/order/nilpotence, initial relator, and generator-translate certificate.

For each task232 mutation, alter the named load-bearing object and call its
owner validator. Record changed field, expected gate, observed reason, and
rejection. Remove the Boolean-table mutation routine. At minimum the omitted
relator and omitted translate mutations must force a completeness replay;
boundary and dual mutations must force full correlation replay; ancestry-word
mutation must force literal successor evaluation.

## 9. SELFTEST, resources, and production terminals

Use one small but genuinely typed ten-coordinate affine extension with
overlapping boundary/defect support, redundant complete presentation,
noncentral action, rank at least two, dependent relator and translate, and
two different bases with equal quotient spans. Run the same production
functions on this fixture; do not maintain an unrelated toy-only algorithm.

Meter live task198 bytes, 6,441 evaluations, affine group operations,
boundary correlation pairs/columns/support, membership rounds, accepted rank,
queue actions, ancestry nodes/words, dual work, checker work, wall time, RSS,
checkpoint bytes, and serialized bytes. A cap stop is a fresh sealed
UNKNOWN_RESOURCE with resumable rank-zero deterministic replay state. Bad
input is sealed UNKNOWN_INPUT. Neither is A4 progress.

Only an exhausted actual closure with independent checker acceptance has the
positive terminal. Remove the unconditional `TASK198_RELATOR_DAG_NOT_STAGED`
return. The serial driver must compare exact anchored terminals and reject
stale outputs.

## 10. Reply and v220 boundary

Replace the reply with exact file identities and an honest `UNEXECUTED`
report. State:

```text
A4 presentation input:       0/1 until task198 production is accepted/staged
A4 invariant closure:        0/1 until actual queue exhaustion is accepted
A4 word-bearing K:           0/1 until independent span/ancestry acceptance
A0/A2/A3:                    no dependency and untouched
A5 and later:                untouched
```

No d1, e1, pointed multiplier, exact endpoint, compatible lift, fake, or
Ihara witness is constructed by this task.

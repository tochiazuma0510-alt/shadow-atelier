# Sol(max) Task681 — Task680 F668-4 expression/DAG audit

## Verdict

The production expression/DAG validator is sound for the F668-4 data, and the
reported real-body counters and coefficient-pair totals are correct.  However,
one explicitly required live mutation is absent: both purported
forward/cyclic fixtures are self-cycles, so no strictly forward DAG edge is
injected.  This is the only blocker in this bounded audit.

`verified=false`.  The v220 numerator remains unchanged: first rung `1/6`, A0
actual `0/1`.  No code, workflow, GHA, git state, or heavy replay was changed
or run.

Audited frozen candidate:

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | `24077` | `276` | `a3b042aac782a36afabebb9ac8ed10361d7edc023e124f58a5e59f774dd1b00b` |
| `sol/luna_task_680_r07_grade2_prepare_expression_dag_slice.md` | `1688` | `32` | `af3700d74c01a45b8d245dd5b91a3e4db009fd2d05edc3d2211b128699889561` |
| `sol/luna_reply_680_r07_grade2_prepare_expression_dag_slice.md` | `1194` | `24` | `7ea84dfe47a823351bc5319bba6098903d4b3a2535ecb2c5ef68cae20e456358` |

## Passing F668-4 gates

1. `validate_expression` at candidate lines 166--172 requires a list of exact
   two-element lists.  Both fields must be plain non-boolean integers; the row
   satisfies `0 <= row < rank` (or `< pivot` for a DAG reduction), and the
   coefficient is exactly `1` or `2`.  There is no coercion on the accepting
   path of this validator.
2. `validate_old_records` at lines 173--196 is called by real
   `ingest_prepare` at line 253.  Per old block it requires the fixed rank,
   exactly 44 seed lists, exactly `rank` actor rows with four expression lists
   each, and exactly `rank` DAG nodes.  Thus the per-block outer cardinalities
   are independently closed for ranks `505,503,503,503`, rather than only by a
   global total.
3. Each DAG node is a dict whose plain-integer pivot equals its list position,
   whose plain-integer lead lies in `[0,6056)`, whose lead is distinct inside
   that character block, and whose plain-integer scale is in `{1,2}`.  Passing
   `earlier_than=pivot` to the common expression validator enforces every DAG
   reduction row `< pivot`.
4. The seed, actor, and DAG loops at lines 184--195 all invoke that same exact
   pair validator.  Hence the checks are not confined to one stream type.
5. The result is compared at lines 268--269 against the exact outer totals:

   ```text
   actor rows          = 505+503+503+503 = 2,014
   actor expressions   = 4*2,014         = 8,056
   seed expressions    = 4*44            = 176
   DAG nodes            = 2,014
   ```

   The labels distinguish outer actor rows from individual actor-expression
   lists.

I independently counted the exact coefficient lists in the pinned
15,398,340-byte prepare body, without reading or replaying any large blob:

| character block | seed pairs | actor pairs | DAG-reduction pairs | distinct leads / rank |
|---:|---:|---:|---:|---:|
| 0 | `152` | `376172` | `74662` | `505 / 505` |
| 1 | `125` | `393649` | `74606` | `503 / 503` |
| 2 | `130` | `375283` | `74972` | `503 / 503` |
| 3 | `140` | `393641` | `75174` | `503 / 503` |
| **total** | **`547`** | **`1538745`** | **`299414`** | **`2014 / 2014`** |

These totals exactly match Task680's reply and the candidate's returned
`expression_counters`.

## F681-1 — missing strictly-forward mutation

`expression_fixture` does call the production validator: its good case calls
`validate_old_records` at line 201, and every mutation calls it at line 215.
The bounded selftest reports 20 rejections.  Nineteen required cases plus a
duplicated cyclic case are present: malformed pair; boolean, negative and
out-of-range row; boolean/zero/three coefficient; missing and extra DAG node;
wrong and boolean pivot; boolean, negative, upper-out-of-range and duplicate
lead; boolean/zero/three scale; and two non-prior reductions.

The last two mutations are not the required distinct forward/cyclic pair:

```text
line 211: node 0 reductions = [[0,1]]   # row == pivot: self-cycle
line 212: node 1 reductions = [[1,1]]   # row == pivot: self-cycle
```

Neither uses `row > pivot`.  Therefore Task680's claim that the live suite
covers both forward and cyclic reductions is false even though the common
validator's `< pivot` predicate is statically correct.

Minimal repair: change only the line-211 mutation to

```text
q[0]['record']['dag_nodes'][0]['reductions'] = [[1,1]]
```

For rank 2 this is a strictly future edge from pivot 0 to row 1.  Retain line
212 as the self-cycle at pivot 1, keep the count at 20, and rerun the bounded
selftest.  No production-validator redesign is required.

## Regression and scope boundary

The bounded serial `py_compile` and `--selftest` passed.  The selftest reports
`input_binding_mutations=6`, `blob_mutations=11`,
`roster_mutations=11`, and `expression_dag_mutations=20`; inspection confirms
that the Task673 input-binding, Task676 typed-blob, and Task678 roster
validators remain on the production ingest path.  Those three prior slices
therefore have no regression within this audit.

F668-5 through F668-7, the actual row/lead comparison, the independent checker,
and semantic/heavy replay are expressly out of scope and receive no verdict
here.  No unrelated hardening is requested.

FAIL_EXPRESSION_DAG_SLICE

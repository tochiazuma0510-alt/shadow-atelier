# Sol(max) Task687: Task686 F668-4 fixture re-audit

## Verdict

`verified=false`

Task681's sole blocker is repaired, with no production or regression delta.
The narrow F668-4 expression/DAG slice now passes.  No code, heavy replay,
workflow, GHA, git operation, or v220 change was performed; the first-rung
numerator remains `1/6` and A0 actual remains `0/1`.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | `24077` | `276` | `be24a02534b1d1e2450e3d0a59df97169cb692d341fc26543f14c250f223ba23` |
| `sol/luna_task_686_r07_grade2_prepare_forward_fixture_repair.md` | `789` | `15` | `86724daa26a82d245f9a3bfd72d745cfab21e52317de4e35396f0d3d339c273c` |
| `sol/luna_reply_686_r07_grade2_prepare_forward_fixture_repair.md` | `816` | `18` | `3d5c664049ff84df870cffae58b17ae02f29841522cb155677f73e81e1f7eeb8` |
| Task681 audit reply | `5367` | `113` | `784aeceac86d3d6aac9e8db823253f7b203207f7275301821464e7046f4402a6` |

All four inputs have a final LF.

## Exact one-line repair

The two terminal fixture mutations are now:

```python
# pivot 0
q[0]['record']['dag_nodes'][0]['reductions'] = [[1,1]]
# pivot 1
q[0]['record']['dag_nodes'][1]['reductions'] = [[1,1]]
```

For the first mutation, `row=1 > pivot=0`, so it is strictly future.  For the
second, `row=1 == pivot=1`, so it is self/cyclic.  These are distinct charged
cases, not two encodings of the same self-cycle.

Both mutated objects enter the common mutation loop's
`validate_old_records` call.  Its production DAG loop passes the node's pivot
as `earlier_than` to `validate_expression`, whose exact predicate rejects
`row >= pivot`.  Real `ingest_prepare` calls the same `validate_old_records`;
there is no fixture-only substitute.

The repair is provably the sole candidate delta.  The current future-edge
line occurs exactly once and the former self-cycle-at-node-zero line occurs
zero times.  Replacing that one current line by the exact former line in
memory, without writing a file, gives:

```text
bytes = 24077
LF lines = 276
SHA-256 = a3b042aac782a36afabebb9ac8ed10361d7edc023e124f58a5e59f774dd1b00b
```

This exactly equals the frozen candidate audited by Task681.  The physical
file retains the new SHA-256 shown in the input table.

## Regression and bounded checks

Because the sole byte-level delta is inside that one fixture mutation, all
Task680 production semantics and reporting logic are unchanged.  In
particular, the exact outer counters remain:

```text
actor rows = 2,014
actor expression lists = 8,056
seed expression lists = 176
DAG nodes = 2,014
```

The previously audited actual-body coefficient-pair totals likewise remain
seed `547`, actor `1,538,745`, and DAG reductions `299,414`.

The same sole-delta proof preserves Task673 input binding, Task676 typed-blob
authentication, and Task678 roster binding on the production ingest path.
The bounded checks agree:

- external-cache serial `py_compile`: PASS;
- full bounded `--selftest`: exit 0 and `status=PASS`;
- mutation counters: input `6`, blob `11`, roster `11`, expression/DAG `20`;
- nondeterministic blob-race fixture remains explicitly
  `SKIPPED_NONDETERMINISTIC`.

The Task686-reported real replay was not repeated because heavy replay is
outside this re-audit.  F668-5 through F668-7, actual row/lead comparison,
checker, proof, and terminal promotion receive no verdict here.  No unrelated
hardening is requested.

PASS_EXPRESSION_DAG_SLICE

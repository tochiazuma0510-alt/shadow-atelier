# Luna task 157bg — Burau tuple v4 marker repair and q5 dispatch handoff

## Scope

You are Luna.  Finish task 157bc first, then repair only the operational
marker bug that made GHA run `32051744038` fail after both q3/q4 producers
completed.  Do not run local heavy computation, GAP, git, push, or GHA.
Read `AGENTS.md` and `docs/対話帳.md` first.

The only persistent files you may modify/create are:

* `.github/workflows/d972-burau-tuple-v4.yml`
* `sol/luna_reply_157bg_burau_tuple_v4_workflow_repair.md`

Do not modify the producer or checker.

## Frozen evidence and defect

Run `32051744038`, commit
`983bd8b960c5d71ef686ee0d8a590728913f61d7`, completed both calibration
producers:

* q3/a=-1: 972 rows, each fibre 8 with 1 identity and 7 nonidentity
  defects; final status `UNKNOWN_BURAU_SPECIALIZATION_ALLPASS`;
* q4/a=2: the same authenticated scalars and final status.

Both jobs then failed at the exact-marker grep, so the q5 matrix was skipped.
In the workflow, the expected string at line 64 is enclosed by single quotes
around a fragment containing `$BURAU_TAG`; the shell therefore compares
against a literal variable name.  The two alternative q5 checks near line
190 have the analogous `$BURAU_A` risk.

## Required repair

1. Make the calibration marker comparison expand the tag while retaining an
   exact one-line count.  Prefer constructing one expected string in a shell
   variable and using `grep -Fxc -- "$expected"`.
2. Apply the same fail-closed pattern to the two allowed q5 terminal markers.
   Require exactly one total allowed terminal line, not merely the success of
   one side of an `||` expression susceptible to pipeline/precedence drift.
3. Do not weaken receipt/checker/status gates or permit `UNKNOWN_RESOURCE` as
   success.
4. Add a bounded bash/static regression which proves variables expand and a
   literal `$BURAU_TAG`/`$BURAU_A` line is rejected.  It may run in the
   workflow before the expensive producer; no new external dependency.
5. Preserve immutable action pins if the current file already has them; if
   it uses mutable tags, report that fact rather than making an unrelated
   broad rewrite.
6. Parse YAML, run `git diff --check` on the two authorized files, and report
   the exact SHA-256 values.  The parent will audit, commit, push, and
   dispatch.

End with exactly one token:

`BURAU_TUPLE_V4_MARKER_REPAIR_READY_FOR_GHA`

or

`BLOCKED_BURAU_TUPLE_V4_MARKER_REPAIR: <reason>`

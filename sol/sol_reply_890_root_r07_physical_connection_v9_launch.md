# Root launch receipt -- R07 actual P1 physical connection v9

Date: 2026-09-04 JST

After Task889 returned `PASS / SAFE_TO_PUSH_TRIGGER_GHA=yes`, the audited v9
workflow was committed alone and pushed:

```text
workflow commit: 0ce2b99e5e154720f21f78b4db5cea4e3d8aea49
workflow:       .github/workflows/d972-r07-canonical-p1-physical-connection-v9.yml
branch:         sol/r07-explicit-lift-20260825
registration:   33872940262 (skipped, as intended)
```

The exact branch marker was then pushed at
`d735db258d5090aa92d75fd02bb1eccb71060fe0`, creating:

```text
run/attempt: 33873651024/1
job:         101025325091
event:       push
head:        d735db258d5090aa92d75fd02bb1eccb71060fe0
url:         https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/33873651024
P1 parent:   run 33851744070/1, artifact 9931437113
```

## Terminal

Run `33873651024/1` completed `failure` at `2026-09-04T12:38:08Z`.
This was a zero-compute launch-contract failure, not a timeout, memory stop,
or mathematical negative.  Steps 1--16 all passed, including authentication
of every run/artifact authority, download of all eight inputs, immutable
source checks, launch construction, compilation, and bounded producer/checker
selftests.  The ordinary producer then stopped immediately with

```text
{"status":"REJECTED","error":"launch_task554:identity","verified":false}
```

The cause is exact and local.  The v9 workflow correctly records the fixed
Task554 source run `33677346616/1` as `completed/failure`, whereas both v5
executables still expected `run_conclusion=success` for those five pinned
partial artifacts.  The semantic checker, Task712 and canonical P1 parents
are separately pinned to `completed/success` and are unaffected.  No
connection-stage file existed before rejection, so the nominal upload step
reported `No files were found` and produced no prefix artifact.

Task891 is restricted to changing this one conclusion type in versioned
producer/checker/workflow files, adding the corresponding mutation, and
refreezing hashes.  No arithmetic, memory, traversal or runtime redesign is
authorized.

This receipt declares no physical connection result, grade-two decision,
A0, COMMON, compatible cofinal lift, fake certificate, Ihara witness,
`cross_checked`, or `verified` result.

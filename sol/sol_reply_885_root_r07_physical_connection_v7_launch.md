# Root launch receipt — R07 actual P1 physical connection v7

Date: 2026-09-04 JST

The audited branch-native workflow was committed by itself and pushed at

```text
workflow commit: 6ed7f1c4c1bab6077b9be239b08b5fd4159fd409
branch:          sol/r07-explicit-lift-20260825
```

The non-marker registration push created run `33871056617` and its sole job
was skipped, as required.  After Task882 returned
`SAFE_TO_PUSH_TRIGGER_GHA=yes`, exactly one authorized marker commit was made:

```text
fire commit: 168693c6c8b2539739a8f9a33ee421d07924ca59
marker:      [fire-r07-canonical-p1-physical-connection-v7]
```

It created the actual GHA run:

```text
run/attempt: 33871455465/1
job:         101018169315
event:       push
head:        168693c6c8b2539739a8f9a33ee421d07924ca59
url:         https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/33871455465
P1 parent:   run 33851744070/1, artifact 9931437113
```

At first observation the run was `in_progress`: checkout and setup-python had
passed and the pinned numerical runtime was installing.  The conservative
audited producer-plus-checker projection is 312.83 minutes inside the
360-minute job cap.  Checkpoint publication is retained, so a resource stop
does not license a negative conclusion.

This is a launch receipt only.  No physical connection result, grade2, A0,
COMMON, cofinal lift, fake, Ihara, `cross_checked`, or `verified` result is
declared.

## Post-launch terminal

Run `33871455465/1` completed `failure` at the authority-query step before
any artifact download or producer execution.  All queried artifact constants
were independently re-read and matched.  The sole mismatch is that the fixed
Task554 source run `33677346616/1` is `completed/failure`, while the inherited
v3--v7 helper required every parent run to be `completed/success`.  Its five
fixed artifacts are unexpired and match their exact id/name/size/digest/
expiry/run/head pins; canonical P1 v9 already authenticated and consumed
those same artifacts without asserting a successful enclosing run.

Thus this run consumed no connection computation and is neither a resource
failure nor negative evidence.  Task886 is restricted to giving the four
fixed parents their actual conclusion types (Task554 `failure`, the other
three `success`) while retaining exact identity/status/artifact checks.

# Root Task796: canonical P1 v5 measured-cap launch

Date: 2026-09-04

## Release identity

The exact v5 workflow is a mechanical successor of v4.  Its only semantic
resource changes are the producer cap `2220 -> 3540` seconds, GNU timeout
`38m -> 60m`, and job timeout `45 -> 75` minutes.  Workflow/name/fire-token
and artifact-name changes account for the other five changed lines.  After
normalizing those eight commissioned lines, v4 and v5 are byte-equal.

```text
workflow: .github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v5.yml
workflow bytes: 27574
workflow LF: 497
workflow SHA-256: 5ef35e08febb9cbf29c6611c1570fefec8c6181c32c6d67b4bffb4b23e017aff
release commit: 011780dea7ced10f36b65f428616c453fe87cf8a
branch: sol/r07-explicit-lift-20260825
```

No producer/checker/schema/arithmetic/input/action/pin or artifact-content
change was made.

## GHA launch receipt

The fire-token commit was pushed by the root broker and started:

```text
workflow: d972-r07-canonical-p1-dag-degree2-lift-v5
event: push
run/attempt: 33833873366/1
job: 100902284260
head: 011780dea7ced10f36b65f428616c453fe87cf8a
url: https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/33833873366
initial observed status: in_progress
```

At the first observation, setup, exact-SHA checkout, Python setup and pinned
NumPy installation had passed; immutable-source authentication was running.
No recurrence or terminal result is claimed by this launch receipt.

```text
CANONICAL_P1_ACTUAL_TERMINAL=OPEN_RUNNING
A0=0/1_ACTUAL
COMMON=false
COMPATIBLE_LIFT=false
FAKE=false
IHARA=false
verified=false
```


# Sol Task 838 — narrow hostile re-audit of P1 cross-runner resume v8

## Ruling

**FAIL; SAFE_TO_DISPATCH_GHA=no.**  Former blockers 1--3 are repaired, and
almost all of blocker 4 is now covered.  One exact part of blocker 4 remains:
the permanent fixture still does not exercise the production nonpromotion
boundary.  It manually proves orphan rollback, but its `ResourceStop` check
only asserts the absence of a path that no fixture code can create.  This is
the same vacuity identified in Task831, so the P1 producer release run is not
yet authorized.

I read the complete Task835 repair report, the complete Task831 audit, the
complete producer-v9 and workflow-v8, and the exact no-index diffs against
producer-v8 and workflow-v7.  I did not broaden the audit beyond the four
commissioned blockers.

## 1. Workflow checkpoint staging — repaired

Workflow-v8 lines 524--551 now form a valid shell unit.  In the parsed `run:`
scalar, the staging Python body and the `PY` delimiter both begin at column
zero, and line 551 closes the conditional with `fi`.  Static path inspection
gives the intended outcomes:

- with no staging directory or no sidecar, the `[[ -f ... ]]` condition is
  false and the step exits successfully;
- with a retained unchecked prefix and no candidate manifest, the script
  authenticates both stream sizes and SHA-256 values before copying the exact
  three-file checkpoint roster;
- after successful promotion, the candidate manifest prevents checkpoint
  staging; and
- both the staging step and unchecked-checkpoint upload use `always()`, while
  candidate validation/upload remain separate and success-gated.

PyYAML `BaseLoader` found one job, 22 steps, and 10 `run:` scalars.  Every
extracted scalar passed Git Bash `bash -n`; all six embedded Python heredocs
also AST-parsed with zero body/delimiter indentation.  Thus the prior broken
heredoc/unclosed-`if` blocker is gone, and checkpoint upload is not gated on a
candidate upload.

## 2. Canonical cross-runner pins — repaired

Producer-v9 lines 1805--1869 remove exactly the runner-local wrapper record:
`raw_file_pins` filters only `kind == "launch-manifest"`, projects every other
registry record to `{kind,file,bytes,sha256}`, and sorts by precisely that
path-independent tuple.  The canonical `launch_input_identity` retains the
normalized raw artifacts and file pins, the P1 input-manifest digest, all six
receipt hashes, checker result/workflow/artifact identities, source ancestry,
and all executable/import/semantic hashes.  The producer SHA-256 is also a
separate top-level checkpoint pin.  Comparison of `LAUNCH_KEYS` with this
projection found no omitted semantic launch field; only raw root paths and
filesystem identities are discarded.

An auditor-side bounded two-root test changed absolute roots, filesystem
identities, and wrapper bytes while holding immutable bytes fixed; the two
pin objects were equal.  Equal-size immutable-input mutation, producer
mutation, executable-hash mutation, import-hash mutation, semantic-file-hash
mutation, and P1-input mutation each made the pin object unequal.  This is in
addition to the committed changed-wrapper/changed-input fixture.  Honest
cross-runner resume is therefore path-independent while immutable changes
remain fail-closed.

## 3. Literal producer authentication — repaired

Workflow-v8 lines 40--45 contain literal producer-v9 authority values:

| authority | literal | independently measured |
|---|---:|---:|
| SHA-256 | `c05149e41e62b4aa78b483c61fb03570228ba7697d95d3cd10848758b8735ed9` | same |
| bytes | 149350 | 149350 |
| LF | 3164 | 3164 |

Lines 162--168 measure the checkout and compare all three measurements to
those literals before calling `auth_file` with the literals.  There is no
`GITHUB_ENV` write and no other assignment to these authority variables.
Consequently measured values cannot authorize themselves, unlike
workflow-v7.

## 4. Permanent bounded fixtures — one exact defect remains

The following requested coverage is genuinely present and passed:

- the resume loop uses cursors `0,1,2,3,4,6,8,10,12` (all nine endpoints of
  the eight tiny intervals) and mid-new cursor `7`;
- the cursor-4 branch writes two post-checkpoint orphan rows, calls
  `_rollback_prefix`, closes, re-authenticates the durable prefix, continues,
  and obtains byte-identical cache/instruction streams;
- every resumed final checkpoint is compared as a complete semantic object
  with the uninterrupted final checkpoint;
- all 12 prior mutation classes remain: cache truncation/extension/byte
  mutation, instruction truncation/receipt/predecessor/ancestry mutation,
  checkpoint cursor/cache-digest/pin/claim mutation, and extra roster entry;
  and
- the cross-runner fixture accepts a changed launch-wrapper hash and rejects
  changed immutable bytes.

The selftest exited 0 and ended with
`selftest=PASS`, `resume_fixture_accept=12`,
`resume_fixture_rejections=12`, `cross_runner_fixture_accept=3`, and
`cross_runner_fixture_rejections=1`.

The requested **nonpromotion fixture is still vacuous**, however.
Producer-v9 lines 2401--2412 first call `_tiny_stage`, which publishes and
closes an exact prefix.  Only after that call returns does the fixture
artificially raise and immediately catch `ResourceStop`; it then checks that
`resource-partial/candidate` does not exist.  Neither `_tiny_stage`,
`fixture_authenticated_resume`, nor `fixture_cross_runner_pins` calls
`build`, enters its `except (ResourceStop, KeyboardInterrupt)` path, supplies
an actual requested output path, or reaches the output-promotion
`os.replace(staging, out)`.  The analogous checks at lines 2380 and 2477 also
name paths which their fixture branch never creates.  A call-graph audit
confirmed `fixture_authenticated_resume -> build` is absent and no fixture
helper contains the production promotion call.

The orphan branch does now exercise `_rollback_prefix`, so rollback itself is
covered.  But a regression that promoted `args.out` from the production
resource-stop path would not make this permanent selftest fail.  The smallest
repair is to make one bounded permanent case enter the same exception-to-
promotion boundary used by `build` after post-checkpoint orphan writes (or a
factored helper actually called by `build`), then assert both authenticated
rollback and absence of that real requested output path.  No unrelated
hardening is requested.

## 5. Frozen build and terminal claim boundary

The producer v8->v9 no-index diff changes only `_checkpoint_pins`,
`_tiny_stage`, `fixture_authenticated_resume`, and `selftest`, and adds
`fixture_cross_runner_pins`.  There are no removed top-level definitions.
The complete `build` source text and normalized AST are identical, with
source-segment SHA-256
`d9f38976469367eb21c6645a99510cc4f6c5a2172473f4e2733d3071e1b21fa0`
in both files.  `FALSE_CLAIMS`, the final `manifest` assignment, and the
entire build tail from that assignment through atomic promotion are also
AST-identical.  Therefore neither the mathematical row body nor the terminal
claim boundary changed in this repair.

## 6. Bounded checks and limits

| check | result |
|---|---|
| external-output `py_compile` of producer-v9 | PASS |
| producer-v9 `--selftest` | PASS, exit 0 |
| YAML `BaseLoader` | PASS; one job, 22 steps |
| extracted workflow shell under Git Bash `bash -n` | PASS, 10/10 |
| extracted inline Python AST parsing | PASS, 6/6 |
| independent two-root pin mutation selftest | PASS |
| producer v8/v9 `build` text and AST comparison | identical |
| terminal manifest/claim/promotion AST comparison | identical |

No 8,059-row run, GHA dispatch, commit, push, or source edit was performed.
This audit does not cross-check an actual P1 cache and makes no grade-two,
A0, COMMON, cofinal-lift, fake, Ihara, or `verified` claim.  All such flags
remain false.

FAIL
SMALLEST_EXACT_REMAINING_BLOCKER=producer-v9_lines_2401-2412_nonpromotion_fixture_never_enters_build_resource_exception_or_real_output_promotion_boundary

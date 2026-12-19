# Luna reply: generic gap-run adapter for D972 calibration v4

## Implemented

Added `search/d972_calibration_gap_run_v1.g`. It is safe for the existing
`.github/workflows/gap-run.yml` `Read()` context and contains no `QUIT`.

The fixed driver:

1. invokes `python3 -B search/d972_calibration_diagnostic_v4.py --mode fresh`;
2. writes the helper receipt, generated calibration script, frozen-v2 worker
   output, helper log, and status under `ci/out/`;
3. invokes the independent
   `search/check_d972_calibration_diagnostic_v4.py` with the same fixed paths;
4. writes a driver receipt under `ci/out/`; and
5. prints exactly one final marker.

The helper/checker and every path are source constants. The only accepted
dispatch preamble binding is the typed integer
`D972_CALIBRATION_GAP_SELFTEST:=0;;` or `:=1;;`. Shell paths are single-quoted
after rejecting shell metacharacters. No state run or artifact is accepted.

The final status is `CALIBRATION_PASS_CANDIDATE` only when helper/checker both
return zero and all three core artifacts exist. Otherwise it is
`FAIL_CLOSED_UNKNOWN`. Neither status is A or B.

The driver deliberately does not call GAP `Error()` after the final marker:
the existing generic workflow's upload step has no `if: always()` and would
skip artifact upload after a failed GAP step. A failed helper/checker therefore
remains fail-closed in the receipt/marker while its diagnostics are still
uploaded. Strict job-level failure would require a workflow change, which is
out of scope here.

## Existing `gap-run.yml` input/artifact audit

- `script` is required and is path-validated by the workflow. Use the fixed
  driver path below.
- `preamble` is inserted verbatim before `Read(script)`. Do not pass arbitrary
  shell text; use only the fixed selftest assignment shown below.
- `out_dir` controls one upload input only. The workflow always uploads
  `ci/out/` as a second path, so this driver remains captured even with the
  default `search/certs`.
- `timeout_min` is parsed with `fromJSON`; use `330` for the fresh worker plus
  calibration lane.
- `with_pquot_packages` is unrelated to this lane and should remain `false`.
- The artifact name is fixed by the workflow as `gap-run-out`.

## Recommended dispatch

Fresh run on the commit containing this driver and the v4 helper/checker:

```text
gh workflow run gap-run.yml \
  --ref <bundle-commit> \
  -f script=search/d972_calibration_gap_run_v1.g \
  -f preamble='D972_CALIBRATION_GAP_SELFTEST:=0;;' \
  -f out_dir=search/certs \
  -f timeout_min=330 \
  -f with_pquot_packages=false
```

GHA-only driver preflight (no Python/GAP helper execution):

```text
gh workflow run gap-run.yml \
  --ref <bundle-commit> \
  -f script=search/d972_calibration_gap_run_v1.g \
  -f preamble='D972_CALIBRATION_GAP_SELFTEST:=1;;' \
  -f out_dir=search/certs \
  -f timeout_min=10 \
  -f with_pquot_packages=false
```

Inspect artifact `gap-run-out`, especially:

```text
ci/out/d972_calibration_gap_run_v1.json
ci/out/d972_calibration_diagnostic_v4.json
ci/out/d972_calibration_helper.log
ci/out/d972_calibration_checker.log
ci/out/d972_calibration_generated_v4.g
ci/out/d972_frozen_v2_base_presentation.json
```

## Static checks

- Fixed-path and shell-quoting audit: PASS.
- No `QUIT` and no arbitrary preamble data used in shell commands: PASS.
- Local GAP/heavy computation, commit, push, and dispatch: not performed.

## SHA-256

```text
9e521b22c3ffa1548abe194fc4a1e05997f52f6b91e318d38b07fd593d40151f  search/d972_calibration_gap_run_v1.g
```

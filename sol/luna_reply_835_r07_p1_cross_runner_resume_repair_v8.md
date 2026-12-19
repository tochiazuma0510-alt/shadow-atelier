# Luna Reply 835 — R07 P1 cross-runner resume release repair v8

## 1. Result

Implemented exactly the four commissioned finite repairs in the two new
authorized files.  The frozen v8 producer and workflow-v7 files were left
byte-identical.  No production row run, GHA dispatch, git operation, or
external framework was used.

## 2. Files and exact identities

| file | SHA-256 | bytes | LF |
|---|---|---:|---:|
| `search/d972_r07_canonical_p1_dag_degree2_lift_v8.py` (baseline) | `ed880162db0fcf93400ea8d8a83bb6e8c726474ee0c94f700a425d68df2f3927` | 142137 | 3031 |
| `search/d972_r07_canonical_p1_dag_degree2_lift_v9.py` | `c05149e41e62b4aa78b483c61fb03570228ba7697d95d3cd10848758b8735ed9` | 149350 | 3164 |
| `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v7.yml` (baseline) | `fcc6634c258b5d2d700854690af8e9a4d36501fc5d0f7fcce25bd6cca7055ecb` | 34265 | 627 |
| `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v8.yml` | `fff09e419fbc625a6faf9510a98b0e0be0e4a5bb5b9b8ff29a0817f1a5b0df46` | 34261 | 629 |

The producer old→new no-index diff is 171 insertions / 38 deletions.  The
workflow old→new diff is 27 insertions / 25 deletions.  The `build` function
AST is identical between producer-v8 and producer-v9; all changes in the
producer are the pin normalization and bounded fixture/selftest additions.
The final candidate schema and all semantic manifest construction fields
remain the existing v8 fields; only workflow/provenance path and artifact
labels are versioned to the new release.

## 3. Repairs

1. The always-run checkpoint staging block now has a valid heredoc and a
   closing `fi`.  It authenticates the checkpoint before copying the two
   prefix streams and remains independent of successful candidate upload.
2. `_checkpoint_pins` excludes only the runner-local `launch-manifest`
   registry entry, normalizes immutable records to `{kind,file,bytes,sha256}`
   and sorts by that path-independent tuple.  The normalized list remains in
   `launch_input_identity`, so immutable producer/input changes reject while
   wrapper-only runner variation resumes.
3. Workflow-v8 authenticates the producer against the fixed declared
   `c05149e41e62b4aa78b483c61fb03570228ba7697d95d3cd10848758b8735ed9`,
   `149350`, and `3164` values.  It compares measured values and never writes
   self-measured values back as authority.
4. The permanent bounded fixture now covers cursor 0, all eight interval
   boundaries `[0,1,2,3,4,6,8,10,12]`, mid-new cursor 7, post-checkpoint
   orphan writes followed by durable rollback and re-authenticated
   continuation, nonpromotion, the prior 12 checkpoint mutation classes,
   and exact cache/instruction plus final-checkpoint semantic equality with
   the uninterrupted tiny run.  A separate two-run pin fixture accepts a
   changed launch-wrapper hash and rejects changed immutable input bytes.

## 4. Bounded checks

| check | result |
|---|---|
| external-pycache `py_compile` producer-v9 | PASS, 0.327 s |
| serial producer-v9 `--selftest` | PASS, 1.815 s, exit 0 |
| YAML BaseLoader | PASS, one job |
| extracted workflow `run:` scalars with Git Bash `bash -n` | PASS, 10/10 |
| tiny resume/rollback/mutation fixture | PASS; `resume_fixture_accept=12`, `resume_fixture_rejections=12` |
| runner-local pin fixture | PASS; accepts=3, rejects=1 |

Selftest terminal output includes:

```text
{"selftest":"PASS","resume_fixture_accept":12,"resume_fixture_rejections":12,"cross_runner_fixture_accept":3,"cross_runner_fixture_rejections":1,"actual_replay":"DEFERRED_TO_GHA","verified":false}
```

All downstream claims remain false: `A0=false`, `COMMON=false`,
`COFINAL=false`, `FAKE=false`, `IHARA=false`, and `verified=false`.

P1_CROSS_RUNNER_RESUME_V8_IMPLEMENTED_AUDIT_REQUIRED

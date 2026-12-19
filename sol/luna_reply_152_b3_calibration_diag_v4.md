# Luna reply: D972 calibration diagnostic v4

## Result

The v4 lane now has a mandatory `fresh` dispatch mode. It does not require a
state run or an artifact. Fresh mode checks out the pinned bundle revision,
runs only the frozen `d972_dovetail_worker_v2.g` in `base-presentation` mode,
binds its envelope to the v2 manifest universe/input digest, and then feeds
its signed relators to the independent v4 calibration-script builder. The
state-artifact replay remains available as an explicitly selected optional
`state` mode.

No mode emits A or B. Any worker failure, malformed envelope, GAP nonzero exit,
timeout, relation failure, order failure, or bijection failure is UNKNOWN and
is preserved in the receipt.

## Mathematical/runtime gates retained

The calibration script still uses the `Q -> BQ` map. Its replacement block
constructs `Q=FQ/NQ`, obtains `qg` only as images of the two named free
generators under the explicit quotient projection, checks every relator in
`BQ`, checks generation, checks `|Q|=|BQ|=8817984`, and checks image order,
surjectivity, and bijectivity. The old single `GeneratorsOfGroup(Q)` block is
rejected by the independent checker.

Fresh worker gates additionally require:

- v2 schema/mode/status = `d972_dovetail_worker/v2` / `base-presentation` / `PASS`;
- exact manifest `universe_id` and `search_input_set_sha256`;
- payload schema/mode/status = v1 / `base-presentation` / `PASS`;
- `q_order=qbar_size=8817984`, two fp generators, braid=true;
- strict signed q-relators, equal fp/q relator lists, and matching count.

The worker and calibration streams store full byte counts/digests plus bounded
4096-character excerpts. A worker output artifact, when present, is checked
again by the independent receipt checker.

## GHA dispatch

Fresh mode (the required/default route; no state run or artifact):

```text
gh workflow run d972-calibration-diagnostic-v4.yml \
  --ref <bundle-commit> \
  -f mode=fresh
```

Optional state replay:

```text
gh workflow run d972-calibration-diagnostic-v4.yml \
  --ref <bundle-commit> \
  -f mode=state \
  -f state_run_id=<completed-success-v2-run-id> \
  -f artifact_name=d972-dovetail-v2-state
```

The old run `31943735532` cannot supply state: it failed artifactlessly. Fresh
mode is therefore the usable recipe. The workflow installs GAP and
`smallgrp` only on GHA, runs the helper and independent checker, uploads
`d972-calibration-diagnostic-v4-<run_id>`, and fails closed unless the
diagnostic returns zero. A zero is only a calibration pass candidate, not an
A/B terminal.

## Verification performed

- `python -B search/d972_calibration_diagnostic_v4.py --self-test`: PASS
- `python -B search/check_d972_calibration_diagnostic_v4.py --self-test`: PASS
- `python -m py_compile` for helper/checker: PASS
- qrels substitution regression (including a negative literal-`{qrels}` fixture): PASS
- fresh worker-failure receipt fixture (no state, no output artifact): PASS
- workflow YAML/static SHA inspection: PASS
- local GAP/heavy computation, commit, push, and dispatch: not performed

## Exact SHA-256 (after this update)

```text
a7877dbcbd4d0592d4274a10cc4eefaf32d0300340a6d444dafb6b1066aa1f02  search/d972_calibration_diagnostic_v4.py
af82d40064ea0b95e717e5e754cdd6e7948f7614786b3eb46dc73b97b759e08c  search/check_d972_calibration_diagnostic_v4.py
fda7033492c3dea835b5655c7133d196825b434c007c79aab5449848f2cd0f39  .github/workflows/d972-calibration-diagnostic-v4.yml
93d54d70a42ad283d95fed981eb2732ed8c8dd7fb37da5772fd6d486038f69f2  search/d972_dovetail_worker_v2.g
624436f2d6a5ed4ad72a92ec5360fa22acbfe792e5dad56c1f6a267858baa8b1  search/check_d972_dovetail_v2.py
0f90776483342f84eb4424e4fbc4a8e7407672a070f3ed493260b3c09a1963f8  search/d972_dovetail_manifest_v2.json
```

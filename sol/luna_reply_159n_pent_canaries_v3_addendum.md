# Luna 159n/159o producer addendum v3 — canonical NQ path gate

## 0. Outcome

GHA run `32646202194` at commit
`1bb1df66d491b17034d755a7bb826e6b5402c1e7` authenticated the bundled NQ
sources and completed the in-script build, then stopped exactly at:

```text
PENT159N_V2: built/discovered NQ executable path mismatch
```

The failed job did not upload its artifact.  This is a path-representation
transport failure, not evidence for or against the F2/D4 calibration or either
pentagon instrument.

I preserved every v1 and v2 byte and created a versioned v3 stage which records
both path representations, canonicalizes each through the same Linux primitive,
and compares only the canonical results.

```text
PENT159N_NQ_PORTABILITY_V3_DISPATCH_READY
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
```

## 1. Exact v3 repair

`search/d972_pent_interleave_canary_stage0_v3.g` retains the v2 source and build
contract:

- NQ version `2.5.11`;
- the GAP root is derived without `GetEnv` from the unique matching
  `GAPInfo.RootPaths` member;
- `InstallationPath` must be one direct child of that root's `pkg/` directory;
- source hashes remain:

  | source | SHA-256 |
  |---|---|
  | `PackageInfo.g` | `e5e3370aa823163909a5130f1d803f43051e606305915718bcf7a363e5af5264` |
  | `configure` | `4c09599a55cbdf0eb22998280e197f64ebb2e6ca5ca884b80e3e8d55c1ca0bd0` |
  | `Makefile.in` | `84def846c51b5fe54b79b1ca312ac5629c383ccadbe43349da4d40efa9c5d003` |

- the build remains exactly `./configure
  --with-gaproot=<authenticated-root>` followed by `make -j2`;
- the generated `Makefile` and executable SHA-256 values remain required.

The changed path gate runs in this order:

1. Shell discovery requires exactly one executable `nq` below the authenticated
   package `bin` tree and records its raw path.
2. GAP discovery uses exactly
   `Filename(DirectoriesPackagePrograms("nq"),"nq")` and records its raw path.
3. Before comparison, the stage prints both raw values in
   `PENT159N_NQ_PATH_RAW`.
4. Linux `realpath --` is applied independently to each raw value.  Each raw
   and canonical record must be one nonempty LF-terminated line.
5. Before comparison, the stage prints both canonical values in
   `PENT159N_NQ_PATH_CANONICAL`.
6. Only byte equality of the two canonical strings yields
   `PENT159N_NQ_PATH_EQUIVALENCE_PASS`.  No basename-only comparison, prefix
   deletion, case folding, directory broadening, ANUPQ substitution, or other
   approximation is admitted.
7. The existing NQ load, frozen-v1 hash, order-128, and class-3 gates then run.

Missing or multiple executables, unavailable `realpath`, failed canonicalization,
malformed records, distinct canonical paths, hash drift, package-load failure,
or calibration failure all stop before the final v3 marker.

## 2. Exact dispatch contract

No workflow edit is needed or authorized:

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_stage0_v3.g
preamble: <empty>
out_dir: ci/out
timeout_min: 30
with_pquot_packages: true
```

```powershell
gh workflow run gap-run.yml --ref <BUNDLE_COMMIT_SHA> `
  -f script=search/d972_pent_interleave_canary_stage0_v3.g `
  -f preamble='' `
  -f out_dir=ci/out `
  -f timeout_min=30 `
  -f with_pquot_packages=true
```

Expected build-branch upload paths are:

```text
ci/out/driver.g
ci/out/run.log
ci/out/d972_pent159n_nq_configure_v3.log
ci/out/d972_pent159n_nq_make_v3.log
ci/out/d972_pent159n_nq_shell_path_raw_v3.txt
ci/out/d972_pent159n_nq_shell_path_realpath_v3.txt
ci/out/d972_pent159n_nq_gap_path_raw_v3.txt
ci/out/d972_pent159n_nq_gap_path_realpath_v3.txt
ci/out/d972_pent159n_nq_binary_sha256_v3.txt
ci/out/d972_pent159n_nq_generated_makefile_sha256_v3.txt
ci/out/d972_pent159n_nq_build_v3.ok
```

Required ordered markers are:

```text
P2_PACKAGE_LOAD_PASS GAPInfo.Version=4.16.0
PENT159N_NQ_SOURCE_PIN_PASS
PENT159N_NQ_PATH_RAW
PENT159N_NQ_PATH_CANONICAL
PENT159N_NQ_PATH_EQUIVALENCE_PASS
PENT159N_NQ_BUILD_PASS
PENT159N_NQ_LOAD_PASS
PENT159N_V1_DELEGATION_PIN_PASS
PENT159N_F2_D4P_CALIBRATION prime=2 order=128 class=3
PENT159N_GAP_STAGE0_PASS
PENT159N_GAP_STAGE0_V3_PASS
```

Any `Syntax error:`, `Error,`, missing equivalence marker, or missing final marker
is failure.  Because the generic workflow has no v3-specific final-marker gate,
the broker must enforce these conditions from the completed log/artifact.

## 3. Frozen dispatch files

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_stage0_v3.g` | 11,968 | `09848f459c277d938b9ad248198214641226d85b2637db8a647087516d5c24bd` |
| `search/certs/d972_pent_interleave_canary_stage0_manifest_v3_20260823.json` | 5,203 | `5b6a41ae5f233abab8322d8c20c751b6e17f4eb2497642fa9248fa28886bf33c` |

The report addendum's own final pin is supplied out of band to avoid a
self-referential hash.  The v1/v2 files and the 11,346-byte workflow pin
`7e732a4edf49306e18067b1003b8495c858bfae79ade8855c49488bb7e4dd763`
were rechecked and not changed.

## 4. Claim and mutation boundary

V3 was statically audited but not locally executed: Win32 GAP remains blocked
at startup by the known signal-pipe failure, while this branch deliberately
requires Linux `realpath`.  A v3 GHA PASS establishes only the frozen
$|F_2/D_4^{(2)}(F_2)|=128$, class-3 calibration.  It does not construct the
$PB_4$ quotient, evaluate the complete commutator universe or actual-charming
gate at either prime, materialize row 36, prove isolation, freeze an interleave,
or name $K_2$.  Producer resume remains mandatory.

The checker firewall was preserved.  No checker source, verdict, or report was
opened or imported.  This child performed no git operation, GHA dispatch,
workflow edit, es7ops call, main Sol reply edit, or v1/v2 mutation.

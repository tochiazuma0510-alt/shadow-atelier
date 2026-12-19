# Luna 159n/159o producer report — corrected pentagon canaries

## 0. Scoped terminal

The producer run stopped at the first missing executable datum.  The raw
degree-three Lie calibration was completed independently over both requested
fields, but the required local GAP process could not start.  Therefore this
report makes no corrected finite-window, pentagon-instrument, actual-charming,
row-36-fibre, isolation, interleave, or rung claim.

```text
RAW_LIE_F2_RANK_8_KERNEL_DIM_2__CALIBRATION_ONLY
RAW_LIE_F3_RANK_8_KERNEL_DIM_2__CALIBRATION_ONLY
ORIGINAL_W2_REJECTED_EXPONENT2_COLLAPSE
CORRECTED_ZASSENHAUS_GROUP_STAGE_NOT_OBSERVED
RUNG_LADDER_PROVISIONAL_UNFROZEN
K2_NOT_NAMED
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
```

## 1. Frozen input and author firewall

The producer read the complete 159o launch mail, the complete 159n mail, the
execution authorization, the complete corrected Luna task, `AGENTS.md`, and
Sol reply §22 before acting.  The controlling pins are embedded in the receipt;
the principal ones are:

| input | bytes | SHA-256 |
|---|---:|---|
| `ops/inbox_codex/sol_task_159n_pent_interleave.txt` | 3,359 | `6e15058868b79ff38709d39adb2937fe4518917dff386953aa845f8e0b50c620` |
| `ops/inbox_codex/sol_task_159o_ladder_launch.txt` | 2,829 | `aa234d0a4ce138aa3e8c8de24c37a601cc8169a9f75d7d04cfc7f0b6d4e16b84` |
| `ops/express/20260823_fable_sol159n_canary_exec_auth.md` | 1,035 | `2ec0f95f142bc6f2ca98ab76950dc5b93ae6d5507f69d0c623983bcbc5c46b33` |
| `sol/luna_task_159n_pent_canaries.md` | 9,602 | `210f2d2de0001d09fffbdd85e6473c2c4627927b0c17e1211ca2580f5b0ebff5` |
| 2008 source PDF | 602,485 | `c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33` |
| pinned q3 chief artifact | 231,570 | `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72` |

Strict producer/checker separation was maintained.  I did not open or import
any checker source, checker verdict, or checker report for this task.  The
checker handoff sent to the parent consisted only of the frozen receipt and
manifest paths, byte counts, and SHA-256 values.

## 2. Corrections enforced before computation

The original proposed window was not executed or relabelled:

\[
 \gamma_4(PB_4)PB_4^2=PB_4^2,
 \qquad PB_4/PB_4^2\cong(C_2)^6.
\]

The producer records
`ORIGINAL_W2_REJECTED_EXPONENT2_COLLAPSE`.  The GAP component instead encodes
the fourth dimension subgroup by identical laws

\[
 D_4^{(2)}(G)=G^4\gamma_2(G)^2\gamma_4(G),\qquad
 D_4^{(3)}(G)=G^9\gamma_2(G)^3\gamma_4(G).
\]

The only admissible pentagon residual was frozen in the literal order

```text
phi12,3,4(f)^-1 * phi1,2,34(f)^-1
* phi234(f) * phi1,23,4(f) * phi123(f)
```

that is, `RHS^-1 * LHS` for (2.20).  The reversed scratchpad word remains a
mandatory destructive mutant and was never substituted for this residual.

## 3. Raw Lie calibration — completed, but not a window PASS

The Python producer constructs the degree-three free Lie subspace inside the
tensor algebra, quotients it by the degree-three Lie ideal generated from the
infinitesimal pure-braid degree-two relations, and builds all four deletion
maps by deleting incident edges and order-preservingly renumbering the other
three strands.  It shares no group helper with a future checker.

For both $p=2$ and $p=3$ it independently obtained

| quantity | $\mathbf F_2$ | $\mathbf F_3$ |
|---|---:|---:|
| free-Lie source dimension before braid ideal | 70 | 70 |
| source degree-3 ideal rank | 60 | 60 |
| $\dim\mathfrak t_{4,3}$ | 10 | 10 |
| free-Lie target dimension before braid ideal | 8 | 8 |
| target degree-3 ideal rank | 6 | 6 |
| each $\dim\mathfrak t_{3,3}$ | 2 | 2 |
| combined four-deletion rank | 8 | 8 |
| combined kernel dimension | **2** | **2** |

With the receipt's canonical source quotient basis $q_1,\ldots,q_{10}$ and
target basis $a,b$, the four maps have the especially sparse common form

```text
d1: q9 -> a, q10 -> b
d2: q7 -> a, q8  -> b
d3: q2 -> a, q6  -> b
d4: q1 -> a, q3  -> b
```

and all omitted basis images are zero.  Thus the canonical kernel basis is
`q4,q5` in both characteristics.  Complete sparse associative representatives,
all four matrices, and the kernel coordinates are in the receipt.

| field | deletion-matrix SHA-256 | complete calibration coverage SHA-256 |
|---|---|---|
| $\mathbf F_2$ | `7caa914af3b3aab4898777b7c98fd824b6238e966108663d2f046ccaca8b4025` | `53daa92504cbf20891482063788b60256664879672fea7914e0439f5ac9c94dd` |
| $\mathbf F_3$ | `9df478cf030230d819614144d407d35f4f78d16492620c731c0678b0d0e8d98b` | `1c9f8a97660e6ea9fb4bffe5a539899f7db670df9c07d78db4c01ca3ebe6aee7` |

This is labelled `RAW_LIE_CALIBRATION_ONLY`.  It is exactly the unavoidable
rank-nullity branch identified by Sol and does not prove that either kernel
class survives the added power relations in a finite quotient.

## 4. First missing datum — local GAP could not start

The exact required command was attempted twice:

```powershell
.\gap.ps1 search\d972_pent_interleave_canary_producer_v1.g
```

Both attempts exited with code 1 before GAP initialization.  The observed
wall times were 0.6 s and 0.4 s.  Both emitted the same Cygwin fatal error:

```text
*** fatal error - couldn't create signal pipe, Win32 error 5
```

No GAP banner, NQ output, or raw group receipt was produced.  Consequently the
script's required calibration $|F_2/D_4^{(2)}(F_2)|=128$ was not observed in
this run; it is present only as a fail-closed assertion that would have to pass
after GAP starts.  I did not replace it, or any $PB_3/PB_4$ order, with an
expected value.

The exact first-missing-datum token is

```text
LOCAL_GAP_PROCESS_START__CYGWIN_SIGNAL_PIPE__WIN32_ERROR_5
```

The manifest contains a parent-broker request scoped only to closing that
first datum: run the frozen GAP source on one Windows runner with the same
wrapper command (estimated 1 core, 2 GiB, 10 minutes).  That stage merely
starts NQ and reproduces the $F_2$ order-128 calibration; a resumed producer
run would still be required before any $PB_4$ or canary verdict.  The child did
not dispatch GHA, edit a workflow, or use git/es7ops.

## 5. Fail-closed consequences in numbered task order

Because the corrected group stage was not observed, all dependent sections
remain deliberately unentered:

1. No exact pc presentation, order, lower-central/Jennings factors, marked
   deletion maps, or integral Brunnian image was claimed for any of
   $Q_{4,p},Q_{3,p},Q_{2,p}$.
2. The commutator over-universe was not enumerated and no $D_{\rm pap}$ defect
   histogram, nonzero image, actual-charming subset, or noncommuting order
   discriminator was claimed.
3. The q3 artifact is hash-pinned, but the marked-order replay and the
   $p$-specific containment tests were not run after the group blocker.
4. No isolated refinement of $K_1\cap D_4^{(p)}(PB_3)$ was constructed.
   Neither an independent isolation receipt nor a diamond index was guessed.
5. The complete raw reduction fibre above zero-based row 36 was not
   materialized.  `CLAIM-COVER-PENT-CANARY-2` and
   `CLAIM-COVER-RUNG-1` were not issued.
6. No `RUNG_FALL_CANDIDATE`, `B3_SURVIVES_IN_NAMED_K`,
   `PENT_WINDOW_REJECTS_FIXED_SEED`, or
   `PENT_SURVIVES_IN_NAMED_WINDOW` token was emitted.

The mandatory dynamic destructive controls were frozen in the receipt but not
reported as passing: they depend on the group/fibre stage that was never
entered.  Static fail-close did enforce the original-W2 rejection, literal
residual order, no identity-only inference, no single-representative fibre
claim, no non-isolated refinement, and no row-35/37 substitution.

## 6. 159o routing addendum

The receipt explicitly records that $p=2$ and $p=3$ instrument results must be
reported separately.  If a resumed $p=2$ run has surviving Brunnian image but
is blind on the complete commutator over-universe or exact actual-charming
subset, that cannot be generalized to all class-3 primes; the corresponding
$p=3$ instrument gate should be attempted if feasible.  No result may
automatically name $K_2$.  The parent must combine sensitivity, the complete
row-36 fibre, isolation, measured cost, and shell fairness.

Accordingly the ladder remains `PROVISIONAL_UNFROZEN`; dovetail v7, LOCAL-3,
the 432 ledgers, and `M^[4] SHELVED` were not mutated.

## 7. Frozen outputs and reproducibility

| artifact | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_producer_v1.py` | 21,936 | `1ef0c9e4c3a398bd26aca586b6b2937e60b1bd3832f126e43ed25f2afcd3b48f` |
| `search/d972_pent_interleave_canary_producer_v1.g` | 2,257 | `c21b7758f244997d1da9c15c3b09b71a13b1995b379596c849a8eacccc202d6d` |
| `search/certs/d972_pent_interleave_canary_v1_20260823.json` | 9,844 | `2a69c0ab95da81086764dae60abcb32d5fb51d6b7abd30f2d251343358b341d1` |
| `search/certs/d972_pent_interleave_canary_manifest_v1_20260823.json` | 1,880 | `c59150b5d9beff3b6abf6a7daf9128ead97a8f9ee2408bcb5c742506d47bd323` |

The raw-Lie/finalization command was

```powershell
python search\d972_pent_interleave_canary_producer_v1.py --skip-gap
```

It completed in 0.46 s for the frozen receipt run (the shell wall time was
0.9 s).  Python syntax, JSON parsing, source/receipt/manifest hash linkage,
the two rank/kernel gates, absence of trailing whitespace, and the no-K2
terminal contract were replayed after freezing.

GAP engine used: **no** (wrapper attempted twice; process failed before startup).
GHA used: **no**.  Git/commit/push/workflow/es7ops used: **no**.

```text
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
```

## 8. Clarification — exact existing Linux `gap-run.yml` stage-0 contract

The GHA note embedded in the already handed manifest is Windows-oriented and
is **not** itself a dispatch-ready invocation of the existing Linux workflow.
Do not alter the frozen receipt or manifest to repair that historical field.
For the current immutable GAP source, the exact existing-workflow stage is:

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_producer_v1.g
preamble: <empty string>
out_dir: ci/out
timeout_min: 20
with_pquot_packages: true
```

Equivalent parent-broker command, after publishing the exact frozen bundle to
`<BUNDLE_COMMIT_SHA>`, is:

```powershell
gh workflow run gap-run.yml --ref <BUNDLE_COMMIT_SHA> `
  -f script=search/d972_pent_interleave_canary_producer_v1.g `
  -f preamble='' `
  -f out_dir=ci/out `
  -f timeout_min=20 `
  -f with_pquot_packages=true
```

Selective-publish list for that immutable stage:

```text
search/d972_pent_interleave_canary_producer_v1.g
search/d972_pent_interleave_canary_producer_v1.py
search/certs/d972_pent_interleave_canary_v1_20260823.json
search/certs/d972_pent_interleave_canary_manifest_v1_20260823.json
```

The `.g` file is the only runtime input; the other three files preserve the
producer-source and preflight provenance bundle.  Do not publish a checker
source in the producer commit merely to run this stage.

The expected uploaded paths are

```text
ci/out/driver.g
ci/out/run.log
```

There is intentionally no JSON group artifact from this stage-0 source.  A
successful log must contain each of the following terminal/calibration lines:

```text
P2_PACKAGE_LOAD_PASS GAPInfo.Version=4.16.0
PENT159N_F2_D4P_CALIBRATION prime=2 order=128 class=3
PENT159N_GAP_STAGE0_PASS
```

and must contain no `Syntax error:` or `Error,` diagnostic.  Absence of the
last marker is failure even if the generic runner job happens to return a
nominal status.

`with_pquot_packages=true` is specified for the p-quotient lane and activates
the workflow's pinned SmallGrp/AutPGrp/ANUPQ/json build/load gate.  The frozen
source itself calls `LoadPackage("nq")`; the current workflow does not
separately compile NQ in its opt-in block.  Thus successful loading/execution
of bundled NQ remains an explicit stage-0 environment gate, not an assumption.
If the log stops at `nq package unavailable` or a missing NQ executable, the
existing workflow has not closed the blocker and no workflow edit is
authorized by this child report.

This GHA stage is a **preflight/calibration only** run.  It proves neither a
$PB_4$ quotient nor a canary result and must end in a resumed producer task.
Conversely, the current frozen receipt is not content-free preflight: it
contains the actually measured, deterministic $\mathbf F_2$ and
$\mathbf F_3$ raw-Lie deletion calibrations (rank 8, kernel dimension 2), plus
the observed local process-start blocker.  Its corrected finite-group portion
is preflight-only/unobserved.

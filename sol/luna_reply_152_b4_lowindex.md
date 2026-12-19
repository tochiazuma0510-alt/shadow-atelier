# Luna reply 152 — B4 low-index lane

## Scope

Prepared `%TEMP%\luna_b4_lowindex.g` from the finite-image universal-prefix script. The script removes the stale class-2 `QUIT`, constructs `Ufp` with `U_REL_COUNT=158`, calls
`LowIndexSubgroupsFpGroup(Ufp,5)`, builds each `FactorCosetAction`, checks all 158 relators, checks `q\circ rho^5=q`, reconstructs the exact compact 972 rows, and evaluates the product in order `rho^4,...,rho^0`. Candidate output includes index, `m`, signed F2 word, defect, six generator images, and all relator booleans. The evaluator uses `One(ix)` so trivial permutation images are safe.

## Execution

Cooldown and preflight on 2026-08-16:

```text
Start-Sleep -Seconds 20
Get-Process gap -ErrorAction SilentlyContinue
2026-08-16T08:16:28.7630588+09:00
```

The process query returned no `gap.exe` process immediately before launch.

Exact command:

```powershell
$log=Join-Path $env:TEMP 'luna_b4_lowindex_final.log'
if(Test-Path $log){Remove-Item -LiteralPath $log -Force}
& .\gap.ps1 $env:TEMP\luna_b4_lowindex.g *> $log
$rc=$LASTEXITCODE
Select-String -LiteralPath $log -Pattern 'LOWINDEX_BEGIN|LOWINDEX_COUNT|ROWS=|LI_Q=|RHO5=|SHADOW_FAILS|CAND_Q=|Error|fatal'
```

Result:

```text
GAP PID 23536
RC=-1073741502
gap.exe: fatal error - couldn't create signal pipe, Win32 error 5
```

`%TEMP%\luna_b4_lowindex_final.log` contains only the startup error; `LOWINDEX_BEGIN` is absent, so no GAP script statement executed and no low-index quotient, 972-row scan, defect, or all-pass result was produced.

Earlier controlled attempts had the same pre-execution failure (`CreateFileMapping ... Win32 error 5`, PID 20300; signal-pipe error, PID 10624). These are environment startup failures, not mathematical outcomes.

## Pre-elevation status

Before the elevated retry, no A/B verdict or sound defect receipt had been obtained; the lane was execution-blocked by GAP startup ACL errors.

## Elevated retry result (2026-08-16)

After a zero-process preflight, the same command was run once with elevated sandbox permissions to test the Windows ACL startup failure:

```powershell
$log=Join-Path $env:TEMP 'luna_b4_lowindex_escalated.log'
if(Test-Path $log){Remove-Item -LiteralPath $log -Force}
& .\gap.ps1 $env:TEMP\luna_b4_lowindex.g *> $log
$rc=$LASTEXITCODE
Select-String -LiteralPath $log -Pattern 'LOWINDEX_BEGIN|LOWINDEX_COUNT|ROWS=|LI_Q=|RHO5=|SHADOW_FAILS|CAND_Q=|Error|fatal'
```

The elevated process completed with `RC=0`; its GAP PID was not exposed by the elevated wrapper. The resulting log is `%TEMP%\luna_b4_lowindex_escalated.log` (452,474 bytes, final timestamp 08:21:29 JST).

Exact run gates and aggregate output:

```text
LOWINDEX_BEGIN max=5
LOWINDEX_COUNT=197
ROWS=972
quotient representatives: 197 = index 1: 1, index 2: 31, index 3: 10, index 4: 155
image orders: 1: 1, 2: 31, 4: 155, 6: 10
relator rows: 197; REL_BAD_COUNT=0 for all 197 (all 158 relators true in each row)
rho^5 rows: 197; RHO5=true for all 197
shadow rows: 197; SHADOW_FAILS=0 for all 197
CAND_Q lines: 0
```

All 197 permutation representations therefore passed the exact 972 compact shadows, including the ten nonabelian image-order-6 cases. This is a finite low-index all-pass only: it supplies no sound defect receipt and hence does **not** establish B. The correct verdict remains **UNKNOWN**.

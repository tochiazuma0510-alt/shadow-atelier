# Task919 same-object audit -- actual root violation run 2

## Ruling

PASS.  The final candidate from run `33903333330/1` is the same byte object
checked in diagnostics.  Producer, independent checker, and a helper-
independent Node replay agree that the first root scalar violation is
character 0, seed 2, with scalar 1.  This is cross-checked, not Lean-verified.

## Live run and artifact identity

Unauthenticated read-only GitHub REST queries on 2026-09-05 returned:

- repository `tochiazuma0510-alt/shadow-atelier`, repository id
  `1312092366`;
- run `33903333330`, attempt `1`, workflow
  `.github/workflows/d972-r07-actual-grade2-root-scalar-batch-v1.yml`, event
  `workflow_dispatch`, head
  `386ee1753f45450857c68e1166932798add82d66`, `completed/success`;
- job `101122336189`, name `actual-root-scalar`, the same run/head,
  `completed/success` (17:57:53Z--18:00:51Z on 2026-09-04);
- final artifact `9948564628`, name
  `d972-r07-actual-root-scalar-batch-v1-candidate-33903333330-1`,
  205452 archive bytes,
  `sha256:013fd8de7fddfdac40bf0fd6200e17f16a5c496ace09ebf8f95ca8e10d9036a4`;
- diagnostics artifact `9948564217`, name
  `d972-r07-actual-root-scalar-batch-v1-diagnostics-33903333330-1`,
  215818 archive bytes,
  `sha256:96a9aade478ac18fb0711505c95952dd65e8f1b0723825d3f3bda4dde0b87393`.

Both artifacts are unexpired through `2026-12-03T17:57:51Z`; each metadata
record binds run `33903333330`, repository/head-repository id `1312092366`,
the stated head, and branch `sol/r07-explicit-lift-20260825`.  The root broker
downloaded those exact ids to the two external `%TEMP%` paths named below;
no credential was accessed by this audit agent.

## Same-object and receipt replay

The candidate contains 27 output files plus `checker-result.json` (201772
extracted file bytes).  Diagnostics contains the same 28 files plus its six
launch/log/source-receipt files.  Independent size and SHA-256 comparison is
identical for all 28/28 overlapping files.  The candidate manifest roster is
exactly the 27 files present under `output`; every one of its 26 non-manifest
receipts matches the local byte length and SHA-256.

Critical receipts are:

| file | bytes | SHA-256 |
|---|---:|---|
| `checker-result.json` | 185 | `4e9878e237ba1ce72515c89e10ea7c1bced6c1ccd5961293659d5b2fceef3136` |
| `output/character-a0.json` | 3329 | `26e2c8654dd36c0b4349e97e57c8082b3bb52d75027de58c4094ce253978bd49` |
| `output/character-a1.json` | 2503 | `24a854524b0f672cbbe929a904dab613ee7215a03e9728a6e51af36a2721807c` |
| `output/character-a2.json` | 2503 | `4e712cdffda97dce943124b39bb4717660fea0c187b6182397366d228bcbf503` |
| `output/character-a3.json` | 2503 | `7a78f78db6cf07adb2e7c390fee9f26fa9428d78cde224593224342de5d8ea30` |
| `output/terminal.json` | 1248 | `fe0b78b992f1dfa704544f4f5bc7a4cfc577b5173605ffef2e4cacc1eeaf924a` |
| `output/result.json` | 4339 | `2e01efddbe0c2bf879dc4866642349114ffe1fae5eb2359a358681420813860e` |
| `output/manifest.json` | 3722 | `af4a23ceacd66de99e2915e91d98ea49b0c25aa7fafa7dc9bd9422d9e4209342` |
| diagnostics `launch.json` | 8078 | `a30fb1467c16be48e94de557d8cbdea2f3ae7d9261125611f13e0db473165f2b` |
| diagnostics `producer.log` | 474 | `188f82027e4439534fdc9c401bf52c7a5eead87a73d5fddba75e77ac7f99abeb` |
| diagnostics source receipt | 795 | `4d99781f08fcceb605048bdea0f57f6e91a6019ea1149389d5d68f83a52438ed` |

The independently recomputed embedded seals are character 0
`e30c295f29a9e6a6a6866c67b9faa3034ca3030bfa87c7fe0216854388cdcadf`,
terminal
`b194728bb4ab0ef25cb0c595b8b13ffb6232b2e1afc1fa40a12d673feb0c8f86`,
result
`8a6294f2906114ed370bbcc7265cf4e5eb38eb4c8a370320bbe8c6d1c91759d4`,
and manifest
`8580e87f463b3c72698e8307c60c93576541851f164ee7e7d51be60b6f3f8b3d`.
All four character records, all four RawDual records, and the scalar object
also pass canonical embedded-seal replay.

## Roots, joins, and first violation

Independent base-3 packed decoding gives the following exact roots and
children in actor order `[1,-1,2,-2]`:

| character | root SHA-256 | root support | child SHA-256 values |
|---:|---|---:|---|
| 0 | `af62027aa99fbd1a4b7b53c6b380b4e7fa7403915ea91f9d51d7cb2198c7e053` | 2742 | `aa54bbed30791f3f771c5fb8d74e38329564101cbcd805db20e1e232595e7033`, `1b98282910ed00d253cad00cbc389b9c85c6b84be9b8da0418ece4f8b0218cd8`, `f98650b321a16e846539698d98710a544fd1953656afcaecbee995523f0def2b`, `2245611c3efcef71758e281950ca4b23ba96d0991880cdb92ecafa0fac7aa8b4` |
| 1 | `8f23754a0b5b965d1b0e2e5a9b043586911a3f8283a36412c739dad14c500838` | 0 | all four equal the root hash |
| 2 | `8f23754a0b5b965d1b0e2e5a9b043586911a3f8283a36412c739dad14c500838` | 0 | all four equal the root hash |
| 3 | `8f23754a0b5b965d1b0e2e5a9b043586911a3f8283a36412c739dad14c500838` | 0 | all four equal the root hash |

Every packed root and child for characters 1--3 is bytewise zero, not merely
labelled zero.  Character 0 has lead 3 and lead value 2; each of its four
children also has support 2742.  Its accepted root RawDual has seal
`c19d8972ea9185628a3ae1f67d30da589cc7e47f5a707a0810e23c84ce244dd3`,
root word with no actors, empty actor-identity path, no predecessor, the
correct B-adjoint identity, separator generation 8059, separator state head
`69fdcc8cd740f8ea11bd198aaf44bcf50d1c4980331f51aa7f792544b00f9d88`,
and lambda hash
`7522ee1f00f386b229ea46bc0f2b9fdf2854cf03c262f40a2f60dd9ced0102ed`.

The exact canonical launch hash equals the result join:
`a30fb1467c16be48e94de557d8cbdea2f3ae7d9261125611f13e0db473165f2b`.
The replay also confirms separator manifest
`d11d551c2b1a127bd900c013cbc684eef698372660ff733b10f82bb4793f227b`,
P1 manifest
`86e8b14cb0a60c86468ffb54a7bf14980366406a1e5bea17018fc6961f331feb`,
four ordered Task712 manifest hashes all equal to
`48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`,
and the exact Task554 run/head plus five ordered body hashes.  Reconstructing
the relation receipt independently from those five hashes, ranks, offsets,
counts, and actor order gives
`47effc68794b6d5d9616d5378396a7f10a5d9e0412bfe2ccf95c7e67b1fcf8dc`,
equal to the character, scalar, and result joins.

The scalar object says exactly character 0, `origin_id=2`,
`origin_kind=seed`, `seed=2`, `scalar=1`; its seal is
`237d3aa637b8b759b3aeaa9828ea593e18bee1d93c8e6780717a5e1e33d1fbb5`.
Starting from 32 zero bytes and independently hashing the canonical records
`(seed 0, scalar 0)`, `(seed 1, scalar 0)`, and `(seed 2, scalar 1)` gives the
exact claimed prefix
`d007a8d45f77c0603e0498c2f2a706a85136fd39aca457bb54ec6b36ba94fc61`.
This binds seeds 0 and 1 as zero and seed 2 as the first violation.  The
producer log and checker result both independently report PASS, 8059 rows,
one cache pass, 32280 relation origins, and `RootViolationBatch`.

## Commands

Live metadata was read without credentials using these exact endpoint forms
(once for each listed id):

```powershell
Invoke-RestMethod -Headers @{'Accept'='application/vnd.github+json'; 'X-GitHub-Api-Version'='2022-11-28'; 'User-Agent'='shadow-atelier-task919-audit'} -Uri https://api.github.com/repos/tochiazuma0510-alt/shadow-atelier/actions/runs/33903333330
Invoke-RestMethod -Headers <same> -Uri https://api.github.com/repos/tochiazuma0510-alt/shadow-atelier/actions/jobs/101122336189
Invoke-RestMethod -Headers <same> -Uri https://api.github.com/repos/tochiazuma0510-alt/shadow-atelier/actions/artifacts/9948564628
Invoke-RestMethod -Headers <same> -Uri https://api.github.com/repos/tochiazuma0510-alt/shadow-atelier/actions/artifacts/9948564217
```

The same-object pass used `Get-ChildItem`, `Get-Item`, and
`Get-FileHash -Algorithm SHA256` over:

```text
C:\Users\81905\AppData\Local\Temp\shadow-atelier-task919-run33903333330-candidate-a1
C:\Users\81905\AppData\Local\Temp\shadow-atelier-task919-run33903333330-diagnostics-a1
```

Two inline `node -e` scripts, importing only Node `fs`, `path`, and `crypto`,
performed canonical recursive key sorting, all receipt/seal/roster checks,
packed-trit decoding, the three-record prefix replay, canonical launch join,
local source-receipt comparison, exact parent joins, and independent
relation-receipt reconstruction.  They exited 0 in 1.371 s and 0.524 s.
No project Python helper or executable was imported.

## Promotion boundary

The promoted fact is only this fixed character-0 root RawDual's first scalar
failure against the authenticated Task554/P1/separator/Task712 parents:
seed 2 evaluates to 1 after seeds 0 and 1 evaluate to 0.  The final object is
safe input to an actual seed-2 materializer.  It is not yet a materialized
chain-level witness, a later-orbit result, a complete dual-orbit computation,
a Grade2 membership/nonmembership decision, or any A0/COMMON/cofinal/fake/
Ihara conclusion.  Terminal and result retain exactly
`ROOT_SCALAR_BATCH_CANDIDATE=true`, `COMPLETE_DUAL_ORBITS=false`, both Grade2
fields `NOT_DECIDED`, all five upper properties `NOT_DECLARED`, and
`verified=false`.

VERDICT=PASS
ROOT_VIOLATION_CROSS_CHECKED=yes
SAFE_INPUT_TO_ACTUAL_SEED2_MATERIALIZER=yes
verified=false

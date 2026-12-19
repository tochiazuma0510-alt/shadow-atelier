# Luna 152-B4 finite-image hunt (independent)

## 判定

有限像候補は得たが、いずれも defect witness を与えなかった。従って B4 終局の反証・証明とはしない。

## 構成ゲート

- compact pure order: `1469664` (`G9 x PSL2(8)`), pure fp order `1469664`.
- pure marked relators: `28`, lengths
  `[18,18,26,30,32,34,34,36,36,38,40,42,42,46,48,48,50,66,78,82,84,84,90,108,112,116,118,150]`.
- K05 relators: `18`; abelian invariants `[0,0,0,0,0]`.
- rho relator failures: `0`; rho^5: `true`.
- universal closure relators: `140`; `U` relators: `158`; `U_ab=[2,2,2,2,2]`.

## Finite quotient results

All scans use the exact `ROWS=972`, with `SIGNED_WORDS=972` precomputed once and norm order rho^4,...,rho^0.

- S3: `GQUOT_S3_ALL_COUNT=10`; all 10 surjective, `FAILS=0`.
- D18: `GQUOT_D18_ALL_COUNT=10`; all 10 surjective, `FAILS=0`.
- S4: count `0`.
- D10, D14, D22, D26: count `0`.

Auditable logs (all in `%TEMP%`):

- `luna_b4_s3_all_scan.log`
- `luna_b4_d18_all_scan.log`
- `luna_b4_d10.log` / prior D10 stdout
- `luna_b4_d22.log`, `luna_b4_d18.log`, `luna_b4_d26_all_scan.log`

No finite quotient in this set produced a nontrivial pentagon norm defect. This is an all-pass partial result, not a terminal arithmetic/B4 conclusion.

## 2026-08-16 finite-strike audit addendum

- The corrected archived word/key receipt `search/certs/d972_b4_word_key_artifact_v1_20260816.json` independently passes with canonical rows digest `283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930`; its two empty signed words are JSON arrays `[]`, not strings.
- `search/d972_b4_pquotient_v1.g` now reconstructs `target_keys` in the same shadow order as `roof_words`, checks uniqueness and the frozen target-set digest, and recomputes the canonical `[m,nested_key,signed_word]` rows digest. A mismatch against the pinned word/key digest stops before any P2 receipt is written. Defect receipts carry the pinned digest.
- The independent finite-image checker duplicate tuple gate was removed. The word/key checker selftest, archived receipt check, and `git diff --check` pass. Local P2 execution remains intentionally blocked by the dirty local worker SHA; the pinned worker is the GHA checkout input.
- SAT encoder/checker repaired the marked inclusion to `j(x)=U_1`, `j(y)=U_4` (the old direct F2-letter substitution incorrectly used `U_2` for `y`). An asymmetric permutation regression catches this class of error. No old CNF is valid after this correction.
- `search/sat/plan_d972_b4_unique_roof_shards_v1.py` authenticates the corrected archive and proves the 972 rows are exactly 486 signed words with multiplicity two. It excludes both empty rows and keeps one representative for each of the 485 nonempty words, yielding 61 deterministic shards at size 8. This is a bounded candidate plan only: shard all-pass is UNKNOWN; an independently checked nonidentity model would be a B4-A candidate.

## 2026-08-16 P2 drift repair / main compatibility checkpoint

- The P2 full run `31919127779` exposed a genuine GAP presentation-materialization failure (`U relator count drift`), so the count gate was not loosened. `search/d972_b4_pquotient_v1.g` now loads the independently pinned `search/certs/d972_b4_p2_magnus_input_v1_20260816.json` through GAP's deposited `json` package, pins file SHA-256 `caef3c6735678e1b87bc427791d4c96474d6a4c566d4078a8fafd89742c7d2c8`, constructs `FreeGroup(6)/158` directly from its signed rows, and gates relator digest `12fc1146...`, roof digest `3015b4...`, target digest `9c77e6...`, and the corrected word/key digest `283bf9...`. The old 972-shadow roof rescan is removed; the pinned Magnus rows are pair-compared against the archived word/key table before scanning.
- The P2 receipt now carries `p2_input_file_sha256`; `gap-run.yml` fail-closes every P2 mode on GAP syntax/error diagnostics and requires mode-specific completion markers (`P2_SELFTEST_FINAL_MARKER`, `P2_MAGNUS_INPUT_WRITTEN` plus Magnus final marker, or artifact plus full final marker). The new exact-input path is a safe-boundary edit but requires the parent to add the pinned Magnus JSON to the commit.
- SAT selftests remain clean after the global-OR hardening: `D972_B4_SAT_ENCODER_SELFTEST_PASS`, independent singleton checker pass, independent OR checker pass, and planner `PLAN_PASS` (`485` nonempty unique words, `61` size-8 shards; `486` duplicate copies and `2` empty rows excluded). With canonical v2 rho, the shortest nonempty degree-8 OR probe `[66,26]` has `963456` variables and `11125329` clauses, CNF SHA-256 `ba13b9084c34c2a81555be1408e8063b690bf26d819790e43800c1c6969afe3f`; no local solver is installed, so this is not a result.
- Reproduction command for that bounded probe was against the legacy rho input. The SAT lane is now pinned to the corrected v2 input: `python -B search/sat/encode_d972_b4_perm_v1.py --degree 8 --relators search/certs/d972_b4_p2_magnus_input_v2_20260816.json --word-key-artifact search/certs/d972_b4_word_key_artifact_v1_20260816.json --target-indices 66,26 --out-prefix <temp>/d972_b4_sat_d8_or_short_66_26`. The OR encoder accepts the pinned `all_relators` field, rejects duplicate/empty selected roofs, and the independent OR checker never interprets UNSAT/all-pass as B.

## 2026-08-16 generated SAT runner

- Added `.github/workflows/d972-b4-sat-generated.yml`. The plan job authenticates the archive, runs all SAT/checker/planner/runner selftests, and constructs a dynamic degree×shard matrix. Defaults target short nonempty roofs (`length <=40`, 237 words, 30 shards) at degree 8; dispatch inputs permit degrees `2..8`, selected shard ordinals, and `length <=94` for all 485 nonempty words.
- Each matrix runner builds no committed CNF: it generates `problem.cnf` in `ci/out`, runs pinned Kissat (`8af8e56…`) with pinned DRAT-trim (`2e3b2dc…`), and invokes `check_d972_b4_perm_or_v1.py` on every SAT model. The independent checker emits `d972-b4-finite-image-sat-or/v1` only after complete CNF/model, 158-relator, rho^5, marked-roof, and word/key checks.
- Runner receipts classify SAT plus checker success as `B4-A_CANDIDATE_FINITE_SAT_OR`; solver UNSAT is always `UNKNOWN_FINITE_DEGREE_UNSAT_(PROOF_VERIFIED|PROOF_UNVERIFIED)`, never B. SAT checker rejection or solver launch failure fails closed. No giant CNF is added to the repository.
- The SAT lane now uses the separate `search/certs/d972_b4_p2_magnus_input_v2_20260816.json`, with authoritative `rho_words=[[ -6,-5,-3 ],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]]`, `rho_words_source=universal_v2_canonical`, rho digest `23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed`, and raw file SHA-256 `c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9`. The legacy v1 JSON is not overwritten and remains available for the earlier P2 path.
- Main GAP4.12 failure run `31916982795` / job `95090388369` failed at the old `Group(perms[1],perms[2])` compatibility call. `search/d972_dovetail_worker_v2.g` now materializes `PermList` images and uses `Subgroup(SymmetricGroup(n),perms)`, with stage markers before/after source validation, image materialization, permutation construction, subgroup construction, and order. The v2 manifest records those markers and is rebound to contract SHA `0a620aca3af75debffdb3982c9f4ea5b5909996450cae25aa61c78ef8c2bae9c`; producer/checker selftests pass. The local GAP executable was unavailable during this checkpoint (signal-pipe/launch failure), so no full local base-audit pass is claimed; the targeted prior GAP4.16 construction independently returned `N=2916`, `ORDER=17496`.

## SAT lane final audit

- The matrix preparer now rejects `shard_size < 2` and any selected final shard with fewer than two words before scheduling. This prevents a singleton from being mislabeled as a global OR target.
- The independent OR checker now rejects CNF literals outside the declared variable range and requires the parsed CNF size to equal both the header and manifest. The runner also requires the exact `B4-A_CANDIDATE_FINITE_SAT_OR` receipt status in addition to checker exit code zero; malformed or partial SAT receipts are rejected.
- Selftests all pass: `D972_B4_SAT_ENCODER_SELFTEST_PASS`, `D972_B4_SAT_CHECKER_SELFTEST_PASS`, `D972_B4_SAT_OR_CHECKER_SELFTEST_PASS`, `D972_B4_SAT_SHARD_PLANNER_SELFTEST_PASS`, `D972_B4_SAT_MATRIX_SELFTEST_PASS`, and `D972_B4_SAT_SHARD_RUNNER_SELFTEST_PASS`.
- A generated degree-2 fake-UNSAT smoke run against the v2 input returned exit `0` with `UNKNOWN_FINITE_DEGREE_UNSAT_PROOF_UNVERIFIED`, target indices `[66,26,20,47,37,84,106,31]`, and no candidate classification. The workflow YAML parses as jobs `plan`, `build-solvers`, `search`; no CNF is tracked.

Parent-only commit/dispatch boundary: the files to stage are `.github/workflows/d972-b4-sat-generated.yml`, `search/certs/d972_b4_p2_magnus_input_v2_20260816.json`, the six `search/sat/` Python files named above, and this reply. No commit, push, or GHA dispatch was performed here.

## P2 input v2 gate

- An independent standard-library-only Python gate compared v1/v2 and passed `D972_B4_P2_V2_INDEPENDENT_GATE_PASS`: all 158 relators, all 972 roof words, all 972 target keys, and all 972 `(target_key, roof_word)` pairs are byte-for-byte unchanged; only schema, rho map, and rho provenance differ.
- Unchanged digests: relators `12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e`, roofs `3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8`, target keys `9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`; pair count `972`.
- A v2 SAT degree-2 manifest generation and independent OR manifest gate passed. The corrected rho is pinned in encoder and both independent checkers; the workflow now supplies the v2 input.

## Default-branch gap-run SAT launcher

- Added `search/d972_b4_sat_batch_v1.g`, a fixed-path GAP wrapper intended for the existing default `gap-run.yml`. Its preamble accepts only integer `D972_B4_SAT_DEGREE`, `D972_B4_SAT_SHARD_START`, `D972_B4_SAT_SHARD_END`, and `D972_B4_SAT_MAX_WORD_LENGTH`; it rejects out-of-range values and verifies the pinned Python launcher SHA before `Exec`.
- Added `search/sat/run_d972_b4_sat_batch_v1.py`. It runs the canonical v2 runner sequentially over the inclusive shard range with fixed shard size `8`, validates the v2 input/artifact and 485/237-word planner counts, runs all source selftests, and builds Kissat/DRAT-trim at commits `8af8e56f...` / `2e3b2dc0...` below a temporary `/tmp` build root.
- Each shard receives a lightweight JSON summary under `ci/out/d972_b4_sat_batch_v1/`. SAT candidates, rejected SAT models, and unverified/error evidence retain the full runner directory. A finite UNSAT with `proof_verified=true` first retains DRAT output and file hashes, then removes only `problem.cnf`, `proof.drat`, `core.cnf`, and `proof.lrat`; this never upgrades UNSAT to B. The wrapper requires `D972_B4_SAT_BATCH_FINAL_MARKER` and rejects `UNKNOWN_BATCH_ERROR`.
- Batch selftest and input safety gate pass: `D972_B4_SAT_BATCH_SELFTEST_PASS`, `D972_B4_SAT_BATCH_SAFETY_GATE_PASS`. The Python launcher SHA pinned by the GAP wrapper is `233f88ab51527f9df8d9e026b626fc98920c8321e9ad1850a2fa7b89605e1fd0`. Local GAP could not launch because this Windows environment reports signal-pipe error 5; no GAP wrapper execution is claimed locally.

Additional parent-stage files for this launcher are `search/d972_b4_sat_batch_v1.g` and `search/sat/run_d972_b4_sat_batch_v1.py`; no existing workflow was modified.

Suggested existing `gap-run.yml` dispatch values: `script=search/d972_b4_sat_batch_v1.g`, with preamble `D972_B4_SAT_DEGREE:=8;;D972_B4_SAT_SHARD_START:=0;;D972_B4_SAT_SHARD_END:=29;;D972_B4_SAT_MAX_WORD_LENGTH:=40;;`, and `out_dir=ci/out`.

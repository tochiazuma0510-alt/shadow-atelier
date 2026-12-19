# Luna Task 554 — first relative grade engine v2

## Outcome

The grade-one producer and its standalone checker are implemented.  No real
`--prepare`, real character block, or real merge was run locally, as directed
after the bounded calibration.  Therefore no mathematical grade-one terminal
was reached and no Task554 certificate exists.

The implementation keeps the preregistered universe fixed:

```text
Q1                           PSL(2,8) x C2^2, order 2,016
Q2                           PSL(2,8) x (C3^3 semidirect C2^2), order 54,432
field / precision            F3 / degrees 0 and 1
literal seeds                registered 44
actors                       x, x^-1, y, y^-1, correlated across six tags
source grade-one layout      4 character blocks x 18,144
monomials                    3, coupled inside every character block
physical grade-one layout    one joint block of width 24,192
```

Task553's final `FIRST_RUNG_CHARACTER_BLOCKS_PASS_AFTER_REPAIR` gate was
present.  The v447 pure-word projector repair, v449 six-grade schedule repair,
and Task555 audit were incorporated and pinned.  The producer imports the old
Task542 producer only for its already accepted word, permutation, and Fox
primitives; it neither invokes nor copies its `run()`.

## Implemented producer contract

`search/d972_r07_a0_first_rung_grade1_v2.py` supplies exactly these modes:

```text
--prepare <state-dir>
--block <0..3> --state-dir <state-dir>
--merge <state-dir>
--all <state-dir>
--fixture
```

The production paths implement:

1. fail-closed input loading and exact manifest pins;
2. strict canonicalization of the frozen ancestry arrays
   `[seed_1_based, conjugator, coefficient]` by free reduction and F3
   collection;
3. exact section-left/kernel-right degree-zero/one evaluation, including PB3
   augmentation and normalized-exponent coordinates;
4. four legal pure-Q1 character projectors, with all three grade-one
   monomials kept coupled;
5. four complete paired lower closures, all 44 seed reductions, all four actor
   transitions of every lower pivot, paired lifted rows, and complete
   seed/transition defects;
6. four immutable coupled-defect packets and four queue-exhausted 18,144-wide
   grade closures;
7. lower-first aggregation of old lifted rows, all zero-lower connections,
   all coupled defect aggregates, and then the residual in one 24,192-wide
   physical fibre;
8. MEMBER terminal ancestry through a single reverse worklist and one final
   literal map, direct precision-one replay, and bounded degree-two replay;
9. NONMEMBER dual output only after all source closures and the physical fibre
   are exhausted;
10. atomic body-before-HEAD state sealing, parent/schema/dimension binding,
    immutable content-addressed blobs, and provisional merge resume through
    terminal finalization.

The packed echelon keeps pivot IDs in DAG insertion order but reduces by the
current leading coordinate through `lead_to_pivot`.  It therefore handles
non-monotone pivot leads without rescanning or sorting every pivot.  Its hot
path advances a byte cursor and finds only the first nonzero packed byte.

Resource failures are typed `UNKNOWN_RESOURCE`; incomplete or ambiguous
semantics fail closed.  Default caps are 900 seconds for prepare, 21,600
seconds for each block/merge process, and 8 GiB RSS.  Degree-two replay checks
the same terminal caps every 256 literal terms.

## Load-bearing v443 correction found during calibration

The initial staged actor implementation exposed a concrete violation of v443
(3.1).  The minimal frozen counterexample is:

```text
seed / conjugator             3 / [-2]
occurrence / component        tag 0 / component 0
raw prefix                    PSL index 1, parity (1,0), kernel (1,0,0), coeff 1
Y^-1 actor                    PSL index 4, parity (0,1), kernel (1,2,1)
fixed shift                   identity
product                       PSL index 14, parity (1,1), kernel (2,1,2)
observed coordinate           character (0,1), block 0, component 0,
                              monomial eta_1=(0,1), PSL index 14
required coefficient          chi_(0,1)(1,1) * 2 = 1 in F3
```

The direct affine product gave coefficient 1, while the original staged code
gave 2.  In the staged loop, an induced contribution 2 from source character
`(0,0)` was added to the destination `(0,1)`, then the destination's direct
contribution 2 overwrote it.  Formula (3.1) requires their linear sum
`2 + 2 = 1`.  The one erroneous direct-grade assignment was changed to an F3
addition in both independently written staged evaluators.  A fixed fixture
canary now checks the product data and coefficient 1.  The independent direct
affine `column` evaluator was not changed to imitate the producer.

After this repair, a complete bounded comparison of the frozen canonical
solution gave:

```text
canonical terms                         2,622
producer staged vs checker direct       all 24,192 coordinates equal
grade-one residual support              16,254
sample raw paired seed evaluations      5 / 5 equal
elapsed                                 56.5558935 s
largest sampled RSS in progress output  89,096,192 bytes (about 89.1 MB)
```

This is a calibration of the direct residual path, not a grade-one membership
terminal.

## Independent checker

`search/check_d972_r07_a0_first_rung_grade1_v2.py` does not import the
producer or a shared helper.  It pins the producer and all 18 inputs, rebuilds
PSL(2,8), the affine marked images, six substitutions, Fox rows, projectors,
and the physical target independently.

For MEMBER it checks the canonical accumulated literal list by a direct
precision-one affine replay.  For NONMEMBER it independently regenerates the
frozen 2,622-term residual, requires zero complete lower/PB3/exponent change,
replays every old character's 44 projected seeds and deterministic lower DAG,
checks each stored lower and paired lift row, replays all four transitions of
every old pivot, regenerates every seed/transition packet row, rechecks all
four new-grade closure transitions and packet reductions, reconstructs all
lower-first old connections, and finally checks dual annihilation and the
nonzero residual pairing.  Large packet rows are authenticated and compared
through mmap-backed packed rows rather than a second dense packet copy.

## Literal receipts

```text
frozen full_literal_terms shape          exact 3-element arrays
seed convention                          1..44 inclusive
raw terms                                3,936
raw compact-JSON SHA-256                 3b902c612b2297c1144743620ac578f62d2c19e1f61cb76dfcdd18028dc2dd9e
canonical terms                          2,622
canonical compact-JSON SHA-256           bda223b693d3b1b441c70b428288a1cc782f8a27aa82aaa300f6521c045b678c
```

## Commands and local results

All Python processes were run serially.  Temporary fixture state was created
by `TemporaryDirectory` outside the repository and removed automatically.

```powershell
$task554Cache = Join-Path $env:TEMP 'task554_pycache_final'
$env:PYTHONPYCACHEPREFIX = $task554Cache
python -B -m py_compile search/d972_r07_a0_first_rung_grade1_v2.py search/check_d972_r07_a0_first_rung_grade1_v2.py
python -B -u search/d972_r07_a0_first_rung_grade1_v2.py --fixture
python -B -u search/check_d972_r07_a0_first_rung_grade1_v2.py --fixture
```

The explicit compile completed in 0.314 s.  Its two generated Task554 bytecode
files were removed after the check; no Task554 bytecode is retained in the
repository.

Final producer fixture output:

```json
{"block_ranks":[1,1,1,1],"elapsed_seconds":0.3049712000065483,"fixture":"PASS","merge_sha256":"2bae41104defd0437861e7496c40b552f52b935041a923218954a195f681b9c5","nonmonotone_leads":[5,3],"packet_projector_ancestry":"PASS","physical_rank":4,"semantic_mutations_rejected":3,"terminal":"FIXTURE_MEMBER","v443_actor_accumulation":"PASS"}
```

Final checker fixture output (outer measured time 1.004 s in the immediately
preceding timed run):

```json
{"canonical_terms":2622,"fixture":"PASS","mutations_rejected":3,"pinned_inputs":18,"projectors":16,"raw_terms":3936,"v443_actor_accumulation":"PASS"}
```

The three reached-path semantic mutations were a malformed 1-based literal
seed, a state-parent mismatch, and a packet-content digest mismatch.  The
fixture also exercises a non-monotone lead pair `[5,3]`, all 16 character
orthogonality pairs, the packet projector ancestry identity, and the v443
actor accumulation counterexample.

No honest production rank, attempt count, block duration, merge duration, or
production peak RSS is available because the parent directed that real
prepare/blocks not be run.  Consequently the phase estimates remain the
explicit conservative caps above, pending independent audit/dispatch.  The
state manifests will record measured elapsed time and these peak owner terms
on a real run:

```text
prepare lower packed owners       sum_i rank_i * 1,514 bytes
prepare paired lift matrices      sum_i rank_i * 72,576 bytes
prepare four packed packets       4 * origin_count * 4,536 bytes
one character packed owner        rank_i * 4,536 bytes
merge packed lower owner          lower_rank * 2,017 bytes
merge paired lower-grade rows     lower_rank * 24,192 bytes
merge packed grade owner          grade_rank * 6,048 bytes
```

Terminal literal flattening is not cached once per pivot: only the selected
roots, a compact reverse worklist, and one final leaf map are live.

## Pinned inputs

Every entry below is checked byte-for-byte by both the producer and checker.

| input | bytes | SHA-256 |
|---|---:|---|
| `sol/proof_r07_a0_relative_fibre_echelon_lift_v441.md` | 11,696 | `5cb52ffd02d2cd5c89e08080931065123a7208f7d5a2878acddb5d9ac2958fbb` |
| `sol/sol_reply_544_audit_r07_a0_relative_fibre_echelon_v1.md` | 14,931 | `7875fa2641355c8d6d09248b23c9fa9c766f48db751d34b90826ab609b457eb3` |
| `sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md` | 8,710 | `afa91b6137f8321522cf97fa11502213bde45c7c4c325b3b2ad28e8f6e844de4` |
| `sol/sol_reply_548_audit_r07_a0_explicit_g9_two_rung_twisting_v1.md` | 14,448 | `bd1b0239e0410f2ab63abd30e7ff9a422528d141138cfeafc8ca3960da1cd834` |
| `sol/proof_r07_a0_affine_truncated_two_rung_engine_v443.md` | 10,291 | `80970217b415d7b764e399b5ce5892075b1f82f7f87f0c6199e9f6b0e404f24c` |
| `sol/proof_r07_filtered_transition_defect_closure_v444.md` | 9,953 | `705afdc595f21f64356b70469a8444708b8a8c8e6306c218e942863a560ef645` |
| `sol/sol_reply_550_audit_r07_a0_affine_engine_transition_defects_v1.md` | 20,221 | `329aa9b8c8b87e5672938cb70ab99dbf365b59a0e63468a3df58420ee26e4616` |
| `sol/proof_r07_first_rung_character_blocks_coupled_monomials_v446.md` | 9,262 | `389ceee1250b892ec4845753af23f4455e619e2d72782931645d8b8176764756` |
| `sol/sol_reply_553_audit_r07_a0_character_blocks_coupled_monomials_v1.md` | 16,864 | `9e06ae4022e6267846561b13fed2f64a73909ba0d3b68436173763cf6bdba1df` |
| `sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md` | 13,003 | `a088d27203e2064ac8240b813fd15e905ec82633b93b829e89b4a073f111256c` |
| `sol/sol_reply_547_audit_r07_a0_psl504_canonical_payload_v1.md` | 12,015 | `84029c2f64ac8a20f83d9680e2b105f6994db140c4062d8e5c8f99228f7ab32f` |
| `search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json` | 3,954,347 | `e55b7dfa5a0876054b05259f115266c0b2651431f1f2670efe85e9b34c94222b` |
| `search/d972_r07_a0_c2fourier_joint_floor_v1.py` | 26,235 | `6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba` |
| `scratchpad/a0_paper_words_v1.json` | 115,928 | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |
| `scratchpad/fuda1_a0_rmax_data.g` | 4,709 | `625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba` |
| `sol/proof_r07_first_rung_character_projector_word_repair_v447.md` | 4,415 | `3e4bb3e498beb2c44cf3e1f0786ad83c7691312674967877b766e3e61bb496c2` |
| `sol/proof_r07_first_rung_six_grade_index_repair_v449.md` | 1,408 | `0237572f8ee949cdac8129cb9a9dae8c833b00baee2647c0deed194449577ff9` |
| `sol/sol_reply_555_audit_r07_a0_six_grade_schedule_v1.md` | 14,309 | `8dcdfbb4825c65bff9698311b735e830c27d39f98405bcfb01af3411d97a2e45` |

## Output receipts and claim boundary

```text
search/d972_r07_a0_first_rung_grade1_v2.py
  bytes 114,922
  sha256 df3aea9f49f5f76cd52f10923a38f75072eb2fc9cd4808578259ee48c4129ee4

search/check_d972_r07_a0_first_rung_grade1_v2.py
  bytes 55,010
  sha256 a11824ff42602698219ccd130e1a03d1fd4dcdc76a3cbece4a9ed816e0ac050d

search/certs/d972_r07_a0_first_rung_grade1_v2.json
  ABSENT — no real merge terminal was run
```

All downstream claim flags emitted by the producer remain false.  The fixture
terminal is synthetic and is not a mathematical MEMBER result.

FIRST-GRADE ENGINE v2: IMPLEMENTED CANDIDATE; INDEPENDENT AUDIT REQUIRED

ORDER-2016 FLOOR: CROSS-CHECKED MEMBER INPUT

ORDER-54,432: NOT DECIDED UNLESS ALL SIX FIRST-RUNG GRADES PASS

FULL-Q0 / A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED

verified=false

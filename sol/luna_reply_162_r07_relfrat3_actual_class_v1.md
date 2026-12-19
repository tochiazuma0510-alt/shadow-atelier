# Luna reply 162: R07 actual class at the relative Frattini-3 edge v1

Date: 2026-08-26  
Role: Luna mechanical finite audit  
Grade: candidate; independent checker replayed the complete 27-point inverse diagnostic and seven mutations, but the slow independent 4096-order rebuild was not run locally  
Terminal:

```text
R07_RELFRAT3_TYPE_MISMATCH_STOP
```

This terminal rejects only inheritance of the old 20-letter q3/Fox data.  It does **not** reject the fresh frozen R07 branch.  The fresh branch remains `UNKNOWN`; no obstruction, fake, Ihara witness, arithmetic realization, cofinal statement, or all-972 statement is made.

## 1. Result

The frozen 616-letter R07 word was reconstructed exactly and compared with the old one-based row 37 / zero-based row 36 word in the pinned finite E3/E4 model.  The two words have the same coarse E3 value, but their complete E3 values first differ in the fine coordinate:

```text
R07: [0,0,0,0]
old: [0,0,0,1]
```

All five E4 cofaces also differ losslessly.  Therefore the old base-specific inverse tuple, Fox right-hand side, gradients, fixed B1 block, and target6 hashes cannot be inherited.

Two useful positive facts were nevertheless obtained.

1. The authenticated 27-element coarse q3 source fibre was scanned on both multiplication sides.  Index 2 aligns the E3 source value on either side, but no index aligns E3 and all five E4 cofaces simultaneously.
2. Separately, the canonical exponent-7 row times the same authenticated 27 correction records was tested as a compact inverse family for the R07 source endomorphism on E4.  The full passing set is uniquely `[1]`.  Its six inverse words and exact six-image cache key are serialized in the certificate.  All six ST and all six TS residual values are the E4 identity.

The second result is a sufficient finite E4 two-sided-inverse diagnostic, but the registered 27 family is not a necessary onto condition and is not the next relative-Frattini correction universe.

## 2. Reused frozen assets

The reports and proofs named in the task were read in full, including the corrected 157da/157dk source names, the v9/v10 4096-word boundary, the joint R07 p2/p3 receipts, v71/v72/v83, and the 157em target6 dual-column-generation report.  The following code/artifacts are pinned by byte count and SHA-256 in the new receipt.

| Asset | Bytes | SHA-256 | Use |
|---|---:|---|---|
| `ci/b345_157dp_artifacts_32171982444/d972_b345_q3_chief_v1.json` | 231570 | `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72` | authenticated q3 powers and 27 records |
| `search/d972_b345_relfrat3_wordexpr_memo_v9.py` | 392086 | `7dede323c3c52bc7cf7d99af6d542b3683823879a4bb3e340aca8ce53dcf196f` | candidate E3/E4 and dictionary reconstruction |
| `search/check_d972_b345_relfrat3_wordexpr_memo_v10.py` | 410844 | `264258dcb945401e3db10ecd4fedd7a8dd79a8d7b0f31dbc0cfbe643537eac2d` | frozen independent-checker boundary |
| `search/check_d972_b345_relfrat3_v1.py` | 52315 | `3d86240237229b250943c4795c24c32ac75af9229534c73d16bd838f6d6d0101` | independent finite E3/E4 checker backend |
| `search/d972_r07_p2_p3_joint_literal_producer_v1.g` | 20313 | `598ffdf8fb185e92209da5ac4c59f0d187381e3e22b1e916ab32676203dee3f5` | settled R07 p2/p3 receipt provenance |
| `crosscheck/check_d972_r07_p23_joint_literal_v1.py` | 32201 | `56f479bbb17b0a7aa756ce79ce02dcccab5236b67ea85f90a90830f97e389bc2` | settled R07 p2/p3 independent provenance |
| `search/d972_b345_target6_dual_colgen_v1.py` | 410757 | `8a3dd09811ec790b90f5f3d16890e9ef534a9fc0399597a0daa892605c58c8fc` | 157em retarget boundary audit |
| `search/check_d972_b345_target6_dual_colgen_v1.py` | 228980 | `08cee7be18128b1dcc1376012854a828695c19a97bd1495e4cb0d7f7ddea035e` | independent 157em change-boundary audit |

No existing asset was overwritten.  No git operation or GHA dispatch was performed.

## 3. Mandatory type audit

### 3.1 Base words

| Field | Frozen R07 | Old selected base |
|---|---|---|
| Construction/index | `w2*(w3^-1*w2)^8` | q3 row 37 one-based / 36 zero-based |
| Length | 616 | 20 |
| Signed-list SHA-256 | `3680e8bcbac37747467175454b082485b2ae296f1fb05244435d8f44979d4e90` | `b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d` |
| Free exponent sums `[x,y]` | `[108,-36]` | `[0,0]` |

This is only a literal finite branch word.  It is not identified with the projection of the abstract profinite word `F_07^C`.

### 3.2 Complete E3 value

The common coarse part decomposes as follows.

```text
PSL(2,8), degree 9: [1,2,3,4,5,6,7,8,9]
G9, degree 27:
[5,6,7,8,9,1,2,3,4,15,16,17,18,10,11,12,13,14,19,20,21,22,23,24,25,26,27]
```

The complete encoded E3 hashes and fine coordinates are:

| Base | Complete E3 SHA-256 | Fine coordinates |
|---|---|---|
| R07 | `cdc5bda46d5f16291134a5db371d0c8696fd01c963edb3edd547b82e4f2ee080` | `[0,0,0,0]` |
| old | `ffbc05b9476d5d06eecee34e2fc99b68f075f460714d2da93b885210bf6e68a4` | `[0,0,0,1]` |

Thus the G9 equality is a **coarse equality only**.  G36/K2 is not a factor of this legacy E3 model and no G9-to-G36 promotion is made.

### 3.3 Ordered five E4 cofaces

The frozen order is slots `[0,1,2,3,4] = [C,A,E,B,F]`.  The coarse permutation is equal between the two bases in each slot, but every complete value differs:

| Slot | R07 fine coordinates | Old fine coordinates | Lossless equal |
|---:|---|---|---|
| 0 | `[0,0,0,0,0,0,0,0,0,0]` | `[0,0,0,0,0,0,0,0,0,1]` | no |
| 1 | `[0,0,0,0,0,0,0,0,0,0]` | `[0,0,0,0,0,0,0,0,1,1]` | no |
| 2 | `[0,0,0,0,0,0,0,0,0,0]` | `[0,0,0,0,0,0,0,1,1,0]` | no |
| 3 | `[0,0,0,0,0,0,0,0,0,0]` | `[0,0,0,0,0,0,1,1,0,0]` | no |
| 4 | `[0,0,0,0,0,0,0,0,0,0]` | `[0,0,0,0,0,0,1,0,0,0]` | no |

The full permutations, fine vectors, and per-slot hashes are retained losslessly in the JSON certificate.

### 3.4 Hexagons, printed A.18, and marked factors

- Both literal m=0 hexagons are identity for both bases.
- Printed-order A.18 uses native product `F*E*C*B^-1*A^-1`; it is identity for both bases.
- A.18 identity does not identify the five coface tuples: the tuples differ slotwise as above.
- The settled R07-only joint replay is GHA run `32808165839`: G36 coordinates `[[4,0],[32,0],[0,0]]`, PSL(2,8) identity, and p2/p3 source plus five cofaces identity.
- That joint receipt did not evaluate the old 20-letter word.  Hence no old/R07 equality is inferred at G36, PSL, p2, or p3 from that receipt.

## 4. The two different 27-point audits

### 4.1 Coarse source-fibre reindex audit

All authenticated records 1 through 27 were evaluated directly.  Their E3 fine values agree with the artifact coordinates and are pairwise distinct.

| Test | Right multiplication | Left diagnostic |
|---|---|---|
| E3 source matches old base | `[2]` | `[2]` |
| E3 plus all five E4 cofaces match old base | `[]` | `[]` |

For index 2, equality by coface is `[false,false,false,true,false]` on both sides.  Its correction has coarse E4 identity only in slot 3, namely `[false,false,false,true,false]`.  This is why the fine-coordinate alignment alone cannot inherit the old E4/Fox data.

This audit is complete only for the old coarse q3 source fibre.  It is not a complete enumeration of `J_H/J_Phi` and cannot yield a relative-Frattini obstruction.

### 4.2 Fresh R07 normalized inverse diagnostic

The base source was fixed to `source_words_m0(R07_616)`.  For each authenticated correction index 1 through 27, the candidate was

```text
canonical exponent-7 row * correction[index]
```

and its six `source_words_m0(candidate)` words were constructed.  To avoid the legacy bounded-expanded-word cap while preserving the exact group calculation, the twelve residuals were evaluated directly in E4 as

```text
ST_i = eval(T_i; S_1,...,S_6) * x_i^-1
TS_i = eval(S_i; T_1,...,T_6) * x_i^-1.
```

The result is:

```text
tested_indices  = [1,...,27]
passing_indices = [1]
```

The selected exponent-7 candidate is

```text
[-1,-1,-1,-1,2,2,1,-2,-2,-2,1,1,2,-1,-2,-2,1,1,2,2]
```

with candidate SHA-256 `c503b2e9bbf395c26c2dac5841a5fb92a12f0a3b9e7345b228e21f4b987e6382`.  The six inverse-word lengths are `[1,41,101,41,161,61]`; the exact six-word list has SHA-256 `7d49ed8811f661031077b45d7fd6fab2eb21fdef308486367dc8981d0918879e`.  All twelve direct residual values are identity.

The exact R07 source cache information is serialized:

```text
base source-words SHA-256 = cf9f910328b36152f5c8ba3d94e7b706173457d66a726f0d21b6f7f56a3398b9
ordered six-E4-image cache-key SHA-256 = 59ae54aedb638b5cf69d76ba4d838c94a1c6412af89689f6709af4350e5ef0a2
all 27 candidate-evaluations SHA-256 = 2dbd7ed82e86ce446a0b20f130b94fb46f30477d1020a149f074b123cc0dc149
```

This makes the fresh inverse input available to a retyped 4096/target6 runner.  It does not by itself build the ordered arity-coface correction map or B1--B4.

Per Sol v88, this 27-point test is a compact sufficient positive diagnostic, not a necessary onto condition.  Even if its passing set had been empty, the correct result would have remained `UNKNOWN`.  The alternative exact onto certificate to implement in the next GHA-ready stage is:

1. the literal source tuple kills the 11 PB4 relators;
2. its projection generates Q4;
3. its image spans `Pi4[3]/Phi(Pi4[3])` over F3.

Here `E4 = Q4 x Pi4[3]` and `|Q4^ab|=32`; if all three gates pass, Goursat plus Burnside gives E4 generation and hence automorphism.  The Q4 generation computation was not run locally and remains `UNKNOWN`.

## 5. Registered 4096 dictionary and 157em boundary

The v9 registered dictionary was reconstructed only to authenticate its frozen order:

```text
count                       = 4096
candidate-order SHA-256     = 3410bbab776fbe1da267d3c3932bf63f9e09bdd02415ee82926619e312d7bbf5
seed count                  = 104
seed-manifest SHA-256       = e99602b0981251e4bb81ab0d2113791563bc9ec9df2a45828aea2880ec6d2f9e
parent provenance SHA-256   = 42de79c1a32121fb94ea63502232ac062e1dbda1847cd6589e6da45bf38b0b6c
```

It is only a positive semidecision dictionary.  Old run `32261068150` ended `B345_RELFRAT3_WORDEXPR_SEARCH_INCOMPLETE`, namely `unknown_not_obstruction`.  No R07 sparse/Fox scan was run here.

For the 157em target6 runner, the minimal old-base-dependent replacements are recorded losslessly in the receipt:

1. replace `old.FIXED_WORD` at the target6 word injection and regenerate all 109 target/gradient word data;
2. replace `old.replay_base_q3` by exact R07 replay;
3. inject the new index-1 inverse words and exact cache key from section 4.2;
4. recompute the raw source key, 31 source contexts, and occurrence identities;
5. rebuild fixed B1 and its dual from B0; do not reuse old B1 hashes;
6. rebuild target6 RHS, remainders, dual, parent manifest, and recovery map;
7. independently repeat these changes in the checker.

The generic B0 presentation/translation engine and dual/correlation transaction logic can be reused only after retyping.  The 157em 108-seed family is a registered positive family, not a full correction universe or full H3 universe.

## 6. Unbuilt actual-class data

The first E3/E4 mismatch invalidates old inheritance, while this task did not construct a new finite-derived/charming five-coface witness.  Consequently:

```text
actual residual beta                 UNBUILT
ordered arity-coface correction map  UNBUILT
B1 literal cocycle z_F               UNBUILT
B2 H-nulling cochain a_H             UNBUILT
B3 chain-level cyclic comparison     UNBUILT
B4 relative pair class               UNBUILT
```

The left-Fox presentation complex is not identified with the ordered arity-coface differential.  No dimension match is used as a substitute.

## 7. Independent checker and destructive tests

The checker imports no new producer helper and reconstructs R07, E3/E4, the five cofaces, both hexagons, A.18, both-side 27-source audit, and the fresh 27-point inverse audit through a separately written implementation.  The local bounded run rejected seven in-memory mutations at their intended gates:

1. A.18 inverse/sign;
2. coface order;
3. correction multiplication side;
4. coarse-fibre coordinate;
5. base signed-list hash;
6. settled p3 target value;
7. one fresh inverse ST residual truth value.

Local exact commands and markers were:

```powershell
python -B -m py_compile search/d972_r07_relfrat3_actual_class_v1.py search/check_d972_r07_relfrat3_actual_class_v1.py
python -u -B search/d972_r07_relfrat3_actual_class_v1.py --self-test
python -u -B search/check_d972_r07_relfrat3_actual_class_v1.py --self-test
python -u -B search/d972_r07_relfrat3_actual_class_v1.py --preflight --output search/certs/d972_r07_relfrat3_actual_class_preflight_v1_20260826.json
python -u -B search/check_d972_r07_relfrat3_actual_class_v1.py --receipt search/certs/d972_r07_relfrat3_actual_class_preflight_v1_20260826.json --fibre-only --mutations
```

```text
R07_RELFRAT3_ACTUAL_CLASS_V1_PRODUCER_PASS terminal=R07_RELFRAT3_TYPE_MISMATCH_STOP output=search/certs/d972_r07_relfrat3_actual_class_preflight_v1_20260826.json bytes=473404 sha256=2d23aababa215955699f3774205bbe8356b52a3067f4f8d052f84048a5bc7f3d
R07_RELFRAT3_ACTUAL_CLASS_V1_CHECKER_PASS terminal=R07_RELFRAT3_TYPE_MISMATCH_STOP mutations=7 dictionary_replayed=false receipt_sha256=2d23aababa215955699f3774205bbe8356b52a3067f4f8d052f84048a5bc7f3d
```

The slow independent 4096-order reconstruction was deliberately not completed locally.  Its GHA-ready single-process invocation is:

```powershell
python -u -B search/check_d972_r07_relfrat3_actual_class_v1.py --receipt search/certs/d972_r07_relfrat3_actual_class_preflight_v1_20260826.json --mutations
```

Use repository root as working directory, Python 3.13, one process, no GAP/NQ/network, a 20-minute timeout, and at least 4 GiB memory.  Expected success marker:

```text
R07_RELFRAT3_ACTUAL_CLASS_V1_CHECKER_PASS terminal=R07_RELFRAT3_TYPE_MISMATCH_STOP mutations=7 dictionary_replayed=true receipt_sha256=2d23aababa215955699f3774205bbe8356b52a3067f4f8d052f84048a5bc7f3d
```

Until that slow mode is run, the full receipt is not called cross-checked.  Nothing here is Lean-verified.

## 8. New files

| File | Bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_relfrat3_actual_class_v1.py` | 35980 | `e131fda73b6bbda69b6f6a4db805e4d7961c3396b496acf7da83a1ecb8bfead2` |
| `search/check_d972_r07_relfrat3_actual_class_v1.py` | 30775 | `536535791af70f411b91eb3876dfd69b2ce9a7086b35ce660d88a63120b59b40` |
| `search/certs/d972_r07_relfrat3_actual_class_preflight_v1_20260826.json` | 473404 | `2d23aababa215955699f3774205bbe8356b52a3067f4f8d052f84048a5bc7f3d` |
| `sol/luna_reply_162_r07_relfrat3_actual_class_v1.md` | this report | not self-hashed |


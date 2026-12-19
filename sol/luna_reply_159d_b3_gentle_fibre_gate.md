# Luna 便 159d — B3 gentle source census / GATE-2G 独立照合

## 0. 結論

`K=K^(36) intersection N_S4` を一つの named source とする全 reduction-fibre census は、producer 非共有の checker で **PASS / cross-checked** となった。

- terminal token: `B3_SURVIVES_IN_NAMED_K`
- `CLAIM-COVER-1`: independent checker closed
- source `GT(K)`: 1,944 rows、重複なし、全行を reduction
- target `GT(M)`: 972 rows、重複なし、全 target を会計
- fibre histogram: `{2: 972}`、従って named `K` では空 fibre はない
- current gate の first missing datum: `NONE_FOR_GATE_2G_NAMED_K36_CENSUS`
- Lean 証明ではないため `verified=false`

これは **一つの finite K における survival** だけである。B3-証人型、genuine、B4 outcome、全 refinement survival は主張しない。

## 1. 常置 binding

```text
FRAME=B3_GENTLE
TARGET_OBJECT=M=K^(9) intersection N_S4
SOURCE_OBJECT=K=K^(36) intersection N_S4
PREDICATE=full Def.3.1/3.6/3.7 on all GT(K), obtained by the explicit split-roof equivalence; no settled-only filter
FIBRE_DEFINITION=R_(K,M)^(-1)(x) using direct coordinate reduction (3.60) on every one of the 1944 GT(K) rows
TERMINAL_SCOPE=one named finite K only; no B3-witness, genuine, B4, or all-refinement claim
BRIDGE_DIGEST=f78cc8b6ba8792f2b5649e9fcb32d35817af62444b09dd1790196763372401f8
```

## 2. source typing と split roof

独立 checker は `r^a s^e`（書かれた順に積を取る）で `G36` と `G9` を再生成し、GF(8)=GF(2)[t]/(t^3+t+1) の 2x2 行列から PSL(2,8) を再生成した。PSL 側は 9 共役類を全列挙し、8 個の非自明共役類の各 normal closure が全 504 元になることを確認した。

| datum | source K36 roof | target K9 roof |
|---|---:|---:|
| dihedral marked image | `|G36|=23,328` | `|G9|=2,916` |
| derived subgroup | 1,458 | 729 |
| PSL factor | 504、simple/perfect | 504、simple/perfect |
| joint marked quotient | 11,757,312 | 1,469,664 |
| central/order coordinate | `K_ord=36` | `M_ord=18` |
| raw Cartesian universe | 423,263,232 | 26,453,952 |

`G36,G9 <= D_n^3` は solvable、PSL(2,8) は nonabelian simple/perfect なので、両者は非自明 common quotient を持たない。各 component projection が onto の subdirect image に Goursat を適用して、source と target の双方で full direct product を得る。`G36 -> G9` は座標 reduction で onto。紙の包含則 `9 | lcm(36,2)=36` と合わせて `K<=M`、normality/finite index、marked reduction を閉じた。F2 quotient order 比は `11,757,312 / 1,469,664 = 8` なので真の F2 refinement であり、center-only ではない。

component membership は frozen public certificate と既存 independent component verdict を pin し、その全 row の word/triple、unit、commutator、hexagon/onto count を再照合した。producer source と search-side helper の意味内容は読まず、import もしていない。

## 3. raw universe、全 GT、reduction

source の raw universe は明示 423,263,232 件を途中停止なしで逐一 loop する代わりに、exact split-roof predicate factorization で全件を会計した。

```text
36 * 23,328 * 504 = 423,263,232 raw members
34,992 * 504      = 17,635,968 charming candidates
216 K36 GT rows * compatible 9 NS4 rows = 1,944 GT(K) rows

18 * 2,916 * 504  = 26,453,952 target raw members
108 K9 GT rows * compatible 9 NS4 rows  = 972 GT(M) rows
```

NS4 membership は `certificates/S4.v2.json` の full 3,024-row `generation_detail` から `pass` 54 行を取った。別の settled receipt の 54 行と ordered `(m,f_word)` が一致すること、および row hash の較正だけを確認したので、`settled=true` は membership filter に使っていない。

各 K36 row の `(m mod 18, f mod G9)` を独自に評価して K9 row に一意に引き、PSL row は identity reduction とした。216 K36 rows は各 K9 row にちょうど 2 本ずつ落ち、全 1,944 source rows の (3.60) reduction が 972 targets をそれぞれ 2 本で被覆した。

| digest | SHA256 |
|---|---|
| source universe | `c20ed4068a92b94ad2f6e462b02a5c3340ef0c6e1dae88332db3daf11d49a798` |
| source roster | `7b3cf3432c95e93580ef0096d734b00d1554800b1850b047096b5c60afaaa9f5` |
| target roster | `6dfac1f00a9d82150d018bf273f6dad47700b283ef0d51dbce2b6de9213d0962` |
| reduction pairs | `fe664e2b5900292a83b421b286406e4a055eaaf731390654ec85df4b273bdd24` |
| full fibre vector | `9c118db9cc2ce808ca1901f7eead515e94d35ef4e1d3067d456b387d281b2ada` |
| source split-roof proof | `f2c05699877ccf8f0743dcd23353b4d9d65550ae950aa79b6c291259f200018b` |
| target split-roof proof | `2eac0474992de5a2fa05bc91d6ab0cf194175262b5df254e169140b7d1faea25` |

## 4. GATE-2G candidate census（全 11 行）

checker は各行に typing (a)、strict F2 (b)、all-GT cost (c)、calibration (d)、first missing datum があること、および calibration が frozen input pin と byte-for-byte 同じ object であることを確認した。

| candidate | typing / strictness | all-GT cost | 判定・first missing datum |
|---|---|---:|---|
| `K_Q=M intersection N_Q` (Q8) | paper B3-normal fixture、ratio 2 は conditional | raw 105,815,808 conditional | 非実行。`JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE` |
| `K^(18) intersection N_S4=M` | fully typed だが strict=false | raw 26,453,952 / GT 972 | `STRICT_F2_REFINEMENT_FALSE` |
| `K^(36) intersection N_S4` | B3-normal、K<=M、finite、strict ratio 8 | raw 423,263,232 / GT 1,944 | **唯一の executable source、独立照合済み** |
| `K^(27)=K^(54) intersection N_S4` | paper-level conditional ratio 27 | raw 2,142,770,112 conditional | `VERSIONED_K27_COMPONENT_CERTIFICATE` |
| general `K^(n) intersection N_S4` | family typing、n=18 duplicate を除けば strict | `lcm(n,2)*|G_n|*504` | `FIXED_FINITE_N_ROSTER_AND_COMPONENT_CERTIFICATES_BEYOND_N36` |
| direct-20 center-only | strict=false | 972/972 positive calibration only | `STRICT_F2_REFINEMENT_FALSE` |
| direct-20 true-F2 upgrade | typed source なし | unknown | `TYPED_B3_EXTENSION_AND_MARKED_KERNEL` |
| `M4/C_M` induced source | ratio 81 は static candidate | raw lower bound 2,142,770,112 | `EXACT_M4_B0_IMAGE_AND_KERNEL_INDEX` |
| LINS B3-normal nodes <=2000 | bounded 4,265 nodes、global exhaustion でない | survivor ごと unknown | `ALL_4265_NODE_MARKED_EXPORT_AND_M_F2_STRICTNESS_FILTER` |
| chief/Frattini extensions | design only | unknown | `NAMED_MARKED_KERNEL_AND_ALL_GT_COST` |
| verbal/Zassenhaus/census83/ENT intersections | cell ごと unknown | unknown | `FIXED_MARKED_B3_SOURCE_CELL` |

従って、smallest known raw strict refinement は conditional Q8 source、**cheapest executable split roof は K36 source** である。C-13、A-v3 relabel、center-only direct20、bounded LINS を source closure に偽装していない。

## 5. controls / mutants

必須 8 controls はすべて通過した。

- `sigma1/sigma2` swap: 212 K36 rows mismatch で拒否
- inverse convention: 192 rows mismatch で拒否
- word multiplication order reversal: 180 rows mismatch で拒否
- paper-m/artifact shift: 1,944 rowsすべての compatibility を変更するので拒否
- charming unit drop: `m=1`, `gcd(3,36)!=1` fixture で拒否
- charming commutator drop: reflection parity 非零の `x` fixture で拒否
- onto/charming confusion: `charming=true, onto=false` fixture を拒否
- representative change: `x^36=1` を word に追加しても K36 value と K9 reduction が不変

追加で source omission、duplicate、target-key flip、reduction-key flip、settled-membership mix、および B3-normal/K<=M/finite/strictness の 4 type-pin break をすべて拒否した。positive controls は `S0001 -> T0001`（identity）と `S0019 -> T0055`（finite nonidentity）。後者を arithmetic と型付けする map は別 IDX3 pin のまま `UNKNOWN` である。

## 6. mandatory pins と IDX3 分離

superseding receipt/manifest は 28 frozen files を全て bytes/SHA256 一致で固定した。最初の版で欠けていた terminology、direct20 の二 checker、および四つの inner digest は修復後 bundle で receipt/manifest 同一になった。checker は古い transient PASS verdict を破棄してから superseding files だけを再走した。

IDX3 は promotion に消費していない。

1. M isolation: open (`DEDICATED_M_ISOLATION_RECEIPT`)
2. 972 base/cache bijection: open (`INDEPENDENT_972_BASE_REPLAY_AND_CACHE_BIJECTION`)
3. arithmetic 324: open (`TYPED_ORDER_324_ARITHMETIC_SUBGROUP_RECEIPT`)
4. index 3: conditional 972/324 only、open
5. typed arithmetic map: **STOP**

従って `B3_ALL_648_FAKE` への promotion は行わない。

## 7. artifacts

| artifact | bytes | SHA256 |
|---|---:|---|
| superseding producer receipt | 887,124 | `c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2` |
| superseding manifest | 8,003 | `0603ac227074ae1ad1405baadd32d3a38c0517fe84deeadfc165490650b95b84` |
| independent checker `crosscheck/check_b3_gate2g_source_census_v1.py` | 48,376 | `22857cc4492785f72c5fe2966cbc7cfca53ffab2694f216336b88cca133a2625` |
| independent verdict `crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json` | 4,931 | `e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e` |

producer source は manifest metadata（SHA `b7cc34c9b6236009a7f202baa3382d3ebf1e0e2d159b5106921e85d81e41c3f6`）としてのみ受領し、checker author はその内容を開かず import もしなかった。

## 8. commands / runtime / exit

主再現 command:

```powershell
python -B crosscheck/check_b3_gate2g_source_census_v1.py --receipt search/certs/b3_gentle_source_census_preflight_v1_20260823.json --manifest search/certs/b3_gentle_source_census_execution_manifest_v1_20260823.json --output crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json
```

| run | receipt state | elapsed | exit | result |
|---|---|---:|---:|---|
| convention canary | superseded 83384e7b receipt | 1.951 s | 1 | `NS4 3024-row raw census has a duplicate`; triangle conventionを fail-closed 修正 |
| corrected computational replay | superseded receipt | 2.231 s | 0 | arithmetic/roster PASS、ただし mandatory-pin omission 発見後に verdict を破棄 |
| superseding replay #1 | current c3007713 receipt | 2.299 s | 0 | PASS |
| superseding replay #2 | current c3007713 receipt | 2.374 s | 0 | PASS、stdout digest #1 と同一 |
| frozen verdict run | current c3007713 receipt | 2.461 s | 0 | PASS、verdict 作成 |
| frozen determinism rerun | current c3007713 receipt | 2.321 s | 0 | PASS、verdict SHA unchanged |
| final inner-label hardening rerun | current c3007713 receipt | 2.308 s | 0 | PASS、verdict SHA unchanged |

read-only diagnostics は `Get-Content`（full mail/task/corpus）、`Get-Item`、`Get-FileHash -Algorithm SHA256`、`rg`、small inline Python JSON/group-convention probes、`git status --porcelain=v1` を使用した。GAP、GHA、workflow dispatch、git commit/push、es7ops は使用していない。

## 9. git status

共有 worktree は作業開始前から大幅に dirty で、返信作成後の最終監査時 `git status --porcelain=v1` は 1,424 entries だった。既存・他 agent の変更へは触れていない。本 checker lane の新規ファイルは次の 3 つだけである。

```text
?? crosscheck/check_b3_gate2g_source_census_v1.py
?? crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json
?? sol/luna_reply_159d_b3_gentle_fibre_gate.md
```

workflow file の変更、commit、push、GHA dispatch、es7ops action は 0。

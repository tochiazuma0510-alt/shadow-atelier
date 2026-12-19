# Luna 返書 159c — C_M 全 fibre pentagon フィルタ

日付: 2026-08-23  
FRAME: `B4_PROPER_CM`  
DIR: `NECESSARY_FILTER_ONLY`  
CAMPAIGN_STATUS: `MEASURED_CROSS_CHECKED_NOT_VERIFIED`

## 0. 結論

v1 static preflight は予定どおり fail closed した。その exact first missing datum は

```text
CONCRETE_LOSSLESS_F2_WORD_SECTION_FOR_ALL_81_C9_SQUARED_CLASSES
```

であり、v1 から pass/fail token は出していない。

その後の v2 full receipt を、producer source/helper を開かず import せずに、独立 checker で全件再演した。972 rows × 81 fibre classes = **78,732 candidates** を early stop なしで評価し、producer と checker は次で一致した。

- pentagon-pass candidate: 972
- pentagon-fail candidate: 77,760
- pass-exists row: 972/972（各 row でちょうど 1 candidate）
- full-fibre absence row: 0/972
- `CLAIM-COVER-1 = true`
- terminal token: **`CM_FILTER_BLIND_ON_972`**

従って本結果は有限計算として **cross-checked**。Lean 証明はないため **verified ではない**。

## 1. 著者分離と監査境界

独立 checker は `crosscheck/check_d972_cm_full_fibre_v1.py`。次を checker 内で独自実装した。

- free-word reduction / inversion / substitution
- GAP と同じ right-action permutation multiplication: `i^(a*b)=(i^a)^b`
- Artin action と Fadell–Neuwirth 型 PB3/PB4 relator 再構成
- four deletions と five cofaces
- marked `Q4` の four-deletion block 再構成
- paper (2.20) の ordered pentagon residual
- 81 語 section、972 rows、全 78,732 residual の再計算
- coverage/digest/positive/destructive controls

checker が読んだ producer 側データは versioned receipt と execution manifest のみ。manifest 内の `producer` 欄は metadata として存在確認しただけで、producer source の open/import/hash 再測定はしていない。search-side helper も import/共有していない。旧 A-type v3 は negative comparator の pin に限り、pentagon oracle には一度も使っていない。

## 2. v1 fail-closed preflight

v1 の bounded receipt は次を独立再演できた。

- `C_M_ord = 18`, `M_ord = 18`（18 を仮定せず permutation orders から測定）
- source F2 image order = 119,042,784
- target F2 image order = 1,469,664
- ratio = 81
- PB3 relators 2、PB4 relators 11、marked deletion blocks 24
- twenty composites = 20（identity rows 8、cyclic-or-zero rows 12）
- `Q4=PB4/C_M` は pinned PB3/M model に相対的に閉じた

しかし concrete lossless 81-word section、pentagon execution、`CLAIM-COVER-1` は欠けていた。従って v1 判定は `PASS_FAIL_CLOSED` / `UNKNOWN_INCOMPLETE_FIBRE` であり、27 correction records を full C_M fibre と札替えしていない。

v1 artifacts:

| path | bytes | SHA256 |
|---|---:|---|
| `search/certs/d972_cm_fibre_static_preflight_v1_20260823.json` | 13,386 | `77b4db9717590c2dcd47da8acca64bd8513d3b5ac5106c0fa2d6019b03ec024b` |
| `search/certs/d972_cm_fibre_execution_manifest_v1_20260823.json` | 3,542 | `648484f5a7b1140ad69cc351489a7068f48aa6589147d784a8014a26d11bf19b` |

## 3. v2 fibre 完全性

独立 checker は abstract ratio 81 だけで完全性を受理せず、receipt の concrete section を語から再構成した。

1. pinned q3 correction records の zero-based indices 9 と 3 から generator words `u,v` を取り、free reduction、word digest、Q0-identity、指数和を再演。
2. `epsilon/2 mod 9` 行列は `[[5,0],[6,2]]`、integer determinant 10、mod-9 determinant 1。
3. `u^a v^b` (`0 <= a,b < 9`) を毎回 free-reduce し、81 語全部を receipt と byte-semantic に比較。
4. 81 語はすべて Q0-identity、free-reduced、word-unique、`(epsilon/2 mod 9)`-unique。
5. five-coface source image も 81 個すべて distinct。source/target order ratio 81 と合わせ、欠落・重複のない full fibre section を閉じた。

結果:

- concrete class count = 81
- class roster SHA256 = `8c786b9a8ac2adebbda5cc13af1bab3166a4a059c723cdb490f98179fb2f87e4`
- `u` word SHA256 = `1d07f1a8251d7171586dca422cd1249b1ae62e26d533419618cc297a71b301de`
- `v` word SHA256 = `92a51dce182e430f67e26eeef26e34577664c5a8aba6b2ae1f0e193a6a339043`
- canonical target m1 classes = `[0,2,3,5,6,8,9,11,12,14,15,17]`
- `C_M_ord=M_ord=18` なので各 target に source m1 class は 1 個

## 4. Q4-only pentagon と residual 向きの裁定

paper PDF p.13 の (2.20) を

```text
phi_234(f) phi_1,23,4(f) phi_123(f)
  = phi_1,2,34(f) phi_12,3,4(f)
```

として使った。receipt の zero-based coface slots は

```text
[phi_234, phi_12,3,4, phi_1,23,4, phi_1,2,34, phi_123]
```

である。right action の canonical certificate residual は **RHS^-1 * LHS**、すなわち ordered slots

```text
[1^-1, 3^-1, 0, 2, 4]
```

と裁定した。`LHS*RHS^-1` も identity predicate 自体は同値だが residual permutation/digest は異なるため、pass bit だけで黙って比較していない。checker は receipt の canonical `RHS^-1*LHS` を独立に再現し、全 residual digest を一致させた。

対象因子は一貫して **`Q4_ONLY`**、`Pi4_used=false`。q3 pinned formula-object digest は `b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef`。checker 独自の paper/order/Q4-only manifest digest は `f4ac3ff1b63fd83b8eed3dff74b26dd8b94751aa224a322e893cf23aac4ac5fc`。

`Q4=PB4/C_M` は pinned semantic M に相対的な主張としてのみ受理した。checker は four deletion models、PB3/PB4 relators、24 marked blocks、Q0/Q4 marked permutationsを独立再構成して閉じた。producer receipt の binding commitment は `715511307f3af83af68e87bfe81d62c8db9b76ecdd6307cfde720b5ce00f0dd9`、checker 独自の richer binding manifest digest は `71b598f2e39fb0ddb8f7f35b46c5e07c344b82d40b5170e3e2dc5a8cdeadf0c8`。

## 5. CLAIM-COVER-1 と full replay

各 receipt row について、frozen word artifact の `(m,key,source_word)` と exact match を取り、81 candidate wordsを

```text
free_reduce(source_word || right_section_word)
```

で再構成した。candidate word length/digest、five images、ordered residual permutation/digest、pass bit、row roster digest、pass class ID を全件比較した。

一致した aggregate commitments:

| commitment | SHA256 |
|---|---|
| 972-key target digest | `9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62` |
| candidate roster | `7c0e497b3f08133fb43b1acd51dca6abc557038b2f62bfd442f10fce7404df95` |
| pentagon residual roster | `c99f8ed5329a49dc9b4af64c17777c5a640b2ff36b228717e2e759162fabc18e` |
| pass matrix | `b8ee949edafbf275bcd10ddfe977d3c6d154e093dbe5e3a158aa3221e4ad006e` |
| producer universe commitment | `d47e2a171f040ba05921e7a7fa5f4ce690f281f11a2abda4f3eaa4d87696b7c8` |
| checker explicit-universe digest | `3ecf458b49ac934c6fd934ac9c300f4266e904427ec87104d4eee4dfd9833073` |

checker explicit universe は 972 key IDs、row m1 ledger、section class IDs 1..81、78,732 candidate count、`Q4_ONLY`、ordered defect slots を明文で束縛する。manifest は full receipt の exact bytes/SHA も束縛する。

## 6. controls

次を独立再演し、すべて reject/accept 期待値と一致した。

- identity word positive canary
- noncommutative factor-order reversal（canonical residual と reversed residual の digest 差まで照合）
- coface drop slot 4 / positive coface slots 0,2 swap
- deletion block shift: 20 composites 中 17 mismatch
- generator shift: 20 composites 中 20 mismatch
- q3 correction zero/one-based shift
- `Q4_ONLY` を `Q4_PLUS_Pi4[3]` にする mutant
- 81 fibre からの一候補 drop / duplicate
- source/candidate/residual digest flip
- missing `CLAIM-COVER-1`
- unsupported terminal token (`FAKE_GT_SHADOW`)
- receipt/manifest bytes・SHA mismatch
- 5 件の direct word-to-five-images-to-residual replay

`sol/sol_reply_143_typedfiber.md`（26,281 bytes, SHA256 `ef6490f286b82ade2ee5995a00a857dd92fbca6f5e136c79f855d81adab7da3a`）の `TYPED-FIBER-ALLPASS-143` は coordinate-level positive comparator としてのみ再演し、予測 972 rows と観測 972 rows が一致した。`GT(M)` genuineness theorem としては受理していない。

## 7. artifacts と再現

| path | bytes | SHA256 |
|---|---:|---|
| `search/certs/d972_cm_fibre_full_v2_20260823.json` | 28,778,931 | `07c9dcc6732925b5dbaecbe17a00697dba7eb4e32314e989d80a24ca537d45dc` |
| `search/certs/d972_cm_fibre_execution_manifest_v2_20260823.json` | 1,268 | `ac6671a40dd82a52ffb7778226bdc96fabde072e82d778dd154f8b53f4bf24a7` |
| `crosscheck/check_d972_cm_full_fibre_v1.py` | 85,313 | `61b5b03d50232a4439fd50948a1e9edf7850d3ca936a056dc8676b42ce5fe00d` |
| `crosscheck/verdicts/d972_cm_full_fibre_crosscheck_v1_20260823.json` | 36,890 | `98c83652db1cfb203a1add1799d14a6d5c714152557f253c1937a9294e4d95f8` |

再現コマンド:

```powershell
python crosscheck/check_d972_cm_full_fibre_v1.py --require-full
```

最終再実行環境は Python 3.13.14 / SymPy 1.14.0、wall time 41.943454 s、exit code 0。checker は同じ実行で v1 static preflight を先に監査してから v2 full replay を行う。

主要 frozen inputs:

| path | bytes | SHA256 |
|---|---:|---|
| `ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json` | 231,570 | `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72` |
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176,474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `search/certs/d972_b4_marity_reduction_maps_v1.json` | 1,153 | `6bab29852ec35210abe7bfc46e68c5457abc76653af3778921a71be8256dbfc2` |
| `search/d972_semantic_m_manifest_v1.json` | 1,174 | `7cbceac3353d266c31e4b9c986231143bd8a576c3e8120f84afb9307f9042f8a` |
| `papers/2008.00066-what-are-gt-shadows.pdf` | 602,485 | `c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33` |

git commit/push、workflow dispatch/GHA、es7ops は実行していない。

## 8. token、(B) 発火、非昇格

全 972 rows が full-fibre pass-exists だったため、認可便 159e §5 の明示条件どおり **`CM_FILTER_BLIND_ON_972` が成立し、(B) を発火する**。これは「C_M coordinate filter が 972 candidates を識別しない」という測定結果であり、(B) 側は事前登録した下界・値非流用の規律を維持して開始すべきである。

一方、本結果から次への昇格・自動移植は禁止する。

- `FAKE_GT_SHADOW`, `GENUINE`, `SURVIVES_DEF_3_12`
- typed target `N` の存在、`GT(M)` genuineness、Definition 3.12 survival
- M^[4] roof、972/648/162/18/8+10、P-972-2、T33-L2
- absolute nonexistence

経路 N は前提 P を使わない (A) 不可能性の fallback として裁定 1609 で棚置きされている。本便は fallback 到達ではなく、事前登録済みの **blind-filter → (B)** 分岐に到達したため、経路 N を unshelve しない。

最終語彙は `CM_FILTER_BLIND_ON_972` / `MEASURED_CROSS_CHECKED_NOT_VERIFIED` に止める。

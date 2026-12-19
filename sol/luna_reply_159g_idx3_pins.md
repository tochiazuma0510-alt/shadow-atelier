# 便 159g IDX3 five-pin inventory / finite closure report

日付: 2026-08-23  
担当: Luna (`/root/idx3_pins`)  
入力: `ops/inbox_codex/sol_task_159g_ladder_priorities.txt` 全節、`sol/sol_reply_159_iv.md` §§11.4, 13.6、および下記 pinned artifacts。

## 0. 終端回答

IDX3 の five-pin conjunction は **まだ偽**であり、`B3_ALL_648_FAKE` は昇格できない。今回、算術/Galois 入力を一切仮定せず束ねられたのは pin 1 と pin 2 だけである。

| pin | 今回の厳密な状態 | first missing datum / 境界 |
|---|---|---|
| 1. `M` isolated | **READY_FOR_SOL_ACCEPTANCE** | 有限データ bundle は完備。残るのは Sol が pinned な Thm. 4.3 と初等 intersection proof を受理する裁定だけ。算術 324 に非依存。 |
| 2. 972 base | **CLOSED_CROSS_CHECKED** | 無し。新 split-roof 972 roster と旧 canonical cache の全単射、全旧 word replay、一意性、代表元非依存を独立再構成した。 |
| 3. typed `A_ar`, 324 | **OPEN** | 同じ 972-key universe 内の **完全 324 canonical-key list**、生成元/積/逆元/単位元による closure、exact order 324、`A_cand <= X` の inclusion receipt が最初の有限 datum。ただし pin 5 が閉じるまで名称は `A_cand` に留め、`A_ar` と呼べない。 |
| 4. index 3 / inclusion | **OPEN, CONDITIONAL** | `|X|=972` は閉じたが、typed `|A_ar|=324` と `A_ar <= P <= X` が未閉鎖。`972/324=3` はその二前件後の算術にすぎず、972/3 から 324 を逆算してはいけない。 |
| 5. `a_M=PR_M o Ih` | **OPEN** | 共通有限 Galois quotient の marked generators/actions を K9/NS4/D972 canonical keys へ送る typed homomorphism、正確な image、かつ `row in image <=> row in 324-list` の両方向 witness が無い。 |

したがって、今回の閉鎖台帳は **pin 2 = cross-checked、pin 1 = Sol が今受理可能、pins 3/4/5 = open** である。648 は生成も主張もしていない。

## 1. 新しい独立 checker / receipt

- checker: `crosscheck/check_idx3_pins12_v1.py`
- receipt: `crosscheck/verdicts/idx3_pins12_crosscheck_v1_20260823.json`
- schema: `idx3-pins12-independent-crosscheck/v1`
- producer、既存 checker、既存 helper の import: **0**
- receipt top-level: `status=PASS`, `verified=false`
- 明示 nonimplications: no 324 list, no typed arithmetic map, no arithmetic row membership, no 648 promotion, no genuine/fake conclusion。

checker は pinned input の bytes/SHA-256 を先に照合し、GF(8)、permutation composition、`G_9 <= D_9^3`、compact direct product、signed-word evaluator、canonical D9 coordinates を独立実装した。既存 checker は import せず、その output も pin として読むだけである。

## 2. Pin 2 — 972 base の独立閉鎖

### 2.1 再構成した写像

K9 の 108 shadows と settled NS4 の 54 rows から

```text
m(K9) mod 9 = m(NS4) mod 9
```

を満たす component pair を全列挙し、各 row を

```text
(m mod 18, K9 の D9^3 canonical triple, NS4 の PSL(2,8) permutation)
```

へ送った。歴史的 `f_word` convention は BFS の `nv=g*cur` に対応する **prepend** である。

結果:

- compatible component pairs = 972、重複なし。
- new product canonical keys = 972、重複なし。
- old archived canonical keys = 972、重複なし。
- set equality = exact (`new-old=0`, `old-new=0`)。
- target-to-archived-row map = 972 対 972 の全単射。
- old/new sorted key-set digest = `32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`。
- target-to-archived-row bijection digest = `1170445841bcb65ce566844d079411afba5f34fa8f382de45edf40a9ecd820dc`。

### 2.2 代表元独立性と falsifiers

canonical key は word 文字列ではなく、その compact group element の評価値から算出する。従って同じ群元を表す二語は定義上同じ key に落ちる。機械側でも:

- archived 972 words を全 replayし、各 supplied key と一致。
- 全 972 rows で `w x x^-1` が不変。
- 全 972 rows で `w x^18` が不変。K9 component の `x` は order 18 であり、`x^9` を relator とする初期 control は checker 自身が拒否したため、正しい `x^18` に直した。
- word orientation を自然順（append）へ故意に反転すると old set との intersection は 108 のみ、**864/972 mismatch**。これを reject。
- 先頭 word に非自明 `x` を付加する tamper も reject。

これは算術 row binding を一切使わず、pin 2 だけを閉じる。そのため pin 3/5 との循環はない。

## 3. Pin 1 — isolation bundle

receipt に次を一束で固定した。

1. K9: 108 finite-shadow rows、既存 independent verdict は `all_pass=true`, `cross_checked=true`。isolated 性の数学入力は pinned PDF の Thm. 4.3。
2. NS4: `|PB3/N_S4|=504`, B3 candidate 3024、全 54 shadows で well-defined、kernel size 1、settled 54/54。H1 receipt は source matrices と `(x,y)` の literal window identity も真とする。
3. intersection: isolated `K^(9)` と isolated `N_S4` から `M=K^(9) cap N_S4` isolated。`docs/notes/d972_h1_adjudication_v1.md` §2 の proof は reduction、kernel inverse image、有限交叉だけを使い、IDX3、`Xi`、算術 324、972/324 を使わない。

Luna checker が機械的に断言したのは finite inputs と bundle 完備性までで、PDF theorem/intersection proof の最終数学裁定は Sol に残した。この境界のため status は `READY_FOR_SOL_ACCEPTANCE` であって `verified` ではない。Sol が上記二数学入力を受理すれば pin 1 は直ちに close できる。

## 4. Pins 3 and 5 — fail-closed inventory

### 4.1 現在あるもの

`search/certs/a_ar_membership_audit_v1_20260816.json` は明示的に

```text
typed_arithmetic_map_present = false
complete_A_ar_list_present = false
outside_A_ar_witness_present = false
status = BLOCKED_UNKNOWN
```

を固定している。記録された missing morphism は

```text
a_M = PR_M o Ih : G_Q -> GT(M), with its marking,
image subgroup A_ar, and a complete row-level membership witness
```

である。また、compatible `rho9` / `rhoS4`、common-field/compositum bridge、lossless row bridge も欠ける。repo-wide inventory でもこの陰性 receipt を更新する typed map/list は見つからず、期待されていた `search/certs/d972_b4_word_key_artifact_v2.json` は存在しない。

`escape28` の 324 rows は lift target / obstruction campaign の対象であり、`G_Q` の像として typed された `A_ar` list ではない。同様に semantic manifest の `arithmetic_count=324` や field-degree formula は、canonical D972 row membership、subgroup closure、または Galois-to-key map を与えない。従って 324 をそこから昇格しなかった。

### 4.2 循環しない閉鎖 bundle の最小設計

二つの receipt を分離する必要がある。

**Finite subgroup receipt (`A_cand`)**

- 同じ pin-2 canonical-key schema で exactly 324 keys。
- list digest、identity、inverse、all products（または生成元からの完全 BFS と equality）、no duplicates。
- `A_cand <= X_972` の row-by-row inclusion。
- この段階では arithmetic という語を付けない。

**Arithmetic bridge receipt**

- source を `G_Q` から factoring する具体的有限 Galois quotient（例えば compatible `Gal(L9_full F/Q)`）として型付け。
- source generators/relations/actions、`rho9` と `rhoS4` の共通 marking、各 generator の K9/NS4/D972 canonical key image。
- homomorphism、factorization `a_M=PR_M o Ih`、image enumeration を exact に検査。
- `image(a_M) subseteq A_cand` と `A_cand subseteq image(a_M)` の**両方向** witness。cardinality equality だけで片方向を代用しない。

この二 receipt が独立に一致した時だけ `A_cand` を `A_ar` と改名し、pin 3 と pin 5 を同時に閉じられる。その後に限り pin 4 の `972/324=3` と typed inclusion を bundle できる。

## 5. 再現コマンドと実出力

実行した主要コマンド:

```powershell
python -B -m py_compile crosscheck/check_idx3_pins12_v1.py
python -B crosscheck/check_idx3_pins12_v1.py --selftest-only
python -B search/check_d972_b4_word_key_artifact_v1.py search/certs/d972_b4_word_key_artifact_v1_20260816.json
python -B crosscheck/check_idx3_pins12_v1.py
python -B crosscheck/check_idx3_pins12_v1.py
```

出力:

```text
IDX3_PINS12_SELFTEST_PASS
{"artifact_sha256":"283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930", ... "status":"PASS"}
{"pin1":"READY_FOR_SOL_ACCEPTANCE","pin2":"CLOSED_CROSS_CHECKED","status":"PASS"}
{"pin1":"READY_FOR_SOL_ACCEPTANCE","pin2":"CLOSED_CROSS_CHECKED","status":"PASS"}
```

`py_compile` が作った `crosscheck/__pycache__/check_idx3_pins12_v1.cpython-313.pyc` は exact path を確認後、その 1 file だけ削除した。既存 cache contents は保存した。

陰性 inventory の主要コマンド:

```powershell
Test-Path -LiteralPath search/certs/d972_b4_word_key_artifact_v2.json
rg -n --glob '*.md' --glob '*.json' --glob '*.py' "complete_A_ar_list_present|typed_arithmetic_map_present|a_M=PR_M|a_M = PR_M|A_ar.*324|324.*A_ar" search sol docs crosscheck
```

最初の command は `False`。後者の正本 hit は既存陰性 audit とそれを引用する過去便であり、新しい typed list/map は無かった。

## 6. SHA-256 ledger

### 6.1 今回の artifacts

| path | bytes | SHA-256 |
|---|---:|---|
| `crosscheck/check_idx3_pins12_v1.py` | 22519 | `8c9eab4476c902bafd112f1a44612c1325217125d8011340312dbaaa265ee7b8` |
| `crosscheck/verdicts/idx3_pins12_crosscheck_v1_20260823.json` | 5861 | `09a6b3034f1aa6909e7af6bc9862bd090cb134daabfd0d097ee633fd60e545a8` |

### 6.2 Mail / controlling ledger / arithmetic audit

| path | bytes | SHA-256 |
|---|---:|---|
| `ops/inbox_codex/sol_task_159g_ladder_priorities.txt` | 3151 | `f22a74332ca592c60af8c55468442986a0b17c275a1178457559e6aa6e2a968d` |
| `sol/sol_reply_159_iv.md` | 87808 | `bb8b21f19c199ba866d4301883c34bf13bb0c195b4af6a89b2fc47f94a03e13d` |
| `search/a_ar_membership_audit_v1.py` | 8324 | `ce8a3ff37e457f0459269851189ef7404f1bfa304183fd3e58591cd43e5f0e8f` |
| `search/certs/a_ar_membership_audit_v1_20260816.json` | 3620 | `70ce07610e28c3ccceba703fc88a0a4dea55b6c3e2d0f06db73406054cfed212` |
| `sol/luna_reply_157ae_arithmetic_subgroup_recovery.md` | 7177 | `79b0be74b8f58e51ff32bbc34f8037985fd231fd8148c91342f4e6df3569faaf` |
| `sol/luna_reply_157ah_arithmetic_key_bridge.md` | 7694 | `5ecf7d55122bfb3bccb6101737087aface5de932279de4eb3a407e426fbc93ba` |
| `sol/luna_reply_152_b4_ar_transport_audit_v1.md` | 9336 | `d119e9c4b66c441d8d67696f80244630599b5377c863dfa7ee4cf010976ab0f9` |
| `sol/sol_reply_124_triad_audit.md` | 18709 | `01dba836c123cb22489e3e8c1b5bfbb9a55af52538c135ba92ae62c701e8c6a0` |

### 6.3 Receipt-pinned finite inputs

| path | bytes | SHA-256 |
|---|---:|---|
| `papers/2401.06870-gt-shadows-gentle-version.pdf` | 500548 | `4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab` |
| `docs/notes/d972_h1_adjudication_v1.md` | 14700 | `42cc54b38dab0f035e064e8fa74def91be68d67fbe501b8f49350245bbe1dc0d` |
| `search/certs/d972_h1_ns4_v1_20260813.json` | 5920 | `a100893d151b4f4885bab8d950d09fc9d7b875d5651481ae9496f6edc93c8292` |
| `search/certs/s4_settled54_v2_20260812.json` | 9674 | `6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38` |
| `crosscheck/verdicts/S4.psl.verdict.json` | 470 | `8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28` |
| `certificates/K9.v1.json` | 173224 | `ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e` |
| `crosscheck/verdicts/K9.v1.verdict.json` | 20991 | `9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9` |
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `search/check_d972_b4_word_key_artifact_v1.py` | 12836 | `24c379d6fc5fa99695676bdcaf0d1a4e5c9fb39d5b6348b6ca13625a367ad2fd` |
| `search/certs/b3_gentle_source_census_preflight_v1_20260823.json` | 887124 | `c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2` |
| `crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json` | 4931 | `e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e` |

## 7. Worktree / authority

今回新規作成したのは本返信、独立 checker、versioned verdict の 3 paths のみ。`sol/sol_reply_159_iv.md`、git、workflow、es7ops は変更・使用していない。既存の untracked `crosscheck/__pycache__/` contents には触れていない（本 checker の generated `.pyc` 一件だけ除去済み）。


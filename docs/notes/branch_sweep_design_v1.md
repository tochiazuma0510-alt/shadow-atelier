# branch sweep — 梯子を枝選別器として使う設計

**状態札: 数学者判定・司令塔検分前・Sol 未監査** / 2026-08-21 / 委嘱 = 司令塔(研究者裁定「正側は意味のある場所で探せ」)
前提 = `direct_membership_design_v1.md`(定理 D)+ `_addendum_v1_1.md`(定理 D′・§2.3′)。
入力 = 凍結 `d972_b345_q3_chief_v1.json` / `d972_b345_lexfirst_block_target6_v2.json` / `search/d972_b345_seedspan_triple4_v1.py`。
格: §1–§3 は proof-grade(構成は実装の読み取り)、見積りは candidate。封印非接触。**B4-A / B4-B 非宣言。**

---

## 0. 先に 3 つ訂正する(設計の前提が変わる)

### 訂正 1 ★ **target は「枝」ではない — 枝の中の「試験」であり、しかも連言である**

`build_wordexpr_candidate` の `acceptance` は **33 行**(下表)。候補が受理されるには **33 行すべてが同時に消える**必要がある。⟹

> **補題 BS-1(連言).** 固定 base pair に対し、**ある一つの acceptance target $T$ が non-member なら、その base pair は登録 108-seed 族の中では持ち上がらない**(共通の $x$ が存在しないから)。
> ⟹ **target 軸の掃引は「生存者探し」ではなく「殺し手探し」である。** 一発当たれば枝は死ぬ。

**枝(生死の単位)= base pair = (屋根 $r$, 補正 $c$)**。target はその上の試験電池。委嘱の「代替枝」は正しくは**軸 C(補正 fibre)と軸 R(屋根)**であって、軸 T ではない。

### 訂正 2 ★ **targets 1–5 は空虚(vacuous)** — 157eb の「rank 0」は構造ではなく定義

```python
acceptance = [(f"charming_error_coface_{slot}", "charming", one) for slot in range(5)] + hex1_rows + hex2_rows
one = dag.identity(6)
```
**targets 1–5 の行は DAG の恒等元である** ⟹ 勾配は恒等的に 0 ⟹ $\nabla b=0$ かつ全 $s_j=0$ ⟹ rank 0 は**自明**。
⟹ **157eb の「targets 1–5 rank 0」に説明を要する内容は無い。** 私が `t56_157eb_answer_v1.md` で立てた **補題 SEED-Φ の、targets 1–5 に由来する証拠力は無効**(target6 の rank 50 のみが実データ)。SEED-Φ 本体の再検査を要請する【自己申告・要再読】。

### 訂正 3 ★ **「全枝 non-member ⟹ T-56 (iii) に接近」は言い過ぎ**

T-56 §4 の全称化条件(原文):
> (i) base pair と D2-prefix の固定を外し、(ii) seed span を補正領域 $\Lambda$ **全体**へ広げ、(iii) 屋根像が $A$ の外にある**全ての** $g\in\mathrm{ML}(H)$(NA-5 により Sylow 3-部分群の生成系で足りる)にわたって全称化し、(iv) side gate 込みで走査宇宙の完全性証明書を付す

| 掃引で discharge されるもの | されないもの |
|---|---|
| 軸 C(27 補正)+ 軸 R(凍結 6 屋根行)⟹ **(i) の一部** | **(i) の残り**: D2-prefix の固定は外れない |
| 軸 R ⟹ **(iii) の一部**(6 行ぶん) | **(iii) の本体**: $\mathrm{Syl}_3(\mathrm{ML}(H))$ の生成系は**凍結物に無い**。6 行がそれを成すという保証はない |
| — | **(ii)**: seed span は 108 のまま(= SEED-EXT / FC-39 の宿題) |
| — | **(iv)**: 走査宇宙の完全性証明書なし |

> **⟹ 全枝 non-member でも OBS★ 型の段障害証明書にはならない。** 得られるのは「**登録 108-seed 族の中では、凍結された 162 の base pair のどれも持ち上がらない**」という**明示的に有界な**言明。**A 側の実弾化には (ii) と (iii) 本体が別途必要**であり、それは掃引では得られない。この一文を receipt に固定すること。

---

## 1. 枝の宇宙(委嘱 item 1)— 凍結状況の表

### 1.1 軸(枝の生死を決めるもの)

| 軸 | 内容 | 宇宙 | 凍結状況 | 不足時の再走 |
|---|---|---|---|---|
| **C** 補正 fibre | `correction_fibre.records[].word`(order-27 correction kernel の全元・`only_full_enumeration` 済) | **27** | **完全凍結**(語つき・`records[0].word=[]` = 恒等) | なし |
| **R** 屋根行 | `canonical_roof_powers.rows`(6 行・`word`/`key`/`exponent`/27 元 fibre つき) | **6** | **完全凍結** | なし |
| R′ 屋根(拡張) | `direct_word_scan.gate_pass_indices.roof`(28 index) | 28 | **index のみ**(`literal_power_words_retained: False`) | 屋根冪走査の再走(bounded_step_word_cap 100,000・max_canonical_word_length 28) |
| **G** outside $g$ 全称 | NA-5 の Sylow 3 生成系 | 未定 | **未凍結** | $\mathrm{ML}(H)$ の Sylow 3-部分群の同定+生成系抽出(新規計算) |
| S seed span | 108 → $\Lambda$ 全体 | — | 未 | SEED-EXT 段階 A(FC-39) |

**⟹ 即時掃引可能な枝 = 軸 C × 軸 R = $27\times6=\mathbf{162}$ 枝。** 追加材料ゼロ。

### 1.2 試験電池(枝の中の target)

| # | 名前 | 型 | 文脈 | 凍結状況 |
|---|---|---|---|---|
| T1–T5 | `charming_error_coface_{0..4}` | acceptance | — | **空虚(恒等行)— 宇宙から除外** |
| **T6–T10** | `hexagon_1_coface_{0..4}` | acceptance | $(x,y),(x,z),(y,z)$ | **完全凍結**(T6 = 現行 target6) |
| **T11–T15** | `hexagon_2_coface_{0..4}` | acceptance | $(u,x),(x,y),(u,y)$ | **完全凍結** |
| **T16** | `ordered_A18_pentagon` | acceptance | pentagon 5 文脈 | **完全凍結** |
| **T17–T27** | `S_relation_{1..11}` | acceptance | source 6 文脈 | **完全凍結**(source は $f$ と生成元だけから作られる) |
| T28–T33 | `ST_generator_{1..6}` | acceptance | source + `inverse_words` | **枝ごとの `inverse_words` が要る**(settlement 由来) |
| D1–D11 | `T_relation_{1..11}` | **diagnostic** | `inverse_words` | 同上 |
| D12–D17 | `TS_generator_{1..6}` | **diagnostic** | 同上 | 同上 |

> **★ 即時実行可能な電池 = T6–T27 の 22 本。**
> **★ claim boundary**: **diagnostic 行(D1–D17)の non-member は枝を殺さない**(受理条件ではない)。殺し手として使ってよいのは acceptance 行のみ。

---

## 2. $b'$ と $s'_j$ の計算式(委嘱 item 2)

**答: 「base 語を差し替えるだけ」ではない。文脈も結合則も target ごとに変わる。しかし汎用評価器 1 本で全部出る。**

### 2.1 汎用チェーンルール評価器(WordExprDAG の opcode 上の再帰)

$\bar U$ は**補正に依らない**(§2.3′ §1 の preflight ゲート: 補正は全 31 文脈で $E_4$ 恒等)。ゆえに 2 本の再帰が閉じる:

| opcode | $\nabla$(基底値・$w=$ 空) | $\delta\nabla$(seed 差分) |
|---|---|---|
| 生成元 $a_i$ | $e_i$($(i,1)$ に係数 1) | $0$ |
| $f$ at 文脈 $(\ell,\rho)$ | $\nabla\bigl(\mathrm{FIXED}(\ell,\rho)\bigr)$(2 文字連鎖律) | $\bar f\cdot\nabla\bigl(w_j(\ell,\rho)\bigr)$、$\bar f=\overline{\mathrm{FIXED}(\ell,\rho)}$ |
| $UV$ | $\nabla U+\bar U\,\nabla V$ | $\delta\nabla U+\bar U\,\delta\nabla V$ |
| $U^{-1}$ | $-\bar U^{-1}\nabla U$ | $-\bar U^{-1}\,\delta\nabla U$ |
| `paper_product([A,B,C])` | `product_many([C,B,A])` として上を適用 | 同 |
| `substitute(word, roots)` | $\sum_i\overline{\partial\,\mathrm{word}/\partial\,\mathrm{slot}_i}\cdot\nabla(\mathrm{root}_i)$ | $\sum_i\overline{\partial\,\mathrm{word}/\partial\,\mathrm{slot}_i}\cdot\delta\nabla(\mathrm{root}_i)$ |

- $b'_\pi:=\nabla(\text{target 行})|_{w=\text{空}}$、$s'_{j,\pi}:=\delta\nabla(\text{target 行})|_{w=w_j}$。
- T6(= 現行 target6)に適用すると §2.3′ の $s_j=\bar C([c]_j-[b]_j)+[a]_j$ が**そのまま再現**する(検算になる)。
- 各 target の結合則は receipt の `formula_checks[].formula` にも収録 ⟹ **canary として突合**(§4)。

### 2.2 ★ 軸をまたいで再利用できるもの(掃引が安くなる理由)

$[\,\cdot\,]_j=\nabla(w_j(\ell,\rho))$ は **文脈と seed 語だけ**に依存し、**屋根にも補正 fibre にも依存しない**(文脈は cofaces と生成元だけから作られる)。⟹

> **$108\ \text{seed}\times31\ \text{文脈}$ の生の勾配を一度だけ計算し、全 162 枝 × 全 22 target で使い回す。**
> 枝ごとに再計算するのは **$\bar U$ 系の $\bar E$ 元(外側の左移動)と $b'_\pi$** だけ。

コスト: 前計算 $108\times31\times O(|w_j|)\approx7\times10^5$ 回の $\bar E$ 乗算 = **数秒**。枝ごとの追加は無視できる。⟹ **掃引の律速は梯子の solve(60 秒/枝・target)のみ。**

### 2.3 軸 C / 軸 R で何が変わるか

| 軸 | 変わるもの | 変わらないもの |
|---|---|---|
| **C**(補正 27) | `candidate_word = FIXED_WORD + correction` ⟹ 全 $\bar f$、全 $\bar U$、$b'_\pi$ | 文脈、$[\,\cdot\,]_j$、seed 語 |
| **R**(屋根 6) | `FIXED_WORD` 自体 ⟹ 上に同じ | 文脈、$[\,\cdot\,]_j$、seed 語 |

**枝ごとの前件ゲート(必須)**: `source_words_m0(candidate)` の $E_4$ 値が `frozen` と一致し、かつ全 31 文脈で seed が恒等 — `_affine_source_preflight` と同じ 2 条件。**落ちた枝は宇宙から除外し、除外理由を receipt に記録**(絞ったのではなく前件不成立であることを明示)。

---

## 3. sweep の事前登録票 FRZ-BSW(委嘱 item 3)

### 3.1 宇宙(絞らない)

$$\Pi:=\{(\,r,c\,)\ :\ r\in\text{6 canonical roof rows},\ c\in\text{27 correction fibre records}\},\qquad |\Pi|=162$$
電池 $\mathcal T:=\{$T6,…,T27$\}$(22 本、acceptance のみ)。**T1–T5 は空虚として除外(理由記録)、T28–T33 と D 行は材料待ちとして保留(除外ではない)。**

### 3.2 判定述語(枝 $\pi$、target $T$)

$$\mathrm{NM}(\pi,T)\ :\iff\ r_{109}>r_{108}\ \text{ at L1}\quad(\bar E=\mathrm{PSL}(2,8),\ |\bar E|=504)$$
- $\mathrm{NM}=1$: **non_member_at_L1** ⟹ 定理 D′ により $E_4$ 上でも non-member。
- $\mathrm{NM}=0$: **member_at_L1** ⟹ **不定**(L1 は必要条件のみ)。

### 3.3 出目の意味表

| 枝の状態 | 定義 | 意味 | 次の手 |
|---|---|---|---|
| **DEAD** | $\exists T\in\mathcal T:\ \mathrm{NM}(\pi,T)=1$ | 補題 BS-1 により **登録 108-seed 族では持ち上がらない**(証明・分離子つき) | 正側 2 脚を**投入しない**。分離子を保管 |
| **ALIVE-L1** | $\forall T:\ \mathrm{NM}(\pi,T)=0$ | L1 では殺せない ⟹ **生存候補** | L0 → L2 → L3 へ昇格。全段生存なら**正側 2 脚の投入先** |
| **STACKED-DEAD** | 22 target を**同時に**解いて不整合 | 個別には殺せないが**共通の $x$ が無い**(より強い殺し) | DEAD と同格 |
| **EXCLUDED** | 前件ゲート不成立 | 枝ですらない | 理由記録・以後扱わない |

> **★ 積み上げ試験(STACKED)を必ず併走させること。** 各 target 個別の member は「その target を消す $x$ の集合 $X_T\ne\varnothing$」しか言わない。受理には $\bigcap_T X_T\ne\varnothing$ が要る。
> **実装**: 22 target の方程式を縦に積み、**seed 列 108 は共有・translate 列は target ごとに独立**にする。L1 で行数 $22\times6\cdot504=66{,}528$、列数 $108+22\cdot11\cdot504=122{,}076$。**個別 22 回とほぼ同コスト(約 22 分)で厳密に強い。**

### 3.4 事前登録(予言)

| # | 述語 | 予言 | 棄却時の意味 |
|---|---|---|---|
| **BSW-0** | T1–T5 の $b'$ と全 $s'_j$ が厳密に 0 | **TRUE** | FALSE なら訂正 2 が誤り(評価器のバグ) |
| **BSW-1** | 現行枝 $\pi_0$ で T6 が $\mathrm{NM}=1$ を再現 | **TRUE**(既走の再現) | FALSE ⟹ 実装不一致。**ここが通るまで掃引を始めない** |
| **BSW-2** | 現行枝 $\pi_0$ で **T6 以外にも** $\mathrm{NM}=1$ の target がある | **予言しない** | 多数あれば「段全体が一様に障害」の徴候(ただし §0 訂正 3 の限界つき) |
| **BSW-3** | 162 枝のうち DEAD の割合 | **予言しない** | — |
| **BSW-4** | ALIVE-L1 枝が **1 つ以上**存在する | **予言しない**(真の分岐) | 0 なら正側 2 脚は投入先を失う ⟹ §0 訂正 3 の有界言明として記帳し、(ii)/(iii) へ資源を移す |
| **BSW-5** | 補正 fibre の恒等元($c=$ `records[0]`, word=[])が DEAD | **予言しない** | これは「補正なし」の枝で、基準線 |

**claim boundary(票の一部)**: DEAD は **「登録 108-seed 族の中で」** のみ。**「持ち上がらない」を無条件に書かない。** 全枝 DEAD でも **OBS★ ではない**(§0 訂正 3 の表を receipt に同梱)。**B4-A / B4-B いずれも宣言しない。**

---

## 4. implementer 仕様

```text
lane koubou160-bsweep-v1
IN   凍結: q3_chief(correction_fibre.records 27, canonical_roof_powers.rows 6),
     lexfirst_block(base_columns 76 occ, seed_manifest, contexts 31),
     FIXED_WORD(search/ 内定数・SHA pin), formulas.cofaces_3_4
P0   前計算(1 回のみ): 31 文脈の PB4 語(v1.1 §2.2)/ 108 seed × 31 文脈の生勾配 [.]_j
     canary: S0' の 62 バイト一致を再利用
P1   汎用評価器(§2.1)を実装。canary:
     c1  T6 で §2.3' の閉形式 s_j = Cbar([c]-[b]) + [a] を再現(バイト一致)
     c2  T6 の nabla b の非零項数 = 72, base_gradient_sha256 = 788fd871... 一致
     c3  T1-T5 が厳密に 0 (BSW-0)
     c4  各 target について receipt の formula_checks[].formula と突合(収録分)
     c5  D1(nabla b') = 0 かつ D1(s'_j) = 0 を全 target 全 seed で
P2   BSW-1: 現行枝 pi0 で T6 の L1 判定を再現。不一致なら停止
P3   電池: pi0 に T6..T27 の 22 本 + STACKED を回す            (約 45 分)
P4   軸 C 掃引: 27 補正 x T6 のみ                              (約 27 分)
P5   軸 C x R 掃引: 162 枝 x 電池(early exit: 最初の NM=1 で枝を DEAD 確定)
P6   ALIVE-L1 枝のみ L0 -> L2 -> L3 へ昇格
OUT  receipt(枝ごと): (roof_row_index, correction_index), 前件ゲート結果,
     target ごとの (r108, r109, NM), STACKED の verdict, DEAD なら分離子,
     除外枝と除外理由, |barE|, スクリプト SHA, §0 訂正 3 の限界文(定型)
```

**照合器分離**: 評価器を producer/checker で二重実装し、**$b'_\pi$ と $s'_{j,\pi}$ の canonical SHA 一致**を要求(v1.1 §5 の canary-2 と同じ流儀)。梯子の rank も 2 系統。

---

## 5. 優先順(委嘱 item 4)

| 順 | 内容 | 時間 | 得られるもの |
|---|---|---|---|
| **1** | P0–P2(前計算 + 評価器 canary + BSW-1 再現) | 1〜2 h(実装込み) | 装置の健全性。**ここを通すまで数学的主張ゼロ** |
| **2** | **P3: 現行枝で 22 本 + STACKED** | 45 分 | **最も安く最も情報量が多い**。T6 の非所属が孤立か一様かが分かる。ALIVE ならその枝が正側の投入先(移動不要) |
| **3** | **P4: 軸 C 掃引(27 補正 × T6)** | 27 分 | 材料完全凍結・最短で「別の pair」に触れる |
| **4** | P5: 162 枝 × 電池(early exit) | 3〜8 h | (i) の一部を discharge |
| **5** | P6: 生存枝の L0/L2/L3 昇格 | 枝数次第 | 正側投入先の確定 |
| 6 | 軸 R′(28 屋根)・軸 G(Syl₃ 生成系)・T28–T33 の材料復元 | 新規計算 | (iii) 本体に必要。**掃引の結果を見てから発注** |

**⟹ 「材料が揃っている順」でよい。ただし順 2(現行枝の 22 本)を順 3 より先に置くこと** — 枝を移す前に「今の枝が本当に全滅か」を 45 分で確かめるのが最も安い。T6 以外が全部 member なら、枝は死んでおらず**移動そのものが不要**である可能性がある(補題 BS-1 は「一つでも NM なら死」なので T6 の NM が確定すれば死ぬが、**その確定は照合器+falsifier 待ちの candidate 格**である点に注意)。

---

## 6. 【GAP】

- **B1**: `FIXED_WORD` の実体と SHA pin(v1.1【G9】と同一)。
- **B2**: 27 補正 fibre 元・6 屋根行が前件ゲート(`source_values == frozen` + 31 文脈恒等)を通るかは**未検証**。通らない枝は EXCLUDED。
- **B3**: T28–T33 / D 行に必要な `inverse_words` の枝ごとの復元可否。**未確認**。
- **B4**: 6 canonical roof rows が $\mathrm{Syl}_3(\mathrm{ML}(H))$ の生成系を成すか — **成す保証はない**。T-56 (iii) の本体はここ。
- **B5**: 補題 SEED-Φ の再検査(訂正 2)。targets 1–5 由来の証拠が無効化されたので、target6 の rank 50 単独で何が言えるかを読み直す必要がある。**司法判断は司令塔へ上申**。
- **B6**: L1 が 60 秒という実測は現行枝・T6 のもの。T17–T27(source 経由で $b'$ の support が大きい可能性)では伸びうる。P3 で実測すること。

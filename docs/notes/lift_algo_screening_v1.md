# lift_algo deck 4 号 screening — 工房実装向け設計仕様 + D29-FRZ prereg

**状態札: 数学者判定・司令塔検分前・Sol 未監査(Sol 週間リミット不在)**
判定: Claude 数学者 / 2026-08-21 / 委嘱 = 司令塔 / 対象 = `docs/notes/lift_algo_ideas_v1.md`(7 札)
**採用条件の第一項 = 速度**(正しさは前提)。実測基準 **≈18〜19 分/世代(159.6 分で 8.5 世代)・incremental 87% / 相関 13%**。
lane 名 = `koubou157f-*`。Sol のファイルは不変更。入力 = **157en checkpoint の SHA pin 継承**。
格: paper candidate + 設計仕様。封印非接触。**B4-A / B4-B 非宣言。**

---

## 0. 裁定一覧(速度基準)

| 札 | 正しさ | 速度裁定 | 採否 |
|---|---|---|---|
| **2 sketch 二相** | (a) **正しい**(線形性のみで従う)/ (b) 偽陽性 $3^{-(k-r)}$・**fail-closed** / (c) 決定論 seed で replay 可 | **★ただし Amdahl 上限 7.7×**(相関 13% を exact に残すため)。実測 20〜200×/行演算 ⟹ 実効 **3〜6×** | **採用**(本命・ただし §1.4 の 3 訂正込み) |
| **5 shard+artifact** | 行独立性は **条件付き**(基底自己簡約は共有・並列不可) | $a$=apply 比として $\frac{1}{(1-a)+a/w}$。$a\ge0.85$ で 4×。**GHA fan-out は世代単位に限る** | **条件付き採用**(札 2 の**後**・§2) |
| **7 ι 半減** | 前件 FC-21-B4 次第。char 3 で $2^{-1}=2$ ⟹ 射影子は exact | **成立時 2×・全札と乗算的・一手目が最安** | **最優先で測定**(§3) |
| **1 双対束** | **停止条件 (ii) が不健全**(束の全滅 ⇏ membership)⟹ §4 で訂正 | 世代数 1/2〜1/5・世代コスト +10〜30% ⟹ **1.5〜3×** | **採用(訂正版)** |
| **6 貪欲+除外** | 選択順は正しさに無影響・lex タイブレークで canonical 維持 | 1.3〜2×・実装最小 | **採用(v3 lane・遡及なし)** |
| **3 層別 / 4 Mackey** | E4 = $Q_0\times B(2,3)$ 同定が **candidate** | 見積り不能 | **保留**(同定確定まで) |

**総合推奨(実装順)**: **札 7 測定 → 札 6+1 の後付け集計 → 札 2 較正 → (必要なら)札 5**。詳細は §6。

---

## 1. 札 2(sketch 先導二相)— 本命。3 点の訂正つきで採用

### 1.1 (a) 非対称性の主張 — **正しい。線形性のみで従う**

$V=\mathbf F_3^{m}$、$S\subseteq V$(列集合)、$\beta\in V$、$\pi:V\to\mathbf F_3^{k}$ 線形。
> **補題 SK-1.** $\lambda'\in(\mathbf F_3^k)^*$ が $\lambda'(\pi s)=0\ (\forall s\in S)$ かつ $\lambda'(\pi\beta)\ne0$ を満たすなら、$\lambda:=\lambda'\circ\pi$ は $\lambda(s)=0\ (\forall s\in S)$ かつ $\lambda(\beta)\ne0$。従って $\beta\notin\operatorname{span}(S)$ が**原空間で厳密に**従う。
> *証明.* $\lambda(s)=\lambda'(\pi s)=0$、$\lambda(\beta)=\lambda'(\pi\beta)\ne0$。∎(**π の線形性以外は何も使わない** — 乱択性も単射性も不要。)

### 1.2 ★ 訂正 1 — separator の射程は「sketch した列」までであり、prefix 問題を解かない

$\lambda$ が消すのは **実際に sketch された $S$ の元だけ**である。$\operatorname{im}D_2^{\rm full}$ は $\mathbf F_3[J]$-**部分加群**(T-61 補題 T61-1)なので、full 主張には**全 $J$-translate**を消す必要がある。
> **設計規約 SK-A(必須)**: 列を **先に $J$-作用で閉じて(または T-61 §2.3 の余不変量へ落として)から** sketch する。順序を逆にすると separator は prefix 相対のままで、T-61 で指摘した欠陥をそのまま引き継ぐ。

### 1.3 (b) 偽陽性率 — $3^{-(k-r)}$・$k$ の選び方

$W=\operatorname{span}(S)$、$r=\dim W$。$\pi|_W$ 単射なら $\pi\beta\in\pi W\iff\bar\pi(\bar\beta)=0$ in $\mathbf F_3^k/\pi W$(次元 $k-r$)⟹ 一様乱択 π で
$$\Pr[\text{偽陽性}]=3^{-(k-r)} .$$
**$k$ の選択**: $k\ \ge\ r_{\max}+64$($r_{\max}$ = 想定最終 rank)。現状 rank 54・4096 block × 11 列 でも $r\le4.5\times10^4$ ⟹ **$k=65{,}536$ で $3^{-2\times10^4}$**、$k=8192$ でも rank が $8\times10^3$ 未満なら十分。**推奨 $k=8192$(2-bit パックで 2 KB/行)**、rank が $6{,}000$ を超えたら $k$ を倍増(受理条件に含める)。
**格の扱い**: 決定論 SHA π では上式は**発見的**(一様乱択の仮定)。しかし**偽陽性は exact 再生で必ず捕まる(fail-closed)**ので、**損失は時間のみで正しさは損なわれない** ⟹ solver-candidate-philosophy と完全に整合。

### 1.4 ★ 訂正 2 — 「陰性は無料で exact」は数学的には真だが、**格付けには exact 再検証が要る**

補題 SK-1 は数学の話であり、**sketch 実装のバグは排除しない**。⟹
> **設計規約 SK-B(必須)**: separator を格付け(`FULL_D2_OBSTRUCTION` 等)に載せる前に、**原空間で $\lambda(s)=0\ (\forall s\in S)$ と $\lambda(\beta)\ne0$ を exact に 1 パス再検証**する。コストは 1 世代分の 1 パスのみ。「陰性主張時のみ登録レジーム」の当レーン実装がこれ。

### 1.5 ★ 訂正 3 — 加速の理由の書き換えと **Amdahl 上限**

deck の「154-byte 積 → k 次元加算で $10^2$〜$10^3$×」は理由が不正確。**$k=8192$ の 2-bit パックは 2 KB で 154-byte より大きい**。真の利得は**サイズではなく記号的簿記の消滅**である:プール検索(97.6 万元)・eviction 再計算・正準化が**すべて不要**になり、dense word-parallel 加算だけが残る。
- 見積り: $k=8192$ ⟹ 512 machine words/行演算 ⟹ 数百 ns。exact blob 演算(プール+eviction)は 10〜100 µs 級 ⟹ **20〜200×/行演算**。
- **Amdahl**: 相関 13% を exact に残すなら
$$\text{上限}=\frac{1}{0.13}\approx 7.7\times,\qquad \text{実効(20〜200× 適用)}\ \approx\ \mathbf{3\sim6\times}.$$
- **上限を外す唯一の道**: π を **$J$-同変**に取る($\pi(gv)=\rho(g)\pi(v)$)と相関 $\lambda(t\!\cdot\!c)$ も sketch 内で計算でき 13% も落ちる。ただし $\ker\pi$ が部分加群になるため偽陽性境界が加群構造依存になり弱まる。⟹ **v3 は非同変 π(境界が clean・7.7× 上限を受容)、同変 π は v4 の選択肢**として分離。

### 1.6 実装仕様(implementer 向け)

```text
lane koubou157f-sketch-v1
INPUT   157en checkpoint (SHA pin 継承) / target6 / D2 columns S / beta
PARAM   k = 8192 ; seed = SHA-256(receipt_sha || "koubou157f-sketch-v1" || col_index)
        pi 係数導出 = seed から F3 座標を 2 bit ずつ切り出し(実体化しない・hash-add)
STEP 1  列を J-作用で閉じる or 余不変量へ落とす            ← SK-A(必須)
STEP 2  pi を全列・beta に適用(2-bit パック・word 並列)
STEP 3  世代ループ(dual→相関→block 追加→再解)を全て F3^k 上で回す
STEP 4  sketch consistent ⟹ candidate: 確定 block 集合のみ exact 再生 1 回
        sketch separator ⟹ 原空間で exact 1 パス再検証                ← SK-B(必須)
OUTPUT  receipt: k, seed, 導出規則, rank_sketch, rank_exact(再生時),
        separator_exact_verified(bool), false_positive_events(int)
```

---

## 2. 札 5(shard + 基底 artifact)— 条件付き採用

### 2.1 行独立性の判定 — **部分的にのみ真**

109 剰余への **apply**(既知 pivot 行の適用)は剰余ごと独立 ✓。しかし **基底自己簡約**(新 pivot 同士の依存連鎖)は**共有・逐次**であり並列化できない ✗(deck も自認)。
> **⟹ 「109 剰余の行独立性」は apply 相のみの性質。基底更新は master に残る。**

### 2.2 期待壁時計倍率の検算

incremental 139.5 分のうち apply 比を $a$、worker 数 $w$ とすると
$$T_{\rm new}=139.5\bigl[(1-a)+a/w\bigr]+\underbrace{w\text{-fan-out overhead}}_{\text{GHA 1〜2 分/job}}$$

| $a$ | $w=8$ | $w=16$ |
|---|---|---|
| 0.70 | 3.0× | 3.2× |
| 0.85 | **4.9×** | 5.8× |
| 0.95 | 6.4× | 9.1× |

deck の 4〜8× は **$a\ge0.85$ を要する** ⟹ **$a$ の実測が go/no-go**(FC)。
> **設計規約 SH-A**: **fan-out は世代単位に 1 回**(batch 単位にすると GHA 起動 1〜2 分 × 12 batch が利得を食う)。
> **設計規約 SH-B**: 基底 artifact 再開は **producer 側限定**。**checker(Stage C)は従来どおり fresh full replay** — G1★/k13-basis-v1 の前例どおりで、guard との摩擦点はここだけ。

### 2.3 ★ 札 2 との非乗算性(重要)

**札 2 と札 5 は同じ 87% を攻める。** 札 2 で incremental が 20〜200× 速くなると、残る絶対時間は数分オーダーになり、**そこに GHA fan-out(1〜2 分/job)を掛けると利得が消える**。
> **⟹ 札 5 は「札 2 適用後も incremental が支配的」な場合にのみ発火**。単純な乗算合成をしてはならない。

---

## 3. 札 7(ι 半減)— 最優先で測る

char 3 で $2^{-1}=2$ ⟹ 射影子 $e_\pm=2(1\pm\iota)$ は **exact**(近似なし)。前件が立てば全系が $\Lambda^+\oplus\Lambda^-$ に**正確に**分解し、membership は各半分で独立 ⟹ **全フェーズ一律 2×**、他札と**真に乗算的**(sketch/shard/層別と直交)。

### 3.1 一手目の測定手続き(implementer 向け・FC-21-B4)

```text
lane koubou157f-iota-v1   (計算 1 job・既存 artifact 入力のみ)
STEP 1  iota を E4 の pc 座標で正準表示する
        - iota = shadow [(-1,1)] の誘導作用(MIR-1)
        - pc 生成元ごとの像を語で書き、E4 の pc collector で正規形化
        - 出力: iota_matrix (pc 座標), iota_order (=2 であることの検算)
STEP 2  同変性テスト: 11 本の base 列 c_1..c_11 について
        iota(c_j) ∈ span_{F3}{ g·c_i : g ∈ 既存 translate 集合, i } か
        - membership は既存の exact 装置をそのまま流用
STEP 3  beta の分解: beta = beta^+ + beta^-  (e_± = 2(1±iota))
OUTPUT  receipt: iota_order, equivariant (bool), 
        dim_Lambda_plus, dim_Lambda_minus, beta_plus_nonzero, beta_minus_nonzero
```
**判定**: `equivariant = true` ⟹ **札 7 発火・2× 確定**。`false` ⟹ 札 7 は死ぬが「ι 非同変」という構造情報が残る(**T-54 ③ の宿題 FC-21 も同時に閉じる**)。
**罠**: ι の pc 座標への降ろし方を取り違えると偽の同変性判定になる ⟹ **正準化は falsifier 判読へ**(CV-9 型)。

---

## 4. 札 1(双対束)— ★ 停止条件 (ii) を訂正して採用

### 4.1 訂正:束の全滅は membership を**含意しない**

deck の停止条件 (ii)「束が全滅し続けて consistent 到達 ⟹ membership」は**不健全**。cokernel は $33{,}687-54$ 次元級であり、$d=8\!\sim\!32$ 本を殺しても残る双対が $\beta$ を分離しうる。
> **⟹ 訂正版の停止条件**
> - **membership は exact solve でのみ判定**(束は判定に使わない)。
> - **separator (i)** も「相関走査が**加群として尽きている**」ときのみ有効(§1.2 SK-A と同じ条件)。尽くしていなければ **候補**扱い。
> - 束の役割は**候補生成の加速のみ**(1 世代で複数 λ を同時に消化)。

### 4.2 束の取り方(正しさの規約)

$d$ 本は **cokernel の双対空間で一次独立**に取る(現行の正準化規約 + λ index 辞書順で凍結)。独立性は $d\times(\text{cokernel dim})$ 行列の rank $=d$ で検査 ✓。**独立でない λ を混ぜても悪化はしないが利得ゼロ**。

### 4.3 一手目(既存 receipt 解析・費用ほぼゼロ)

g1 の receipt から独立 λ を 8 本抽出 → 各 λ の ACTIVE 集合を計算 → **和集合 / 単独 568 の比**を出す。比 ≈1 なら本札は死ぬ(それも一級)。**札 6 の後付け集計と同一 job で走らせる。**

---

## 5. 札 6 / 札 3 / 札 4

- **札 6**: **採用可・低リスク**。選択順は正しさに無影響、lex タイブレークで canonical 性維持、CUBE-INERT 前段除外は t60 補題(部分群 $\Gamma_{\rm cube}$ 上 $\lambda\equiv0$)から正当。**ただし lex-first は凍結規約 ⟹ 変更は `koubou157f-greedy-v3` の versioned lane でのみ・遡及なし(D29-FRZ)**。
- **札 3 / 札 4**: **保留**。E4 $=Q_0\times B(2,3)$ の同定が candidate であり、外れると数値見積りが全滅する(deck も自認)。**同定が確定してから再 screening**。

---

## 6. 組み合わせ・実装順・benchmark ゲート

### 6.1 倍率の合成(乗算できるもの/できないもの)

| 組 | 合成 | 理由 |
|---|---|---|
| 7 × 2 | **乗算可** ≈ 2 × (3〜6) = **6〜12×** | 直交(対称分解 vs 表現)|
| 7 × 1 × 6 | **乗算可** ≈ 2 × (1.5〜3) × (1.3〜2) | 世代数と次元は独立 |
| 2 × 5 | **乗算不可**(§2.3) | 同じ 87% を攻める |
| 全採用(7,2,1,6) | **概算 8〜20×**(19 分/世代 → **1〜2.5 分/世代**) | 5 は条件付き後乗せ |

### 6.2 ★ benchmark ゲート(採否の一次判定)

```text
BENCH-GATE koubou157f
INPUT   157en checkpoint (同一 SHA pin) / 同一 target6 / 同一 qstar
RUN     g1→g8 を新旧で replay(同一入力・同一世代番号)
MEASURE (a) wall_clock_per_generation      (b) generations_to_state(rank 54, inconsistent)
        (c) final_basis_semantic_digest
ACCEPT  exact lane : (c) がバイト同一 かつ (a) の総和 < 0.5 × 159.6 分
        sketch lane: exact 再生後の (c) が一致 かつ (a) の総和 < 0.5 × 159.6 分
KEEP    0.5× ≤ 総和 < 1.0 × 159.6 分 ⟹ 探索継続(採用保留)
REJECT  総和 ≥ 1.0 × 159.6 分 ⟹ 当該札を落とす(研究者裁定「遅くなったら意味がない」)
```

### 6.3 実装順(最小リスクから)

1. **`koubou157f-iota-v1`**(§3・1 job・既存入力のみ)— 通れば無料の 2×。落ちても構造情報。
2. **`koubou157f-analytics-v1`**(§4.3 + 札 6 の後付け集計・**計算ほぼゼロ**)— 札 1/6 の生死を既存 receipt だけで決める。
3. **`koubou157f-sketch-v1`**(§1.6・本命)— T-63 の既知値(first block rank gain 11・rank 54・inconsistent)を較正ゲートに使う。SK-A / SK-B を実装規約として先に凍結。
4. **`koubou157f-shard-v1`** — 3 の後、incremental がまだ支配的なら。**先に $a$(apply 比)を実測**。
5. 札 3/4 は E4 同定の確定待ち。

---

## 7. D29-FRZ prereg 述語

| ID | 述語 | PASS | FAIL(=札を落とす) |
|---|---|---|---|
| **FRZ-I1** | `equivariant` (ι 同変性) | true ⟹ 札 7 発火 | false ⟹ 札 7 死・FC-21-B4 は閉じる |
| **FRZ-B1** | 8 本束の ACTIVE 和集合 / 568 | > 1.3 ⟹ 札 1 発火 | ≤ 1.1 ⟹ 札 1 死 |
| **FRZ-B2** | 724 候補中の $\Gamma_{\rm cube}$ 該当率 | > 0 ⟹ 札 6(c) 発火 | = 0 ⟹ 札 6(c) のみ死((a) は生存)|
| **FRZ-S1** | sketch が T-63 を再現(rank gain 11・rank 54・inconsistent) | 一致 | 不一致 ⟹ 実装バグ(再検・棄却でない)|
| **FRZ-S2** | `separator_exact_verified` | true | false ⟹ **格付け禁止**(SK-B 違反) |
| **FRZ-S3** | `false_positive_events` | 0(または $k$ 倍増で解消) | 頻発 ⟹ $k$ 選択の誤り |
| **FRZ-H1** | apply 比 $a$ | ≥ 0.85 ⟹ 札 5 発火 | < 0.70 ⟹ 札 5 死 |
| **FRZ-G1** | BENCH-GATE 総和 | < 0.5 × 159.6 分 | ≥ 1.0 × ⟹ 該当札を落とす |

---

## 8. 申告

- 手計算で検証: 補題 SK-1(線形性のみ)、偽陽性 $3^{-(k-r)}$ の導出($\mathbf F_3^k/\pi W$ の次元)、$k=8192$ の 2-bit パックが 2 KB(154-byte より大)であること、Amdahl 上限 $1/0.13=7.7$、shard 倍率表、char 3 での $2^{-1}=2$、札 1 停止条件 (ii) の反例(cokernel 次元 ≫ $d$)。
- **deck への訂正 3 件**: 札 2 の加速理由(サイズでなく記号的簿記の消滅)と Amdahl 上限・SK-A(translate 先閉じ)・SK-B(separator の exact 再検証)。**札 1 の停止条件 (ii) は不健全**として訂正。
- **保留**: 札 3 / 札 4(E4 同定 candidate)。
- **UNKNOWN**: apply 比 $a$、束の限界効用、ι 同変性、$\Gamma_{\rm cube}$ 該当率 — いずれも §6.3 の 1・2 で決まる。
- Sol のファイルは不変更・入力は 157en checkpoint の SHA pin 継承・lane は `koubou157f-*`。
- **B4-A / B4-B いずれも宣言していない。**

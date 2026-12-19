# G_dyn 外征 完結索引(2026-08-26・裁定 1708/1709)

**身分**: ピボット探索として誕生(8/25・裁定簿 1660 番台)→ **撤退・完結**(8/26・研究者方針 1707 の事前登録基準どおり発火 = 1708)。資産は再開可能な形で本索引に固定。

## 0. 対象の定義(一行)

G_dyn = Out(F̂₂) を**全 Belyi-extending 写像**(Wood math/0304489)の仮想自己準同型族 ψ_φ の正規化で切る部分群。井原の精密化: G_ℚ ⊆ ĜT∩G_dyn ⊆ ĜT の右包含が真か。**空席 = 白**(遠征報告 = 非公開資料の参照先を省略)。

## 1. 撤退判定の記録(事前登録 → 発火)

- 事前登録(裁定 1707): 続行 = C3-B で |DYN| ⊊ |Im(R)|(真の切断)or 同格の発見/撤退 = 切断ゼロ+ブロッカー続発。
- 発火材料(1708): **FLIP-2SQ 初測定 = (|GT(N_c)|, |DYN²sq|, |Aut(H_T/K)|) = (12, 12, 1152) 切断力ゼロ**+**G10 破壊対照が判定を変えず(ψ_T 誤指定でも 12/12 飽和 = この規模のテストに判別力なし・第三の疑義)**+ブロッカー 3 連発(G8-DEAD 空虚 → Core 爆発 → 判別力なし)+Λ 天井テスト不発(3→9 に細り停留せず)+fr は Windows 版コンポーネント欠損で不能。

## 2. 定理資産(格付き)

| 定理 | 内容 | 格 |
|---|---|---|
| DYN-NOGO | 一窓の力学テストは原理不可能(G-1∧G-2 矛盾・一般補題) | falsifier 照合済 |
| VE-NOGO⁺/VE-COF | 等式 4 本(NH=G₀ 等)・(G-2) 窓族は ker ψ を含み cofinal 不能(Belyi は d>1 で自動)⟹ 固定窓族は死 = **必要条件**(移動標的が機能する保証ではない) | falsifier 照合済(witness 手検算) |
| A4-UNIQ | F₂/N≅A₄ の核は位数型で一意(4 型各 1 核・Aut 自由作用)⟹「C₃ で尽きる」「576」は定理 | 機械裏取り済 |
| GT-STAB | χ∈Ẑ^× ⟹ ĜT は H_T を保つ(ĜT-安定 ≠ S₃-安定) | 機械裏取り済 |
| G8-DEAD | 対 (N₁^sym, ψ_T) は空虚が強制(χ の台 = ∞ 慣性 6 個・ν∘ψ_T が全部殺す = 台非交差) | 機械裏取り済 |
| CORE-FLOOR | F₂-正規・ψ(N)⊆N_c なる N の床 = Core(ψ⁻¹(N_c))(安い正規部分群は存在しない・Core は level-2 塔の密輸) | paper proof |
| ABEL-CEIL | 標的可換なら [F₂:C] = d·p^ρ(実測 26,244 vs 非可換 5.28×10¹²)+G18 = O(1) 事前費用判定 | 機械裏取り済 |
| FLIP-BOUND | 妥当な二窓対では標的は細窓の d=12 倍以上粗い(FLIP の内在的代償) | paper proof |
| O-RH | O 側分岐は RH で一意(r=12・全 e=2)= 因数分解不要 | falsifier 発・数学者再検算 |
| **[DYN-CEIL]** | **ker(F₂→IMG(T)) ≠ 1 無条件** — [Nek05 Thm 5.5.3](IMG contracting・二次二重確認・原典未見)+[0802.2554 Thm 4.2](contracting ⟹ 自由部分群なし)⟹ **単一写像の塔に分解能天井・族水準のみが無限分解能の可能性** | literature-backed(v2.4 で一次照合) |
| 教訓(型非対称) | (3,3,2) の非対称が 3⁵ 欠損・576・G8-DEAD の 3 連根因 = **mod-p 可換水準は力学に盲** | 実測+証明 |

## 3. 文書・証明書・文献

- 定義正本: scratchpad/gdyn_definition_draft_v1 → v2 → v2_1 → v2_2 → v2_3 → **v2_4(sha16 dcd3973d19d0a4ee・DYN-CEIL 一次照合済[未見リンク = Nek05 Thm 5.5.3 のみ]・引用番号衝突警告[三分岐 = survey Thm 3.5 = 0802.2554 Thm 3.3]・T/O 非多項式共役の機械判定・§5/§8.2 更新)** → **終端版完成(sha16 9cdc6f75d0ab542f・68,240B・§10 = 撤退宣言+C3-B (12,12,1152)+G10 不感応+Λ 3→9+再開条件 4+UNKNOWN 6)**。git 追跡済。
- **文献要請 DYN-L2(記録のみ・凍結中)**: Nek05 書籍 Thm 5.5.3 の原典(expanding ⟹ contracting の証明+expanding covering の定義)— 再開時か研究者指示で執行。取得すれば DYN-CEIL は literature-backed → paper-proof へ昇格可能。
- 測定 spec: gdyn_t_measurement_spec_v1 → v1_1 → v1_2 → **v1_3**(sha16 a5f961292835e5c5・CORE-FLOOR/ABEL-CEIL/FLIP-2SQ/G18)。
- cert: search/certs/gdyn_p_dyn1prime_stage12_v1(z² 較正+|GT(N₁)|=8)・stage2_v2(|Q₂|=2²⁶·3⁸・pin 24/24)・v3(G8 FAIL 独立再現)・v4(G16 完全 PASS・Core 爆発実測)・**v5(3 数組 (12,12,1152)・G10 不感応・Λ_N₂={m≡n mod 9}・fr 切り分け)**。
- 文献(papers/・LEDGER 2026-08-26 記載): wood-math0304489・nekrashevych-img-survey-lms387・nekrashevych-0802.2554・bkn-0802.2837(+lochak-nakamura-schneps-2602.12462 = 空席確認用)。
- 較正定数: |F₂/N₁^sym|=576 [576,8664]・|H̄|=48 [48,50]・|GT(N₁^sym)|=8・|Q₂|=2²⁶·3⁸(rank 7)・Λ_N₁={m≡n mod3}・Λ_N₂={m≡n mod9}。

## 3.5 後継問題(v2.4 §9.6 起票・UNKNOWN・この外征の最良の遺産候補)

$$\bigcap_{\varphi\ \text{Belyi-extending}}\ker\bigl(F_2\twoheadrightarrow\mathrm{IMG}(\varphi)\bigr)\overset{?}{=}1$$

**G_dyn 族が無制限分解能を持つための必要条件**(共通核が非自明なら族全体に共通の天井)。個々の ker≠1(DYN-CEIL)は共通核の非自明性を**含意しない** ⟹ DYN-CEIL は族水準を否定していない。設計三段:「一窓は死(DYN-NOGO)→ 一塔は有界(DYN-CEIL)→ 族が本体」。再開するならここから。

## 4. 再開条件(いずれかが立てば)

1. **可換盲を破る検査系**: mod-p 可換化を経由しない有限窓不変量(非可換指標・高次交換子層)で G10 級破壊対照が**判定を変える**設計が出ること。
2. **族水準の定式化**: 単一塔でなく複数写像(T+O+…)の同時 lift 条件で切断が数値的に現れる見込み(DYN-CEIL は単一塔のみの天井)。
3. **計算環境**: fr の完全版(Linux/GHA)で IMG 機構が動き、nucleus 経由の判定が実際に走ること。
4. 文献側で IMG↔Galois の新結果(Nakamura 系の動き含む)が空席を変えること。

## 5. 未測定のまま打ち切った項目(UNKNOWN として保存)

S₃ 三重交叉の実測(積上界 576·3²¹ のみ)/Q₃^ab(次数 1728 推移系のインフラ要)/O 側(S₄ 版 A4-UNIQ・軌道長 6 の可能性)/V₄¹² ⊆ Θ(H_T) の導出/ψ_{z²} 降下の機械確認/Nek05 Thm 5.5.3 の原典確認(書籍未入手)。

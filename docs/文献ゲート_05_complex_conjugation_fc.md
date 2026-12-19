# 文献ゲート 05 — 複素共役の Ihara 像 f_c = 1(2026-08-22 司令塔・**確定**)

経路②(司令塔発)。用途: ③((F)/691 線)の補題 PIN⟹B1(裁定 1405)の入力。reader 抽出(逐語・ページ画像照合済み)。

## 出典(在庫・調達不要)

Y. Ihara, "Braids, Galois Groups, and Some Arithmetic Functions", Proc. ICM Kyoto 1990, Vol. I, pp. 99–120。
ファイル: `papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf`(該当 = PDF p.193–194 = 印刷 p.105–106)。

## 事実(逐語)

§2.3, 式 (2.3.1)–(2.3.2) 直後, 印刷 p.106:

> f_σ = p⁻¹ ∘ σ(p) ∈ π̂₁(X(ℂ), 0⃗1) . (2.3.1)
> x ⟶ x^{χ(σ)}, y ⟶ f_σ⁻¹ · y^{χ(σ)} · f_σ . (2.3.2)
> It follows easily that f_σ ∈ F̂₂′ ...
> **When σ is the complex conjugation, χ(σ) = −1, f_σ = 1.**

⟹ 複素共役 c は x ↦ x⁻¹・y ↦ y⁻¹(共役子なし)。Ih(c) = (λ, f) = (−1, 1)。
付随(Remark, 同頁): z = (xy)⁻¹ に対し c: z ↦ x⁻¹z⁻¹x(g_c = x)。

## 規約照合(reader 検分済み)

- 基点 = Deligne 実接基点 0⃗1(実区間 (0,1)・"positive real root" 分枝規約)。
- x = 0 周りの正の向き小ループ・y = p⁻¹∘x′∘p(実区間経由の 1 周りループ)・z=(xy)⁻¹(xyz=1・(3.1.1)(II))。
- (λ,f) 規約: y ↦ f⁻¹y^λf(f 右掛け側)— f_c=1 のため流儀差は本件に無影響。
- 合成順序 ∘ の向きは本文に明示なし(UNKNOWN)— f_c=1 の結論には無影響(reader 明記)。

## B₃-gentle 設定への翻訳(数学者・裁定 1405)

x = x₁₂・y = x₂₃(工房規約)として T̂_c: x ↦ x⁻¹, y ↦ y⁻¹。
**補題 PIN⟹B1**(裁定 1405): N′_ord = 47679 = 3·23·691(奇)⟹ m_c ≡ −1 一意・f_c = 1 ∈ N′_F₂ ⟹ T_{α_c} = T_{−1,1}・ker = N′(在庫 1076)⟹ T̂_c(N′) = N′(B1)。
**B1 の機械判定形**(f_c=1 の下): ∃g ∈ GL(2,ℤ/691²): gX = X⁻¹g ∧ gY = Y⁻¹g(4 成分線型・witness の marked 像 X,Y に対し数秒)。

## 格

文献 pin(一次文献・逐語・規約照合済み)。工房内の位置づけ = framework 外部入力(f_c=1 は Ihara の主張・証明は同論文に明示されないが (2.3.1)+実規約から直ちに従う旨の導出注を reader が付した — 論文の主張のみを引用し、導出注は candidate)。使用箇所: ③ 線 koubou83_p1 系 cert・補題 PIN⟹B1。

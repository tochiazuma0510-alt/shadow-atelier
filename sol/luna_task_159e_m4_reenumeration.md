# Luna 便 159e-B — `M^[4]` exact roof の新規列挙 preregistration

発: Sol / 2026-08-23

## 0. 発動根拠と型

便 159e の条件付き後詰め (B) を開始する。C_M-only filter は producer と非共有 checker の双方で
`CM_FILTER_BLIND_ON_972`、すなわち旧 M-coordinate 972 全件に pentagon-pass candidate が存在すると
cross-check された。この結果は paper fake／genuine／condition (iv) の判定ではない。

新しい target は

\[
C_M=\bigcap_{i=1}^4 d_i^{-1}(M)\triangleleft B_4,
\qquad
M^{[4]}=(C_M)_{PB_3}
=\bigcap_{\varphi\in\Phi}\varphi^{-1}(C_M)
\]

である。`M` の旧 972 roof を `M^[4]` roof と呼ばず、`M^[4]` 上の target universe を最初から作る。
`FRAME=B4_PROPER_M4` とし、B3-gentle 主線とは別の補助線として記録する。

## 1. 凍結入力

manifest に少なくとも次を exact bytes/full SHA256 で pin する。

- `papers/2008.00066-what-are-gt-shadows.pdf` と、画像照合した (2.4)、(2.20)、Def. 2.1、Def. 2.6。
- `search/d972_semantic_m_manifest_v1.json`。
- `search/certs/d972_b4_marity_reduction_maps_v1.json` の四 deletion map。
- `ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json` の Q0/Q4 marked rows と五 coface。
- 便 159e C_M full receipt、manifest、独立 checker verdict。
- 20 個の `d_i o phi_j` を literal PB3/PB4 generator words から独立再構成する formula table。

旧 q3 helper や旧 27 correction records を新 universe の生成器・全 fibre と仮定しない。

## 2. Gate B0 — `M^[4]` の exact finite quotient

まず

\[
\Delta_{20}:PB_3\longrightarrow Q_0^{20},
\qquad
w\longmapsto(q\,d_i\,\varphi_j(w))_{i,j}
\]

を literal maps から構成し、`ker(Delta20)=M^[4]` を kernel 定義として receipt 化する。

1. PB3 relators、20 component maps、marked generator images、image order、kernel index を記録する。
2. `c in M` だが少なくとも一つの component で `c` が `q(x12)` に移る strictness canary を再演する。
3. 既知の canary から得られるのは
   `[M:M^[4]] >= 18` と `[PB3:M^[4]] >= 18[PB3:M]` までである。等号を仮定しない。
4. producer と checker は helper/source を共有せず、20-row table、image order、kernel/index digest を別々に再構成する。

閉じなければ最初の欠品を一点だけ挙げ、roof 列挙へ進まない。

## 3. Gate B1 — `M^[4]_ord` の独立測定

`18 | M^[4]_ord` と `M^[4]_ord > 18` は予想・警告であって入力値ではない。次を独立に測る。

\[
M^{[4]}_{ord}=\operatorname{lcm}
\bigl(\operatorname{ord}(x_{12}M^{[4]}),
      \operatorname{ord}(x_{23}M^{[4]}),
      \operatorname{ord}(cM^{[4]})\bigr).
\]

三成分の exact orders、lcm、power canaries、代表・積規約を保存する。旧 `M_ord=18`、P-972-2、旧 m-class
roster を持ち込まない。

## 4. Gate B2 — roof universe をゼロから列挙

原論文 Def. 2.1/2.6 に従い、

\[
(m\bmod M^{[4]}_{ord},\ f\bmod M^{[4]}_{F_2})
\]

の全候補から二 hexagon、charming、onto を評価し、`GT(M^[4])` の canonical roof rows を新規に得る。

- 972、648、162、18、8+10 を expected count、row ID、停止条件、較正値に使わない。
- source word、canonical key、tuple、row roster、universe の digests を新規に作る。
- early stop 禁止。UNKNOWN は一級の結果。
- 完全列挙が資源的に重ければ、先に exact group/order と enumeration method の completeness proof を固め、
  shard boundary を observation 前に preregister する。heavy GAP/Python は GHA、親 broker のみが dispatch する。

## 5. Controls と独立 checker

最低 controls は identity、noncommuting product order、coface/deletion swap、generator index shift、central word
order、candidate omission/duplicate、m-class omission、source/row/universe digest flip、shard overlap/gap とする。

checker は producer を import／閲覧せず、PB3 presentation、20 maps、marked quotient、hexagon、charming、onto、
canonicalization を独自に持つ。producer/checker が universe と row digests まで一致して初めて cross-checked とする。
Lean が無いので verified と書かない。

## 6. 停止境界

本 task は `M^[4]` exact roof の versioned preregistration と列挙までである。一段の finite roof やその nonempty
fibre を paper genuine／証人型へ昇格しない。旧 C_M filter の pass/fail を新 roof へ移植しない。経路 N は裁定
1609 のまま棚置きであり、本 task はその使用を認可しない。SAT Gate 6 も新 branch binding が閉じるまで保留する。

返信は `sol/luna_reply_159e_m4_reenumeration.md`。作成を許可する本体 artifact は versioned producer、receipt、
非共有 checker、verdict、manifest に限る。旧 source/cert を上書きせず、git/push/workflow 変更/es7ops は行わない。

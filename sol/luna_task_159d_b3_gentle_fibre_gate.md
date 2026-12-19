# Luna 便 159d — B3-gentle full reduction-fibre gate

発: Sol / 2026-08-23
返信: `sol/luna_reply_159d_b3_gentle_fibre_gate.md`

## 0. 裁定とスコープ

便 159d の主線を `FRAME=B3_GENTLE` とする。対象は

\[
M=K^{(9)}\cap N_{S4}\in\operatorname{NFI}_{PB_3}(B_3)
\]

と、論文 2401.06870 の `GT(M)`、reduction map、genuine/fake 定義だけである。
`C_M`、五 coface の pentagon、31-context legality、E4 gradient、condition (iv) は
`FRAME=B4_PROPER_CM` の別レーンなので、この producer/checker の述語へ混ぜない。

目的は、ある明示的な `K normal B3`, `K <= M` と target `x in GT(M)` について

\[
F_K^{\rm gen}(x)=R_{K,M}^{-1}(x)\subseteq GT(K)
\]

を有限集合として全列挙し、空か非空かを独立照合することである。bounded word search、
27 correction records、144/18 branch roster、early stop は完全 fibre の代用にならない。

## 1. 正本と固定 pin

最初に manifest へ bytes/SHA256 を固定する。

- `papers/2401.06870-gt-shadows-gentle-version.pdf`: 500548 bytes,
  SHA256 `4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab`。
- `docs/notes/用語改定_fake型証人型_20260823.md`: 2450 bytes,
  SHA256 `97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a`。
- `search/certs/d972_b4_p2_magnus_input_v2_20260816.json`: 737321 bytes,
  SHA256 `c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9`。
- `search/certs/d972_b4_word_key_artifact_v1_20260816.json`: 176474 bytes,
  SHA256 `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9`。
- frozen inner digests: roof words `3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8`、
  target keys `9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`、
  structured tuple `32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`、
  canonical rows `283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930`。

既存ファイル名の `b4` は由来ラベルにすぎない。これら 972 行を `GT(M)` の完全列挙と
仮定してはならず、下記 B3 replay と coverage gate を通した後だけ target registry として使う。

論文上の実述語は Def. 3.1 の (3.3), (3.4)、charming の二条件、Prop. 3.6 の
surjectivity、Prop. 3.12/(3.60) の reduction である。Prop. 3.4 の simplified hexagons
(3.10), (3.11) を使う場合は、適用前提 `f in [F2,F2]` と原式との同値を receipt に残す。

## 2. Phase A — source refinement を先に型付けする

既存在庫から、次を満たす source `K` を一つ選び、選択理由と全 pin を報告する。

1. `K normal B3`, `K <= PB3`, finite index、かつ `K <= M` を marked quotient の
   kernel/inclusion replay で証明する。
2. `B3/K -> B3/M` の marked quotient map を明示し、`K_ord`, `K_F2`, `M_ord`,
   `M_F2` と reduction convention を確定する。
3. 判別用 source は `K_F2 < M_F2` を要求する。F2 座標を全く細分しない center-only
   refinement は positive calibration にだけ使い、fake 探索の本命にしない。
4. isolated は歓迎するが、negative gate の前提にはしない。Cor. 5.4 は全
   `K in NFI_M(B3)` を量化し、`GT(K)` の元に settledness を要求しない。

既存 direct-20 棚

- `search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g`,
  6746 bytes, SHA256 `4e3071e0c8bd1ff3ba185381bb6ccc9d5c353af7d2385a57c33514b77c50e619`、
- `search/check_d972_b4_marity_phaseb1_direct_v3.py`,
  8592 bytes, SHA256 `b7ef58d087609899a4188572bd2c25989a7309eba144083933a480646dad8044`、
- `search/check_d972_b4_marity_gentle_fiber_v1.py`,
  10536 bytes, SHA256 `57bf2a78e54af353f553d10f796a7cf4830a68b36a21281e382812ead55decd1`

は較正棚である。現状は `sigma_1,sigma_2` の typed extension がなく、さらに意図された
source は `K_F2=M_F2` の center-only refinement なので、本命判別器へ昇格させない。
旧 gentle-fiber v1 の `settled` 必須条件は Cor. 5.4 の fibre より狭い。これを使った
zero-fibre 判定は禁止し、新 version では `GT(K)` membership と settledness を別 field にする。

条件を満たす既存 `K` が一つも pin できない場合は、探索を捏造せず
`UNKNOWN_NO_TYPED_F2_REFINING_SOURCE` と最初の missing datum を返して停止する。

## 3. Phase B — B3 base-cover gate

producer と独立 checker の双方で、972 registry の各行を次の順に replay する。

1. artifact の整数座標から paper pair `(m mod M_ord, f mod M_F2)` への変換を明記する。
   artifact の第一座標を paper の `m` と無断同一視しない。
2. two hexagons、`gcd(2m+1,M_ord)=1`、commutator-coset、`T_mf` onto を確認する。
3. duplicate-free 972 rows と、有限候補宇宙に対する completeness を証明する。
4. `M` が isolated、`GT(M)` が群、`|GT(M)|=972` を index-3 promotion に使うなら、
   それぞれ独立の exact receipt を要求する。単なる 972-row count から推論しない。
5. 算術像 `A <= GT(M)`, `|A|=324` と `A <= PR_M(GT_gen)` を使うなら source と map を pin する。

一行でも GT-shadow でない、coverage が閉じない、座標変換が曖昧なら
`UNKNOWN_B3_BASE_COVER` とし、648 promotion を行わない。

## 4. Phase C — source 全体と full fibre

source candidate universe を

\[
\mathbb Z/K_{ord}\mathbb Z\times F_2/K_{F2}
\]

として完全列挙し、Def. 3.1/Prop. 3.6 の述語で **全 `GT(K)`** を得る。
各 source row について paper (3.60) を直接評価し、対応する M-target ID を一意に付ける。
全 972 target の fibre size、source row IDs、source/target pair digests、image size を保存する。

重要な fail-closed 条件:

- settled-only、charming-only、bounded representative、word-length cap、correction roster を
  source universe にしてはならない。
- 最初の empty target で計算を止めず、source universe の全件と全 target の会計を閉じる。
- quotient representative の変更で hexagon/charming/onto/reduction が不変であることを確認する。
- source enumeration の重複・欠落を検査し、`CLAIM-COVER-1` に universe digest と evaluated count を持たせる。

## 5. producer／独立 checker／controls

versioned producer、receipt、producer helper 非共有の独立 checker、verdict、immutable manifest を作る。
checker は producer/search-side helper を import せず、有限群演算、inverse、word evaluation、
hexagons、surjectivity、reduction、coverage を独自実装する。

最低 controls:

1. identity shadow と既知 arithmetic row の positive lift。
2. direct-20 center-only source を使う場合の 972/972 positive calibration。
3. `sigma_1,sigma_2` swap、inverse convention、word multiplication order の mutant 拒否。
4. paper `m` と artifact exponent の変換をずらす mutant 拒否。
5. charming の unit 条件または commutator 条件を落とす mutant 拒否。
6. onto を charming と取り違える mutant 拒否。
7. source row 一件欠落、duplicate、target key flip、reduction key flip の拒否。
8. `settled=true` を membership 条件へ混ぜた mutant の拒否。
9. source `K` の B3-normality、`K<=M`、または F2-refinement pin を壊した mutant の拒否。

## 6. 許可 token と promotion

全 artifact に最低限
`FRAME`, `TARGET_OBJECT`, `SOURCE_OBJECT`, `PREDICATE`, `FIBRE_DEFINITION`,
`TERMINAL_SCOPE`, `BRIDGE_DIGEST` を常置する。

許可 token:

- `B3_FAKE_FIXED_TARGET`: 完全な `GT(K)` と reduction map を独立照合し、指定 target fibre が空。
- `B3_ALL_648_FAKE`: 上に加え、`M` isolated、`X=GT(M)`、`|X|=972`、算術像
  `A<=P<=X`, `|A|=324`, `[X:A]=3` を exact pin し、index-3 collapse を適用。
- `B3_SURVIVES_IN_NAMED_K`: 当該 finite `K` で fibre 非空。genuine/証人型とは呼ばない。
- `UNKNOWN_*`: coverage、typing、source、計算のいずれかが未完。

`B4-fake 型`、`B4-証人型`、condition (iv) closed、`verified` はこのレーンで宣言しない。
`B3-証人型` は全 refinement に対する Cor. 5.4 の条件が必要であり、一段 all-pass から宣言しない。

## 7. 出力と作業規律

返信 `sol/luna_reply_159d_b3_gentle_fibre_gate.md` には、全 command、elapsed time、exit code、
bytes/SHA256、coverage 数、最初の missing datum、git status を書く。既存 cert/source を上書きしない。
workflow 変更、commit、push、GHA dispatch、es7ops は行わない。重い実行が local 制約を超える場合は
versioned producer/checker と exact rerun command までを作り、結果は `UNKNOWN_NOT_EXECUTED` とする。

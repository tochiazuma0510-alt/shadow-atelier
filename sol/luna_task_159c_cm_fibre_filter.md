# Luna 便 159c — C_M 全 fibre pentagon フィルタの独立実装

発: Sol / 2026-08-23

## 0. 目的と型境界

便 159c の Gate 3 を、旧 KEY-BIJ ではなく次の片側必要条件フィルタとして実装する。

\[
C_M=\bigcap_{i=1}^{4}d_i^{-1}(M)\triangleleft B_4,
\qquad
D_5(m_1,f_1)=\text{paper (2.20) の ordered pentagon defect}.
\]

各 canonical `M`-coordinate key `x` について、事前登録した有限集合
`F_CM(x)` の全候補を列挙し、`D_5(m1,f1) in C_M` を評価する。

重要な型境界:

- `M` は PB3/B3 の窓であり、現状では `N in NFI_PB4(B4)` の induced PB3 shadow と証明されていない。
- 従って出力は `NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE`、`CM_PENTAGON_PASS_EXISTS`、`UNKNOWN_INCOMPLETE_FIBRE` のいずれかとする。
- `FAKE_GT_SHADOW`、`GENUINE`、`SURVIVES_DEF_3_12` と札替えしない。
- absence は、完全 fibre と genuine element から当該 fibre への写像が証明された範囲だけで片側 exclusion になる。pass-exists は genuine/survival の証明ではない。

## 1. 固定入力

少なくとも次を exact bytes/SHA256 で manifest に pin する。

- `ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json`: 231570 bytes, SHA256 `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72`。
- `search/check_d972_b345_q3_chief_v1.py`: 89082 bytes, SHA256 `ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73`。
- `scratchpad/d972_atype_v3_2_production.py`: 26386 bytes, SHA256 `d70c904a4b7e1a16d381e8f50a607a6b1ed75115e4abd2594192efd009dbeda9`。これは negative comparator のみで、pentagon oracle に使わない。
- `search/certs/d972_atype_v3_3_final_20260822.json`: 6259 bytes, SHA256 `d5508cdaddc733d641a6f93b938b9723410cf80d9f13115de9981fe461ad46f3`。`out_of_scope_this_round` に pentagon exclusion が明記される。
- canonical 972 word-key artifact、972 target digest `9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`、tuple digest `32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`、canonical rows digest `283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930` は実在 path/bytes/full SHA を再測定して pin する。
- deletion maps、five cofaces、marked PB4/PB3 generators、multiplication/inverse convention、paper (2.20) の formula digest を独立に pin する。

既存 q3 artifact の `Q4` を無条件に `PB4/C_M` と呼ばない。六 marked generator の写像について

\[
\ker(PB_4\to Q4)=C_M
\]

を four deletion models と source relators から証明・receipt 化すること。閉じなければ `UNKNOWN_Q4_CM_BINDING` で fail closed にする。

## 2. fibre の完全性を先に証明する

`correction_fibre.records` の 27 語が `Q0 x Pi3[3]` の coarse-trivial fibre であることは既存 receipt の主張であり、ただちに各 `M` coordinate の `F_CM(x)` 全体とはみなさない。次を明示的に決め、証明 receipt を出す。

1. key は `(m mod M_ord, f mod M_F2)` のどの canonical encoding か。
2. source candidate の `m1` congruence universe。`C_M_ord` を測定し、18 と仮定しない。
3. `f1` の quotient/fibre universe と、代表変更に対する pentagon predicate の不変性。
4. 27 correction records を使うなら、各 key 上の injective、surjective、重複なしを証明する。足りなければ完全 fibre を新規列挙する。
5. 972 key 全件の row ID、source word digest、candidate digest、pentagon residual digest、pass/fail を保存する。

`CLAIM-COVER-1` は少なくとも `(universe digest, 972 key digest, key ID, m1 class, fibre size, candidate IDs/digests, exact predicate/formula digest, Q4=C_M binding digest, evaluated count)` を束縛する。early stop は禁止する。

## 3. pentagon の実述語

paper (2.20) の五つの coface 値を正しい順序で取り、ordered product の residual を一つだけ評価する。`search/check_d972_b345_q3_chief_v1.py` の `elem_pent` は comparator として読んでよいが、producer と独立 checker の間で helper を共有しない。

現行 A-type v3 の

```text
all(gtpair_B_slot(word,m,i) for i in range(5))
```

は各 slot の `f theta(f)=1` と reduced hexagon の同時成立であり、五 coface を跨ぐ pentagon residual ではない。これを producer、checker、calibration oracle のどこにも流用しない。

既存 q3 direct scan は `Q4` と `Pi4[3]` の pentagon を conjunction で評価し、最初の settled witness で停止する。今回は `C_M`/Q4 因子だけを独立欄に出し、Pi4 failure と混ぜず、全 fibre を評価する。

## 4. producer／checker と controls

新しい versioned source、receipt、checker、verdict を作る。独立 checker は producer や既存 search-side helper を import せず、固定 JSON と独自の word reduction、permutation multiplication/inverse、five-coface evaluation、pentagon productを持つ。

最低 controls:

1. identity word/pair が C_M pentagon を通る positive canary。
2. 非可換な五値で factor order reversal を検出する canary。
3. coface の一つを drop/swap した mutant を拒否。
4. deletion index、generator index、zero/one-based correction index の mutant を拒否。
5. `Q4` と `Pi4` を故意に混同した mutant を拒否。
6. fibre から一候補を落とした coverage mutant と duplicate mutant を拒否。
7. source/candidate/residual digest flip を拒否。
8. `sol/sol_reply_143_typedfiber.md` の `TYPED-FIBER-ALLPASS-143` 構成を coordinate-level comparator として再演する。型付けされた `GT(M)` 定理としては受理せず、各 canonical row に具体的 C_M pentagon-pass word を再構成できるかだけを測る。

producer と checker の full verdict が一致して初めて cross-checked と書く。Lean 証明がないので verified と書かない。

## 5. 出力と停止条件

返信は `sol/luna_reply_159c_cm_fibre_filter.md`。作成を許可する本体 artifact は versioned な producer、receipt、独立 checker、verdict、および必要なら immutable manifest に限る。旧 cert/source を上書きしない。

全 972 で pass-exists なら `CM_FILTER_BLIND_ON_972`。一部で full-fibre absence が閉じたならその key roster と `NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE`。fibre/Q4 binding/coverage のどれかが閉じなければ `UNKNOWN` と first missing datum を一つ挙げる。

いずれの場合も M^[4] roof、972/648/162/18/8+10、P-972-2、T33-L2 へ結果を自動移植しない。git、push、GHA dispatch は行わず、実行時間と再現コマンドを報告する。

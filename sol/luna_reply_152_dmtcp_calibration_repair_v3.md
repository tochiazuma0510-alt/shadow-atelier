# Luna reply 152 — DMTCP calibration repair v3 (fail-closed)

## 判定

`BLOCKED_EXACT_MARKED_FP_PRESENTATION_WITNESS_ABSENT`。今回の成果物は、巨大な
Todd--Coxeter 表を再び作らず、exactness を遅延させたまま A を解放しない
versioned preflight と manifest である。したがって A/B の terminal はどちらも
許可しない。Python の構文・静的 self-test だけを実行し、GAP は実行していない。

## 失敗の固定

run `31962852940` の v2 independent calibration は、producer の
`q_relators` から `FQ/<q_relators>` を作り、`Size(Q)` で有限性・位数を確認する
経路だった。実行は約 2 時間 45 分後に
`CosetTableDefaultMaxLimit=4096000` で fail-closed し、calibration artifact は
生成されなかった。これは「有限であることが未証明」であって、非存在や A の
否定ではない。

v2 は `.github/workflows/d972-dovetail-v2.yml` の
`MANIFEST_V2/PRODUCER_V2/CHECKER_V2` 固定参照である。そのため workflow YAML を
変更しないという今回の制約下では、v3 を実際の campaign driver として dispatch
することはできない。この reply はその制約を隠さず、既存 v2 の terminal 判定を
置換しない独立 preflight として納品する。

## 追加した versioned artifacts

- `search/check_d972_dovetail_v3.py`
- `search/d972_dovetail_manifest_v3.json`

checker は `CALIBRATION_PENDING` の state と producer の `q_relators` を読み、
SHA-256 と件数を収めた bounded receipt
`d972-independent-calibration-deferred-v3.json` を出力する。ただし
`--witness` が与えられても、GAP 計算を実行せず envelope の binding だけを検査
する。receipt の固定項目は次の通りである。

```text
schema                  d972-independent-calibration-deferred/v3
search_unlock_authority false
terminal_A_allowed      false
terminal_B_allowed      false
gap_invocation          forbidden
```

manifest は base v2 manifest の SHA-256
`c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace` に固定し、
さらに frozen search-input SHA
`48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969` と DMTCP
contract SHA
`1044311458e44b0e7e0639e0bde2e39ad546946b74f09aa85d4dca471085fac1` を v2 から
再 bind する。
以下を要求する。

1. exact marked fp-presentation witness が unlock 前に必須。
2. `q_relators` の SHA/count と witness が bind される。
3. 独立 k=1,2 scan receipt と既存 v2 DMTCP/checker seals が必要。
4. `FQ/<relatorsQ>` の巨大な size/Todd--Coxeter calibration は v3 では禁止。

## exact witness の必要条件（未実行の設計）

checker が受理する envelope の schema は
`d972-exact-marked-fp-binding/v1` である。将来の GAP lane は、frozen v2 lane の
定義した explicit `BQ`（G9 の order 2916 と P4 の order 504 による order
`8,817,984` の marked two-generator image）を独立に再構成し、次を一つの
再現可能な witness にする必要がある。

1. frozen v2 lane と同じ explicit `BQ`（G9 の order 2916 と P4 の order 504 に
   よる order `8,817,984` の marked two-generator image）を独立に再構成し、
   `iso := IsomorphismFpGroupByGenerators(BQ,[bs1,bs2])` を計算し、二つの
   marked generator の対応を receipt に保存する。
2. `Qfp := Image(iso)` として canonical fp relators を取り出す。
3. producer の `q_relators` を `Qfp` で評価し、全 relator が 1 になることを
   記録する。
4. 逆向きに canonical fp relators を
   `Qprod := FreeGroup(2)/<q_relators>` の marked generators で評価する。
   ここでは `Size(Qprod)` を呼ばない。
5. 両方向の marked homomorphism を作り、二つの generator 上で相互合成が恒等、
   かつ marked bijection であることを確認する。

この二方向の関係、base manifest digest、universe id、q-relator digest/count、
`BQ` order、API 名を全て witness に bind しない限り、有限群の位数を仮定した
calibration にはならない。特に run `31967434065` の 90 分 CANCELLED と、同じ
`IsomorphismFpGroupByGenerators` 経路を 360 分で再投入した
`31972043453` は、この API 自体も非 checkpointable なボトルネックになり得る
ことを示す。ゆえに v3 は未実行の経路を PASS と偽装せず、材料化された witness
まで deferred にする。

## M-export v4 との接続

PB3 の subgroup presentation を Reidemeister--Schreier で再計算する必要はない。
canonical marked presentation を

\[
 P_3=\langle x_{12},x_{13},x_{23}\mid
 [c,x_{12}]=1,\ [c,x_{23}]=1\rangle,
 \qquad c=x_{12}x_{13}x_{23}
\]

と固定し、`x13=x12^{-1} c x23^{-1}` によって
`P3 ≅ F(x12,x23) × <c>` を明示する。この三つの marked generators から K9
および NS4 への写像を直接作り、次を exact gate にする。

- 両 relator の K9/NS4 評価が 1。
- pure joint image order が
  `|G9|*|PSL(2,8)| = 2916*504 = 1,469,664`。
- K9/NS4 各 projection が onto。
- 三つの marked rows と Artin bridge を固定。

Artin bridge を併記する場合は
`x12=s1^2`, `x13=s2*s1^2*s2^-1`, `x23=s2^2`,
`c=(s1*s2)^3` を receipt に入れ、これらが presentation map の双方で一致する
ことを検査する。この設計は exact witness の候補であって、GAP 未実行の本 reply
はその image order や kernel intersection を証明済みとは扱わない。

## self-test / dispatch

実行する検査は次だけである。

```text
python -B -m py_compile search/check_d972_dovetail_v3.py
python search/check_d972_dovetail_v3.py --self-test
```

期待値はそれぞれ終了コード 0、`status: PASS`（deferred exactness gate の
静的 PASS）である。これは A の PASS ではない。

現行 workflow に v3 の参照を追加する変更は今回の許可範囲外なので、今 dispatch
すべき入力はない。将来 workflow が v3 binding を明示的に採用した場合の入力は
既存 contract に合わせ、`resume_run_id=<最新の v2 artifact を持つ run>`、
`slice_minutes=240` とする。run `31962852940` は artifact がないため、そのまま
v3 witness の resume source にはならない。

**最終:** 静的 v3 repair artifact は PASS。数学的な independent calibration と
A-semidecision は、exact marked fp witness 不在および現行 workflow の v2 固定に
より BLOCKER。A を出さないことがこの版の安全な完了条件である。

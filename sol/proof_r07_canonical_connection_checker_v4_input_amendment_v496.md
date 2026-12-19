# R07 canonical connection checker-v4 input amendment（v496）

## 0. 裁定

V492 §1 の「P1 semantic independent-checker-v3 result」は、実 run
`33814881435/1` で露呈した sealed-head schema defect のため採用できない。
connection の正しい入力境界は checker-v4 の actual success artifact である。
本紙は V492 の recurrence と結論を変更せず、その入力型だけを置換する。

## 1. P1 semantic 入力

connection launch manifest は次を同時に固定しなければならない。

1. semantic producer-v5 の prepare、block-0..3、join の六 canonical receipt。
2. checker-v4 source SHA-256
   `cc9a27e8ab447ecd6e4fbebbd1240195e442d6c5eb14241a5f9d7c669154ee19`。
3. checker-v4 actual result の byte SHA-256 と、その中の六 receipt digest。
4. terminal
   `TASK554_P1_COMPONENTWISE_SEMANTICS_REPLAYED_INDEPENDENTLY`、
   marker
   `R07_GRADE2_P1_COMPONENTWISE_INDEPENDENT_CHECKER_V1_PASS`。
5. old/new ranks `2014/6045`、DAG nodes `8059`、compound obligations
   `65340`、全 downstream flag false。

checker-only GHA が未成功の間は、この入力は存在せず connection actual run を
開始してはならない。

## 2. canonical lift の完全行

canonical lift v2 の `degree2.cache.bin` 一行は degree-two 成分

\[
d_{2,i}\in\mathbb F_3^{145152}
\]

だけを 36,288 bytes に pack したものであり、cache 単独を complete lift row
と呼んではならない。offer \(i\) の完全行は、同じ認証済み P1 semantic 親から
再読した

\[
(p_{0,i},p_{1,i},a_i)
\]

と cache の \(d_{2,i}\) を結合した

\[
U_i=(p_{0,i},p_{1,i},d_{2,i},a_i)
\]

である。これは lift v2 の `full_from` と同じ型である。

従って connection producer と独立 checker は、lift cache だけでなく次を
read-only 入力として固定する。

- lift manifest と全8,059 instruction rows。
- P1 prepare/block raw roots（`LazyP1` 相当を独立に再構成するため）。
- lift independent-checker result。
- source-to-physical precision-two arithmetic の exact sources。

物理写像は必ず \(U_i\) 全体へ一回作用させ、

\[
\ell_i\in\mathbb F_3^{32260},\qquad
g_i\in\mathbb F_3^{48384}
\]

を得る。40本の homogeneous T/B table はこの source-to-physical 評価の代用
ではない。

## 3. V492 への差替え

V492 の残り、すなわち lower-first simultaneous elimination、offer coefficient
の triangularity、最大 178,716,384 packed bytes、8,059 offer EOF、
\(g(\ker\ell)\) の出力型はそのまま有効である。ただし actual connection の
開始条件を次に差し替える。

```text
P1_SEMANTIC_CHECKER_V4_ACTUAL_SUCCESS=required
CANONICAL_LIFT_V2_INDEPENDENT_SUCCESS=required
COMPLETE_ROW=(authenticated P0/P1/aux, degree2.cache row)
CONNECTION_ACTUAL=NOT_RUN
GRADE2/A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
```

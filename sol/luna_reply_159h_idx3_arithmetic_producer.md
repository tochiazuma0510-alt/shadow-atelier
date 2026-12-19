# 便 159h — IDX3 pins 3/5 arithmetic producer report

## 結論

判定は **`BLOCKED_UNKNOWN`** である。canonical D972 word-key 宇宙 972 行の真正性までは固定入力から再確認したが、`A_cand` の 324 canonical keys も、有限 Galois quotient からの typed arithmetic map も出力していない。

これは計算資源不足ではない。最初の欠品は、accepted abstract compositum theorem の

\[
A=G_1\times_HG_2,\qquad |A|=324
\]

を frozen K9/S4 row 座標へ移すための、marked restriction homomorphisms

\[
\operatorname{res}_1:G_1\to H,\qquad \operatorname{res}_2:G_2\to H
\]

の total row serialization である。P5′ は cyclic Kummer subgroup の一致だけを固定し、unit exponent \(\varepsilon\in(\mathbf Z/9)^\times\) を許し、代表元の厳密等号を明示的に主張していない。この相対 marking がないまま 972 行から 324 行を選ぶのは membership classifier の捏造になる。

したがって receipt は意図的に次を保持する。

- `finite_subgroup.sorted_keys = []`、`count = 0`、closure/inverse/inclusion witness は未発行。
- `arithmetic_bridge.source_quotient.elements = []`、generator images、image rows、`image_to_A`、`A_to_image` はすべて未発行。
- exact first-missing code は `IDX3-MARKED-COMMON-H-RESTRICTIONS-MISSING`。
- abstract order 324、index 3、core order 162 は theorem-framework-relative な記録に留め、row membership へ昇格していない。

## 原典・corpus 監査

1. `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` の物理 page 4–5 を PNG 150 dpi で画像確認した。(1.5)–(1.13) は `Ih`、`PR_N`、`Ih_N=PR_N o Ih`、`GT_arith(N)` と cyclotomic diagrams を定義するが、有限 \(\Gamma\) の canonical elements/table、named Galois generators、または D972 generator rows は与えない。
2. `docs/対話帳.md` T-37 は abstract fibre product と位数を与える一方、canonical 972-row classifier ではないことを明記する。
3. `docs/notes/c1prime_s4_p5prime_closure_v2.md` §4 は上記の unit-exponent/representative gap を残す。
4. frozen word-key artifact は 972 rows、972 canonical keys、972 unique keys を満たした。既存 negative audit も `typed_arithmetic_map_present=false` と `complete_A_ar_list_present=false` を記録している。

receipt の `input_pins` は mail、reroute、2405 PDF、T-37、P5′、canonical addendum、premise reconciliation、word-key、K9、S4、NF972、prior negative audit の各 path/bytes/SHA256 を固定している。PDF の physical page と equation pin も `arithmetic_bridge.frozen_source_pins` に複製した。

## 破壊対照

producer の schema preflight は次の 5 mutant をすべて拒否した。

- `MUT-SCALAR-324`: count scalar だけ。
- `MUT-FIRST-324-KEYS`: row-order先頭 324 を membership と誤認。
- `MUT-NO-SOURCE-TABLE`: order scalar だけで finite source table がない。
- `MUT-NO-GENERATOR-IMAGES`: source table claim があっても typed generator images がない。
- `MUT-ONE-WAY-WITNESS`: `image_to_A` だけで `A_to_image` がない。

結果は receipt に rowwise に収録し、`mutants_all_rejected=True` を再読監査した。

## Versioned artifacts

| path | bytes | SHA256 |
|---|---:|---|
| `search/d972_idx3_arithmetic_producer_v1.py` | 20319 | `cb931857f765b9cd117dc277ef0d1e7d04b7054528f1d90f8925f5ac8d05d3b6` |
| `search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json` | 10559 | `94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d` |
| `search/certs/d972_idx3_arithmetic_execution_manifest_v1_20260823.json` | 936 | `67996d298a261c449ddcaae1878a7b89faffb573b25a0c34f8f4c5a45631a03d` |

checker handoff は最後の二つ（receipt/manifest）の immutable path、bytes、SHA256 だけでよい。receipt の top-level schema は厳密に `d972-idx3-arithmetic-receipt/v1` である。

## 再現

```text
python -B search/d972_idx3_arithmetic_producer_v1.py --selftest-only
D972_IDX3_ARITHMETIC_PRODUCER_SELFTEST_PASS

python -B search/d972_idx3_arithmetic_producer_v1.py
{"status":"BLOCKED_UNKNOWN","receipt":"search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json","receipt_sha256":"94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d","manifest":"search/certs/d972_idx3_arithmetic_execution_manifest_v1_20260823.json","manifest_sha256":"67996d298a261c449ddcaae1878a7b89faffb573b25a0c34f8f4c5a45631a03d"}
```

通常生成を二回実行し、receipt/manifest の両 SHA256 が一致した。receipt の再読では subgroup rows、source elements、generator images、image rows、両方向 witnesses がすべて 0、mutant 5/5 rejected、manifest 内 receipt hash と実ファイル hash の一致を確認した。

## Repair payload

閉鎖に必要な最小追加物は次である。

1. common \(H\) の canonical row/table と、frozen \(G_1,G_2\) rows 上の total `res_1`,`res_2` tables（unit exponent、conjugator、representative convention を含む）。
2. それから構成した \(\Gamma=G_1\times_HG_2\) の canonical elements、identity、inverse map、total multiplication table、checked presentation、named generators。
3. 各 source generator の `{chi_mod36, f_word, canonical D972 key}` と Ihara projection/action witness。
4. 全 324 image rows、subgroup closure/inverse/inclusion witness、rowwise `image_to_A` と `A_to_image`。

この datum が凍結されるまでは GHA を発射しても marking ambiguity を増幅するだけなので、heavy computation/GHA plan は発行していない。current independent checker/source/output は読まず、git、network、GHA、es7ops は使用していない。共有 `sol/sol_reply_159_iv.md` は変更していない。

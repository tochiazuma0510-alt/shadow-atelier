# 972 屋根の arithmetic 648 型付け訂正 v67

作成日: 2026-08-25  
Status: mathematical audit / finite census `cross_checked`; arithmetic payload
`BLOCKED_UNKNOWN`; `verified=false`.

本稿は、972 元屋根における「既知の非算術 648 元」という従来の言い方を訂正する。
訂正対象は arithmetic row typing と、それに依存する Ihara 証人の結論だけである。
相対 dihedral lift、row-9 power bridge、有限群の指数 3 補題、nested correction
product、有限 chief-step selector の群論的・構成的部分を撤回するものではない。

結論を先に固定する。

```text
FINITE INDEX-3 CENSUS:                    CROSS_CHECKED
SURVIVING FINITE CANDIDATES:              IDX3-NN-09, IDX3-NN-12
ABSTRACT |A_ar|=324 / [X:A_ar]=3:         THEOREM-FRAMEWORK-RELATIVE
TYPED A_ar IN {NN-09,NN-12}:              BLOCKED_UNKNOWN
SELECTED 324-ROW ARITHMETIC ROSTER:        NOT EMITTED
SELECTED 648-ROW NONARITHMETIC ROSTER:     NOT EMITTED
ARITHMETIC PAYLOAD CROSS-CHECKED:          FALSE
LEAN VERIFIED:                             FALSE
```

したがって、現時点で無条件に言えるのは「二つの有限候補の完全な集合論」と
「その両方から外れる row 9/36」である。「row 9/36 は実際の算術像から外れる」
および「この明示 648 行が非算術である」は、まだ arithmetic typing の前件を要する。

---

## 1. 監査の正本と三つの証拠格

本訂正は次を正本とする。

- `search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json`
- `crosscheck/verdicts/d972_idx3_arithmetic_crosscheck_v2_20260823.json`
- `crosscheck/d972_idx3_arithmetic_crosscheck_report_v2_20260823.md`
- `sol/luna_reply_159i_idx3_producer.md`
- `sol/luna_reply_159h_idx3_arithmetic_checker.md`
- `sol/sol_reply_159_iv.md` §§17.2--17.3, 20.3, 21.1, 21.4

v2 独立 verdict の terminal は

```text
FINITE_INDEX3_CENSUS_CROSS_CHECKED_ARITHMETIC_SELECTION_BLOCKED_UNKNOWN
```

であり、同じ verdict は

```text
cross_checked_finite_census  = true
cross_checked_arithmetic_payload = false
selected_candidate = null
verified = false
```

を記録する。ここから、次の三層を混同してはならない。

1. **有限群層 (`cross_checked`)**: 凍結された 972 行、群法、全指数 3 部分群、
   最終二候補の有限 roster。
2. **定理枠層 (`theorem-framework-relative`)**: 受理された compositum / P1--P5
   前件の下での算術像の位数 324、従って指数 3 と補集合の個数 648。
3. **算術型付け層 (`BLOCKED_UNKNOWN`)**: marked Galois quotient と
   \(a_M=\operatorname{PR}_M\circ\operatorname{Ih}\) を凍結 972 行へ結ぶ写像、
   およびその像の完全 324-row roster。

第 1 層の成功は第 3 層を含意しない。第 2 層の抽象的な位数も、第 3 層の
rowwise membership classifier を与えない。

---

## 2. cross-checked な有限分割

\(X\) を凍結された 972 元群とし、有限 census の二候補を

\[
 A_9:=\mathrm{IDX3\mbox{-}NN\mbox{-}09},\qquad
 A_{12}:=\mathrm{IDX3\mbox{-}NN\mbox{-}12}
\]

と書く。canonical-key roster の SHA-256 はそれぞれ

```text
A_9:  994df2d1bd03d97426e2257322e6c9fb2a101bfe5c4a5db8be10177c17f23364
A_12: e2dbe380afd89bffe5812c20a4d1e8392df566db7dedff3acf988323b9c438a9
```

である。有限群側では

\[
 |X|=972,\qquad |A_9|=|A_{12}|=324,\qquad
 |A_9\cap A_{12}|=108
\tag{2.1}
\]

が成立する。両候補は非正規で、core の位数は 162 である。

次の四集合を置く。

\[
 C=A_9\cap A_{12},\quad
 D_9=A_9\setminus A_{12},\quad
 D_{12}=A_{12}\setminus A_9,\quad
 O=X\setminus(A_9\cup A_{12}).
\tag{2.2}
\]

### 命題 2.1（有限候補の完全四分割）

\[
 X=C\sqcup D_9\sqcup D_{12}\sqcup O,
 \qquad
 (|C|,|D_9|,|D_{12}|,|O|)=(108,216,216,432).
\tag{2.3}
\]

#### 証明

(2.2) は互いに素な集合分割である。(2.1) より

\[
 |D_9|=|D_{12}|=324-108=216,
\]

また

\[
 |O|=972-|A_9\cup A_{12}|
 =972-(324+324-108)=432.
\]

従って (2.3) を得る。\(\square\)

特に二つの候補補集合は

\[
 \Omega_9:=X\setminus A_9=D_{12}\sqcup O,
 \qquad
 \Omega_{12}:=X\setminus A_{12}=D_9\sqcup O,
\tag{2.4}
\]

で、どちらも \(216+432=648\) 元である。しかし

\[
 \Omega_9\ne\Omega_{12},\qquad
 \Omega_9\cap\Omega_{12}=O,qquad
 |\Omega_9\triangle\Omega_{12}|=432.
\tag{2.5}
\]

よって有限群 census が与えるのは、**一つの 648 roster ではなく二つの
648 roster の unordered pair** である。

### 2.2 unit orientation の作用

凍結された typed finite action

\[
 T_\epsilon(m,k,\pi)=(m,\epsilon k,\pi),
 \qquad \epsilon\in(\mathbf Z/9\mathbf Z)^\times
\]

の exact 972-key replay は

\[
 \begin{array}{c|c}
 \epsilon\in\{1,4,7\}&A_9,A_{12}\text{ を個別に固定},\\
 \epsilon\in\{2,5,8\}&A_9\leftrightarrow A_{12}
 \end{array}
\tag{2.6}
\]

を与える。従って \(C\) と \(O\) は orientation に依らないが、\(D_9\) と
\(D_{12}\) は交換される。対称差 432 行のうち、どちらの 216 行が算術側で
どちらの 216 行が非算術側かは orientation なしには決まらない。

このため、orientation-invariant な一意の 648 classifier は現有限データからは
作れない。`seed_pool_432=O` と
`symdiff_432=D_9\sqcup D_{12}` は同じ大きさでも別集合である。

### 2.3 row 9 と row 36

zero-based row 9 と row 36 は、完全な二候補 roster のどちらにも含まれない。
従って有限集合としては

\[
 \operatorname{row}9,\operatorname{row}36\in O
 \subseteq\Omega_9\cap\Omega_{12}.
\tag{2.7}
\]

これは orientation に依らない強い有限事実である。しかし (2.7) だけでは、
\(A_9\) または \(A_{12}\) が実際の算術像であるとは証明していない。

---

## 3. 算術結論に必要な前件

実際の算術像を

\[
 A_{\rm ar}:=\operatorname{Im}
 \bigl(\operatorname{PR}_M\circ\operatorname{Ih}:G_{\mathbf Q}\to X\bigr)
\tag{3.1}
\]

と書く。次の三つを分離する。

\[
\begin{aligned}
(H_{324})\;& |A_{\rm ar}|=324;\\
(H_{\rm pair})\;& A_{\rm ar}\in\{A_9,A_{12}\}
  \quad\text{in the frozen marked 972 coordinates};\\
(H_{\rm orient})\;& A_{\rm ar}=A_9\ \text{or}\ A_{\rm ar}=A_{12}
  \quad\text{with the alternative selected explicitly}.
\end{aligned}
\tag{3.2}
\]

現在の格は次である。

- \((H_{324})\) は accepted theorem package / P1--P5 に相対的であり、v2 の
  arithmetic payload により cross-check された row statement ではない。
- \((H_{\rm pair})\) は未閉である。有限 census が「該当するならこの二候補」まで
  絞ったことと、実際の Galois/Ihara 像をその二候補へ型付けしたことは別である。
- \((H_{\rm orient})\) も未閉である。receipt は `selected_A_cand=null` である。

最初の欠品は、canonical common \(H\) 上の marked restrictions、unit exponent / conjugator /
representative convention、joint marked Frobenius rows、およびそれらが本当に
\(\operatorname{PR}_M\circ\operatorname{Ih}\) の値であることを示す独立 arithmetic
certificate である。

### 系 3.1（現在許される条件付き結論）

1. \((H_{324})\) のみからは、抽象的に \(|X\setminus A_{\rm ar}|=648\) と言える。
   ただし行番号付き roster は得られない。
2. \((H_{\rm pair})\) を加えれば、\(O\) の全 432 行、特に row 9 と row 36 は
   非算術である。
3. \((H_{\rm orient})\) まで閉じれば、初めて (2.4) のどちらか一方が
   **固定された非算術 648-row roster** になる。

したがって「648 は存在しない」と訂正するのではない。正しい訂正は、
**648 という個数は定理枠相対である一方、どの 648 行かは未選択であり、さらに
row 9/36 の arithmetic exclusion も \((H_{\rm pair})\) に相対的である**、である。

---

## 4. 旧 classifier の誤り

`sol/proof_relative_dihedral_b3_and_b4_small_window_v3.md` §9.4 は

\[
 A_{\rm ar}\cap\{m\}
 =\{(k,\pi):\phi_m(\pi)=\lambda_m(k\bmod3)\}
\tag{4.1}
\]

を「同定済み」とし、その否定を明示 648 classifier と呼んだ。しかし、その入力である
`scratchpad/d972_idx3_arith_datum_independent_v1.md` §2.2 自身が

```text
未確定なのは (phi_m, lambda_m) の同定だけ
```

と記録している。さらに後発 v2 arithmetic audit は、exact marked restrictions と
typed Galois/Ihara generator rows の欠品を fail-closed に確認した。

従って (4.1) は arithmetic theorem ではない。正しくは、有限候補 \(A_i\)
ごとに候補相対の classifier を持ち得る、という **shape statement** に留まる。
式 (9.3)--(9.4) の \(A_{\rm ar}\) への代入、および「個数だけでなく membership
classifier である」という文を撤回する。

同 §9.4 の row 36 に関する有限 membership 自体は (2.7) として維持する。しかし

```text
追加の arithmetic pin は要らない
既知の非算術 row 36
```

という二文は誤りであり、いずれも \((H_{\rm pair})\) に条件付ける。

---

## 5. v61--v66 への影響表

以下は各稿を丸ごと撤回するものではなく、arithmetic consequence のみを
本 v67 で supersede する。

| 稿 | 維持される部分 | 条件付きへ訂正する部分 |
|---|---|---|
| v61 `row9_power_bridge` | row-9 lift から exact R07 lift を得る有限群 power bridge、cofinal compatibility | §3 の極限が「nonarithmetic row 36 を持つ Ihara 証人」であるという最終文。極限 GT 元の構成に加えて \((H_{\rm pair})\) が必要 |
| v62 `one_bit_roof_fullness` | 任意の実在する index-3 部分群 \(A\le X\) に対する \(A\le P\le X\Rightarrow P=A\) or \(X\)、index-three one-letter lemma、cofinal image monotonicity | §1 の「authenticated arithmetic classification」、固定 \(A\) と \(\Omega\) の row typing、648 arithmetic compiler、Ihara 結論。\((H_{324})\)、\((H_{\rm pair})\)、必要なら \((H_{\rm orient})\) を明記する |
| v63 `s3_transitivity_detector` | 各有限候補 \(A_i\) ごとの nonnormal index-3 coset action \(X\to S_3\)、core order 162、候補相対 one-letter compiler | 「actual arithmetic image is one of this pair」という文、および一つの canonical arithmetic \(S_3\) detector としての使用。現状は二つの候補相対 detector \(\sigma_9,\sigma_{12}\) である |
| v64 `uniform_nested_correction_product` | nested kernel corrections の収束と、全有限 GT 条件を満たす profinite GT element の構成 | row 36 を非算術とする Ihara conclusion、固定 648 outside からの normalization policy。前者は \((H_{\rm pair})\)、後者の固定 roster は \((H_{\rm orient})\) に相対 |
| v65 `roof_marked_uniform_selector` | exact R07 ではなく coarse row 9 を保存する correction problem、roof-marked product の収束、selector の定式化 | \(a=\mathrm{row}9\notin A_{\rm ar}\)、得られる極限を Ihara 証人とする結論、「coarse nonarithmetic row」という呼称。これらは \((H_{\rm pair})\) に相対 |
| v66 `certified_total_chief_selector` | 完全な有限 correction domain 上で CORRECTION または完全 OBSTRUCTION を返す decision selector と、その fail-closed boundary | v66 自身は新しい 648/fake/witness を宣言していないので主定理は維持する。ただし row-9 thread を将来 Ihara 証人と解釈する段階では \((H_{\rm pair})\) を別途閉じる必要がある |

特に、v61--v66 が現在まだ証明していない主要命題は二つあり、互いに別である。

1. 全 coupled chief 段で row-9 correction frontier が消えないこと。
2. その row 9 が実際の算術像の外であること、すなわち \((H_{\rm pair})\)。

第 1 を閉じても第 2 は自動ではなく、第 2 を閉じても第 1 は自動ではない。

---

## 6. K2 の 216/108 candidate との関係

K2 total-fibre producer candidate の roof support が 108 行だったことと、有限集合
\(|A_9\cap A_{12}|=108\) は、現時点では同じ対象であると認証されていない。
同じ整数 108 だけから

\[
 \operatorname{support}_{K2}=A_9\cap A_{12}
\]

を推論してはならない。これには、同じ \(X\)、同じ zero-based row convention、同じ
canonical-key serialization の下での 108 行すべての集合等号と digest 一致が必要である。
さらに、その有限集合等号が仮に成立しても \((H_{\rm pair})\) または
\((H_{\rm orient})\) の arithmetic typing は生じない。

従って K2 の `valid=216`, roof histogram `{0:864,2:108}` は、独立 typecheck が
閉じるまでは候補計算であり、648 roster、非算術性、fake、genuine、Ihara 証人の
いずれにも昇格しない。

---

## 7. 修正後の使用規則

以後、972 屋根については次の言い方だけを許す。

### 無条件の有限文

> 有限 census は二つの order-324 候補 \(A_9,A_{12}\) を残し、
> \(108+216+216+432=972\) の分割を与える。各候補の補集合は 648 元で、
> row 9/36 は両候補の外にある。これは arithmetic image の選択ではない。

### 定理枠相対の個数文

> \((H_{324})\) の下で、実際の算術像の補集合は抽象的に 648 元である。

### 二候補型付け相対の robust 文

> \((H_{\rm pair})\) の下で、共通 outside pool \(O\) の 432 元、特に
> row 9/36 は非算術である。

### orientation 相対の完全 roster 文

> \((H_{\rm orient})\) の下で、\(A_{\rm ar}=A_9\) なら
> \(\Omega_9=D_{12}\sqcup O\)、\(A_{\rm ar}=A_{12}\) なら
> \(\Omega_{12}=D_9\sqcup O\) が完全な非算術 648-row roster である。

### 明示 lift の出口

> row 9 を保つ cofinal explicit lift が完成すれば profinite GT element を得る。
> それを Ihara 非全射性の証人と呼べるのは、さらに \((H_{\rm pair})\) が閉じた時だけである。

現時点の最終札は

```text
FINITE_PARTITION_108_216_216_432_CROSS_CHECKED
TWO_CANDIDATE_COMPLEMENTS_OF_SIZE_648
COMMON_OUTSIDE_432_CONTAINS_ROWS_9_AND_36
FIXED_ARITHMETIC_648_ROSTER_NOT_SELECTED
ARITHMETIC_SELECTION_BLOCKED_UNKNOWN
NO_FAKE_OR_IHARA_WITNESS_PROMOTION_FROM_THIS_AUDIT
```

である。

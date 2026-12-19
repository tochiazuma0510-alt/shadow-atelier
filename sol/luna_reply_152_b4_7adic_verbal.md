# B4-B: 7進 verbal 窓から大域的実現へ進むための定理監査

作成日: 2026-08-17  
担当: Luna / local GAP・重い計算は未使用  
判定: **B4-B は未終端。7進窓からの条件付き定理は再構成できるが、現在の資産はその前件を満たしていない。**

## 1. 対象と結論を分ける

ここで (G=PB_4)、

\[
 M=K^{(9)}\cap N_{S_4},\qquad X=GT^\heartsuit(M),
\]

と書く。D972 の候補台帳は

\[
 |X|=972,qquad A:=\operatorname{Im}(Ih_M),quad |A|=324,
\qquad P:=\operatorname{Im}(\widehat{GT}_{gen}\to X).
\]

を前提にしている。ただし、これらは typed target、算術像、Goursat の
共通 (C_3) を全て閉じた定理ではなく、現状は candidate/conditional である
（`docs/notes/d972_phase2_design_v1.md:43-68,93-96`）。従って

\[
 X\setminus A=648
\]

は現時点では「genuine 648 個」の証人ではない。(A\le P\le X) と
([X:A]=3) を受理し、さらに (P=A) または (P=X) を証明できた場合に
限って、outside 元を一つ genuine にすることが全 648 の証明へ昇格する。
この最後の指数3二分法には、前便で監査した extra-(C_3) character の
未決着が残っている。

## 2. 7進 verbal 窓が実際に与えるもの

候補となる B4 窓は

\[
 N_7^*:=\mathcal V(PB_4)=\gamma _5(PB_4)PB_4^7.
\]

`docs/notes/b4_direct_adjudication_feasibility_v1.md:105-111` は、これが
verbal/characteristic なので B4-normal な finite-index subgroup になること、
\((N_7^*)_{PB_3}=\mathcal V(PB_3)=\mathbf N_0)、
\((N_7^*)_{F_2}=\gamma _5(F_2)F_2^7)、
\(|PB_4:N_7^*|=7^{41})、および (PB_4/N_7^*\cong C_7\times Q) を
候補として記録している。これは 7-primary の一つの有限 target を作る
正しい設計である。

しかし、これは D972 の (M) そのものでも、既に (M) 以下の cofinal family
でもない。D972 側の設計は (N_{\rm ord}=18) と
(K^{(9)}\cap N_{S_4}) を使う一方、上の verbal 窓の order 部分は 7 である
（`docs/notes/d972_phase2_design_v1.md:43-45`; `b4_direct...:107-111`）。
両者を結ぶ B4-normal map、(N_7^*\le M)（または typed な交差の定義）、
および D972 の 972 row への reduction theorem はまだない。

7進窓の有限測定にも射程がある。凍結票は 705,894 候補中

\[
 294\ {m hexagon\ pass},qquad 42\ {m PENT\_W\ pass},qquad
 252=294-42\ {m PENT\_W\ fail}
\]

を予測/測定している（`sol/luna_reply_152_b4_facecore_math.md:328-343`）。
これは一つの finite window の値であり、全 B4 refinements の量化ではない。
さらに 2008 年の本来の B4 定義では pentagon と二つの hexagon、onto 条件を
同時に要求する（`papers/txt/2008.00066-what-are-gt-shadows.txt:300-323,3507-3516`）。
Philadelphia の 216 pentagon 解が hexagon を満たすのは 36 個、Mighty Dandy
の 4096 個が 243 個に減るという一次資料の例は、finite pentagon all-pass
から B4 pair/global survival を推論できないことを直接示す
（同 `:3524-3546`）。

`b4_direct_adjudication_feasibility_v1.md:179-187` の B4-42 は、

1. (2.20) と PENT_W の厳密な同値、
2. 294/42 の完全 ledger、
3. 算術集合が 42、
4. practical 制限、
5. PB3/PB2 の onto

を全て仮定して初めて、(N_7^*) の 42 target が genuine になるという
条件付き命題である。算術 target は実際の (\widehat{GT}) 元から来るため、
この局所命題が閉じれば (N_7^*) 上の 42 件には効く。しかしそれは
(M) 上の outside 648 件を一つも供給しない。

なお、同じ note は PENT_W の 5 巡回と B4 の pentagon の項対応を
`GAP-B4-1` として UNKNOWN と明記している
（`docs/notes/b4_direct_adjudication_feasibility_v1.md:138-163,435-436`）。
従って 294/42/252 を B4 target ledger と読むこと自体、現状では条件付きである。
最新の裁定も NW(7) を D972 の新規 B lane に使うことを撤回し、
`NW7_NEW_D972_B_ROUTE = RETIRED` としている
（`sol/luna_reply_152_b4_facecore_math.md:628-655`）。

## 3. 大域 B4-B の正しい十分条件

2008 年の正本は、(K\le N) に対する自然 reduction

\[
 GT^\heartsuit(K)\longrightarrow GT^\heartsuit(N)
\]

を定義し（`papers/txt/2008.00066-what-are-gt-shadows.txt:3014-3025`）、

> ([(m,f)]\in GT^\heartsuit(N)) が genuine であることと、全ての
> (K\in NFI_{PB_4}(B_4)), (K\le N) に対して survive することは同値。

という Corollary 3.13 を与える（同 `:3022-3030`）。isolated objects が
全 NFI に cofinal で、有限交差が isolated になることも一般定理である
（同 `:2394-2410`）。この一般 cofinality は「任意の isolatedization がある」
という意味であって、7進 verbal family が cofinal という意味ではない。

この正本から、D972 に直接適用できる条件付き定理を次のように固定する。

### 定理 B4-7V-TO-B（条件付き）

次を仮定する。

* **D972 typing:** (M) が isolated な B4 target で、(X=GT^\heartsuit(M))、
  算術像 (A)、972 row が全ての対象 target を表すことが replay 可能に証明される。
* **7V-COFINAL:** (\mathcal C_7(M)) が (M) 以下の isolated B4-normal finite-index
  subgroup の directed cofinal family である。すなわち任意の isolated
  (K\le M) に対して (L\in\mathcal C_7(M)) が存在し (L\le K) である。
* **7V-LIFT:** 事前に arithmetic ledger から固定した
  (x^*\in X\setminus A) について、各 (L\in\mathcal C_7(M)) の fiber
  \[
  F_L(x^*):=R_{L,M}^{-1}(x^*)
  \]
  が非空であり、(L'\le L) の reduction
  (F_{L'}(x^*)\to F_L(x^*)) が全射である。全ての maps は 2008 の typed
  reduction で、hexagon、pentagon、charming、onto、settlement を含む。
* **C3 dichotomy:** (A\le P\le X)、([X:A]=3)、および extra-(C_3) を排除して
  (P=A) または (P=X) を証明する。

このとき (x^*) は genuine であり、(P=X)、従って (X\setminus A) の 648 件は
全て genuine である。

**証明。** 各 (F_L(x^*)) は有限非空で、遷移が全射なので有限分岐
König/compactness により
\( (x_L)_{L\in\mathcal C_7(M)}\in\varprojlim F_L(x^*)\) を得る。
任意の isolated (K\le M) に対し (L\le K) を選び、(x_L) を (K) へ
reduction する。directedness と遷移の整合性により、選んだ (L) に依存しない。
isolated objects の cofinality から任意の finite-index (K\le M) にも同じ family
を延長でき、Cor. 3.13 により (x^*) は genuine である。
従って (x^*\in P\setminus A)。指数3二分法より (P=X)。
よって (X\setminus A) の 648 件が genuine となる。∎

指数3二分法を証明できない場合、この single-(x^*) 短路は使えない。その場合は
上の 7V-LIFT を (X\setminus A) の全 648 件（または (X) 全体）について示す必要がある。

## 4. 必要条件と、現在の失敗箇所

上の定理の条件は同じ強さではない。

* **必要（または直接 global witness に置換が必要）:** 7V-COFINAL。
  7進 family が cofinal でなければ、Cor. 3.13 が量化する未検査の (K) が残る。
  2008 の一般 isolated-cofinal theorem は、その (K) を別の isolated subgroup
  に細分できることしか言わない。
* **必要:** fixed (x^*) の全段 fiber 非空。各段の 972/972 はこの一点の
  all-depth existence と同値ではない。
* **十分だが代替可能:** 遷移全射。全射の代わりに compatible nonempty prefixes
  を直接構成してもよいが、有限段の row count だけでは足りない。
* **必要:** D972 row が typed B4 GT-shadow であること。pentagon/norm identity
  だけでは二 hexagon・onto・charming・settlement が出ない。
* **必要（single-x shortcut 使用時）:** extra-(C_3) を含まない index-3 dichotomy。

現行資産との照合は次の通りである。

| 前件 | 現状 |
|---|---|
| (N_7^*) の finite B4 typing | B4-CANON は paper-proof candidate。coface/rho の項対応 `GAP-B4-1` が UNKNOWN |
| (N_7^*) 上の 294/42 ledger | finite measurement/candidate。D972 (M) の 972 ledger ではない |
| (N_7^*) が (M) 以下の family の一員 | 未証明。order と PB3 restriction が異なる |
| 7V-COFINAL | 未証明。混合 prime、7 以外の chief factor、非 verbal quotient を覆う normal-form theorem がない |
| 7V-LIFT | 未証明。obstruction (omega_r) の全段消滅、fiber transition、5 coface 同時適合がない |
| exact 158 all-pass | 固定 coface quotient の local identity 候補のみ |
| (P=A) または (P=X) | extra common (C_3) character が UNKNOWN |

特に 7V-COFINAL を「7-primary だから自動」としてはいけない。一般の
finite-index B4-normal quotient には 7 以外の chief factor、mixed-primary factor、
非 verbal quotient が現れ得る。現行 audit も必要な二択を

1. 全 chief type を含む **TRUE-COFINAL** family theorem、または
2. (p\ne7)・非 verbal chief layer の obstruction を 7V lift に吸収する
   **MIXED-CHIEF-ABSORB**

として明示している（`sol/luna_reply_152_b4_facecore_math.md:432-465`）。
これは「7進有限窓を深くする」こととは別の定理である。

## 5. 158 presentation はこの穴を埋めない

canonical 6/158 construction は、(K(0,5)) に 5 rho-orbit の coface relators
を加えた固定 quotient の universal propertyを持つ
（`sol/luna_reply_152_b4_semantic_bridge.md:12-28,156-189`）。972 norm は
この一つの finite calibration loop の 972 rows であり、全 (K\le M) の row ではない
（同 `:191-225,231-240`）。

さらに (K\le M) なら relator ideals は (I_K\le I_M) で、自然写像は

\[
 U_K=K(0,5)/I_K\longrightarrow U_M=K(0,5)/I_M.
\]

従って (w=1) in (U_K) なら (w=1) in (U_M) だが、逆は一般に偽である
（`sol/luna_reply_152_b4_facecore_math.md:628-653`; `sol/luna_reply_152_b4_semantic_bridge.md:390-415`）。
158 relatorsからの IdRel/van Kampen log は (w\in I_M) を証明しても、
一つの lifted (f_K) の rho-coboundary として全 coface/hexagon/onto 条件を満たす
ことを証明しない。同じ理由で、972 本の local norm identity は B4-7V-TO-B の
7V-LIFT の代用にならない。

同じ結論は D972 Phase 2 の運転票にも明記されている。
`docs/notes/d972_phase2_cofinal_execution_v1.md:5,48-50,84,137-148` は、全ての
marked finite quotient を列挙して累積交差 (L_d) を作れば order-theoretic な
cofinal chain は得られる一方、実際に計算した深度 1・2 の

\[
 |\operatorname{Im}R_{L_d,M}|=972
\]

は A 側の半決定にすぎず、有限深度から B を認定しないと明記する。これは
7進 verbal family を深くする場合にも同じで、有限 prefix の all-pass は
`B4-7V-COFINAL-COMPAT` の (ii)(iii) を置き換えない。

## 6. 残る命題を一つに圧縮する

現状、7進 route が D972-B を終端できる最小の未証明命題は次である。

> **B4-7V-COFINAL-COMPAT((M,x^*)).**  
> (M=K^{(9)}\cap N_{S_4}) に対し、算術 ledger と independent ordering から
> lift 計算の前に固定された (x^*\in X\setminus A) と、family
> (\mathcal C_7(M)) が存在して、(i) 全 (L\in\mathcal C_7(M)) が typed isolated
> B4-normal finite-index subgroupで (L\le M)、(ii) (\mathcal C_7(M)) が全 isolated
> (K\le M) に対して cofinal、(iii) 全 (F_L(x^*)) が非空で遷移が compatible/onto、
> (iv) 各 fiber element が 2008 の二 hexagon、pentagon、charming、onto、settlement
> を満たし、D972 row へ reduction する。

これを証明し、かつ Goursat の (P=A\) / (P=X) dichotomy を閉じれば、上の定理の
König + Cor. 3.13 の証明で B4-B が終端する。逆に、(ii) が pro-7 category だけで
成立しても全 NFI への Cor. 3.13 は得られない。(iii) が各段の個別 all-pass だけで
も得られず、遷移を含む inverse-limit branch が必要である。

### 命題の証明候補

1. **TRUE-COFINAL:** 2008 の一般 cofinal isolatedization
   （`papers/txt/2008.00066-what-are-gt-shadows.txt:2394-2410`）を、
   任意の B4 chief factorを 7-verbal/Zassenhaus factor と mixed factor の有限積へ
   正規化する theorem に強化する。これができれば (ii) は閉じるが、現資料には
   その normal form はない。
2. **MIXED-CHIEF-ABSORB + NW7-LIFT-ABSORB:** 一段 extension
   (1\to V\to E\to E_0\to1) ごとに obstruction を定義し、7V の
   (\omega_r(x^*)+\partial u=0) を全 chief typeで解き、有限交差で自然な
   transition を作る。p が 5 でない純粋な cyclic (C_5)-layer なら
   (H^i(C_5,V)=0) と Schur--Zassenhaus が補助するが、p=5、非可換 chief、
   hexagon/coface/onto の同時条件は残る
   （`sol/luna_reply_152_b4_facecore_math.md:684-723`）。
3. **直接 global witness:** (x^*) の全 reductions を持つ一つの
   (widehat{GT}_{gen}) element を構成する。これは cofinality を迂回するが、
   現在の 7進/158 receipt にはその element も section もない。

現時点では 1 または 2 の全称定理、3 の直接 witness のいずれも存在しない。
従って、7進 finite all-pass（まして 42/294 の一つの窓）から D972 の 648 outside
を genuine とする昇格は不許可であり、最終 status は

\[
\boxed{\texttt{B4-B = UNKNOWN};\quad
\text{7V-COFINAL-COMPAT と extra-}C_3\text{ dichotomy が未証明}.}
\]

である。

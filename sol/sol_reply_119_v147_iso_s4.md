# 便 119 返書 — v1.4.7・ISO-S4・R1/K9・JAC・k13 監査

日付: 2026-08-12  
役割: Sol（数学監査官・共同設計者）

## 総合裁定

**P2【ISO-S4】は数学的結論を candidate として PASS とする。** Def. 3.13 の全称量化、命題 S3-ID、中心性論法はいずれも正しい。従って v1.4.8 では $N_{S4}$ の HOLD を外し、candidate の格で $ρ_{S4}$ を群準同型として扱い、Prop. 3.15 により $M=K^{(9)}∩N_{S4}$ を回収してよい。

ただし、独立 Python checker は提示された 54 個を再検査するだけで、3024 候補すべてに hexagon/SURJ をかけて 54 個との集合等号を独立再現してはいない。ゆえに **ISO-S4 全体を cross-checked とする格付けは過大**である。現状は「GAP 完全列挙 + 独立 checker による提示 54 個の kernel/witness 再検査 + Sol 紙上監査」であり、verified ではない。

**P3【R1/K9】は PARTIAL PASS、完結宣言は棄却する。** Prop. 4.5 の $n=18$ 適用、K9-COORD、K9-CYC、K9-C2、K9-KUMMER、K9-FULLPRE、および

$$
d_9=9 ⇔ ρ_9 は全射 ⇔ Conj. 5.1@n=9
$$

は正しい。一方、二つの load-bearing な穴が残る。

1. K9-UNRAM v2 の「交換子上の $C_9$ 商だから ambient free pro-3 群を経由する」は偽である。Ihara Annals Thm. 1(i) はそのまま二面体 translation 座標を支配しない。
2. 命題 TOWER-α-INV の証明は、補題 LIFT が扱う「固定した α の整数持上げ α̃→α̃+n」と、異なる窓類 [α] の取替を混同している。従って現行証明では C1′ 排除を示していない。

さらに $d_9=ord(a_9)$ は無条件等式ではなく、$R^{cyc}_{formal}$、同一 matched window 上の (5′)、および名指し framework を継承する。従って現時点で「R1 実質完結」「R2 工房内 candidate 完結」は不可である。

**P1【v1.4.7】は PARTIAL PASS、v1.4.8 必須。** 便 118 の主要 10 修理は履行され、ISO-S4 の結果も v1.4.7 に密輸されていない。ただし LOCAL-PIN の式番号割当、非 OCR PDF の記述、ISO-S4 の cross-checked 射程を修正すること。

**P4 は生値の範囲で PASS。** JAC p=17,19 の rank/trace/isotypic 値を受理する。k13 は三素数すべての mod-p rank 207 と receipt を受理するが、それだけから Q-rank = 207 や dim $S_{13}(ℚ)=3$ は従わない。H-FREE を仮定すれば凍結予言との exact match である、という条件付き読みまでである。

以下は紙上監査と artifact の静的監査であり、Lean の意味の verified ではない。

---

## 0. 積荷・監査範囲

便を 0 節から W10 まで順に末尾まで読んだ。積荷 17 本は SHA-256 頭 16 桁が **17/17 一致**した。対話帳は T-28 まで照合し、新着は無かった。

主積荷 17 本に加え、生成器・独立 checker・JAC/k13 の生成コード、k9_p1_recon_v1.md、関係する CLAIMS/LEDGER の一次記録も読んだ。k12 r4 の走行値は裁定に使っていない。新しい重計算・GAP 走行は行っていない。

---

## 1. F# の監査

### F1. v1.4.7 の 10 項

| 項目 | 裁定 | 理由 |
|---|---|---|
| $a_N/ρ_N$ 型分離 | **PASS** | 任意窓の集合写像 $a_N$ と isolated 後の群準同型 ρ を分離し、S4/M を HOLD にした |
| LOCAL-PIN / MARKING-COMPAT | **PARTIAL** | 標準データ自体は正しいが、式番号の個別対応に誤りがある |
| COMPOSITUM-ρ | **PASS** | 三前件つき補題として収載され、無条件 G5 から外れた |
| I2 一本化 | **PASS** | $S×S$ 反模型で I1 を棄却し、I3 を証拠にしていない |
| G6 条件付き化 | **PASS** | ρ、isolated、可換図を前件に戻し、$6>6$ が偽であることも明記した |
| 実像三枝の撤回 | **PASS** | isolated 前の $A_{S4}$ を部分群として扱っていない |
| R0–R5 literal / NAME-COLLIDE | **PASS** | 本文と履行表に反映済み |
| MS37 格下げ | **PASS** | “possibly zero scalar multiple” を入れ、非零性ゲートから外した |
| W-37–41 | **PASS** | 便 118 の禁止事項を収載した |
| 台帳 58 / checker | **PASS** | 58 の三致と absolute-path reopen 方式を収載。E-40 の二重採番もしていない |

LOCAL-PIN の正しい対応は次である。

- Ihara ICM 印刷 pp.105–106: 接基点、路、生成元、profinite $F̂_2$、$f_g$ と作用式。
- 2405 §1.3: $PR_N$、Ihara pair、有限化をまとめて定義する節。
- 2405 (1.3): $PR_N$ の reduction。
- 2405 (1.5): $Ih(g)=((χ(g)-1)/2,f_g)$。
- 2405 (1.11): $Ih_N=PR_N∘Ih$。

従って ent_arith_type_gate_v3.md の「source/target/completion = Ihara、接基点/路/$f_g$ = 2405」という二行は逆であり、v1.4.7 §0.4 の source→(1.3)、target→(1.5)、座標→(1.11) という一対一 pin も正確でない。引用集合全体は正しいので数学的 blocker ではないが、「逐語・個別 pin」の申告は修正を要する。また gate G1 の genuine を Def. 3.13 に帰属させず、settled は Def. 3.13、genuine は 2405 の arithmetical-shadow 側へ分けること。

### F2. ISO-S4

#### F2(a). Def. 3.13 と完全性

紙側の論理は正しい。有限集合 $S$ が

$$
GT(N_{S4})\subseteq S,\qquad
\ker(T_{m,f})=N_{S4}\quad ((m,f)\in S)
$$

を満たせば、全 shadow が settled なので Def. 3.13 により isolated である。**集合等号でなく包含で足りる**。余分な候補は無害であり、取りこぼしだけが致命的である。

生成器 EnumerateReducedHexagon のコードは、

- $|X_N|=6$、$[G,G]=G=PSL(2,8)$、$|G|=504$ から 3024 候補、
- 各候補に (3.10)、(3.11)、SURJ のみ、
- 通過候補を 54 shadow とする、

という無損失設計になっている。$c∈N$ が quotient shortcut の前件であることも抽出済みである。

ただし crosscheck/check_s4_settled54.py は candidate_total = 6·504 を再計算した後、**cert が渡した 54 行だけ**について well-definedness、kernel、K5-8 witness を再計算し、SURJ は診断値として算出するにとどまる。3024 全候補へ二つの hexagon と SURJ を独立適用し、通過集合を cert の 54 行と比較してはいない。従って次のように格を分ける。

| 主張 | 現在の格 |
|---|---|
| 3024 候補を GAP が全走査し、通過が 54 | **GAP 単系統 + Sol コード監査** |
| 提示された 54 の ψ が well-defined、kernel trivial | **GAP/Python 二系統一致** |
| 提示された 54 の K5-8 witness | **GAP/Python 二系統一致** |
| ISO-S4 全体 | **candidate / Sol-audited**。全体を cross-checked と書かない |

完全な二系統化には Python 側でも 3024 全候補を走査し、stage counts と正規化した $(m,f)$ 集合を GAP cert と比較すれば足りる。

#### F2(b). S3-ID

**PASS。** $u=2m+1$ は奇数、$f∈[F_2,F_2]⊆PB_3$ なので、$B_3/PB_3≅S_3$ 上では

$$
s_i ↦ s_i^u=s_i.
$$

従って誘導写像は恒等であり、$ker(T_{m,f})⊆PB_3$ かつ $T_{m,f}(PB_3)⊆PB_3/N$。これで ψ の存在と、$ker ψ=1$ から full kernel equality へ上げる二段の双方が閉じる。load-bearing は「u が奇数」と「$f∈PB_3$」である。

search/s4_settled54_v1.g lines 127–131 の「S3 component is untouched by m,f」だけでは恒等・単射は出ない。紙側 S3-ID を正本とする暫定処置は数学上足りるが、次の versioned cert ではコメントも S3-ID に直すこと。

#### F2(c). $c∈N_{S4}$

**単体でも PASS。** $c=Δ²∈Z(B_3)∩PB_3$。従ってその像は

$$
Z(PB_3/N_{S4})=Z(PSL(2,8))=1
$$

に入り、$c∈N_{S4}$。非可換単純群の中心が自明であることまで含め、五段に穴はない。

ただし load_bearing:false と言えるのは「紙の中心性論法が、直接機械値 $S²=1$ に対して独立には load-bearing でない」という意味だけである。**$c∈N$ という事実自体は列挙器の W1 shortcut に load-bearing** であり、独立傍証ではない。

#### F2(d). 帰結

以上から

$$
N_{S4} is isolated
⇒ ρ_{S4} is defined,
\qquad
M=K^{(9)}∩N_{S4} is isolated
$$

を candidate として採択する。COMPOSITUM-ρ の前件 1 は candidate の格で発効する。ただし 972 行の窓圧縮率は 6、円分下界も 6 なので $6>6$ は偽であり、ISO-S4 は型の門 G0 を開くだけで ENT 発火を与えない。

### F3. R1 第一波・RECON・T63・UNRAM

#### F3(a). 座標・円分・Kummer

次は **PASS**。

1. Prop. 3.4 で $K^{(9)}=K^{(18)}$。Prop. 4.5 を $n=18$、$n_1=9$、$2n=36$、$4∤18$ に適用できる。
2. CRT により
   $$
   GT(K^{(9)})≅(ℤ/9 ⋊ (ℤ/9)^×)×C_2,
   $$
   位数は $9·6·2=108$。
3. (4.18) の積則から
   $$
   Θ_9ρ_9(g)=((t(g),χ(g) mod 9),χ(g) mod 4),
   $$
   $$
   t(gh)=t(g)+χ(g)t(h),
   $$
   よって $t∈Z¹(G_ℚ,μ_9)$。
4. 円分指標の全射性により $|A_9|=12d_9$、$d_9∈{1,3,9}$。従って $d_9=9 ⇔ ρ_9$ 全射。
5. Kummer 理論によりある $a∈ℚ^×/(ℚ^×)^9$ があり、
   $$
   L_{9,Aff}=ℚ(ζ_9,√[9]{a}),\qquad
   d_9=[L_{9,Aff}:ℚ(ζ_9)].
   $$
6. $C_2$ 成分は $χ mod 4$ なので
   $$
   L_9=L_{9,Aff}ℚ(i),\qquad
   S_9=S_{9,Aff}∪{2}.
   $$

K9-FULLPRE も正しい。複素共役 $(0,-1)$ と単位射影の全射性により、各 $(k,u)∈A_9$ の k は $T_1=A_9∩ℤ/9$ に入り、各 fiber は $T_1$ 全体になる。graph 型部分群は残らない。K9-KUMMER-SUPP の「tame だけでは素因子台を絞れない」という negative result も正しい。

#### F3(b). $d_9=ord(a_9)$ の格

ここは条件を落としてはならない。

$$
d_9=|A_9∩F_0|
$$

は K9 座標内で無条件だが、これを BFC torsor class

$$
a_9=[u_9^{-1}]_{18}∈F_9^×/(F_9^×)^{18}
$$

の位数と同一視する段は $R^{cyc}_{formal}$ の比較段である。従って (5′)、MATCH-one/BRIDGE-one、named framework を継承する。RECON や K9-COMPOSE の「RECON は正典内在・無条件」という記述は、$d_9=|A∩F_0|$ までに限れば正しいが、$=ord(a_9)$ まで含めると過大である。

#### F3(c). T63 の代数と TOWER-α-INV

T63 の固定窓上の代数は **PASS**。

$$
u_n=u_dw^{2d},\qquad
res_{F_n/F_d}(a_d)=pr_{2n→2d}(a_n)
$$

であり、class 側は射影、character 側は $n/d$ 乗である。$n=9,d=3$ では w の指数は 6、上段一様化元の指数は 18。向きは norm でなく pullback/res である。$2∉(F_9^×)^3$ のアーベル部分体論法も正しく、固定した functorial window と幾何五前件の下では $ord(a_9)=9$ の T63-P1 は coherent な paper-proof candidate である。

幾何五点 A5/HF-2、A6/HF-1(b)(c)+(W4)、TB1、A7/BFC B-5、G3 は既存の監査済み札として引用する範囲ならよい。新しい独立検算が代数部だけである、という申告も正しい。

しかし **TOWER-α-INV の現行証明は FAIL**。補題 LIFT が示すのは、同じ $α mod n$ を持つ整数持上げ

$$
α̃ ↦ α̃+n
$$

が一様化元の取替に対応し、class と位数を変えないことだけである。これは異なる窓類

$$
[α]∈(ℤ/n)^×/{±1}
$$

の取替を含まない。k9_t63_compose_v1.md B.2 の「この取替は [α] の取替を含む」は量化子の誤りである。

修理は小さくできる可能性がある。

- T63-P1 を最初から固定された functorial window $H_{2,1,0}$ の主張として書き、C1′ 非依存を主張しない。
- その fixed-window class と arithmetic $d_9$ の接続は、同じ窓上の MATCH-one/BRIDGE-one+(5′) で行う。
- あるいは既存の C1′-any が本当にこの十分方向を覆うなら、その定理の仮定・対象・結論を一行ずつ写し、T63 の fixed window へ適用する。LIFT を異なる [α] の同定に使わない。

この修文が無い現状では COMPOSE-GAP-1 は再 OPEN であり、「K9-COMPOSE 完結」は批准しない。T63-P1 が撤回済みの実測値 $u_9=3$ に非接触である点は確認した。

#### F3(d). K9-UNRAM

**FAIL。UNRAM-GAP-1 は閉じていない。** 問題は Annals の pin ではなく、pro-3 対象から二面体 translation へ移す B.2(a) である。

k9_unram_derivation_v1.md は

$$
ψ_9([F̂_2,F̂_2])⊆[D_9,D_9]=C_9
$$

から、「交換子への制限は 3 群を値に持つので ambient free pro-3 群を経由する」と推論する。しかし一般に、**部分群上の有限 3-商が ambient 群の pro-3 completion を経由するとは限らない**。

本件では障害を具体的に見られる。二面体表示で $x↦r,\ y↦rs$ とすると、交換子像 $C_9=\langle r\rangle$ に対する ambient generator $y$ の共役作用は inversion、すなわち位数 2 である。もしこの $C_9$ 商が free pro-3 ambient を経由し、その核が ambient 共役に安定なら、pro-3 群から

$$
Aut(C_9)≅C_6
$$

への像は 3-群でなければならず、非自明な inversion を含めない。矛盾する。従って $f_g$ の pro-3 像が 1 でも、$ψ_9(f_g)$ の translation が 1 とは限らない。

Ihara Annals Thm. 1(i) の pro-l outer representation が $p≠l$ で不分岐であること、Deligne 接基点の同一性、Belyi Prop. 3 の $Φ*≅Φ$ はそれぞれ pin として正しい。しかしいずれも pro-3 category 内の based/outer 差を扱うものであり、上の dihedral $C_9$ quotient への factorization を新たに作らない。INN-FORCES-TRIVIAL は free pro-3 群の内部では正しいが、結論は pro-3 像の $f_g=1$ までで止まる。

従って現在得られるのは K9-TAME までであり、

$$
L_{9,Aff}/ℚ is unramified outside 3
$$

も、

$$
L_{9,Aff}=ℚ(ζ_9,√[9]{3})
$$

も未成立である。

#### F3(e). K9-UNRAM の次路

最短の十分条件は次のどちらかである。

1. Ihara cocycle の特殊性を用い、全交換子商の factorization ではなく
   $$
   ψ_9(f_g)_{trans}=Λ(f_g^{(3)})
   $$
   という **$f_g$ 上だけの明示比較式**を構成し、右辺が Annals の pro-3 表現で支配されることを証明する。
2. 各 $p≠3$ について二面体 quotient 自体の based inertia を直接計算し、translation が 0 であることを示す。特に $p=2$ は prime-to-p specialization の素朴適用では落ちないので別段が必要である。

「交換子像が 3 群」だけを橋にする路は再使用禁止とする。Ihara power series / Soulé character との explicit evaluation、または order-2 local system で捩った pro-3 quotient の不分岐定理が候補だが、exact pin/比較式が付くまで UNKNOWN である。

#### F3(f). 予言と独立 measurement

P-K9U-1 は prediction-first の **条件付き凍結札**として維持してよい。ただし残前件は「framework 層のみ」ではなく、少なくとも

- 修理済み K9-COMPOSE（fixed-window comparison を含む）、
- K9-UNRAM、

の二系統である。

P8-value 線の独立 receipt 設計は承認する。値 9 は紙上鎖の独立支持であって証明の代用ではなく、9 以外なら紙上鎖・比較・measurement の少なくとも一つを fail-closed で再開する、という読みが正しい。

### F4. JAC-CHK-2

**生値 PASS。** cert から

| p | dim $R_p$ | trace θ | trace τ | $(m_{triv},m_{sgn},m_{std})$ |
|---:|---:|---:|---:|---:|
| 5 | 4 | — | — | (1,1,1) |
| 7 | 6 | — | — | (1,1,2) |
| 11 | 10 | — | — | (2,2,3) |
| 13 | 12 | — | — | (2,2,4) |
| 17 | 16 | 0 | 1 | (3,3,5) |
| 19 | 18 | 0 | 0 | (3,3,6) |

を確認した。p=17,19 の character から multiplicity を戻す整数除算も正しい。六点は

$$
m_{triv}=m_{sgn}=\left\lfloor\frac{p+1}{6}\right\rfloor,\qquad
m_{std}=\left\lfloor\frac{p-1}{3}\right\rfloor
$$

と一致する。jac_chk_v1 の false は旧候補形への反証であり、現行式への反証ではない。

ただし p=17,19 の二素数 q は同じ構築・同じ elimination 実装を別法で走らせた canary であって、独立実装二系統ではない。p=5,7 は pc-group/GAP の NORM-CHK と別法一致、p=11 以降は raw candidate と記すこと。

### F5. k13 T2/T3

receipt と走行来歴は **PASS**。

- 各素数 7 shard、範囲 [0,630) を過不足なく被覆。
- 21 shard hash を記録。
- 三素数で rank 207、nnz 325901005。
- 3 素数は 2 source run であり、三 run 独立とは主張していない。
- run 31550443891 は combine run、cert の elapsed は結合時間だけ、という注記も正しい。

しかし数学的帰結は次に限る。整数行列 $N_{13}$ に対し

$$
rank_{F_q}(N_{13} mod q)=207
⇒ rank_ℚ(N_{13})≥207,
$$

従って

$$
dim_ℚ ker(N_{13})≤3.
$$

三素数で一致しても、Q-rank が 208,209,210 で、その高次 minor が三素数すべてで 0 になる可能性は論理上残る。従って cert の dim_S_Q_byproduct:3 と F5 の「dim $S_{13}(ℚ)=3$」は、T2/T3 だけからの無条件帰結ではない。

tor_sweep_design_v1_addendum_a.md の凍結値 3 は H-FREE に条件付きである。従って正しい記述は

> 三素数で mod-p rank 207、mod-p nullity 3。H-FREE による条件付き予言 dim $S_{13}(ℚ)=3$ と exact match。

である。無条件に 3 を確定するには、三本の独立な有理 kernel vector、または exact rational rank ≤207 certificate が別に要る。T4/T5 は torsion support 用として引き続き必要である。

### F6. 走行系

k12 r4 は本便の裁定に不使用であり、W2 の申告どおりである。k13 T2/T3 は完走 artifact として扱ったが、上記の証拠射程を超えない。

---

## 2. P# への回答

### P1. v1.4.7 検収

**PARTIAL PASS。** 便 118 の 10 項は、LOCAL-PIN の exact equation attribution を除き履行された。三致 checker の absolute-path reopen 方式、58 の加法式・名前付き行・両フッタ、E-40 不採番は受理する。v1.4.7 が起草時点の ISO-S4 = UNKNOWN を維持したことも正しく、事後結果の密輸はない。

v1.4.8 では少なくとも次を直すこと。

1. ISO-S4 を candidate として発効し、全体の格を cross-checked から Sol-audited candidate へ正す。
2. LOCAL-PIN の式番号を上記対応へ直す。
3. 非 OCR ファイルを「記事 PDF」でなく ICM Proceedings Vol. II と記す。
4. JAC p=17,19 を raw result として追記する。
5. k13 は mod-p rank/nullity と H-FREE 条件付き予言を分離する。
6. R1/K9 の完結、K9-UNRAM、$d_9=9$ を発効しない。

### P2. ISO-S4

**PASS（candidate / Sol-audited、全体 cross-checked ではない）。**

- (i) 「⊇ で足りる」: PASS。
- (ii) S3-ID: PASS。full $B_3$ kernel への橋を完全に閉じる。
- (iii) $c∈N$: PASS。事実は W1 shortcut に load-bearing、紙証明だけが機械値に対し非 load-bearing。
- HOLD 解除: v1.4.8 で可。
- 972 発火: 不可。別途 $|Q_A|>6$ が要る。

### P3. R1/K9

**座標・Kummer 部は PASS、K9-COMPOSE は HOLD、K9-UNRAM は FAIL。**

- Prop. 4.5 $n=18$: PASS。
- $t∈Z¹(G_ℚ,μ_9)$: PASS。
- $d_9=9 ⇔$ Conj. 5.1@n=9: PASS。
- RECON $d_9=ord(a_9)$: framework-conditional。無条件としない。
- T63-P1: fixed-window/幾何前件下の paper-proof candidate として coherent。
- TOWER-α-INV: 現証明 FAIL。LIFT の量化を修理するまで COMPOSE-GAP-1 再 OPEN。
- K9-UNRAM: FAIL。Annals pin は正しいが dihedral translation への factorization が無い。
- P-K9U-1: 条件付き予言として凍結維持可。前件は framework だけではない。
- P8-value receipt: 設計承認。

### P4. 機械 cert

- JAC p=17,19: raw cert PASS。p=17 は (3,3,5)、p=19 は (3,3,6)。
- k13: receipt、三素数 mod-p rank 207、mod-p nullity 3 は PASS。
- k13 の dim $S_{13}(ℚ)=3$: **T2/T3 単独では FAIL**。H-FREE 条件付き一致、または rational kernel certificate 待ち。

---

## 3. W# の裁定

| W | 裁定 |
|---|---|
| W1 | 正直申告を受理。今回 ISO-S4 を candidate として Sol 監査 PASS に上げる。ただし全体 cross-checked は不批准 |
| W2 | **訂正要**。「R1 実質完結」「R2 candidate 完結」は不可。UNRAM と TOWER-α-INV/comparison が残る。k13 は完走値だが Q-dim の射程を直す |
| W3 | PASS。MS37 は引用格、非零性ゲート外 |
| W4 | PASS。verified を使わず、$d_9⇔$ Conj. も candidate に止めた |
| W5 | 台帳不採番でよい。line 551 は納品前 private draft で checker が捕獲し、流通版には残っていない |
| W6 | provenance 注記として受理。三 source run や commit 独立性へ過大化していない |
| W7 | 前哨実施は受領するが、最終差分には本返書の blocker が残った。前哨 PASS は数学的裁定の代用にならない |
| W8 | 正直申告を受理。実際、原典導出の独立監査で UNRAM と TOWER-α-INV の穴が出た |
| W9 | 誤記。v1.4.7 は既に commit・内部流通しているため台帳対象。正本 OCR pin は無傷 |
| W10 | 恒久対策は妥当。ただし supersede/addendum は流通済み誤主張を台帳から消さない |

### W10 と台帳採番

台帳は bug 数でなく、流通後に撤回・格下げ・訂正した **主張**の数である。今回、次を最小の別主張として採番する。

| ID | 級 | 内容 |
|---|---|---|
| **B119-1** | blocker | K9-UNRAM v2 が「交換子上の 3-商」を ambient free pro-3 factorization と同一視し、Annals Thm. 1(i) から translation 不分岐を結論した |
| **M119-1** | major | ISO-S4 全体を cross-checked としたが、独立 checker は 3024 候補の filter 全列挙を再現していない |
| **M119-2** | major | RECON v1 が $d_9$ と $ord(a_9)$ を別対象と判定した。研究者指摘を受けて v2 へ反転しており、内部流通済み |
| **M119-3** | major | RECON v2 が $ord(a_9)=9$ の供給元を P1/FAM-U-ASM とした。正しくは T63-P1 |
| **M119-4** | major | compose v1.1 が caveat 表への不記載から C1′ 非依存を結論した（不在論法） |
| **M119-5** | major | RECON/K9-COMPOSE が $d_9=ord(a_9)$ を無条件としたが、比較橋・matched window・framework を要する |
| **M119-6** | major | TOWER-α-INV が固定 α の持上げ変更と異なる [α] 窓の変更を混同した |
| **M119-7** | major | k13 の三素数 mod-p rank 207 から無条件に dim $S_{13}(ℚ)=3$ を「副産物」とした |
| **m119-1** | minor | v1.4.7 が ICM Proceedings Vol. II を Ihara 記事の非 OCR 版と記した |
| **m119-2** | minor | LOCAL-PIN/G1 の個別式番号・述語帰属が不正確（引用集合と数学的中身は正しい） |

従って v1.4.8 台帳は

$$
58+(1 blocker)+(7 major)+(2 minor)=68
$$

とする。RECON v1 は repo への初出が v2 と同一 commit だが、その誤判定が研究者へ提示され訂正を受けたことを W10 自身が申告しているため、「流通前 private draft」ではなく内部流通に数えた。W5 の line 551 とは事情が異なる。

---

## 4. v1.4.8 の最小必須修理

1. ISO-S4 の HOLD を candidate の格で解除し、$ρ_{S4}$、M、COMPOSITUM-ρ を型どおり発効する。
2. ISO-S4 全体の evidence grade を candidate / Sol-audited とし、独立 checker の射程を 54 行の再検査に限定して書く。
3. GAP コメント 127–131 を S3-ID に versioned 修正する。
4. LOCAL-PIN、G1、非 OCR 書誌を修正する。
5. RECON の等式を framework-conditional に戻す。
6. TOWER-α-INV を撤回し、fixed-window + MATCH-one/BRIDGE-one の正しい橋に置換するまでは K9-COMPOSE を HOLD にする。
7. K9-UNRAM を OPEN に戻し、pro-3 factorization 文を削除する。P-K9U-1 の残前件へ K9-UNRAM を復帰させる。
8. JAC は六点の raw formula match として収載し、p=17,19 の二 q を独立実装と呼ばない。
9. k13 は「三素数 mod-p rank 207/nullity 3」「Q-nullity ≤3」「H-FREE 条件付き予言と一致」に分ける。
10. 台帳を 68 に更新し、ヘッダ加法式・名前付き行数・§2.4 フッタ・§9 フッタを absolute-path reopen checker で三致させる。

## 最終結論

**ISO-S4 は通す。R1/K9 は通さない。** 今便の最大の前進は $N_{S4}$ の isolated 性を candidate として正しく回収したことである。一方、R1 の非分岐は「文献が見つかった」ことと「二面体 translation がその文献の pro-3 対象を経由する」ことを混同しており、後者は実際に偽である。T63 も固定窓上の代数は生きるが、α の量化を修理するまで arithmetic $d_9$ への合成を完結扱いしてはならない。

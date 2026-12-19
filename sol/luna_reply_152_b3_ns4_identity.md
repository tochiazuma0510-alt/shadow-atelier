# B3: census83 control と (N_{S4}) identity / isolatedness 監査

監査日: 2026-08-16。production GAP は実行していない。対象は、`iso_census83_deep15_v1.g` の P2 S4 control、`d972_phase0_v1.g` の TRIAD (N_{S4})、および `d972_h1_ns4_v1.g` の A-5/A-1--A-4 bridge である。

## 結論

1. **P2 control と TRIAD (N_{S4}) は、canonical PB3 marked generators (x,y) の像という意味では同一と判定してよい。** 両方が同じ GF(8) 行列 (S,T) から同じ (X=(ST^{-1})^2, Y=S^{-1}XS) を作り、H1 script が (X,Y) の literal equality と像群の element-set equality を再計算している。ただし、cert は PB3 presentation の kernel map や full (B_3) lift を別形式で保存していないので、これは common canonical generator convention を受け入れた marked-image/kernel bridge である。

2. **isolatedness は GAP の有限再実行としては PASS (54/54) だが、厳密な格付けは `GAP cross-reexecution / candidate` に留める。** H1 は全 (54) shadow について quotient endomorphism (psi) の well-definedness と `Kernel(psi)=1` を再計算し、`CorrectedShadows` は hexagon・generation・surjectivity を通った行だけを返す。しかし receipt に各 (f)（word/permutation）を保存しておらず、helper 非共有 Node/Python checker も Lean 証明もない。従って repo の strict 定義（`docs/道具と検証の序列.md:3,11-13,22-24`; `provenance/CLAIMS.md:5-8`）で **cross-checked / verified と呼ばない**。台帳 1133 の「機械判定」「H1 閉」はこの限定付きの機械結果として読む。

3. (M=K^{(9)}\cap N_{S4}) の isolatedness は、(K^{(9)}) の定理と Prop. 3.15/INT を介した**条件付き帰結**である。Phase 0 の M cert 自体は `[0-2]=UNKNOWN` のままで、M の (B_3)-normality も script 内では仮定扱いである。これは B3 A/B terminal ではない。

4. `zcensus83` の 83 target + 57 control rows は別物である。`zcensus83_v1.g` の `CONTROL57` は `lins_census_2000` の marked normal subgroups に対する `e|6` calibration であり、P2 の PSL(2,8) shadow window ではない。`iso_census83_deep15` の “census83 control S4” だけが今回の identity bridge に使える。

## identity bridge の直接証拠

### 1. 生成元像と marked quotient

`search/d972_h1_ns4_v1.g:29-42` は TRIAD 側で

```text
S = MakeMatGF8(1,0,1,1),  T = MakeMatGF8(4,3,1,5)
X = (S*T^-1)^2,            Y = S^-1*X*S
```

を作り、`Group(X,Y)` の order 504 と (N_{m ord}=9) を得る。同じ script の `:44-56` は P2 側にも**同じ二つの行列リテラルと同じ式**を使う。

`search/d972_h1_ns4_v1.g:58-71` が次を GAP 内で再計算する。

```text
x_generator_equal       = (X_triad = X_census)
y_generator_equal       = (Y_triad = Y_census)
group_equal_as_set      = Set(Elements(G_triad)) = Set(Elements(G_census))
order_equal, nord_equal
source_matrix_S_equal, source_matrix_T_equal
```

cert `search/certs/d972_h1_ns4_v1_20260813.json` の `a5_window_identity` は全て `true`、双方の order は 504、(N_{m ord}=9) である。したがって canonical (PB_3=\langle x,y\rangle) の marked map

\[
  \phi_{\rm triad}(x)=X=\phi_{\rm P2}(x),\qquad
  \phi_{\rm triad}(y)=Y=\phi_{\rm P2}(y)
\]

が同じなら、

\[
  \ker\phi_{\rm triad}=\ker\phi_{\rm P2}=N_{S4}
\]

となる。これは「同じ有限群 order」だけからの推測ではなく、marked generator images の比較である。

残る型の注意は二つある。

- `BuildQTGeneral` は common helper の six-coset (B_3) model (`search/week3-battery-common.g:202-233`) であり、H1 cert は full `s1,s2` permutation の equality を保存していない。従って (B_3)-normality/lift の独立 receipt ではなく、canonical helper を信頼した bridge である。
- P2 は `iso_census83_deep15_v1.g:172-197` の明示 PSL(2,8)/GF(8) calibration である。`s4_fullpre_census_v2`（Hol((mathbb Z/9)) census）とは別対象であることを P2 cert の `name_note` が明記する。

### 2. c-in-N と charming-pair enumeration

`search/iso_census83_deep15_v1.g:172-197` と H1 の `search/d972_h1_ns4_v1.g:114-129` は、P2/Triad で `c=1` in the quotient を assert する。H1 cert は `c_in_n_s4_assert=true`。

H1 の有限宇宙は次の通りである。

- `search/d972_h1_ns4_v1.g:122-124`: `CharmingSetOf(9) = {m : gcd(2m+1,9)=1}`, cardinality 6（実際 (m=0,2,3,5,6,8)）。
- `:126-130`: `|DerivedSubgroup(PN)|=504`、candidate total (504\cdot6=3024)、`CorrectedShadows` 後の `shadow_total=54`。
- `:99-112`: `f` は `Elements(DerivedSubgroup(PN))` 全件、hexagon の `f*TH(f)=1` と `RtOf(W,m,f)=c^m` を通過し、さらに
  `Size(Group(x^u,f^-1*y^u*f))=Size(PN)` を満たすものだけを shadow とする。

従って 54 は、コードが採用する F2 定義の有限 candidate universe に対する exhaustive count である。ただし JSON は各 row の `m,u,well_defined,kernel_size` だけを保存し、`f` の word/permutation を保存しない。このため 54 個の個別 witness を別 checker が再生する standalone certificate にはなっていない。

### 3. kernel / settled / surjectivity bridge

`search/d972_h1_ns4_v1.g:132-149` は返された 54 shadow の各々に対して

```text
psi : PN -> PN,
  x |-> x^u,
  y |-> f^-1*y^u*f
```

を `GroupHomomorphismByImages` で作る。`psi=fail` は well-defined failure として reject し、成功 row では `Size(Kernel(psi))=1` を保存する。cert の

```text
shadow_total = 54
kernel_trivial_count = 54
all_kernel_trivial = true
kernel_size = 1 for every listed row
```

はこの再実行の結果である。

canonical quotient (pi:PB_3\twoheadrightarrow PN=PB_3/N_{S4}) と、上の (psi) が (pi\circ T_{m,f}=psi\circpi) を満たすという typed bridge を採用すれば、

\[
  \ker\psi=1 \quad\Longleftrightarrow\quad \ker T_{m,f}=N_{S4}.
\]

また `CorrectedShadows` の generation test (`:106-107`) は (psi(PN)=PN) を直接確認している。確認しないとしても、有限群 (|PN|=504) 上で `Kernel(psi)=1` なら injective なので finite-cardinality により surjective である。従って各 accepted row は quotient-level の settled/surjective shadow である。

この推論は、定義ノートの `docs/week1-定義ノート.md:170-179`（`settled`、`isolated`、reduction、Cor. 5.4）に対応する。**全 shadow の candidate enumeration が完全である**という F2/正典の有限 parametrization を別途受け入れれば、54/54 から (N_{S4}) isolated (PB3 sense) が出る。そこまでの意味で台帳 1133 は「H1 閉」とした。

### 4. (M=K^{(9)}\cap N_{S4}) への橋

`search/d972_phase0_v1.g:166-179` は N_S4 alone の order 504 / (N_{m ord}=9) と shadow 54 を測る。M は `:193-201` の block-diagonal construction

```text
XM = DirectSumPerm(g9.x, 27, Xperm, 9)
YM = DirectSumPerm(g9.y, 27, Yperm, 9)
```

で `|PB3/M|=1,469,664`、`M_ord=18` を得る。`d972_phase0_v1.g:205-209` は `|B3/M|=6*|PB3/M|` を **M normal in B3 を仮定して**導出する。

同 script の `:241-253` は `[0-2] (H1) M isolated` を `h1Status="UNKNOWN"`, `h1Method="not_attempted"` として保存している。従って Phase 0 cert 単体は M isolated の証明ではない。

`docs/notes/d972_h1_adjudication_v1.md:12-14,76-80` の INT/Prop. 3.15 は

\[
  K^{(9)}\ {m isolated}\ \wedge\ N_{S4}\ {m isolated}
  \Longrightarrow M\ {m isolated}
\]

という一方向の条件付き橋である。(K^{(9)}) の isolated は Thm. 4.3 の既知前件だが、ここでの N_S4 側は上記 machine/candidate measurement に依存する。逆向きや M の直接 marked-factor-map 計算は得られていない。

## census83 の二つの意味を分離

| 名称 | 実体 | 今回の identity への効用 |
|---|---|---|
| `iso_census83_deep15_v1.g` P2 | PSL(2,8)/GF(8), (c\in N), order 504, P2 shadow 54/54 | **使用可**。H1 が TRIAD と marked (X,Y) を比較 |
| `zcensus83_v1.g` / `zcensus83_data.g` | `lins_census_2000` の TARGET83 + CONTROL57。`zcensus83_v1.g:31-65` は B3 subgroup の index/normality を測り、`:85-106` は CONTROL57 の `e|6` calibration | **使用不可**。P2/N_S4 identity や 54-shadow isolatedness を含まない |

後者の cert は `zcensus83_v1_20260812.json` / `zcensus83_v2_20260812.json` であり、P2 cert の代用にはならない。P2 cert 自身も `s4_settled54_v2` を baseline として pin し、`s4_fullpre_census_v2` との NAME-COLLIDE を記録している。

## 格付け・ledger 照合

- `provenance/LEDGER.md:3113` (裁定1132) は H1 を N_S4 isolated へ帰着し、`provenance/LEDGER.md:3114` (裁定1133) は同一 marked image + 54/54 machine rerun により H1 閉と記録する。
- `docs/状態.md:41` と `docs/notes/session_20260813_results_index.md:60-61` も同じ運用状態を記録する。
- 一方 `docs/notes/d972_h1_adjudication_v1.md:123-129` は H1 前の「census control が同一か未確認」を記録した古い発注仕様であり、H1 cert がその A-5 を埋めた。ただし `provenance/CLAIMS.md` を `N_S4|d972_h1|census83` で検索しても専用 claim 行はなく、独立 Node/Python verdict も存在しない。
- `sol/sol_reply_141_enum.md:136-141` の isolated 読みは H1 cert の machine result と INT に基づくが、Lean verified という主張ではない。

したがって最も強い正確な表現は

```text
N_S4/P2 marked-image identity: GAP cross-reconstruction PASS
N_S4 isolated: finite GAP 54/54 candidate measurement, complete-enumeration conditional
strict helper-independent cross-checked: not established
Lean verified: false
M=K^(9) cap N_S4 isolated: conditional on the preceding typed bridge/INT
B3 A/B terminal: not claimed
```

新しい checker は追加していない。現行 cert に各 (f) witness・permutation action・free/quotient replay data がなく、ここで JSON の自己整合性だけを検査する checker を作っても strict cross-check にはならないためである。必要な最小の昇格資産は、H1 producer の次版で 54 accepted rows の (f)-word（または PN permutation images）、(X,Y)、relation/hexagon/generation receipt を lossless に保存し、それを helper 非共有 Node/Python が再計算することである。

## provenance SHA-256

| file | SHA-256 |
|---|---|
| `search/certs/iso_census83_deep15_v1_20260812.json` | `dfae5e529489a7502c9330a54c9aaeb4af54458bcbc9c300f3e0f8952e4f9c29` |
| `search/iso_census83_deep15_v1.g` | `e40c4b0a5fc53090a9c5a5574880a72855aaaca15097878e3827844634251f3a` |
| `search/certs/d972_phase0_v1_20260813.json` | `dbd34c59638363762cee1eb77720625704935e50a269528df0f88daeaf3841fe` |
| `search/d972_phase0_v1.g` | `95dd7b45fef229cf54ae31c365701be64bb4abf569db7e5e7946d59750075783` |
| `search/certs/d972_h1_ns4_v1_20260813.json` | `a100893d151b4f4885bab8d950d09fc9d7b875d5651481ae9496f6edc93c8292` |
| `search/d972_h1_ns4_v1.g` | `38fda9322d494f75e5eb382fee21777391aba4201b42349f6d4b760ffc525ab0` |
| `search/zcensus83_v1.g` | `b9c22b0457346c0512f4cdd9eb18dbac63fdba072a9c769cfbd8b7de07b7b484` |
| `search/zcensus83_data.g` | `8b8f7b44f0cf8568006cd765b70ca110835155b8896774eaef67873b6a2ea5d1` |
| `search/certs/zcensus83_v1_20260812.json` | `4620f8feda1f3b0588d9959ff47fa2868ff289a3b75105d461dd2782d8acc1b5` |
| `search/certs/zcensus83_v2_20260812.json` | `bc7e4294e6e9e4864437f666e893f7fafe21c15bce8edc7a4d604ec1f9481e90` |
| `docs/notes/d972_h1_adjudication_v1.md` | `42cc54b38dab0f035e064e8fa74def91be68d67fbe501b8f49350245bbe1dc0d` |
| `docs/notes/census83_readout_v1.md` | `07dcc5bc27df7f313801c4303a84fd9ca49c23d9712b18ece5a758c52496089f` |

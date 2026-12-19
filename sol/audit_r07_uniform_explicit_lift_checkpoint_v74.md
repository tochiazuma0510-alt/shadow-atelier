# R07 一様明示リフトの到達点固定 v74

作成日: 2026-08-25  
役割: Sol 数学監査 / 再開点の固定  
監査時 HEAD: `50af15eba9d64f72a11553a3879b9fabc78bfebc`  
格: 状態監査。既存の paper-proof、有限 cross-check、candidate をそれぞれ元の格のまま整理する。新しい lift 定理や witness を宣言しない。`verified=false`。

## 0. 結論

元の全有限 B4 位相に対する **一つの cofinal な一様明示リフトは、まだ完成していない**。
しかし、「何も出来ていない」のでも、「各段で存在を探す弱い方法しかない」のでもない。
既に次の三つは書かれている。

1. R07 の固定された明示 B3 seed と有限深さの literal 補正。
2. 補正列から一つの極限語を作る nested product 定理。
3. 各 finite chief step で `CORRECTION` または完全な `OBSTRUCTION` を返す有限 selector。

未証明なのは一つの load-bearing 命題である。

> **全 actual coupled diagram-chief 段で selector が `OBSTRUCTION` ではなく必ず
> `CORRECTION` を返し、その補正が row-9 mark と全 side gate と未来段の
> admissibility を保存する。**

v72 により、この命題の存在障害は actual normalized Brunnian cokernel

\[
 \mathcal O_{{\rm Br},n}
 =Z^{\rm rel}_{3,n}/\mathscr P_n(\ker E_n)
\]

の class

\[
 o_n=[\beta_n+\mathscr P_n(c_{0,n})]
\]

へ縮約された。従って今後の再開点は **`o_n=0` の全段定理と side/future preservation**
である。相対 dihedral 定理、B3 seed、compactness、有限 selector の定義を再び作り直してはならない。

## 1. 今回読了して突き合わせた範囲

次を 2026-08-25 時点の一つの研究線として突き合わせた。

- `docs/研究目的.md`、`docs/week1-定義ノート.md`、`provenance/CLAIMS.md`、
  `docs/対話帳.md` の現行記帳。
- relative-dihedral v1--v3 と R07 / B4 証明稿 v4--v73 の全稿。
- `sol/sol_reply_159_iv.md` の R07、一様 selector、648、actual A.18、
  normalized Brunnian に関する全節。
- 157co の finite chief selector、157dp/dq の actual finite branch、
  157eb--em と C-11--C-13 の後続 target6 系、972 全面監査。
- task 162 の R07 order-9、row-9 power bridge、K2 total-fibre 型監査、
  p=2/3 joint word、class-five literal A.18、class-six checker 準備の最新報告。
- arithmetic 648 の型付け訂正 v67。

この範囲より後に full-run artifact または新しい proof が追加された場合だけ、本稿を
v75 以後で更新する。本稿を無言で上書きしない。

## 2. 構成対象を固定する

目標は「各 finite stage に何か lift が存在する」という弱い命題ではない。
一つの full isolated B3/B4/B5 diagram ladder を取り、明示語

\[
 f_{n+1}=f_n c_n,\qquad c_n\in U_n^{\rm roof}
\]

を整合的に作る。各 `f_n` は次を同時に満たす必要がある。

1. 二つの literal B3 hexagon。
2. printed order の五 coface A.18 pentagon。
3. coface / deletion / representative independence。
4. row-9 roof mark、reduction compatibility。
5. heart、charming、onto。
6. 次段で補正可能であるという future-safe invariant。

そのとき v64 により

\[
 f_\infty=f_0c_0c_1c_2\cdots
\]

が収束し、元の profinite GT 条件を満たす。v61 の power bridge により、整合した
row-9 lift から R07 の fixed roof value を持つ lift を得る。従って「一様明示リフト」とは
上の `c_n` を返す correction-only rule を意味し、stagewise compactness の存在証明とは区別する。

## 3. 完成している構成部品

### 3.1 relative dihedral と B3 seed

- v3 の `RUNG-UNIF` は
  \(q_n=3^{n+2}\) 上で一つの整合した相対 dihedral B3 product ladder を明示する。
  ただし abelianization lattice が \(2\mathbf Z^2\) に止まるので **noncofinal** である。
  これは局所補正式の較正であって、元の全有限位相の完成ではない。
- R07 の literal core は

  \[
  \chi_{07}=[x,y][y,z]^{-1}
  \]

  に固定されている。比較用 R40 は
  \(\chi_{40}=[x,y]^{10}[y,z]^{-1}\) である。
- v8 で exact R07 mark を持つ完全明示 B3 representative を固定した。
  v9--v11 は correction を順に深くし、v11 で

  \[
  f_{07}^{(4)}\equiv\chi_{07}\pmod{\gamma_5}
  \]

  と exact K2 mark を得た。従って **B3 seed を再構成する必要はない**。

### 3.2 finite lower-central / pronilpotent 部分

- v12--v16 と v34/v47 の修理後、class-five の紙上存在は維持される。
- task 162 の literal A.18 class-five 語は producer candidate である。
  `C5=(313599,2,-1,-2,0,1)` は direct literal five-coface replay を通したが、
  独立 full checker は未完なので cross-checked ではない。
- class-six は checker が GHA-ready になっただけで、full run は未実行である。
- v41、v45、v46 は pro-3、全 odd-adic、全-prime pronilpotent の順に
  exact R07 core と整合する all-degree word を与える。v58 は各 finite nilpotent rung の
  ordinary finite word を materialize する。
- ただし v42 により relative \(PSL(2,8)\)-formation kernel は全 pro-p 商から見えない。
  従って pronilpotent 完成は nonnilpotent B4 gate を決めない。

### 3.3 B4 component と有限 actual branch

- v19 の four-forget identity により、settled B3 word から最初の B4 pentagon component は
  canonical に作れる。
- v24 により four-forget tower 全体は \(\operatorname{Brun}_4\) を殺すため noncofinal。
  ここから先の問題は Brunnian chief layers の吸収である。
- 別の row37 finite branch では、157dp が concrete \(A_5^4\) chief layer、
  157dq が次の total-linking \(C_3\) chief descent を cross-checked に通した。
  これは actual finite B4 で **二段進んだ**強い有限成果である。
- しかし後続の固定 target6 について C-13 は、採用した大きい過大補正空間にすら
  target が属さないという cross-checked NO を与える。これは全 roof の非存在定理ではないが、
  row37 の二段成功を「そのまま全段へ続く一様 lift」と数えることを禁じる。
  現在の constructive 本線は row37 固定枝ではなく row9/R07 の selector である。

### 3.4 exact correction domain と uniform assembly

- v37 は finite window で raw correction domain を exact に同定する。
  \(q(\Pi_S)=R_S(G)\) であり、coarse mark を保存する補正は
  \(R_S(G)\cap\ker\pi\) にある。
- v39 は relation-satisfying relative GT subgroup
  \(\mathcal K_S^{GT}\) を定義する。ただし R07 residual がその finite image に入るという
  membership は未証明である。raw word coset の exactness と GT-zero coset の非空性を混同しない。
- v64 は nested correction product を完成している。各段で correction が一つ返れば、
  それらを一つの極限語へ組み立てる部分はもう問題ではない。
- v65 は target を exact R07 固定ではなく row-9 marked safe class
  \(E_n^{(9)}\) に置き、局所 rule

  \[
  \kappa_{n+1}^{(9)}:E_n^{(9)}\longrightarrow U_n^{\rm roof}
  \]

  を要求する正しい constructive specification を書いた。
- v66 は supplied typed chief step 上で完全 finite enumeration を行い、必ず
  `CORRECTION` または complete `OBSTRUCTION` を返す decision selector を書いた。
  これはアルゴリズムの totality であって、全段 `CORRECTION` の定理ではない。

従って研究者の「もう書いてなかったか」への答えは明確である。
**一様積と selector は書いてある。書いていないのは selector が常に correction 側へ出る証明である。**

### 3.5 remaining obstruction の縮約

- v33、v37--v39 により defect は Brunnian と relative formation residual の交わりへ局在する。
- v48、v52 は moving \(PSL(2,8)^t\) strips を bounded graph と leaf elimination に縮約する。
- v68--v70 は cyclic relative obstruction を分類する。
  factor orbit 3/9 は correction-only、induced block も correction-only。
  fixed characteristic-three ordinary \(H^2\) で残り得る Jordan block は \(J_7,J_8\) だけである。
- v71 は欲しい fine lift を仮定せず coarse quotient から chief action を定義し、
  literal A.18 Jacobianを exact に与えた。これで action の循環論法は閉じた。
- v72 は actual higher Brunnian target を normalized projectionで取り出し、joint obstruction を
  一つの canonical cokernel class \(o_n\) へ縮約した。`o_n=0` のときの correction
  \(c_n=c_{0,n}-S_n(\beta_n+\mathscr P_n(c_{0,n}))\) も明示されている。

ここまでで「補正をどう書くか」は分かっている。残るのは、その式の入力 class が
全 actual 段で 0 になることを示す構造定理である。

## 4. 未完成項目を二本に分離する

### U-LIFT: 一様明示リフトの数学ゲート

全 actual coupled diagram-chief step \(n\) について次を証明する必要がある。

1. affine hexagon fibre \(E_n(c)=-h_n\) が非空。
2. normalized class \(o_n\in\mathcal O_{{\rm Br},n}\) が 0。
3. 選んだ \(c_n\) が row-9 mark、reduction、heart/charming、onto、representative independence を保存。
4. 補正後の \(f_{n+1}\) が次段の safe classに入る。

現在 2 の moving/induced blocks は閉じている。未処理は actual cokernel の fixed part、
特に実在するなら \(J_7/J_8\) と fixed simple-factor obstruction、および 3--4 の side/future gate である。
これが閉じれば v64 を適用して一つの cofinal explicit lift が完成する。

### A-TYPE: Ihara 証人への算術ゲート

有限 census は二つの order-324 候補 \(A_9,A_{12}\) と

\[
108+216+216+432=972
\]

の分割を cross-checked に与え、row 9/36 は両候補の外にある。しかし実際の
arithmetic image がこの二候補のどちらかであるという \((H_{\rm pair})\) は
`BLOCKED_UNKNOWN` である。従って、U-LIFT が完成しても A-TYPE を閉じるまでは
「非算術」「Ihara 証人」とは呼べない。

U-LIFT と A-TYPE は独立である。648 の row typing を待って U-LIFT を止める必要はなく、
U-LIFT を閉じても 648 roster が自動で選ばれるわけではない。

## 5. 最新の機械結果の格

2026-08-25 時点では次を昇格させない。

- K2 total-fibre v3 producer: wrapper 修理と selftest まで。full GHA artifact は未確定。
- K2 independent v2: GHA-ready。arithmetic selection は
  `FINITE_INDEX3_CENSUS_CROSS_CHECKED_ARITHMETIC_SELECTION_BLOCKED_UNKNOWN`。
- 過去の `valid=216`、roof histogram `2本×108 / 0本×864`:
  independent typed full run 前の candidate。算術 108 と同一視しない。
- p=2/3 の同一 616-letter word: producer candidate。full independent PB4 replay は未実行。
- class-five literal A.18 word: producer candidate。
- class-six literal checker: GHA-ready、full mathematical verdict pending。

これらは有用な finite/lower-central canary だが、U-LIFT の全称量化子を閉じない。

## 6. supersession と撤回の固定

今後、次の古い文を復活させない。

1. v3 §9.4 の明示 arithmetic-648 classifierは v67 により supersede。
2. v13 の filtered affine omission は v34 が修理。class-five existence は維持。
3. cyclic \(\rho\)-norm と literal A.18 の同一視は v47 と task-162 v2 で撤回。
   direct literal replay のみを使う。
4. v54 の p=2/3 gluing は relation-complete v55 が supersede。
5. 157dq の旧 strict-intertwining rejection は撤回され、修正版 positive descent が正しい。
6. C-13 の「補正は次数2まで」という説明は撤回。数値 rank/nonmembership だけが load-bearing。
7. v73 の stagewise-outside compactness は v62/v64/v66 および 157co §6 の統合であり、
   correction-only の新しい前進ではない。
8. K2 の整数 108 と \(|A_9\cap A_{12}|=108\) を同じ集合とみなさない。

## 7. 後戻り防止の再開規約

次のセッションは以下を守る。

1. 最初に本 v74 を読む。詳細が必要なときだけ v72、v71、v65、v64、v67 を逆参照する。
2. relative dihedral theorem、B3 seed、row-9 power bridge、nested product、finite decision selector、
   compactness lemmaを再証明しない。
3. 「各段で一つ探す」「弱い compactness へ戻る」を constructive 本線の代用にしない。
4. 次の新定理の標的を

   ```text
   R07-NBO-TOTAL:
   every actual row-9 diagram-chief step has o_n=0,
   and the canonical correction is side-safe and future-safe
   ```

   に固定する。
5. 最初の局所作業は actual \(\mathcal O_{{\rm Br},n}\) の
   moving/fixed decomposition を coarse diagram action だけから導き、fixed quotient が 0、
   または canonical correction image に入ることを示すこと。
6. U-LIFT 完成後にだけ v64 の product を適用する。Ihara 結論は別途
   \((H_{\rm pair})\) を確認した後にだけ宣言する。

## 8. 固定 terminal

```text
R07_EXPLICIT_B3_SEED:                         COMPLETE_PAPER
R07_RELATIVE_DIHEDRAL_PRODUCT_LADDER:         COMPLETE_BUT_NONCOFINAL
R07_ALL_PRIME_PRONILPOTENT_LIFT:              COMPLETE_PAPER
ROW37_ACTUAL_B4_FINITE_DESCENTS:               TWO_CROSSCHECKED_STEPS_ONLY
ROW9_NESTED_PRODUCT_ASSEMBLY:                  COMPLETE_PAPER
ROW9_FINITE_CHIEF_DECISION_SELECTOR:           COMPLETE_PAPER
ACTUAL_NORMALIZED_BRUNNIAN_OBSTRUCTION:        DEFINED_AND_EXPLICITLY_SOLVABLE_IF_ZERO
ALL_STAGE_OBSTRUCTION_VANISHING:               OPEN
SIDE_AND_FUTURE_PRESERVATION:                  OPEN
ORIGINAL_COFINAL_UNIFORM_EXPLICIT_LIFT:        NOT_YET_CONSTRUCTED
ARITHMETIC_H_PAIR:                             BLOCKED_UNKNOWN
FIXED_NONARITHMETIC_648_ROSTER:                NOT_SELECTED
IHARA_COUNTEREXAMPLE_WITNESS:                  NOT_DECLARED
RESTART_POINT:                                 R07-NBO-TOTAL
```


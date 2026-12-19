# 返書 152 — COCYCLE-ABSORB の普遍化監査 v1

- 対象: 便 137 の C_t Z=-A_t T_t と、これを B4-B の全 chief elementary-abelian layer へ普遍化する主張
- 実行日: 2026-08-17
- 範囲: 既存の返書・証明書の read-only 監査。local GAP、GHA 発火、git、既存ファイルの変更は行っていない
- 新規成果物: 本返書のみ

## 0. 判定

結論は二段に分ける。

1. **便 137 の frozen finite universe では PASS (candidate/cross-checked)**。5 component、各 324 roof rows、計 1,620 templates で
   C_t Z subset Im(A_t)、かつ C_t Z=-A_t T_t が成立し、独立 checker の列空間検査も一致した。
2. **「全ての許された B4-stable chief elementary-abelian layer で成立する」は UNKNOWN**。ordinary group cohomology、個別の Fox naturality、または coprime averaging だけからは導けない。この推論を定理として採用することは **refuted** である。

実際の B4 chief layer の非零反例を構成した、という意味の refuted ではない。反証したのは、「既存の cohomology/Fox の前件だけで普遍因子分解が従う」という含意である。裁定は

> FINITE_COCYCLE_ABSORB_137_PASS; UNIVERSAL_TYPED_ABSORPTION_UNKNOWN; B4-B UNKNOWN

である。

## 1. 観測された identity の正確な意味

固定した lower roof row t と elementary coefficient module V に対し、
Gamma=<theta,tau | theta^2=tau^3=1> と置く。cocycle は
z in Z^1(Gamma,V)、許された f-translation の座標空間を U_t、full relation residual の空間を R_t と書く。下段 relation が成立しているので一次 residual は

    R_t(u,z) = A_t u + C_t z.

Z : k^d -> Z^1(Gamma,V) を任意の kernel basis とすると、便 137 の
C_t Z=-A_t T_t は、基底によらない次の主張と同値である。

    omega_t : Z^1(Gamma,V) -> coker(A_t),   z |-> [C_t z]
    omega_t = 0.

したがって「cocycle class が H^1 で coboundary」という意味ではない。多数の行で C_t Z 自体は非零であり、非零像が Im(A_t) に入った、という吸収である。RREF で row ごとに得た T_t は、この objectwise 主張の表示であって、自然な universal map ではない。

## 2. B4 で必要な typed equation

B4 の二つの hexagon と pentagon は同じ係数空間の三本の relation ではない。consecutive B4-stable levels K normal H <= M で、PB3/PB4 側 chief fibers を

    V_3,14 = H_3,14/K_3,14,  V_3,15 = H_3,15/K_3,15,  V_4 = H_4/K_4

と書く。A.18 の coface phi_i を線型化するには、全 i=1,...,5 について

    phi_i(H_3) subset H_4  and  phi_i(K_3) subset K_4

を先に証明しなければならない。これがなければ V_3 と V_4 の間に C_t を作ること自体が型不整合である。

正しい一次 correction map は一つの order-norm と決め打ちせず、

    d_1 : C^1_gen -> C^2_rel = V_3,14 (+) V_3,15 (+) V_4
    d_1(v) = ( N_2 lambda_14(v), N_3 lambda_15(v),
                D_A18-pent(v) ).

と書く。第3成分は実際の five-factor A.18 pentagon word の Fox/Jacobian であり、独立に証明した rho identity がない限り N_5 lambda_5 と置き換えられない。defect beta の correction 条件は

    -beta in Im(d_1),

であって、三つの norm が各々全射という主張ではない。

## 3. なぜ ordinary H2/Fox naturality では足りないか

完全な typed deformation complex を作るなら少なくとも

    C^0_gauge -> C^1_gen -> C^2_rel -> C^3_syzygy

が必要である。最後の syzygy differential と coface cells があれば defect が closed で、その H2 class の消滅が correction modulo gauge に対応する。しかし A.18 の coface homomorphismsだけから、この complex や contraction は得られない。

有限対称群 G に対する H^i(G,W)=0 (p が |G| を割らない場合) は ordinary bar cohomology の事実であって、上の typed relation complex が bar complex と quasi-isomorphic だとは言わない。PB3 の二つの fiber と PB4 pentagon fiber も一般には同じ G-module ではない。

Fox derivative が与えるのは、module map/base-change に対する Jacobian の可換性だけである。普遍吸収に必要なのは、全対象・roof・chief quotientで自然に作られた S_t,H_t があり、

    C_t + A_t S_t = H_t d^1

を満たすことだ。z in ker(d^1) に制限すれば C_t z=-A_t S_t z が従う。これは observed T_t より強い chain-homotopy statement である。

### 3.1 joint correction の反モデル

central trivial module V=F_p、p>5 で三つの cyclic correction を並べると

    v |-> (2v,3v,5v) in F_p^3.

各 norm は全射でも像は一次元で、例えば (1,0,0) は補正できない。これは PB4 の実例ではないが、「個別 averaging から共通 correction が出る」という含意の反モデルである。

### 3.2 base-change naturality の反モデル

任意の体 k 上で

    A_L(u)=(0,u),  A_K(u)=u,  q_R(x,y)=y,
    C_L(z)=(z,0),  C_K=0,  q_Z=q_U=id

と置くと、自然な可換 square と全射 vertical map がある。粗段の obstruction は零だが、細段では [C_L z] が coker(A_L) で非零になる。これは実 B4 quotient ではなく、naturalityだけでは吸収の伝播を証明できないことの論理的反モデルである。

従って実際の B4 で普遍主張を証明するには、上の typed chain-homotopy、または同値な全段の strict inclusion

    ker(q_R) subset Im(A_L,t)

を別途示す必要がある。

## 4. 既存 frozen cert の格付け

便 137 の既開示データと producer/checker cert を監査した。これは digest 開示後の再構成であり、普遍 theorem の prospective discovery ではない。

| component | dim V | dim Z1 | rank A_t | rows with C_t Z nonzero | residual failure |
|---|---:|---:|---:|---:|---:|
| orbit bundle + | 21 | 25 | 17 | 318/324 | 0 |
| orbit bundle - | 21 | 24 | 18 | 318/324 | 0 |
| trivial character + | 7 | 10 | 4 | 312/324 | 0 |
| trivial character - | 7 | 9 | 5 | 312/324 | 0 |
| support-two orbit | 12 | 15 | 9 | 297/324 | 0 |

合計は 5 x 324 = 1,620 templates。根拠ファイルは次である。

- search/certs/cocycle_absorb_137_t_families_v1_20260815.json — producer SHA-256 adf9ceb2e074792ebc6b381fb595783716e2697e85db31188f7f22163f364c34
- crosscheck/verdicts/cocycle_absorb_137_t_families_check_v1_20260815.json — checker SHA-256 1baba05dacd4ce0bbeefb4cbbefc62f37fbd8fc44c07fe1800024140a2b39ebf
- sol/sol_reply_137_whyvoid.md §1.4, §3.1 — factorization and positive-control counts
- sol/sol_reply_140_finish.md §§2.1–2.5 — cokernel/relative-complex formulation and GEN-COVER separation

この cert は frozen S4/K3 roof の五 component を全量化したものであり、任意の B4-stable chief factor、任意の non-semisimple module、任意の mixed prime、任意の PB4 pentagon coface diagram を量化していない。個別解 T_t を自然な universal S_t と読み替えてはならない。

## 5. 普遍 theorem に必要な追加前件

普遍 COCYCLE-ABSORB を定理へ格上げするには、少なくとも次を一つの cofinal typed family で証明する必要がある。

1. **型の閉鎖**: 全 A.18 coface が定義域・値域を保ち、五つの transport mapが chief fibersへ降りる。
2. **完全な relation complex**: syzygy differential と coface cellsを構成し、実 pentagon word の derivativeを含める。
3. **自然な contraction**: 全 chief V、全 marked roof t、全 characteristicで C_t+A_t S_t=H_t d^1 を示す。finite RREF solutionsでは足りない。
4. **量化の安定性**: core/intersection、isolatedization、base-change後も homotopy が descendし、B4-stability と markingを保つ。
5. **side gates**: correction 後も onto、charming/heart、representative-independenceを保つ。

p が 2,3,5を割らない場合の averaging は、三本の relationを同時に解く contractionの代用にならない。p=2,3,5 では個別 normの cokernelも残り得るので、むしろ typed identityの直接証明が必要である。

## 6. GEN-COVER は独立

吸収が成立すると各 cocycle defectを relation solution spaceへ戻せる。しかし generation は別問題である。固定 rowの affine solution spaceと bad lociを

    S_t = {v : A_t v=b_t} = v_0 + ker(A_t)
    S_t minus union_{J proper W-submodule} B_{t,J} is nonempty.

と書くのが正確な GEN-COVER である。relation solvability、または omega_t=0 は、この non-coveringを含意しない。既走21次元 componentでも、81 solutions中1個、別 rowでは27中3個が non-generatingだった。有限例で一つ残ったことは、全 chief layerで bad-locus unionが全空間を覆わないという定理ではない。

compact/inverse-limit の B4-Bには、局所 absorptionだけでなく isolated B4-stable chief familyの cofinality、全段・全 rowの fiber nonemptiness、transition surjectivityまたは Mittag-Leffler、correctionと charming representativeの同時 compatibilityが必要である。exact isolated candidateで972-fiberが一つでも0なら、その candidateは A型を certifies する。allpassは非終端である。

## 7. nonabelian tower の限界

nonabelian chief factor S^r では Z^1(Gamma,V)、H2(Gamma,V)、coker(A_t) の線型置換はできない。

- extension classesは pointed nonabelian H2（outer action/abstract kernelを含む）で、加法群ではない。
- cocycleの積は非線型で、C_t Z=-A_t T_t という行列等式の意味がない。
- 中心が自明なら中心 cohomologyでは obstructionを検出できず、outer-actionの lift/compatibility と transported intersectionを直接扱う必要がある。
- generationの bad locusは affine subspaceの有限和ではなく、proper subgroup/normal-subgroupの非線型 unionである。

中心系列の associated graded各層で typed contractionを証明できても、非可換 extensionの commutator termsと自動的には整合しない。core後の marking、onto、charmingも別途必要である。従って elementary-abelian PASSから nonabelian towerへは昇格できない。

## 8. 最終裁定

| 命題 | 判定 | 理由 |
|---|---|---|
| frozen 137の5 component x 324で C_t Z subset Im(A_t) | PASS (cross-checked) | producer/checker residual 0、positive controls全発火 |
| ordinary H2、Fox naturality、個別 averagingから universal COCYCLE-ABSORB | REFUTED | typed complex、joint map、自然な homotopyが欠落。反モデル §3 |
| 全 B4 elementary-abelian chief layerでの actual absorption | UNKNOWN | 全層の型・complex・homotopy・isolated/cofinal compatibility未証明 |
| relation absorption implies GEN-COVER | REFUTED | affine bad-locus non-coveringは独立 |
| elementary-abelian absorption implies nonabelian tower | REFUTED | pointed/nonlinear obstruction と commutator compatibilityが別問題 |
| main B4-B theorem | UNKNOWN / STOP | TYPED_COCYCLE_ABSORPTION_MISSING |

これは A/B の terminal 判定ではない。新しい exact empty 972-fiberを得ていないため、証拠格は frozen finite calculationの cross-checkedに留まる。

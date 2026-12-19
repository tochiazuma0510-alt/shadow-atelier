# Luna reply 159o — ordinary index-3 joint preregistration v1

## 0. 結論

ordinary fair-shell の最初の strict datum について、**outcome を一度も評価せず**、次を producer 側で versioned に固定した。

- index 2 / index 3 の全 transitive subgroup/core class（非正規 `S3` core を含む）
- LINS node
  `16437e56512d99ab2c7ca8328293863fe6b7792504ebd592fa21da9d7952bc37`
  の完全な出典・marked `C3` map
- bootstrap `K1=K^(36) cap N_S4` との joint PB3 quotient
  `G36 x PSL(2,8) x C3`
- isolation と singleton component、従って diamond が変化しないこと
- frozen zero-based row 36 上の **全 raw fibre 48 点**
- 48 点すべての exact signed `x,y` source word
- one-seed predicate、mode gate、CLAIM-COVER、destructive mutants の実行契約

状態は厳密に

```text
PREREGISTERED_NOT_RUN
selected_mode = UNFROZEN_PENDING_CANARY_DERIVED_MODE_TOKEN
rung_name_assigned = false
outcome_evaluated = false
```

である。corrected p=2 の independent replay と p=3 canary が未完で、ORDINARY/SPECIAL の排他的 token も未発行なので、seed predicate は実行していない。段名も付けていない。

## 1. 最終成果物（この三つだけが freeze 対象）

| path | bytes | SHA-256 | 状態 |
|---|---:|---|---|
| `search/d972_rung_ordinary_idx3_producer_v1.py` | 54,140 | `6fc7035cbeff7e77cdb3c89ef10fa577c44c9f3ecfae86e38932206f264bba63` | producer、execute は token 必須 |
| `search/certs/d972_rung_ordinary_idx3_prereg_v1_20260824.json` | 46,431 | `17c1046765eaaec51022f541055d602431baa9f7aa6fb44964f33036c0c23f11` | immutable structural preregistration |
| `search/certs/d972_rung_ordinary_idx3_launch_manifest_v1_20260824.json` | 5,678 | `4463f5c81c945b18be723167ececb95670b22de07654392ac146800e9f4408fd` | prepare-only launch contract |

連続 2 回の prepare が上記と同一の byte/SHA を返した。既存ファイルが同一 byte なら idempotent に受理し、1 byte でも違えば
`STATE_STOP IMMUTABLE_VERSIONED_OUTPUT_MISMATCH` で止まる。

## 2. 入力 evidence pins

全入力を実 byte と SHA で照合してから raw fibre を作る。

| input | bytes | SHA-256 |
|---|---:|---|
| `ops/inbox_codex/sol_task_159o_ladder_launch.txt` | 2,829 | `aa234d0a4ce138aa3e8c8de24c37a601cc8169a9f75d7d04cfc7f0b6d4e16b84` |
| `sol/luna_task_159o_ladder_launch.md` | 11,010 | `0fbda66074adc29caa51b240e28aa649fddd3ee51101b7246e77f0ea9c028670` |
| `scratchpad/d972_idx3_arith_datum_independent_v1.md` | 96,640 | `a2fae0a0365a8f1587781c797120a25532b6d274dedc609bad11c0c22082e31a` |
| `papers/2401.06870-gt-shadows-gentle-version.pdf` | 500,548 | `4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab` |
| `ci/lins_marked_artifacts_32626064970/lins_marked_export/lins_marked_strictness_export_v1_20260823.json` | 51,546,606 | `9fa4fff101d641688b858550e77e3543d7461bc00d149470b81dfdce91fa8324` |
| `search/certs/lins_census_2000_v1_20260811.json` | 3,395,546 | `d0832df8a4e61adff45c5c24c8eba32f5d388f55412907ed5ffdf714b2b4b958` |
| `search/lins_marked_strictness_export_v1.g` | 14,064 | `74924dd639470a48d94770578c9ae9b5e22657483461f2063632150948979ec1` |
| `certificates/K36.v1.json` | 727,834 | `feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719` |
| `crosscheck/verdicts/K36.v1.verdict.json` | 71,093 | `4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b` |
| `certificates/K9.v1.json` | 173,224 | `ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e` |
| `crosscheck/verdicts/K9.v1.verdict.json` | 20,991 | `9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9` |
| `certificates/S4.v2.json` | 287,984 | `c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d` |
| `crosscheck/verdicts/S4.psl.verdict.json` | 470 | `8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28` |
| `search/certs/b3_gentle_source_census_preflight_v1_20260823.json` | 887,124 | `c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2` |
| `crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json` | 4,931 | `e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e` |
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176,474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| `search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json` | 249,817 | `1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9` |
| `crosscheck/verdicts/d972_idx3_arithmetic_crosscheck_v2_20260823.json` | 8,804 | `6fd63e3453854a02f504695876e246f1f9fa388a0b3018db4a15c84ec35db525` |

`§14` の三台帳は混ぜていない。特に P-PENT-4 は preregistered prediction のまま、`PB4/D5_2` の `2^57` 全走査はしていない。本 ordinary producer には `Dpap`、W2、prime-local pent result の branch 自体がない。

## 3. full LINS shell と最初の strict core

### 3.1 artifact authentication

LINS artifact は次を再確認した。

```text
schema              = lins-marked-strictness-export/v1
status              = CANDIDATE_GAP_PRODUCER
verified            = false
one-call bound       = 2000
nodes_total          = 4266
identity excluded    = 1
nonidentity rows     = 4265
claim_cover.complete = true
```

selected row は array zero-based index `357`（one-based ordinal `358`）に一意に存在する。

```text
node_id       = 16437e56512d99ab2c7ca8328293863fe6b7792504ebd592fa21da9d7952bc37
b3_index      = 3
canonical_id  = [a^3, b*a^-1, b^-1*a]
sigma1        = (1,2,3)
sigma2        = (1,2,3)
x=sigma1^2    = (1,3,2)
y=sigma2^2    = (1,3,2)
c=Delta^2     = ()
F2 image      = C3, order 3
PB3 image     = C3, order 3
core_B3(L)    = L, index 3, normal
source digest = c6f20bd5c6edc071c48a6ecd10f09e0dcfd0ef232bfa0ee7d3bf4aba45a60158
```

source digest は exporter と同じ canonical text
`node_key/index/degree/sigma1/sigma2/x/y/c` から再計算した。

### 3.2 index 2 / 3 の全 core class

normal LINS row だけで非正規 subgroup を「無かった」ことにはしていない。degree 2/3 の transitive image を別に分類した。

1. index 2: image は `C2`。braid relation と可換性から `sigma1=sigma2`、kernel は唯一の exponent-parity kernel。`PB3`, 従って `K1`, はこの kernel に含まれるので no-op。
2. index 3, regular image: image は `C3`。braid relation から `sigma1=sigma2`; 二つの generator choice は同じ kernel
   `L3=ker(exp_B3 mod 3)` を持つ。これが selected normal row。
3. index 3, nonnormal image: surjective transitive image は `S3`。`sigma1,sigma2` は共役を除いて相異なる transposition、三つの point stabilizer preimage は同じ core
   `ker(B3->S3)=PB3` を持つ。`K1 <= PB3` なので全て no-op。

したがって producer-side shell inventory では index 2/3 の core class に omission はなく、最初の fair strict source は上の `C3` row である。ただしこの判定の certificate grade はまだ producer candidate で、independent checker 前に段へ昇格しない。

## 4. exact `K1 cap Core` joint quotient

`K1=K^(36) cap N_S4` の cross-checked PB3 marked quotient は

```text
A = G36 x PSL(2,8),  |A| = 23,328 * 504 = 11,757,312.
```

producer は `D36^3` model の marked generators

```text
x = ((1,0),(0,1),(0,1))
y = ((1,1),(1,0),(1,1))
```

を直接閉包し、`|G36|=23,328`、derived order `1,458`、abelianization order `16` を再構成した。`PSL(2,8)` は pinned marking から order `504`, perfect。従って `A` は非自明な `C3` quotient を持たない。さらに marked `G36 x C3` closure を直接数えて `69,984=23,328*3` を得た。

よって selected intersection

```text
H = K1 cap L3 = K1 cap (PB3 cap L3)
```

の PB3 quotient は直積

```text
F2/H_F2 = G36 x PSL(2,8) x C3
order   = 35,271,936
N_ord   = 36
[K1:H]  = 3
[B3:H]  = 6 * 35,271,936 = 211,631,616.
```

marked `C3=<q>` map は

```text
sigma1 -> q, sigma2 -> q,
x=sigma1^2 -> q^2, y=sigma2^2 -> q^2,
c=Delta^2 -> 1.
```

kernel は文字通り `ker(K1-map) cap ker(exp mod 3)=K1 cap L3`。coordinate reduction は `G36->G9`, PSL identity, `C3` forgetful であり、`H <= K1 <= M` を manifest に明記した。ratio 3 なので index-2/S3 no-op や既存 K1 の重複ではない。

## 5. isolation / diamond

`N3=PB3 cap L3` と置くと `PB3/N3=C3`, `x=y=q^2`, `c=1`。

任意の actual shadow target `N3` では derived quotient が自明なので `f=1`。charming unit `u=2m+1` は mod 3 の unit であり、induced map は `q -> q^u`（同値に `x,y -> q^(2u)`）という `C3` automorphism になる。従って kernel は再び `N3`。ゆえに `N3` は isolated で component set は singleton `{N3}`、Prop. 3.14 により

```text
N3^diamond = N3.
```

bootstrap `K1` の isolation pin と Prop. 3.15 から `H=K1 cap N3` も isolated。再び component singleton なので

```text
H^diamond = H.
```

この節は paper-proof + pinned finite reconstruction の producer candidate であり、Lean `verified` ではない。checker は singleton component と両 equality を receipt snapshot から独立再構成する。

## 6. row 36 raw fibre と exact word lifts

target は変更していない。

```text
zero-based row = 36
key = [0,[[4,0],[5,0],[0,0]],[1,2,3,4,5,6,7,8,9]]
full-row SHA = 31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8
key SHA      = 3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac
word SHA     = b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d
```

raw reduction fibre は

```text
{m=0,18} x ker(G36->G9) x {identity_PSL} x C3,
|ker(G36->G9)| = 8,
raw count = 2 * 8 * 3 = 48.
```

順序は `m=[0,18]`、flattened G36 triple の lexicographic order、`C3 exponent=[0,1,2]`。実 roster は `m=0:24`, `m=18:24`; 各 C3 exponent は 16 点ずつ。

| aggregate | SHA-256 |
|---|---|
| full 48-row raw roster | `e78d8ad66801a988d9c1ea2498c333626188c738f683da29c91ea96d4ffb3f11` |
| ordered raw-row digest roster | `19e97449cfde0970b379e3cf7bd982aac6fc4754a3048ccfee1d24ac78e24d0a` |
| ordered signed source-word roster | `fac0d90a32653d15e0d21c006b7ace7e904544c9386e55710d0b135a22dc2d97` |
| Schreier selection trace | `02f06c9e74ef89b69377cd19d99b0313ae0a3a274db227358ee63be577c79655` |
| G36 derived normal-closure trace | `5d51dfedb2667275e63e78444533a0a6e2eb0a32cd4bbcbf80a14fd22e938ed4` |

### 6.1 word-lift mechanism

35,271,936 元を BFS する必要はない。次の deterministic construction を実装した。

1. generator order `x,x^-1,y,y^-1` で `G36` の right-Cayley BFS transversalを全 `23,328` 元について作る。
2. transversal edge `w_g s w_(gs)^-1` は `ker(F2->G36)` に属する。その image を `PSL(2,8) x C3` で追う。
3. residual group は order `504*3=1,512`。deterministic に選ばれた **2 本**の Schreier word で全 residual group が生成された。
4. 各 desired G36 lift の transversal word に、PSL coordinate を identity、C3 coordinate を desired exponent にする residual correction を付加する。
5. 全 48 本について word を `G36`, pinned nine-point PSL permutation, `C3` の三座標へ再評価し、exact coordinate equality を確認する。

source word length は min `38`, max `78`。従って future positive/negative のどちらでも checker が representative を exact word-level で再生できる。outcome receipt は prereg/source を checker に読ませずに済むよう、shell/joint/diamond/rosters/全48 words/predicate/mutants の immutable snapshot を内部に複製する設計にした。

### 6.2 二つの 432 rosters

`IDX3-NN-09/12` の cross-checked finite row lists と frozen 972 key artifact から再構成した。

| roster | count | row-index-list SHA | canonical-key-list SHA | row36 |
|---|---:|---|---|---|
| `seed_pool_432=X\(NN09 union NN12)` | 432 | `99acd3ce41ff6e2d1a6430abea3de0bfb7ee1e82fa825da9118cbd0714339d36` | `ab3c1867a11b5f425b55c40d2582ca586b8774f4b282a69addd763a26abd105b` | in |
| `symdiff_432=NN09 triangle NN12` | 432 | `29f65cd6951bb0f3c19f4982b4f0be4b6e6841f990f8a96a6f1b235495de2e81` | `263d3d57fc179406b6d146dac52f31f312c7c27a2e879cfcd4ec9aba4671e0ab` | out |

別 field と別 digest のままで、相互代入を許さない。

## 7. future one-seed predicate（未実行）

mode token 後だけ、登録済み 48 点を順に次で評価する。

1. exact reduction to frozen row 36
2. source-word coordinate replay
3. charming unit `gcd(2m+1,36)=1`
4. `f` の derived quotient membership
5. `(3.10)` `f theta(f)=1`
6. `(3.11)` `tau^2(y^m f) tau(y^m f) (y^m f)=1`
7. `x^(2m+1), f^-1 y^(2m+1) f` が full joint quotient を生成すること

`theta:x->y,y->x`, `tau:x->y,y->(xy)^-1`。abstract word は written order、permutation は GAP right-action convention
`i^(left*right)=(i^left)^right`。

48 点しかないので、実装は positive でも全 48 trace を保持する（許可された lex-first stop より強い）。negative は当然全 48、unique raw id、reason histogram、trace digest を満たさなければ `CLAIM-COVER-RUNG-1` を閉じない。

ordinary mode では same-representative `Dpap` は `NOT_APPLICABLE_ORDINARY_MODE`。pent predicate を暗黙に流用しない。

## 8. fail-closed mode token

future execute は次の JSON fields を全て exact equality で要求し、さらに token file の SHA-256 を CLI で別渡しさせる。

```json
{
  "schema": "d972-rung-mode-freeze/v1",
  "mode": "ORDINARY_FAIR_SHELL_FIRST",
  "corrected_canary_gate": "CROSS_CHECKED_CLOSED",
  "four_freeze_gates": "CLOSED",
  "special_pent_selected": false,
  "ordinary_node_id": "16437e56512d99ab2c7ca8328293863fe6b7792504ebd592fa21da9d7952bc37",
  "ordinary_prereg_sha256": "17c1046765eaaec51022f541055d602431baa9f7aa6fb44964f33036c0c23f11"
}
```

token 無しの実測は

```text
STATE_STOP MODE_TOKEN_REQUIRED: --mode-token and --mode-token-sha256
```

で predicate entry より前に停止した。SPECIAL token、node mismatch、prereg mismatch、canary/four-gate 未閉鎖も同様に停止する。outcome paths は repo-relative `search/certs/*_v*.json` の新規 versioned path に限定した。

## 9. destructive controls/mutants

次の 15 本を prereg に固定した。

1. index-2 shell omission
2. nonnormal S3-core omission
3. selected node/source digest flip
4. duplicate/no-op sourceを strict と偽装
5. isolation/component/diamond forge
6. row 35/37 または one-based shift
7. `symdiff_432` を seed pool に代入
8. source word / permutation multiplication reversal
9. target-key mutation
10. hexagon 一方の omission
11. charming without onto
12. single representative を fibre と偽装
13. early-stop negative
14. count/digest/receipt mutation
15. SPECIAL pent cargo / old W2 / prime-local conclusion の ordinary lane 注入

producer は structural guards を持つが、mutant の独立注入・reject は helper-disjoint checker の仕事として残した。

## 10. producer/checker firewall

- この実装中に new checker source/helper は作成・閲覧・import していない。
- future checker に渡すのは **future outcome receipt とその execution manifest の path/bytes/SHA のみ**。
- outcome receipt 自身が全 structural prereg snapshot と全48 wordsを内包するため、checker は本 producer、prereg、helper、report を開く必要がない。
- checker は finite groups/maps/predicate/coverage/mutants を新規実装で再構成する。
- independent verdict 前は `cross_checked=false`; Lean 無しなので `verified=false`。

## 11. commands, runtimes, venue, superseded preflights

final deterministic prepare:

```powershell
python -B search\d972_rung_ordinary_idx3_producer_v1.py --prepare
python -B search\d972_rung_ordinary_idx3_producer_v1.py --prepare
```

combined wall `3.3 s`; 両回同一 pins。Python 3.13、local CPU。memory は instrument していない。

fail-closed smoke:

```powershell
python -B search\d972_rung_ordinary_idx3_producer_v1.py --execute
```

wall `0.6 s`; `STATE_STOP MODE_TOKEN_REQUIRED`; outcome file なし。

開発時の guard/failure も隠さない。

| local preflight | observed stop | repair |
|---|---|---|
| initial prepare | launch task が 10,015 B から current 11,010 B へ変化し pin mismatch | current §14 addendum を読み、11,010 B/SHA と 96,640 B/SHA を再 pin |
| exact-node guard | `core_B3_L.construction` の literal `the` 欠落 | exporter row と byte-exact equality に修正 |
| K1 verdict guard | verdict field path drift | `status=PASS`, `replay.cross_checked`, controls を exact schema で読むよう修正 |
| first idempotence replay | return metadata が manifest bytes を変えた | return shape を固定し、versioned outputs を再生成 |

superseded local materializations（**freeze 禁止、現物は削除済み**）:

```text
prereg 9c0ceb4d... / manifest e6a5f08d...
prereg 6f2d46ca... / manifest bb7b5768...
prereg 977ece8e... / manifest 11e181b0...
```

final は §1 の三 pin のみ。

Outcome fixed-prefix benchmark は mode gate を越えるので `NOT_RUN`。exact raw count `48` だけは outcome-independent に閉じた。従って venue はまだ `UNSELECTED`; task contract に従い mode token 後に fixed-prefix benchmark を取り、GHA default との比較を parent が裁定する。SAT encoder/LRAT は作っていない。

GHA selective-publish 候補は §1 の三ファイルのみ（入力は既存 repo pins）。compatible existing workflow argv、timeout/memory、future output artifact 名は mode/venue freeze 後に parent broker へ返す。workflow edit、dispatch、commit、push、es7ops は全て `NONE`。run ID / commit SHA も `NONE`。

## 12. 現在閉じるもの / 閉じないもの

### producer-side で今閉じたもの

- full degree-2/3 core inventory
- earliest fair strict `C3` sourceの exact LINS authentication
- pre-diamond joint quotient、strict ratio、index、`N_ord`
- isolation proof、singleton components、diamond equality
- row36 raw fibre 48 と全 exact source words
- predicate/mutant/firewall/mode-gate preregistration

### predecessor / independent work に依存するもの

- p=2 corrected canary independent replay
- p=3 corrected canary producer + independent replay
- four freeze gates と ORDINARY/SPECIAL exclusive choice
- immutable ORDINARY mode token
- one-seed outcome execution
- helper-disjoint ordinary checker verdict
- 段名、段への promotion、survival/fall token

exact first missing datum は

```text
P2_AND_P3_CORRECTED_CANARY_CROSSCHECK_CLOSURE
THEN_PARENT_ISSUED_IMMUTABLE_ORDINARY_MODE_TOKEN_BOUND_TO_PREREG_SHA_17c10467...
```

である。

selected mode:

```text
UNFROZEN_PENDING_CANARY_DERIVED_MODE_TOKEN
```

scoped terminal token:

```text
K2_STATE_STOP_PREDECESSOR_CANARY_OPEN
```

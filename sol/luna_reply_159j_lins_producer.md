# Luna 便 159j — LINS index-48 二行 GATE-3G producer

STATUS: `PRODUCER_COMPLETE / UNKNOWN_PENDING_INDEPENDENT_CHECKER`

本便は `ops/inbox_codex/sol_task_159j_frobenius_lins_next.txt` の発注 2 だけを producer 著者として処理した。
結論は、二つの mail 指定 ID のうち `43fef...` は既存の cross-checked `K_Q` と exact に同じ source であり、
新しい結果には数えない。一方 `a30e...` は中心像だけを変えた distinct source であり、その full GATE-3G
census の producer observation は

```text
B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO
```

である。全 972 target の fibre は一様に 2。ただし独立 checker 前なので正式 terminal は
`UNKNOWN_PENDING_INDEPENDENT_CHECKER`、`cross_checked=false`, `verified=false` である。

## 1. 実行前凍結と exact source

outcome を一つも測る前に、回収済み 51,546,606-byte LINS export から mail 指定の二行だけを固定した。

| frozen artifact | bytes | SHA256 |
|---|---:|---|
| `search/certs/lins_index48_two_named_sources_v1_20260823.json` | 6,723 | `2cb37a75f425850002a0b62a3920dd63681258df26aa90eb786ba442e67a8940` |
| `search/certs/lins_index48_two_gate3g_preregistration_v1_20260823.json` | 5,586 | `5fba98b3bd3e058ddd3939c786ec4bd629d250c771116e0a32d2e535efadfad4` |

named-source file は各行の canonical LINS generator-word 全リスト、`Core_B3(L)=L`、48 点上の exact
`sigma1,sigma2,x,y,c` permutations、quotient/image/joint orders、strictness、source digest を保存する。
export の二行と全 field を再比較し、exporter の canonical source digest も bytes から再計算した。

preregistration は source ごとに outcome sign を `UNSET_AT_STRUCTURAL_PREREGISTRATION` とした。
固定宇宙は、全 `Z/36 x (J_L x PSL(2,8))` raw members、全 34,992 component charming candidates、
PSL certificate の全 3,024 records、全 GT source、全 972 target、全 reduction、零 fibre を含む
complete fibre vector。early stop、settled-only、charming post-filter、word cap はすべて禁止した。

## 2. marked-equivalence 監査 — shorthand の訂正

両 index-48 quotient を 48 点 permutation から再生成し、braid relation と
`x=sigma1^2`, `y=sigma2^2`, `c=(sigma1 sigma2 sigma1)^2` を直接照合した。

| LINS ID | PB3/F2 image | marked relations | exact 判定 |
|---|---|---|---|
| `43fefcb39d96f5bbd7ea2885869562fdd8c75af8f86137b41d152dedfc8fa9af` | Q8 / Q8 | `x^2=y^2=(xy)^2=[x,y]`, `c=1` | Week-3 `N_Q` と同じ `(x,y,c)=(i,j,1)`。従って PB3 kernel が等しく、`M` と交わしても **`K_L48A=K_Q`**。既存 cross-checked source の exact alias で、新結果に数えない。 |
| `a30e1d8cdf310efc79af078b17fb56b8311da2b240e70c54c7fc262df2f316cb` | Q8 / Q8 | `x^2=y^2=(xy)^2=[x,y]`, `c=x^2=-1` | F2 kernel は同じだが中心像が異なる。`c in M` かつ `c in K_Q`, `c notin K_L48B` が explicit witness なので **distinct central twist**。 |

また §17 の「Q8 型再発見」shorthand を信用せず、index-8 control
`95cf80cfdf5c5089872f58b0a8eb8a629b86e4fc1c32214e6c96ba2282122ad7` も監査した。ここでは
`sigma1=sigma2`, `x=y`, commutator `=1`、F2/PB3 image はともに **C4 (order 4)**。Q8 image order 8 の
`K_Q` とは quotient としても marked map としても同型でない。従って重複スキップせず、今回の二 source
の代わりにも使っていない（audit-only）。

## 3. joint quotient と全 predicate

各 source の marked F2 quotient は同じ Q8 marking なので、G9 との exact joint imageは

```text
J_L=<((G9)x,q_L(x)),((G9)y,q_L(y))>
|J_L|=5,832
G9 projection=2,916, Q8 projection=8
|J_L'|=1,458, |J_L^ab|=4
ord(x)=ord(y)=36, K_ord=36
kernel(J_L -> G9)=2 (strict ratio 2)
```

となる。5,832 元を直接生成し、derived は `[x,y]` の normal closure として再構成した。solvable `J_L` と
simple perfect `PSL(2,8)` に共通非自明商がないので split roof は

```text
F2/(K_L48*)_F2 = J_L x PSL(2,8)
order = 5,832 * 504 = 2,939,328
raw = 36 * 2,939,328 = 105,815,808 per named row
full charming candidates = 24 * 1,458 * 504 = 17,635,968 per row
```

である。raw は exact factorization で全件会計し、component 側は 34,992 candidates を実際に全評価した。

| component stage | `43fef` alias replay | new `a30e` twist |
|---|---:|---:|
| (3.10) fail | 31,104 | 31,104 |
| (3.11) fail after (3.10) | 3,672 | 3,672 |
| generation fail | 0 | 0 |
| full `GT(J_L)` pass | 216 | 216 |
| total | 34,992 | 34,992 |

`43fef` 列は prior `K_Q` receipt との exact normalized roster equality を確認する CLAIM-COVER replay であり、
二つ目の独立な survival result ではない。新規の数学的観測は `a30e` 列だけである。

## 4. full GATE-3G / CLAIM-COVER

PSL 側は `settled54` を membership filter にせず、`certificates/S4.v2.json` の全 3,024 records を再会計した。
stage は `h10_fail=2640`, `h11_fail=330`, `pass=54`。54 pass と settled receipt は ordered calibration
だけに用いた。K9×PSL から 972-row target を fresh に作り、既受理 K36 target roster と完全一致させた。

各 source の全 216 joint GT と compatible PSL rows を materialize し、(3.60) を全行へ適用した。

| CLAIM-COVER-LINS48-2 item | `43fef` exact alias | new `a30e` twist |
|---|---:|---:|
| raw members accounted | 105,815,808 | 105,815,808 |
| component candidates | 34,992 | 34,992 |
| PSL candidate records | 3,024 | 3,024 |
| joint GT rows | 216 | 216 |
| GT source rows | 1,944 | 1,944 |
| evaluated reductions | 1,944 | 1,944 |
| target rows / targets accounted | 972 / 972 | 972 / 972 |
| fibre histogram | `{2:972}` | `{2:972}` |
| empty fibres | 0 | 0 |

中心 twist は PB3 subgroup を変えるが、F2 kernel と `N_ord=36` を変えない。このため full GT roster と
reduction fibre vector は prior `K_Q` と同じになる、ということも exact signature equality で閉じた。

主要 digest（両 source で同一の F2-level object）は次である。

| object | SHA256 |
|---|---|
| 34,992-row component trace | `034d32a1281d3205de1dc6f221a1bfaeaa5f8cc175e577928026da6c4ccb8381` |
| joint universe | `f5fc94f825bc383e8939fa24ca2a29f3fed71323bbff766743979e66508da6d3` |
| derived roster | `153d6605f053403def64f5ba53c8ba09ca6720bcfc0d19137ada2ae7198dc95d` |
| 216-row joint GT roster | `73f080f57892acf30958d3bcbefa411991777dbbc500caba3167e6e3845da208` |
| 1,944-row source roster | `0617b461d27de1b629234cd2f0d18e82290606ed9316d6c39c7a654589789e34` |
| 972-row target roster | `6dfac1f00a9d82150d018bf273f6dad47700b283ef0d51dbce2b6de9213d0962` |
| reduction pairs | `52b0b3deb5a6c7cbd1e2329c0712bc284503876d47bfa04b8db28721be865290` |
| fibre vector | `a22304381ee01af38414b864795ccb1ea7c4640feb4713d43476c801cf6d377a` |
| complete bridge | `e6625b257e851a3312d655e17f2171023aa6ee381046a269a51173096c49efc7` |

## 5. controls、paper、実行記録

source omission/duplicate、target/reduction key flip、direct-product 23,328 mutant、Q8 centre deletion、opposite
`c` twist、settled-only、early stop を拒否した。登録 anchor に対する sigma decoder swap、inverse、word-order、
paper-m shift、charming unit/commutator drop、onto/charming 混同は checker の必須 non-shared mutants とした。
`m -> m+36`, `f -> f*x^4` representative canary は不変。

数式は gentle PDF の page images pp.11–14, 20, 28 を 150 dpi で確認した。load-bearing items は Def.3.1、
Prop.3.4 の (3.10)(3.11)、Prop.3.6、Def.3.7、reduction (3.60)、Cor.5.4。text 抽出だけには依存していない。

実行履歴:

| run | elapsed | exit | result |
|---|---:|---:|---|
| initial full pass | 59,198 ms | 1 | prior Q8 roster を traversal order で比較したため `STATE_STOP L48A_Q8_GT_SIGNATURE`; 数学値でなく comparison-order bug |
| canonical-set repair | 59,967 ms | 0 | full census PASS; transient wording を alias/new-source 区別へ harden |
| final current run #1 | 58,223 ms | 0 | current receipt/manifest |
| final determinism run #2 | 60,475 ms | 0 | bytes/SHA256 unchanged |

local で約 1 分なので GHA は不要。GAP、GHA、workflow、git commit/push、es7ops、Lean は使っていない。

## 6. immutable artifact handoff

| artifact | bytes | SHA256 |
|---|---:|---|
| `search/b3_gentle_lins_index48_two_source_producer_v1.py` | 39,528 | `f43a8781e5ef87b14a262b44dcdeeed0e2aa5510269cd179bef87ca1e1f16aea` |
| named-source freeze | 6,723 | `2cb37a75f425850002a0b62a3920dd63681258df26aa90eb786ba442e67a8940` |
| GATE-3G preregistration | 5,586 | `5fba98b3bd3e058ddd3939c786ec4bd629d250c771116e0a32d2e535efadfad4` |
| immutable producer receipt | 11,839,025 | `80b9c5fc9cb78ddb0eb1db6dc64e4f9a9d82bf5ceeaead3d89638640b88946b0` |
| execution manifest | 6,449 | `eaba2a1d873a727246bcae0e6f2575924ab878912a76d058aa891c4468f00c09` |

checker author へ渡す immutable 入力は次の二つだけである。

```text
search/certs/lins_index48_two_gate3g_receipt_v1_20260823.json
search/certs/lins_index48_two_gate3g_execution_manifest_v1_20260823.json
```

producer は checker source/helper を一つも開かず import もしていない。checker は producer source/helper を
import せず、(i) `43fef=K_Q` exact alias、(ii) `a30e` central twist、(iii) `95cf` C4 non-equivalence、
(iv) new source の全 predicate/reduction/fibre vector を独立再生すること。

first missing datum:

```text
INDEPENDENT_CHECKER_OF_EXACT_K_Q_ALIAS_AND_FULL_NEW_CENTRAL_TWIST_FIBRE_VECTOR
```

CAMPAIGN_STATUS: `K_L48A_EXACT_K_Q_ALIAS / K_L48B_PRODUCER_SURVIVES_FIBRE_TWO / CHECKER_PENDING`

# Luna 返信 159i — `[16,6,1]` split affine independent checker

日付: 2026-08-23  
役割: producer source/helper 非共有の独立 checker  
最終 terminal: `SPLIT_AFFINE_1661_MARKING_NOT_FOUND`  
格: **cross-checked** (`verified=false`)

## 1. 結論

第二弾 `[16,6,1]`, `L2(8) 2^6` は、凍結した canonical
`PSL(2,8)` marking を持ち上げる **surjective marked (B_3) quotient を持たない**。
従ってこの family から named source (N_E) は作れず、component / joined census と reduction は
いずれも `NOT_RUN_FAIL_CLOSED` である。

これは survival の `DIES` ではない。窓の前件である marked source が存在しないための
**構造的 marking stop** である。よって fibre、image size、648、fake/genuine、B4、Ihara 像、
算術予言は一つも出していない。

## 2. author separation と来歴修理

checker は producer program、deterministic replay driver、producer helper、producer report を
open/import/execute していない。producer 側から読んだのは、親から exact bytes/SHA とともに
handoff された immutable receipt/manifest のみである。

来歴上の supersession は二段あった。

1. preregistration v1 は、PΓL checker verdict の旧 nondeterministic pin を含んでいたため、
   split 実行開始前に `SUPERSEDED_BEFORE_EXECUTION`。数学仕様を変えず、final deterministic
   PΓL verdict を pin した preregistration v2 に置換された。
2. producer receipt/manifest v1 は canonical payload に `wall_seconds` を含んでいたため、
   final adjudication 前に撤回された。上書きせず保存し、二回の byte-identical replay を要求する
   deterministic receipt/manifest v2 が authoritative handoff となった。

checker は preregistration v2 の authoritative input pins を全 replay した。PDF は正本
`papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` の printed pp. 9, 11, 12 を画像で照合し、
theta/tau (1.22),(1.23)、hexagon (2.1)–(2.4)、surjectivity map (2.5) を確認した。

## 3. 独立 finite model

PERFGRP presentation を転用せず、checker は

\[
E=\mathbf F_8^2\rtimes \mathrm{SL}_2(8),\qquad
\mathbf F_8=\mathbf F_2[a]/(a^3+a+1)
\]

を right-action affine group として再構成した。結果は次のとおり。

| gate | independent result |
|---|---:|
| `|SL2(8)|` | 504 |
| `|V|`, `V` elementary abelian | 64, yes |
| split complement `H` | 504 |
| `|V ∩ H|` | 1 |
| `|VH|=|E|` | 32,256 |
| nonzero-vector orbit | 63 for all 63 vectors |
| `[V,SL2(8)]` rank over `F2` | 6 |
| concrete `SL2(8)` commutator normal closure | 504 |
| `E'` | 32,256 |

従ってこれは family `[16,6,1]` の split natural affine model であり、歴史的非分裂
`[16,6,2]`, `L2(8) N 2^6` ではない。producer の literal PERFGRP reconstruction も
`E=32256`, `V=64`, `H=504`, `V∩H=1`, marked quotient image 504/kernel 64 を返し、
独立 model と全て一致した。

exact joint quotient の型も再計算した。

\[
(G_9\times PSL)\times_{PSL}E\cong G_9\times E,
\]

であり、`target × E` ではない。valid marking が存在した場合だけの設計値は
target order `1,469,664`、source order `94,058,496`、ratio `64`、raw
`1,693,052,928`、component `193,536`、joined `3,483,648` である。しかし marking gate が
落ちたため、これらは **一つも実測値・strictness claim に昇格していない**。

## 4. 全 lift census

凍結 PSL marking

```text
S = [[1,0],[1,1]]
T = [[4,3],[1,5]]
```

について、(V)-coset の全 lift を right-action permutation の辞書順で列挙した。

| quantity | producer | independent checker |
|---|---:|---:|
| raw `S` lifts | 64 | 64 |
| raw `T` lifts | 64 | 64 |
| raw ordered pairs | 4,096 | 4,096 |
| `S` order histogram | `{2:8,4:56}` | `{2:8,4:56}` |
| `T` order histogram | `{3:64}` | `{3:64}` |
| order-2/order-3 filtered pairs | 512 | 512 |
| `|<S,T>|` histogram | `{504:512}` | `{504:512}` |
| full-`E` eligible pairs | 0 | 0 |
| selected pair | null | null |

producer は `|<S,T>|=504` を見た時点で全 512 行を `GEN_ST_FAIL` とし、下流へ進まなかった。
checker は独立強化としてさらに全 512 対で

- `W,X,Y,Z,w2` の位数が全て 9、
- triangle/theta/tau identities が全て成立、
- `|<X,Y>|=504`、
- `<S,T> ∩ V` の位数が 1、
- 512 対が 512 個の distinct complements を与える、

まで悉皆した。すなわち failure は語規約や Nielsen relation ではなく、全 lift が split complement
に留まり kernel (V) を生成しないことそのものである。

checker-schema stream digests:

```text
raw 4096: b5b25f67bb70219ec12c12477662a06ccf2fe4ab1f90ebe644cc677d3d69e950
filtered 512: 1fa646489afa8d28fc887722b114f0b9dde0ba2b6d337d26685f17a38a30156a
```

producer と checker は permutation labeling と stream schema を共有していないので stream hash
そのものの一致は要求せず、全 scalar histograms・全 generated orders・terminal を突合した。

## 5. fail-closed outcome と CLAIM-COVER

- raw marking universe: `4096/4096`、filtered universe: `512/512`。
- producer `CLAIM-COVER-1-MARKING-GATE-STOP` と manifest の同一性を照合。
- component evaluated `0/193536`、joined evaluated `0/3483648`。
- `Core_B3(N_E)=N_E`: `NOT_RUN_NO_SURJECTIVE_MARKED_PAIR`。
- ratio 64 / source order / raw cost: promotion flags 全て `false`。
- target/K9 roster を producer の downstream filter として使用していない。
- settled-only、arithmetic subset、early stop inside the 4096 marking universe は全て不使用。

checker は別途 public frozen K9 108 rows、PSL 54 rows、target 972 rows の compatible-pair roster を
全照合したが、これは target universe の健全性確認だけであり、存在しない source の reduction や
survival result には使用していない。

## 6. destructive controls

次を全て reject した。

- `[16,6,2]` または historical `432/7776/972` の代用。
- complement/PSL projection の order 504 を full `E` generation と数える mutant。
- right-action multiplication の反転。
- raw lift 一個の省略。
- shared PSL fibre product を `target × E` に置換する型誤り。
- marking failure 後も ratio/cost/fibre/survival token を残す stale-output mutant。
- ruling 970 P1–P5 相対の予言を無条件または full-972 prediction に昇格する mutant。

従って算術文は `CONDITIONAL_AND_NOT_REACHED` のままである。648、fake/genuine、B4 は非宣言。

## 7. artifacts と再現

| artifact | bytes | SHA256 |
|---|---:|---|
| `search/certs/split_affine_1661_preregistration_v1_20260823.json` (superseded before execution) | 10,883 | `a9f3fc9e0c71de58d1c5f0434fa4f3a3c3908c4a77ddfddf79b5034e0897563f` |
| `search/certs/split_affine_1661_preregistration_v2_20260823.json` | 6,309 | `9919d480aaec0971ec26916f7dd392b9d88e2e1ccbfdf0f68468f3bf82c1650d` |
| `search/certs/split_affine_1661_receipt_v2_20260823.json` | 12,566 | `eb8c4c9dd839a1a96643360228626345c7fa91c998f87f1714bad2c00d2a6ab3` |
| `search/certs/split_affine_1661_execution_manifest_v2_20260823.json` | 2,975 | `d9eaf09fa32cfb674542d295041ac059de552eb10837671335f96610a4eae96b` |
| `crosscheck/check_split_affine_1661_v1.py` | 52,265 | `8b1f54f290520c6ebf14b3cf02e3d930a5721520ef96b1efacad99af1a022963` |
| `crosscheck/verdicts/split_affine_1661_independent_baseline_v1_20260823.json` | 9,148 | `68cae39cf5f4d2a79aa4366852befa7bf867d1b549ca0a0ea2da4697db6a95a0` |
| `crosscheck/verdicts/split_affine_1661_crosscheck_v1_20260823.json` | 9,826 | `9002bf7c5e5125db7cbfb4582074b8b33695efc7958e5601e42f11ed7843a272` |

再現 command:

```powershell
python -m py_compile crosscheck/check_split_affine_1661_v1.py
python crosscheck/check_split_affine_1661_v1.py `
  --receipt search/certs/split_affine_1661_receipt_v2_20260823.json `
  --manifest search/certs/split_affine_1661_execution_manifest_v2_20260823.json `
  --receipt-bytes 12566 `
  --receipt-sha256 eb8c4c9dd839a1a96643360228626345c7fa91c998f87f1714bad2c00d2a6ab3 `
  --manifest-bytes 2975 `
  --manifest-sha256 d9eaf09fa32cfb674542d295041ac059de552eb10837671335f96610a4eae96b `
  --output crosscheck/verdicts/split_affine_1661_crosscheck_v1_20260823.json
```

baseline self-test と final replay をそれぞれ二回実行し、各対で byte-identical SHA を得た。
final wall times は約 `4.96 s` / `4.84 s` (Python 3.13.14)。wall time は canonical verdict に入れない。

git / push / GHA / es7ops は全て不使用。Lean certificate は無く、`verified=false`。

```text
SPLIT_AFFINE_1661_MARKING_NOT_FOUND
status=PASS
cross_checked=true
verified=false
component/joined/reduction=NOT_RUN_FAIL_CLOSED
```

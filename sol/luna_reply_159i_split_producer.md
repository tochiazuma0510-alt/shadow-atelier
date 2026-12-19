# 159i 第二弾 `[16,6,1]` split affine — producer report

## 結論

PΓL(2,8) 第一弾の最終 deterministic cross-check PASS を確認してから、`perf5.grp` の split family
`[16,6,1]`、label `L2(8) 2^6` を事前登録どおり exact に再構成した。producer 終端は

```text
SPLIT_AFFINE_1661_MARKING_NOT_FOUND
```

である。これは component census の陰性ではない。marked-generation gate が先に閉じたため、下流の
component 193,536、joined 3,483,648 は **NOT_RUN** とした。従って design 値だった strictness ratio
64、`|F2/(K_E)_F2|=94,058,496`、raw `1,693,052,928` を実在する named source の値として昇格していない。

producer-only なので `cross_checked=false`、Lean 証明書がないため `verified=false` である。

## 1. 事前登録と provenance repair

最初に `search/certs/split_affine_1661_preregistration_v1_20260823.json` を固定したが、実行前に、その入力だった
PΓL checker verdict が wall-runtime を含む非決定版から最終 deterministic 版へ置換されたことを検知した。
v1 は上書きせず、次の状態で保存した。

```text
v1 disposition             SUPERSEDED_BEFORE_EXECUTION
v1 execution started       false
v1 receipt/manifest emitted false
```

その後、数学・宇宙・gate・terminal を一切変更せず、最終 PΓL verdict/checker/report の pin だけを直した
`search/certs/split_affine_1661_preregistration_v2_20260823.json` を authoritative preregistration として実行前に固定した。
v2 は、PΓL terminal `PGL28_INDEPENDENT_WINDOW_SURVIVES`、`cross_checked=true` を ordering gate として確認する。

凍結した主な値は次である。

| item | frozen value |
|---|---:|
| raw marked lift pairs | 4,096 |
| component design universe, marking pass 時のみ | 193,536 |
| joined design universe, marking pass 時のみ | 3,483,648 |
| target roster | 972 |
| expected split kernel | 64 |
| expected source F2 order, marking pass 時のみ | 94,058,496 |
| expected raw Cartesian, marking pass 時のみ | 1,693,052,928 |

`papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` は抽出 text だけに頼らず、printed pp. 9, 11, 12 の
ページ画像で `(1.22),(1.23)` の theta/tau、Definition 2.1 / Proposition 2.2 の `(2.1)`–`(2.4)`、
Definition 2.3 と `(2.5)` の surjectivity 条件を確認した。PDF は 710,490 bytes、SHA-256
`dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3`。

## 2. literal split family と quotient

GAP 4.16.0 の `perf5.grp` 31,099 bytes、SHA-256
`bf415262a82b5e9a84faa71bb0f58974e8e8f172f2ffbf5c105b53cd2f7a9d15` から、comment `32256.1`、
family key `[16,6,1]`、label `L2(8) 2^6` の presentation を literal に転記した。stored subgroup
`<a,b>` の右 coset action を構成すると degree 64 で、次を exact に得た。

| quantity | value |
|---|---:|
| `E` | 32,256 |
| `V=<u,v,w,x,y,z>` | 64 |
| `H=<a,b>` | 504 |
| `V ∩ H` | 1 |
| `VH` | 32,256 |

`V` は全非単位元が order 2 の可換正規部分群で、`H` は complement である。従ってこれは historical
`[16,6,2] = L2(8) N 2^6` 非分裂群ではなく、要求された split extension

```text
1 -> C2^6 -> E -> PSL(2,8) -> 1
```

そのものである。split decomposition `e=v*h` と canonical PSL marking を用いて全 32,256 domain rows の
quotient homomorphismを作り、像 504、kernel `V` 64、canonical `S,T` reduction 一致を確認した。
これは abstract quotient の証明であって、下記の surjective marked `F2 -> E` を供給するものではない。

## 3. 全 lift orbit と zero-admissible gate

canonical PSL marking の base lift words を

```text
S0 = accbxbccb
T0 = cacaccwb
```

に固定し、`v*S0`, `v*T0` (`v in V`) の各 64 lifts と全 4,096 ordered pairs を辞書式順に全走した。

| exact count | value |
|---|---:|
| `S` lift order histogram | `{2:8, 4:56}` |
| `T` lift order histogram | `{3:64}` |
| order-2/order-3 pairs | 512 |
| order filter fail | 3,584 |
| full-generation fail | 512 |
| eligible pairs generating `E` | 0 |

512 pairs は全て `W=S*T^-1`、`X=W^2`、`Y=S^-1XS=T^-1XT`、`Z=T^-2XT^2`、theta/tau triangle gate
まで通る。しかし全て

```text
|<S,T>| = 504
```

であり、`E` の 32,256 には届かない。generated-order histogram は `{504:512}`。従って各 pair は split
complement 型に留まり、`<S,T>=E` は 0 件である。`<X,Y>` は `<S,T>` の部分群なので、その先の full-E
generation を成功させることもない。

full lift stream の digest は

```text
lift roster  8c56e83deafc2f9262b9059dff12c2ae6cacd003edc77721843f7aac3ca6688d
pair stream  053b4f019263cdcc0c98b12aed183187b197e17da4c3c3c8c5eb43de80324243
```

である。projection generation 504 を full `E` generation 32,256 と取り違えないことが load-bearing である。

## 4. fail-closed boundary

preregistration の順序どおり、marked-generation failure の直後に停止した。

- `N_E=ker(F2->E)` を planned named source として命名しない。
- theta/tau による full-`E` B3 stability と `Core_B3(N_E)=N_E` は `NOT_RUN_NO_SURJECTIVE_MARKED_PAIR`。
- component 193,536 と joined 3,483,648 はそれぞれ 0 evaluated、`NOT_RUN_FAIL_CLOSED`。
- target 972 roster を source filter として読まず、K9/S4 reduction loop も開始していない。
- ratio 64、source order 94,058,496、raw 1,693,052,928 は設計値のまま。結果値ではない。
- `SURVIVES` / `DIES` token は出さず、より早い `MARKING_NOT_FOUND` を出した。

従って historical nonsplit `[16,6,2]` の component pass 432、source 7,776、image 972 を代用していない。
裁定 970 P1–P5、isolation、typed naturality に相対的な arithmetic survival 文もこの gate では前件に到達せず、
unconditional arithmetic/full-972/Ihara/B4/genuine の主張は全て false のままである。

## 5. controls と deterministic replay

次の destructive controls を実行・記帳した。

- `[16,6,2]` substitution は literal family key、label、split complement gate で拒否。
- `V` lift 1 本欠落は 63 != 64 と 4,096-row cover で拒否。
- quotient/projection generation 504 を full generation とする mutant は 504 != 32,256 で拒否。
- historical 432/7,776/972、settled-only、arithmetic subset は outcome/filter に使っていない。
- marking failure 後も旧 ratio/cost を保持する mutant と ruling-970 unconditional promotion を拒否。

最初の v1 receipt は wall time を含むため保存したまま deterministic handoff から supersede した。v1 producer を
変更せず、v2 driver が同一の全 4,096-pair gate を versioned v2 output へ再走し、canonical payload から wall clock を
除外した。二回の完全 replay で receipt と manifest はそれぞれ byte-for-byte 同一だった。

```text
receipt replay 1 = replay 2 = eb8c4c9dd839a1a96643360228626345c7fa91c998f87f1714bad2c00d2a6ab3
manifest replay 1 = replay 2 = d9eaf09fa32cfb674542d295041ac059de552eb10837671335f96610a4eae96b
```

authoritative reproduction command:

```powershell
python -B search/split_affine_1661_producer_v2.py
```

## 6. artifacts と checker handoff

| artifact | bytes | SHA-256 | disposition |
|---|---:|---|---|
| `search/certs/split_affine_1661_preregistration_v1_20260823.json` | 10,883 | `a9f3fc9e0c71de58d1c5f0434fa4f3a3c3908c4a77ddfddf79b5034e0897563f` | superseded before execution |
| `search/certs/split_affine_1661_preregistration_v2_20260823.json` | 6,309 | `9919d480aaec0971ec26916f7dd392b9d88e2e1ccbfdf0f68468f3bf82c1650d` | authoritative preregistration |
| `search/split_affine_1661_producer_v1.py` | 59,959 | `50cde2671208719033e357240cc67cd9f9705fb50eeecd5b30fb48e71c6dfbd5` | base producer |
| `search/split_affine_1661_producer_v2.py` | 2,627 | `c4b747dca2010bd2e8a10ca0e02f52009d21f5148090338872eef5b3c1ce1a1b` | deterministic replay driver |
| `search/certs/split_affine_1661_receipt_v1_20260823.json` | 12,078 | `4058fda120958117929141ac48bd03030610a5b420b52dba9c7dec2260809f32` | preserved, superseded for deterministic handoff |
| `search/certs/split_affine_1661_execution_manifest_v1_20260823.json` | 2,569 | `6f0dd24f69cc9174b860c9c076308affacf8bd80a0b498ac2bce48eca319a363` | preserved, superseded for deterministic handoff |
| `search/certs/split_affine_1661_receipt_v2_20260823.json` | 12,566 | `eb8c4c9dd839a1a96643360228626345c7fa91c998f87f1714bad2c00d2a6ab3` | authoritative producer receipt |
| `search/certs/split_affine_1661_execution_manifest_v2_20260823.json` | 2,975 | `d9eaf09fa32cfb674542d295041ac059de552eb10837671335f96610a4eae96b` | authoritative execution manifest |

checker に渡す first missing datum は

```text
INDEPENDENT_CHECKER_REPLAY_OF_SPLIT_GROUP_QUOTIENT_AND_ALL_4096_MARKING_LIFT_PAIRS
```

である。checker は producer source/helper/report を開かず、immutable v2 receipt/manifest だけを handoff とし、literal
`[16,6,1]`、split quotient、64+64 lifts、4,096 stages、512 generated orders、zero full-E pairs、downstream
nonexecution を独立再構成する必要がある。

git commit/push、GHA、workflow edit/dispatch、es7ops、Lean は実行していない。`sol/sol_reply_159_iv.md` は編集していない。

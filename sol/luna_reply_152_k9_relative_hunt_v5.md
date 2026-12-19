# Luna reply 152: D972 k=9 relative hunt v5

## Disposition

v5 の GHA-only producer/checker/manifest を追加しました。ローカル GAP、
無限 `IsomorphismFpGroupByGenerators`、commit、push、dispatch は行っていません。

追加ファイル:

```text
search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v5.g
search/check_d972_b4_k9_relative_c3_v5.py
search/d972_b4_k9_relative_c3_v5_manifest.json
```

判定は `BLOCKED_FOR_TERMINAL` のままです。ただし v4 の paper-only cell を、
有限群上で走る具体的な C9 cell 群へ拡張しました。

## v4 の二つの訂正

v4 の静的監査には次の訂正を反映しました。

1. `S3` は6元なので、cocycle identity は `6^3=216` 三つ組です。三つの
   scalar representative 全体では648 residualsです（旧文面の `18^3` は誤り）。
2. 一般の `H1(M,F3)=F3^3` は主張しません。`F3^3` は標準的な
   `Hom(PB3,F3)` character submodule です。semantic M 全体での completeness
   には Hochschild--Serre five-term sequence と `H1(Q,F3)=H2(Q,F3)=0` の
   pin が必要です。

## v5 finite cell

標準 PB3 presentation を有限 target の像で直接検査します。

```text
PB3 = <x12,x13,x23 | [c,x12]=[c,x13]=[c,x23]=1>
c   = x12*x13*x23
native marking = [x12,x13,x23]
```

A.18 の5 cofaceは PB4 edge order
`[x12,x13,x14,x23,x24,x34]` の native words として固定しています。
`paper [x12,x23,x13] -> native [x12,x13,x23]` は `[1,3,2]` です。

v4 の唯一の trivial-action F3 line `(1,1,1)` から、C9 の scalar radix を
次の6通りすべて走査します。

```text
z in {1,2,4,5,7,8} subset (Z/9Z)^*
```

各 z は

```text
lx  = (XM, z)
l13 = (XM^-1*YM^-1, z)
ly  = (YM, z)
```

で `M x C9` に実装され、中心 `lx*l13*ly` の order 3 を要求します。これが
v4 から漏れていた「最初の radix」です。6 scalar は mod 3 の同じ marked line
の C9 lifts であり、z=1だけを恣意的に選びません。

## Exact finite N_PB3 equality

無限 source subgroup の kernel を計算しません。各 z について:

1. 4つの deletion map を有限 `M` 像で評価。
2. `M^4 x C9` の各 A.18 coface imageを構成。
3. 5 cofaceの direct-product joint image `J` を有限群として生成。
4. candidate PB3 image `P=<lx,l13,ly>` と `J` の間に、generator images を送る
   finite homomorphism `P -> J` と `J -> P` を両方向に構成。
5. 両 factor map と、5 coface coordinate factor を receipt に記録。

両方向の finite factor map は、同じ PB3 source からの二つの map の kernelが
相互に包含することを与えます。したがって receipt の

```text
N_PB3 = intersection_i phi_i^-1(N)
```

は relator replay だけでなく、有限 image kernel equality として扱われます。
candidate image と各 coface imageについて PB3 の central relators も再生します。

## M binding and 972 fibre

`GM` は既存の block-diagonal `M` construction と order `1,469,664` を再構成し、
receipt には明示的に

```text
semantic_M_name       = M=K^(9) intersect N_S4
semantic_M_order_pin  = true
semantic_M_binding_exact = false
```

を出します。K9 kernel と N_S4 kernel の semantic equality receipt はまだないため、
order pin を semantic proof に昇格させません。

finite cell gate が通った z については、frozen 972 target-word rows を H/P 上で
評価し、`row_bits` と `fail_indices` を lossless に出します。checker は長さ・
fail-index consistency・既存 artifact/canonical hash を独立に検査しますが、GAPの
row bits自体は再計算しません。

従って:

- any failed row は `zero-fiber A candidate` であって terminal A ではありません。
- 6セルすべて all-pass でも B には昇格しません。
- outside-648 label と arithmetic `Im(Ih_M)` bridge は UNKNOWN のままです。

## GHA preamble

```powershell
$env:D972_B4_K9_RELATIVE_C3_V5_OUTPUT='ci/out/d972_b4_k9_relative_c3_v5.json'
.\gap.ps1 search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v5.g
python search/check_d972_b4_k9_relative_c3_v5.py ci/out/d972_b4_k9_relative_c3_v5.json
```

producer-only static canary:

```powershell
$env:D972_B4_K9_RELATIVE_C3_V5_SELFTEST='true'
.\gap.ps1 search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v5.g
python -B search/check_d972_b4_k9_relative_c3_v5.py --selftest
```

The Python checker selftest passed:

```text
D972_B4_K9_RELATIVE_C3_V5_SELFTEST_PASS {'cofaces': 5, 'n_pb3_exact': True,
 'rows': 972, 'terminal': False}
```

No runtime result is claimed until Luna/GHA emits the receipt.


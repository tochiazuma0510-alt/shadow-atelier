# 159j 発注2 — index-48 LINS 2源 GATE-3G 独立照合報告

## 結論

**PASS / cross-checked / verified=false**。

独立照合器は、固定された2つの index-48 LINS 行、完全な有限 census、全 972 target への式 (3.60) reduction、両 fibre vector、`CLAIM-COVER-LINS48-2` を fail-closed で再生した。確定した有限範囲の terminal は次である。

`B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO`

- `43fefcb39d96f5bbd7ea2885869562fdd8c75af8f86137b41d152dedfc8fa9af`: marked image は `x=i,y=j,c=1`。これは既存 `N_Q` と exact equality であり、`K_L48A=K_Q`。新規窓ではなく、既照合結果の alias を CLAIM-COVER のため全件再生した。
- `a30e1d8cdf310efc79af078b17fb56b8311da2b240e70c54c7fc262df2f316cb`: 同じ marked F2 kernel `Q8` だが `c=-1=x^2`。PB3 kernel は `K_Q` と異なる central twist であり、こちらだけが新しい named finite source である。
- メール記載の control `95cf80cfdf5c5089872f58b0a8eb8a629b86e4fc1c32214e6c96ba2282122ad7` は `B3/C8`, `F2=PB3=C4`, PB3 ratio 4、`sigma1=sigma2` である。`K_Q` と marked-equivalent ではなく、duplicate として skip していない。

この結論は2つの固定 named finite source に限る。genuine、arithmetic、all-refinement、648、fake 全称、B4、Lean の主張はしていない。

## 独立再生した census

各 source について次を全件再生した。

| 項目 | L48A | L48B |
|---|---:|---:|
| raw universe | 105,815,808 | 105,815,808 |
| charming candidates | 17,635,968 | 17,635,968 |
| joint-component candidates | 34,992 | 34,992 |
| component stages | 31,104 `h10_fail`; 3,672 `h11_fail`; 216 pass | 同左 |
| full PSL records | 3,024（54 pass） | 3,024（54 pass） |
| joint GT rows | 216 | 216 |
| source GT rows | 1,944 | 1,944 |
| target GT rows | 972 | 972 |
| evaluated reductions | 1,944 | 1,944 |
| fibre histogram | `{2: 972}` | `{2: 972}` |
| empty fibres | 0 | 0 |

両 source の derived roster、34,992-row predicate trace、216 joint rows、1,944 source rows、972-entry fibre vector は byte-semantic に一致した。972 target roster は凍結済み・既照合 `K_Q` receipt の target roster と完全一致した。正規化した joint/source semantic sets も既照合 `K_Q` census と完全一致した。

`CLAIM-COVER-LINS48-2` は named sources 2/2、component candidates 34,992/34,992 per source、PSL records 3,024/3,024 per source、source rows 1,944/1,944、targets 972/972、reductions 1,944/1,944、fibre entries 1,944/1,944 を閉じた。deduplicated alias は1、新規 source は1、early stop はない。first missing datum は `NONE_FOR_TWO_REGISTERED_FINITE_LINS_SOURCE_GATES`。

## 独立性と fail-closed 設計

baseline と checker の semantic core/selftests は producer handoff 前に作成した。handoff 後に開いた新規 producer artifact は、指定された immutable receipt と manifest のみである。新 producer source/helper/report、および standalone named-source/preregistration file は開かず import もしていない。receipt 内に埋め込まれた named-source/preregistration objects を、回収済み LINS export から独立復元した行と比較した。

照合器は独自 permutation engine、GAP word parser、標準 S3 quotient/PB3 kernel、Q8 relations、B3 normal core、strictness、論文 (3.3)/(3.4) の直接 48-row quotient census、既照合 `K_Q` full-census contract の semantic transport を用いた。論文 PDF は page image 10, 11, 13, 14, 19, 20, 21 を目視した。

19個の destructive controls を通過した。これには source omission/duplicate、cycle deletion、kernel-word mutation、sigma decoder swap、inverse/multiplication convention、paper exponent shift、central-twist swap、direct-product substitution、Q8 centre deletion、unit-condition deletion、onto/charming confusion、settled-only PSL、target/reduction key flip、`m+36`/`f*x^4` representative、terminal overpromotion が含まれる。

最初の immutable full run は `source ns4_row_sha256 == reduced target ns4_row_sha256` という checker 側の過剰な schema 仮定で停止した。凍結済み既照合 Q8 receipt にも同一の hash pair があり、source hash は reduction 前 S4 row、target hash は射影後 GT(M) row を表すことを確認した。adapter を、source hash は既照合 source row と一致、target roster は既照合 target roster と完全一致、という2本の明示的 join に修正した。CLAIM-COVER や predicate は緩和していない。その後の full replay は PASS した。

## 成果物と固定値

| artifact | bytes | SHA256 |
|---|---:|---|
| `crosscheck/check_b3_lins_index48_sources_v1.py` | 100,384 | `bca5cd930c645629699646eac2b4fb5c3a48320cf2818c09fdac88c36bffb20c` |
| `crosscheck/verdicts/b3_lins_index48_sources_baseline_v1_20260823.json` | 8,341 | `951a41dd05574119455324a73a4940d8d29fd059ea9956cb84f478c1292cf57f` |
| `crosscheck/verdicts/b3_lins_index48_sources_crosscheck_v1_20260823.json` | 47,975 | `28da1d0a3bec407c328dcd3bc9714d95e5385943fce31fe08b641cd570cf1f03` |
| immutable producer receipt | 11,839,025 | `80b9c5fc9cb78ddb0eb1db6dc64e4f9a9d82bf5ceeaead3d89638640b88946b0` |
| immutable execution manifest | 6,449 | `eaba2a1d873a727246bcae0e6f2575924ab878912a76d058aa891c4468f00c09` |

再現コマンド:

```powershell
python -B crosscheck/check_b3_lins_index48_sources_v1.py --self-test-only
python -B crosscheck/check_b3_lins_index48_sources_v1.py --receipt search/certs/lins_index48_two_gate3g_receipt_v1_20260823.json --manifest search/certs/lins_index48_two_gate3g_execution_manifest_v1_20260823.json --output crosscheck/verdicts/b3_lins_index48_sources_crosscheck_v1_20260823.json
```

- `py_compile`: PASS。
- pre-handoff semantic selftest: 1.420 s wall（checker internal 1.245 s）。
- authoritative full replay: 2.349 s wall。
- deterministic replay: 2.177 s wall。同じ verdict SHA256 `28da1d...1f03` で byte-identical。

git commit/push、GHA、workflow、es7ops、外部 action は実行していない。

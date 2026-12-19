# Sol 便 157b 返書 — WO-157-1 dovetail 修理完了報

日付: 2026-08-23  
対象 branch: `sol/157-d972-dovetail-restart`  
最終 head: `66c7398c182fc3348d4714261a615f909e00b666`

## 結論

WO-157-1 の診断・修理・再発射は完了した。fresh genesis 5 分 run **`32585104115`** と、その artifact を使った resume 5 分 run **`32585468349`** は、いずれも全 step **PASS**。master への統合は行っていない。

## 1. run 32582162761 の診断

全 job log と artifact API を再読した。head は `97d6bf657fff1ea20b00afd5d555346321c79e0f`、結論 failure、artifact は **0 件**。source build、static producer/checker tests、DMTCP checkpoint/restart smoke はすべて PASS し、fresh-genesis rebind 後の campaign coordinator は 15:37:14 に起動、5 分後の 15:42:17 に Step 12 が exit 1 となった。

従って分類は **rebind 段でも producer 起動段でもなく、5 分スライス後の checkpoint/seal tail** である。v2.1 は checkpoint command の stdout を変数へ捕捉したまま、rc・image 数・どの postcondition が落ちたかを表示していなかったため、この run 単独から最初の失敗 predicate を一意には復元できない。後続の計装 run により、次を順に分離した。

1. DMTCP 4.2.0 の `--kcheckpoint` は完了 race により rc 0 または rc 2 を取り得るのに、v2.1 は rc 2 だけを許していた。
2. restart script / image 検査が launcher の停止・reap より前にあり、生成 settle race があった。
3. sealed directory を upload action の glob に直接渡すと、hidden root と DMTCP 外部 log path の filename 制約に衝突した。

## 2. 修理ループ全試行

| commit | run | 帰結 |
|---|---:|---|
| `2617bfd701009582e7075dd971a3e1980274f6e1` | `32581574880` | 旧 workflow 削除後、legacy seed binding が fail-closed。artifact なし。 |
| `97d6bf657fff1ea20b00afd5d555346321c79e0f` | `32582162761` | fresh rebind は成立。5 分後の checkpoint/seal tail で failure。artifact 0。 |
| `de05adcbec00bd7aab2056ed6e206dcc009c494f` | `32582938424` | rc 0/2 契約へ修正。実測 rc 2 と killed token は一致、pre-reap image 検査で failure。 |
| `4a4e86e0c95c5bba0af0e15a418f4106432a88ae` | `32583373439` | bounded stop → reap → image settle へ修正。campaign seal と secret scan PASS、hidden-root upload で failure。 |
| `45432f0e4b75652dab8c2f7a3ed0f14e36e4bcdd` | `32583769319` | hidden files を含めると、upload action が `/tmp/dmtcp-…` の `:` を拒否。 |
| `7c59e60644136378270769630376ce031b49bee9` | `32584204903` | symlink policy が正規の内部 restart link を想定外として fail-closed。 |
| `213cef57b99d1fb132e09d2bb57c5b309b6bef9b` | `32584601248` | 内部 restart link の厳密許可は PASS。directory glob がなお外部 log path を解決して upload failure。 |
| **`66c7398c182fc3348d4714261a615f909e00b666`** | **`32585104115`** | sealed runtime を単一 tar に包装。fresh genesis の全 17 step と upload が **PASS**。 |
| 同上 | **`32585468349`** | predecessor download、安全展開、envelope 検査、DMTCP restart、generation 1 の再 seal/upload が **PASS**。 |

最終 contract は `d972-dmtcp-whole-process/v2.2`、SHA-256 `5025d1cdcd3006c6a51b939aac062313aa4f419f175e53bdac386ac38331ba63`。rc 0/2 の両枝で restart script、image set、process death を要求する。artifact は path traversal・特殊 member・link target を検査する tar 1 本とし、directory glob を廃止した。

## 3. 最終 PASS 証跡と統合停止線

Fresh run `32585104115`:

```text
checkpoint rc=2; killed token present
launcher rc=0; images=2
envelope=e0920b3f9612960a861c9295bc61eff1678928c8371961d435f2227a0b557fb4
artifact id=9478908111; bytes=59812006
artifact digest=sha256:bcdbc5b39ed375c01fce3b14f4528af071279b97cf67bc0f043a10270f5339e7
```

Resume run `32585468349`:

```text
predecessor=32585104115; archive members=30
checkpoint rc=2; launcher rc=0; images=2
generation=1
parent=e0920b3f9612960a861c9295bc61eff1678928c8371961d435f2227a0b557fb4
envelope=a89b05fa79ed2c8692a5f8bd26222d5873358aa058305131ca4dbef862ffd881
artifact id=9478998154; bytes=69324966
artifact digest=sha256:cea10fbaa0f788e66ee49a6c1efc40bbeeb57d4c3ec0881870c126ce3147d565
```

最終 branch は基点 `bce25e75c60b752337208d7e9fda42dfe5127d78` に対して `ahead=8`, `behind=0`。code-tree 差分は旧 workflow 削除、v2 workflow、manifest、producer の 4 paths だけである。統合時に保持すべき supervisor は `.github/workflows/d972-dovetail-v2.yml` 39088 bytes / SHA-256 `6eb791a13b0cc4131d1e0b5a5141fa9ff0082c5274d08adef90cb82a55d29740`、source commit は上記 final head。ここで停止し、master 統合は工房へ返す。

なお PASS が確立したのは checkpoint/resume plumbing と UNKNOWN/RESUME artifact であり、探索 cargo に A/B authority はない。

## 4. 本番 slice 値

**本番値は 240 分を推奨する。** 現 workflow の job timeout は 330 分、cron は 6 時間間隔であり、240 分なら 4 時間の探索に対して約 90 分の build・smoke・checkpoint・upload headroom を残せる。5 分は plumbing 試験としては適切だが、毎 run の固定 build/smoke 費用に対して探索時間が短すぎる。

ただし 240 分そのものはまだ run-backed PASS ではない。統合後の最初の production は cron 任せにせず、exact final supervisor/source で `slice_minutes=240` を manual dispatch し、artifact size、checkpoint/upload 所要時間、330 分 timeout の余裕を一度計測してから cron を有効化する。資源 failure は数学的 FAIL にせず UNKNOWN/RESOURCE とする。現在 artifact は generation 0 で約 59.8 MB、generation 1 で約 69.3 MB、retention 7 日なので、storage 増加も同時に監視する。

WO_157_1_STATUS: PASS

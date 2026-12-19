# Task1184 / Task1187 — P9 静的最終納品

P 著者 Pauli。Task1184、裁定2275/2277、裁定2280の訂正と共通追補1187を全文読了した。P9 の独立静的実装・全 raw 差分・公開契約を完了し、root の draft05 独立採用後、指示された guard 1 token だけを最終化した。対象 P/C/driver の実行・import・AST・compile・selftest はすべて **0**。新 agent、C private 参照、Git/GHA/network/credentials、既存 source・親・実 process の変更も **0**。

R = `C:/Users/81905/AppData/Local/Temp/shadow-atelier-audit163`。以下の最終材料は `R/task1184/final-v1/` に CreateNew で保存した。旧版は保持している。

| 材料 | bytes | SHA256 |
|---|---:|---|
| `d972_r07_fixed_lambda_cycle_batch_v9.py` | 760194 | `41ec64292fb2dbed6460202535e6c8c0a89d1d02b068354df2a446d3e2e0d9d9` |
| `P9-final-material-manifest-v1.json` | 39515 | `c741f56a8f3cc269b4383821c164920c3eab8b412d77ee11d3cffc3ed0602a16` |
| `public-P9-author-closure-v2.json` | 3708 | `1a0bfb20d8781c299e245c6286aa36029569493127b790f54ba8d261d815fd5b` |
| `public-P9-final-source-and-ranges-v1.json` | 211170 | `34440b988aa5e408a213c77cfc176b6d2062802e001b82b86b859d6c07c46bb3` |
| `public-P9-final-guard-binding-v1.json` | 1431 | `2c1d4f779a3f04218eaaf871c19d70bea5cd9702bb04d1e98cafca2c33c83adf` |
| `public-P9-final-public-contract-binding-overlay-v1.json` | 28790 | `3d46788ee0fdeb5e5edf92b9860c43dc7343551d81c1d2cd0a05de027b7d260a` |

配置名は `search/d972_r07_fixed_lambda_cycle_batch_v9.py`、論理 schema は `d972.r07.fixed-lambda-cycle-batch.v9`。最終版は root 採用済み draft05（760195 B / `de9d6491614c6b2e3618523ad8e6d42765253b433759948b09c4eacc1c91950b`）の offset **52623**、ASCII `False` 5 B → `True` 4 B のみ。全11229 LF を保持し、逆変換で draft05 の全 EOF・SHA が戻る。guard True は静的実装完了の束縛であり、数学成功や自己テスト成功を表さない。

root 独立採用票は `R/root-P9-draft05-source-adoption-v1.json`、17085 B / `8a91e640c8329c51af120d49436cb91b178cd361d32f21e73271544a54592c1a`、root 観測 `7f9bd8/native0`。この native0 は root の metadata 照合 helper の結果であり、P 本体の実行結果ではない。

## 実親・導出・履歴の分離

受領済み V8 は run **34701203323/1**、head **f799fad95e2560cefda9a8ae8d7b73d575d348b0**、artifact **10301413308**。root 正式後処理 `4ab05c/native0` と数学採用 `b6dc62/native0` は既完了であり、再受領は行っていない。今回の新 V9 run/commit は未発行。

実 formal5 は `R/root-v8-formal-inventory5-v1.json`、229 B / `a02687ab409bd35bbc2b0857e75d2227ae5c9d446c994aa41339b27fbcc6ef55`。files12214／file_bytes1496909365／directories3654、全 files/directory canonical SHA を実登録 model と照合した。追加 native-v8 の29 file entry、18 named descriptor、14 facts、previous target と旧 loader の実配置名も root が独立に実親へ結合した。

旧20親の順序・native schema を保ち、`batch-parent-v8`／`--batch-parent-v8-root` を追加して21親とした。current の rank2218／generation8923／祖先865、旧祖先737、previous/total640/768、phase4608／checkpoint4632／invocation6は、source 固定 SHA の実登録表から導出する。公開表は `R/task1184/public-P9-registry-current-count-inputs-v1.json`、11587 B / `15619cfaec72a2d99196ce441f6072f065449b76e3df02295cfa0b8838df92ad`。

native-v7 が以前 current として使用していた数値は、同表の先頭5層から導く `native_v7_count` へ明示分離した。元の2090/8795/737・512/640を保つ対象は `batch_v7_ancestry_count`、`batch_v7_ancestry_records`、`promote_batch_v7_anchor` の全呼出であり、旧 schema に P9 current keyset を渡さない。保存済み native-v8 の20親／acceptance11／start54／intake65／layout13、native-v7 の19親／10／49／57／12、および旧18/17/16/15層は不変。旧 v3/v4 HEAD に存在しない previous/total field は補填しない。

新 current は acceptance12／start59／intake73／layout14。HEAD24、P result48、C public result50、final27、separator12、selection-start19、selection27等の全15 keysetを保持し、追加9 fieldの型・由来を明示した。親 header は実18 descriptor＋14 facts＋4補助 fieldの exact36である。

lambda2218 `63b796b6a1d03fce798ccd5b81f2ee4720012b15def7227b5075e40245968b67` の新 oracle は未計算のまま。36107／304／603は保存済み lambda2090／batch-parent-v7 の履歴値に限定した。current previous は実 v8 start.target `2df80b5344ee05aca2109d258b4a978f01d1719223a6191b6dcb47a003170aaa` であり、start.previous ではない。未来の独立128件や単調性を予測していない。

## 保存・全 consumer 閉鎖

採用済み P8（655812 B / `97f2523d29070bafb7e4295bfca7a975dad1be94daa17eb341f7a80e0bfd4e13`）に対し、数学37 body、旧4 loader、native-v3/v4 の25 reader は実 raw の一意な一致を確認した。全270区間は205 raw同一／28変更／37追加。新 native-v8 19 body は実採用 native-v7 原文、4語の厳密な単一 simultaneous rename、残り全 raw 正逆差分で覆い、他18追加 body も全全文を覆う。

最終 source の全 EOF 正逆は81変更／82保持区間。82変更／83保持は guardclosed draft05 の値であり、最終版へ流用していない。全 raw 票 `private-P9-final-whole-forward-reverse-v1.json` は180894 B / `a89d0d5819473e06e6469607147d4c3d4f6895335f8bdf8d37bfe02ab07c9594`。最終 added-body 対応票は181491 B / `7dcd8843582033a0eb60b3a38e1aceb917947c130ecc8a8d8a75654e3dd6ae67`。これら私有票は root/P 著者限定であり、C/driverへ渡していない。

全 literal15235＋dynamic1968＝17203候補を、270区間の root/file/schema/type/branch/alias/merge 契約へ対応付けた。元 raw 対応16510点、新規 scope overlay693点。regex の字面一致のみを意味上の採用とはしていない。全32 embedded constant／1060型 field、うち旧27 constantの全文 raw 保持、全144 count/context consumer の最終 raw位置を照合した。

| 最終公開票 | bytes | SHA256 |
|---|---:|---|
| `public-P9-all270-semantic-scope-contracts-v1.json` | 372383 | `9eced68d9e173f7a68ca9ed2e6e00a78378e0137e4ceffa9aab43db8ee149db9` |
| `public-P9-all17203-consumer-point-joins-v1.json` | 6350687 | `711001f64e13a6b776f0c64e009aa731f0b8cdb66dd8842e8aa36a3517c26f69` |
| `public-P9-complete-current-fields-and-terminal-contract-v1.json` | 140699 | `ef095c2e8d1d9499e81b12bef9261644fc40dcaa997961714809c33e6d71cf00` |
| `public-P9-registry-derivations-and-all-consumers-v1.json` | 59417 | `6ccc4f0efa5cc7b003dd6c44239ef7c4f64a4199e339e82d7b2b2bffd6a1fbe8` |
| `public-P9-all-embedded-constant-key-types-v1.json` | 71412 | `5d9adb0e2bbcd4df0099dd4f41689a394b774ec3f8f69f27bbb7761f18db9dda` |

complete-zero、nonzero、dependent、partial/resource/rejected/durable-tail、seq3/9/early-null、ordinary checkpointのlambda不在、completed read-only reentry、正の LINEAR_MEMBERSHIP_CANDIDATE／NEW_BATCH_SAME_WORD_ADAPTER_PENDINGを原契約のまま保持した。k128/max1/no-refill、18059P1・四 character・54433chords＋2aux、旧16 payload／旧64 work、全 caps、C4 raw、著者分離は不変。

## 第8群と裁定2280

第8群は同じ immutable P source の fresh child 1回で、同じ実 registry を production=Trueとして1回だけ束縛する。親 selftest は元の production=Falseを維持する。正の current progress-head を通常 seal/read_jsonで受け、`unexpected_registered_key: true` の1キー追加と派生 sealのみを変更した負例を通常 read_jsonへ渡し、厳密に `fixed_lambda_batch:current_registered_exact_keys:progress-head` で拒否する。事前 generic seal確認は拒否段の限定観測であり、通常 gate の代用ではない。正例の全 raw／inventory 前後同一、両 actual D3差、source/registry 前後 pin を保存する。

子は親共通300秒 deadlineの内側で動き、待機の異常終了時も finally で生存子を kill＋communicateする。7 JSONと全raw stderrの計8ファイル、actual argv/native/親deadline/環境キー名、source D3／whole-registry D2を公開全値式へ固定した。stderr に余分な empty条件は置いていない。旧7群の相対順・目的名・counts30/10/6/7/8/8/12を保ち、第8群1件を末尾へ加えた。selftest exact11／fixed9／58 interface名も全列挙した。これらは未実行 source の期待 serializer 契約であり、実 PASS ではない。

裁定2280により2275の新 `parent_timing_complete` 委嘱は撤回として記帳した。V8に既存の計器を保持したうえで、native-metadata内側の repeated-loads／canonical／sha256／seal-and-typed-loop の4区間を計測する。初回loads、path未特定loads、明示JSON I/Oの3除外区間と、残り `unattributed_seconds` を区別した。各元操作は同引数・同戻値identity・元例外のまま1回だけ呼ぶ。nested elapsed を親から差し引き、inclusive窓や旧 ordered/parser窓へ二重加算しない。全残差をseal時間とは呼ばない。

公開 operation はexact17、各4＋3行はexact6。補助 authentication はexact16／15counter。既存 ordinary exact12、ordered exact25、parser exact13／15stats、preservation exact14を保持し、正常経路の条件順は60 event（ordinary35、4補助family各6、finish1）。未callはnull秒、失敗prefix／observer error／欠測はそのまま。FAILEDでは元 reader例外を優先し、計器失敗も別欄に残す。COMPLETEDや全窓閉鎖を数学PASSへ昇格しない。

Noetherへ直接送付済みの公開4票は次のとおり。旧 source pinは作者ドラフトの履歴として保持し、冒頭の最終binding overlayが最終P pin/rangesを結ぶ。

| `R/task1184/` の公開票 | bytes | SHA256 |
|---|---:|---|
| `public-P9-telemetry-complete-wire-v1.json` | 46884 | `ddb36ba5967167c03301dca653794015217cd3a75b09b8ee6abcdf797b3226f0` |
| `public-P9-eighth-value-definitions-v1.json` | 24008 | `4ed12fbb3337ec4a4d0283758d274dc9f7b1580afb2ad780a3a616496d747be7` |
| `public-P9-seventh-value-definitions-v1.json` | 78053 | `dd7c98779b98b03367259e1735b333e5198d4cd37510ea4217643a85adf5957f` |
| `public-P9-old-seven-current-overlay-and-selftest-v1.json` | 18289 | `d40b54fbc1964bb6db5209e6b332ca47425e4a232097e0b082c5d23f1d6904dc` |

## 修理・照合・残る実行

静的読取中に閉じた修理は、(1)元の schema負例とreroot fixtureの目的gateを保つ空 `batch_anchor_v8` 2箇所、(2)root finding P-2280-1の新observer BaseException隔離と内外finally復元、(3)作者が最終読取で発見した新native-v8 basename4箇所の `v8_repair_v2.py` → 実 `v8.py`。旧native-v7の正しいrepair_v2名は保持した。source05の新規所見は root 採用票で閉じている。

作者 metadata helperの途中assert失敗は source登録名・注釈等の authoring票の補正であり、対象実行を伴わない。元版を保持した。最終manifestの入力20件と自身を除く87材料のfresh pin、全raw正逆、型/consumer位置を照合した。作者操作例は `38b330/native0`（全raw列挙）、`5bcf27/native0`（guardのみ最終化）、`16f438/native0`（全semantic/consumer票）、`40a723/native0`（最終全束）。いずれも metadata-only の処理結果である。

実配置・GHA起動・実自己テスト・実数学計算・新実測受領は root の専管として残る。正式親/CV9の待ちや追加承認待ちはない。P最終opaque D3/rangesはC著者とNoetherへ公開票だけで渡した。新 lambda oracle、将来run、将来commit、将来PASSを埋めていない。

AUDIT_1184_VERDICT: STATIC_P9_IMPLEMENTATION_COMPLETE_ROOT_ADOPTED_GUARD_BOUND_TARGET_EXECUTION_ZERO

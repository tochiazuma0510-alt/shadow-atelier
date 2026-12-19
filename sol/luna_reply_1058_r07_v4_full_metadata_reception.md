# Reply1058 — v4 完成候補用 metadata 受領器の静的案

## F1. 結論と今回の適用範囲

指定 TEMP の新受領器を静的案として固定した。親1578、当 run の完成済み prefix/final、全 source/registry、全保全を読む通常経路は保存済みである。ただし実 run34040070261/1 は受付段階で失敗したため、この完成 candidate 専用経路へ適用しない。`ImplementationComplete=false`、候補 artifact tuple は null を保持し、helper 全実行は0回。今回の実 metadata 受領 PASS、新 P/C PASS、新rank、数学的成果を宣言しない。

Task1065 が R4 の producer 修理案を優先する新便として届いた。1058 helper は下記 pin のまま維持し、公開済み P4/WF/driver/registry/旧返信を変更していない。次版や再実行の承認を本票で求めない。

## F2. 正本と全 raw 差分

新 helper は `%TEMP%/shadow-atelier-audit163/task1058/audit-r07-batch-v4-metadata-v1.ps1`、247138 B、SHA256 `99bc57568e9eb721050084e96c1cbfb5f870d4ecf084ca3a0ecf5ee8336da812`。LF2329、CR0、ASCIIのみ、BOMなし、final LFあり。

基点は `%TEMP%/shadow-atelier-audit163/k128-metadata-6c2d922a9b56-root-snapshot.ps1`、108496 B、SHA256 `6c2d922a9b564926f2d5de6a3572dbb6b100724f69eefa7423e0434136047e85`。その旧実受領 PASS は今回 helper の実行実績ではない。

同じ task1058 ディレクトリの `whole-raw-block-delta-v2.json` は15096 B / `e491c0e863401c30b4e87dc7ccc86fff46c91a1e434b0504cc4e750f5e0bae63`、`whole-raw-block-delta-v2.txt` は304838 B / `19dc2215932bbba832314e27947a03679eabdb9d16a465ad23cac0b640ac16da`。先行 v1 は旧 snapshot の記録として残した。

差分表は ASCII の column-zero function 宣言および既存 main 開始文字列による raw 分割であり、AST や関数本文の数学的分類ではない。基点37 block、現60 block、raw同一28、変更9、追加23、削除0。変更 block は MODULE_PREFIX、MODULE_MAIN、FilePin、AuditSourceRegions、AuditSourceRoster、ManifestFiles、PlanDirectories、ReceiveAuditMaterials、ReceiveLiveAuditBindings。全変更 block の旧・新全文と全 byte offset/長さ/SHAを保存し、残る同一 block も全 file/range pin へ結んだ。

## F3. 実 launch と未形成候補

root API 手渡しで登録した実 launch は run34040070261、attempt1、head `4290ed7c947a9dacdb132209f247f18ef8dae6d9`、workflow `.github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml`、workflow_id351613185。event push、created_at2026-09-06T14:43:38Z。新研究 run はこの一件だけである。

root の実 API/log 読取報告では、全16 live parent 入場は成功、次の「Bind original64 and batch1578 acceptance」は14:46:23–14:46:37Zで失敗した。metadata16、P/C 自己試験、本 P/C、output baseline はすべて skipped。bootstrap/source/audit 取得、fixture archive、preservation、envelope recheck は成功、final gate は失敗、diagnostics upload は成功した。この時点で候補 artifact は観測されず、診断 artifact の実 tuple/全 payload も本作者へ未配達である。

完成候補の hash/pin を作らず、診断 artifact を候補へ改名しない。全 P/C exit0、通常 result/HEAD、全 final、全 C 比較、全保全がない入力は通常経路の PASS 条件を満たさない。失敗専用の全受領経路は本版では未実装・未実行であり、実診断の形成 roster に基づく別の適用範囲確定が必要である。

## F4. 親1578と旧64の区別

第16親は受理済み v3 run34023589045/1、head `794c5e9f883cb5ff21b2ee087c1d4baa84ac6760`、artifact9987222571、ZIP369233546 B / `781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e`。その rank1578/gen8283 は親の値であり、新 run の結果ではない。

7-key acceptance、33-key batch_anchor、元15親の全 portable roster、旧64 anchor の各 file、親128候補/128行/768相/772 checkpoint/1 invocation/225 DERIVED を別々に認証する。親の元 start は1450、元 target parents は97、親 batch の採用は128。新 start の rank1578、previous target は親 batch start の target、current target/lambda は親 final の実 payload に結び、元 continuation64 の HEAD/result/checker pin を新親 pin で上書きしない。

新 parent-intake は start より先に存在する file として読み、whole file SHA と内部 seal 識別子を区別する。元4 P loader と4 C loader の公開 raw 範囲票を実 registry/source bytesへ結ぶ。P/C helper の算術を再演しない。

## F5. 全 envelope、復元、固定参照

親全11437 files/3475 directories/1267599138 B、元 outer ZIP全entry EOF/SHA、inner ZIP6881 entries=4600 files+2281 directories、元3439 implicit directoriesと登録36 empty directoriesを読む。旧親 root は変更しない。新 GHA の復元 plan/result、36 journal、transport before/always after、全16 parent before/P後/C後、三時点 fixture 比較を結ぶ。

新 REPORT の empty directory 復元は旧1048経路を保持する。全 file 事前認証、完全な復元 plan、strict descendant/非reparse、実 CreateDirectory 戻り/直後Exists、全 inventory 再読を省略しない。親の固定 directory 数を新 artifact の値へ転用しない。

R4 後の専用 `ReadFixedReferenceManifest` は、親および新 batch の fixed ディレクトリを manifest.json 一件として扱う。参照される16 payload は旧64 `output/fixed` の実 file である。旧3159 B/`3ec178df5c2af9de7c55bb96075bb9e741111a241f7e02222ef5604587c87c41` manifest、旧 owner/source、scope、geometry、全16 descriptor/全bytes、旧 directory 全17 files を認証する。旧 JSON descriptor は dtype=json/shape=null の五keyから三keyへ射影し、binary descriptor は五keyをそのまま照合する。新 directory へ payload を作らず、一般 phase manifest reader の exact EOF を緩めない。

局所 .NET ZIP stream が測るのは全EOFとSHAである。CRC は局所再計算しておらず、`CRC_recomputed_locally=false`。CRCに関する saved GHA claim は親 archive receipt の実全pinと明示 trueへ別に結ぶ。

## F6. source、二票、軽量 workflow

現 execution closure は21 Python＋3 raw、非実行の歴史 source は別に保持する。公開 v4 registry235914 B/`36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867` と旧 registry76867 B/`9fe3d9cf1449c3535618a8c7618c6ab6e5fa4426f0f902c419fbbf91ad873b38` を全文認証する。旧60範囲、現471範囲/253分類、8旧 loader、共有4範囲を全 raw sourceへ接続する。

P37 の追加静的根拠は task1058/registered-producer-body-inheritance.json、14933 B/`4718d96a7d049d23cd54e132cb7ac06e3be9c509f68c1a943ae38a656be927ab`。これは root 承認済みの別静的入力であり、存在しない REPORT file を要求しない。

二継承票、全歴史 copy、五 execution start/result、P後/C前、always/final run を結ぶ。live receipt 自体には audit_materials 字段がないため、固定 driver の入場前 binding callと実 launch/API/全親/pre-P controlsによる接続を区別して記録する。

軽量 active workflow は20296 B/`c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623`、driver.py は529340 B/`22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae`。旧巨大 envelope-v1 は599085 B/`e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4`として非実行保存する。

配置前後の9つの plaintext/log票を、公開 shell の全字列・順序・LFへ照合する。五SHA行、実 checkout/REPORT path、五 execution source path、pre-Pの8 file、最終全REPORTを結ぶ。存在しない run placement 字段を発明しない。2190は旧巨大WF承認、2191は旧pin失効、今回smallWFの具体再承認は2192である。

## F7. 当 run の完成条件と観測条件

完成候補用経路は selected/processed/accepted/dependent/skipped を実P/C/HEAD/finalへ型付きで結び、rank=1578+new accepted、generation=8283+new accepted を確認する。全1578親行＋それ以前の新行を insertion順で参照し、零係数も省略しない。plain target JSON全SHAとpacked remainder hash、local0始まりとglobal1578始まりを分離する。

全 current checkpoint は sequence0から実 progress/HEAD まで、全fileSHAの命名/先行hash/正確な字段/完成phase prefix/候補状態を照合する。直接後続の durable tail を HEAD countsへ足さない。この関数は完成prefix用であり、未完停止prefixを強制して通さない。

Separator の最終 DERIVED は元225項＋今回採用項だけ、Linear は lambda/direct pairing/DERIVED の該当字段を nullのまま扱う。元rho2を直接読んだとはせず、新 final lambda の oracle は nullを保持する。

batch_observation は旧36274/70/125と新 selection lambda1578 を分離する。current観測は実 committed sequence3、最初の処理完了は9以上。候補なしは NOT_APPLICABLE、未処理は NOT_OBSERVED、入場前は条件null。後のHEADで早期nullを塗り替えず、全親pairing0・DERIVED1・選択非零との接続は保存値として読む。独立率、失敗集合単調性、後続候補の独立を予言しない。

## F8. 自己試験、診断、資源

登録は P[30,10,6]、C[28,9,6]だが、今回の実runでは未実行である。P/C gate は数学2群＋親metadata1群、driver metadata gate は双方0群＋16拒否であり、数学3群とは呼ばない。旧 mathematical success suites を再走しない。全 fixture/subtree/隠れtail/空dir/inner ZIP/三時点の保全が正常候補の必須条件である。

正常freshは通常invocation一件、before HEAD両null/count0、実16 host rootsとactual acceptance全SHAへ結ぶ。`.nonce.json.pending-...`は全bytesを保持するが通常開始件数へ加えない。

保存 `resource-stop.json` と `rejected.json` は別の名前/schema/status/terminalとして全文照合し、partial=true/false assuranceを維持する。過去の実checkpoint全fileSHA/countとそのprefixを読む。過去progress HEAD本文が別fileに保存されていない場合は診断のhash識別子を保持し、そのHEAD全bytesを局所再計算・再読したとは記録しない。内部sealを一般canonicalizerで再生成しない。この履歴 reader も完成候補に付随する保存診断用で、今回の未成立acceptanceを完成候補へ昇格するものではない。

## F9. 静的所見の修理と未変更事項

R1はZIP file lookupをOrdinal辞書へ修理し、大小違い名を同じ登録として通さない。duplicate/casefold拒否は別のOrdinalIgnoreCase集合のまま。R2は新 FilePin の小さい bytesのみPS5.1 JSONのInt32幅に合わせ、Int64が必要な値は維持した。Same/PlainIntは緩めず、float/boolは受理しない。R3はF8の2+1/0+0型へ修理。R4はF5の参照manifest専用経路で二箇所を修理した。追加の target_scalar 一行も Sameで普通整数型を保持する。

root指定による自系P4の静読では、旧thin_anchorは旧64のFixedBundleを使うが、新batch入場のL1698–1701は同居payload用 batch_saved_manifest を呼ぶ。同helper L1358–1386には固定参照用分岐がなく、同じ静的不一致を確認してrootへ通知した。凍結P4は284974 B/`3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36`から不変。P工程はskippedであり実P算術failureとは扱わない。C私的本文は読んでいない。

1063担当は公開helper/WF/metadataの静読でR1–R4の修理と最終限定scopeを確認した旨を通知した。これは独立の算術再演でも本受領器実PASSでもない。

## F10. CLIと最終境界

必要引数は `-ArtifactRoot -AcquisitionReceipt -Old64Root -BatchParentRoot -BatchParentArchive -ReceiptPath`。全て指定TEMPの実pathを使い、新receiptはCreateNew・全入力外。source/source closure/source registry/artifact/WFの変更はしない。実 helper の実行者は、全静読後のrootだけである。

本版のガードを解除してこの失敗runへ使用してはいけない。完成候補 artifact tuple は未登録/null、guardfalseは意図した未実行境界であり、成功pinの不足を推測で埋めない。failure専用全受領とP4修理/具体再承認/次runは別の作業である。

最終受領schemaで予定する assurance は candidate/cross_checked/verified/mathematical_replay_performed全false、formal_CV9_pending=true、今回の正式ruling=null。親の2187/2189と今回2192を区別し、共有TCB call coverage NOT_MEASURED、第三算術独立性false、grade2両NOT_DECIDED/full_A0=falseを維持する。現在これらの実受領票は未形成である。

ローカルPython/import/AST/compile/GAP/数学、helper全実行、Git/GHA/network/credentials/newagentは行っていない。局所操作は公開資料と自身sourceの指定metadata範囲の静読、ASCII/全file/range hash・JSON型の読取、指定TEMPおよび本返信の保存だけである。

AUDIT_1058_VERDICT: STATIC_COMPLETED_CANDIDATE_RECEIVER_FROZEN_GUARD_CLOSED; NOT_APPLICABLE_TO_RUN34040070261_EARLY_FAILURE; HELPER_NOT_EXECUTED

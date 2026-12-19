# Task1065 返信 — P4 fixed参照入場の限定修理案

F1. 指示書と作業範囲

`sol/luna_task_1065_r07_v4_producer_fixed_reference_repair.md`（3966 B / `0907a2656f2bf0dc93e36e5ff90d687cc4b5e4aaf764484840b9fa5b70db32f6`）を全文読了した。新P4案、旧P4全rawの非実行archive案、全差分・区間・保存metadata票を `%TEMP%/shadow-atelier-audit163/task1065/` に保存した。この新返信以外の作業ツリーは変更していない。論理active pathは `search/d972_r07_fixed_lambda_cycle_batch_v4.py` のままで、P5への改名やC4の認証回避はしていない。

1058のR4修理後helperは247138 B / `99bc57568e9eb721050084e96c1cbfb5f870d4ecf084ca3a0ecf5ee8336da812`のまま保持した。完成candidate専用・guard false・artifact null・今回早期failure不適用・未実行という境界を変更していない。Task1064の公開指示書、公開registryとP37静的範囲票、自系P4、元親のmetadataのみを参照し、C私的本文・C作者票は読んでいない。

F2. 実停止と静的なP側不足の区別

rootが実観測したrun34040070261/1、commit `4290ed7c947a9dacdb132209f247f18ef8dae6d9` は、driverのbatch親入場で参照manifestを同居payload manifestとして処理し、`output/fixed/basis.json` 不存在で停止した。全16 live parent取得後、metadata/P/C自己試験と本P/Cは全skippedである。従って本便は実P数値失敗の修理ではない。

別に、元P4のL1698–1699にも同じ一般readerの呼出しがあり、L1358–1387の `batch_saved_manifest` は各descriptorをそのdirectory内の実fileへ解決する。親batchのfixed directoryはmanifest一件であり、この呼出しは同型の静的不一致を持っていた。対象を新batchのfixed参照入場だけに限定した。

F3. 凍結したTEMP sourceと非実行archive案

以下のfile名はすべてtask1065 directory基準である。

| file | bytes | SHA256 |
| --- | ---: | --- |
| `search/d972_r07_fixed_lambda_cycle_batch_v4.py` | 290457 | `a58f7c116558fdc430025a9e095d29d0b04e0f20c9295264fca58a4c13510d0a` |
| `ops/source_versions/d972-r07-fixed-lambda-cycle-batch-v4-before-reference-repair.py` | 284974 | `3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36` |

新sourceはLF4507 / CR0 / ASCII / UTF-8 BOMなし / final LFあり / 行末空白0。BOMは実先頭bytesから判定した。archiveは元固定snapshot `task1053-P-3ba71767585b-root-snapshot.py` の全rawをCreateNewで保存したもので、実行しない。元sourceのLF4426を保持する。

作業末尾にrepoの元P4を284974 B / `3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36`、C4を261170 B / `a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633`と全file hashで再確認した。C4については全file pinのみを読み、私的本文を参照していない。

F4. 新専用readerと唯一のcaller変更

`batch_fixed_reference_manifest` を新L1390–1471へ追加した（空行を含む全raw区間5599 B / `f8f453e31828f98e564683f6baab5f5977e6163b7062902605fb3da30979cd53`）。`authenticate_batch_parent` 内の旧2行callerを新L1780の `fixed = batch_fixed_reference_manifest(admission, binding)` 一行へ置換した。それ以外のsource bytesは同一である。

このreaderは親rootを `admission.paths['batch-parent']`、参照先を既存登録の `admission.paths['continuation']` に固定し、`output/fixed/manifest.json` 以外のmanifest相対pathを解決しない。親manifestのexact9key、v3 schema、seal、owner/source/start、batch_anchorの全file pinを照合する。`accepted_fixed_manifest` はexact3keyのまま、元 `acceptance.anchor.fixed` と旧64実manifestの全file pinへ結ぶ。

旧64 manifestは元のexact8key、continuation v1 schema、seal、`anchor_objects.fixed` 全JSON、旧owner/source、旧owner.scope、双方の `fixed_values_independent_of_lambda is True` に結ぶ。geometryは登録済みoracleの `output/geometry/manifest.json` の実全file SHAとstage schema/nameへ結び、旧/親manifestのgeometry identifierと一致させる。親ownerや新batch ownerへ旧payloadの所有者を付け替えない。

元16 descriptorの名前・順序を固定し、すべて旧64の実payloadで全EOF/SHA/bytesを読む。JSON5件は元exact5keyの `dtype='json', shape=null` を確認してexact3keyへ射影する。binary11件は元exact5keyを保持し、ordinary整数shape、許可dtype `u8/u32le`、shape積とbyte幅によるEOF長を照合する。親の全descriptor列はこの型付き射影とcanonical bytesで比較し、boolとordinary整数の混同を許さない。schemaとsealを持つJSON本体は既存seal readerで照合する。

旧64 directoryは元manifest＋16本体のexact17 files、親directoryはmanifest一件のexact rosterを要求し、symlink・余分なdirectory/fileを許さない。親/currentへpayloadをコピー・生成しない。一般 `batch_saved_manifest` のphase/row payload処理、full folder EOF、全file強制を一切変更していない。新callerの直後にあった同じ旧fixed manifestへのjoinもそのまま保持した。

F5. 全差分とraw不変の照合

全差分は二hunkだけであり、新reader82行追加とcaller2行→1行置換である。変更を逆置換した全textが元284974 bytesへ一致すること、保存したunified diffを通常のtext行操作だけで元sourceへ適用すると新290457 bytesへ一致することを、それぞれ確認した。Python/AST/compile/source実行ではない。

元P4の136 raw区間に対し、新P4は137区間、135不変・1変更（`authenticate_batch_parent`）・1追加（専用reader）・削除0。旧P3からの全区間比較は122→137、104不変・18変更・15追加・削除0である。raw区間は公開registryと同じcolumn-zero def/class境界からの全LF partitionであり、後続定数や空行も含み得る。数学bodyだけを切り出したという別の主張へ置き換えない。

Task1053の登録37範囲は、公開P37票のoffset/length/hashを用いて元P3実保存source・元P4・新P4の全rawを比較し、全37件が一致した。37件には次の旧4 loaderが含まれるため、独立な41範囲と数えていない。P3の全source SHAは `a286dca4a2d94273d2496e16317579be06173e0e4802471b2840dc4263e5a3e8` へ結んだ。

| 旧P loader | 新current LF範囲（1-based、両端含む） | bytes | 不変SHA256 |
| --- | --- | ---: | --- |
| `authenticate_anchor_metadata` | 1220–1297 | 6289 | `2d45494a3dbc6064b2ea08f39fba6e5288ba539e36eeeef893b427d0efca0b55` |
| `accepted_oracle_top_metadata` | 1885–1909 | 1920 | `47077c84812c4caf7cb782e12a43c4ee0e61126111e84fdf4b57e7339b96f610` |
| `parent_row_sources` | 1910–1943 | 2180 | `683367b46c3ffd5b586204e95562190fe42146a0542f8bacb3406125a616e4fa` |
| `thin_anchor` | 1944–2012 | 5144 | `2b2e5b425efdb999c47339888caad3c76313dcb83baaeefb9ff332b1f2aaf571` |

旧loaderへの `paths.continuation`、元 `acceptance.anchor`、元 `anchor_objects`、64段の意味、旧loader返り値から別adapterへ渡す順序、既存globalは変更していない。37範囲以外も前述の135区間不変と全sourceの逆置換で閉じた。全数学、選択、row reduction、三自己試験群P[30,10,6]、cap/batch128/max_batches1/no-refill、旧15＋別batch-parent、225 DERIVED、通常CLI/出力schemaは本便で変更していない。

F6. 実親の局所metadata照合

PowerShell/.NETのfile/JSON metadata読取りだけで、旧64 `%TEMP%/shadow-atelier-cegar-resume64-run33990567016-candidate-a1`、batch親 `%TEMP%/shadow-atelier-fixed-lambda-batch-v3-run34023589045-candidate-a1`、登録oracle `%TEMP%/shadow-atelier-section-oracle-completion-run33977701313-candidate-a1` の参照関係を確認した。

親fixed manifestは2903 B / `ba4d2d96b562abc1c460a95e562eb88069837cf102874a6cb99bcefe27c42304`、旧64 manifestは3159 B / `3ec178df5c2af9de7c55bb96075bb9e741111a241f7e02222ef5604587c87c41`、geometry stage manifestは1808 B / `7365fa98bd0a7dc6461c076de2434ab13f980a3acbe78c30dbd24ef14b098acd`。全16 payload、合計10304823 bytesを実参照先で全file SHA/EOF/bytesと照合し、JSON5件・binary11件の型付きdescriptor・順序・shape長が一致した。実directoryは旧64の17filesと親の1fileで一致した。

`fixed-reference-actual-files-v1.json` に16件の元descriptor、親参照descriptor、実全file pin、manifestとowner/source/start/geometryの全pinを保存した。これはsource helperを動かした正例や数学計算ではない。局所JSON seal再計算・CRC再計算もしていない。source中の本番seal gateの静読と、局所で実file全SHAを読んだことを区別する。

F7. WF1064へ渡す新current metadataと全納品pin

以下はtask1065 directory基準。全納品台帳 `delivery-manifest-v1.json` は3385 B / `049b18142cb4a63f9256c908168f82510aeddc1a3f8b5c43eb669bdccf967166`。

| file | bytes | SHA256 |
| --- | ---: | --- |
| `producer-fixed-reference-repair-v1.diff` | 6740 | `36a40fb888608925dbda2570984a68411d62357caaae71a7536594bae690bc97` |
| `producer-fixed-reference-repair-v1.json` | 168289 | `8d77a74510140baa52eebd78bacfbc74e0db3e5cad2cf9b1b56cb29b964c2958` |
| `producer-current-regions-v2.json` | 267079 | `b36818b41ab82ea33e2008e6db921e9cfb4138af472a473b47bbeac2eac063b9` |
| `producer-body-inheritance-v1.json` | 17587 | `768cbfec35dae2abc80cade25f184c626bef07a8fefb758383a8669e23a0ebed` |
| `fixed-reference-actual-files-v1.json` | 32970 | `3b6704534245a3f9606da4358d594ec0050ca6de8e2800d804ae9eda86067ea6` |

current区間の正本handoffはv2である。元registry235914 B / `36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867` のline contractとP3 baseline全122区間を保持し、新P4の全137区間、全比較、旧4 loaderの移動後範囲を記録した。既存136比較のclassification/scopeは保持し、新関数は既存公開語彙 `ADDED_CURRENT` で登録した。source_fileのroleは新registryが使う既存 `CURRENT_RUN_EXECUTABLE`、外票は `proposal_only=true` とする。これによって実行済みと主張するものではない。

途中の `producer-current-regions-v1.json`（268049 B / `b6ee2ec70dde302028fabde29a662cd7e665b1081ded5d9d38d2953ad7c3d024`）は診断資料として保持した。区間raw/全pin/countはv2と同じだが、追加分類の名称とscope/roleの表記を元registryへ正確に揃えたv2を新driverの再構成に使う。WF1064担当とrootへ新source pin・v2区間票・37範囲票を配達済みである。

過去registry/source/継承票を新P4 rawへ偽って当てはめない。新driverのcurrent registry literal・receipt・pinは新versionとして再構成する必要があり、本便はそのP側の全材料を渡した。C4本文とpinは不変である。P4旧raw archiveは新current executableへ数えず、非実行の歴史copyとして別に保存する。

F8. 作者の最終境界

新専用reader全文、callerを含む全差分、二つのactual固定manifest、旧64全16本体のmetadata、全137区間、登録37範囲・旧4 loader、全納品pinを静的に照合した。P側sourceの未接続箇所は0で、一般readerにfixed専用例外を広げていない。sourceとmetadataは上記pinで作者凍結する。

実行したのは限定されたPowerShell/.NETのfile読取・hash・raw text差分/区間照合・JSON保存metadataの比較だけである。新旧P/C、三群、Python/GAP/import/AST/compile、数学再演、全metadata helper、GHA、Git、network、credential、追加agent、sandbox overrideは実行・使用していない。新runtime成功、数値結果、current call coverage、独立算術再証明を主張しない。`candidate=false, cross_checked=false, verified=false, current_run_call_coverage=NOT_MEASURED`。

2192の具体smallWF承認による研究一回は上記失敗runで消費済みである。2193/2194は限定修理方針と具体再申請待ちであり、新sourceの実配置・追加GHAの承認とはしない。rootが新P active＋旧P非実行archive、新driver_v2/current registry、同pathの小WF envelope-v3＋旧小WFarchiveを具体pinで揃え、司令塔の再承認と全静読を閉じてから配置・実走する。本便ではrepoへの昇格要求や追加runを行わない。

AUDIT_1065_VERDICT: STATIC_PRODUCER_REFERENCE_REPAIR_READY

# Task1064 返信 — fixed参照入場と envelope-v3 の具体案

F1. 指示・実施範囲

Task1064（5269 B / `ed190dbf83e9e7a6bb9b9beba4def4a705ef74c19b4958f41c6ebdd3fbf0c870`）と連携補遺1065（3966 B / `0907a2656f2bf0dc93e36e5ff90d687cc4b5e4aaf764484840b9fa5b70db32f6`）を全文読了した。新driver_v2、同active path向け小WF envelope-v3、二つの旧raw archiveと新P4の具体案、全差分・実metadata票を `%TEMP%/shadow-atelier-audit163/task1064/` に保存した。変更した作業ツリーはこの返信だけである。TEMP候補のrepo配置、新研究run、昇格要求は行っていない。

本便はWF/driver作者の限定修理であり、自案の独立監査済みとはしない。P私的数学本文は読まず、1065の公開source pin・全区間票・登録37範囲票からcurrent registryを再構成した。C/数学body/16親/capsは保持する。1064当初の「P/current registry不変」は、1065による別のP側静的不一致発見に従って条件変更の具体案へ改めた。

F2. 実失敗の受領と限界

対象は実研究run `34040070261/1`、commit `4290ed7c947a9dacdb132209f247f18ef8dae6d9`、WF ID351613185、job101505092062である。16親の取得後、driverの `authenticate_batch_parent` → `batch_saved_manifest` が参照manifestのdescriptorを同居payloadへ解決し、`batch-parent/output/fixed/basis.json` の `FileNotFoundError` で停止した。metadata/P-C自己試験・本P/Cは未開始である。Pの同型問題は別の静的発見であり、実P数値失敗とは記録しない。

失敗log57320 B / `9f51c7262dcdaf55d2eef74d04da522546dd28a566a9b236d1e881da9807208b`、診断ZIP7379999 B / `22f8f60157e96f31d159f558abe55b9aa922d3b81000f2d16f9c2454189194ea`、root取得票66851 B / `7053082f2599cbae37e305a05b07fbe6031b85e45bd3889119a8838f28e708e0` を実全hashで照合した。取得票の252 files / 14 directories / 33742914 bytesを展開済みrootの実全file size/SHAへ再照合した。ZIPの再展開やCRC再計算、受領器の実行は行っていない。

実 `preservation-result.json` は **FAIL**。16取得親/source/audit/transportの保存flagsはtrueだが、未形成fixtureの比較flagはfalse、`JSON-regular-file` errorとacceptance/P前/P-C間の4 missingを含む。実 `run-receipt.json` も **FAIL** であり、五executionは全null、current/accepted_batch_anchor/batch_observation/parent_intakeも全null。工程が失敗票を保存してexit0になったことを、全保全PASS・完成candidateへ読み替えない。

この受領と、C＋保持19 Python＋raw3の計23ファイルの全実pin不変は `actual-failure-and-retained-code-v1.json`（13527 B / `16d4d396a1a86b7f86a7ee4f7bdadf0941f75a039a11c9542ebdd84e895e21fc`）に記録した。新Pは別pinで登録するため、全24ファイルが旧raw不変とは述べない。

F3. exact5 repo pathに対するTEMP案

以下のpathは配置の提案であり、まだrepoへ書いていない。二つのactive pathは公開P/C/launchのpath認証を維持する。archiveは非実行の全raw履歴であり、新しい数学親や実行closureへ数えない。

| 提案repo path | bytes | SHA256 | 取扱い |
| --- | ---: | --- | --- |
| `.github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml` | 22153 | `56a8349fd54b16d63da9de2c4762ed04328ef1373f65af45c46019e745a1859b` | 同pathへ envelope-v3 を再承認申請する候補 |
| `search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver_v2.py` | 536145 | `35f73f5d1b8b519a69773690db8f8e514b3cc1d2792cc595ecdc0b92dede7a0c` | 新versioned driver |
| `ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v2.yml` | 20296 | `c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623` | 現小WF全rawの新archive |
| `search/d972_r07_fixed_lambda_cycle_batch_v4.py` | 290457 | `a58f7c116558fdc430025a9e095d29d0b04e0f20c9295264fca58a4c13510d0a` | 1065作者凍結のP4専用参照修理 |
| `ops/source_versions/d972-r07-fixed-lambda-cycle-batch-v4-before-reference-repair.py` | 284974 | `3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36` | 元P4全rawの非実行archive |

上記5ファイルはCR0/ASCII/BOMなし/final LF/行末空白0。LFは順に368/5807/351/4507/4426。WFのsizeは500000 B未満である。外部driver自体の536145 BをWFのsizeに足して500 KB制限と混同しない。

旧driver529340 B / `22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae`、旧巨大WF archive599085 B / `e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4`、旧P4、C4と固定snapshotは変更していない。C4は261170 B / `a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633` のままである。

F4. 新driverの専用参照reader

新 `batch_fixed_reference` はdriverのL3767–3850（空行を含む）にある。別保存block `batch-fixed-reference-driver-v1.py` は6323 B / `394826247ff97118548a64ca20d3ebc4ebd3eaeee3ab14722a8d377fab29b55b`、LF84。登録済み `paths['batch-parent']` と `paths['continuation']` に根を固定し、fixed相対pathを外部指定へ解決しない。

親manifestはexact9 fields、batch v3 schema/seal、元owner/source/start全file hashと結ぶ。親fixed directoryはmanifest一件の実rosterである。`accepted_fixed_manifest` はexact3 fieldsで元 `anchor.fixed` と旧64の実manifest全rawに結ぶ。旧64 manifestは実exact8 fields、continuation v1 schema/seal、旧owner/sourceと旧scopeへ結ぶ。旧manifestに存在しないstart hashを要求しない。両者のfixed independenceはstrict trueとし、geometry identifierを登録済みoracleの実stage-manifest全hash/schema/stage名へ結ぶ。

descriptor名と順序を16件で固定する。旧JSON5件のexact5 fields（dtype=json、shape=null）を親参照のexact3 fieldsへ射影し、binary11件はexact5 fieldsを保持する。bytes/shapeはordinary整数、dtypeはu8/u32le、shape積とbyte幅のEOF長を照合する。親descriptor列はこの射影とcanonical bytesで比較する。旧64の元17 files/no directoriesを全scanし、16 payloadのfullEOF/SHAを旧manifestへ結ぶ。親へpayloadを追加・copy・生成しない。

通常 `batch_saved_manifest` の全rawと通常phase/rowの同居payload強制は保持した。唯一のcaller差分は `authenticate_batch_parent` のfixed呼出し一行を専用readerへ替えることであり、直後の旧fixed joinも保持する。新 `batch-fixed-reference-receipt.json` は実参照先・二inventory・geometry pinを別のmetadata票へ保存する。exact7 acceptance、33-field batch_anchor、P/C出力schemaや全通常成功gateには字段を足していない。この新票も既存REPORT control baseline/保全/全収録の対象となる。

F5. 実16 payloadの独自metadata正対照

参照manifestは2903 B / `ba4d2d96b562abc1c460a95e562eb88069837cf102874a6cb99bcefe27c42304`、旧64 manifestは3159 B / `3ec178df5c2af9de7c55bb96075bb9e741111a241f7e02222ef5604587c87c41`、geometry stage manifestは1808 B / `7365fa98bd0a7dc6461c076de2434ab13f980a3acbe78c30dbd24ef14b098acd`。これらの全raw pinとowner/source/startをPowerShell/.NETで独自に照合した。

旧64の全16本体10304823 bytesを実stream末尾まで読んでfullSHA/sizeを確認し、JSON5/binary11のdescriptor射影とshape長も一致した。実directoryは親1file、旧64 17files、どちらも追加directoryなし。入力treeは変更していない。証拠 `fixed-reference-actual-files-independent-v1.json` は34958 B / `f637539048d839bc49bf2cb7a9a86b4c00c04a62d24ac4ea49d0c3d3b7562ce1`、LF566。

これは保存metadataの正対照であり、新Python readerの実行成功ではない。局所seal再計算や数学計算も行っていない。

F6. current registry v2と継承範囲

新 `inheritance-registry-v4-reference-v2.json` は236390 B / `84f5bbc6a85e77915535968e4342c09b6bf3e5b94638ab14184c67ca677ce114`、LF1661。schemaは `d972.r07.fixed-lambda-cycle-batch.v4.audit-registry.v2`、task1064。新driverのraw literal・全pin・読み手のschema/task gateを同時に更新した。REPORT上のfile名は既存 `audit-region-registry.json` であり、実値のversion/fullSHAで元票と区別する。

1065の正本handoff `producer-current-regions-v2.json`（267079 B / `b36818b41ab82ea33e2008e6db921e9cfb4138af472a473b47bbeac2eac063b9`）を使用し、P4 descriptor、P3→新P4の全current transition、P旧4 loaderのcurrent範囲を更新した。新P3→P4は122→137区間、104 raw同一・18変更・15追加。C3→C4は96→117区間、79同一・17変更・21追加で旧票を保持する。すべての区間hash、連続LF、全EOF、分類の実raw同一性、旧8 loaderのraw一致を独自metadata読取りで確認した。

元60領域は元の歴史役割、元schema/raw pinのままである。C側transition/4 contexts、旧source7件、shared TCB、caps/新三群/非独立監査の札も保持した。新currentを元235914 B / `36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867` のまま通していない。元registry全rawは別TEMPに保存し、旧固定driver/巨大WF archiveにも残る。

`current-registry-reconstruction-v2.json` は19622 B / `e034a17d251d99697089c299da03980723fe506673be3d67dac55fe554e01a39`、LF322。これは全raw範囲のmetadata照合であり、P私的数学の独立再監査ではない。登録37範囲（旧4を含む）とwrapper/旧rootsの意味保持は1065公開作者票・rootの別読を根拠とする。`current_run_call_coverage=NOT_MEASURED`、共有kernelの第三独立性は主張しない。

F7. envelope-v3の起動・保存・成功gate

name/markerだけenvelope-v3へ移し、same active v4.yml、exact branch、checkout github.sha、P/Cの公開pathを保持する。旧16親env本文は全raw同一。新P pin、driver_v2 path/fullpinだけを更新し、C/保持source/raw/旧parent pinとbatch128/1/refill=false、P5400秒/外6000秒、C10800秒/外11400秒、7168 MiB、job330分、metadata16・P[30,10,6]/C[28,9,6]は変えない。

旧history-v1の全literal/copy/size/hash/cmpを保持し、新history-v2にも同じ入口と終了時の照合を追加する。比較する7filesはcheckout driver_v2とREPORT/driver.py、checkout巨大WF-v1とREPORT/workflow-envelope-v1.yml、checkout旧小WF-v2とREPORT/workflow-envelope-v2.yml、activeWFである。前後のSHA表は同一順序で全bytes一致を要求する。旧P archiveはこの7file集合には含めず、非実行repo履歴としての具体案である。archiveの実runtime copyを行ったとは述べない。

bootstrap後の全always driver起動はbootstrap成功を必要とする。終了時envelope recheckはcontinue-on-errorを持たず、不一致をjob failureへ伝える。final/candidateはbootstrapとenvelopeの成功に加え、従来の実P/C・fixture・preservation/terminal全gateを必要とする。raw diagnostics uploadはalwaysのまま。未形成fixtureや五null executionをPASSにする修理は入れていない。

正確なshell切出しは `bootstrap-envelope-v3.sh`（3901 B / `ad50b80591e82fc0d73df591fca59d73989d67ccf01e54e6f2aeee799520dd84`、58行）と `recheck-envelope-v3.sh`（2778 B / `a2c86b2d148faa8096489e4bbeba957ff6103473e127046f93f63cbf366083a8`、38行）。いずれも未実行。

F8. 保存済み差分と作者最終読了の境界

新driverは先頭説明、current registry raw/pinとschema/task gate、専用84行、fixed caller一行だけの変更である。これらを逆置換すると元529340 Bの全rawに完全一致する。通常reader/serializer/launch/source受付/保全/main/算術呼出しの追加変更はない。全差分を `driver-v1-to-v2-full-diff.txt`、`registry-v1-to-v2-full-diff.txt`、`workflow-envelope-v2-to-v3-full-diff.txt` に保存した。fc表示の折返し行番号はsource実LF位置とは別である。

新helper全文、caller前後、登録型gate、全WF外枠差分、元16親env/通常gateのraw保持、全current metadata票を作者として読み直した。自己読了で残っていた旧push marker一literalを新v3へ修理済み。shell補助切出しの過剰な範囲も実WFとは別の保存draft内で修理し、上記58/38行へ閉じた。これらは新数学試験を行ったことを意味しない。

1065最終返信の「旧64 manifest exact9key」というF4の表記だけは、実8keyと不一致としてrootへ通知した。本便はP私的sourceを読んでいないため、Pの実reader setの確認はrootの担当と区別する。新driverは実8keyを使用している。

`envelope-static-proposal-v1.json`（13001 B / `57435e12116a222826faf59f394c6cb15b86dfd9d870abecb687e9a6f230f990`）へ全5path pin、EOL、旧repo入力、7file接続と未実行境界を保存した。全納品台帳を下記F9へ固定した。

F9. 納品台帳と最終判定

`delivery-manifest-v1.json` は10274 B / `17fd0e944e1568ad5ecd752f94a160a4cb339b9af5d752d11b04e1a026a55937`、LF185。exact5 repo path案を含む18個のTEMP fileをrelative POSIX Ordinal順のfull size/SHAで列挙し、旧repo5rawの再読不変と1065公開handoffの全pinを記録した。途中のcompact registry draftは `INTERMEDIATE_NOT_ADMITTED` と明示し、新driverのliteralにも起動案にも使用しない。

本便のdriver/registry/WF案と全metadata照合は完成し、上記pinで変更を停止する。rootの全静読と別読、P側の実8key readerに対する確認を最終レビュー事項として引き渡す。後者はP私的本文未読の当方が「表記だけ」と推測して閉鎖しない。自作WF/driverの独立監査済み、P/Cの新数学PASS、全GHA成功を先取りしない。

2192の研究一回は実失敗run34040070261/1で消費済みである。新P activeと旧P archive、新driver_v2、same-path小WF envelope-v3と旧小WFarchiveの具体5path/pinsを、rootが全読して司令塔へ再申請する。2193/2194の方針受理を、この具体source/実配置・追加研究runの承認には読み替えない。ここではrepoのpayload変更、Git/GHA/network/credential、sandbox override、新agent、Python/import/AST/compile/GAP/数学/source/helper実行を行っていない。

`candidate=false, cross_checked=false, verified=false, current_run_call_coverage=NOT_MEASURED`。grade2 MEMBER/NONMEMBER、full A0、同一語positive、将来rankや実行時間について新しい数値主張を加えない。

AUDIT_1064_VERDICT: NEEDS_ROOT_REVIEW

# Luna Reply1061 — v4 軽量envelopeの限定静的別読

F1. 結論
最終20,296 B版の起動packagingには未修理の必須findingなし。初稿で見つけた2件はF5のとおり修理を読了した。WF作者とは別の公開契約別読であり、私自身が作成したC算術の独立監査ではない。新Pの算術本文・私的作者票は読んでいない。研究v4は旧大WFの容量超過でrun0というroot報告を維持し、本票は新GHA成功・数学PASS・公刊再承認を主張しない。

F2. 全文読取と最終候補pin
Task1059/1060/1061を全文読了。各 task bytes/SHA は順に 4057/17a33fd0359448f42edb6bbf7b8af776548161fc5e4d08f9391460a8cbcb07fc、2041/02df0baf7abc29c49f9c90c2ba315916d48339dff124d1d3247dc2b857a4bb89、3049/41a5513afc21b75234ea2c11b95c70bf9ba8d1dffbe0e169d145d3c9dd249620。T は C:/Users/81905/AppData/Local/Temp/shadow-atelier-audit163/。新候補のrepo相対pathはT/task1059配下の提案であり、私はrepoへ昇格していない。

| 候補／固定対象 | bytes | SHA256 |
|---|---:|---|
| .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml | 20296 | c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623 |
| search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver.py | 529340 | 22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae |
| ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v1.yml | 599085 | e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4 |
| driver内 INHERITANCE_REGISTRY_RAW | 235914 | 36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867 |
| 固定 P4 search/d972_r07_fixed_lambda_cycle_batch_v4.py | 284974 | 3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36 |
| 固定 C4 search/check_d972_r07_fixed_lambda_cycle_batch_v4.py | 261170 | a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633 |
| T/task1059/bootstrap-envelope-v2.sh | 2998 | 714140909bea3a055a4b30a7536edb4bcef5a1f8c4a6bdc10690c4e39c1894fd |
| T/task1059/recheck-envelope-v2.sh | 2219 | edeb7dd7034e1a683adb91aec8de1618302b4b5ee7d0f3bc03fa4a12115276d0 |

F3. 全差分・全raw比較
初稿WF20048/3da7ea8364e3d041e93477b63a117e8320abadb65ec7e18079e47a09d751adbfの全352行、修理後351行への全差分、旧WFから巨大heredocを除いた全外枠差分を読了した。bootstrap50行/recheck32行は全文読了し、新WF内の字下げを除くrawが各保存scriptと一意に一致する。新WFはLF351/CR0/ASCII/BOMなし/末尾LFで、静的20,296<500,000を確認。bootstrapと終了時の両方にもexclusive500000 gateがある。
新driverと凍結driverは全bytes一致し、旧WFのheredocからYAML字下げだけを戻した実行rawも同じ全文である。archiveは元599085 B WFの全bytesと一致。registryはその固定driver内literalを維持し、別repo registry fileを新設しない。P/Cは実repo全file SHAだけを照合し公刊pinと一致、本文再読・変更なし。比較票T/task1061/static-packaging-comparison-v2.jsonは4543 B / 8b5a57a3d7cda3f036714070fdd1f596819d491dc1714c01261a6c1a77dc2a53。v1のBOM欄は文化依存文字列判定の誤りで、v2は実先頭3byteによるfalseへ訂正した。これは比較票の記帳訂正で、候補raw変更ではない。
固定snapshotはT/task1061/review-*、全外枠差分はouter-v1-to-envelope-v2-final.diff.txt、失敗gate修理差分はdraft1-to-final-gates.diff.txtに保存した。diffの折返し行番号ではなく、WF原文のReadAllLinesでF5の実行条件を再読した。

F4. 起動前後の実配置とreceipt結合
checkoutはref=github.sha、persist-credentials=falseのまま。bootstrapは同commitの固定search driver・旧archive・実activeWFおよび指定祖先をregular/non-symlinkとして確認し、fresh REPORT/INPUTSを使用する。driver/historyのWF内literal bytes/SHAをコピー前に確認し、noclobberでREPORT/driver.pyとworkflow-envelope-v1.ymlへraw copy、コピー後にも全size/SHA/cmpを確認する。WF size、checkout SHA、実workflow ref、repo/runtime両path・全pinをログ/exit/plain receipt/全SHA表へ保存する。コピーや認証に失敗すれば後続Pythonへ進まない。
固定driverのROOT=GITHUB_WORKSPACE、REPORT=RUNNER_TEMP固定位置、launch/capture_sources/source_mode、post_producer/preservation_modeを公開metadata部分で再読した。source-before/source receipt/execution/alwaysがruntime driver.py全pin・実WF_FILE/current launch/APIへ引き続き結び、driverだけを保持21 Python＋raw3の数学closureへ無記帳で混ぜない。新checkout配置との対応はbootstrap票で明示され、その票も既存REPORT全保持の対象になる。
終了時shell recheckはcheckout driver/archiveとREPORT両copy、実WF、bootstrap exit0・既存票をregular/non-symlink・全size/SHA/cmpで再照合し、5 fileのbefore/after SHA表を全文一致させる。終了時票/ログはfinalより前に形成され、正常finalの全REPORT inventoryとartifactに含まれる。旧archiveはops/workflow_versions配下でActions discovery外に置く。

F5. 見つけた停止経路2件と閉鎖
1件目：初稿L282/L288のfixtures/preserveがalways()だけで、bootstrapのコピー後pin失敗でも残ったREPORT/driver.pyを実行できた。最終L271/276/282/288/294/331/335のbaseline/checker/fixtures/preserve/recheck/final/candidateにbootstrap成功条件を明示し閉鎖。通常前半は既存default success、後半Pythonも明示成功に依存する。fresh-root検査で既存REPORTを拒否した際も、後続recheckがそのrootへ書き込まない。
2件目：初稿recheckのcontinue-on-error=trueとfinal成功条件の組合せでは、終了時pin不一致をcandidate拒否にしてもjob全体がsuccessになり得た。root裁定に従い同1行を除去した最終L292–328を読了し、実exit1→job failure、final未実行、candidate拒否とした。diagnostics uploadは無条件alwaysのまま。bootstrap成功後のP/C failure/resource-stopでは元のalways fixture/全保全を維持する。両修理ともdriver/数学/sourceを変更していない。

F6. 保持された公開契約
同active .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.ymlとWF_FILEを保持し、実nameはd972-r07-fixed-lambda-cycle-batch-v4-envelope-v2、markerは[r07-fixed-lambda-cycle-batch-v4-envelope-v2-run]。GITHUB_WORKFLOW_REFは実repository/WF_FILE@GITHUB_REFへの一致を直接要求し、API pathや環境値を偽装しない。branch同一、push pathsはactiveWF/P4/C4/固定driverのexact4、旧archiveは起動pathに含めない。
巨大heredoc除去、name/comment/marker、新driver/history定数・push path、bootstrap/recheckとその成功gate以外の全外枠に差分なし。固定driverの全raw不変により、数学schema、旧15＋batch親の16親、旧64/親1578/一batch128/no-refill、P5400/C10800・7168 MiB、metadata16・P[30,10,6]/C[28,9,6]、全prefix/全fixture保全、candidate条件の元の積、artifact v4名/REPORT、30日保存、permissions、live step限定tokenを保持する。P/C停止を数学成功へ昇格する追加規則はない。

F7. 未実行・承認境界
本票の実施は許可されたPowerShell/.NETによるraw copy/全SHA/文字列比較と公開metadata読取のみ。候補Bash/Python/driver/helper、AST/import/compile、数学、Git/GHA/network/credential/新agentは実行していない。全旧kernel/source内容の再監査、新P算術、C自身の独立数学監査は対象外。書込は指定1061返信とTEMP task1061のみで、repo source/WF/旧返信を変更していない。
旧599085 B承認pinの失効と、司令塔2191の方針同意はrootから受領した状態として区別する。exact3pathのactiveWF更新・固定driver新配置・旧WF新archiveへの昇格と新runは、具体pinに対する司令塔再承認・root brokerの後続作業であり、本票は代替しない。

AUDIT_1061_VERDICT: STATIC_CONTRACT_PASS

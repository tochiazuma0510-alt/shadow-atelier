# Task1066 — 実 v4 早期 failure の独立 metadata 受領

F1. 対象と境界。指示書 `sol/luna_task_1066_r07_v4_early_failure_metadata_audit.md`（5039 B / SHA256 `acd1c117b72f6184b0545c82650185333a526b740f755a54f60627418d0e026c`）を全文読了した。対象は run34040070261/1、HEAD `4290ed7c947a9dacdb132209f247f18ef8dae6d9`、workflow351613185、job101505092062 の実 diagnostics artifact9991438160 だけである。新 TEMP `task1066` に独立した ASCII PowerShell metadata 受領器を作成した。旧1058完成 candidate main・P/C・数学・AST・compile・network・Git・GHAは実行せず、入力 root を変更しない。1064/1065 の将来修理をこの失敗 payload に取り込まない。

F2. 実起動の型。保存済み run/workflow/jobs/artifact API の全 file pin と実 tuple を照合し、job の step10 が 2026-09-06T14:46:23Z–14:46:37Z に acceptance で失敗したことを確認した。step11–16 の metadata/selftests/P/output-baseline/C はすべて skipped。step17 の fixture archive、step18 の保全、step19 の shell 再照合は工程 success だが、保存 payload は fixture `INCOMPLETE`、保全 `FAIL` である。step20 final gate は failure、candidate upload は skipped、diagnostics upload だけ success。工程 exit0 を数学や payload の PASS と読み替えない。

F3. 実失敗と欠品。`driver-failure-intake.json` は `FileNotFoundError` により、元 runner の `batch-parent/output/fixed/basis.json` を不存在として記録する。`run-receipt.json` は `ValueError:batch_workflow:JSON-regular-file`、5 executions はすべて null。acceptance/current/accepted_batch_anchor/観測/parent_intake/新oracle/P-C result も未形成で、全 file roster に新 output・selection・candidate・row・selftest subtree はない。保全の16親と source/audit/transport flags は true、fixture flag は false、control baseline の欠品は4件。fixture の P/C 2 root は `UNFORMED`、archive/inventory/readback は null であり、架空の空成果や DEPENDENT 実通過を補わない。

F4. 全 ZIP と入力 tree。実 ZIP は7379999 B / `22f8f60157e96f31d159f558abe55b9aa922d3b81000f2d16f9c2454189194ea`。root取得票66851 B / `7053082f2599cbae37e305a05b07fbe6031b85e45bd3889119a8838f28e708e0` の全 entry を、既存展開 root の全252 file/14 directory/33742914 B と別に照合した。新受領器は ZIP 各 entry を末尾まで読み、252件の実SHAと展開file全SHAを比較する。元 run envelope は250 file/14 directory/33691608 Bで、除外は自分の inventory と run-receipt の2票だけ。入力 root は前後に全再hashし、mkdir・復元・書込は行わない。CRC は局所再計算しておらず、保存されたGHAのCRC主張とは区別する。

F5. source/registry の射程。21 executable＋3 raw の全24登録/copy/前後pin、実driver529340/`22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae`、小WF20296/`c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623`、旧巨大WF599085/`e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4`、最終registry235914/`36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867`、非実行history6本とaudit前後を結んだ。8 sourceの実rawからLF境界を走査し、current全471区間の全EOF・無欠落/無重複と253分類を照合する。Pは122→136区間（同一104/変更18/追加14）、Cは96→117区間（同一79/変更17/追加21）、削除はいずれも0。root既存partition票38424 B / `13cae7c9fd4dfaa90e0083a0c872e3dc541efd2bfdfc16846e8c97ddcf947590` の全source/区間数/分類/変更列とも一致する。同root票が記録する公開前registry hashを最終registry hashへ書き換えず、同じ意味対象を別に比較した。

歴史60範囲（不変9、literal除外2、別変更9の各3版）も実rawへ結び、全6 sourceのEOF partitionを確認する。旧8 loaderの前後16範囲、公開P37のbyte offset、共有4 kernelの全file/範囲hashを照合したが、P数学本文は表示・解釈していない。`NOT_MEASURED` のcall coverage、第三独立性なし、旧数学suite再走0を維持する。GHA source受付が実施したAST工程の記録を読むことと、当方のAST実行0は別である。

F6. 起動と親の結合。placement/bootstrap/recheck全9票の全文と5 SHA行を読み、元checkout/REPORTを実plain票・WF/commit/APIへ結んだ。不存在のexecution.argvやstart.jsonからpathを推測しない。24 source取得票とhistory6票の元copy pathも同じREPORTへ一致する。16 live parentのartifact/run保存API、登録tuple、ZIP pin、展開countを照合し、Task554の登録済みfailure親を他のsuccess親と区別する。全parent before/after inventoryと各acquired baselineを比較し、記録上の展開bytes合計3824247024を確認する。全親の数学payload再取得・再hashは行わない。

batch親は実旧run34023589045/1・artifact9987222571・ZIP369233546/`781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e` に束縛する。輸送前後11437 fileは不変、directoryは3439→3475で追加36件だけ。plan/result/00–35 journalの各ordinal/name/path/直後Exists/regular-directoryを全比較する。受理済み旧rootの全entry保存票とexact file名で全pinを照合し、同rootの公開metadata8 fileと保存directory inventoryにも結ぶ。旧ローカル展開rootでは36空directoryがすべて不存在で、旧取得票の3439 directoryと整合する。これは新GHAの3475 directoryとは別hostの観測であり、当方による復元や旧rootの全物理directory照合を主張しない。live transportの成功を未形成のacceptance/parent-intakeへ昇格しない。

F7. 受領器自身の限定修正。初回の停止はPS5.1の空objectのproperty列挙、2回目はGHA transitionの`baseline_regions/current_regions`が整数countであるのにregistryの区間配列へ直接等置したこと、3回目は旧root全entry票のZIP順と新inventoryの相対名順を同じ配列順としたことによる。前二者は正確な空key列と整数countへのjoin、後者はOrdinal exact-name mapを介する全11437 pin比較に修正した。4回目は当方が旧ローカルrootにも36空directoryの物理実在を余計に要求したための停止で、Task1066の「保存inventoryで36dirの限定復元を確認」という射程へ戻し、ローカル実在を別の観測配列にした。実payload・旧helper1058・sourceの修理ではなく、型や全SHAの比較は保持した。各停止helper snapshot/log/exit/機械票を新TEMPに残した。最終全受領の実測pinは次節へ記録する。

F8. 最終受領と凍結。attempt05（unified exec session60448）は2026-09-06T22:30:27.4047441Z–22:36:18.7722353Zに完了し、外側process exit0、全6 checkが `PASS_METADATA_ONLY`、error=null、全体 `PASS_METADATA_EARLY_FAILURE_ENVELOPE` となった。診断全252 fileの二回の全hashは一致。原旧64から保持した22 receiptの全pinも保存parent inventoryへ一致した。機械票には外部入力19 pin、診断前後の全inventory、全253分類、547 LF範囲proof（471＋60＋旧loader前後16）、P37、親16・36journal、各制限を収録した。新しく実行したのは独立metadata受領器だけである。

以下の全pathは `%TEMP%/shadow-atelier-audit163/task1066/` 基準。helperはASCII、LF218/CR0/BOMなし/末尾LF/行末空白0で凍結する。

| file | bytes | SHA256 |
|---|---:|---|
| `audit-r07-v4-early-failure-v1.ps1` | 57665 | `890a0e61f45cb636e62ddd80094d474d1ee31122290cb0fe8139d3b91c223d68` |
| `v4-early-failure-metadata-20260906T2236187823581Z.json` | 1064001 | `1daf1c00990125b74bde74933bbedeba0b33696d598d4ab838bebbefaea06c9b` |
| `metadata-attempt-05.log` | 1416 | `36afa45d0b1dfdf481e5a296d6bbf48710dfc51eaa1730eaeb5a3e3c152a62b0` |
| `metadata-attempt-05-process-observation.json` | 1810 | `f09c718e8d4abe82f8a9a4baed9c50404c24f981a75269f141cf3b5d43531634` |
| `task1066-output-pins-v1.json` | 5732 | `2c3d24d4e5b806a1912feaed184745ff17a7e52536ffeb61fbc70669ca1d4c09` |

出力indexは自身を除く本受領の全21 fileを記録する。停止した4回のhelper snapshot/log/exit/機械票も削除していない。最終PowerShell scriptは成功時に自然終了したため、callerの`LASTEXITCODE`採取fileはLF1 byte（nullの文字列化）のまま保存した。これを文字`0`へ書き換えず、tool completionが実際に返したprocess exit0を別のprocess-observation票へ記録した。受領器の結果は最終機械票のstatus/error/全6 checkとも結ばれている。

再現は下記だけで、既存入力・receiptを上書きせずtimestamp付き新票を同TEMPへ作る。固定入力はhelper内のliteral full-pinと機械票の19外部pin、診断全252 pinに明記してある。出力indexは今回の21 fileの凍結票であり、将来再実行の新票を先取りしない。

```powershell
$ErrorActionPreference = 'Stop'
$receiver = Join-Path $env:TEMP 'shadow-atelier-audit163/task1066/audit-r07-v4-early-failure-v1.ps1'
if ((Get-FileHash -LiteralPath $receiver -Algorithm SHA256).Hash.ToLowerInvariant() -cne '890a0e61f45cb636e62ddd80094d474d1ee31122290cb0fe8139d3b91c223d68') {
    throw 'Task1066 metadata helper pin drift'
}
& $receiver
```

残る実payloadのrequired findingはない。これは実runが早期failureとして正しく保存されているというmetadata上の判定であり、新数学PASS・完成candidate・CV-9・verifiedの判定ではない。今回のsource/入力/旧票は変更せず、将来1064/1065の採用判断も別に保持する。

AUDIT_1066_VERDICT: PASS_METADATA_EARLY_FAILURE_ENVELOPE

# Task1064 — v4 fixed reference 入場の限定修理を具体化

宛先 packet_bounds_audit（WF/driver作者）。1062完了後の独立した限定作業。root単一brokerが研究run34040070261/1、commit4290ed7c947a9dacdb132209f247f18ef8dae6d9を起動したが、accepted batchのfixed参照票をpayload保存folderとして扱い、selftest/P/C前に停止した。数学の成否・親の破損ではない。返信は `sol/luna_reply_1064_r07_v4_fixed_reference_intake_repair.md`。変更はこの新返信と新TEMP `%TEMP%/shadow-atelier-audit163/task1064/` のみ。repo payload・旧票・旧artifact/source/snapshotを変更しない。Git/GHA/network/credential/Python/import/AST/compile/GAP/数学/source実行/新agentは禁止。sandbox overrideを要求しない。実source/P-Cの修理が必要と考えたら根拠をrootへ先に報告する。

## 実根拠（全pinを確認して静読）

- 実研究run34040070261/1、WF ID351613185、job101505092062、上記commit。step9全16live取得はsuccess、step10入場はfailure、metadata/P/C selftestと本P/Cは全skipped。bootstrap/source/audit/fixture保全/source保全/envelope recheck成功、final拒否・diagnosticsのみ。
- TEMP failed log `v4-envelope-v2-run34040070261-failed-log-v1.txt` =57320 B/9f51c7262dcdaf55d2eef74d04da522546dd28a566a9b236d1e881da9807208b。trace L142–159: driver L3880→L3746 batch_saved_manifest→basis.json FileNotFoundError。環境出力を報告へ大量転載しない。
- diagnostics ZIP `fixed-lambda-batch-v4-run34040070261-diagnostics-a1.zip` =7379999 B/22f8f60157e96f31d159f558abe55b9aa922d3b81000f2d16f9c2454189194ea、artifact9991438160。展開root `%TEMP%/shadow-atelier-fixed-lambda-batch-v4-run34040070261-diagnostics-a1/` は252files/14dirs/33742914B。root全EOF/SHA/readback、局所CRC再計算false。受領票 `v4-run34040070261-root-diagnostics-acquisition-v1.json`=66851 B/7053082f2599cbae37e305a05b07fbe6031b85e45bd3889119a8838f28e708e0。全新GHA実票はread-only。
- 正式親 `%TEMP%/shadow-atelier-fixed-lambda-batch-v3-run34023589045-candidate-a1/output/fixed/manifest.json` =2903 B/ba4d2d96b562abc1c460a95e562eb88069837cf102874a6cb99bcefe27c42304。fixed dirの実fileはmanifest.jsonのみ。16 descriptorの本体はaccepted old64 continuation/output/fixedにあり、accepted_fixed_manifestは3159 B/3ec178df5c2af9de7c55bb96075bb9e741111a241f7e02222ef5604587c87c41。旧64の実受領rootはrootが渡す。
- 固定driver `task1055-driver-22942fcb260d-root-snapshot.py` =529340/22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae。小WF `task1059-workflow-c8dc698160b4-root-snapshot.yml` =20296/c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623。旧巨大WF archive599085/e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4も不変。

## 修理の射程

1. `authenticate_batch_parent` のfixed票だけを参照票として扱う専用経路を作る。manifest全raw/schema/seal・owner/source/start・accepted_fixed_manifest・geometry provenance・fixed_values_independent_of_lambda・16 descriptorの名前/順序/bytes/SHA/dtype/shapeを、既存登録/旧64実受領へ接続する。全16旧payloadの全EOF/SHAを読み、実参照先とmanifest内descriptorの一致を確認する。元fixed dirはmanifest一個という実rosterのまま認証する。参照先は登録済みcontinuationに限定し、任意path/親変更/虚偽payload追加で通さない。
2. 通常のphase/rowの実payloadに対する `batch_saved_manifest` の全folder EOF/全file強制は弱めない。例外がfixed専用であることを明示する。旧全16親/caps/batch128/no-refill/三群/registry/数学source/kernel/未観測境界は不変。旧大WFの容量問題を再導入しない。
3. 元driverを上書きせず、新 `search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver_v2.py` 用のTEMP案へ作る。active v4.ymlの同pathはP/C認証上必要なので維持し、envelope-v3(name/marker)としてdriver新path/全pinを固定する小WF案をTEMPに作る。既存小WF20296/c8dc…の全rawを新archive候補 `ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v2.yml` としてTEMPに保存する。旧history v1の扱いとbootstrap/after/source/registry接続を具体化し、全差分で説明する。repo配置には具体WF再承認が必要、まだ行わない。
4. この実親の16descriptorを独立したPowerShell/.NET metadata読取りで全pin照合し、参照票と本体を取り違えない実正例を全raw票に記録する。これは保存metadataの照合で、Python/helper数学実行ではない。通常payloadの検査を短絡する修理にしない。
5. 新driver/小WF/履歴copyの全bytes/SHA/LF/CR/ASCII/BOM/末尾空白、変更関数と全外枠差分、registry raw不変と全P/C不変、root/別読に必要な機械票を提出する。具体pinに基づく司令塔再承認・追加GHAはrootが行う。今回の失敗runを取り消したり、未実行扱いで再走しない。

最終行 `AUDIT_1064_VERDICT: STATIC_REFERENCE_REPAIR_READY` または `NEEDS_ROOT_REVIEW`。数学の格付けは変更しない。親の全rosterは追加/削除/復元しない。

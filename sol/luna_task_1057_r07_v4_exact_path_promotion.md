# Luna Task1057 — 承認済みv4のexact path raw昇格

宛先 packet_bounds_audit。1055は作者freezeを保持する。本指示書だけではrepoへの昇格を開始しない。rootが、下記WF599085/e22c225a…への司令塔の具体的承認を読み、承認票のpath/pinを添えて本taskの開始を明示した後にだけ実行する。userはGHA実行を既に許可済みだが、AGENTSのWF変更事前承認を別に満たす手続である。rootのみGit/GHA broker。

変更対象は次の新3path、指定新 sol/luna_reply_1057_r07_v4_exact_path_promotion.md と新TEMP %TEMP%/shadow-atelier-audit163/task1057/だけ。旧source/WF、既存返信、親artifact、他作業treeを変更しない。コピー以外のsource編集・改行正規化・patch・private算術の実行を行わない。Git/GHA/network/credential/secret環境読取、Python/GAP/import/AST/compile/source実行、新agentは禁止。

| 入力（%TEMP%/shadow-atelier-audit163/相対） | repo出力path | bytes | SHA256 |
|---|---|---:|---|
| task1053-P-3ba71767585b-root-snapshot.py | search/d972_r07_fixed_lambda_cycle_batch_v4.py | 284974 | 3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36 |
| task1054-C-a29380ec0087-root-snapshot.py | search/check_d972_r07_fixed_lambda_cycle_batch_v4.py | 261170 | a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633 |
| task1055-workflow-e22c225a3f87-root-snapshot.yml | .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml | 599085 | e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4 |

承認後、三入力の全bytes/SHA/LF/CR/BOMを先に確認する。三出力の絶対解決pathがrepo内の上記exact pathで、親directoryは既存regular directory、reparse point無しであることを全件確認する。全出力が不存在なら、.NET FileMode.CreateNewで元raw byteをコピーしてflush/closeし、再readで全bytes/SHAが一致することを確認する。既存出力がある場合は勝手に上書きしない。同一pinなら既存として報告し、異なるpinならrootへ差異を返す。delete/move、wide copy、正規化をしない。

rootが旧28参照fileのworktree rawとHEAD ca08b341…のgit blob一致を既に照合した。ここで旧sourceを新名へ複製したり依存pinを変えたりしない。driver529340/22942fcb…とregistry235914/36ae3dc3…はWF内の全raw埋込みであり、別repo fileとして追加不要。新WFは作業branchとmarker[ r07-fixed-lambda-cycle-batch-v4-run ]（実際のmarkerは空白無し）/workflow_dispatchに限る。一batch128/caps/runtime/全16親/旧anchor64/新1578は凍結どおり。

返信は最大50行、rootから受領した承認票path/pin、実開始前の全不存在/包含、三入力/三出力の全pins、旧ファイル変更なしという範囲、実行/Git/GHAなしを記録する。source selftestや数学PASSとは言わない。最終行 AUDIT_1057_VERDICT: RAW_PROMOTION_PASS 又は NEEDS_ROOT_REVIEW。完了後はrootのGit/commit/push/run受領へ渡す。

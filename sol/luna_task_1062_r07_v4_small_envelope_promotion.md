# Task1062 — 軽量envelopeの承認後exact配置

宛先 packet_bounds_audit。1059/1060の軽量版を、rootが具体的司令塔再承認のpath/全pinを渡して開始を明示した後だけ配置する。本指示書だけでは開始不可。研究者のGHA認可は保持し、Git/GHAはroot単一broker。本agentのGit/GHA/network/credentials/secret/新agent/Python/import/AST/compile/GAP/数学/source実行は禁止。

変更対象は下記exact3path、指定新返信 `sol/luna_reply_1062_r07_v4_small_envelope_promotion.md`、新TEMP `%TEMP%/shadow-atelier-audit163/task1062/` のみ。P/Cと旧28参照、他WF、既存返信等は変更しない。元root snapshotを変更・移動しない。全出力を先に絶対解決しrepo包含/親directory/非reparseと既存状態を確認する。新ops/workflow_versions directoryは具体承認がこのarchive pathを含む場合に限ってstrict descendantとして作成可。

| 配置対象 | 操作 | 入力（TEMP/shadow-atelier-audit163相対） | bytes | SHA256 |
|---|---|---|---:|---|
| ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v1.yml | 新archiveへCreateNew raw保存 | task1055-workflow-e22c225a3f87-root-snapshot.yml | 599085 | e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4 |
| search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver.py | 新driverへCreateNew raw保存 | task1055-driver-22942fcb260d-root-snapshot.py | 529340 | 22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae |
| .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml | 旧版保存確認後active配置を原子的に更新 | task1059-workflow-c8dc698160b4-root-snapshot.yml | 20296 | c8dc698160b41a21e338cc5a099f4e4abb51a369247a48fbfbd17c907dd02623 |

開始前active WFは599085/e22c225a…でなければ停止。新archive/driverは不存在を要求し、同一pinの既存ならその事実をrootへ報告して変更せず手順を相談、異なるpinなら必ず拒否。全入力を先にhash/bytes、LF/CR/BOMで認証し、active旧WFも全rawで旧snapshotに一致することを確認。次に新archiveをCreateNew/flush/fullreadして旧WFの全raw保存を確定、新driverも同様に全raw保存する。この二件の成功前にactiveを更新しない。

activeの更新は、全pathと原文pinを再確認後、新TEMP内に使い捨ての置換用fileをCreateNewで全raw作成し、同じC: volume上の.NET File.Replace等で原子的に行う。置換用の絶対sourceとdestinationはどちらも本指示の新TEMPまたは指定active exact pathに含まれることを直前に確認し、履歴版/固定snapshotはmove/deleteしない。sourceを消費するFile.Replaceの対象は使い捨てcopyのみ。旧版の保存先は上の新archive、Git既存commit cb9b5c7e…も残る。再承認がactive差替え/旧版archiveを具体的に許可しない場合は実施不可。

全三出力を再readして全bytes/SHA/raw一致、active WF<500000 B、元snapshot不変、P284974/3ba71767…・C261170/a29380ec…不変を確認。driver/registryの実行rawは不変で、registry235914/36ae3dc3…はdriver内raw literalのまま。branch sol/r07-explicit-lift-20260825、marker [r07-fixed-lambda-cycle-batch-v4-envelope-v2-run]、一回の研究GHAのcommit/pushはrootへ引き渡す。

返信は最大50行、承認path/pin、開始前状態/包含/非reparse、archive先行保存、原子置換の対象/結果、全三pins、元snapshot/P/C不変、Git/GHA/数学実行0を記録し、最終行 AUDIT_1062_VERDICT: RAW_PROMOTION_PASS または NEEDS_ROOT_REVIEW。具体的再承認前のrepo変更を禁止する。

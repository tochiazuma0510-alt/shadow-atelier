# Task1060 — Task1059第一案の固定WF path補遺（TEMPのみ）

宛先 packet_bounds_audit。1059の第一案、新WF pathへの移動は採用しない。作者が発見した公開gateはP4 WORKFLOW（L2725/2736/2838）とC4 CHECKER_WORKFLOW（L51/2512）が実WF path `.github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml` とGITHUB_WORKFLOW_REFを固定しており、新pathでは正しく拒否する。WF_FILEや実API pathを偽装して通してはならない。P/C/driver/registryの全raw不変を優先する。

代案はTEMP内の新versionedファイルとして **同じactive v4.yml path向け軽量envelope-v2** を作る。name/markerはenvelope-v2だがWF_FILE/実pathはv4.ymlのまま。新driver repo提案path `search/d972_r07_fixed_lambda_cycle_batch_v4_workflow_driver.py` は529340/22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae全raw不変。旧599085/e22c225a…は既存commit/root snapshotに加え、新archive提案path **ops/workflow_versions/d972-r07-fixed-lambda-cycle-batch-v4-envelope-v1.yml** へ全raw保存する案を用意する。archiveはactions discovery外で起動しない。

これはrepo変更の承認ではない。1059はTEMP/指定返信だけで作業を継続し、activeWF差替え/旧版新archive/driver新pathというexact3pathの具体pin・差分をrootへ返す。rootが全文静読した後、固定pathがP/Cに必要である根拠、旧版全rawのversioned保存、active配置更新という限定範囲を明記して司令塔へ具体的再承認を申請する。既存WFの上書きやarchive mkdir/copyを先行しない。返書は既指定1059のまま、補遺を読んだことを明記する。

全bootstrap gate/driverへの保存pin/source receipt/launch/WF_FILE/全scope/caps/alwaysなど1059の要件は維持。数学新実装/計算/AST/import/Python/Git/GHA/network/credentialは禁止。追加runの無断実施もない。実研究runは依然0であり、旧周辺CIやpush成功を研究実行へ数えない。

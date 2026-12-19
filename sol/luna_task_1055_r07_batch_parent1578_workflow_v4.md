# Luna Task1055 — v4の具体的WF案と受領・静的継承台帳

宛先: packet_bounds_audit。Sol/Astraから新WFのTEMP実装を委嘱する。Task1053/1054全文、1051/1052最終票、返書163 F8.121–122、2189 ackを全文読む。rootはP/C新adapterの数学監査を並行する。今回はあなたはWF作者であり、自分のWFの独立監査官とは名乗らない。

書込は新sol/luna_reply_1055_r07_batch_parent1578_workflow_v4.mdと新TEMP %TEMP%/shadow-atelier-audit163/task1055/のみ。完全案 .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml をTEMPに作る。まだrepoのWFを作成/変更しない。Git/GHA/network/credential/secret環境読取、Python/GAP/import/AST/compile/source実行、新agentは禁止。PowerShell/.NETでraw編集・実保存JSON metadata型/全SHA比較可。PS1はASCII、UTF8 LF BOM無し。

基準WF3 .github/workflows/d972-r07-fixed-lambda-cycle-batch-v3.yml =283886/6224c2bad40e7a95291b92aa8cb3d5088bc41969287c2262d0c4249058bcab1f、P3/C3の基準pinはTask1053/1054参照。新親は正式run34023589045/1/head794c5e9f883cb5ff21b2ee087c1d4baa84ac6760/artifact9987222571/369233546/sha256:781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e。全entry/11437files/3475dirs（外ZIPはemptydir36省略）をroot1048実PASSが認証済み。新親の完全inventory/必要なentryは実TEMP受領rootをmetadataで読んで得る。旧15親の登録は保持し末尾batch-parent、別batch_anchorの共通ABIは1053担当から早期配達。

## 要件

1. versioned v4 source/WF/schema/marker [r07-fixed-lambda-cycle-batch-v4-run]、refs/heads/sol/r07-explicit-lift-20260825のみ。旧WF/既存runを変更/再走しない。新一batch128でfull scope維持、P5400/C10800秒・outer6000/11400・RSS7168MiB/selftest300/ジョブ330分維持。artifact全量保全/診断always/正常UNKNOWNとfailureの区別を保持。
2. 16親のAPI/実全ZIP/fullEOF/extraction/全inventory/旧15との相互参照、全closure source/runtime/entry、P後C前および全終了保全。新親36emptydirsはroot1048が認証したinnerZIP/REPORT/preP根拠と同じ復元契約を実装（独断で任意mkdirをしない）。新batch_anchorを旧64/1450anchorと別型で生成する。親3source/wfの履歴pin、全128row・225derivedと成功Cをcertへ結ぶ。source chainの歴史suiteを新run実演と混同しない。
3. 裁定2189四要件をliteral登録: P[30,10]/C[28,9]実selftest全保存、条件付きfirst-independent予言/零span/DERIVED rho2=1、旧1450 loader raw byte不変と16親認証、旧36274/70/125と新oracle failed/first/edgeの比較。件数追加が必要なら別群を提案してroot合意後固定。F-k64-1は実両selftest観測前OPEN。
4. audit-region-registry/closure/history/changed-kernel/retainedTCB/rawsource receiptsをv4へ正確に更新。旧60観測をそのまま新変更のPASS証拠へ流用しない。新P/Cの全EOF区間をgap/overlapなく分類し、共通4算術範囲の保持と新親/fixture/登録変更を分ける。shared two kernels current call coverage NOT_MEASURED、third independent false、旧suite参照/未再走の限界を明記。新source pin待ちでプレースホルダを使う段階はDRAFTとし、最終凍結時に全pin/全区間を実sourceから置換する。
5. run前source/workflow/driver/registryを全pin凍結、全開始/終了/自己test前後/実P-C間の資源・保全受領を維持する。sourceとworkflowはrootが全静読→具体的WFについて司令塔承認→exactpath昇格の順。rootによるGit/credentials/GHAだけを想定しagentが実行する処理を作らない。

可読WF案と別driver差分/旧新台帳境界/根拠を先に提出し、source最終pinへの追従は順次通知する。全bytes/SHA/LF、全変更区間、保持raw区間、実行順・failure/UNKNOWN・36dir復元・16親authの監査ポイントを最大140行で返信。最終行 AUDIT_1055_VERDICT: STATIC_WORKFLOW_READY又はDRAFT_PENDING_SOURCE_PINS/NEEDS_FIX。これは承認済み/実run PASSとは別。
